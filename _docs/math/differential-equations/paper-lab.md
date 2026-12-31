---
title: "Paper Lab 15: Differential Equations. Kermack and McKendrick 1927, Lorenz 1963 and Chen 2018"
description: "Three papers and one question: what does a small change at the beginning do at the end? In 1927 two Scots showed that an epidemic stops although there are still people it could infect, and that its size hardly depends on how it began. In 1963 Edward Lorenz found three short equations in which everything depends on it. In 2018 a group in Toronto turned a neural network into an equation, and calculated this worth by walking back. You repeat all three by hand, and find a root too many, a misprint in a famous table, and a surprising result that was taken back eight years later."
kind: practice
level: Advanced
time: 12 h
math: true
prereqs:
  - /math/differential-equations/mixed-practice/
next:
  - /math/vector-calculus/vector-fields/
---

Three papers, and one question that goes through all of them: *what does a small change at the beginning do at the end?*

In the first paper it does almost nothing. A disease comes into a town. Whether one ill person brings it or ten, in the end nearly the same number of people has had it. But there is a threshold. If the town lies just below it, nothing happens. If it lies just above it, there is an epidemic.

In the second paper it does everything. Three short equations describe a layer of air that is warmed from below. Two starts that agree in the first three digits stay together for a while. Then they part, and after that they have no more to do with each other than two strangers. From this Edward Lorenz drew a conclusion about the weather of the week after next.

In the third paper somebody wants to *know* the worth of a small change. A computer that is to learn must find out, for each of its many thousand numbers, what a small push on it does to the result. If the computer is itself a differential equation, this worth obeys a differential equation too, and one solves it backwards.

The three papers do not need each other. Kermack and McKendrick are Parts 1 to 4, Lorenz is Parts 5 to 8, and Chen and colleagues are Parts 9 to 12. Take one or two sittings for each. You need a pocket calculator. In Part 12 you will find that two of the papers contain the same sentence in different words, fifty-five years apart.

## The papers

- W. O. Kermack and A. G. McKendrick, "A Contribution to the Mathematical Theory of Epidemics", Proceedings of the Royal Society of London, Series A, volume 115, number 772, 1 August 1927, pages 700 to 721.
- Edward N. Lorenz, "Deterministic Nonperiodic Flow", Journal of the Atmospheric Sciences, volume 20, March 1963, pages 130 to 141.
- Ricky T. Q. Chen, Yulia Rubanova, Jesse Bettencourt and David Duvenaud, "Neural Ordinary Differential Equations", 32nd Conference on Neural Information Processing Systems (NeurIPS 2018), arXiv 1806.07366.

A warning about the third one. A paper on arXiv can change. There are six versions of this one. The first is of June 2018, and this page uses the sixth, of 9 October 2026. In Part 12 you will see that it matters which of them you have.

Three dictionaries, one for each paper. Kermack and McKendrick:

- **N** is the number of people per unit of area at the beginning. They call it the density. **x**, **y** and **z** are those who are still unaffected, those who are ill, and those who are "removed", that is, well again or dead.
- **θ** is the age of an illness, counted from the infection. $$\phi_\theta$$ says how infectious somebody of this age is, and $$\psi_\theta$$ is the chance to be removed at this age.
- $$v_t$$ is the number of new cases at the time t. $$y_0$$ people are infected at the beginning.
- In the simple case both are fixed: **κ** for the infecting and **l** for the removing. In lesson 15.8 these were β/N and γ.

Lorenz:

- **X**, **Y**, **Z** are the three unknowns, and a dot is the derivative. We write X′, Y′ and Z′.
- **σ**, **r** and **b** are three fixed numbers. He takes σ = 10, b = 8/3 and r = 28.
- **C** and **C′** are the two states of rest in which the air turns evenly.

Chen and colleagues:

- **h** or **z** is the state, a long list of numbers. **t** is the depth in the network, and not a time that a clock could show.
- **θ** stands for all the numbers that are learned. (Not the age of an illness.) **f** is the network that says how fast the state changes.
- **L** is the loss, a number that should become small. **a(t)** is the slope of L if you push the state at the depth t. They call it the **adjoint**.

## The question

*Why does an epidemic stop?* One would think: because everybody has had it. Or: because the germ has become weak. The authors of the first paper know both explanations, and show that neither is needed.

*Can one know the weather in a month?* A computer calculates tomorrow's weather from today's. So let it run on. If the law is right and the computer makes no mistakes, what should go wrong?

*How does one teach something to an equation?* A network has layers, and one can go back through them, layer by layer, and give each its share of the blame. An equation has no layers. So where does one go back?

## Part 1: An epidemic with a calendar

In lesson 15.8 an ill person had the same chance to recover on every day, and was equally infectious on every day. That is comfortable, and hardly true. With most diseases you are not infectious on the first day, then very much so, then less. Kermack and McKendrick begin with the general case. Most people who quote their paper do not know that.

They divide the time into steps, say days, and give every illness an *age*. Their list of the ill looks like a school with classes. Every evening each class moves up by one, and some leave school. The newly infected form the new class 0.

This table is ours, for a disease that we have thought up. The third column is the chance with which one ill person of this age infects *one certain* unaffected person on that day.

| age | leaves | infects |
| --- | --- | --- |
| 0 | 0 | 0 |
| 1 | 0.2 | 0.0005 |
| 2 | 0.5 | 0.00125 |
| 3 | 1 | 0.00125 |

**1.** In the paper these columns are called ψ and φ.

- (a) $$B_\theta$$ is the share of those infected who are still ill at the age θ. Find it for θ = 0, 1, 2, 3, 4. The paper says that the sum of all $$B_\theta$$ is the average duration of a case. Check this by counting who is ill for how many days.
- (b) $$A_\theta = \phi_\theta B_\theta$$ is what one case, *counted from the beginning*, contributes on the day θ. Find it. What does the sum A mean, and what does A · N mean?
- (c) In a town with N = 1,000 people, 10 are infected on day 0. Find the new cases of days 1, 2 and 3.
- (d) If you go on like this, most new cases come on day 11. On the morning of day 10 there are 665 people unaffected, on the morning of day 11 there are 576, and on the morning of day 12 there are 486. What is special about these numbers?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Nobody leaves at the age 0, so $$B_0 = B_1 = 1$$. After day 1 a fifth leaves, so $$B_2 = 0.8$$. After day 2 half of these leave, so $$B_3 = 0.4$$, and $$B_4 = 0$$. The sum is 1 + 1 + 0.8 + 0.4 = 3.2 days. Counted directly: 20 per cent are ill on two days (ages 0 and 1), 40 per cent on three, and 40 per cent on four. That makes 0.4 + 1.2 + 1.6 = 3.2 days.

*That is worth remembering for its own sake.* You get a mean duration by adding up, over all days, the share that is still there. It is the rule of lesson 14.4 for the mean of a waiting time.

(b) A₁ = 0.0005 · 1 = 0.0005. A₂ = 0.00125 · 0.8 = 0.001. A₃ = 0.00125 · 0.4 = 0.0005. The sum A = 0.002 is the chance that one case infects one certain person at some time during its whole course. (Added up as if the person could be hit more than once, which makes no difference with such small numbers.) So A · N = 2 is the number of people whom one case infects when everybody around it is unaffected. It is the R₀ of lesson 15.8.

(c) On each day: those unaffected in the morning, times all that is given off.

$$\begin{aligned} v_1 &= 990\cdot 0.0005\cdot 10 = 4.95 \\[4pt] v_2 &= 985.05\,(0.0005\cdot 4.95 + 0.001\cdot 10) \\[4pt] &= 985.05\cdot 0.012475 = 12.29 \\[4pt] v_3 &= 972.76\,(0.0005\cdot 12.29 \\ &\qquad + 0.001\cdot 4.95 + 0.0005\cdot 10) \\[4pt] &= 972.76\cdot 0.016095 = 15.66 \end{aligned}$$

Half people do not exist. These are averages over many such towns.

(d) During day 11 the number of the unaffected passes through 500. That is 1/A. With 500 unaffected people each case infects only A · 500 = 1 other person. *From there on each generation is smaller than the one before.* This is why the wave turns, although half of the town is still unaffected.

**Check.** The new cases of day 11 are 576.45 · 0.1572 = 90.62, and 576.45 − 90.62 = 485.83.

**Answer:** (a) 1, 1, 0.8, 0.4, 0. Mean 3.2 days. (b) 0.0005, 0.001, 0.0005. A · N = 2 is the number whom one case infects at the beginning. (c) 4.95, 12.29, 15.66. (d) The wave turns when the number of the unaffected goes through 1/A = 500.

</details>

**2.** Now a second disease. It is called the quick one. It gives off everything on day 1: A₁ = 0.002, and all others are 0. So it has the same A.

- (a) At the beginning nearly everybody is unaffected. Then the new cases grow by the same factor g every day. Show that $$1 = N\sum_\theta A_\theta\,g^{-\theta}$$. Find g for both diseases, and the time in which the cases double.
- (b) Assume that the quick disease has 600 new cases on one day, and that 700 people are still unaffected. How many new cases does the rule of Problem 1 give for the next day? Where is the mistake?
- (c) Repair it. A person who meets the danger s on one day escapes with the chance $$e^{-s}$$. Show that then, for *every* calendar,

$$\ln x_{\text{end}} = \ln x_{\text{start}} - A\cdot(\text{all who fell ill})$$

- (d) With this rule one gets, for N = 1,000 and 10 people at the beginning, x = 199.8 at the end for both diseases. Test it. What does this say about the calendar?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Put $$v_t = g^t$$ into the rule, with x = N. Then $$g^t = N\sum A_\theta\,g^{t-\theta}$$, and you divide by $$g^t$$. For the quick one 1 = 2/g, so g = 2, and the cases double every day. For the first one

$$\begin{aligned} 1 &= \frac{0.5}{g} + \frac{1}{g^2} + \frac{0.5}{g^3} \\[4pt] g^3 &= 0.5g^2 + g + 0.5 \end{aligned}$$

