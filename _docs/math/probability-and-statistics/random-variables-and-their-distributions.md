---
title: "Random Variables and Their Distributions"
description: "A minibus has eight seats, one guest in five does not come, and so ten tickets are sold. On the average that is exactly right, and more than one day in three somebody is left standing. You learn to describe a number that depends on chance by the whole list of its values with their weights, and meet the four lists that turn up everywhere: yes or no, how many of n, how long until the first, how many in a day. And you learn to ask which of them fits, and when none does. In the paper the inventor of Bitcoin computes how long a seller must wait, takes one distribution for another, and is too optimistic by a factor of two."
level: Beginner
time: 4 h
math: true
prereqs:
  - /math/probability-and-statistics/conditional-probability-and-bayes-rule/
  - /math/advanced-algebra/binomial-theorem/
  - /math/exponentials-and-logarithms/the-number-e/
next:
  - /math/probability-and-statistics/expectation/
---

## The problem

A small company drives guests to a castle. The minibus has 8 seats, and it goes once a day. The tickets are cheap, so people are careless with them: one guest in five does not turn up. On most days the bus leaves with empty seats.

So the company sells more tickets than there are seats. How many? The manager calculates:

$$10 \cdot 0.8 = 8$$

Ten tickets, eight guests. It fits exactly.

After a month the complaints pile up. On 11 of 30 days there was somebody at the door with a valid ticket and no seat. "Bad luck," says the manager. "On the average it is right."

**Is it bad luck, or could one have known?**

"Eight on the average" is true. But nobody drives an average to the castle. On Monday nine come, on Tuesday six. To see what will happen the manager needs more than the one number 8. The manager needs *all the numbers that can come, and how often each of them does*.

## Building the idea

### Step 1: A number that depends on chance

Call the number of guests who turn up X. Before the day you do not know X. It can be 0, 1, 2 and so on up to 10. After the day it is a plain number.

Something like this is called a **random variable**: *a number that is fixed by the outcome of a chance experiment.* One writes it with a capital letter. The possible values get small letters. So P(X = k) is read "the probability that X has the value k".

You cannot say what X is. But you can say how likely each value is. The complete list of the values with their weights is called the **distribution** of X. The weights add up to 1, as always.

*Two random variables can have the same average and quite different distributions.* The manager looked at the average only. Everything that hurts is in the distribution.

The simplest one of all has two values. One guest comes (1) or does not come (0), with the weights p and 1 − p. It is named after Jacob Bernoulli, a **Bernoulli variable**. It is the brick from which the others are built.

### Step 2: How many of n?

Now ten guests. Each comes with p = 0.8, and none of them cares about the others. How likely is it that exactly 9 come?

Begin with one definite story. The first guest stays at home, and the nine others come. By the product rule this story has the weight

$$0.2\cdot0.8^9 = 0.02684$$

Another story: the second one stays at home. The factors come in another order, but the product is the same. How many stories are there with exactly 9 guests? As many as there are ways to choose the 9 from the 10. You know this number from [counting](/math/advanced-algebra/counting/): $$\tbinom{10}{9} = 10$$. The stories exclude each other, so add them:

$$P(X = 9) = 10\cdot0.02684 = 0.2684$$

And in general, for n independent tries with the same chance p:

$$P(X = k) = \binom nk\,p^k\,(1-p)^{n-k}$$

This is the **binomial distribution**. Read it in two parts: *how many stories, times the weight of one story.*

{% include figure.html name="rv-bus" caption="Ten tickets, each guest comes with 0.8. The average is 8, and 8 is also the most frequent number. But it comes on only three days in ten, and on 38 days of 100 more than 8 guests come." %}

For the bus: P(X = 10) = $$0.8^{10}$$ = 0.1074. So

$$P(X \ge 9) = 0.2684 + 0.1074 = 0.3758$$

*On 11 of 30 days somebody is left standing. That is no bad luck. That is the plan.* With 9 tickets it would be $$0.8^9$$ = 0.134, four days in a month. With 8 tickets it is 0, and the bus is full on only $$0.8^8$$ = 0.168 of the days. What is best is a question of money, and for that you need the next lesson. But now you know what you choose between.

### Step 3: How long until the first?

Another question, with the same bricks. A bus driver wants to buy a coffee and asks one guest after the other for change. Each has it with the chance p = 0.2. How many must be asked?

Let T be the number of the guest who has it. T = 3 means: no, no, yes. There is only one such story:

$$P(T = k) = (1-p)^{k-1}\,p$$

This is the **geometric distribution**. The weights are 0.2, 0.16, 0.128 and so on. Each is 0.8 times the one before, a geometric sequence. The *first* try is always the most likely one, however small p is. And there is no last value: T can be 100.

Often it is easier to ask how likely it is that you must go on. "T is larger than k" means that the first k tries have all failed:

$$P(T > k) = (1-p)^k$$

*Short, and nearly always what you want.*

Now suppose that five guests have said no. Must the sixth have it more easily now? No. The sixth knows nothing about the five. The chances for the rest of the way are exactly what they were at the start. One says that the distribution **has no memory**. Cut off the beginning of the picture, stretch what is left until the weights add up to 1, and you have the same picture again.

{% include figure.html name="rv-wait" caption="The chance that the first yes comes at try k, for p = 0.2. Given that five tries have failed, the rest has the same shape as the whole. Nothing is owed to you." %}

*Who has lost ten times is not "due".* But look at the condition too. It holds for tries that do not care about each other. A bulb that has burned for years, a car that does not start three times in a row, a person who has said no five times: in these cases the past does say something.

### Step 4: How many in a day?

The road to the castle is old. On the average it has 3 breakdowns a day. How likely is a day without any? And a day with 7?

Where are the n tries here? There are none. A breakdown can happen at any time. But you can *make* tries: cut the day into 1,440 minutes. In each minute there is a breakdown or none, and the chance is 3/1440, so that 3 come together on the average. Then no breakdown at all has the weight

$$\left(1 - \frac{3}{1440}\right)^{1440} = 0.0496$$

