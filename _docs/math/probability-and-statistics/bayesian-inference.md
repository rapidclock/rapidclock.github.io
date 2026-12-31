---
title: "Bayesian Inference"
description: "One guest house has five happy guests out of five, another 180 out of 200. Where do you sleep tonight? You turn data into something that no net and no p-value can give: a chance for each possible truth. You start with six worlds in a table and end with whole curves, you learn that an earlier belief is worth a certain number of guests, and you see when it matters and when not. And you learn to be careful with the sentence 'I know nothing, so I take all as equally likely'. In the paper a program uses its own doubt to decide what to try next."
level: Advanced
time: 5 h
math: true
prereqs:
  - /math/probability-and-statistics/conditional-probability-and-bayes-rule/
  - /math/probability-and-statistics/confidence-intervals-and-error-bars/
next:
  - /math/probability-and-statistics/information-entropy-cross-entropy-and-divergence/
---

## The problem

You arrive in a small town and need a bed. There are two houses with the same price.

- The *Lantern* is new. It has had five guests who gave a judgement. All five were happy.
- The *Harbour* has been judged by 200 guests. 180 of them were happy.

**Where do you sleep?**

"100 per cent against 90 per cent", says the list on your phone, and puts the Lantern first. But five guests are few. Perhaps they were simply lucky.

Up to now you had two tools for this. *Maximum likelihood* ([lesson 14.11](/math/probability-and-statistics/estimating-parameters/)) says that the best explanation for the Lantern is p = 1: every guest will be happy for ever. Nobody believes that. *The net* ([lesson 14.12](/math/probability-and-statistics/confidence-intervals-and-error-bars/)) says how often a method catches the truth, but it expressly refuses to say how likely the truth is to be in *this* net.

What you really want to know is simple. **How likely is it that the Lantern is the better house?** This lesson answers that. The answer is 48 per cent, and it has a price, which we must look at honestly.

## Building the idea

### Step 1: Six worlds in a table

Say p for the share of guests who will be happy in the long run. We do not know it. So let us pretend that only six values are possible, and that all six are equally likely before anybody has said a word. Then the rule of [lesson 14.2](/math/probability-and-statistics/conditional-probability-and-bayes-rule/) does everything: *for each explanation write down prior times likelihood, add up the column, divide.*

The likelihood of five happy guests is p⁵.

| p | p⁵ | after |
| --- | --- | --- |
| 0.5 | 0.031 | 0.014 |
| 0.6 | 0.078 | 0.035 |
| 0.7 | 0.168 | 0.077 |
| 0.8 | 0.328 | 0.149 |
| 0.9 | 0.590 | 0.269 |
| 1.0 | 1.000 | 0.456 |

(The column in the middle has the sum 2.195. Divide each by it.)

*Now every world has a chance.* The world p = 1 is the most likely one, as before. But it has only 46 per cent, and all the others together have more. The mean of the six worlds with these weights is 0.90.

{% include figure.html name="bi-worlds" caption="Six worlds before the news and after five happy guests. The low worlds have lost, the high ones have won, but none has been excluded." %}

### Step 2: All worlds between 0 and 1

Six worlds were a game. In truth p can be any number from 0 to 1. Then the chances become a density, as in [lesson 14.6](/math/probability-and-statistics/continuous-distributions/), and sums become areas. Nothing else changes:

$$\text{after}(p)=\frac{\text{before}(p)\cdot\text{likelihood}(p)}{\text{area of the upper line}}$$

Take a flat prior, before(p) = 1. With k happy guests of n the likelihood is $$p^k(1-p)^{n-k}$$, up to a constant. The area below this curve is known (you will find it below without any integration):

$$\int_0^1p^k(1-p)^{n-k}\,dp=\frac{k!\,(n-k)!}{(n+1)!}$$

A density of this form is called a **beta distribution**. For us it is the hill of the likelihood, made so large that its area is 1. Its top is at k/n, exactly the maximum likelihood. But its *balance point* lies elsewhere:

$$E(p)=\frac{k+1}{n+2}$$

- The Lantern: 6/7 = 0.857.
- The Harbour: 181/202 = 0.896.

*This is also the chance that the next guest is happy.* For in the world p this chance is p, and one takes the mean over all worlds with their weights. So for one night take the Harbour.

You have met this recipe in problem 11 of lesson 14.11. There it was a trick: "pretend that you have seen one hit and one miss before". Now you know where it comes from.

{% include figure.html name="bi-houses" caption="What is believed about the two houses. The Lantern may be better than the Harbour or much worse. For the Harbour the question is nearly settled." %}

### Step 3: Questions that can be answered now

**Which one is better?** Suppose for a moment that the Harbour has exactly the share x. The Lantern is worse with the chance x⁶, for that is the area of 6p⁵ from 0 to x. So the Lantern is better with 1 − x⁶. Now take the mean over all x that are possible for the Harbour:

$$\begin{aligned} E(x^6) &= \frac{181}{202}\cdot\frac{182}{203}\cdots\frac{186}{207} \\[4pt] &= 0.522 \end{aligned}$$

So the Lantern is better with 48 per cent. (Why this product comes out, you will see in problem 5.) *The Harbour is the better bet, but it is nearly the throw of a coin.*

**In which range does p lie?** Cut 5 per cent off the lower end for the Lantern: x⁶ = 0.05 gives x = 0.61. So with 95 per cent the share lies above 0.61. Such a range is called a **credible interval**. For the Harbour the middle 95 per cent go from 0.85 to 0.93.

Read this sentence once more. "With 95 per cent the share lies in this range." In lesson 14.12 it was forbidden. *Here it is allowed.* The price was paid in Step 1, when we said what we believe before the data.

### Step 4: A belief is worth a number of guests

"All p are equally likely", did you really believe that? You know guest houses. In most of them eight of ten guests are happy, and only in few it is fewer than six.

