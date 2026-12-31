---
title: "Estimating Parameters"
description: "You stand in a foreign city and write down the numbers of eight taxis. How many taxis has the city? You learn to see an estimate as the result of a recipe, and to judge recipes: which one is wrong on the average, and which one scatters. Then comes the machine that finds a recipe for nearly every question. It asks each possible world how well it explains what you have seen. With it you estimate germs from cloudy tubes, a share that nobody admits, and lynx that no camera has seen. In the paper the same idea works although a part of the data is missing."
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/probability-and-statistics/the-law-of-large-numbers-and-the-central-limit-theorem/
  - /math/differential-calculus/maxima-and-minima/
next:
  - /math/probability-and-statistics/confidence-intervals-and-error-bars/
---

## The problem

You sit in front of a café in a foreign city. The taxis there have running numbers on their doors: 1, 2, 3 and so on, up to the number of taxis in the city. While you drink your coffee, eight different taxis go by:

$$\begin{aligned} &47,\ 113,\ 158,\ 202, \\[2pt] &259,\ 287,\ 331,\ 388 \end{aligned}$$

**How many taxis has the city?**

At least 388. But is it 388? 400? 800?

This is not a game. In the Second World War the Allies wanted to know how many tanks Germany built in a month. For June 1940 the secret services said 1,000. Statisticians had only the serial numbers on captured tanks, and they said 169. After the war the books were found: 122. For August 1942 the secret services had 1,550, the statisticians 327, and the books 342.

Up to now we knew how the world is made, and asked what will happen. *Now we have seen what happened, and ask how the world is made.*

## Building the idea

### Step 1: An estimate comes from a recipe

Three people at your table have three ideas.

*The careful one:* "The largest number I have seen is 388. That is my answer."

*The one with the average:* "The numbers go from 1 to N, so their average is about N/2. The average of my eight is 223.1. So N is about 2 · 223.1 − 1 = 445." (The average of 1 to N is (N + 1)/2.)

*The one with the gaps:* "Below 388 there are 380 taxis that we have not seen. They lie in eight gaps: before 47, between 47 and 113, and so on. A gap has 380/8 = 47.5 taxis on the average. Why should there be nothing above 388? There will be one more gap like the others. So 388 + 47.5 = 435.5."

(All three take something for granted: that each taxi of the city is equally likely to come by. If the taxis with the low numbers have their stand around the corner, none of the three may be used.)

Which one is right? The question is wrong. Tomorrow eight other taxis will come by, and all three answers will be different. *What you can judge is not a number, but the recipe that made it.*

A recipe that turns data into an answer is called an **estimator**. The unknown number is called a *parameter*. Papers write a hat on it for the estimate: $$\hat N$$ is an estimate of N. A recipe is a random variable, since the data are random. So it has an average and a scatter, and we know how to work with those.

### Step 2: Judging a recipe

Imagine that the city has N = 431 taxis, and that you sit there on a thousand evenings. Each evening each recipe gives an answer.

{% include figure.html name="es-recipes" caption="What the three recipes would answer on many evenings if the city has 431 taxis. The dashed line is the truth, and each point is the average of a recipe. The largest number is never too large, and nearly always too small. The other two are right on the average, and the last one scatters less." %}

Two things can be wrong with a recipe. It can miss *on the average*: that is its **bias**. And it can *scatter*. A bathroom scale that always shows 2 kg too much is biased. One that shows something else each time you step on it scatters.

| Recipe | Average | Scatter | Error |
| --- | --- | --- | --- |
| largest | 384 | 42 | 63 |
| twice the mean | 431 | 87 | 87 |
| one more gap | 431 | 48 | 48 |

The last column puts both together, and it does it like Pythagoras:

$$\text{error}^2 = \text{bias}^2+\text{scatter}^2$$

For the largest number: 47² + 42² = 3,973 = 63². *A recipe with no bias can be worse than a recipe with one.* The second person has no bias, and is worse than the careful one.

With 32 taxis in place of 8 the scatter of the second recipe falls to half, from 87 to 42, as √n says. The scatter of the third one falls to a quarter, from 48 to 13. The end of a list is a much sharper clue than its middle.

(The city has 431 taxis. The third person is off by about 1 per cent, and that was luck too.)

### Step 3: Ask every world

Clever ideas like that of the gaps do not come on order. Is there a method that you can at least try on nearly every question?

There is one, and you have used it once, for the lamps in [lesson 9.6](/math/differential-calculus/exponentials-and-logarithms/). Line up all the worlds that are possible. Ask each of them: *how probable would my data have been with you?* Choose the world that answers with the largest number.

An example. You have sown 20 seeds, and 7 have come up. What is the chance p that such a seed comes up? In a world with the chance p, just this row of 7 hits and 13 misses has the probability

$$L(p) = p^7(1-p)^{13}$$

This is the **likelihood** of the world p. For p = 0.2 it is 0.0000007, for p = 0.35 it is 0.0000024, for p = 0.5 it is 0.0000010. All are tiny, for each exact row of 20 is rare. Only the comparison counts. Where is the top? A product is easier with its logarithm, and the logarithm has its top at the same place:

$$\begin{aligned} \ln L &= 7\ln p+13\ln(1-p) \\[4pt] (\ln L)' &= \frac7p-\frac{13}{1-p} = 0 \end{aligned}$$

So 7(1 − p) = 13p, and p = 7/20. *The best world is the one with the share that you have seen.* That is no surprise, and that is good: the machine gives the answer that everybody would give. Now we can use it where nobody has an answer.

This method is called **maximum likelihood**. It was made into a general method by Ronald Fisher in the years around 1920.

{% include viz.html type="function-plot" family="worlds" %}

*Try it:* move the world p from left to right and watch the marked bar. Its height is the hill below. Then make n larger with the same share.

One warning, and it is the most important one of this lesson. L(p) is the chance of the *data*, if the world is p. *It is not the chance of the world.* The numbers L(p) do not add up to 1. "0.35 is the most likely value" is a sloppy sentence. It means that 0.35 explains the data best. What one may say about the chance of a world is the subject of lesson 14.15.

And the taxis? If the city has N taxis, all sets of eight are equally likely, and there are $$\tbinom N8$$ of them. So