Two breakdowns in one minute were forbidden here. That is not quite right. So cut the day into seconds, or finer still. You know the limit from the [number e](/math/exponentials-and-logarithms/the-number-e/):

$$\left(1 - \frac3n\right)^n \;\longrightarrow\; e^{-3} = 0.0498$$

The other values can be found in the same way, and the proof stands below. With λ for the average number:

$$P(X = k) = \frac{\lambda^k}{k!}\,e^{-\lambda}$$

This is the **Poisson distribution**. (λ is the Greek letter lambda.) *Many chances, each of them tiny, none of them caring about the others.* Breakdowns in a day, misprints on a page, stars in a corner of the sky, requests to a server in a second, raisins in a bun. It has one parameter only. You do not have to know how many chances there were, or how small each one was. The average is enough.

A day with 7 breakdowns: $$\tfrac{3^7}{5040}e^{-3}$$ = 0.0216, about eight days a year.

{% include figure.html name="rv-strip" caption="A day as a strip. Each small cell gets an event with a tiny chance. The number of events in the whole strip is a Poisson variable. Notice how uneven real chance looks: there are long gaps, and there are pairs." %}

And if you ask about a week? Then λ is 21. About an hour? λ = 1/8, if all the hours of the day are alike. *The average grows with the time, and the shape follows from it.*

{% include viz.html type="function-plot" family="counts" %}

*Try it:* start with the bus, n = 10, p = 0.8, and the line at 9. Then sell one ticket less. After that hold n · p at 3: take n = 6 with p = 0.5, then n = 12 with p = 0.25, then n = 60 with p = 0.05. The dots are the Poisson distribution with the same average. When do the bars reach them?

### Step 5: Which one fits, if any?

Do not start with a formula. Ask four questions.

| you count | with an end? | distribution |
| --- | --- | --- |
| one yes or no | | Bernoulli |
| the yeses among n tries | at most n | binomial |
| tries until the first yes | no end | geometric |
| events in a time or a space | no end | Poisson |

If n is large and p is small, binomial and Poisson are nearly the same, and Poisson is easier.

Then comes the more important question: *is it true at all?* All four rest on two assumptions. Every try has the same chance. And no try cares about another.

Go back to the bus. People do not travel alone. Say that the ten tickets are held by five couples, and a couple comes together or not at all, with 0.8. How likely is it now that more than 8 come? Only if all five couples come:

$$0.8^5 = 0.328$$

The average is still 8. But now it is *two* people who are left standing. If one school class has all ten tickets, then either ten come or nobody does: on 80 days of 100 there are two too many, and on 20 days the bus goes empty. *The same average, the same p, and three different worlds.*

The formula did not say this. You have to know who buys the tickets.

## Where the formula comes from

**The weights add up to 1.** For the binomial distribution this is the [binomial theorem](/math/advanced-algebra/binomial-theorem/) itself, with p and 1 − p for the two letters:

$$\begin{aligned} \sum_{k=0}^n\binom nk p^k(1-p)^{n-k} &= \bigl(p + (1-p)\bigr)^n \\[4pt] &= 1 \end{aligned}$$

For the geometric one it is a geometric series: $$p\,(1 + q + q^2 + \dots) = \tfrac{p}{1-q} = 1$$ with q = 1 − p. For the Poisson distribution it is the series of the exponential function, $$1 + \lambda + \tfrac{\lambda^2}{2!} + \dots = e^\lambda$$, times $$e^{-\lambda}$$. *Each of the three famous sums is a distribution in disguise.*

**From binomial to Poisson.** Put p = λ/n into the binomial formula and sort the factors:

$$\begin{aligned} &\frac{\lambda^k}{k!}\cdot\frac{n(n-1)\cdots(n-k+1)}{n^k} \\[4pt] &\quad\cdot\left(1 - \frac\lambda n\right)^{n}\left(1 - \frac\lambda n\right)^{-k} \end{aligned}$$

Now let n grow, and hold k and λ fixed. The second fraction has k factors above and k below, and each quotient goes to 1. The last bracket goes to 1, since k does not grow. And the bracket with the power n goes to $$e^{-\lambda}$$. What is left is $$\tfrac{\lambda^k}{k!}e^{-\lambda}$$.

**A table without factorials.** Divide neighbours. Nearly everything cancels:

$$\frac{P(X=k+1)}{P(X=k)} = \frac{\lambda}{k+1}$$

for the Poisson distribution, and

$$\frac{P(X=k+1)}{P(X=k)} = \frac{n-k}{k+1}\cdot\frac{p}{1-p}$$

for the binomial one. So you compute the first value, and then go from each value to the next with one multiplication. *This also shows the shape.* As long as the ratio is above 1 the weights rise, and then they fall for good. So the Poisson weights rise until k is about λ. Each of these distributions has a single hill, sometimes with two equal tops side by side.

**No memory.** Given that k tries have failed, how likely is it that at least m more fail?

$$\begin{aligned} P(T > k+m\mid T > k) &= \frac{(1-p)^{k+m}}{(1-p)^k} \\[4pt] &= (1-p)^m \end{aligned}$$

The k has disappeared.

**Two Poisson variables add up to one.** On the road there are 3 breakdowns a day on the average, on a second road 2, and they have nothing to do with each other. Then together there are 5, and the sum is again a Poisson variable. You can see it without any calculation: put the two strips one above the other. Each cell still has a tiny chance, and still no cell cares about another. The calculation confirms it:

$$\begin{aligned} P(X+Y=n) &= \sum_{k=0}^n\frac{\lambda^k}{k!}e^{-\lambda}\cdot\frac{\mu^{n-k}}{(n-k)!}e^{-\mu} \\[4pt] &= \frac{e^{-(\lambda+\mu)}}{n!}\sum_{k=0}^n\binom nk\lambda^k\mu^{n-k} \\[4pt] &= \frac{(\lambda+\mu)^n}{n!}\,e^{-(\lambda+\mu)} \end{aligned}$$

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Tell one story and multiply along it. Then count how many stories have the same result. For "how many of n" there are $$\tbinom nk$$ of them, for "how long until the first" there is one. For "how many in a day" cut the day into so many pieces that each holds at most one event. Then test: do the weights add up to 1, and is the case k = 0 what you would have said without any formula?
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: How many spare parts?