One can say this as if one had already seen guests. A belief that is worth *a happy and b unhappy guests* has the density $$p^{a-1}(1-p)^{b-1}$$ and the mean a/(a + b). It is written Beta(a, b). The flat one is Beta(1, 1). For houses in general take Beta(8, 2): mean 0.8, and the scatter is about 0.12.

If now k happy and m unhappy guests come, the powers add up:

$$\text{Beta}(a,\,b)\;\to\;\text{Beta}(a+k,\;b+m)$$

*That is the whole calculation. You add what you have seen to what you believed.*

- The Lantern: Beta(13, 2), mean 13/15 = 0.867.
- The Harbour: Beta(188, 22), mean 188/210 = 0.895.

The new mean is a mixture of the old mean and the share that was seen. The prior is worth a + b = 10 guests. Against 5 guests that is much, against 200 it is little. Hence the most useful habit of this lesson: **calculate with two different priors.** If both give the same answer, nobody has to argue about them. If not, you have learned something too: *the data are too few to decide.* For our two houses the answer hardly moves. With the flat prior the Lantern was the better house with 48 per cent, with Beta(8, 2) it is 44. (You can draw this number with the last program of this page.) So the Harbour, both times, and both times not by much.

{% include viz.html type="function-plot" family="belief" %}

*Try it:* start with 5 happy guests and none unhappy. Then give the prior 20 happy and 20 unhappy guests. The mean falls from 0.86 to 0.56. Do the same with 180 happy and 20 unhappy guests. How far does the last curve move now?

### Step 5: The same with bells

Many quantities are not shares but numbers, and the errors are bells. A lake has 20 °C in July, give or take 3. A cheap sensor with an error of 2 shows 26. What do you believe? (This was problem 7 in lesson 14.8. There it was a slice.)

Now it is prior times likelihood. Two bells are multiplied, and the result is again a bell. Its rule is short if one uses 1/σ², which is called the **precision**:

- *Precisions add.* 1/9 + 1/4 = 13/36, so σ² = 36/13 and σ = 1.7.
- *The mean is a mixture with the precisions as weights.* (4 · 20 + 9 · 26)/13 = 24.2 °C.

It is the same picture as with the guests. *What you believed before counts like one more measurement.* And after each piece of news the posterior becomes the prior for the next one. Thus a phone knows where it is, and a rocket too: each second a belief, a measurement, a new belief.

{% include figure.html name="bi-bells" caption="Prior, measurement and posterior for the lake. The posterior is narrower than both and lies between them." %}

### Step 6: What a prior can destroy

**A zero stays a zero.** Whoever gives a world the chance 0 can never be convinced of it, whatever the data say, for 0 times anything is 0. So give every world that is not impossible at least a little.

**Flat does not mean "I know nothing".** A flat prior for p says that p = 0.3 is as plausible as p = 0.0003. For guests that may do. For accidents it is absurd (Example 3).

**The prior must be older than the data.** Whoever looks at the data and then chooses a prior that fits has used the same news twice.

And there is one test for any prior that costs nothing: *ask what it predicts before the first data*. If you would laugh at the prediction, change the prior.

### Step 7: Two schools

In lesson 14.13 two people had 9 of 12 right, one with the plan "twelve glasses", the other with the plan "until the third mistake". The p-values were 0.073 and 0.033. The likelihood is the same in both cases, up to a constant. *So the posterior is the same as well.* The plan plays no part.

Who is right? They answer different questions. A p-value says how often a *method* raises a false alarm, and for that it matters what one would have done otherwise. A posterior says what to believe about *this* case, and for that one needs a prior. If you control a thousand deliveries, the first question is yours. If you need a bed tonight, it is the second. A good report gives the likelihood in a form that lets both schools go on.

## Where the formula comes from

**The area, without integration.** The idea is from Thomas Bayes, a clergyman whose essay appeared in 1763, after his death. Throw n + 1 balls on a line from 0 to 1, each anywhere, independently. The first ball marks the place p. Every other ball that lies to the left of it is a hit.

If p is known, each of the n balls is a hit with the chance p. So the chance of k hits, with p averaged over all places, is

$$\binom nk\int_0^1p^k(1-p)^{n-k}\,dp$$

But one can also count differently. *All n + 1 balls are of the same kind.* The first one is as likely to be the leftmost as the second from the left, and so on. So the number of balls to its left is 0, 1, …, n with the same chance, 1/(n + 1) each. Put both together:

$$\begin{aligned} \int_0^1p^k(1-p)^{n-k}\,dp &= \frac1{(n+1)\binom nk} \\[4pt] &= \frac{k!\,(n-k)!}{(n+1)!} \end{aligned}$$

{% include figure.html name="bi-balls" caption="Eight balls on a line. The first one marks p, and the five to its left are hits. For the next ball there are nine gaps, and six of them lie to the left of p." %}

**The mean.** Now throw one more ball. The n + 1 balls leave n + 2 gaps, and by the same argument the new ball falls into each of them with the same chance. To the left of the marker there are k + 1 gaps. So the next one is a hit with the chance (k + 1)/(n + 2). *Here stand the two mysterious numbers: they are a gap that is always there, on each side.*

**A chance by hand.** If k of the other n balls lie to the left of the marker, p is number k + 1 from the left among n + 1 balls. It lies beyond x exactly if at most k of the n + 1 balls lie below x:

$$P(p>x)=P(\text{at most }k\text{ hits in }n+1)$$

On the right each try has the chance x. So a question about a curve becomes a sum of binomial terms. For the Lantern: p > 0.8 means at most 5 hits in 6 with 0.8 each, so 1 − 0.8⁶ = 0.74.

**The mixture.** For the prior Beta(a, b) the new mean is (a + k)/(a + b + n). Write w = (a + b)/(a + b + n). Then

$$\frac{a+k}{a+b+n}=w\cdot\frac a{a+b}+(1-w)\cdot\frac kn$$

With growing n the weight w goes to 0. *The data win in the end, if the prior has given the truth a chance.*