With g = 1.44 the left side is 2.986 and the right side 2.977. So g = 1.44, and the cases double in ln 2/ln 1.44 = 1.9 days. (The sum is a present value, as in lesson 15.5. What comes later counts for less in a growing epidemic. The paper has the same sum with $$e^{-zt}$$, as a Laplace transform.)

(b) 700 · 0.002 · 600 = 840 new cases among 700 people. The rule adds the chances up, as if one person could be infected twice. For a short step and small numbers that does no harm. Here it does.

(c) On each day $$x_{\text{new}} = x\,e^{-s}$$, so ln x falls by s. Over the whole epidemic ln x falls by the sum of all s. In this sum every case occurs exactly once with A₁, once with A₂, once with A₃. So each case contributes A, no matter how A is spread over the days, and the sum is A times the number of all cases.

(d) All who fell ill are 1,000 − 199.8 = 800.2, the ten of the beginning included. So 990 · $$e^{-0.002\cdot 800.2}$$ = 990 · 0.2018 = 199.8. *The calendar decides how fast it goes and how high the wave is. It does not decide how many have had it in the end.*

{% include figure.html name="lab15-waves" caption="Two diseases with the same A. The new cases per day in a town of 1,000. The quick one is over after two weeks, and its worst day is twice as bad. In both cases 200 people are spared." %}

**Check.** Is this true of real towns? Only if nobody changes their behaviour. In a slow epidemic people have time to do something, and then x at the end is different.

**Answer:** (a) 2 and 1.44. Doubling in 1 day and in 1.9 days. (b) 840 of 700. Somebody would be infected twice. (c) Each case takes A off ln x, whenever it gives it off. (d) 990 · 0.2018 = 199.8. It sets the speed, not the end.

</details>

*Read closely.* On page 703 the authors write, as equation (3), that $$x_t$$ is what is left after the new cases of the day t. On page 704, as equation (7), they write "By definition" that $$-v_t = x_{t+1} - x_t$$. Then $$x_t$$ is what was there *before* the new cases of the day t. Both cannot be true. We have used (7). For the paper this does no harm, because in the next section the step goes to zero, and evening and morning become the same. But if you want to program the scheme, you must decide. *When a paper goes from steps to a derivative, slips of one step disappear without a trace. If you go the way back, they return.*

## Part 2: The end without the way

Now the step goes to zero. The paper writes down integral equations that nobody can solve. And then the authors do something elegant: they do not solve them, and still say how it ends. If p is the share of the town that is infected, they get, as equation (20):

$$-\log\frac{1-p}{1-\frac{y_0}{N}} = A\,N\,p$$

**3.** You have already derived it.

- (a) Get this equation from Problem 2 (c).
- (b) Leave y₀ out, because it is small. Find p for A · N = 2, starting at p = 0.8. How many of the 1,000 are spared?
- (c) If one person brings the disease, 202.8 are spared, with 10 it is 199.8, and with 100 it is 171.7. What does this say about the question of this lab?
- (d) Show that p can never be 1. Show also: if A · N is 1 or less, only p = 0 is left. (*Hint:* $$-\ln(1-p) = p + p^2/2 + p^3/3 + \dots$$)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At the start N − y₀ people are unaffected, at the end N(1 − p), and Np have fallen ill. So

$$\ln\frac{N(1-p)}{N-y_0} = -A\,N\,p$$

Divide top and bottom by N and change the sign.

(b) $$p = 1 - e^{-2p}$$. From 0.8 you get 0.7981, then 0.7973, 0.7970, 0.7969, 0.7968. So 203 of 1,000 are spared.

(c) From one ill person to ten the end changes by three people in a thousand. (With 100 it changes by 31, but then a tenth of the town is ill from the start.) *The law forgets how it began.* What it does not forget is A · N.

(d) At p = 1 the left side would be infinite, and the right side is A · N. "… an epidemic can never affect all the susceptible members of a limited population", says the paper. And for p above 0 the left side is larger than p, so A · N · p must be larger than p, and A · N larger than 1.

**Check.** −ln(1 − 0.7968) = 1.594, and 2 · 0.7968 = 1.594.

**Answer:** (a) ln x falls by A · N · p. (b) p = 0.797. 203 are spared. (c) Hardly anything: 3 in 1,000 between one and ten. (d) −ln(1 − p) grows without limit, and it is always larger than p.

</details>

**4.** Right at the beginning the paper has a sentence that one has to read twice:

> … the greater the population density at the beginning of the epidemic, the smaller will it be at the end of the epidemic.

- (a) A = 0.002. Three towns have 600, 1,000 and 1,500 people per unit of area. In the end 412, 203 and 89 of them have been spared. Check the first and the last with the equation of Problem 3 (without y₀).
- (b) Show that $$x\,e^{-Ax}$$ has the same value before and after the epidemic.
- (c) Where is the hill $$x\,e^{-Ax}$$ highest? Explain the sentence of the paper with this hill, without calculating.
- (d) A town with 450 people per unit of area is spared, because it is below the threshold. A neighbouring town with 600 gets the epidemic. In which of them are there more people afterwards who have not had it? If the disease comes again next year, which town must be afraid?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 600: 188 have been ill, and 600 · $$e^{-0.002\cdot 188}$$ = 600 · 0.6866 = 412. 1,500: 1,411 have been ill, and 1,500 · $$e^{-2.822}$$ = 1,500 · 0.0595 = 89.

(b) ln x + A · (number of the ill) stays the same, and the number of the ill is N − x. So ln x − A x = ln N − A N. Take e to the power of both sides.

(c) The derivative is $$e^{-Ax}(1 - Ax)$$, so the top is at x = 1/A = 500. That is the threshold. *The epidemic carries the town over the hill to the point on the other side that lies equally high.* The further you start to the right, the lower you are, and the further left you land.

{% include figure.html name="lab15-hill" caption="The hill for A = 0.002. Its top is the threshold, 500. Each town starts on the right and lands on the left at the same height. The further out it starts, the further in it lands." %}

(d) 450 in the first town, 412 in the second. Both are below 500, so neither has to be afraid, as long as nobody is born or moves in. But the first is closer to the edge: 51 newcomers are enough there. *A town that was lucky is not a town that is safe.*

**Check.** The height for 600 is 600 · $$e^{-1.2}$$ = 180.7, and for 412 it is 412 · $$e^{-0.824}$$ = 180.7.

**Answer:** (a) 600 · 0.6866 = 412 and 1,500 · 0.0595 = 89. (b) ln x − A x is kept. (c) At 1/A = 500. Start and landing lie equally high on both sides. (d) In the spared one, 450 against 412. Neither for the moment, but the spared town lies closer to the edge.

</details>

## Part 3: Twice the excess

The end depends on N alone, and it has a threshold N₀ = 1/A. What happens just above it? The authors expand the logarithm and find a rule that fits on a matchbox:

> … the size of the epidemic will be, to a first approximation, equal to 2*n*, that is to twice the excess …

Here n = N − N₀ is what the town has too much.

**5.** You know the hill of Problem 4. Near its top it looks the same on both sides.

- (a) Read the rule off the hill. Then derive it from $$p + \tfrac{p^2}{2} \approx A\,N\,p$$.
- (b) How good is it? If N lies above the threshold by 5, 20 and 100 per cent, the exact numbers of the ill are 0.098, 0.376 and 1.594 times N₀.
- (c) A town of 500 lies exactly at its threshold (A = 0.002). The germ changes a little and becomes 10 per cent more infectious. How many people are infected now, by the rule? The exact number is 88.
- (d) What does (c) say if the town has only 440 people? And what would you see in the newspaper in both cases, if you did not know about the threshold?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Close to the top the hill is a parabola and symmetric. Start at N₀ + n and you land at N₀ − n. On the way 2n people have fallen ill. By calculation: divide by p, then 1 + p/2 = A N = 1 + n/N₀, so p = 2n/N₀. The number of the ill is p · N, about p · N₀ = 2n.

(b) The rule says 0.10, 0.40 and 2.00. For 5 and 20 per cent it is a little too high, for 100 per cent it is wrong by a quarter. (With N = 2N₀ it would infect the whole town.) *The hill is flatter on the right than on the left. The further you go from the top, the more you notice.*

(c) A is now 0.0022, so the threshold has fallen to 1/0.0022 = 454.5. The town has 45.5 too many, and the rule gives 91. (The authors calculate a little more roughly. In their way the threshold falls by 10 per cent, to 450, and one gets 100.)

(d) 440 is still below 454.5. Nothing happens. The newspaper would report: "In one town nothing, in the next one 88 cases, and there is no difference between the towns." The authors put it like this: "Such great sensitiveness … may help to account for the apparently sporadic occurrence of large epidemics, from very little apparent cause."

*So there is one place after all where a small change does a lot: at the threshold.* It is no contradiction to Part 2. Far above the threshold it hardly matters how many people bring the disease. On which side of the threshold the town lies matters very much. (Close to the threshold even the beginning counts. In a town of 500 with A = 0.002, equation (20) gives 31 ill people if one brings the disease, and 94 if ten do.)

**Check.** With the exact end: 500 − 88 = 412, and 412 · $$e^{-0.0022\cdot 412}$$ = 166.4 = 500 · $$e^{-0.0022\cdot 500}$$.

**Answer:** (a) The hill is symmetric at the top, so n on one side becomes n on the other. (b) 0.10, 0.40, 2.00. Good to about 20 per cent of excess. (c) 91. (d) Nothing. Two towns almost alike, and one has an epidemic.

</details>

**6.** Malaria does not pass from person to person. It goes from a person to a mosquito and from the mosquito to a person. The same is true of plague, with the flea of the rat. The authors write a second law for the intermediate host and mark everything there with a dash. Then:

$$\begin{aligned} -\ln(1-p) &= A'N'\,p' \\[4pt] -\ln(1-p') &= A\,N\,p \end{aligned}$$