**Asked.** On an island there are 40 small wind turbines. A certain part breaks every now and then, on the average 2 a month in the whole park. The ship comes once a month, on the first day, and fills the store up again. How many parts must lie in the store on the first day, so that they last through the month in at least 95 of 100 months?

**Plan.** *Which distribution?* You count events in a time. There are 40 turbines, each with a small chance to lose the part in a month, and one does not care about another. So Poisson with λ = 2. A store of s parts is large enough if X, the number of broken parts, is at most s. Compute the weights one by one and add them, until the sum passes 0.95.

**Work.** The first weight is $$e^{-2}$$ = 0.1353. Then multiply by 2/1, 2/2, 2/3, 2/4 and so on:

| k | factor | P(X = k) | P(X ≤ k) |
| --- | --- | --- | --- |
| 0 | | 0.1353 | 0.1353 |
| 1 | 2/1 | 0.2707 | 0.4060 |
| 2 | 2/2 | 0.2707 | 0.6767 |
| 3 | 2/3 | 0.1804 | 0.8571 |
| 4 | 2/4 | 0.0902 | 0.9473 |
| 5 | 2/5 | 0.0361 | 0.9834 |

Four parts are just not enough. Five parts last in 98 of 100 months.

**Close.** With 2 parts, the average, a part would be missing in every third month. *A store that is made for the average fails often.* What does the model leave out? A storm hits all the turbines in the same night. Then the parts do not break independently, and 5 may be far too few. So ask the technicians what broke in the last storm, before you order. And one more thing: the last step, from 4 to 5 parts, adds 3.6 months in 100. The next one would add only 1.2. *Safety gets more expensive with each step.*

### Example 2: Your move. Signatures

You collect signatures in front of a shop. Each person whom you ask signs with the chance 0.15. Assume that nobody watches the others.

- (a) You ask 10 people. How likely is it that at least one signs?
- (b) How likely is it that exactly 2 of the 10 sign?
- (c) How likely is it that the fifth person is the first one who signs?
- (d) How many must you ask, so that with 95 per cent you get at least one signature?
- (e) Twelve people have said no. A friend says: "The next one must be a yes, by the law of averages." How likely is it that you get at least one signature from the next five?
- (f) What in this story could spoil the model?

<details class="check" markdown="1">
<summary>Part (a): at least one</summary>

Turn it around. Nobody signs: $$0.85^{10}$$ = 0.197. So at least one with 0.803.

</details>

<details class="check" markdown="1">
<summary>Part (b): exactly two</summary>

Binomial. There are $$\tbinom{10}{2} = 45$$ stories, each with the weight $$0.15^2\cdot0.85^8$$ = 0.0225 · 0.2725 = 0.00613. Together 0.276.

</details>

<details class="check" markdown="1">
<summary>Part (c): the fifth is the first</summary>

Geometric. Four times no, then yes: $$0.85^4\cdot0.15$$ = 0.522 · 0.15 = 0.078.

</details>

<details class="check" markdown="1">
<summary>Part (d): how many to ask</summary>

$$0.85^n \le 0.05$$. With logarithms: n ≥ ln 0.05/ln 0.85 = 2.996/0.1625 = 18.4. So 19 people. (An inequality turns round when you divide by a negative number, and ln 0.85 is negative.)

</details>

<details class="check" markdown="1">
<summary>Part (e): after twelve times no</summary>

The twelve do not count: 1 − $$0.85^5$$ = 0.556. There is no law that owes you anything. The averages come out right in the long run because a bad start gets *thinned out* by what follows, not because it is paid back.

</details>

<details class="check" markdown="1">
<summary>Part (f): what could spoil it</summary>