**Two bells.** In the exponents stand −(x − m)²/(2τ²) for the prior and −(x − y)²/(2σ²) for the measurement. Their sum is again a parabola in x, so the product is again a bell. The number in front of x² is −½(1/τ² + 1/σ²), and that is the new precision. The top lies where the derivative is zero:

$$\frac{x-m}{\tau^2}+\frac{x-y}{\sigma^2}=0$$

Solve for x and you have the mixture with the precisions as weights.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** After = before times likelihood, made to have the area 1. For shares: *add the hits to a and the misses to b*, the mean is a/(a + b), and the flat start is one hit and one miss. For bells: *precisions add, and they are the weights*. The top of the hill with a flat prior is the maximum likelihood, the balance point is the chance for the next case. And always: what does the prior say before the data, and does another prior change the answer?
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Twenty solar lamps

**Asked.** A village buys solar lamps from a new workshop. According to the contract at most ten per cent of the lamps may fail in the first year. Of the first 20 lamps 3 have failed. From many other workshops one knows: on the average five per cent fail, and for most of them it is between one and twelve per cent. Should the village complain?

**Plan.** Let p be the share that fails. Write the experience as a beta prior. Add the data. Then find the mean and the chance that p lies above 0.10. The last one is a binomial sum.

**Work.** *The prior.* A mean of 0.05 needs a/(a + b) = 0.05. Beta(2, 38) does this, and nine tenths of it lie between 0.9 and 11.6 per cent. So the experience is worth 40 lamps.

*After the data:* Beta(2 + 3, 38 + 17) = Beta(5, 55). The mean is 5/60 = 0.083.

*The chance for p > 0.10.* In terms of balls: 59 balls, the marker is the fifth from the left. So at most 4 hits in 59 tries with 0.1 each:

$$\begin{aligned} &0.002+0.013+0.042 \\[2pt] &\quad{}+0.089+0.139=0.285 \end{aligned}$$

*And with a flat prior?* Beta(4, 18), mean 4/22 = 0.18. At most 3 hits in 21 tries: 0.109 + 0.255 + 0.284 + 0.200 = 0.848.

**Close.** Maximum likelihood says 3/20 = 15 per cent, "complain". With our experience the workshop has broken the contract with a chance of 29 per cent only, with the flat prior with 85. *The two priors disagree, and so 20 lamps do not decide.* That is the result. The village should not complain yet, and it should not be calm either. It should test forty more.

### Example 2: Your move. How high is the hut?

A group walks in fog. From the map and the walking time it believes that it is at a height of 1,840 m, with an error of 30 m. The barometer says 1,900 m, with an error of 20 m.

- (a) Where are they, and how sure is it?
- (b) For a moment the phone gets a satellite signal: 1,870 m, with an error of 10 m. And now?
- (c) Would the order of the three have mattered?
- (d) Suppose the barometer had said 2,100 m. What would the rule say, and what do you say?

<details class="check" markdown="1">
<summary>Part (a): two sources</summary>

The precisions are 1/900 and 1/400. As weights take 4 and 9 (times 1/3,600). The mean is (4 · 1,840 + 9 · 1,900)/13 = 1,881.5 m. The new variance is 3,600/13 = 277, so σ = 17 m.

</details>

<details class="check" markdown="1">
<summary>Part (b): a third one</summary>

The posterior is the new prior, with the weight 13. The signal has 3,600/100 = 36. So (13 · 1,881.5 + 36 · 1,870)/49 = 1,873 m, and σ = √(3,600/49) = 8.6 m.

</details>

<details class="check" markdown="1">
<summary>Part (c): the order</summary>

No. In the end all three stand there with their weights 4, 9 and 36. A product does not ask for the order.

</details>

<details class="check" markdown="1">
<summary>Part (d): when the sources contradict each other</summary>

The rule would say (4 · 1,840 + 9 · 2,100)/13 = 2,020 m ± 17 m. *That is a place where neither of the two sources sees the group, and the rule is as sure as before.* But the two differ by 260 m, and their difference has only an error of √(900 + 400) = 36 m. That is 7 errors. One of the two is broken. The width of the posterior does not notice this, so you must. Compare before you mix.

</details>

### Example 3: Off the usual path. The new cable car

**Asked.** A new cable car has made 500 trips without an accident. How likely is an accident on the next trip?

**The wrong turn.** "I know nothing about this cable car, so I take a flat prior. With 0 accidents in 500 trips the chance for the next one is (0 + 1)/(500 + 2), about 0.002."

**What went wrong.** The cable car makes 100 trips a day. So one would expect an accident every five days. No one would get on, and no authority would allow it. The error is not in the calculation. *The flat prior is not modest. It is a very strong claim.* It says that among all new cable cars one half has an accident on more than every second trip.

**How to notice.** Ask the prior for a prediction *before* the first trip. Beta(1, 1) says 1/2 for the first trip. Would you have said that? If not, it was not your prior.

**The right way.** You know a lot: thousands of other cable cars. Suppose that in such machines one serious accident comes on five million trips. A prior with this mean, which leaves much open, is Beta(1, 5,000,000). (Its mean is one in five million, and it still holds one tenth or three times of this for quite possible.) After 500 trips it becomes Beta(1, 5,000,500). *Nothing has changed.*

**Close.** Is it bad that the data say nothing? No, that is the truth about them. 500 trips without an accident exclude that p is one in a hundred, since 0.99⁵⁰⁰ = 0.007. They cannot tell one in ten thousand from one in five million, for in both worlds 500 trips nearly always go well (0.95 and 1.00). *About rare things few data are silent, and then everything comes from the prior.* So for such questions look at the prior first, at its reasons, and at the design of the machine, and not at the list of trips.

## What people get wrong

**Taking the share for the truth when the data are few.** Every list that is sorted by share begins with small numbers. *How to notice:* the best of the list have one, two or five judgements.