- (a) Take p and p′ as small. When is there an epidemic?
- (b) In a village one ill person infects 4 mosquitoes in the whole course of the illness, if all of them are healthy. One infected mosquito infects 0.3 people. Is there an epidemic? What if somebody dries out a pond and half of the mosquitoes disappear?
- (c) Let N be above its threshold by n, and leave N′ as it is. For small n the paper gets, in our words, $$\text{ill} = 2n\,\frac{A'N'}{1+A'N'}$$. Calculate it for A′N′ = 0.1, 1 and 10. When does an intermediate host behave as if there were none?
- (d) For A′N′ = 1 the paper says: "The size of the epidemic is here exactly equal to the excess". With an excess of 10 per cent of N₀ the exact solution is 0.098 N₀. Comment.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For small numbers −ln(1 − p) ≈ p. So p = A′N′p′ and p′ = A N p, and together p = (A N A′N′) · p. If the bracket is below 1, this can only shrink. *One needs A N · A′N′ > 1.* The paper calls 1/(AA′) the "threshold product" for N · N′. Neither the people nor the mosquitoes have a threshold of their own.

(b) 4 · 0.3 = 1.2 > 1, so there is an epidemic. It does not matter that a mosquito infects fewer than one person. If half of the mosquitoes are gone, one ill person infects only 2, and 2 · 0.3 = 0.6. The disease dies out, although there are still mosquitoes. *You need not kill the last one.*

(c) 0.18n, 1.00n and 1.82n. For large A′N′ it goes to 2n. Then there are so many mosquitoes that every ill person reaches everybody through them, as if by touch.

(d) The word "exactly" stands inside a calculation that is itself only an approximation. 0.098 instead of 0.100 is excellent for a rule. But it is not exact. *When you read "exactly" in a paper, look for the last "approximately" before it.*

**Check.** For the pond: if the people were fewer by half instead, the product would also be halved. It is a product, so it does not care which factor you lower. It only matters which one is cheaper.

**Answer:** (a) If A N · A′N′ > 1. (b) 1.2, yes. Then 0.6, no. (c) 0.18n, n, 1.82n. With very many mosquitoes. (d) Exact only in the first approximation: 0.098 instead of 0.100.

</details>

## Part 4: Bombay, 1905 to 1906

Now the case with fixed rates, that is, lesson 15.8 with other letters:

$$\begin{aligned} x' &= -\kappa\,x\,y \\[4pt] y' &= \kappa\,x\,y - l\,y \\[4pt] z' &= l\,y \end{aligned}$$

In July 1906 a wave of plague came to an end in Bombay, which today is called Mumbai. For 31 weeks the deaths had been counted. The authors draw a curve through them:

$$\frac{dz}{dt} = 890\;\text{sech}^2(0.2\,t - 3.4)$$

Here t is in weeks, and sech is 1/cosh, from lesson 7.8. The curve fits. It has been reprinted in many textbooks. This part is about what such a fit is worth.

**7.** Where does this curve come from, and what does it know?

- (a) How many people died in all, according to the curve? When was the worst week?
- (b) Dividing the first law by the third gives $$x = x_0\,e^{-\kappa z/l}$$. The authors replace this by the first three terms of the series. Show that then, with $$R = \kappa x_0/l$$,

$$z' = l\left(y_0 + (R-1)\,z - \frac{R^2}{2x_0}\,z^2\right)$$

- (c) Show that the curve of Bombay obeys $$z' = 4 + 0.4\,z - 0.0000449\,z^2$$. (*Hint:* z = 4,450 · (u + 0.998) with u = tanh(0.2t − 3.4), and z′ = 890(1 − u²).)
- (d) The equation has three numbers. How many constants has the law? Find R, x₀ and y₀ if an ill rat is infectious for 1 day on average (l = 7 per week), for 1 week (l = 1) and for 4 weeks (l = 0.25).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The area under sech² from −∞ to ∞ is 2. So 890 · 2/0.2 = 8,900 deaths. The top is where 0.2t = 3.4, in week 17.

(b) z′ = l · y = l · (N − x − z), and N = x₀ + y₀. With $$e^{-u} \approx 1 - u + u^2/2$$ and u = κz/l = Rz/x₀:

$$N - x - z \approx y_0 + R\,z - \frac{R^2z^2}{2x_0} - z$$

Multiply by l. It is the logistic law of lesson 10.15, with a small push at the start. *That is why the wave of the deaths looks like the bell of a logistic growth.* The two are the same curve.

(c) tanh 3.4 = 0.9978, and z begins at 0. So u = z/4,450 − 0.9978 and

$$\begin{aligned} z' &= 890\left(1 - (\tfrac{z}{4450} - 0.9978)^2\right) \\[4pt] &= 890\,(1 - 0.9956) \\ &\qquad + \tfrac{2\cdot 890\cdot 0.9978}{4450}\,z - \tfrac{890}{4450^2}\,z^2 \\[4pt] &= 3.9 + 0.399\,z - 0.0000449\,z^2 \end{aligned}$$

That is 4, 0.4 and 0.0000449 after rounding.

(d) The law has *four* constants: κ, l, x₀ and y₀. Three equations cannot settle four unknowns. Compare the numbers: l(R − 1) = 0.4, l R²/(2x₀) = 0.0000449 and l y₀ = 4. So you may choose l freely, and the rest follows:

| l | R | x₀ | y₀ |
| --- | --- | --- | --- |
| 7 | 1.06 | 87,000 | 0.6 |
| 1 | 1.40 | 21,800 | 4 |
| 0.25 | 2.60 | 18,800 | 16 |

All three have the same curve, to the last dot. *The fit is perfect three times over, and it does not tell you whether one case infects one other or nearly three.*

**Check.** At the beginning the deaths grow like $$e^{0.4t}$$. They double in ln 2/0.4 = 1.7 weeks. You can read *that* off the curve.

**Answer:** (a) 8,900, week 17. (b) Three terms of the series, times l. (c) 3.9, 0.399 and 0.0000449. (d) Four constants. R = 1.06, 1.40, 2.60 with x₀ = 87,000, 21,800, 18,800.

</details>

**8.** Three critical looks.

- (a) The paper writes the curve, as equation (31), with q as a short name:

$$\frac{dz}{dt} = \frac{l^3}{2x_0\kappa^2}\,\sqrt{-q}\;\text{sech}^2\left(\frac{\sqrt{-q}}{2}\,l\,t - \phi\right)$$

  Here $$-q = (R-1)^2 + 2Ry_0/x_0$$. Test it with l = 1, R = 1.4, x₀ = 21,800, y₀ = 4 and κ = R/x₀. Which height do you get? What is wrong?

- (b) The authors assume that κz/l is small against 1. How large is it at the end, for l = 1? How good are the three terms of the series there?
- (c) Bombay had about a million inhabitants. Put x₀ = 1,000,000 into (c) and (d) of the last problem and find R and l.
- (d) From 1897 to at least 1911 the plague came to Bombay *every year*, with a peak in March or April. What does the law of this paper say about the year after an epidemic? What do you conclude?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) −q = 0.16 + 0.0005 = 0.1605, and the root is 0.4006. The factor in front is $$\frac{l\,x_0}{2R^2}$$ = 21,800/3.92 = 5,561. With the root one gets 5,561 · 0.4006 = 2,228 deaths a week. With −q itself one gets 5,561 · 0.1605 = 893, and that is the curve of Bombay. *The root sign in front is a misprint.* If you take the derivative of their equation (30), the chain rule brings out the root a second time, and root times root is −q. Inside the sech² the root is right.

(b) At the end κz/l = Rz/x₀ = 1.4 · 8,900/21,800 = 0.57. That is not small. $$e^{-0.57}$$ = 0.566, and the series gives 1 − 0.57 + 0.162 = 0.592. So the short equation infects too few. If you let the full law run with the same four constants, you get about 11,100 deaths instead of 8,900.

{% include figure.html name="lab15-plague" caption="The curve of the paper, and the full law with the constants that belong to it for l = 1. The approximation loses a fifth of the deaths. The authors fitted the short equation, so their curve fits, and the constants do not." %}

(c) From l(R − 1) = 0.4 and l R² = 2 · 0.0000449 · 1,000,000 = 89.8 follows R²/(R − 1) = 224.5. That is a quadratic equation, and it has the solutions R = 1.0045 and R = 223.5. In the first case l = 0.4/0.0045 = 89 per week: a rat would be infectious for *two hours*. In the second case l = 0.0018 per week, and it would be infectious for more than ten years. *Both are absurd.* So by this law not more than some tens of thousands can have been at risk, in a city of a million.

(d) After an epidemic the unaffected are below the threshold. Then there should be peace until many new ones have been born or have moved in. But the plague came back every spring. This does not look like a fire that has burnt its wood. It looks like something that depends on the season. Nicolas Bacaër went through the old reports in 2012 and came to exactly this result. The plague of Bombay stopped when it became too hot for the fleas. *A curve that fits is no proof of the reason that one has given for it.*

One must be fair to the authors. They list five assumptions and say: "None of these assumptions are strictly fulfilled", and "deductions as to the actual values of the various constants should not be drawn". The warning stands in small print under the picture. The picture was copied into the textbooks, and mostly without the warning.

**Check.** From 1.0045: 1.0045²/0.0045 = 224.2, and from 223.5: 223.5²/222.5 = 224.5.

**Answer:** (a) 2,228 instead of 893. The root in front should be −q itself. (b) 0.57. The series gives 0.592 instead of 0.566, and the total is a fifth too low. (c) R = 1.0045 with two hours, or R = 223.5 with ten years. (d) It promises peace, and the plague came every spring. The season, and not a lack of the unaffected, ended it.

</details>

## Part 5: From warm air to three numbers

A layer of air or water lies between two plates. The lower one is warm, the upper one is cold. If the difference is small, the air stays at rest, and the heat creeps through it. If it is larger, the warm air rises, cools at the top and sinks again beside it. The layer divides itself into rolls.

{% include figure.html name="lab15-rolls" caption="The rolls between a warm plate and a cold plate. X says how fast they turn, and its sign says in which direction. Y says how much warmer the rising air is than the sinking air." %}