People come in groups, and in a group one yes brings the next. Somebody who sees a long list signs more easily, so p grows with time. In the evening other people come than in the morning. And twelve times no may be *news* about p: perhaps it is not 0.15 here, but 0.05. (With Bayes' rule you could even say how strongly it speaks for that.)

</details>

### Example 3: Off the usual path. The hotline that was planned with the right average

**Asked.** A power company has a night hotline. Over the whole year 3 calls an hour come in on the average. The company takes Poisson with λ = 3, and finds that 9 calls or more come in an hour with the chance 0.0038. A year has 8,760 hours, so it would happen in 33 hours a year. Two people on duty can handle 8 calls an hour. "33 bad hours a year, that is all right," they say.

In the first year there are more than 700 bad hours. Why?

**The wrong turn.** "Then the average must have been wrong." It is measured again. It is 3.0.

**What went wrong.** The calls are not independent. It is true that nobody calls because somebody else has called. But they have a *common cause*, the storm. In quiet hours 2 calls come on the average. In stormy hours, one in ten, 12 come. The average is 0.9 · 2 + 0.1 · 12 = 3. It is right, and there is *not one single hour* in which it holds.

**How to notice.** Three signs. The bad hours are not scattered over the year but come in rows. There are too many hours with no call *and* too many with very many. (Under Poisson(3) 5.0 per cent of the hours are without a call. In fact 12 per cent are.) And before any data: ask whether there is something that would make *many* of these events more likely at the same time.

**The right way.** Sort by cause, as in the last lesson. For each kind of hour take its own Poisson distribution, and mix them:

$$\begin{aligned} P(X\ge9) &= 0.9\cdot0.00024 + 0.1\cdot0.845 \\[4pt] &= 0.0847 \end{aligned}$$

That is 742 hours a year.

{% include figure.html name="rv-storm" caption="Two distributions with the same average 3. On the left what the company planned with. On the right what comes when one hour in ten is stormy: a second hill, far to the right." %}

**Close.** The tail of a distribution hangs on the assumptions much more than its middle does. For each number of calls up to 4 the two distributions here differ by a factor of two and a half at most. For 9 and more it is a factor of 22. *And it is for the rare event that one makes such calculations.* The better plan is not "three people every night". It is "two people, and four more when the weather service gives a warning".

## What people get wrong

**Planning for the average.** *How to notice:* a sentence with "on the average" that is followed by a plan. Ask what happens on the other days, and how many of them there are.

**Forgetting the number of stories.** $$0.8^9\cdot0.2$$ is the weight of *one* story with nine guests, not of all. *How to notice:* your weights do not add up to 1.

**Waiting for luck to be paid back.** *How to notice:* the words "due", "by now", "must come soon". Ask how the next try could know about the last ones.

**Taking the most likely value for a likely one.** Eight guests is the most likely number for the bus, and on 7 days of 10 another number comes. *How to notice:* you say "it will be" where you only know "nothing else is more likely".

**Using a formula because the letters fit.** There is an n, there is a p, so it is binomial. *How to notice:* name one thing that would make several of the tries come out the same way together. If you find one, the formula is in danger.

**Drawing without putting back, and calling it binomial.** If you take 5 of 10 eggs, the chance changes with each one. *How to notice:* what you draw is a large part of what there is. If it is a small part, say under a tenth, the binomial distribution is close enough for most purposes.

**Expecting chance to look even.** In a random strip there are gaps and heaps. *How to notice:* you want to explain a heap. First compute how many heaps of this size chance alone would make (Problem 10).

## Your turn

Thirteen problems. Work each one on paper before you open its solution. In every problem say first what you count, and whether it has an end.

### Warm-up

**1.** Throw two dice. Let D be the larger number minus the smaller one (0 if they are equal).

- (a) Write down the distribution of D.
- (b) Which value is the most likely one?
- (c) How likely is D ≥ 3?
- (d) You win if D is 0 or 1, and your opponent wins otherwise. Is that fair?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Count in the square of 36 throws. The diagonal has 6 of them. Next to it on both sides there are 2 · 5 = 10, then 8, 6, 4 and 2:

| D | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| of 36 | 6 | 10 | 8 | 6 | 4 | 2 |

(b) 1, with 10/36.

(c) (6 + 4 + 2)/36 = ⅓.

(d) You win with 16/36 = 4/9. It is not quite fair to you.

**Check.** 6 + 10 + 8 + 6 + 4 + 2 = 36. ✓

**Answer:** (a) 6, 10, 8, 6, 4, 2 of 36. (b) 1. (c) ⅓. (d) No, 4/9.

</details>

**2.** A test has 6 questions with 4 answers each, and one of them is right. Somebody ticks at random.

- (a) How likely are exactly 2 right answers?
- (b) At least one?
- (c) At least 4, which is the pass mark?
- (d) In a school 300 people tick at random. About how many of them pass?

<details class="check" markdown="1">
<summary>Solution</summary>

Binomial with n = 6 and p = ¼. All the weights are fractions with $$4^6$$ = 4096 below.

(a) $$\tbinom62\cdot3^4$$ = 15 · 81 = 1215. So 1215/4096 = 0.297.

(b) No right answer: $$3^6$$ = 729. So 1 − 729/4096 = 0.822.

(c) Four: 15 · 9 = 135. Five: 6 · 3 = 18. Six: 1. Together 154/4096 = 0.0376.

(d) 300 · 0.0376 = 11.

**Check.** All seven counts: 729 + 1458 + 1215 + 540 + 135 + 18 + 1 = 4096. ✓

**Answer:** (a) 0.297. (b) 0.822. (c) 0.038. (d) About 11.

</details>

**3.** An old motorboat starts with the chance 0.6 at each pull of the rope.

- (a) How likely is it that it starts at the third pull?
- (b) How likely is it that you need more than three?
- (c) It has not started after three pulls. How likely is it that you need more than two others?
- (d) The owner says: "If it has not come after five pulls, go and get the paddles." What does the owner know that the formula does not?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 0.4 · 0.4 · 0.6 = 0.096.

(b) $$0.4^3$$ = 0.064.

(c) No memory: $$0.4^2$$ = 0.16. The three pulls are not counted.

(d) That p is not the same on every day. If the fuel is empty, p is 0. Five failures happen with $$0.4^5$$ = 0.01 if all is well, but always if the tank is empty. So five failures speak for the empty tank with a factor of about 100 (lesson 14.2). If the tank is empty on more than about one day in a hundred, that is now the better explanation. *A geometric distribution has no memory, but you should have one.*

**Check.** At the first, second or third pull: 0.6 + 0.24 + 0.096 = 0.936 = 1 − 0.064. ✓

**Answer:** (a) 0.096. (b) 0.064. (c) 0.16. (d) That five failures are news about p.

</details>

**4.** In a book there are on the average 1.5 misprints on a page.

- (a) How likely is a page without any?
- (b) How likely are exactly 2 on a page? At least 3?
- (c) How likely are four pages in a row without any misprint? Do it in two ways.
- (d) On how many of the 200 pages do you expect no misprint?

<details class="check" markdown="1">
<summary>Solution</summary>

Poisson with λ = 1.5.

(a) $$e^{-1.5}$$ = 0.2231.

(b) The next weights: 0.2231 · 1.5 = 0.3347, then · 0.75 = 0.2510. So two with 0.251. At least three: 1 − (0.2231 + 0.3347 + 0.2510) = 0.191.

(c) As four independent pages: $$0.2231^4$$ = 0.00248. As one piece with λ = 6: $$e^{-6}$$ = 0.00248. The same.

(d) 200 · 0.2231 = 45 pages.

**Check.** In (c) the two ways agree because $$(e^{-1.5})^4 = e^{-6}$$. *Independent pieces and a mean that adds up belong together.* ✓

**Answer:** (a) 0.223. (b) 0.251 and 0.191. (c) 0.0025. (d) 45.

</details>

**5.** Which distribution fits? Give its parameters, or say why none of the four fits.

- (a) The number of sixes in 20 throws of a die.
- (b) The number of throws until the first six.
- (c) The number of meteors that you see in an hour, if on the average one comes every 10 minutes.
- (d) The number of rainy days in a week, if it rains on 3 of 10 days.
- (e) The number of aces among 5 cards from a deck of 32 with 4 aces.
- (f) Whether a coin lands on its edge.
- (g) The number of people in a lift that carries at most 8.
- (h) The number of left-handed people among 200, if one in ten is left-handed.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Binomial, n = 20 and p = ⅙.

(b) Geometric, p = ⅙.

(c) Poisson, λ = 6. (Unless it is the night of a meteor shower that gets stronger from hour to hour.)

(d) None of them, strictly. Rain comes in spells: after a rainy day the next one is more often rainy. The average is 2.1, but very dry and very wet weeks are more frequent than the binomial distribution says.

(e) None. The cards are not put back, and 5 of 32 is a large part. You can count it: $$\tbinom4k\tbinom{28}{5-k}/\tbinom{32}{5}$$.

(f) Bernoulli, with a very small p.

(g) None. People come in groups, and the number 8 cuts something off.

(h) Binomial with n = 200 and p = 0.1. A Poisson distribution with λ = 20 is near it. If the 200 people are a few large families, neither fits.

**Check.** Ask for each: is there an end, is the chance always the same, does one try care about another? ✓

**Answer:** (a) and (h) binomial, (b) geometric, (c) Poisson, (f) Bernoulli, (d), (e), (g) none.

</details>

### In the wild

**6.** Between 1875 and 1894 some soldiers of the Prussian army were killed by the kick of a horse. For ten corps and twenty years, so for 200 "corps years", it was counted how many had 0, 1, 2 deaths and so on. Ladislaus von Bortkiewicz published the table in 1898:

| deaths | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| corps years | 109 | 65 | 22 | 3 | 1 |

- (a) How many deaths are that? How many for one corps year on the average?
- (b) Why could a Poisson distribution fit here?
- (c) Compute the numbers that it predicts, and compare.
- (d) An officer says: "One corps lost four men in one year. There must be something wrong with its stables." What do you answer?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Events in a time, very many chances (each man on each day), each of them tiny.

(a) 65 + 44 + 9 + 4 = 122 deaths. 122/200 = 0.61.

(b) Thousands of men meet horses every day, and an accident is very rare each time. One accident has little to do with another.

(c) $$e^{-0.61}$$ = 0.5434. Then multiply by 0.61, 0.61/2, 0.61/3, 0.61/4: 0.3314, 0.1011, 0.0206, 0.0031. Times 200:

| deaths | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| seen | 109 | 65 | 22 | 3 | 1 |
| Poisson | 108.7 | 66.3 | 20.2 | 4.1 | 0.6 |

It fits so well that this table is in nearly every textbook. (What is rarely told: there were reports from 14 corps. Four of them are left out here, because they were organised in another way. That is a good reason, but a choice like this belongs next to the table.)

{% include figure.html name="rv-kicks" caption="Bars: what was counted. Dots: a Poisson distribution with 0.61." %}

(d) In 200 corps years chance alone gives 0.6 cases with four deaths. So one case is no surprise. It *may* be the stables. But the number does not say so.

**Check.** 108.7 + 66.3 + 20.2 + 4.1 + 0.6 = 199.9, and the missing 0.1 are five deaths and more. ✓

**Answer:** (a) 122 and 0.61. (c) 108.7, 66.3, 20.2, 4.1, 0.6. (d) One such year is what chance would do anyway.

</details>

**7.** A program stores 1,000 keys in a table with 1,000 places. A rule sends every key to a random place, and several keys may land on the same one.

- (a) Look at one place. What is the distribution of the number of keys in it? What is it nearly?
- (b) What share of the places stays empty? What share holds exactly one key?
- (c) What share holds two or more?
- (d) How many places do you expect with 5 keys or more? With 7 or more?
- (e) The table gets 2,000 places. What share of the places is empty now, and what share has two or more?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Many keys, and for this one place each of them has a tiny chance.

(a) Binomial with n = 1,000 and p = 1/1,000. So nearly Poisson with λ = 1.

(b) $$e^{-1}$$ = 0.368 for each of the two.

(c) 1 − 2 · 0.3679 = 0.264.

(d) P(X ≥ 5) = 1 − $$e^{-1}$$(1 + 1 + ½ + ⅙ + 1/24) = 1 − 0.36788 · 2.70833 = 0.00366. So 3.7 places. For 7 or more: 0.000083, so 0.08 places. *In a table of 1,000 places nobody is surprised by a place with 5 keys, but by one with 7.*

(e) λ = ½: empty $$e^{-1/2}$$ = 0.607, exactly one 0.303, two or more 0.090.

**Check.** In (e) there are 1,000 keys in 2,000 places. The places with exactly one hold 607 of the keys. The others share the rest, 393 keys in 180 places, a little more than 2 for each. ✓

**Answer:** (b) 0.368 and 0.368. (c) 0.264. (d) 3.7 and 0.08. (e) 0.607 and 0.090.

</details>

**8.** A new medicine is tested with 300 people. A certain dangerous side effect does not occur at all. "So it is safe," says the company.

- (a) Suppose that the side effect hits one person in 100. How likely is it that nobody among 300 has it?
- (b) What is the largest rate p for which "nobody of 300" still has a chance of 5 per cent?
- (c) Show the rule of thumb: if something was never seen in n tries, its rate may still be as large as about 3/n.
- (d) One million people will take the medicine. What does (b) mean for them?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Never seen" is a result like any other. Ask for which p it is still believable.

(a) $$0.99^{300}$$ = 0.049. In one of twenty such tests one would see nothing.

(b) $$(1-p)^{300} = 0.05$$. So 1 − p = $$0.05^{1/300}$$ = 0.99006, and p = 0.0099.

(c) $$(1-p)^n \approx e^{-pn}$$ for small p. It is 0.05 if pn = ln 20 = 2.996. So p is about 3/n.

(d) A rate of up to 1 per cent is not excluded. That would be up to 10,000 people. *"We have seen no case" and "there are no cases" are two different sentences. The size of the test is what lies between them.*

**Check.** 3/300 = 0.0100, and exactly it is 0.0099. ✓

**Answer:** (a) 0.049. (b) 0.0099. (c) Because ln 20 is nearly 3. (d) Up to 10,000 people could be hit.

</details>

**9.** Six people share a house. In a week each of them forgets the key with the chance 0.1, once at most, and independently of the others. A neighbour keeps a spare key. The neighbour finds two visits in a week still amusing, but not three.

- (a) What is the distribution of the number of visits in a week?
- (b) How likely are more than two visits?
- (c) How likely is it that this happens at least once in a year of 52 weeks?
- (d) Compute (b) with a Poisson distribution. Why is it larger?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Six tries, at most six yeses: binomial.

(a) n = 6, p = 0.1.

(b) $$0.9^6$$ = 0.5314, then $$6\cdot0.1\cdot0.9^5$$ = 0.3543, then $$15\cdot0.01\cdot0.9^4$$ = 0.0984. Together 0.9841. So more than two with 0.0159.

(c) 1 − $$0.98415^{52}$$ = 1 − 0.436 = 0.56. *Rare in a week, likely in a year.*

(d) λ = 0.6: 0.5488 · (1 + 0.6 + 0.18) = 0.9769, so 0.0231. In the Poisson world the same person can forget the key twice, and there is no upper end. So it has more weight far out.

**Check.** With exact numbers: 0.531441 + 0.354294 + 0.098415 = 0.98415. ✓

**Answer:** (b) 0.016. (c) 0.56. (d) 0.023, because the Poisson distribution has no end.

</details>

**10.** In a country there are 10,000 villages of equal size. A rare illness has on the average 1 case per village in ten years. In one village there were 5. The newspaper writes: "Five times as many as normal. What are they hiding from us?"

- (a) How likely are 5 or more cases in one certain village, by pure chance?
- (b) In how many of the 10,000 villages does that happen?
- (c) How likely is it that *no* village in the country has 5 or more?
- (d) What would be a good reason to look at the village more closely nevertheless?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The village was not chosen first and then examined. It was found *because* of its number. So ask about all the villages.

(a) Poisson with λ = 1: 0.00366, as in Problem 7.

(b) 36.6 villages. *Every one of them has a newspaper.*

(c) $$(1 - 0.00366)^{10000}$$ is about $$e^{-36.6}$$. That is about 1 in $$10^{16}$$. Such villages must exist.

(d) If there is a suspicion that does *not* come from the number, such as an old factory. If the five cases are of the same unusual kind, or live in the same street. Or if in the *next* ten years there are again far more than one. New data can test what the old data have suggested.

**Check.** $$e^{-36.6} = 10^{-36.6/2.3026} = 10^{-15.9}$$. ✓

**Answer:** (a) 0.0037. (b) About 37. (c) Practically 0. (d) A reason that does not come from the same count.

</details>

### Stretch

**11.** How many tries until the r-th success? Each one succeeds with p, independently.

- (a) Show that the r-th success comes exactly at try n with the probability $$\tbinom{n-1}{r-1}p^r(1-p)^{n-r}$$. Why n − 1 and r − 1?
- (b) A blood bank needs 3 donors with a type that one donor in 5 has. How likely is it that the third one is exactly the tenth donor?
- (c) How likely is it that 10 donors are *enough*? Do it with a binomial distribution.
- (d) Show that before the r-th success there are exactly k failures with the probability $$\tbinom{k+r-1}{k}p^r(1-p)^k$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Try n must be a success. Among the n − 1 tries before it there are exactly r − 1 successes, and these can lie anywhere: $$\tbinom{n-1}{r-1}$$ stories. Each story has r successes and n − r failures. The last place is not free, and that is why there is one less of both.

(b) $$\tbinom92\cdot0.2^3\cdot0.8^7$$ = 36 · 0.008 · 0.2097 = 0.0604.

(c) "Ten are enough" means: among ten there are at least 3. $$0.8^{10}$$ = 0.1074, then 10 · 0.2 · $$0.8^9$$ = 0.2684, then 45 · 0.04 · $$0.8^8$$ = 0.3020. Together 0.6778. So 0.322.

(d) Put n = k + r into (a). And $$\tbinom{k+r-1}{r-1} = \tbinom{k+r-1}{k}$$, since choosing the successes is the same as choosing the failures.

**Check.** For r = 1 it must be the geometric distribution: $$\tbinom{n-1}{0}p(1-p)^{n-1}$$. ✓

This is called the **negative binomial distribution**. You will need it in a moment, in the paper.

**Answer:** (b) 0.060. (c) 0.32.

</details>

**12.** In an hour a Poisson number of guests with λ = 10 comes into a café. Each guest orders cake with p = 0.3, independently.

- (a) Let C be the number of cakes. Write P(C = k) as a sum over the number n of guests.
- (b) Show that C is a Poisson variable with λp = 3.
- (c) Show that the number of guests *without* cake is a Poisson variable with 7, and independent of C.
- (d) In one hour an unusual number of cakes is sold. What does it say about the number of guests without cake?
- (e) If exactly 10 guests came every hour, what would C be? And would (d) still be true?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\displaystyle P(C=k) = \sum_{n\ge k}\frac{\lambda^n}{n!}e^{-\lambda}\binom nk p^k(1-p)^{n-k}$$

(b) and (c) Take both numbers at once, k with cake and m without, so n = k + m. There is only one term:

$$\begin{aligned} &\frac{\lambda^{k+m}}{(k+m)!}e^{-\lambda}\cdot\frac{(k+m)!}{k!\,m!}p^k(1-p)^m \\[4pt] &\quad = \frac{(\lambda p)^k}{k!}e^{-\lambda p}\cdot\frac{(\lambda(1-p))^m}{m!}e^{-\lambda(1-p)} \end{aligned}$$

It is a product of a function of k and a function of m, and each of them is a Poisson distribution. So the two are independent, with the averages λp = 3 and λ(1 − p) = 7.

(d) Nothing at all. That is hard to believe, but it follows from the product. Many cakes suggest that many guests came, and that they were the hungry ones. Both together leave the number of the others where it was.

(e) Binomial with n = 10 and p = 0.3. Then the number without cake is 10 − C. It hangs on C completely. *It is the Poisson number of guests that makes the two independent.*

**Check.** With the strip: throw away each event with the chance 0.7. In each small cell the chance is still tiny, and the cells still do not care about each other. So the rest is a Poisson strip with fewer events. ✓

**Answer:** (b) λp = 3. (d) Nothing. (e) Binomial, and no.

</details>

**13.** Which distributions have no memory? Let T take the values 1, 2, 3 and so on, and let $$P(T > k+m\mid T > k) = P(T > m)$$ hold for all k and m from 0 on.

- (a) Write G(k) for P(T > k). Show that G(k + m) = G(k) · G(m).
- (b) Conclude that $$G(k) = G(1)^k$$, and that T is geometric.
- (c) A component has "no memory". Is it a good idea to replace it every year as a precaution?
- (d) Human beings: at 20 the chance to live at least one year more is 0.999, at 90 it is about 0.84. What does this say about the model? And what would you have to look at in a table of G to see the difference?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) "T > k + m" is part of "T > k". So the condition is G(k + m)/G(k) = G(m). Multiply.