**Taking the top of the hill for the whole hill.** *How to notice:* a decision is taken with one number, and nobody asks what happens if p is a little smaller.

**Believing that flat is neutral.** *How to notice:* ask what the prior predicts before the first data, and whether you would bet on it.

**Using the same news twice.** *How to notice:* the prior comes from the same table as the data, or it was chosen after a look at them.

**Selling a posterior without its prior.** "With 95 per cent" is then a sentence without a subject. *How to notice:* the report does not say which prior was used, and what comes out with another one.

**Mixing two sources that contradict each other.** *How to notice:* the prior and the likelihood hardly overlap. The posterior is narrow and lies where neither of them is.

**Counting one source as two.** Two apps that use the same weather service are one source. *How to notice:* ask where each number comes from.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Take the flat prior.

- (a) You have seen 0 hits in 3 tries. Give the posterior, its top and its mean.
- (b) The same for 7 hits in 10 tries.
- (c) The same for 70 hits in 100 tries. What has changed?
- (d) How likely is p > 0.5 in case (a), and how likely in case (b)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Beta(1, 4). Its top is at 0, its mean at 1/5 = 0.2.

(b) Beta(8, 4). The top is at 0.7, the mean at 8/12 = 0.67.

(c) Beta(71, 31). The top is again at 0.7, the mean at 71/102 = 0.70. The two have come together, and the curve is much narrower.

(d) Count balls. (a) p > 0.5 means at most 0 hits in 4 tries with a half: 1/16 = 0.06. (b) At most 7 hits in 11: 1 − (165 + 55 + 11 + 1)/2,048 = 0.89.

**Check.** (a) directly: the density is 4(1 − p)³, and its area from 0.5 to 1 is 0.5⁴ = 1/16.

**Answer:** (a) Beta(1, 4), 0, 0.2. (b) Beta(8, 4), 0.7, 0.67. (c) Beta(71, 31), 0.7, 0.70. (d) 0.06 and 0.89.

</details>

**2.** True or false?

- (a) With a flat prior the top of the posterior is the maximum likelihood.
- (b) With a beta prior the posterior mean of a share lies between the prior mean and the share that was seen.
- (c) If the data come in two portions, the result depends on which one is used first.
- (d) A narrow posterior is close to the truth.
- (e) With very many data the prior does not matter any more, whatever it was.
- (f) A credible interval of 95 per cent and a net of 95 per cent say the same.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. Multiplying by a constant does not move a top.

(b) True. It is a mixture with the weights w and 1 − w. (For other priors it can be false. Take only two worlds, 0.2 and 0.9, equally likely. The prior mean is 0.55. After 6 hits in 10 the weights are 0.33 and 0.67 and the mean is 0.67, which is more than both 0.55 and 0.60.)

(c) False. The likelihoods are multiplied, and a product does not ask for the order.

(d) False. It is only sure of itself. If the model or the prior is wrong, it is narrow at the wrong place.

(e) False. It holds for a prior that has given the truth a chance. A zero stays a zero.

(f) False. The first is a statement about the truth, given these data and this prior. The second is about the method, over many throws. With many data the two often have nearly the same numbers.

**Check.** For (b) with the Lantern: 0.8 < 0.867 < 1.

**Answer:** (a) true, (b) true, (c) false, (d) false, (e) false, (f) false.

</details>

**3.** Swifts nest under a roof, one pair, two or three. From other years you take the chances 0.5, 0.3 and 0.2. A pair brings food three times in 20 minutes on the average, at random moments. You count for 20 minutes and see 5 arrivals.

- (a) What are the chances now?
- (b) You count for another 20 minutes and see 7. And now?
- (c) What would the calculation say if there were in truth four pairs?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The number of arrivals is Poisson with the mean 3, 6 or 9. For 5 arrivals: 0.101, 0.161, 0.061. Times the prior: 0.0504, 0.0482, 0.0121. The sum is 0.1107. So 0.46, 0.44 and 0.11.

(b) For 7 arrivals: 0.0216, 0.1377, 0.1171. Times the chances from (a): 0.0098, 0.0599, 0.0129. The sum is 0.0826. So 0.12, 0.73 and 0.16. Two pairs are the best guess.

(c) It would never say four. Four pairs had the prior 0. With more and more counts it would say "three" with a chance close to 1. *It is sure, and it is wrong.* So one should compare: do the counts fit the best world at all? With 12 arrivals each time they do not fit a mean of 9.

**Check.** In one step: 12 arrivals in 40 minutes with the means 6, 12, 18 give 0.0113, 0.1144, 0.0368. Times the prior: 0.0056, 0.0343, 0.0074. Divided by the sum 0.0473: 0.12, 0.73, 0.16. The same.

**Answer:** (a) 0.46, 0.44, 0.11. (b) 0.12, 0.73, 0.16. (c) "Three", with great certainty.

</details>

**4.** Somebody takes a coin from their pocket. Your prior is worth 1,000 throws, Beta(500, 500).

- (a) It shows heads in 60 of 100 throws. What is the mean of your posterior? What would it be with a flat prior?
- (b) And with 600 of 1,000?
- (c) What does the prior say in words? For which object would you not use it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 560/1,100 = 0.509. With the flat prior 61/102 = 0.598.

(b) 1,100/2,000 = 0.55. With the flat prior 601/1,002 = 0.600. *But compare before you mix, as in Example 2.* The prior says 0.500 with an error of 0.016, the data say 0.600 with an error of 0.015. They differ by 0.1, and the error of this difference is 0.022. That is 4.5 errors. So 0.55 is a place where neither of the two sees the coin. Better doubt that this is one of the coins from which the prior came.

(c) "Coins are nearly fair. I have seen many, and before I believe the opposite I want to see a lot." For a drawing pin or a bottle top you have no such experience. There a prior worth two or five throws is enough.

**Check.** In (b) prior and data have the same weight, so the mean must be in the middle of 0.5 and 0.6.