The true law of this is a partial differential equation. Barry Saltzman had written its solution as a sum of sine waves and kept a finite number of them. In certain cases all but three of the unknowns died away, and these three never came to rest. So Lorenz took only these three from the start:

$$\begin{aligned} X' &= 10\,(Y - X) \\[4pt] Y' &= X\,(28 - Z) - Y \\[4pt] Z' &= X\,Y - \tfrac83\,Z \end{aligned}$$

Z says how far the temperature in between has been evened out by the turning. The unit of time does not matter here. We call it simply "a unit".

He knew what he was doing. His equations "may give realistic results" if the heating is a little above the limit. For strong heating they "cannot be expected" to resemble the real air, "in view of the extreme truncation". *Lorenz does not claim that air behaves like this. He looks for the smallest system that never repeats itself.*

**9.** Read the law as you learned in lesson 15.11, before you calculate.

- (a) What does the first equation say? What is its clock?
- (b) In the second equation, what drives the difference Y, and what slows it down? Why does a large Z stop the drive?
- (c) If (X, Y, Z) is a path, show that (−X, −Y, Z) is one too. What does that mean for the rolls?
- (d) Start at (0, 0, 5). What happens? And at (0, 1, 0), how does each of the three begin to change?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) X runs after Y. It is the follower of lesson 15.2, with the clock 1/10 of a unit. *The roll is driven by the difference in warmth, and friction makes sure that it does not lag far behind.*

(b) The turning itself drives it, through X · 28. It carries warm air upwards on one side and cold air downwards on the other. −Y is the loss: the two sides even out. The larger Z is, the less difference in temperature is left between bottom and top that the turning could carry. At Z = 28 it brings nothing more. Above this it works against Y.

(c) Change the signs of X and Y. In the first and second equation both sides change their sign. In the third XY stays the same. So the law is the same. *Rolls that turn the other way obey the same law.* If there is a state of rest with X > 0, there is a twin with X < 0.

(d) From (0, 0, 5) X and Y stay 0, and Z fades like $$e^{-8t/3}$$. The air comes to rest. At (0, 1, 0) X′ = 10, Y′ = −1 and Z′ = 0. The small difference in warmth sets the roll in motion.

**Check.** In (c) Z may not change its sign: −Z would turn XY into −XY, and the equation would be a different one.

**Answer:** (a) X follows Y, with the clock 1/10. (b) The turning drives it, the evening out slows it. With Z = 28 there is no difference left to carry. (c) Both signs cancel. Every state has a twin that turns the other way. (d) It comes to rest. X′ = 10, Y′ = −1, Z′ = 0.

</details>

**10.** Can the three numbers run away to infinity? And how much room do they need?

- (a) Take the height $$H = \tfrac12\left(X^2 + Y^2 + (Z-38)^2\right)$$. Show that

$$H' = -10X^2 - Y^2 - \tfrac83(Z-19)^2 + 962.7$$

- (b) What follows from this for large X, Y or Z?
- (c) A small cloud of starting points has the volume V. Show that V′ = −(41/3) · V. By which factor does V shrink in one round, which takes about 0.7 units?
- (d) A reader says: "Then all starts come together, and nobody has to worry about small errors." What is wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) H′ = X X′ + Y Y′ + (Z − 38) Z′. Multiply out:

$$\begin{aligned} X X' &= 10XY - 10X^2 \\[4pt] Y Y' &= 28XY - XYZ - Y^2 \\[4pt] (Z-38)Z' &= XYZ - \tfrac83Z^2 \\ &\qquad - 38XY + \tfrac83\cdot 38\,Z \end{aligned}$$

XYZ cancels, and so does 10XY + 28XY − 38XY. *That is what the 38 = 28 + 10 is for.* What is left in Z is $$-\tfrac83(Z^2 - 38Z) = -\tfrac83(Z-19)^2 + \tfrac83\cdot 361$$, and 8/3 · 361 = 962.7.

(b) If X, Y or Z is large, the squares win and H falls. H is the distance to (0, 0, 38), squared and halved. So from far away everything moves inwards. *No path can escape.* It is the falling height of lesson 15.7, only that here it does not lead to one point, but into a ball.

(c) Think of a small box. In a short time h its three edges are stretched by the factors 1 + h · (slope in their own direction), and the volume by their product, 1 + h · (sum of the three slopes), apart from h². (Slanting makes no difference to first order. For two unknowns this was Problem 12 of lesson 15.6, and Problem 23 below shows it once more.) So the rate at which a volume grows is the sum of the growth in the three directions, $$\frac{\partial X'}{\partial X} + \frac{\partial Y'}{\partial Y} + \frac{\partial Z'}{\partial Z}$$ = −10 − 1 − 8/3 = −41/3. In 0.7 units that is $$e^{-9.57}$$ = 0.00007. A litre becomes less than a tenth of a millilitre. Lorenz has the same number.

(d) A volume can become small because a cloud becomes *flat*. Think of dough under a rolling pin. It becomes thin and at the same time longer. Two points that lay side by side can be far apart afterwards. Lorenz writes: "This does not imply that each small volume shrinks to a point; it may simply become flattened into a surface." *And in one direction it is stretched. That is what the rest of the paper is about.*

**Check.** At the point (0, 0, 19) all squares are 0 and H′ = 962.7. Directly: Z′ = −50.67, and (19 − 38) · (−50.67) = 962.7.

**Answer:** (a) 38 = 28 + 10 makes XY cancel. (b) Far out H always falls. All paths stay in a bounded room. (c) By the factor 0.00007. (d) A cloud can become flat and long. The volume shrinks, and the distances grow.

</details>

## Part 6: Three states of rest, and none of them holds

Now the lens of lesson 15.7. First the states of rest, then the matrix of the slopes at each of them. In the paper this fills one page.

**11.** The law is X′ = 10(Y − X), Y′ = X(r − Z) − Y, Z′ = XY − 8Z/3, with r = 28.

- (a) Find all states of rest. From which r on is there more than one?
- (b) Set up the matrix of the slopes at the origin, and find its three eigenvalues. What kind of rest is it?
- (c) Lorenz starts very close to it, at (0, 1, 0). His computer printed all numbers multiplied by ten and cut off. For Y it printed, every 0.05 units: 10, 12, 20, 36, 66, 115. By which factor should Y grow in 0.05 units? Do you find it in the table? Why not at the beginning?
- (d) What happens at the origin if r is below 1? What does this mean for the air?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) X′ = 0 gives Y = X. Then Y′ = X(r − 1 − Z) = 0. Either X = 0, and then all are 0: the air is at rest. Or Z = r − 1 = 27, and then X² = 8Z/3 = 72, so X = Y = ±6√2 = ±8.49. These are C and C′, the air turning evenly to the right or to the left. For the root one needs r > 1.

(b) At the origin the products disappear:

$$\begin{pmatrix} -10 & 10 & 0 \\ 28 & -1 & 0 \\ 0 & 0 & -\tfrac83 \end{pmatrix}$$

Z stands alone, with −8/3. The upper left corner has T = −11 and D = 10 − 280 = −270. So λ² + 11λ − 270 = 0, and

$$\begin{aligned} \lambda &= \frac{-11 \pm \sqrt{121+1080}}{2} \\[4pt] &= 11.83 \text{ and } -22.83 \end{aligned}$$

Two directions lead in, one leads out. *It is a saddle.*

(c) $$e^{11.83\cdot 0.05}$$ = 1.81. The table gives 36/20 = 1.80, 66/36 = 1.83 and 115/66 = 1.74. At the beginning it is only 1.2, because the start (0, 1, 0) is a mixture of the growing and the fading motion. After 0.1 units the fading one has gone. At the end the growth becomes slower, because Z is no longer 0. *The table of 1963 shows the eigenvalue. You only have to divide.*

(d) Then D = 10 − 10r is positive, and with T = −11 all eigenvalues are negative. Every small motion dies away. The heat then creeps through the air, and there are no rolls. At r = 1 they begin. Lord Rayleigh had found this limit in 1916, by another way.

**Check.** 11.83 − 22.83 = −11 and 11.83 · (−22.83) = −270.

**Answer:** (a) The origin, and (±8.49, ±8.49, 27) if r > 1. (b) 11.83, −22.83 and −8/3. A saddle. (c) 1.81. Yes, as soon as the fading part has gone. (d) Everything dies away. No rolls.

</details>

**12.** Now C. There the paper finds the equation (33). With σ = 10 and b = 8/3 it reads

$$\lambda^3 + \tfrac{41}{3}\lambda^2 + \tfrac83(r+10)\,\lambda + \tfrac{160}{3}(r-1) = 0$$

- (a) At which r does the even turning become unstable? (*Hint:* on the border λ = iω. Put it in, and separate the real and the imaginary part.)
- (b) For r = 28 one root is −13.855. Find the other two. How long does a round take, and by how much does the motion grow in one round?
- (c) From the 107th step on the computer printed a top of Z about every 62 steps: 287, 288, 289, 290, 292, 293, 295, 296, 298, 300, 302, 304, 307. The rest lies at 270. Compare with (b).
- (d) The paper says that the equation "possesses one real negative root and two complex conjugate roots when *r* > 1". Test it for r = 1.2 at λ = 0, −1, −3 and −12.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With λ = iω: the real part is $$-\tfrac{41}{3}\omega^2 + \tfrac{160}{3}(r-1) = 0$$, and the imaginary part is $$-\omega^3 + \tfrac83(r+10)\,\omega = 0$$. From the second ω² = 8(r + 10)/3. Put this into the first and multiply by 9:

$$\begin{aligned} 41\cdot 8\,(r+10) &= 480\,(r-1) \\[4pt] 3{,}280 + 480 &= (480-328)\,r \\[4pt] r &= \tfrac{3760}{152} = 24.74 \end{aligned}$$

This is the 470/19 of the paper. *Up to there the rolls turn evenly. Above it every small disturbance grows.* Lorenz takes r = 28, a little above it.

(b) The sum of the three roots is −41/3 = −13.667, so the other two add up to 0.188. Their product is 1,440/13.855 = 103.94. So λ = 0.094 ± iω with ω² = 103.94 − 0.0088, ω = 10.19. A round takes 2π/10.19 = 0.617 units, that is 62 steps. In this time the motion grows by $$e^{0.094\cdot 0.617}$$ = 1.06.