(b) Take m = 1: G(k + 1) = G(k) · G(1). So each step multiplies by the same number, and G(0) = 1. That is $$G(k) = q^k$$ with q = G(1). Then P(T = k) = G(k − 1) − G(k) = $$q^{k-1}(1-q)$$, which is the geometric distribution with p = 1 − q. (If q is 0 or 1, then T is always 1, or it never comes.)

*So "no memory" is not just a property of the geometric distribution. It is the same thing.*

(c) No. An old one is exactly as good as a new one. You would pay for nothing, and the exchange itself can go wrong. Replacing as a precaution makes sense only if the thing *ages*.

(d) People age. With no memory the chance for the next year would be the same number at every age. A single value of G does not show it. You see it in the ratio G(k + 1)/G(k), which falls with k. On a scale with logarithms the curve of G would be a straight line without memory, and for people it bends down.

**Check.** For p = 0.2: G(5) = 0.32768 = G(2) · G(3) = 0.64 · 0.512. ✓

**Answer:** (b) Only the geometric ones. (c) No. (d) People have a memory. Look at the ratio of neighbours.

</details>

## In a paper

Satoshi Nakamoto, "Bitcoin: A Peer-to-Peer Electronic Cash System", 2008. Nine pages under a name that nobody has ever been able to give a face. Money is a list of payments, written into blocks, and each block hangs on the one before it. New blocks are found by computers that guess numbers. A payment is safe when it is so deep in the chain that nobody can rewrite it any more. How deep is deep enough? Section 11 answers this with the distributions of this lesson.