**Answer:** (a) 0.509 and 0.598. (b) 0.55 and 0.600. (c) A strong belief in fair coins. Not for a drawing pin.

</details>

**5.** A new train line was on time on its first four days. Take the flat prior.

- (a) How likely is it that it is on time tomorrow?
- (b) How likely is it that it is on time on *both* of the next two days? Why is that not the square of (a)?
- (c) How likely is it that it is on time on all of the next 100 days? What comes out if you put the mean of p into p¹⁰⁰?
- (d) In Step 3 stands the product 181/202 · 182/203 · … · 186/207. Explain it.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (4 + 1)/(4 + 2) = 5/6 = 0.83.

(b) If tomorrow is on time, there will be 5 of 5, and the next chance is 6/7. So 5/6 · 6/7 = 5/7 = 0.714. The square is 0.694. The two days are not independent for you: a good day tomorrow is also news about the line.

(c) 5/6 · 6/7 · 7/8 · … · 104/105. Everything cancels except 5/105 = 0.048. With the mean one gets 0.833¹⁰⁰ = 0.00000001. *The difference is enormous.* The small number is right for a line of which one *knows* that p = 0.833. Here it may well be that p is 0.99 or more.

(d) E(x⁶) is the chance that the next six guests of the Harbour are all happy. One after the other: 181/202, then 182/203, and so on. No integral is needed.

**Check.** (c) with an integral: the density is 5p⁴, and 5 times the area below p¹⁰⁴ is 5/105.

**Answer:** (a) 0.83. (b) 0.714; a good day is news. (c) 0.048 against 0.00000001. (d) Six happy guests in a row.

</details>

### In the wild

**6.** Two cough syrups. Of three people who took A all three were well after a week, of three who took B two were. Take flat priors.

- (a) How likely is it that A is the better one?
- (b) A lot had decided who gets which. How often would the split be 3 against 2 or more extreme in this direction, if both are equally good? (Five of the six people became well.)
- (c) Which number do you believe? What does the flat prior overlook?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two shares, each with its own posterior. The question is about both together.

(a) A is Beta(4, 1), so P(A lies below x) = x⁴. B is Beta(3, 2). E(x⁴) is the chance of four hits in a row: 3/5 · 4/6 · 5/7 · 6/8 = 3/14 = 0.214. So A is better with 0.786.

(b) One person did not become well. This person was in group B with the chance one half. So p = 0.5. *The data say as good as nothing.*

(c) Both calculations are right. The 0.786 comes from one person. It sounds large because the flat priors treat A and B as total strangers, of which one may cure nobody and the other everybody. In truth most cough syrups are nearly the same. A prior that says so (both shares are near a common value) brings the result close to one half. *A large chance from few data is a question to the prior.*

**Check.** By symmetry the flat priors alone give 0.5 for "A is better". One person has made 0.786 out of it.

**Answer:** (a) 0.786. (b) 0.5. (c) Hardly any evidence; the prior forgets that medicines resemble each other.

</details>

**7.** A list shows the best penalty takers of a league. In this league a penalty goes in with 75 per cent on the average. The players differ, and experience says: the prior is worth 30 penalties, Beta(22.5, 7.5).

| player | goals | tries | share |
| --- | --- | --- | --- |
| Ade | 1 | 1 | 1.00 |
| Bo | 9 | 10 | 0.90 |
| Cleo | 170 | 200 | 0.85 |
| Dani | 45 | 60 | 0.75 |

- (a) Find the four posterior means and sort again.
- (b) By how much is each one pulled towards 0.75? What does the pull depend on?
- (c) What has this to do with the speed cameras of [lesson 14.14](/math/probability-and-statistics/regression/)?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Shares with very different numbers of tries stand in one list. The ones with few tries are at the ends.

(a) Ade 23.5/31 = 0.758. Bo 31.5/40 = 0.788. Cleo 192.5/230 = 0.837. Dani 67.5/90 = 0.75. The new order is Cleo, Bo, Ade, Dani.

(b) The pull is the weight w = 30/(30 + n) times the distance from 0.75. Ade: 30/31 of the way back. Bo: 3/4. Cleo: 30/230, so 13 per cent. Dani stands at the mean already.

(c) It is the same thing. Whoever is at the top of a list owes a part of it to luck. *Regression to the mean says that the next result will be lower, and the prior says by how much.*

**Check.** Bo: 0.90 − 0.75 · 0.15 = 0.7875. ✓

**Answer:** (a) 0.837, 0.788, 0.758, 0.75: Cleo, Bo, Ade, Dani. (b) 97, 75, 13 per cent of the distance. (c) The same way back.

</details>

**8.** The number of accidents at a crossing in one year is Poisson with a mean λ that belongs to the crossing. Over all crossings of the city λ has the density λ³$$e^{-\lambda }$$/6. (Its mean is 4 and its variance 4.)

- (a) A crossing had k accidents. Show that the posterior is $$\lambda^{3+k}$$ · $$e^{-2\lambda }$$, up to a constant.
- (b) The mean of a density $$\lambda^{m-1}$$ · $$e^{-c\lambda }$$ is m/c. What do you expect for next year after k accidents?
- (c) What does this give for k = 11, and what for k = 0?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A count with a hidden mean, and a prior for that mean from all other crossings.

(a) The likelihood is $$e^{-\lambda}\lambda^k/k!$$. Times the prior: the powers add to 3 + k and the exponents to −2λ. The rest are constants.

(b) m = 4 + k and c = 2. So (4 + k)/2 = 2 + k/2. *It is exactly half way between the mean 4 and the k that was seen.*

(c) 7.5 and 2. This is the regression line of lesson 14.14, now without any line. And a crossing without a single accident is not safe. It had luck.

**Check.** The prior is worth c = 1 year of experience with 4 accidents. One year of data has the same weight, and hence the middle.

**Answer:** (a) As shown. (b) 2 + k/2. (c) 7.5 and 2.

</details>