$$L(N) = \frac1{\tbinom N8}\ \text{ for } N\ge388,\quad\text{and } 0 \text{ below}$$

This falls with N. The best world is N = 388. *The machine gives the careful person's answer*, the recipe that is nearly always too small. Maximum likelihood is a good tool, not a holy one.

### Step 4: What the machine gives for the usual sources

| Source | Best world |
| --- | --- |
| share p, k of n | k/n |
| counts, average λ | mean |
| waiting times, average μ | mean |
| bell, μ | mean |
| bell, σ² | mean square of the rests |

Look at the last two. The density of n values from a bell is a product of bells, and its logarithm is

$$\ln L = -n\ln\bigl(\sigma\sqrt{2\pi}\bigr)-\frac{1}{2\sigma^2}\sum_i(x_i-\mu)^2$$

For the best μ the sum of *squares* must be as small as possible. In [the paper lab of Stage 12](/math/linear-algebra/paper-lab/) we asked why one squares the errors and does not simply add them. Legendre said that it is convenient. Gauss gave this as the reason: *if errors are bells, least squares is maximum likelihood.* It also tells you when squares are bad: when errors are not bells, but have a giant now and then.

And σ²: the derivative by σ gives $$\hat\sigma^2=\frac1n\sum(x_i-\bar x)^2$$, with n and not with n − 1. By [lesson 14.5](/math/probability-and-statistics/variance-and-covariance/) this is too small on the average. Here again the machine has a bias. For a hundred values it is 1 per cent. In problem 13 it will be a half.

### Step 5: The width of the hill

A sharp hill means that other worlds explain the data much worse. A flat hill means that many worlds are nearly as good. So the hill shows how much you know.

{% include figure.html name="es-hill" caption="The hills for 7 seeds of 20 and for 70 seeds of 200. The best world is the same, 0.35. With 20 seeds the worlds 0.2 and 0.5 are still possible. With 200 they are out." %}

Near a round top ln L is nearly a parabola, as every smooth curve with a real bend is. (The hill of the taxis has no round top. It breaks off at 388 like a cliff, and there this step is not allowed.) Write it as

$$\ln L(\theta) \approx \ln L(\hat\theta)-\frac{(\theta-\hat\theta)^2}{2s^2}$$

This is the logarithm of a bell with the width s. Taylor tells you s: the second derivative at the top is −1/s². For a share with k = np̂ hits:

$$\begin{aligned} -(\ln L)'' &= \frac{k}{\hat p^2}+\frac{n-k}{(1-\hat p)^2} = \frac{n}{\hat p(1-\hat p)} \\[4pt] s &= \sqrt{\frac{\hat p(1-\hat p)}n} \end{aligned}$$

That is exactly the error of a share from lesson 14.10. For the 20 seeds it is 0.11, and for 200 it is 0.034. *The top of the hill is the estimate, and its curvature is the error.* You get both from the same function. For the proof see the next section.

## Where the formula comes from

**Bias and scatter.** Let T be the recipe, with the average m, and let θ be the truth. Then T − θ = (T − m) + (m − θ). Square it and take the average. The mixed term is 2(m − θ)E(T − m) = 0. So

$$E\bigl((T-\theta)^2\bigr) = \operatorname{Var}(T)+(m-\theta)^2$$

**Why the best world is near the true one.** Let θ₀ be the truth, and θ another world. Compare them on the data: take the logarithm of the quotient of their chances, value by value, and average it:

$$\frac1n\sum_i\ln\frac{p(X_i;\theta)}{p(X_i;\theta_0)}$$

By the law of large numbers this goes to its true average. And that is below 0. For ln u ≤ u − 1, so the average is at most

$$\begin{aligned} &E\left(\frac{p(X;\theta)}{p(X;\theta_0)}-1\right) \\[4pt] &\quad= \sum_xp(x;\theta_0)\,\frac{p(x;\theta)}{p(x;\theta_0)}-1 \\[4pt] &\quad= \sum_xp(x;\theta)-1 \le 0 \end{aligned}$$

It is 0 only if the two worlds give every x the same chance. So with enough data *every wrong world loses against the true one.* (This holds for each single world. For all of them at once one needs some more care, and in problem 13 you see what happens if the number of worlds grows with the data.)

**No recipe without bias can do better than the hill.** Let X be one value, and look at the slope of the log-likelihood at the truth:

$$U = \frac{\partial}{\partial\theta}\ln p(X;\theta) = \frac{p'(X;\theta)}{p(X;\theta)}$$

Its average is $$\sum_xp\cdot\frac{p'}p=\sum_xp'(x;\theta)$$, and that is the derivative of a sum that is always 1. So E(U) = 0. Its variance is called the **Fisher information** I. For n independent values the slopes add, so the variance is nI.

Now take any recipe T without bias. It uses all n values. So from here on x stands for the whole list of n values, p(x; θ) for the chance of the whole list, and U for the sum of the n slopes. "Without bias" means $$\sum_xT(x)p(x;\theta)=\theta$$ for each θ. Differentiate by θ. On the right you get 1. On the left you get

$$\sum_xT(x)\,p'(x;\theta) = E(T\,U) = \operatorname{Cov}(T,U)$$

A correlation is never above 1, so 1 = Cov(T, U)² ≤ Var(T) · nI. *That is all:*

$$\operatorname{Var}(T)\ge\frac{1}{nI}$$

This is the Cramér-Rao bound. For a share, U is 1/p or −1/(1 − p), and I = 1/p + 1/(1 − p) = 1/(p(1 − p)). So no unbiased recipe can beat √(p(1 − p)/n), and k/n reaches it. For large n the method of maximum likelihood reaches the bound for every smooth source with a fixed number of unknowns, as you will see in a moment. And the taxis, where the error falls like 1/n? There the list of possible numbers itself depends on N. The sum in the proof has a moving end, and its derivative has one more term.

**Why the curvature is the error.** Differentiate U once more by θ: $$U'=\frac{p''}{p}-U^2$$. The average of p″/p is the second derivative of a sum that is always 1, so it is 0. What is left is E(−U′) = E(U²) = I. The curvature of ln L is the sum of n values of −U′, so for large n it is about nI. *The curvature that you see is an estimate of the Fisher information.*

Now let S be the slope of ln L at the true θ₀. It is not exactly 0, for the data scatter. It has the average 0 and the variance nI. At the top the slope is 0, and on the way there it falls by about nI for each unit of θ. So

$$\hat\theta-\theta_0\approx\frac{S}{nI}$$

This has the average 0 and the variance nI/(nI)² = 1/(nI). That is the s² of Step 5, and it is just the bound. And since S is a sum of n independent values, $$\hat\theta$$ is nearly a bell by lesson 14.10.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Ask every world how probable your data would have been. Take logarithms, so that the product becomes a sum. The top is the estimate, the curvature at the top tells the error. Then judge the recipe as you would judge a scale: how far is it off on the average, how much does it scatter? And ask whether all data that could have come were able to reach you.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Germs that nobody can count

**Asked.** A laboratory tests the water of a well. The germs are too small to be counted, but one germ is enough to make a warm broth cloudy after a day. So ten tubes with broth get 10 ml of the water each. The next day six tubes are cloudy. How many germs are in 100 ml of the water, and how sure is that?

**Plan.** "Six cloudy tubes" does not mean six germs, for a tube may have got two or five. The unknown is λ, the germs per ml. Find the chance that a tube is cloudy as a function of λ. Then ask every λ.

**Work.** The germs float around independently of each other, so their number in 10 ml follows the Poisson distribution with the average 10λ. A tube stays clear if it has got none:

$$P(\text{clear}) = e^{-10\lambda},\qquad p = 1-e^{-10\lambda}$$

The likelihood is that of 6 hits in 10, so it has its top at p = 0.6. And each p belongs to one λ. So the best λ is the one with

$$\begin{aligned} 1-e^{-10\lambda} &= 0.6 \\[2pt] \lambda &= -\frac{\ln0.4}{10} = 0.092 \end{aligned}$$

That is 9.2 germs in 100 ml. The error of the share is √(0.6 · 0.4/10) = 0.155. To carry it over to λ use the slope, as in [lesson 9.9](/math/differential-calculus/linear-approximation-and-error-propagation/): λ = −ln(1 − p)/10 has the slope 1/(10(1 − p)) = 0.25. So the error is 0.25 · 0.155 = 0.039, and the answer is 9 ± 4 germs in 100 ml.

**Close.** *Six yes-or-no answers have become a count.* This method is used for drinking water and milk all over the world. It is called the "most probable number". Note what we used: *the best value of a function of p is the function of the best p.* The top of the hill does not move if you only relabel the worlds.

And what if all ten tubes are cloudy? Then p = 1 and λ is infinite. The machine says only: too many germs for this test. Then one takes less water for each tube. And with too little water all tubes are clear, and you know as little.

{% include figure.html name="es-germs" caption="The error of the estimate, in germs per 100 ml, for ten tubes with different amounts of water. Too little water and too much water are both bad. The best amount is the one for which about eight tubes in ten become cloudy." %}

### Example 2: Your move. A question that nobody answers honestly

A university wants to know how many students have copied in an exam. Nobody will admit it. So each of 400 students is given a coin and flips it in secret. *Heads: say "yes", whatever is true. Tails: say the truth.* 248 say "yes". Let p be the share of those who have copied.

- (a) What is the chance q for a "yes", written with p?
- (b) Find the best p.
- (c) How large is its error?
- (d) How large would the error be if all 400 simply told the truth? How many times more students does the trick need for the same error?
- (e) A student said "yes". How likely is it that this student has copied?

<details class="check" markdown="1">
<summary>Part (a): the chance for a yes</summary>

Half of the students say it because of the coin. Of the other half the share p says it. q = ½ + ½p.

</details>

<details class="check" markdown="1">
<summary>Part (b): the best world</summary>

The best q is 248/400 = 0.62. So p = 2 · 0.62 − 1 = 0.24.

</details>

<details class="check" markdown="1">
<summary>Part (c): the error</summary>

For q it is √(0.62 · 0.38/400) = 0.024. The slope of p = 2q − 1 is 2, so 0.049 for p. About 24 ± 5 per cent.

</details>

<details class="check" markdown="1">
<summary>Part (d): the price of the secret</summary>

√(0.24 · 0.76/400) = 0.021. The error is 2.3 times larger, so it takes about 5 times as many students. *But an honest answer with a larger error is better than a lie with a small one.*

</details>

<details class="check" markdown="1">
<summary>Part (e): what one yes tells</summary>

By Bayes: 0.24 · 1/0.62 = 0.39. Before the question it was 0.24. So a "yes" proves nothing, and that is why people can say it. (A "no" does prove something: this student has not copied. But nobody needs to hide that.) *You learn about the group, and hardly anything about the person.*

</details>

### Example 3: Off the usual path. The lynx that no camera has seen

**Asked.** In a mountain region there are cameras on the animals' paths. A lynx can be recognised by the pattern of its spots. In one winter 60 pictures of 40 different lynx were taken: 26 were seen once, 9 twice, 4 three times, and 1 four times. How many lynx live there?

**The wrong turn.** "Each lynx has 60/40 = 1.5 pictures on the average. The number of pictures follows the Poisson distribution, so the share $$e^{-1.5}$$ = 0.22 has none. So the 40 are 78 per cent of all, and there are 40/0.78 = 51 lynx."

**What went wrong.** The average of 1.5 was taken over the lynx *that have been seen*. Those with no picture are not in the list, and they would pull the average down. So 1.5 is too large, and 0.22 too small.

**How to notice.** Ask whether the value 0 could have come into your list at all. If not, your average is not the average of the source. And test the result on the data. With 51 lynx and λ = 1.5 there should be 17 animals with one picture, and 13 with two. But we have 26 and 9.

**The right way.** Ask every λ for the chance of *what can be seen*. A lynx that has at least one picture has k pictures with the chance

$$\frac{\lambda^ke^{-\lambda}/k!}{1-e^{-\lambda}}$$

Take the product over the 40 lynx, and then the logarithm. The k's add up to 60:

$$\begin{aligned} \ln L &= 60\ln\lambda-40\lambda \\[2pt] &\quad-40\ln\bigl(1-e^{-\lambda}\bigr)+\text{const} \end{aligned}$$

The derivative is 0 for

$$\frac{60}\lambda = 40+\frac{40\,e^{-\lambda}}{1-e^{-\lambda}} = \frac{40}{1-e^{-\lambda}}$$

So $$\lambda/(1-e^{-\lambda})=1.5$$. This says: *the average of the lynx that have been seen must be 1.5.* There is no formula for λ. Try values: 0.8 gives 1.453, 0.9 gives 1.517, 0.87 gives 1.497, and 0.874 gives 1.500. So $$e^{-0.874}$$ = 0.417 of the lynx have no picture, and the 40 are 58.3 per cent. There are 40/0.583 = 69 lynx.

{% include figure.html name="es-lynx" caption="Lynx with 1, 2, 3 and 4 pictures: the bars are the count. The filled points are what the right estimate expects, the open ones what the wrong turn expects. Nobody could count the animals with 0 pictures. The two estimates give 29 and 11." %}

**Close.** Test it: 69 lynx with λ = 0.874 should give 25, 11, 3 and 1 animals with one, two, three and four pictures. We have 26, 9, 4 and 1. *That fits.* So about 29 lynx have never been seen. How sure is that? The second derivative of ln L at the top is −29, so λ has the error 1/√29 = 0.18. With λ = 0.69 there would be 80 lynx, with λ = 1.06 only 61. And here the 40 is still taken as fixed, although it is partly luck too. *Whoever writes down "69" must write this range next to it.* And the true number is probably larger still. For some lynx live near a camera, and others far from every one. The far ones are missing even more often than one common λ says.

## What people get wrong

**Taking the likelihood for the chance of the world.** *How to notice:* you say "p is most probably 0.35". The data have a chance, given p. For the chance of p you need a prior as well.

**Judging a recipe by one result.** A stopped clock is right twice a day. *How to notice:* ask what the recipe would answer on a thousand other evenings.

**Believing that "unbiased" means "good".** *How to notice:* nobody has told you the scatter.

**Forgetting what could not get into the list.** The unseen lynx, the machines that still run, the customers who did not answer. *How to notice:* ask which values could never have reached you.

**Asking too much of too few data.** *How to notice:* count the unknown numbers. If there are nearly as many as data, the fit is perfect and worth nothing.

**Believing the edge.** No hit in five tries gives the estimate 0, and ten cloudy tubes of ten give infinity. *How to notice:* the estimate lies at the end of its range. Then give a limit, not a number.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** At a fair there is a machine with a claw. The owner says: "One try in ten wins." You have watched 40 tries and seen 3 wins.

- (a) Write down the likelihood of a win chance p, and find the best p.
- (b) How many times better does the best world explain the 40 tries than the world of the owner? (0.9/0.925 to the power 37 is 0.363.)
- (c) A neighbour says it is one in five. How many times better is the best world than that one? (0.8/0.925 to the power 37 is 0.00465.)
- (d) What do you say to the two?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$L(p)=p^3(1-p)^{37}$$, best p = 3/40 = 0.075.

(b) L(0.1)/L(0.075) = (0.1/0.075)³ · 0.363 = 2.370 · 0.363 = 0.86. So the best world is only 1.16 times better.

(c) (0.2/0.075)³ · 0.00465 = 18.96 · 0.00465 = 0.088. The best world is 11 times better.

(d) The owner may be right, the data have nothing against it. The neighbour's number explains the 40 tries badly.

**Check.** The width of the hill is √(0.075 · 0.925/40) = 0.042. So 0.1 is 0.6 widths away, and 0.2 is 3 widths. ✓

**Answer:** (a) 0.075. (b) 1.16 times. (c) 11 times. (d) 0.1 is possible, 0.2 hardly.

</details>

**2.** In a city run the runners carry the numbers 1 to N. You are standing at the edge and see five of them: 12, 19, 44, 50 and 230.

- (a) What does the recipe "twice the average, minus 1" give?
- (b) What is wrong with this answer?
- (c) What does the recipe with the gaps give?
- (d) A friend says that the first 50 numbers are for the club runners, and that these start in front. What does that do to all the recipes?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The average is 355/5 = 71. So 141.

(b) You have seen the number 230. *The recipe throws away what it knows*, for it only looks at the average.

(c) 230 + (230 − 5)/5 = 275.

(d) They all need that each number is equally likely to be seen. If you stood where the club runners pass, then the small numbers come too often, and you must not use them. What is left is one number, 230.

**Check.** 230 · (1 + 1/5) − 1 = 275, the short form of the recipe. ✓

**Answer:** (a) 141. (b) It is less than 230. (c) 275. (d) They are no longer allowed.

</details>

**3.** A mountain rescue team has written down its calls for ten weeks: 2, 0, 1, 4, 3, 1, 0, 2, 5, 2. Take the Poisson distribution with the average λ.

- (a) Write ln L, without the parts that do not contain λ.
- (b) Find the best λ.
- (c) Find the width of the hill from the second derivative.
- (d) In how many weeks of a year does the team expect no call? (e⁻² = 0.135.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each week gives k ln λ − λ. Together 20 ln λ − 10λ.

(b) 20/λ − 10 = 0, so λ = 2. The mean, as in the table.

(c) (ln L)″ = −20/λ² = −5. So s = √(1/5) = 0.45.

(d) 52 · 0.135 = 7 weeks.

**Check.** The mean of n Poisson counts has the error √(λ/n) = √0.2 = 0.45. The same as (c). ✓

**Answer:** (a) 20 ln λ − 10λ. (b) 2. (c) 0.45. (d) 7.

</details>

**4.** You want the average μ of a quantity. You have 9 independent values with σ = 6. From experience you believe that μ is about 50. Four recipes: *A* takes the first value only. *B* takes the mean of all nine. *C* takes the middle between that mean and 50. *D* says "50" without looking.

- (a) Find bias, scatter and error² of each recipe if μ = 50 is true.
- (b) The same for μ = 60.
- (c) For which μ is C better than B?
- (d) What do you learn from this about recipes without bias?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) No recipe has a bias here. The scatters are 6, 2, 1 and 0. So error² = 36, 4, 1, 0.

(b) A and B: no bias, so 36 and 4. C: its average is 55, so the bias is −5 and error² = 25 + 1 = 26. D: 100.

(c) Error² of C is 1 + (μ − 50)²/4. It is below 4 for $$\lvert μ-50\rvert$$ < √12 = 3.5.

(d) A bit of belief helps if it is nearly true, and hurts if it is not. *A recipe without bias is a recipe without an opinion.* That is safe, and not always the best.

**Check.** At the edge, μ = 53.46, C has the bias −1.73 and error² = 3 + 1 = 4. ✓

**Answer:** (a) 36, 4, 1, 0. (b) 36, 4, 26, 100. (c) Between 46.5 and 53.5.

</details>

**5.** Five values from a bell: 8, 11, 9, 14, 13.

- (a) Find the best σ² by maximum likelihood.
- (b) Find the estimate without bias, with n − 1.
- (c) The sum of the squares has the average (n − 1)σ² and the variance 2(n − 1)σ⁴. Find error² for the recipes that divide by n − 1, by n and by n + 1, for n = 5.
- (d) Which is the best, and why does nobody use it for reports?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The mean is 11, the squares are 9 + 0 + 4 + 9 + 4 = 26. 26/5 = 5.2.

(b) 26/4 = 6.5.

(c) Dividing by c gives the average 4σ²/c and the variance 8σ⁴/c². So error² = σ⁴(8/c² + (4/c − 1)²). For c = 4: 0.50. For c = 5: 0.32 + 0.04 = 0.36. For c = 6: 0.222 + 0.111 = 0.333, each times σ⁴.

(d) n + 1 has the smallest error. But it is too small on the average. If you put together many such estimates, the scatter goes away, *and the bias stays.*

**Check.** 8/c² + (4/c − 1)² = 24/c² − 8/c + 1 has its lowest point where 48/c³ = 8/c², so at c = 6. ✓

**Answer:** (a) 5.2. (b) 6.5. (c) 0.50, 0.36 and 0.33 times σ⁴. (d) n + 1.

</details>

### In the wild

**6.** A delivery drone should land on a mark. In five tests it lands off the mark by 1.2, 0.5, 2.1, 1.6 and 0.9 metres. The errors to the east and to the north are independent bells with the average 0 and the same σ. Then the distance r has the density $$\frac{r}{\sigma^2}e^{-r^2/(2\sigma^2)}$$.

- (a) Find the best σ.
- (b) How likely does it land within 3 m of the mark?
- (c) How large must the landing place be so that 999 of 1,000 landings end on it?
- (d) Somebody takes the mean of the five distances as σ. How large is their landing place, compared with yours?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A density with one unknown number and n values: write ln L and look for the top.

(a) ln L = Σ ln r − 2n ln σ − Σr²/(2σ²). The derivative by σ: −2n/σ + Σr²/σ³ = 0, so σ² = Σr²/(2n). The squares: 1.44 + 0.25 + 4.41 + 2.56 + 0.81 = 9.47. σ² = 0.947 and σ = 0.97 m.

(b) $$1-e^{-9/(2\cdot0.947)}=1-e^{-4.75}=0.991$$.

(c) $$e^{-r^2/(2\sigma^2)}=0.001$$, so r = σ√(2 ln 1000) = 0.973 · 3.717 = 3.6 m. But this σ comes from five tests. The width of the hill is σ/(2√n) = 0.22 m, more than a fifth of σ, so a careful person builds the place larger or tests more often.

(d) The mean is 6.3/5 = 1.26 m, so 1.26 · 3.717 = 4.7 m. A radius 1.3 times as large and 1.7 times the area.

**Check.** The mean of r² is 2σ², one σ² for each direction. So σ² = 9.47/5/2 = 0.947. ✓

**Answer:** (a) 0.97 m. (b) 0.991. (c) 3.6 m. (d) 4.7 m.

</details>

**7.** The blood group MN is decided by one gene with two forms, M and N. Each person has two copies. Of 1,000 people 298 are MM, 489 are MN and 213 are NN. Let p be the share of M among all copies. If the copies come together at random, the three kinds have the chances p², 2p(1 − p) and (1 − p)².

- (a) Write the likelihood. Find the best p.
- (b) How many people of each kind does this p expect? Does the model fit?
- (c) How large is the error of p?
- (d) An older test only shows whether a person has an M at all: 787 have one. Find p from this alone.
- (e) The error of (d) is √((1 − q²)/(4n)) with q = 1 − p. How many people does the old test need for the same accuracy?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** You are counting copies, not people.

(a) $$L=p^{2\cdot298+489}(1-p)^{489+2\cdot213}$$, times a number without p. That is 1,085 hits in 2,000: p = 0.5425.

(b) 1,000 · 0.5425² = 294, 2 · 1,000 · 0.5425 · 0.4575 = 496, and 209. Very near.

(c) √(0.5425 · 0.4575/2000) = 0.011.

(d) q² = 0.213, so q = 0.4615 and p = 0.5385.

(e) √(0.787/4000) = 0.0140. The square of 0.0140/0.0111 is 1.6, so 1,600 people. *The old test throws away a third of the information.*

**Check.** (d) by propagation: the share 0.213 has the error √(0.213 · 0.787/1000) = 0.01295, and dividing by the slope 2q = 0.923 gives 0.0140. ✓

**Answer:** (a) 0.5425. (b) 294, 496, 209. (c) 0.011. (d) 0.5385. (e) 1,600.

</details>

**8.** A red light always lasts the same time θ. You arrive at random moments, and you have written down how long you waited whenever it was red, in seconds: 14, 31, 52, 8, 45, 27, 39, 20, 48.

- (a) What is the likelihood of a time θ, and where is its top?
- (b) The largest of n such values has the average nθ/(n + 1). Make a recipe without bias.
- (c) The mean of the waits is θ/2 on the average. Make a second recipe without bias.
- (d) The scatters are θ/√(n(n + 2)) for (b) and θ/√(3n) for (c). Find both, with the θ from (b).
- (e) How many waits would the recipe (c) need to be as good as (b) with nine?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** It is the taxi problem with a continuous number.

(a) Each wait has the density 1/θ from 0 to θ. So $$L=1/\theta^9$$ for θ ≥ 52, and 0 below. The top is at 52.

(b) 52 · 10/9 = 57.8 s.

(c) The mean is 284/9 = 31.6, so 63.1 s.

(d) 57.8/√99 = 5.8 s and 57.8/√27 = 11.1 s.

(e) 3n = 99, so 33 waits.

**Check.** (b) and (c) differ by 5.3 s, and (c) scatters by 11. So they agree. ✓

**Answer:** (a) 52 s. (b) 57.8 s. (c) 63.1 s. (d) 5.8 s and 11.1 s. (e) 33.

</details>

**9.** Two people read the same long text and mark the printing errors, each for themselves. The first finds 30, the second 24, and 20 of them are the same.

- (a) How many different errors have been found?
- (b) Which share of the errors found by the second person has the first one found too? What does that tell you about the first person?
- (c) Estimate how many errors the text has.
- (d) How many are still in it?
- (e) Some errors are easy to overlook, and both overlook them. Is the true number then larger or smaller than your estimate?
- (f) Name two other things that can be counted in this way.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** You are asked for something that nobody has seen. The overlap is the only clue.

(a) 30 + 24 − 20 = 34.

(b) 20/24 = 0.83. The 24 are a sample of all errors. So the first person finds about 83 per cent of all errors.

(c) The 30 are 83 per cent of all: 30/0.833 = 36. In short 30 · 24/20.

(d) 36 − 34 = 2.

(e) Larger. The 24 are then not a fair sample, they are the easy ones. *The overlap is too large, so the estimate is too small.*

(f) Fish in a lake: catch, mark, let go, catch again. Bugs in a program with two testers. People who are missing in a census.

**Check.** The first misses 17 per cent, the second finds 20 of 30, so misses 33 per cent. Both miss 0.167 · 0.333 = 0.056 of the 36, and that is 2. ✓

**Answer:** (a) 34. (b) 0.83. (c) 36. (d) 2. (e) Larger.

</details>

**10.** Forest fires in a region, in hectares, all that were larger than 1: 1.2, 1.5, 1.1, 3.0, 1.8, 7.4, 2.2, 1.3, 1.6, 22. A model says that a fire is larger than x with the chance $$x^{-a}$$, for x ≥ 1.

- (a) Find the density, and show that the best a is n/Σ ln x.
- (b) The logarithms are 0.182, 0.405, 0.095, 1.099, 0.588, 2.001, 0.788, 0.262, 0.470 and 3.091. Compute a.
- (c) The width of the hill is a/√n. What does it say here?
- (d) How likely is a fire of more than 100 hectares? Give the range for a one width smaller and one width larger.
- (e) What is the average size of a fire in this model? What do you say to an insurance that asks for it?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A power law. Its estimate runs through the logarithms, as in [lesson 4.6](/math/exponentials-and-logarithms/power-laws-and-scaling/).

(a) The density is minus the derivative: $$a\,x^{-a-1}$$. ln L = n ln a − (a + 1)Σ ln x. The derivative n/a − Σ ln x is 0 for a = n/Σ ln x.

(b) The sum is 8.98, so a = 1.11.

(c) 1.11/√10 = 0.35. So a lies about between 0.76 and 1.47.

(d) $$100^{-1.11}=0.006$$. For 0.76 it is 0.03 and for 1.47 it is 0.001. *A factor of 26 between two worlds that both fit.*

(e) a/(a − 1) = 10 hectares for a = 1.11. But for a ≤ 1 the average is infinite, and that is within the error. An honest answer is: these ten fires do not tell.

**Check.** The integral of $$x\cdot a\,x^{-a-1}$$ from 1 on is a/(a − 1) for a > 1. ✓

**Answer:** (b) 1.11. (c) ±0.35. (d) 0.006, from 0.001 to 0.03. (e) 10 ha, but nearly undetermined.

</details>

### Stretch

**11.** You have seen k hits in n = 10 tries. The usual recipe says k/n. Another one says (k + 1)/(n + 2): *pretend that you have seen one hit and one miss before.*

- (a) What do the two say for 0 of 10?
- (b) Find bias and variance of the second recipe for a true share p.
- (c) Compare error² of both for p = ½ and for p = 0.05.
- (d) For which p is the second recipe better? *Hint: write everything with u = p(1 − p).*

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 0 and 1/12 = 0.083.

(b) The average is (np + 1)/(n + 2), so the bias is (1 − 2p)/(n + 2). The variance is np(1 − p)/(n + 2)².

(c) For p = ½: 0.025 against 2.5/144 = 0.017. For p = 0.05: 0.00475 against (0.475 + 0.81)/144 = 0.0089.

(d) (1 − 2p)² = 1 − 4u. So the second has (10u + 1 − 4u)/144 = (6u + 1)/144, the first u/10. The second is better for 60u + 10 < 144u, so u > 10/84 = 0.119. That is p between 0.14 and 0.86.

**Check.** p = 0.138: u = 0.1190. First 0.0119, second 1.714/144 = 0.0119. ✓

**Answer:** (a) 0 and 0.083. (c) 0.025 against 0.017, and 0.0048 against 0.0089. (d) Between 0.14 and 0.86.

</details>

**12.** The bound 1/(nI), three times.

- (a) A Poisson count with the average λ. Find U, and I = Var(U). Does the mean reach the bound?
- (b) A bell with known σ. Find I for μ. The median of n values has the variance (π/2)σ²/n for large n. How many values does it need to be as good as the mean of 100?
- (c) Then why would anybody use the median?
- (d) In problem 8 the recipe (b) has the variance θ²/(n(n + 2)). This is below every constant times 1/n, if n is large. Which step of the proof does not hold there?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ln p = k ln λ − λ − ln k!. U = k/λ − 1. Var(U) = λ/λ² = 1/λ. So the bound is λ/n, and this is the variance of the mean. Reached.

(b) ln p = −(x − μ)²/(2σ²) + const, U = (x − μ)/σ², I = 1/σ². The bound σ²/n is reached by the mean. The median needs 100 · π/2 = 157 values.

(c) The bound holds *if the source is a bell*. With a giant now and then the mean is thrown far off, and the median hardly notices.

(d) "The derivative of a sum that is always 1 is the sum of the derivatives." Here the integral goes from 0 to θ. Its end moves with θ. Then ∂/∂θ (1/θ) alone gives −1/θ² · θ = −1/θ, not 0.

**Check.** For the median of a bell the density in the middle is 1/(σ√(2π)), and 1/(4n · density²) = 2πσ²/(4n) = πσ²/(2n). ✓

**Answer:** (a) 1/λ, yes. (b) 1/σ², 157. (c) Because of giants. (d) The derivative goes past a moving end.

</details>

**13.** A laboratory measures each of k samples twice, to find out how accurate its instrument is. The values of sample i are x and y, both μᵢ plus an error with the same σ. The μᵢ are different and unknown.

- (a) What is the best μᵢ?
- (b) Show that the best σ² is Σ(x − y)²/(4k).
- (c) What is the average of this recipe? Where does it go for k → ∞?
- (d) Four samples: (10.1, 10.5), (7.2, 6.8), (12.0, 12.6), (9.3, 9.1). Find σ by maximum likelihood, and the right one.
- (e) More and more data, and still wrong. What has gone wrong with the promise "every wrong world loses"?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The mean m = (x + y)/2 of its two values.

(b) x − m = (x − y)/2 and y − m = −(x − y)/2, so each sample gives (x − y)²/2 as the sum of its squares. There are 2k values, so σ² = Σ(x − y)²/2/(2k).

(c) x − y has the variance 2σ². So the average is k · 2σ²/(4k) = σ²/2. By the law of large numbers it goes to σ²/2 *and not to σ²*.

(d) The squares of the differences: 0.16 + 0.16 + 0.36 + 0.04 = 0.72. ML: 0.72/16 = 0.045, σ = 0.21. Right: 0.72/8 = 0.09, σ = 0.30.

(e) With each new sample a new unknown μᵢ comes in. For 2k numbers there are k + 1 unknowns. The number of worlds grows as fast as the data. *Each μᵢ is fitted to its own two values, and that eats up half of the scatter.*

**Check.** With n values for each sample the factor would be (n − 1)/n. For n = 2 it is ½, for n = 100 it does not matter. ✓

**Answer:** (b) Σ(x − y)²/(4k). (c) σ²/2. (d) 0.21, and 0.30 is right. (e) Too many unknowns.

</details>

## In a paper

A. P. Dempster, N. M. Laird and D. B. Rubin, "Maximum likelihood from incomplete data via the EM algorithm", *Journal of the Royal Statistical Society, Series B* 39, 1977. It is one of the most cited papers of statistics. The question: what do you do if the likelihood would be easy, but a part of the data is missing? The answer has two steps. Fill in what is missing, with what you would expect. Estimate as if it were real. Then again, with the better estimate. The authors call it the **EM algorithm**, for "expectation" and "maximization".

You have nearly done it already. For the lynx we had $$60/\lambda=40/(1-e^{-\lambda})$$. On the right stands the number of *all* lynx, if λ is true. So guess λ, calculate how many there are in all, take the average over all of them, and begin again.

**Count along.** The first example of the paper has 197 animals. By a model from genetics they fall into four kinds, and the chances of the kinds depend on one unknown number π:

| Kind | Count | Chance |
| --- | --- | --- |
| 1 | 125 | ½ + ¼π |
| 2 | 18 | ¼ − ¼π |
| 3 | 20 | ¼ − ¼π |
| 4 | 34 | ¼π |

(Here π is not the number of the circle.) The likelihood is a product with the factor $$(\tfrac12+\tfrac14\pi)^{125}$$. This sum in the brackets is what makes it awkward. Without it everything would be hits and misses, as with the blood groups.

Now the idea. The authors "represent y as incomplete data from a five-category multinomial population", "the idea being to split the first of the original four categories into two categories." One part has the chance ½, the other ¼π. Nobody has seen how the 125 are divided. But if we knew, the first part would tell us nothing about π. The rest would be $$x_2+34$$ hits and 18 + 20 misses, where $$x_2$$ is the size of the second part.

{% include figure.html name="es-em" caption="The 197 animals. The kind with 125 animals is a mixture of two sorts that look alike. For the best π about 95 of them belong to the sort that tells nothing, and about 30 to the sort that counts as a hit." %}

**Work it.**

- (a) Suppose π = 0.5. How many of the 125 do you expect in the second part? This is the "expectation step".
- (b) Now estimate π as if this number were real: hits divided by hits and misses. This is the "maximization step".
- (c) Do both steps once more.
- (d) The method stands still when a step gives π again. Show that this leads to 197π² − 15π − 68 = 0, and solve it.
- (e) Show that this is also the place where the likelihood of the *real* data has its top.
- (f) How accurate is the estimate? Use the second derivative of ln L.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The two parts have the chances ½ and ⅛, so the second gets a fifth: 125 · 0.125/0.625 = 25.

(b) (25 + 34)/(25 + 34 + 38) = 59/97 = 0.608.

(c) ¼ · 0.608 = 0.152, and 125 · 0.152/0.652 = 29.1. Then 63.1/101.1 = 0.624. The next steps give 0.6265, 0.6268, 0.6268.

(d) The second part is 125π/(2 + π). So π(125π/(2 + π) + 72) = 125π/(2 + π) + 34. Multiply by 2 + π:

$$\begin{aligned} 125\pi^2+72\pi(2+\pi) &= 125\pi+34(2+\pi) \\[2pt] 197\pi^2-15\pi-68 &= 0 \end{aligned}$$

So π = (15 + √53809)/394 = 0.6268.

(e) ln L = 125 ln(2 + π) + 38 ln(1 − π) + 34 ln π + const. The derivative is

$$\frac{125}{2+\pi}-\frac{38}{1-\pi}+\frac{34}{\pi}$$

Set it to 0 and multiply by π(1 − π)(2 + π). You get −197π² + 15π + 68 = 0, the same equation.

(f) 125/(2 + π)² + 38/(1 − π)² + 34/π² = 18.1 + 272.9 + 86.5 = 377.5. So s = 1/√377.5 = 0.051.

</details>

**What came out.** Table 1 of the paper shows eight steps. The gap to the best value shrinks each time by nearly the same factor, 0.1328. The authors explain this number: *it is the share of the information that is missing.* If you had seen how the 125 divide, the curvature at the top would be 435.3. Without that you have 377.5, and 1 − 377.5/435.3 = 0.133. If little is missing, the method is fast. If most is missing, it crawls. With the lynx the factor is 0.63.

And the likelihood never gets worse from one step to the next. That is the main theorem. So the method can be used wherever somebody can say "if I only knew which of them": which customer belongs to which group, which gene stands on which of the two copies, which word of one language belongs to which word of another.

**Read closely.** Three things.

*A sign.* The second column of Table 1 is headed "π(p) − π*", the estimate minus the best value. The numbers in it are all positive: 0.126821498 for the start. But the start was 0.5 and the best value is 0.6268, so the difference is −0.1268. The column really shows the best value minus the estimate. It does no harm. In the ratio of the next column the sign cancels.

*A proof with a hole.* Theorem 2 says that the steps settle at one place. The proof shows that the sum of the *squares* of the steps is as small as you like from some step on, formula (3.13). Then comes the word "whence", and after it the claim that the square of the *whole way* from step p to step p + r is small too, formula (3.14). That does not follow. Take steps of the lengths 1, ½, ⅓, ¼ and so on, all in the same direction. The sum of their squares is finite. But the way has no end, by [lesson 11.1](/math/series-and-approximation/infinite-series/). In 1983 C. F. Jeff Wu published a correct analysis. *The method was right and has been used ever since. The proof that the likelihood never gets worse was right too. The proof that the steps settle was not.*

*The top, or only a top.* The steps climb, but nobody says to the highest hill. In the discussion that was printed with the paper one speaker showed an example with 12 observations where the method stops at a saddle point if it starts in the wrong place. The same speaker had run it on many simulated data sets: "it is not unusual for about 5 per cent of the cases to converge to different local maxima." So start from several places.

**Four things for a reader.** First, look for the likelihood. When a paper says "we maximise the log-likelihood" or "we minimise the negative log-likelihood", it does what you have done here with the seeds. Second, ask what the hidden part is. Third, an estimate with a hat is a recipe: look for its bias and its error. Fourth, a famous paper can have a wrong proof. Try each "whence" on a small example.

## In code

Optional. Nothing later depends on it.

First 20,000 evenings in front of the café: average, scatter and error of the three recipes, with 8 and with 32 taxis. Then the two steps of the paper.

```python
"""Three recipes for the taxis, and the EM algorithm for 197 animals."""
import math
import random


def recipes(seen):
    """Largest number, twice the mean, one more gap."""
    n, top = len(seen), max(seen)
    return top, 2 * sum(seen) / n - 1, top + (top - n) / n


def judge(taxis, n, evenings, rng):
    """Average, scatter and error of the three recipes."""
    rows = [recipes(rng.sample(range(1, taxis + 1), n))
            for _ in range(evenings)]
    out = []
    for column in zip(*rows):
        mean = sum(column) / evenings
        var = sum((v - mean) ** 2 for v in column) / evenings
        out.append((mean, math.sqrt(var),
                    math.sqrt(var + (mean - taxis) ** 2)))
    return out


def em(p, steps):
    """Fill in the hidden split of the 125, then count, and again."""
    path = [p]
    for _ in range(steps):
        hidden = 125 * (p / 4) / (1 / 2 + p / 4)
        p = (hidden + 34) / (hidden + 34 + 18 + 20)
        path.append(p)
    return path


if __name__ == "__main__":
    rng = random.Random(11)
    names = ("largest", "twice the mean", "one more gap")
    for n in (8, 32):
        print(f"{n:2} taxis seen    average scatter  error   (truth: 431)")
        for name, row in zip(names, judge(431, n, 20000, rng)):
            print(f"  {name:15}{row[0]:7.1f}{row[1]:8.1f}{row[2]:7.1f}")
    best = (15 + math.sqrt(53809)) / 394
    print(f"\nEM, best value {best:.6f}")
    path = em(0.5, 5)
    for a, b in zip(path, path[1:]):
        print(f"  {a:.6f}   gap {best - a:.6f}   "
              f"next gap / gap {(best - b) / (best - a):.4f}")
```

It prints:

```text
 8 taxis seen    average scatter  error   (truth: 431)
  largest          384.0    42.8   63.6
  twice the mean   430.9    86.5   86.5
  one more gap     431.0    48.2   48.2
32 taxis seen    average scatter  error   (truth: 431)
  largest          418.8    12.2   17.3
  twice the mean   431.0    42.6   42.6
  one more gap     430.9    12.6   12.6

EM, best value 0.626821
  0.500000   gap 0.126821   next gap / gap 0.1465
  0.608247   gap 0.018574   next gap / gap 0.1346
  0.624321   gap 0.002500   next gap / gap 0.1330
  0.626489   gap 0.000333   next gap / gap 0.1328
  0.626777   gap 0.000044   next gap / gap 0.1328
```

With four times as many taxis the second recipe becomes twice as good, and the third one nearly four times. In the last column you see the factor 0.1328 from the paper.

**Your turn.** Use the same two steps for the lynx of Example 3. Start with the wrong value 1.5. Calculate how many animals there are in all if it were true, then take the 60 pictures over all of them, and again. How many steps do you need?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def lynx(rate, steps):
    """Fill in the animals never seen, then estimate, and again."""
    for step in range(steps + 1):
        everybody = 40 / (1 - math.exp(-rate))
        if step in (0, 1, 2, 5, 10, 20, 40):
            print(f"{step:4} {rate:8.4f} {everybody - 40:8.2f}"
                  f" {everybody:8.2f}")
        rate = 60 / everybody


print("step     rate   unseen      all")
lynx(1.5, 40)
```

```text
step     rate   unseen      all
   0   1.5000    11.49    51.49
   1   1.1653    18.12    58.12
   2   1.0323    22.13    62.13
   5   0.9075    27.06    67.06
  10   0.8773    28.48    68.48
  20   0.8742    28.63    68.63
  40   0.8742    28.63    68.63
```

The first line is the wrong turn of Example 3, with 11 unseen animals. Every step sees that there are more, and lowers the rate. After about twenty steps it stands still at 0.874 and 69 lynx. *The method is slow here because so much is missing.*

</details>