(c) The rounds fit to the step. The heights above 270 are 17, 18, 19, 20, 22, … 37. The digits are cut off, so take 17.5 and 37.5. In 12 rounds that is a factor of 2.143, and $$2.143^{1/12}$$ = 1.066 per round. *Theory says 6 per cent for very small motions, and the table shows 6 to 7.* The further out, the faster it grows.

(d) At 0 it gives 10.67, at −1 it gives −6.53, at −3 it gives 17.07 and at −12 it gives −107.7. The sign changes three times, so there are *three real roots*. The sentence of the paper is not right just above r = 1. The two complex roots appear only from r = 1.346 on. It does no harm, because for r = 28 it is true. But whoever takes the sentence over for all r says something false about gentle heating: there the air returns to even turning *without* swinging.

**Check.** 0.094 ± 10.19i: the sum is 0.188 and the product 0.0088 + 103.84 = 103.85, close to 103.94. The rest is rounding.

**Answer:** (a) 24.74. (b) 0.094 ± 10.19i. 0.617 units, growth by 6 per cent. (c) 62 steps, and 6 to 7 per cent. (d) It is wrong. At r = 1.2 all three roots are real.

</details>

*One small thing at the side.* A few lines further down the paper says: "The presence of complex roots of (34) shows that …". Equation (34) is the formula for the critical r and has no roots. (33) is meant. Such slips are in nearly every paper. If a sentence makes no sense, try the equation next to it before you doubt yourself.

So all three states of rest are unstable. The path must stay in the bounded room of Problem 10, and it cannot come to rest anywhere. It cannot close to a stable loop either, says Lorenz. Then what does it do?

{% include figure.html name="lab15-wings" caption="The path of Lorenz from step 1,400 to step 1,900, seen from the side: Y to the right, Z upwards. It circles C′ further and further out, falls over to C, makes one round there and returns." %}

## Part 7: The path, by hand and by machine

Lorenz calculated 6,000 steps on a computer the size of a desk. He writes: "Approximately one second per iteration, aside from output time, is required." His method is called the "double-approximation procedure". Take two Euler steps, and then go half way back to the start:

$$\begin{aligned} P_{(1)} &= P + h\,F(P) \\[4pt] P_{((2))} &= P_{(1)} + h\,F(P_{(1)}) \\[4pt] P_{\text{new}} &= \tfrac12\,(P + P_{((2))}) \end{aligned}$$

**13.** The step is h = 0.01.

- (a) Make the first step from (0, 1, 0), by hand.
- (b) Show that the three lines are the same as $$P_{\text{new}} = P + \tfrac h2\,(F(P) + F(P_{(1)}))$$. How does this differ from the midpoint steps of lesson 15.9?
- (c) The second step gives (0.18173, 1.03312, 0.00189). What would the computer have printed for step 2? (See Problem 11 (c).) Why does Lorenz stress that the cutting off is done "in the printed output (but not in the computations)"?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At (0, 1, 0) the slopes are 10, −1 and 0. So the first point is (0.1, 0.99, 0). There the slopes are

$$\begin{aligned} X' &= 10\,(0.99-0.1) = 8.9 \\[4pt] Y' &= 0.1\cdot 28 - 0.99 = 1.81 \\[4pt] Z' &= 0.1\cdot 0.99 = 0.099 \end{aligned}$$

The second point is (0.189, 1.0081, 0.00099). Half way back to the start: (0.0945, 1.00405, 0.000495). *Y falls at first and then rises.* The first slope alone would have said 0.99.

(b) $$P_{((2))} = P + hF(P) + hF(P_{(1)})$$. Half of this plus half of P is what is claimed. You go with the mean of the two slopes, at the beginning and at the supposed end. The midpoint method asks once in the middle instead. Both need two questions a step, and both miss by about h² in the end.

(c) 1, 10, 0, that is 0001, 0010, 0000. If the computer went on calculating with the cut numbers, it would begin each step with a mistake of up to a tenth. *And this is exactly what had happened to Lorenz two years before.* He had stopped a larger weather model and typed the numbers of a printout in again, to watch a piece of the run for a second time. The machine had been calculating with six digits, .506127, and the printout showed only .506. When he came back from his coffee, the weather was a different one.

**Check.** For (b) with the numbers of (a): Y = 1 + 0.005 · (−1 + 1.81) = 1.00405.

**Answer:** (a) (0.0945, 1.00405, 0.000495). (b) The mean of the slopes at both ends, instead of the slope in the middle. (c) 1, 10, 0. A cut-off number is a different start.

</details>

**14.** We have let a computer of today repeat the 6,000 steps, with the same step and the same method. The first 25 tops of Z agree with the paper to the last digit. These are the next ones:

| step | 1963 | today |
| --- | --- | --- |
| 1,643 | 396 | 396 |
| 1,722 | 401 | 402 |
| 1,798 | 391 | 389 |
| 1,882 | 413 | 421 |
| 1,952 | 370 | 359 |
| 2,029 | 393 | 374 |

A table of this length invites four questions.

- (a) In Table 1 the paper gives for Z at the steps 100, 105 and 110 the numbers 283, 297 and 286. In Table 2 it gives the top of this round: 287, at step 107. What do you conclude?
- (b) How fast does the difference between the two columns grow? Which of them is right?
- (c) Somebody says: "Take more digits, then the problem is solved." The errors grow like $$e^{0.9t}$$, on average. How many more steps do you gain with one more digit?
- (d) The path never repeats itself, says Lorenz. But he also writes that, "strictly speaking, every numerical solution is periodic". Why?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 297 at step 105 cannot be, if the highest value of this round is 287. *It is a misprint for 287.* Our repetition gives 287 for step 105 too. In such a table every number has neighbours that watch over it.

(b) 0, 1, 2, 8, 11, 19: it roughly doubles from round to round. *Neither of the columns is right.* Both computers round, in different places, and both have made a small mistake at each step because h is not 0. Neither knows where the true path from (0, 1, 0) is at step 2,029. The famous solution of 1963 cannot be repeated digit by digit by anyone who does not have the same machine.

(c) One more digit makes the error of rounding ten times smaller. (The step must shrink along with it, or the error of the step stays as it is.) To grow back it needs ln 10/0.9 = 2.6 units, or 256 steps. *Each further digit costs work, and always buys the same small piece of time.* With twice as many digits you get about twice as far. You never get to the end.

(d) A computer has only so many digits, so there are only finitely many states that it can write down. In a bounded room it must at some time meet one that it has already had, and from there on everything repeats itself. The number of these states is so large that nobody will live to see it.

**Check.** For (b): 19/1 after four rounds is a factor of 2.1 per round, and $$e^{0.9\cdot 0.72}$$ = 1.9. A round takes 0.72 units on average.

**Answer:** (a) A misprint, 287 is right. (b) It doubles about once per round. Neither. (c) 256 steps. (d) Only finitely many numbers fit into it.

</details>

{% include figure.html name="lab15-part" caption="Two starts, calculated with the same program: Y = 1 and Y = 1.001. For more than 2,200 steps one covers the other. Then they go their own ways. (X from step 1,500 to step 3,000.)" %}

## Part 8: A rule for the next top

Up to here one could think: so everything is without rules. Lorenz now does what makes the paper great. *He looks for something that can be predicted.* He takes from each round only the height M of the top of Z, and asks: does this height tell what the next one will be?

{% include figure.html name="lab15-tops" caption="Each dot is a round from Table 2 of the paper: the height of a top to the right, the height of the next top upwards. The points lie on one curve. On the dashed line the next top would be as high as the last one." %}

**15.** Here are pairs from the table, a top and the next one: 339 → 347, 360 → 376, 371 → 395, 380 → 421, 385 → 450, 388 → 426, 391 → 413, 397 → 399, 404 → 385, 413 → 370, 435 → 342.

- (a) A top has the height 378. What comes next, about? And after that?
- (b) Find the slope of the curve near 366 (from 360 and 371), near 389.5 (from 388 and 391) and near 424 (from 413 and 435). Lorenz says that the slope exceeds 1 everywhere, up or down. What follows for a small error?
- (c) At a top above 385 the path changes to the other wing, below it stays. What happens to a path whose top is exactly at the critical height?
- (d) Near 398 the curve crosses the dashed line. So there is a path that has the same top in each round. Why do you never see it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From 371 → 395 and 380 → 421: about 415. (The table has 413 in fact.) Then, from 413 → 370: about 368. *Without knowing the law, an observer can predict the next tops from a list of old ones.* Lorenz writes this himself. With each step it becomes less certain.

(b) (395 − 376)/11 = 1.7, (413 − 426)/3 = −4.3 and (342 − 370)/22 = −1.3. Every small error in M is multiplied by such a number in each round. If all of them are larger than 1, it grows without exception. *You know this from lesson 9.14:* a map whose slope is beyond 1 pushes neighbours apart.

(c) It runs exactly into the origin, the saddle. There it comes to rest and never has a next top. Whoever passes a little beside it is thrown out far. That is why the highest tops come from about 385.

(d) From 391 → 413, 397 → 399 and 404 → 385 the slope there is about −2.2. If you are 1 beside it, you are 2.2 beside it in the next round, on the other side, and then 5. At step 5,340 the path came by, by chance: 397, 399, 394, 405, 384, 443. *Such a path exists, like a pencil that stands on its point.*

**Check.** Of (d): the distances from 398 are −1, 1, −4, 7, −14, 45. They change sides, and they grow by about 2 each time.

**Answer:** (a) About 415, then about 368. (b) 1.7, −4.3, −1.3. Every error grows. (c) It ends in the origin. (d) It is unstable, with the slope −2.2.

</details>

**16.** Lorenz then replaces the curve by a roof with straight sides, for numbers M between 0 and 1: the next is 2M if M is below ½, and 2 − 2M if M is above ½. Here you can calculate everything.