**The race.** A buyer pays a seller and waits for the goods. In secret the buyer builds another chain, in which the payment never happened. If this chain ever gets as long as the honest one, the payment is gone. Each new block is found by the honest side with the probability p and by the attacker with q = 1 − p, in proportion to their computers. The seller waits for z blocks before sending the goods.

The paper first asks: the attacker is z blocks behind, and has unlimited time. How likely is it that the gap is closed one day?

> The probability of an attacker catching up from a given deficit is analogous to a Gambler's Ruin problem.

**Work it.**

- (a) In Problem 13 of the last lesson you found the chance to win b coins before you have lost your own a coins. It is $$(1 - r^a)/(1 - r^{a+b})$$, and r was the chance to lose a round divided by the chance to win it. Now the attacker "wins a round" with q. Let the attacker's patience be endless, so a → ∞. Show that a gap of z is closed with the probability $$(q/p)^z$$, if q is smaller than p.
- (b) What if q is larger than p?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Here r = p/q, and it is above 1. With b = z, divide above and below by $$r^{a+z}$$:

$$\begin{aligned} \frac{1 - r^a}{1 - r^{a+z}} &= \frac{r^{-a-z} - r^{-z}}{r^{-a-z} - 1} \\[4pt] &\longrightarrow\; r^{-z} = \left(\frac qp\right)^z \end{aligned}$$