**9.** In lesson 14.13 Kim had 8 of 10 glasses right, and the p-value was 0.055. Compare two worlds. In the boring one p = 1/2. In the other one Kim tastes something, and p lies anywhere between 1/2 and 1, with a flat prior there.

- (a) How likely are 8 of 10 in the boring world?
- (b) How likely are they in the other one, on the average over its p? (Use: over the whole range from 0 to 1 the average is 1/11, and of this 0.967 belong to p > 1/2.)
- (c) By which factor do the odds change? If you gave Kim 1 : 9 before, what do you give now?
- (d) Compare this with the p-value.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two worlds, one of which is a whole range. Its likelihood is an average.

(a) 45/1,024 = 0.044.

(b) The area from 1/2 to 1 is 0.967/11 = 0.0879. The prior there has the height 2, so 0.176.

(c) 0.176/0.044 = 4. The odds become 4 : 9, a chance of 31 per cent.

(d) "p = 0.055" sounds like 18 : 1 against luck. With the flat prior of this problem the data speak only 4 : 1. And no other prior helps much. Not even the world that fits best, the one in which Kim is right in 0.8 of all glasses, does much more: 45 · 0.8⁸ · 0.2² = 0.302, so 6.9 : 1. *This is the most that 8 of 10 can ever say.* The p-value looks stronger because it counts also what would have been even more extreme.

**Check.** The 0.967 with balls: at most 8 hits in 11 tries with a half, 1 − (55 + 11 + 1)/2,048 = 0.967.

**Answer:** (a) 0.044. (b) 0.176. (c) 4, so 4 : 9 or 31 per cent. (d) The evidence is much weaker than 0.055 sounds.

</details>

**10.** The taxis of lesson 14.11 again. You have seen eight numbers, and the largest is 388. The city has N taxis. Treat N as a continuous number and take a flat prior.

- (a) Show that the posterior is 1/N⁸ for N ≥ 388, up to a constant, and 0 below.
- (b) Show that P(N > x) = (388/x)⁷. Find the place where only 5 per cent are left.
- (c) Where are the top and the middle (half of the area on each side)?
- (d) You have seen only *one* taxi. What happens now, and what does it tell you?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The likelihood of 14.11 was a hill with a steep left side. Now make its area 1.

(a) Each number has the chance 1/N, and there are eight. (Strictly the eight taxis were different ones, and 14.11 had 1 divided by "N choose 8". That is N(N − 1) … (N − 7) in place of N⁸. For N above 388 it makes hardly any difference: it moves the two places below by 1 and by 2.) If N were smaller than 388, that number could not have been seen.

(b) The area from x on is x⁻⁷/7, and the whole area is 388⁻⁷/7. The quotient is (388/x)⁷. It is 0.05 for x = 388 · $$20^{1/7}$$ = 595.

(c) The top is at 388, and that is the maximum likelihood: the city has no taxi with a number above the largest one that you have seen. The middle: x = 388 · $$2^{1/7}$$ = 428.

(d) Then the density is 1/N, and its area does not end (lesson 10.10). There is no posterior. *A flat prior over all numbers without an end is no distribution, and sometimes that takes its revenge.* One needs a prior that says something about cities, for example that a million taxis are less likely than a thousand.

**Check.** The good recipe of 14.11, one more gap, gave 435.5. The city had 431 taxis. Both lie next to the middle.

**Answer:** (a) As shown. (b) 595. (c) 388 and 428. (d) No posterior without a real prior.

</details>

### Stretch

**11.** Show that with many data the posterior of a share is nearly a bell.

- (a) Take the logarithm of $$p^k(1-p)^{n-k}$$ and find its second derivative at the top q = k/n.
- (b) Read off the σ of the bell that has the same curvature.
- (c) Compare for the Harbour: middle 95 per cent of the bell, of the posterior (0.851 to 0.934), and the net of lesson 14.12.
- (d) Do the same for the Lantern. What goes wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) k ln p + (n − k) ln(1 − p). The second derivative is −k/p² − (n − k)/(1 − p)². At p = q it is −n/q − n/(1 − q) = −n/(q(1 − q)).

(b) A bell has the second derivative −1/σ² in the logarithm. So σ = √(q(1 − q)/n). This is the standard error that you know.

(c) √(0.09/200) = 0.0212. So 0.9 ± 0.042, from 0.858 to 0.942. That is the bell and also the net: with many data both schools write the same numbers. The posterior lies a little lower, from 0.851 to 0.934, for two reasons. It has pretended one guest more of each kind, and that moves the mean from 0.900 to 0.896. And its hill is not quite a bell yet: near the wall at 1 it falls more steeply on the right than on the left.

(d) q = 1, so σ = 0. The top lies at the edge, and there the curve is not flat. No bell fits.

**Check.** The exact σ of Beta(181, 21) is √(0.896 · 0.104/203) = 0.0214.

**Answer:** (a) −n/(q(1 − q)). (b) √(q(1 − q)/n). (c) 0.858 to 0.942, as the net. (d) It says "certainly 1", which is nonsense.

</details>

**12.** Is a credible interval right in 95 of 100 cases? Suppose that for each house p is drawn from the prior, and then the guests are drawn with this p. You calculate a range with a posterior chance of 95 per cent.

- (a) Show that over all houses together the range catches the true p in 95 of 100 cases.
- (b) Is this also true for all houses with p = 0.5, taken alone?
- (c) What happens if you calculate with a prior that is not the one from which the houses come?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Sort the houses by their data. Take all houses with the same data, for example 5 of 5. By Bayes' rule their true p are distributed like the posterior. That is what the posterior *is*. So the range catches 95 of 100 among them. As this holds in each group, it holds for all together.

(b) No. For the houses with p = 0.5 the prior pulls towards its own mean, 0.8 for example, and always in the same direction. Among them the range will catch less often. In return it catches more often than 95 per cent elsewhere. *It is right on the average over the prior, and the net is right for every single p.* That is the difference between the two schools in one sentence.