- (a) Follow 2/3, 2/5, 2/7 and 2/9.
- (b) Follow 0.4 and 0.401 through six rounds. How large is the difference?
- (c) Somebody measures the start to 0.001, somebody else to 0.0001. How many rounds longer can the second person predict?
- (d) Lorenz ends his paper with the question of how long "very-long-range" is for the weather: "… conceivably it could be a few days or a few centuries." In 2019 Fuqing Zhang and others tried it with the best models of the time. The limit came out at about two weeks. If one knew the present ten times better, they found, one would gain up to five days. How fast does an error in the weather double?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2/3 → 2 − 4/3 = 2/3, a fixed point. 2/5 → 4/5 → 2/5, two in turn. 2/7 → 4/7 → 6/7 → 2/7. 2/9 → 4/9 → 8/9 → 2/9. *There are endlessly many such paths that repeat themselves, and each of them is unstable.*

(b) 0.8 and 0.802. 0.4 and 0.396. 0.8 and 0.792. 0.4 and 0.416. 0.8 and 0.832. 0.4 and 0.336. The difference has become 0.064, that is 0.001 · 2⁶. After three more rounds it is as large as the numbers themselves.

(c) The error doubles in each round. Ten is $$2^{3.3}$$. So 3.3 rounds.

(d) Ten times better buys five days, and ten is 3.3 doublings. So one doubling takes 5/3.3 = 1.5 days, if the gain is really the full five. *This is the whole answer to the question of the beginning.* The law may be right and the computer perfect. What is missing is the present.

**Check.** In (a) with 2/9: 8/9 is above ½, so 2 − 16/9 = 2/9.

**Answer:** (a) One, two, three and three values in turn. (b) 0.064. (c) 3.3 rounds. (d) In about 1.5 days.

</details>

*Read closely.* Lorenz writes about his results: "These conclusions have been based upon a finite segment of a numerically determined solution. They cannot be regarded as mathematically proven, even though the evidence for them is strong." That is an honest sentence, and it was needed. You have just seen that two computers part. From the true path both have parted even earlier: with a much smaller step and a better method the top near step 1,722 is 391 and not 401. So the numbers of this solution are wrong from about step 1,700 on. *How can wrong numbers give a right picture?* Because the picture, the curve of the tops and the two wings, is not a property of one path. All paths draw the same one. The proof that this picture belongs to the true equations was given in 1999, by Warwick Tucker, with a computer that keeps account of every rounding.

## Part 9: A network that is a walk

A neural network calculates in layers. Each layer takes a list of numbers **h** and makes a new one. In 2015 Kaiming He and colleagues let each layer calculate only the *change*. The paper of Chen and colleagues begins with this formula:

$$h_{t+1} = h_t + f(h_t, \theta_t)$$

This is called a **residual network**. You have seen the formula before: the new state is the old state plus something that depends on the old state. It is a step of Euler. The authors ask: "What happens as we add more layers and take smaller steps?" And they answer: then it becomes a differential equation, h′ = f(h, t, θ).

**17.** A toy network. The state is one number, each layer does f(h) = 0.5 · h, and it starts with h = 1.

- (a) What comes out of 4 layers?
- (b) Which differential equation is this, and how long does one follow it? What does the exact solution give?
- (c) Now take 8 layers with the same f. What comes out? Does it come closer to (b)?
- (d) What must you change so that more layers lead to the equation? Calculate with 8 and with 16 layers. What is missing in the formula of the paper?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each layer multiplies by 1.5, so 1.5⁴ = 5.06.

(b) Euler with the step 1 on h′ = 0.5h, from t = 0 to 4. The exact value is e² = 7.39.

(c) 1.5⁸ = 25.6. It runs away. *More layers alone are not smaller steps. They are more steps of the same size.* The network follows the equation for twice as long.

(d) Each layer may only do half: h + 0.25h. That gives 1.25⁸ = 5.96, and with 16 layers and 0.125h it is 1.125¹⁶ = 6.58. These go to 7.39. *The step h that stands before f in Euler's method is missing in the formula.* The sentence of the authors has two halves, "add more layers" *and* "take smaller steps", and the second half is the important one. A network that is trained in the usual way does not know about this. Whether its layers become smaller when it gets more of them, and whether neighbouring layers do similar things, must be looked up in the network itself.

{% include figure.html name="lab15-layers" caption="The toy network. Four layers of 0.5h, eight of 0.25h and sixteen of 0.125h: the walks come closer to the curve of the equation. Eight layers of 0.5h (steep) follow another path." %}

**Check.** The gap to 7.39 is 2.33, 1.43 and 0.81. It is roughly halved with half the step, as it should be for Euler.

**Answer:** (a) 5.06. (b) h′ = 0.5h from 0 to 4, and 7.39. (c) 25.6, no. (d) f must become smaller by the same factor. 5.96 and 6.58. The size of the step is missing.

</details>

**18.** A network is to turn every number round: from 1 it should make −1, and from −1 it should make 1.

- (a) Find a single layer of the kind above that can do this.
- (b) Show that *no* equation h′ = f(h, t) for one number can do it, however clever f is. (*Hint:* lesson 15.1.)
- (c) The layer of (a) is a step of Euler too. For which equation? What does the exact solution of this equation do? How can the coarse step do something that the equation cannot?
- (d) Give the state a second number, which starts at 0. Find an equation that leads from (1, 0) to (−1, 0) and from (−1, 0) to (1, 0).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) f(h) = −2h, because h − 2h = −h.

(b) At the beginning the path of 1 lies above the path of −1, and at the end below it. Both are continuous, so they would have to meet somewhere (lesson 8.7). But from a common point there is only one way on, and only one way back. (Lesson 15.1 asks for one thing here: f must not react infinitely strongly to h. The usual functions in a network do not.) *Paths do not cross.* The order of the numbers stays what it was.

(c) h′ = −2h with the step 1. Its solution shrinks from 1 to $$e^{-2}$$ = 0.14 and never becomes negative. The coarse step jumps over the rest position. In lesson 15.9 this was a mistake: the step was too long for the clock ½. *Here the network lives on just this mistake.* So a residual network can do more than its equation, precisely because it is a bad approximation of it.

(d) Turn: x′ = −πy, y′ = πx. After t = 1 every point has gone half way round the origin. The two paths go past each other, one above and one below.

{% include figure.html name="lab15-cross" caption="Left: on a line the two paths would have to cross. Right: with a second number there is room to go round each other." %}

Emilien Dupont, Arnaud Doucet and Yee Whye Teh published both in 2019, the obstacle and the way out. They call the second one an "augmented" neural ODE.

**Check.** (d) at t = ½: (1, 0) has gone to (0, 1) and (−1, 0) to (0, −1). They are still 2 apart, as at every moment of the turn.

**Answer:** (a) f(h) = −2h. (b) The paths would have to cross. (c) h′ = −2h. It only shrinks. The step is so coarse that it jumps over 0. (d) x′ = −πy, y′ = πx, half a turn.

</details>

## Part 10: The price of a small push

A network learns by small changes to its numbers θ. For this one must know, for each of them, how the loss L changes. The authors calculate it by way of another quantity: *what would a small push on the state at the depth t do to the loss?* They call this price a(t), and they say that it obeys an equation of its own:

$$\frac{da}{dt} = -a\,\frac{\partial f}{\partial z}$$

**19.** The smallest neural ODE of the world: z′ = θz from t = 0 to 1, with one number to learn, θ = 0.5. It starts at z(0) = 2, and at the end 3 should come out. The loss is L = ½(z(1) − 3)².

- (a) What comes out, and how large is the slope of L with respect to z(1)?
- (b) Somebody pushes z at the time t by a tiny δ. By how much has z(1) changed? Write down the price a(t), and check the equation above.
- (c) The paper says, as equation (5), that the slope of L with respect to θ is $$-\int_{1}^{0} a\,\frac{\partial f}{\partial\theta}\,dt$$. Calculate it. Then calculate it directly from z(1) = 2$$e^{\theta}$$.
- (d) Why is there a minus sign, and why does the integral run from 1 to 0?
- (e) Take one learning step: θ minus 0.1 times the slope. What comes out now?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2$$e^{0.5}$$ = 3.297. The slope is z(1) − 3 = 0.297.

(b) A push at the time t grows with the law for the rest of the way, so it arrives as δ$$e^{0.5(1-t)}$$. The price is

$$a(t) = 0.297\,e^{0.5(1-t)}$$

Its derivative is −0.5a, and ∂f/∂z = θ = 0.5. It fits. *The earlier you push, the more it costs, because the law still has time to enlarge it.* At the beginning the price is 0.490.

(c) ∂f/∂θ = z. And a · z = 0.297$$e^{0.5(1-t)}$$ · 2$$e^{0.5t}$$ = 0.297 · 3.297 = 0.981, at every moment. So the integral is 0.981. Directly: the derivative of 2$$e^{\theta}$$ is 2$$e^{\theta}$$ = 3.297, times 0.297 makes 0.981.

(d) From 1 to 0 dt is negative, and the minus sign in front cancels this. It is simply $$\int_0^1 a\,z\,dt$$, *the price at each moment, times what a change of θ does at that moment.* The authors write it this way because the computer collects it on the way back, from 1 to 0.

(e) θ = 0.5 − 0.0981 = 0.4019, and 2$$e^{0.4019}$$ = 2.989. The loss has fallen from 0.0442 to 0.00006.

{% include figure.html name="lab15-price" caption="The state z grows on the way there. The price a of a push is known at the end and grows on the way back. In this law their product is the same everywhere." %}

**Check.** Push z(0) from 2 to 2.001: z(1) becomes 3.29909 instead of 3.29744, and L 0.044728 instead of 0.044236. The difference is 0.00049, and that is 0.490 · 0.001.

**Answer:** (a) 3.297 and 0.297. (b) 0.297$$e^{0.5(1-t)}$$. (c) 0.981 both ways. (d) Two changes of sign cancel. One collects on the way back. (e) 2.989.

</details>

**20.** The same with three layers, as a computer would do it: $$z_{k+1} = z_k\,(1 + \theta/3)$$.