since $$r^{-a-z}$$ goes to 0. With q = 0.1 each block of the gap costs the attacker a factor of 9.

(b) Then r is below 1, both powers go to 0, and the result is 1. Whoever has more than half of the computers always gets there. The paper has the same two cases.

</details>

**The step with the distribution.** While the honest side finds its z blocks, the attacker does not sleep. How many blocks k have been found in secret in this time? The paper says of the seller:

> He doesn't know the exact amount of progress the attacker has made, but assuming the honest blocks took the average expected time per block, the attacker's potential progress will be a Poisson distribution with expected value:

$$\lambda = z\,\frac qp$$

Then the gap is z − k. Add up over all k, each with its Poisson weight times $$(q/p)^{z-k}$$, and 1 if the attacker is ahead already. Turned around, so that the sum is finite:

$$P = 1 - \sum_{k=0}^z\frac{\lambda^k e^{-\lambda}}{k!}\left(1 - \left(\frac qp\right)^{z-k}\right)$$

**Count along.** Take q = 0.1 and z = 2.

- (a) Compute P with this formula. The table in the paper says 0.0509779.
- (b) Now read the quoted sentence again, slowly. What has been assumed, and is it true?
- (c) Forget the clock. Look at the blocks in the order in which they are found: each is honest with p and secret with q. The seller waits until the second honest one. Which distribution does k have? Compute P with it.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) λ = 2/9 = 0.2222, and $$e^{-\lambda}$$ = 0.80074. The weights: 0.80074 for k = 0, then 0.17794 for k = 1. For k = z the bracket is 0. The brackets: 1 − 1/81 = 0.98765 and 1 − 1/9 = 0.88889. So

$$\begin{aligned} P &= 1 - 0.79085 - 0.15817 \\[4pt] &= 0.05098 \end{aligned}$$

as in the paper. ✓

(b) It is assumed that the z honest blocks took *the average time*. But that time is itself left to chance. Sometimes the honest side is slow, and just then the attacker has more time. *An average was put where a random number belongs.*