(c) Then the groups of (a) are not distributed like your posterior. The promise is lost. With many data the damage is small, with few it can be large.

**Check.** The most extreme prior: it is 0 everywhere except in a small range. Then your range always lies inside it. If the true p of a house lies outside, the range never catches it.

**Answer:** (a) Group the houses by their data. (b) No, only on the average over the prior. (c) The promise is lost.

</details>

**13.** A slope with a prior. You believe that y = βx + noise, with σ = 1. Before the data β is a bell around 0 with the scatter τ. The data are (1, 2.1), (2, 3.9), (3, 6.3).

- (a) Show that the top of the posterior minimises Σ(y − βx)² + λβ² with λ = σ²/τ².
- (b) Find the formula for the best β, and the value for τ = 1. Compare with least squares.
- (c) What happens for a very large and for a very small τ?
- (d) In a neural network with a million weights one adds λ times the sum of the squares of all weights to the error. What does one believe?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The logarithm of prior times likelihood is −Σ(y − βx)²/(2σ²) − β²/(2τ²), up to a constant. Multiply by −2σ²: a maximum becomes a minimum, and Σ(y − βx)² + (σ²/τ²)β² remains.

(b) The derivative is −2Σx(y − βx) + 2λβ = 0, so β = Σxy/(Σx² + λ). Here Σxy = 2.1 + 7.8 + 18.9 = 28.8 and Σx² = 14. Least squares: 28.8/14 = 2.06. With λ = 1: 28.8/15 = 1.92.

(c) For a large τ λ goes to 0, and one has least squares: a flat prior. For a small τ λ becomes very large and β goes to 0: whoever is sure of 0 does not let the data talk.

(d) That each weight is a bell around 0: large weights are unlikely. You have seen this as *ridge regression* and as *weight decay*. It is not a trick, it is a prior.

**Check.** With precisions: least squares has the precision Σx²/σ² = 14, and the prior has 1. The mixture is (14 · 2.057 + 1 · 0)/15 = 1.92. ✓

**Answer:** (a) As shown. (b) Σxy/(Σx² + λ), 1.92 in place of 2.06. (c) Least squares, and 0. (d) That large weights are unlikely.

</details>

## In a paper

Olivier Chapelle and Lihong Li, "An empirical evaluation of Thompson sampling", Advances in Neural Information Processing Systems 24 (2011). The authors worked at a large web company and had to choose, millions of times a day, which advertisement or which news to show. An old idea of William Thompson from 1933 helped them. It is the question of the two guest houses, asked not for one night but for thousands.

**The dilemma.** Whoever always takes the house with the best mean never learns whether the other one is better. Whoever tries around pays for it with bad nights. In the paper each possibility is called an *arm*, after the arm of a slot machine, and what is lost against always taking the best arm is the **regret**.

**The idea.** "The idea of Thompson sampling is to randomly draw each arm according to its probability of being optimal." That sounds difficult and is very simple. For each arm draw *one* number from its posterior. Take the arm with the largest number. Look at what happens, and add 1 to its hits or to its misses. That is all of **Thompson sampling**.

**Count along.** Lantern Beta(6, 1), Harbour Beta(181, 21). You draw for instance 0.93 and 0.89, and send the guest to the Lantern. The guest is unhappy: Beta(6, 2), mean 0.75. From now on the Lantern wins the draw less often. In the long run the better house gets nearly all guests, but the other one is never quite forgotten, *as long as there is doubt about it*. The doubt itself decides how often something is tried.

**Work it.**

- (a) Three arms, flat priors. The first had one hit, the second has not been tried, the third had two misses. How likely is each of them to be chosen next?
- (b) A theorem of Lai and Robbins speaks about methods that do well whatever the shares are. None of them can make the regret after T rounds grow more slowly than ln T times the sum of (q − p)/D(p, q) over all arms that are not the best. Here q is the share of the best arm, p that of the other one, and D(p, q) = p ln(p/q) + (1 − p) ln((1 − p)/(1 − q)). (You will understand this D in lesson 14.16.) In a simulation of the paper there are ten arms, the best with 0.5 and the others with 0.4. Find the sum. How much is that between T = 100 and T = 1,000,000?
- (c) In the paper this bound is drawn as a straight line. For the case of (b) it starts at 0 for T = 100, and measured with a ruler it reaches about 455 at T = 1,000,000. Compare.
- (d) The authors also try to make a posterior narrower or wider: they divide both numbers of Beta(a, b) by α. Show that the mean stays. What happens to the variance ab/((a + b)²(a + b + 1))? Try a = b = 5 and α = 1/2.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The posteriors are Beta(2, 1), Beta(1, 1) and Beta(1, 3), with the densities 2x, 1 and 3(1 − x)². An arm wins with x if both others lie below x. The areas on the left of x are x², x and 1 − (1 − x)³.

Third arm: ∫3(1 − x)² · x² · x dx = 3 · 3!2!/6! = 0.05. Second arm: ∫x²(1 − (1 − x)³) dx = 1/3 − 2!3!/6! = 0.317. First arm: the rest, 0.633.

*The arm that has not been tried gets a third of the chances, the one with two misses still a twentieth.*

(b) D(0.4, 0.5) = 0.4 ln 0.8 + 0.6 ln 1.2 = −0.08926 + 0.10939 = 0.02013. Each of the nine wrong arms gives 0.1/0.02013 = 4.97, together 44.7. From 100 to 1,000,000 ln T grows by ln 10,000 = 9.21. So the bound rises by 412.

(c) 455/412 = 1.10. That is 10/9. *The line is as steep as if ten arms had been counted in place of nine.* The paper does not say how it was drawn, so this is a conclusion from the ruler. But it fits: the sum in the paper runs over all arms, also over the best one, for which the quotient is 0/0. A program must put something there, and the right thing is 0, for the best arm costs nothing.