- (a) Find $$z_1, z_2, z_3$$ and the slope of L at the end.
- (b) Go back layer by layer. The price before a layer is the price after it, times the slope of the layer. Find $$a_2, a_1, a_0$$.
- (c) Each layer contains θ too. Its share in the slope is $$a_{k+1}\cdot z_k/3$$. Add the three shares.
- (d) It is not the 0.981 of the last problem. Is one of the two wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1 + 0.5/3 = 1.16667. So 2.3333, 2.7222 and 3.1759. The slope at the end is $$a_3$$ = 0.1759.

(b) 0.1759 · 1.16667 = 0.2052, then 0.2394, then 0.2794. *This is what is called backpropagation.* It is the chain rule, begun at the end. The equation for a(t) is the same with infinitely many thin layers.

(c) 0.1759 · 2.7222/3 = 0.1596. 0.2052 · 2.3333/3 = 0.1596. 0.2394 · 2/3 = 0.1596. Together 0.479.

(d) No. 0.479 is the exact slope of what *this computer* calculates, with its three coarse steps. 0.981 is the slope for the equation. With 30 layers it is 0.917, with 300 it is 0.974. *Two different questions. If you want to make the computed loss small, you need the slope of the computed loss.*

**Check.** The computed end is 2(1 + θ/3)³. Its derivative is 2(1 + θ/3)² = 2.7222, times 0.1759 makes 0.479.

**Answer:** (a) 2.333, 2.722, 3.176 and 0.176. (b) 0.205, 0.239, 0.279. (c) 0.479. (d) No, each is right for its own law.

</details>

## Part 11: Walking back without notes

In Problem 20 you needed $$z_0, z_1, z_2$$ on the way back. So the computer must keep all of them. For a network with many layers and many pictures at once this takes more room than anything else.

**21.** The authors have an idea: do not keep them. "… we can simply recompute *z(t)* backwards in time together with the adjoint, starting from its final value".

- (a) A network has 100 layers, and the state of each picture is a million numbers of 4 bytes. It learns from 128 pictures at a time. How much memory do all states need, and how much only the last ones?
- (b) Take the law z′ = −10z, from z(0) = 1 up to t = 2. The program has the end with an error of 0.00001. It walks back exactly. What does it find for z(0)?
- (c) In general: when is the way back dangerous?
- (d) The authors know this. Their remedy is to write down z at a few places in between and to start afresh from there. With notes at t = 0.5, 1 and 1.5, each with the same error, how large is the error at the most?
- (e) Could one get back to the start from the last state of Lorenz's path?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1,000,000 · 4 · 128 · 100 = 51 gigabytes, against 0.5. *Constant memory, whatever the depth.* That was the great attraction of the paper.

(b) The end is $$e^{-20}$$ = 0.000000002. On the way back everything grows by $$e^{20}$$ = 485 million, the error too: 0.00001 · 485,000,000 = 4,850. Instead of 1 it finds about 4,850. The true end is five thousand times smaller than the error.

(c) What shrinks on the way there grows on the way back. *A law that forgets cannot be asked about the past.* Fading is comfortable in one direction: all errors die away (lesson 15.2). It is a disaster in the other. The more stable the network, the worse its memory.

(d) Each piece lasts 0.5, so an error grows by $$e^5$$ = 148 at most, to 0.0015. You pay with three notes.

(e) No. On the way there every volume shrinks by $$e^{41/3}$$ = 860,000 per unit of time (Problem 10). On the way back it is blown up by as much. *In Lorenz's air one can calculate neither far forwards nor far backwards.* Forwards the small differences in one direction grow by $$e^{0.9t}$$. Backwards those in another direction grow by more than $$e^{14t}$$.

**Check.** For (e): the three rates have the sum −41/3 = −13.67. One is 0.9 and one along the path is 0, so the third is −14.6.

**Answer:** (a) 51 gigabytes and 0.5. (b) About 4,850 instead of 1. (c) When the law makes differences smaller. (d) 0.0015. (e) No, not for more than about one unit of time.

</details>

The authors write about this: "We did not find this to be a practical problem". For their networks that may be so. Others did find it to be one. In 2019 Amir Gholami, Kurt Keutzer and George Biros showed networks where the way back ends somewhere else, and whose learning suffers from it.

**22.** There is a second trap, even if nothing fades. Take z′ = z from 0 to 1, with n steps of Euler there and n steps of Euler back.

- (a) Show that one step there and one step back lead from z to z(1 − h²), and not to z.
- (b) Where do you end with 10 steps, and where with 100?
- (c) What happens with steps of the midpoint method? There one step multiplies by 1 + h + h²/2.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) There: times (1 + h). Back: times (1 − h). Together 1 − h². *The way back asks for the slope at the wrong end of the step.*

(b) 0.99¹⁰ = 0.904, and 0.9999¹⁰⁰ = 0.990. So one is wrong by about h in the end, as always with Euler.

(c) (1 + h + h²/2)(1 − h + h²/2) = 1 + h⁴/4. With 10 steps that is 1.000025¹⁰ = 1.00025. *With a better method the way back is nearly the way there.* That is one reason why the authors take a method from the books, with control of the error, and not the simple steps of Part 9.

**Check.** For (c): (1 + h²/2)² − h² = 1 + h² + h⁴/4 − h².

**Answer:** (a) (1 + h)(1 − h) = 1 − h². (b) 0.904 and 0.990. (c) 1 + h⁴/4 per step, 1.00025 in all.

</details>

## Part 12: A trace, a table and a footnote

**23.** The paper has one theorem of its own. If a cloud of points moves with z′ = f(z), then its density p at a point that moves with it obeys

$$\frac{d\,\log p}{dt} = -\,\text{tr}\,\frac{\partial f}{\partial z}$$

tr is the trace, the sum of the diagonal.

- (a) In a short time h the matrix I + hJ stretches the space, where J is the matrix of the slopes. Show for the 2 × 2 case that its determinant is 1 + h · tr J, apart from a term with h².
- (b) Test it on z′ = Az with the rows (1, 2) and (0, −0.5), for one unit of time.
- (c) Where have you met this theorem in this lab before?
- (d) A picture has d = 3,072 numbers. A determinant costs about d³/3 multiplications. How many are these? Why is the trace cheaper?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With the rows (1 + ha, hb) and (hc, 1 + hd) the determinant is

$$\begin{aligned} & (1+ha)(1+hd) - h^2bc \\[4pt] &\quad = 1 + h(a+d) + h^2(ad - bc) \end{aligned}$$

What is stretched by this factor becomes thinner by it, so p is divided by it, and log p falls by h · tr J. Everything else in the matrix acts only in second order. *For a very small step only the diagonal counts.*

(b) The trace is 0.5, so log p falls by 0.5, and p becomes 0.607 times as large. Directly (lesson 15.6): the determinant of $$e^{A}$$ is the product of e¹ and $$e^{-0.5}$$, that is $$e^{0.5}$$ = 1.6487, and 1/1.6487 = 0.607.

(c) In Problem 10. There the volume obeyed V′ = −(41/3)V, with −41/3 as the sum of the diagonal. Volume and density are two sides of one thing. *Lorenz's equation (30) and Theorem 1 of Chen are the same sentence.* One uses it to show that a cloud is pressed flat, the other to calculate how likely a picture is. (Lorenz did not discover it either. It is from the nineteenth century, and it is called Liouville's theorem.)

(d) 3,072³/3 = 9.7 thousand million, for each layer. For the trace one adds 3,072 numbers. First they have to be found, of course, and each costs one run of the network. In the same year Will Grathwohl and others showed how to estimate the sum with a single run and a list of random numbers. The estimate is right on average.

**Check.** For (a) with a = d = 0, b = c = 1 and h = 0.1: the determinant is 0.99. The trace says 1. The difference is h².

**Answer:** (a) 1 + h(a + d) + h²(ad − bc). (b) 0.607 both ways. (c) Lorenz's shrinking volume. (d) 9.7 thousand million against a sum of 3,072 numbers.

</details>

**24.** Table 1 of the paper compares networks that read handwritten digits. They are tested on 10,000 pictures.

| network | errors | numbers |
| --- | --- | --- |
| simple | 1.60 % | 0.24 M |
| ResNet | 0.41 % | 0.60 M |
| RK-Net | 0.47 % | 0.22 M |
| ODE-Net | 0.42 % | 0.22 M |

The ResNet has six blocks of layers in the middle, each with its own numbers. In the ODE-Net one single f stands in their place. RK-Net learns through the steps of the solver and ODE-Net by the walk back.

- (a) How many pictures did each network get wrong? Which differences are more than chance?
- (b) How many of the 0.60 million numbers does one block have? What is left?
- (c) A reader says: "The ODE-Net reaches the same with a third of the numbers, so equations are more economical than layers." Which network is missing from the table?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 160, 41, 47 and 42. A number of rare mistakes varies by about its root (lesson 14.5), so 41 varies by 6.4. A difference between two of them varies by about √(41 + 42) = 9.1. The differences here are 1 and 6. *Chance alone makes differences of this size, so the table cannot say which of the three is better.* Only the simple network is clearly worse. The authors say the same with care: "around the same performance".

(b) Six blocks have become one, and 0.38 million numbers have gone. So a block has 0.38/5 = 0.076 million, and the rest of the network 0.144 million. 0.144 + 0.076 = 0.22. It fits.

(c) A ResNet in which all six blocks *share* their numbers. It would also have 0.22 million. As long as it is missing, one does not know whether the saving comes from the equation or simply from the sharing. The newest version of the paper thanks a reader "for pointing out an unsupported claim about parameter efficiency".

**Check.** 6 · 0.076 + 0.144 = 0.60.

**Answer:** (a) 160, 41, 47, 42. Only the first stands out. (b) 0.076 million, and 0.144 million are left. (c) A ResNet with shared blocks.

</details>

**25.** In the versions up to 2019 the paper said: "Figure 3c) shows a surprising result: the number of evaluations in the backward pass is roughly half of the forward pass." The version of October 2026 has a footnote:

> Correction: Earlier versions of this paper reported that the backward pass required roughly half as many evaluations as the forward pass, and called this a surprising result. Vanni et al. (2026) found that this was caused by a bug in our experiment logging.

The new figure gives a median ratio of about 0.8.

- (a) The way there takes 100 runs of the network. If one learns through all steps of the solver, 100 more are needed for the way back. How many are needed with the walk back, according to the old version and according to the new one? What is left of the advantage?
- (b) A paper of 2023 writes that the usual way back needs "approximately half the number of function evaluations", and refers to this figure. What do you learn from this?
- (c) What should make a reader careful when the authors themselves call a result surprising?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 50 and 80, instead of 100. The way back was said to be twice as fast, and it is now 1.25 times as fast. The new version writes "slightly more computationally efficient". The other advantage, the memory, is untouched.

(b) That a wrong number goes on living. It was correctly quoted. Nobody had made a mistake except the counter in the first program. *Whoever quotes a number takes over its errors with it.* If your own argument hangs on such a number, measure it yourself, at least once.

(c) A surprise is either a discovery or a mistake, and mistakes are more common. The authors found no reason why the way back should be shorter. In such a place one asks: how was it counted?

And it must be said: *this is how it should be.* In 2026 six people repeated an old experiment, found the error and explained it. The authors corrected the figure, said so right under it, and thanked them. Most papers with a mistake never get such a footnote.

**Check.** Look at the version number at the edge of the first page. If yours says v5 or less, you have the old figure.

**Answer:** (a) 50, and in truth 80. An advantage of 1.25 instead of 2. (b) Errors are inherited with the quotation. (c) Without a reason, a surprise is first of all a question for the program that did the counting.

</details>

## What became of the three papers

**Kermack and McKendrick** worked in a laboratory in Edinburgh. McKendrick had been a military doctor and had directed an institute against rabies in India. Kermack was a chemist. In June 1924 an experiment exploded in his face, and he became blind. After that he turned to mathematics, which he could do in his head. The paper of 1927 was followed by two more. Then hardly anyone took notice for decades, until the end of the 1970s. Today every report about an epidemic contains their threshold, under the name R₀. Mostly it is their special case with fixed rates that is called "the Kermack-McKendrick model". They themselves had begun with the calendar.

**Lorenz's** paper appeared in a journal for the weather. Mathematicians discovered it only about ten years later. In 1972 Lorenz gave a talk with the title "Does the flap of a butterfly's wings in Brazil set off a tornado in Texas?", and since then everybody knows the butterfly. A law without any chance in it whose paths nevertheless cannot be predicted for long is today called **chaotic**. At the end of the paper Lorenz thanks "Miss Ellen Fetter for handling the many numerical computations". Fetter had run the computer and drawn the pictures. Before Fetter, Margaret Hamilton had done this work, who later led the writing of the programs for the flights to the Moon. The practical result is on your phone. The weather services no longer calculate one forecast, but dozens with slightly different starts. If they stay together, the forecast is good. If they part, it says "40 per cent chance of rain".

**Chen** and colleagues received a prize for the best paper of their conference. As a replacement for ordinary networks the idea did not become common, because the solver often needs more and more steps while the network learns. It has become important in another place. The programs that make pictures out of noise follow a differential equation whose slope a network has learned. You have met two of them in lessons 15.1 and 15.9. They need Theorem 1 to say how likely a picture is, and good solvers so that it goes quickly. But they do not learn by walking back. People found a way to tell the network directly, at each place, which slope is right.

## What to take from this lab

- **Ask of every law how it treats a small change.** It can forget it, keep it or enlarge it. This decides what you can know.
- **The end can be known without the way.** Find what each case contributes in all, and add up.
- **At a threshold small causes have large effects, even in a law that otherwise forgets them.** So find out how close you are to it.
- **A fit with three numbers cannot settle four constants.** Try to get the same curve with others.
- **A curve that fits is no proof of the reason.** The plague stopped every summer.
- **A volume can shrink while distances grow.** Think of dough.
- **An exact law does not help if the present is not known exactly.** Each further digit buys the same small piece of time.
- **If the path cannot be predicted, look for something that can.** Lorenz took the tops.
- **What fades cannot be calculated backwards.** Make notes on the way.
- **More layers are not smaller steps.** Look for the h.
- **Read the version number, the footnotes and the small print under the picture.**

## Read the original

Kermack and McKendrick: read the introduction and the sections 10 and 11. They can be read like a story, and the threshold stands in the first two pages. The integral equations in the middle may be left out. Section 12 has the malaria.

Lorenz: read all of it. It has twelve pages, and there are few papers of this rank that a reader of this stage can follow nearly completely. Begin with section 5. Then come 6 and 7, and only then 2 and 3, which contain the general proofs. Correct on page 136 the 0297 in Table 1 and the (34) in the sentence about the complex roots. On page 140 it must be $$\tau_1 = \tau_0 + 0.7$$.

Chen: read the newest version, sections 1 to 4 and Appendix B. The derivation there takes half a page, and it is the argument of Problem 19 (b) with a Taylor series. Then look into Appendix D. The whole walk back fits on two pages of program.

## In code

Optional. Nothing later depends on it.

The program is Lorenz's own: his law, his step, his start. It prints the first tops, compares the later ones with his table, and then starts a second time with 1.001 instead of 1.

```python
"""Lorenz's walk of 1963, with his own step and his own start."""
from math import dist

S, R, B, H = 10.0, 28.0, 8 / 3, 0.01
PRINTED = [371, 396, 401, 391, 413, 370, 393, 408]


def law(p):
    x, y, z = p
    return S * (y - x), x * (R - z) - y, x * y - B * z


def step(p):
    """The double approximation: two steps ahead, then half way back."""
    once = [a + H * v for a, v in zip(p, law(p))]
    twice = [a + H * v for a, v in zip(once, law(once))]
    return [(a + b) / 2 for a, b in zip(p, twice)]


def walk(p, n):
    path = [p]
    for _ in range(n):
        path.append(step(path[-1]))
    return path


def tops(path):
    """Step number and height (ten times, cut off) of every top of Z."""
    z = [p[2] for p in path]
    return [(n, int(10 * z[n])) for n in range(1, len(z) - 1)
            if z[n - 1] < z[n] >= z[n + 1]]


if __name__ == "__main__":
    path = walk([0.0, 1.0, 0.0], 3000)
    found = tops(path)
    print("the first five tops:", [m for _, m in found[:5]])
    print(" step  today   1963")
    for (n, top), old in zip(found[24:32], PRINTED):
        print(f"{n:5}  {top:5}  {old:5}")
    other = walk([0.0, 1.001, 0.0], 3000)
    print("a start with 1.001 instead of 1:")
    print(" step   distance")
    for n in range(0, 3001, 500):
        print(f"{n:5}  {dist(path[n], other[n]):9.4f}")
```

It prints:

```text
the first five tops: [483, 287, 288, 289, 290]
 step  today   1963
 1565    371    371
 1642    396    396
 1721    402    401
 1796    389    391
 1884    421    413
 1952    359    370
 2023    374    393
 2103    403    408
a start with 1.001 instead of 1:
 step   distance
    0     0.0010
  500     0.0019
 1000     0.0030
 1500     0.0098
 2000     0.0556
 2500     2.2812
 3000    39.2202
```

In the first 2,000 steps the distance grows only from 0.001 to 0.06. For most of this time the path circles close to C′, where things grow slowly. In the next thousand it reaches 39, and that is as far apart as the two wings allow. (The step numbers of the tops differ from the table by 1 in the first lines. That is rounding too.)

**Your turn.** Join Lorenz and Chen. How much does a small push on Y at the beginning change Z at the end? Calculate this price by walking back through the steps, as in Problem 20, and compare it with a real push. Then try to walk back *without* notes.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def lens(p):
    x, y, z = p
    return [[-S, S, 0.0], [R - z, -1.0, -x], [y, x, -B]]


def times(row, m):
    return [sum(row[i] * m[i][j] for i in range(3)) for j in range(3)]


def price(path):
    """What a small push on X, Y, Z at the start adds to Z at the end."""
    a = [0.0, 0.0, 1.0]
    for p in reversed(path[:-1]):
        once = [u + H * v for u, v in zip(p, law(p))]
        b = [u + H * v for u, v in zip(a, times(a, lens(once)))]
        c = [u + H * v for u, v in zip(b, times(b, lens(p)))]
        a = [(u + v) / 2 for u, v in zip(a, c)]
    return a


start = [1.0, 1.0, 20.0]
print(" steps   by walking back   by a real push")
for n in (50, 200, 400, 800, 1200):
    path = walk(start, n)
    pushed = walk([start[0], start[1] + 1e-7, start[2]], n)
    real = (pushed[-1][2] - path[-1][2]) / 1e-7
    print(f"{n:6}   {price(path)[1]:15.3f}   {real:14.3f}")

path = walk(start, 400)
H = -H
back = walk(path[-1], 400)
print("the way back, without notes:")
for n in (20, 40, 60, 80, 100):
    print(f"{n:4} steps back: off by {dist(back[n], path[400 - n]):.2e}")
```

It prints:

```text
 steps   by walking back   by a real push
    50             5.327            5.327
   200            27.269           27.269
   400           -53.012          -53.012
   800           450.743          450.781
  1200       -130082.516      -129861.927
the way back, without notes:
  20 steps back: off by 9.55e-04
  40 steps back: off by 5.48e-03
  60 steps back: off by 4.24e-02
  80 steps back: off by 1.06e+00
 100 steps back: off by 1.36e+01
```

After 8 units of time a push counts 450-fold, after 12 units 130,000-fold. In the last line even the push of a ten-millionth is no longer small at the end, and so the two numbers part. *One walk back gives the price for all three directions at once.* If the state had a million numbers, the real pushes would cost a million walks, and the walk back would still cost one. That is why all learning machines work in this way.

Without notes the way back fails after less than one unit of time. The program finds the state 20 steps back to three digits. 100 steps back it is far outside the air. Chen's trick saves memory. But not here.

</details>