(c) How many failures come before the second success: the negative binomial distribution of Problem 11, with $$\tbinom{k+1}{k}p^2q^k$$. The weights are 0.81 for k = 0 and 2 · 0.81 · 0.1 = 0.162 for k = 1. So

$$\begin{aligned} P &= 1 - 0.81\cdot\tfrac{80}{81} - 0.162\cdot\tfrac89 \\[4pt] &= 1 - 0.8 - 0.144 = 0.056 \end{aligned}$$

No e is left in it, because no clock is left in the question. *The number is exact, but it is not right because it looks clean. It is right because nothing was assumed about the time.*

</details>

**What came out.** At the end of the section stands the table for sellers. It says how many blocks one must wait so that the attacker's chance is below 0.1 per cent. In the last column is what the right distribution gives:

| q | paper | right |
| --- | --- | --- |
| 0.10 | 5 | 6 |
| 0.20 | 11 | 13 |
| 0.30 | 24 | 32 |
| 0.40 | 89 | 133 |
| 0.45 | 340 | 539 |

With q = 0.10 and z = 5 the paper promises 0.09 per cent, and it is 0.18. With q = 0.30 and z = 24 it is 0.4 per cent instead of 0.1. In this whole table the mistake is on the same side: *the attacker is stronger than the paper says.*

**Read closely.** Meni Rosenfeld corrected this in 2012, and in 2017 Cyril Grunspan and Ricardo Pérez-Marco wrote that for z ≥ 2 the true chance is larger in general. By then sellers had got used to waiting for six blocks. This happens to be the right number for q = 0.1 and 0.1 per cent. Rosenfeld is not impressed:

> There is nothing special about the default, often-cited figure of 6 confirmations.

Behind it stand two assumptions, 10 per cent and 0.1 per cent, and the same text says that both "are arbitrary". The best calculation in the world cannot be better than what was put into it.

And the mistake of the paper is not a stupid one. For a *fixed* time the number of secret blocks *is* a Poisson variable. It is the time that is not fixed. If you mix Poisson distributions with different averages, the result is not a Poisson distribution any more, and its tail is heavier. *You saw the same thing in Example 3, with the storm.*

**Four things for a reader.** First, when a paper says "will be a Poisson distribution", ask what is held fixed. Second, look for the words "assuming" and "average" in the same sentence. Third, test a formula with the smallest case that you can do in another way. Here two blocks were enough. Fourth, a mistake in a famous paper need not matter much to what the paper is about. The system works. Only the waiting times are longer.

## In code

Optional. Nothing later depends on it.

Three small functions for the three distributions, then the bus, the spare parts and the race with both distributions. The function `below` finds the smallest z for which the attacker's chance is under 0.1 per cent.

```python
from math import comb, exp, factorial


def binomial(k, n, p):
    """k yeses among n tries."""
    return comb(n, k) * p**k * (1 - p) ** (n - k)


def poisson(k, mean):
    """k events, if `mean` are expected."""
    return mean**k / factorial(k) * exp(-mean)


def failures(k, r, p):
    """k failures before the r-th success."""
    return comb(k + r - 1, k) * p**r * (1 - p) ** k


def attack(q, z, exact):
    """The attacker's chance after z blocks, by the paper or exactly."""
    ratio, total = q / (1 - q), 1.0
    for k in range(z + 1):
        weight = failures(k, z, 1 - q) if exact else poisson(k, z * ratio)
        total -= weight * (1 - ratio ** (z - k))
    return total


def below(q, exact):
    """The smallest z with a chance under 0.1 per cent."""
    z = 1
    while attack(q, z, exact) >= 0.001:
        z += 1
    return z


if __name__ == "__main__":
    for tickets in (8, 9, 10, 11):
        late = sum(binomial(k, tickets, 0.8) for k in range(9, tickets + 1))
        full = binomial(8, tickets, 0.8) + late
        print(f"{tickets:2} tickets: full {full:.3f}, somebody stands {late:.3f}")
    store, enough = 0, poisson(0, 2)
    while enough < 0.95:
        store += 1
        enough += poisson(store, 2)
    print(f"{store} spare parts last with {enough:.4f}")
    for z in (1, 2, 5):
        paper, right = attack(0.1, z, False), attack(0.1, z, True)
        print(f"q 0.1, z {z}: paper {paper:.7f}, exact {right:.7f}")
    for q in (0.1, 0.2, 0.3, 0.4):
        print(f"q {q}: paper {below(q, False)}, exact {below(q, True)}")
```

It prints:

```text
 8 tickets: full 0.168, somebody stands 0.000
 9 tickets: full 0.436, somebody stands 0.134
10 tickets: full 0.678, somebody stands 0.376
11 tickets: full 0.839, somebody stands 0.617
5 spare parts last with 0.9834
q 0.1, z 1: paper 0.2045873, exact 0.2000000
q 0.1, z 2: paper 0.0509779, exact 0.0560000
q 0.1, z 5: paper 0.0009137, exact 0.0017818
q 0.1: paper 5, exact 6
q 0.2: paper 11, exact 13
q 0.3: paper 24, exact 32
q 0.4: paper 89, exact 133
```

**Your turn.** Let the computer play the race. Take q = 0.1 and z = 2, draw one block after the other, and give up when the attacker is 30 blocks behind. Which of the two numbers comes out, 0.0510 or 0.0560?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
import random


def race(q, z):
    """One attack: does the secret chain ever get level?"""
    honest = secret = 0
    while honest < z:
        if random.random() < q:
            secret += 1
        else:
            honest += 1
    gap = honest - secret
    while 0 < gap < 30:
        gap += -1 if random.random() < q else 1
    return gap <= 0


random.seed(2008)
runs = 200000
won = sum(race(0.1, 2) for _ in range(runs)) / runs
paper, right = attack(0.1, 2, False), attack(0.1, 2, True)
print(f"won {won:.4f}, paper {paper:.4f}, exact {right:.4f}")
```

```text
won 0.0557, paper 0.0510, exact 0.0560
```

</details>