(d) The mean a/(a + b) does not change, since α cancels. In the variance ab/(a + b)² stays, and only a + b + 1 becomes (a + b)/α + 1. For large a + b the variance gets the factor α. For the example: Beta(5, 5) has 0.0227 and Beta(10, 10) has 0.0119. The factor is 0.52.

</details>

{% include figure.html name="bi-arms" caption="The three posteriors of part (a). A draw from the flat one can always be the largest. A draw from the one that falls hardly ever is." %}

**What came out.** The next numbers come from another simulation. There one of the ten arms disappears now and then, on the average after 1,000 rounds, and a new one takes its place. So the learning never ends, and the losses are much larger than in (b). With one round of news after each choice the regret after a million rounds was 9,105 for Thompson sampling and 24,145 for a good method that always takes the arm with the highest upper limit. If the news came only after every 1,000 rounds, it was 59,256 and 226,220. The reason is easy to see. The second method is a calculation without chance. While no news comes in, it has no reason to change its mind, and it goes on with the same arm. Thompson sampling throws dice, and so it spreads its attempts by itself. In the test with advertisements (the visits were real, the clicks were simulated) it lost 3.81 per cent of the possible clicks, always taking the best mean lost 5.00, and choosing by chance 31.95. With every σ halved Thompson sampling lost only 3.72.

**Read closely.** Three things.

*The line that is too steep.* You have found it in (c). In the picture with ten arms and shares of 0.5 and 0.48 it is the same: the line climbs by about 575 for each factor of ten in T, and the formula with nine arms gives 518. In the text stands that the slopes of the curves "are close to the optimal constants given by the lower bound". That remains true. But whoever measures the curve against the line measures against the wrong line. And one more thing about this picture: in the lower two plots the curve lies *below* the "lower bound". That is allowed. The theorem speaks only about the slope for very large T, and the authors say that they have moved the line up or down.

*The exponent.* The paper says that dividing by α multiplies the variance "by a factor close to α²". You have calculated it in (d): it is α. The σ gets the factor √α. In the next section α means something else: there the σ of each bell is multiplied by α, and then the variance really gets α². So α = 0.5 there is as narrow as α = 0.25 here. The authors write that the second experiment "confirms the results of the previous section". The direction, yes. *But the same letter is not the same knob.*

*What a simulation can show.* The authors conclude that "in these simulations" the method "is asymptotically optimal". The first three words are honest, and one must not skip them when one quotes the rest. They have seen it in four pictures with 100 runs each. That is a good reason to look for a proof, and no proof. It was found one year later by others. A sentence about T without end cannot be read off from a picture that ends.

**Four things for a reader.** First, which prior was used, and what does it predict before the data? Second, what comes out with another one? Third, is the reported number the top, the mean or a range? Fourth, are the data so many that the prior does not matter? Then you can stop asking.

## In code

Optional. Nothing later depends on it.

The program knows five guest houses with the shares 0.90, 0.85, 0.80, 0.75 and 0.70, and sends 1,000 guests, one each night. It compares three rules: by chance, always the best mean, and Thompson sampling. It counts how many happy guests are lost against always the best house.

```python
"""Five guest houses, 1,000 nights: whom does one send where?"""
import random

SHARES = [0.90, 0.85, 0.80, 0.75, 0.70]   # the truth, known to nobody


def run(choose, nights, rng):
    """One town: happy guests lost against always the best house."""
    shares = rng.sample(SHARES, len(SHARES))   # the order is chance
    happy = [0] * len(shares)
    unhappy = [0] * len(shares)
    lost = 0.0
    for _ in range(nights):
        house = choose(happy, unhappy, rng)
        lost += max(shares) - shares[house]
        if rng.random() < shares[house]:
            happy[house] += 1
        else:
            unhappy[house] += 1
    return lost


def best_mean(happy, unhappy, rng):
    """The house with the largest posterior mean."""
    means = [(h + 1) / (h + u + 2) for h, u in zip(happy, unhappy)]
    return means.index(max(means))


def thompson(happy, unhappy, rng):
    """Draw a share from each posterior, take the largest."""
    draws = [rng.betavariate(h + 1, u + 1) for h, u in zip(happy, unhappy)]
    return draws.index(max(draws))


def by_chance(happy, unhappy, rng):
    return rng.randrange(len(happy))


if __name__ == "__main__":
    print("happy guests lost in 1,000 nights, 300 towns")
    print("rule          mean   worst town in ten")
    for rule in (by_chance, best_mean, thompson):
        rng = random.Random(1933)
        losses = sorted(run(rule, 1000, rng) for _ in range(300))
        mean = sum(losses) / len(losses)
        print(f"{rule.__name__:10s}{mean:8.1f}{losses[270]:12.1f}")
```

It prints:

```text
happy guests lost in 1,000 nights, 300 towns
rule          mean   worst town in ten
by_chance     99.9       102.7
best_mean     90.7       200.0
thompson      22.2        38.6
```

Always taking the best mean is hardly better than chance. Why? The first house that makes a few guests happy has a mean above 0.5, and a house that nobody has tried has exactly 0.5. So the others are never tried. In at least one town of ten all guests end in the worst house, 200 happy guests are lost, and *nobody ever notices it*. The rule that takes its own doubt seriously loses 22.

**Your turn.** Check the 48 per cent from Step 3 by drawing. Draw many times one share for the Lantern and one for the Harbour, and count how often the Lantern is ahead. Then calculate the product.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
rng = random.Random(1763)
N = 200_000
better = 0
for _ in range(N):
    lantern = rng.betavariate(6, 1)
    harbour = rng.betavariate(181, 21)
    better += lantern > harbour
print(f"drawn:   {better / N:.3f}")

product = 1.0
for i in range(6):
    product *= (181 + i) / (202 + i)
print(f"by hand: {1 - product:.3f}")
```

```text
drawn:   0.478
by hand: 0.478
```

If a posterior is too difficult for an integral, one can always draw from it and count. This is how it is done in practice, with thousands of unknown numbers at once.

</details>
