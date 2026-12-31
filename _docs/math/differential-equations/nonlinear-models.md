---
title: "Nonlinear Models"
description: "In the first world war hardly anyone fished in the northern Adriatic. One would think that all the fish were glad. But on the markets it was the share of the sharks that rose, to the double and more. A mathematician looked for the reason and found it in two lines: the law of eaters and eaten. The same product of two quantities also runs an epidemic. You learn to find something that is kept when nothing else is, to read averages without knowing the motion, and to see where the border lies between a spark that goes out and a fire. You find out why a poison against pests can make more of them, why the end of a wave of flu is no proof that it is over, and why malaria can be beaten without killing the last mosquito. The paper lets computers spread news like a disease, and wants everybody to catch it."
level: Advanced
time: 5 h
math: true
prereqs:
  - /math/differential-equations/the-phase-plane-and-stability/
  - /math/integral-calculus/first-differential-equations/
  - /math/exponentials-and-logarithms/logarithms/
next:
  - /math/differential-equations/solving-by-steps/
---

## The problem

Fiume was a port on the Adriatic. (Today it is Rijeka, in Croatia.) Its fish market kept lists. The zoologist Umberto D'Ancona went through them after the first world war and wrote down for each year how many per cent of the catch were sharks and rays. People did not like to buy these. They are hunters, and they live on the other fish.

{% include figure.html name="nl-market" caption="Sharks and rays in per cent of the catch at Fiume, from 1914 to 1923. During the war there was little fishing, because the sea was full of mines and warships." %}

In 1914 it was 12 per cent. In the five years from 1915 to 1919 it was 26 per cent on average, and by 1923 it was down to 11 again.

It is clear that there were *more fish* when nobody fished. But why did just the *sharks* gain so much? The nets take both kinds. If both are left in peace, both should gain, one would think, and the shares should stay about the same.

D'Ancona asked the father of his future wife, the mathematician Vito Volterra. Volterra was known for quite different things. In 1926 he gave an answer that is still in the textbooks, and it needs two lines.

## Building the idea

### Step 1: Two lines for eaters and eaten

Let x be the amount of fish that are eaten, and y the amount of sharks. (Say in thousands of tons. The time runs in years.)

**The food fish.** If they are alone, they multiply in proportion to their number. The nets take a fixed share, and so do the sharks. The more sharks there are, the larger is the share that they take:

$$x' = x\,(a - h - b\,y)$$

Here a is the growth without nets and sharks, h is what the nets take per year, and by what the sharks take.

**The sharks.** If they are alone, they starve. The nets take the same share of them. And the more food there is, the better they multiply:

$$y' = y\,(c\,x - d - h)$$

Look at the terms −bxy and +cxy. Both are a *product*. This is the law of meetings: if there are twice as many fish, a shark meets twice as many, and if there are also twice as many sharks, there are four times as many meetings. You will see this product again and again. The two lines together are called the **predator-prey model**, or the Lotka-Volterra equations. (Alfred Lotka had written them down a little earlier, without knowing of the sharks.)

To have something to calculate with, take a = 1, b = 0.12, c = 0.02 and d = 0.3. Before the war the nets took h = 0.4, so

$$\begin{aligned} x' &= x\,(0.6 - 0.12\,y) \\[4pt] y' &= y\,(0.02\,x - 0.7) \end{aligned}$$

(These numbers are invented. b and c are chosen so that the share before the war comes out right.)

### Step 2: The state of rest, and who decides about it

Use the recipe of the last lesson. x′ = 0 if x = 0 or y = 5. y′ = 0 if y = 0 or x = 35. So there are two states of rest: the empty sea, and **35 of food fish with 5 of sharks**. The sharks are 5/40 = 12.5 per cent. In letters

$$x^* = \frac{d+h}{c} \qquad y^* = \frac{a-h}{b}$$

Read this slowly, for it is the whole secret. How many food fish are there? *In the formula there is not one number that belongs to them.* Only d, h and c, how fast the sharks die and how well they are fed. And the number of sharks depends only on a, h and b, on how well the *food fish* multiply.

It sounds wrong, but think about it. If there were more than 35 food fish, the sharks would multiply, and they would do so until it is 35 again. *The eaters decide how many of the eaten there are.* What does the sea do if the food fish begin to multiply better? It makes more sharks out of it.

Now the war. The nets take 0.1 instead of 0.4:

- food fish: 0.4/0.02 = 20. *Fewer* than before.
- sharks: 0.9/0.12 = 7.5. *More* than before.
- share of the sharks: 7.5/27.5 = 27 per cent.

This is the riddle of the fish market. The peace helped the sharks twice, for they were not caught themselves and their food multiplied better. All that the food fish gained was eaten.

{% include figure.html name="nl-shift" caption="The point of rest before the war and in the war. Less fishing moves it to the left and up: fewer food fish, more sharks." %}

### Step 3: Round and round

But is the sea really at rest? Look at the matrix of the slopes at (35, 5). The rows are (0, −4.2) and (0.1, 0). The trace is 0 and the determinant is 0.42. *A centre, says the lens, and you know that this proves nothing.*

First look at what happens in the four quarters around the point.

| food fish | sharks | what follows |
| --- | --- | --- |
| many | few | both grow |
| many | many | sharks grow, fish fall |
| few | many | both fall |
| few | few | fish grow, sharks fall |

So it goes round, against the clock. Does the path close? We need something that is *kept*, as the energy is on the swing. Here is the way to find it: *divide one law by the other.* Then the time drops out, and the variables can be separated as in lesson 10.15.

$$\frac{dy}{dx} = \frac{y\,(0.02\,x - 0.7)}{x\,(0.6 - 0.12\,y)}$$

$$\left(\frac{0.6}{y} - 0.12\right)dy = \left(0.02 - \frac{0.7}{x}\right)dx$$

Integrate both sides and bring everything to one side:

$$V = 0.02\,x - 0.7\ln x + 0.12\,y - 0.6\ln y$$

**V never changes.** It is a **conserved quantity**. And what does it look like? The first two terms make a valley over x, lowest where 0.02 = 0.7/x, so at x = 35. The other two make a valley over y, lowest at y = 5. Together it is a bowl, and the lowest point is the point of rest. The state walks along a line of equal height in a bowl. *So the path is closed.* Now it is proven: a real centre.

{% include figure.html name="nl-loops" caption="Three paths on the map of fish and sharks. Each of them is a line of equal height of V. The dashed lines go through the point of rest." %}

Food fish first, sharks later. On a small loop the peak of the sharks comes a quarter of a round after the peak of the fish. On the large loop of the figure it comes sooner, after an eighth. For small loops the last lesson gives the time of one round, $$2\pi/\sqrt{0.42} = 9.7$$ years.

{% include figure.html name="nl-time" caption="The same over time, for the middle path. The sharks are drawn five times as high. Their peak comes when the food fish are already on the way down." %}

### Step 4: An average that you get for nothing

If the sea goes round and round, what is the use of the point of rest? No market ever sees it. But look at this. Divide the first law by x:

$$\frac{x'}{x} = 0.6 - 0.12\,y$$

On the left stands the derivative of ln x. Now go once round the loop and take the average of both sides. After one round x is back where it was, and so is ln x. So the average on the left is *exactly* 0, and

$$0 = 0.6 - 0.12\cdot(\text{average of } y)$$

**The average of y is 5, on every loop, large or small.** In the same way the average of x is 35. We cannot write down x(t) and y(t) with the usual functions, and still we know their averages to the last digit.

This is what Volterra needed: *fishing moves the averages*, as in Step 2, whatever loop the sea is on.

One caution. These two averages belong to the *amounts*. The lists of the market show the *share* of the sharks, and the average of a share is not the share of the averages. On the small loop of the figure the sharks are 12.7 per cent of all fish on average, on the middle one 14, and on the large one nearly 19, although there are 35 and 5 on average each time. So the lists alone cannot prove the law. They only fit it.

### Step 5: How much of this may one believe?

Volterra's law is a sketch. The food fish would multiply without end if there were no sharks. A shark is never full. The sea has no storms, no seasons and no other animals.

One of these is more than an inaccuracy. Give the food fish a limit of their own, however weak, and there is friction in the motion. The loops become spirals, and the sea comes to rest (Problem 11). *A closed path in such a law stands on a knife's edge: almost every small change of the law destroys it.* So one should not believe in the loops too firmly. Volterra looked for such a perfect cycle in nature until the end of his life. Later D'Ancona himself began to doubt whether his lists proved so much: a war also changes where people fish, and what they bring to the market.

But the other result is robust. With a limit for the food fish we still have $$x^*$$ = (d + h)/c, for the second law is the same. Less fishing, fewer food fish and more sharks. *Ask of each result of a model: does it survive if I change the model a little?* The loop does not. The shift does.

### Step 6: The same product runs an epidemic

A disease comes to a town. Everybody belongs to one of three groups. Let s be the share of those who can still catch it, i the share of the ill who pass it on, and r the share of those who are over it and safe.

The ill and the healthy meet: again a product. An ill person meets others and would infect β of them per day, if all could be infected. But only the share s can. So

$$s' = -\beta\,s\,i \qquad i' = \beta\,s\,i - \gamma\,i$$

γ is the share of the ill who stop being infectious each day. If the illness is passed on for 5 days on average, γ is 1/5. It is the law of the sharks, only that the food does not grow again. *The disease eats its way through the town.*

**The threshold.** Write the second law as i′ = i(βs − γ). The bracket decides. At the beginning s = 1, and the disease spreads if β > γ. The number

$$R_0 = \frac{\beta}{\gamma}$$

is called the **basic reproduction number**. It says how many people one ill person infects in all, while everybody can still catch it: β per day, for 1/γ days. If R₀ is above 1, a spark becomes a fire. If it is below 1, the spark goes out. *Between 0.9 and 1.1 lies the difference between a few cases and one sixth of the town.*

Later, when many have had it, a contact often meets someone who is safe. Then one ill person infects only R₀s others. And this gives the turning point. The number of ill people falls as soon as

$$s < \frac{1}{R_0}$$

With R₀ = 2.5 it is at s = 0.4. If no more than these 40 per cent can catch it from the beginning, it does not even start. For R₀ = 2.5 one must vaccinate 60 per cent, and not everybody. *The other 40 are protected by their neighbours.* This is called **herd immunity**.

{% include figure.html name="nl-wave" caption="A wave with R₀ = 2.5 in which people are infectious for ten days. The number of ill people turns exactly when the share of those who can still catch it falls through 0.4." %}

### Step 7: How does it end?

Many think that a wave ends when everybody has had it. Others think that it ends when the threshold is reached. Neither is right. Divide the laws again:

$$\frac{di}{ds} = \frac{\beta s i - \gamma i}{-\beta s i} = -1 + \frac{1}{R_0\,s}$$

$$i + s - \frac{\ln s}{R_0} = \text{always the same}$$

At the beginning i is nearly 0 and s = 1, so the constant is 1. At the end i is 0 again. What is left of s is called $$s_{\infty}$$:

$$s_{\infty} - \frac{\ln s_{\infty}}{R_0} = 1 \quad\Rightarrow\quad s_{\infty} = e^{-R_0(1 - s_{\infty})}$$

This cannot be solved for $$s_{\infty}$$, but you can walk to it: put in a guess, take the result as the next guess. For R₀ = 2.5 from 0: 0.082, 0.101, 0.106, 0.107, 0.107. **89 per cent have had it, and 11 per cent have not.**

| R₀ | 1.1 | 1.5 | 2 | 2.5 | 4 |
| --- | --- | --- | --- | --- | --- |
| safe share needed, % | 9 | 33 | 50 | 60 | 75 |
| share infected, % | 18 | 58 | 80 | 89 | 98 |

Two surprises. First, *some always escape*. The fire goes out not because there is no more wood, but because the pieces lie too far apart. Second, *the wave shoots over*. 60 per cent would be enough to stop it. But when the 60 are reached, very many are ill at the same moment, and each of them still infects somebody, a little less than one each. So another 29 per cent are infected on the way down. Nobody needs these 29.

{% include viz.html type="function-plot" family="outbreak" caption="Left, the shares over time. Right, the same on the map: those who can still catch it to the right, the ill upwards." %}

*Try it:* leave R₀ at 2.5 and give more and more people protection before the start. The peak becomes lower and later. At 60 per cent it is gone. Now take the protection away and lower R₀ slowly towards 1. What happens to the share that is infected in the end? Does it fall evenly?

{% include figure.html name="nl-last" caption="The share that is infected in the end, for every R₀. Up to 1 it is nothing. Then it rises steeply." %}

## Where the formula comes from

**Why a product?** Look at one shark for one day. It swims through a certain volume v of water and eats a certain share e of the fish that it meets. In a sea of the volume W with x fish there are vx/W of them in its way. So it eats (ev/W)·x, and y sharks eat y times this. The product comes from two assumptions: *everyone moves about at random*, and *nobody gets in the way of anybody else*. If the fish swim in swarms, if a shark is full, or if people meet their family every day and strangers never, the product is wrong. (Lesson 9.4 had a ladybird that needs time to eat.)

**Why does dividing give a kept quantity?** With two variables, x′ = f(x, y) and y′ = g(x, y), the slope of the path is g/f. The time is gone. If g/f can be written as (something with x)·(something with y), the variables can be separated, and the constant of integration is the kept quantity. This works for all laws of the form x′ = x·A(y), y′ = y·B(x). It does not work for most others.

**Why does V form a bowl?** The second derivative of −ln x is 1/x², always positive. A straight line does not bend. So each of the two parts bends upwards everywhere and has one lowest point, and near 0 and far out it rises without limit. Every line of equal height above the bottom is one closed loop.

**How high is the peak?** Put s = 1/R₀ into the kept quantity:

$$i_{\text{max}} = 1 - \frac{1 + \ln R_0}{R_0}$$

For R₀ = 2.5 it is 1 − 1.9163/2.5 = 0.233. Nearly a quarter of the town is ill on the same day.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Two groups meet: write a product. Then ask three questions. Where is each bracket zero? (That is the state of rest, or the threshold.) What do I get if I divide one law by the other? (Something that is kept.) What is the average of x′/x over a round? (Zero, and this gives the averages.) At the end change the law a little and see which of your answers are still true.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The poison that made more pests

In the 1880s a scale insect from Australia was killing the orange trees of California. In 1888 and 1889 its natural enemy, a small red ladybird, was brought after it. Within a short time the pest was no longer a problem. In the 1940s farmers began to use the new poison DDT. And in 1946 the scale insect was back, in masses, in many of the groves that had been sprayed.

Let x be the scale insects and y the ladybirds, in suitable units, and t in months:

$$\begin{aligned} x' &= x\,(0.9 - 0.3\,y) \\[4pt] y' &= y\,(0.06\,x - 0.6) \end{aligned}$$

Regular spraying kills the share 0.3 per month of both.

**Asked.** How many scale insects are there on average, without and with the poison? What if the poison kills only the pest? What if the pest has become resistant to it?

**Plan.** Write h into each law and find the point of rest. By Step 4 it is also the average over each round.

**Work.** *Without poison:* $$y^*$$ = 0.9/0.3 = 3 and $$x^*$$ = 0.6/0.06 = 10.

*With poison for both:* x′ = x(0.6 − 0.3y) and y′ = y(0.06x − 0.9). So $$y^*$$ = 2 and $$x^*$$ **= 15**. There are half as many pests again, and a third of the helpers is gone.

*Poison only for the pest:* x′ = x(0.6 − 0.3y), and the second law stays. So $$y^*$$ = 2 and $$x^*$$ = 10. *The same number of pests as without poison!* What the poison kills, the ladybirds do not get to eat, and some of them starve.

*Pest resistant:* x′ = x(0.9 − 0.3y) and y′ = y(0.06x − 0.9). So $$x^*$$ = 15 and $$y^*$$ = 3. More pests again, and the poison does nothing at all for the farmer.

**Close.** None of the three helps. The reason is each time in the *second* law: how many pests there are is decided by what the ladybirds need. Does more poison help? Up to h = 0.9 it makes things worse, with $$x^*$$ up to 25. Above 0.9 the pest dies out, and so do the ladybirds. From then on one has to spray for ever. For a few pests always survive or come over from the neighbour, and after the first pause there is nobody left to eat them.

*What does the model leave out?* It speaks about averages over many months. In the week after the spraying the farmer sees dead insects, and is content. That is why the mistake was repeated so often. *A short look and a long look give opposite answers.*

### Example 2: Your move. The flu in the boarding school

In January 1978 the flu came to a boarding school in the north of England with 763 boys. Each day it was written down how many of them lay in bed:

| day | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| in bed | 3 | 8 | 26 | 76 | 225 | 298 | 258 |

Assume that a boy passes the flu on for 2.5 days. So γ = 0.4 per day.

- (a) From day 0 to day 4 the number grew from 3 to 225. What is the growth rate per day? What are β and R₀?
- (b) At how many boys who can still catch it does the number of ill boys turn? How many are ill at the same time at the peak? Compare with the table.
- (c) How many boys escape? Walk to the solution from 0.
- (d) In all, 512 boys fell ill. Compare with (c). What could explain the difference?
- (e) How many boys should have been vaccinated before the holidays ended?

<details class="check" markdown="1">
<summary>Part (a): from the growth to R₀</summary>

At the beginning s = 1, so i′ = (β − γ)i, and i grows like $$e^{(\beta - \gamma)t}$$. ln(225/3)/4 = 4.317/4 = 1.08 per day. (It doubles every 15 hours.) So β = 1.08 + 0.4 = 1.48 and R₀ = 1.48/0.4 = 3.7.

</details>

<details class="check" markdown="1">
<summary>Part (b): the turn and the peak</summary>

It turns at 763/3.7 = 206 boys who can still catch it. The peak is 1 − (1 + ln 3.7)/3.7 = 1 − 2.308/3.7 = 0.376 of the school, that is 287 boys. *The table has 298 on day 5.* We put in the first four days only, and out comes the height of the peak. That is a good sign for the law.

But look back at (a). There we said s = 1, and on day 4 that is no longer true. If the law runs with β = 1.48, it has only 145 boys in bed on day 4, and not 225. A β of 1.6 comes closer to the table, with 195 on day 4. Then the peak is 309. So 1.48 is a little too small, but the height of the peak hardly depends on it.

</details>

<details class="check" markdown="1">
<summary>Part (c): who escapes</summary>

$$s_{\infty} = e^{-3.7(1 - s_{\infty})}$$. From 0: 0.0247, 0.0271, 0.0273, 0.0274. That is 0.0274 · 763 = 21 boys. So 742 catch it.

</details>

<details class="check" markdown="1">
<summary>Part (d): 230 boys too many</summary>

The model has 742, the school had 512. Some possible reasons: boys who caught it and did not feel ill, so that nobody counted them. Boys who were immune from the start. (Then the first s is not 1, and the numbers in (a) and (b) change as well.) Boys in other houses who met the rest less often. And the sick lay in bed, where they met hardly anybody.

*The table alone cannot tell which it was.* A blood test of those who stayed well could have. A model that fits the peak need not be right about the end.

</details>

<details class="check" markdown="1">
<summary>Part (e): the vaccination</summary>

1 − 1/3.7 = 0.73 of 763, that is 557 boys. The other 206 would have been safe with them, if the vaccine works for everybody who gets it.

</details>

**Answer:** (a) 1.08 a day, β = 1.48, R₀ = 3.7. (b) At 206; 287 at the peak, and the table has 298. (c) About 21. (d) 742 against 512: hidden cases, immunity, separate groups. (e) 557.

{% include figure.html name="nl-school" caption="The flu in the school. Dots: boys in bed. Line: the law with β = 1.48 and γ = 0.4 and three boys at the start. The first three days and the height of the peak fit. On days 4 and 5 the law is late, for β is a little too small. At the end the school was well again more quickly than the law says." %}

### Example 3: Off the usual path. The wave that was beaten

A new flu comes to a town of 100,000. R₀ is 2.5, and people are infectious for ten days. When 1 per cent of the town is ill, the town council acts. Schools, theatres and shops are closed, and people have only a fifth of their usual contacts. After eight weeks, of 1,000 ill people there are 60 left.

**Asked.** The council wants to open everything again. What will happen?

**The wrong turn.** "The curve has been falling for eight weeks. It is at one seventeenth, and nobody doubts any more that we have beaten it. With so few ill people it can no longer get going. We open."

**What went wrong.** The council looks at i. But the law of growth is i′ = γ(R₀s − 1)i, and *i is not in the bracket.* What is in it is s, and s is still 0.97. Nothing has changed since the beginning, except that there are now 60 ill people instead of one. R is 2.5 · 0.97 = 2.4 again. The number grows by 0.14 a day and doubles every five days. After 20 days it is back at 1,000, and in the end nearly 89 per cent have had it, as if nothing had been done.

**How to notice.** When a number falls, ask *why*. Is it because the conditions have changed for good, or because somebody is holding it down? Let go in your thoughts: which way does it move? Every state with i = 0 is a state of rest. But only those with s < 1/R₀ are stable. *The rest lasts until the first spark.*

**The right way.** There are three honest ways out.

1. *Change s without the disease:* vaccinate. The closing makes sense if it buys the time until the vaccine is there. At 60 per cent one may open.
2. *Keep R below 1 for good,* with measures that people can live with for years, or put out the last spark and watch every arrival.
3. *Let the wave run, but slowly.* If there is no vaccine and will be none, the best that can be reached is s = 0.4, and not 0.107. For this the wave must be slowed down so much that it ends just there. With the number R of the measures

$$\begin{aligned} \ln 0.4 &= -R\,(1 - 0.4) \\[4pt] R &= \tfrac{0.916}{0.6} = 1.53 \end{aligned}$$

This is 39 per cent fewer contacts, for the whole wave. Then 60 per cent are infected instead of 89, and no second wave can come. At the peak 6.8 per cent are ill at the same time, instead of 23.

{% include figure.html name="nl-three" caption="The number of ill people in three towns. The first does nothing, the second closes for eight weeks and opens, the third has 39 per cent fewer contacts from beginning to end." %}

**Close.** *Too strong and too short, and one has only moved the wave. Too weak, and it shoots over.* Which of the three ways is right does not follow from the law. It depends on how dangerous the disease is, and whether a vaccine is coming. The law only says what each way leads to. And a strong measure is never useless if it is used to win time for something.

## What people get wrong

**Looking at the number of cases to judge the danger.** Growth is decided by the bracket, and the number of cases is outside it. *How to notice:* few cases and R above 1 are worse than many cases and R below 1.

**"The share needed is reached, so it is over."** When s falls through 1/R₀, the number of ill people is at its *highest*. *How to notice:* at the threshold each one still infects one other. That is not zero.

**Taking the average for the state.** Volterra's averages are true over whole rounds. In a single year the number of sharks may be anything. *How to notice:* ask how long a round takes, and whether the data cover one. The war lasted about four years, a round about ten.

**Mixing shares and numbers.** If s and i are shares, β is "per day". If they are numbers of people, it is "per person and day", and the size of the town is hidden in it. For the school of Example 2 it would be 1.48/763 = 0.0019. Whoever puts this into a town of 100,000 gets an R₀ of nearly 500. *How to notice:* write the unit next to β, and calculate R₀ before anything else.

**Believing in the closed loop.** It is a property of the simplest version. *How to notice:* put a small friction in and see whether it survives.

**Forgetting that people react.** β is not a constant of nature like the speed of light. When many are ill, people stay at home. Then β falls by itself, and wants to rise again when the fear is gone. *How to notice:* compare the law with the data for the early part and for the late part separately.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** The law x′ = x(2 − y), y′ = y(x − 3).

- (a) Find the state of rest with both, and T and D there.
- (b) Divide the laws and find the quantity V that is kept. Check it by working out V′.
- (c) What are the averages of x and y over a round? How long is a small round?
- (d) At the points (3, 1), (5, 2), (3, 4) and (1, 2): in which direction does the state move?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (3, 2). The rows are (0, −3) and (2, 0): T = 0, D = 6.

(b) dy/dx = y(x − 3)/(x(2 − y)), so (2/y − 1)dy = (1 − 3/x)dx. V = x − 3 ln x + y − 2 ln y. V′ = (1 − 3/x)x′ + (1 − 2/y)y′ = (x − 3)(2 − y) + (y − 2)(x − 3) = 0.

(c) From x′/x: the average of y is 2. From y′/y: the average of x is 3. A small round takes 2π/√6 = 2.57.

(d) (3, 1): x′ = 3, y′ = 0, to the right. (5, 2): x′ = 0, y′ = 4, up. (3, 4): x′ = −6, y′ = 0, to the left. (1, 2): x′ = 0, y′ = −4, down. So it goes round against the clock.

**Check.** The point of rest and the averages are the same numbers, as they must be.

**Answer:** (a) (3, 2), T = 0, D = 6. (b) V = x − 3 ln x + y − 2 ln y. (c) 3 and 2; 2.57. (d) Right, up, left, down.

</details>

**2.** From words to numbers.

- (a) A person is infectious for 5 days and would infect 0.6 people a day. Find R₀, the growth rate at the beginning, the doubling time and the share that must be safe.
- (b) The number of cases doubles every 3 days, and people are infectious for 6 days. Find R₀.
- (c) R₀ is 1.25. How many per cent of the town are infected in the end? (Walking is slow here, for each step closes only a fifth of the gap. Try values instead: if you put in 0.6, the right side is larger than 0.6. If you put in 0.65, it is smaller.)
- (d) A disease with R₀ = 0.9 is brought in by 200 travellers. How many people have it in the end, all together? (*Hint:* 200 infect 180, and these infect 162.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) β = 0.6, γ = 0.2. R₀ = 3. Growth 0.4 a day, doubling in ln 2/0.4 = 1.7 days. Safe: 1 − 1/3 = 67 per cent.

(b) Growth ln 2/3 = 0.231 = β − 1/6. So β = 0.398 and R₀ = 6 · 0.398 = 2.4.

(c) $$s_{\infty} = e^{-1.25(1 - s_{\infty})}$$ gives 0.629. So 37 per cent.

(d) 200(1 + 0.9 + 0.81 + …) = 200/0.1 = 2,000.

**Check.** For (c): 1.25 · 0.371 = 0.464, and $$e^{-0.464} = 0.629$$.

**Answer:** (a) 3; 0.4 a day; 1.7 days; 67 per cent. (b) 2.4. (c) 37 per cent. (d) 2,000.

</details>

**3.** The end of the wave.

- (a) R₀ = 3. Walk from 0 to $$s_{\infty}$$.
- (b) s = 1 also solves the equation, for every R₀. What does this solution mean? When is it the one that happens?
- (c) R₀ = 1 + ε with a small ε. Put $$z = 1 - s_{\infty}$$ and use $$e^{-u} \approx 1 - u + u^2/2$$. Show that z is about 2ε. Test it with R₀ = 1.05, where the exact value is 9.4 per cent.
- (d) How many in 100 are infected in addition if R₀ rises from 1.05 to 1.1? And from 4 to 5?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 0.0498, 0.0578, 0.0592, 0.0595, 0.0595. So 94 per cent are infected.

(b) Nobody is infected. It is the state before the first case. For R₀ ≤ 1 it is the only one. For R₀ > 1 it is unstable: one case is enough to leave it.

(c) $$1 - z = e^{-R_0z} \approx 1 - R_0z + R_0^2z^2/2$$. So (R₀ − 1)z = R₀²z²/2 and z = 2(R₀ − 1)/R₀² ≈ 2ε. For ε = 0.05 it says 10 per cent, or 2 · 0.05/1.1025 = 9.1 with the finer formula. The exact value lies between them.

(d) From 9.4 to 17.6: 8 more. From 98.0 to 99.3: one more. *Near the threshold every little counts. Far above it, hardly anything does.*

**Check.** For (a): 3 · 0.9405 = 2.82, and $$e^{-2.82} = 0.0596$$.

**Answer:** (a) 0.0595. (b) Nobody infected; the only one for R₀ ≤ 1. (c) z ≈ 2ε. (d) 8 more, and one more.

</details>

**4.** β = 0.3 and γ = 0.1 per day, so R₀ = 3. Four proposals:

- (a) Everybody has half as many contacts.
- (b) A medicine halves the time in which one is infectious.
- (c) Half of the people are vaccinated.
- (d) A test finds the ill early. With it they infect others for only 2 days on average, not for 10.

For each one find R and the growth rate per day. Which of them stop the wave? Which slow it down most?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) β = 0.15: R = 1.5, growth 0.15 − 0.1 = 0.05.

(b) γ = 0.2: R = 1.5, growth 0.3 − 0.2 = 0.1.

(c) s = 0.5: R = 1.5, growth 0.15 − 0.1 = 0.05.

(d) γ = 0.5: R = 0.6, growth −0.2. *Only this one stops it.*

With (a), (b) and (c) R is the same, but with (b) the number doubles in 7 days, and with (a) and (c) in 14. With (b) each ill person infects just as many as with (a), but in half the time. R says how large the wave gets. How quickly it comes is another number.

**Check.** The growth rate is γ(R − 1): for (b) 0.2 · 0.5 = 0.1.

**Answer:** R = 1.5, 1.5, 1.5, 0.6; growth 0.05, 0.1, 0.05, −0.2. Only (d) stops it; of the others (a) and (c) slow it down more.

</details>

**5.** True or false? Give a reason or an example against it.

- (a) If the food fish multiply twice as fast (a is doubled, no fishing), there are twice as many of them on average.
- (b) On a larger loop the average number of sharks is larger.
- (c) If two thirds of the people are safe and R₀ is 3, one ill person infects nobody.
- (d) A disease with R₀ = 4 infects twice as many people in the end as one with R₀ = 2.
- (e) Two different loops of the same law can cross.
- (f) If the number of ill people falls, each of them infects less than one other on average.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. $$x^*$$ = d/c does not contain a. There are twice as many *sharks*.

(b) False. By Step 4 the average is a/b on every loop. A larger loop has higher peaks, and longer times with few.

(c) False. One on average: 3 · ⅓. The number of ill people stays about the same.

(d) False. 98 per cent and 80 per cent.

(e) False. At the crossing the state would have two different futures. The law gives only one.

(f) True. i′ = γ(R₀s − 1)i is negative exactly when R₀s < 1.

**Check.** For (b) in numbers: a loop on which y goes from 1 to 14 can have the average 5, if it stays longer near 1.

**Answer:** (a) false, (b) false, (c) false, (d) false, (e) false, (f) true.

</details>

### In the wild

**6.** *Must one kill every mosquito?* Ronald Ross found out in 1897 that mosquitoes carry malaria. When he proposed to fight them, many said that it was hopeless, for nobody can kill them all. In 1911 he answered with two equations. Let x be the share of the people who are ill, y the share of the mosquitoes that carry it, and m the number of mosquitoes per person:

$$\begin{aligned} x' &= m\,b\,y\,(1 - x) - \rho\,x \\[4pt] y' &= c\,x\,(1 - y) - \mu\,y \end{aligned}$$

Take b = 0.02 and c = 0.01 per day (bites that pass it on, in each direction), ρ = 0.01 (one is ill for 100 days) and μ = 0.1 (a mosquito lives for ten days).

- (a) Find T and D at (0, 0). Above which m does malaria stay?
- (b) Find the other state of rest in letters. How many people are ill for m = 10?
- (c) How many are ill if the mosquitoes are reduced to m = 6? And to m = 5?
- (d) With m = 10, compare: half as many mosquitoes; mosquitoes that live half as long; nets, so that people are bitten half as often. By which factor does each raise the threshold?
- (e) A country has fought the mosquitoes for two years. They are down by 40 per cent, and it has cost a lot. A newspaper writes: "Still 15 of 100 people ill. The fight has failed." What do you answer?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two groups that infect each other. Each product is a meeting.

(a) The rows are (−ρ, mb) and (c, −μ). T < 0 and D = ρμ − mbc = 0.001 − 0.0002m. D is negative, a saddle, for m > 5. So malaria stays if there are more than **5 mosquitoes per person**, and it dies out if there are fewer.

(b) From the second law y = cx/(cx + μ). Put it into the first and divide by x: $$x^* = \frac{mbc - \rho\mu}{c\,(mb + \rho)}$$. For m = 10: 0.001/(0.01 · 0.21) = 0.48. *Half of the people are ill.* Of the mosquitoes only 0.00476/0.10476 = 4.5 per cent carry it.

(c) m = 6: 0.0002/(0.01 · 0.13) = 0.15. m = 5: 0.

(d) The threshold is m = ρμ/(bc). Half as many mosquitoes: the threshold stays at 5, and m = 5 is just there. Half the life: μ = 0.2, threshold 10. Nets: b *and* c are halved, for a mosquito must bite twice, once to get it and once to pass it on. Threshold 20. *Nets count double.*

(e) The first 40 per cent brought it from 48 to 15. The next 10 of the original 100 bring it to 0. Whoever stops now loses everything.

**Check.** In (b): infections 10 · 0.02 · 0.0454 · 0.524 = 0.00476, recoveries 0.01 · 0.476 = 0.00476.

**Answer:** (a) m > 5. (b) 48 per cent. (c) 15 per cent, and none. (d) Not at all (but m is halved), by 2, by 4. (e) They are one mosquito per person away from the end.

</details>

**7.** *The safe country and the unsafe school.* For measles R₀ is about 15. In a country 95 per cent of the children are vaccinated.

- (a) What share is needed? Is the country safe?
- (b) In one private school with 500 children only 80 per cent are vaccinated. A child comes back from a journey with measles. What is R in the school?
- (c) At the start s = 0.2. Show that at the end $$s_{\infty} = 0.2\,e^{-15(0.2 - s_{\infty})}$$. How many children catch it?
- (d) The ministry reports every year: "95 per cent, all is well." What should it report instead?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The threshold is a statement about those who really meet each other, and not about an average on paper.

(a) 1 − 1/15 = 93.3 per cent. With 95 per cent, R = 15 · 0.05 = 0.75. On average the country is safe.

(b) R = 15 · 0.2 = 3. An outbreak.

(c) The kept quantity i + s − (ln s)/R₀ starts with s = 0.2. At both ends i is about 0, so 0.2 − (ln 0.2)/15 = $$s_{\infty} - (\ln s_{\infty})/15$$, and this is the formula. From 0: 0.0100, 0.0116, 0.0118, 0.0119. So 0.0119 · 500 = 6 of the 100 escape, and **94 children** catch it. The vaccinated 400 are protected.

(d) The *lowest* shares: how many schools and quarters are below 93 per cent, and how many children are there. An average can be fine while one part is on fire.

**Check.** ln(0.0119/0.2) = −2.82, and 15 · 0.1881 = 2.82.

**Answer:** (a) 93.3 per cent; yes, on average. (b) 3. (c) About 94. (d) The places below the threshold.

</details>

**8.** *The boats are the sharks.* A lake belongs to nobody. x is the stock of fish (1 is what the lake can feed), B the number of boats in suitable units. A boat catches in proportion to the stock. If boats earn more than they cost, new ones come, and if less, some give up:

$$\begin{aligned} x' &= 0.5\,x\,(1 - x) - x\,B \\[4pt] B' &= k\,B\,(10\,x - w) \end{aligned}$$

10 is the price and w what a boat costs to run.

- (a) With w = 4, find the state of rest, and the catch xB.
- (b) The government wants to help the fishers and pays half of the costs, so w = 2. What happens to the stock, the number of boats and the catch?
- (c) The price doubles, w stays at 4. What happens?
- (d) What is the largest catch that the lake can give for ever, and at which x? Which fee per boat leads there, if w is 4 without it?
- (e) What does a fisher earn in each of the cases, over the costs? Why is this no accident?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** x′ with a product, B′ with a bracket that contains only x. Eaten and eaters.

(a) 10x = 4, so x = 0.4. B = 0.5(1 − 0.4) = 0.3. The catch is 0.12.

(b) x = 0.2, B = 0.4, catch 0.08. *More boats, half the fish, and a third less on the table.*

(c) 20x = 4: x = 0.2, the same as (b). A high price for a fish is a danger for it.

(d) The catch for ever is what grows back, 0.5x(1 − x). It is largest at x = 0.5, with 0.125. For this 10 · 0.5 = 5 must be the cost, so the fee is 1.

(e) Nothing, in every case: the bracket is 0 at rest. As long as there is something to earn, new boats come, until there is nothing left. In (d) the fee at least goes to the public, 1 · 0.25.

**Check.** For (d): 0.5 · 0.24 = 0.12 at x = 0.4, a little less than 0.125.

**Answer:** (a) x = 0.4, B = 0.3, catch 0.12. (b) 0.2, 0.4, 0.08. (c) As in (b). (d) 0.125 at x = 0.5, fee 1. (e) Nothing over the costs.

</details>

**9.** *The night on which the sewage plant died.* In a tank live bacteria that eat dirt. b is their amount, s the dirt in milligrams per litre. Water with S = 300 flows in, and the same amount flows out, with bacteria in it. D is the flow per day in tankfuls. The bacteria multiply at the rate μ(s) = 4s/(s + 100) per day:

$$\begin{aligned} b' &= b\,(\mu(s) - D) \\[4pt] s' &= D\,(S - s) - \mu(s)\,b/Y \end{aligned}$$

(Y says how much bacteria grow from one unit of dirt.)

- (a) How dirty is the water that leaves the tank, for D = 1 and for D = 2?
- (b) A factory is connected, and S rises to 600. What happens to s in the outflow, once things have settled?
- (c) Up to which D can the bacteria live at all, with S = 300?
- (d) It rains for three days, and D is 4. Show that at most 5 per cent of the bacteria are left. How long does it take after the rain, with D = 1 and s near 300, until they are as many as before?
- (e) Real plants let the outflow stand in a second tank, where the bacteria sink to the bottom, and pump them back. Which letter of the law does this change?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The bracket of the eaters again. It decides about the food.

(a) μ(s) = D: 4s = D(s + 100), so s = 100D/(4 − D). For D = 1 it is 33, for D = 2 it is 100.

(b) *Nothing.* S does not occur in the bracket. There are only more bacteria. (This is what makes such plants so good.)

(c) s can be 300 at most, and μ(300) = 4 · 300/400 = 3. For D > 3 the bracket is negative, whatever s is. The bacteria are washed out faster than they multiply.

(d) b′/b = μ − 4 ≤ 3 − 4 = −1. After three days at most $$e^{-3} = 0.05$$ is left. Afterwards b grows at the rate 3 − 1 = 2 a day, so it needs at least 3/2 = 1.5 days, and longer, for s falls and with it the rate. In this time dirty water runs into the river.

(e) The D in the first line. The water leaves with D, the bacteria leave more slowly. So water may run through quickly while the bacteria stay.

**Check.** For (a) with D = 1: μ(33.3) = 133.3/133.3 = 1.

**Answer:** (a) 33 and 100. (b) It stays the same. (c) D < 3. (d) At most 5 per cent; more than 1.5 days. (e) The D in b′.

</details>

**10.** *Why did measles come back every two or three years?* Before there was a vaccine, big waves of measles came in England every other year. New food for the disease is born all the time. With births at the rate ν = 1/70 per year

$$s' = \nu - \beta\,s\,i - \nu\,s \qquad i' = \beta\,s\,i - \gamma\,i$$

(those who die with i are left out). R₀ = 15, and from the infection to the end of being infectious two weeks pass, so γ = 26 per year.

- (a) Find $$s^*$$ and $$i^*$$. How many people are ill at the same moment, in a town of a million?
- (b) Find T and D there. Show that D is νγ(R₀ − 1). What kind of point is it?
- (c) How long does one swing take? By which factor does it get smaller in this time?
- (d) So the waves should die out. Yet they came for decades. Think of the last lessons: what could keep them going?
- (e) Now 70 per cent of the newborn are vaccinated. This is not enough to stop the disease. Show that it acts like ν · 0.3 births, and find the new time between two waves. Why is a long pause no proof of success?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The food grows again, slowly. Now it is really the law of fish and sharks, with a little friction.

(a) $$s^*$$ = 1/R₀ = 1/15. From s′ = 0: $$\beta s^*i^*$$ = ν(1 − $$s^*$$). Since $$\beta s^*$$ = γ, $$i^*$$ = (ν/γ)(14/15) = 0.000513. In a million that is 513 people. *Only one in 2,000 is ill, and yet nearly everybody has it once.*

(b) The rows are (−$$\beta i^*$$ − ν, −$$\beta s^*$$) and ($$\beta i^*$$, 0). $$\beta i^*$$ = R₀$$\gamma i^*$$ = ν(R₀ − 1). So T = −νR₀ = −0.214 and D = $$\beta s^* \cdot \beta i^*$$ = γν(R₀ − 1) = 5.2. T² is much smaller than 4D: a stable spiral.

(c) 2π/√5.2 = 2.76 years. The factor is $$e^{-0.107\cdot2.76} = 0.74$$.

(d) A push at regular times: school holidays. When school begins, the children meet again. A push once a year, and an own swing of between two and three years: the disease falls in step with every second push. (And in small towns chance gives new kicks.)

(e) Of the ν newborn, only 0.3ν can catch it. So 0.3ν stands in place of the first ν, and nothing else changes. $$s^*$$ is still 1/15. From s′ = 0 comes $$\beta i^*$$ = 0.3ν/$$s^*$$ − ν = ν(0.3 · 15 − 1). In (b) there was 15 at this place, now it is 4.5. So D = νγ(4.5 − 1) = 1.3, and the swing takes 2π/√1.3 = 5.5 years. During the pause those who are not vaccinated pile up. *A quiet time after a vaccination that is too weak is only a longer breath.*

**Check.** For the friction: half of T is 0.107.

**Answer:** (a) 1/15 and 0.000513, about 513 people. (b) T = −0.214, D = 5.2, stable spiral. (c) 2.76 years, 0.74. (d) The school year pushes it. (e) 5.5 years.

</details>

### Stretch

**11.** *The knife's edge.* Give the food fish a limit: x′ = x(3 − x − y), y′ = y(x − 1).

- (a) The point of rest is (1, 2). (It is a stable spiral, see Problem 1 of the last lesson.) Take V = x − ln x + y − 2 ln y and show that V′ = −(x − 1)².
- (b) Why does this prove that *every* start with some fish and some sharks ends at (1, 2)?
- (c) Now fish with h: x′ = x(3 − h − x − y), y′ = y(x − 1 − h). Where is the point of rest? Is Volterra's result still true?
- (d) How much may one fish before the sharks are gone? And before the food fish are gone? What does this say about large hunters in the sea?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) V′ = (1 − 1/x)x′ + (1 − 2/y)y′ = (x − 1)(3 − x − y) + (y − 2)(x − 1) = (x − 1)(1 − x) = −(x − 1)².

(b) V is a bowl with its lowest point at (1, 2), and it falls. It can only stop falling where x stays 1. But if x = 1, then x′ = 2 − y, so x stays 1 only if y = 2. (This is the reason that you gave for the swing in the last lesson.) *The loops are gone. The smallest limit is enough.*

(c) $$x^*$$ = 1 + h and $$y^*$$ = 3 − h − (1 + h) = 2 − 2h. More fishing, more food fish and fewer sharks. It is still true.

(d) $$y^*$$ = 0 at h = 1. After that the food fish alone live at 3 − h, up to h = 3. *The hunters go first*, although nobody wants to catch them.

**Check.** In (c) with h = 0 it is (1, 2).

**Answer:** (a) as shown. (b) V falls until x = 1 and y = 2. (c) (1 + h, 2 − 2h); yes. (d) 1 for the sharks, 3 for the food fish.

</details>

**12.** *The same equation by chance, and two kinds of people.*

- (a) N people. During the whole illness each ill person infects any other person with the chance R₀/N. A share z has been infected in the end. What is the chance that a certain person has escaped all of them? Let N grow and compare with Step 7. (*Hint:* lesson 4.2.)
- (b) The answer contains no time at all. What follows for two diseases with the same R₀, of which one is infectious for 3 days and the other for 3 weeks?
- (c) People are different. 20 per cent have three times the usual number of contacts, and 80 per cent half of it. (So the average is 1.) The active ones catch it three times as easily, *and* pass it on to three times as many. With a factor q for the disease, one ill person infects q times the average of (contacts)². For which q is R₀ = 2.5?
- (d) In the end the active escape with the chance $$e^{-3Z}$$ and the others with $$e^{-Z/2}$$, where $$Z = q\,\big(0.6\,(1 - e^{-3Z}) + 0.4\,(1 - e^{-Z/2})\big)$$. Walk to Z from 1. How many people are infected in all? Compare with the 89 per cent of Step 7.
- (e) There is vaccine for 20 per cent. Who should get it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) There are zN who were ill, and each misses this person with the chance 1 − R₀/N. All of them: $$(1 - R_0/N)^{zN}$$, and this goes to $$e^{-R_0z}$$. The share of those who escape is 1 − z. So $$1 - z = e^{-R_0z}$$, the equation of Step 7. (In the paper of lesson 11.3 the size of the large group in a town came from an equation of the same kind: a share stands on both sides, and one walks to it.)

(b) They infect the same number in the end. Only the speed is different.

(c) The average of the squares is 0.2 · 9 + 0.8 · 0.25 = 2.0. So q = 1.25.

(d) 0.91, 0.88, 0.88, 0.87, 0.87. $$e^{-3\cdot0.872} = 0.073$$ and $$e^{-0.436} = 0.647$$. Infected: 0.2 · 0.927 + 0.8 · 0.353 = 0.47. *47 per cent and not 89*, with the same R₀. The active are infected early, and then the disease has lost its best carriers.

(e) The active. Without them the average of the squares is 0.8 · 0.25 = 0.2, and R = 1.25 · 0.2 = 0.25. The disease dies at once. Given to 20 per cent of people at random, R would only fall to 2.0.

**Check.** The share of contacts: 0.2 · 3 = 0.6 and 0.8 · 0.5 = 0.4. They stand in the formula for Z.

**Answer:** (a) $$(1 - R_0/N)^{zN} \to e^{-R_0z}$$. (b) The same end. (c) 1.25. (d) 47 per cent. (e) The active ones.

</details>

**13.** *Flattening the curve.* Of all who are ill, 5 per cent need a bed in the hospital. There are beds for 0.3 per cent of the town.

- (a) How many may be ill at the same time?
- (b) Use $$i_{\text{max}} = 1 - (1 + \ln R)/R$$. Is R = 1.5 low enough? And 1.4?
- (c) Show that $$i_{\text{max}} \approx \varepsilon^2/2$$ for R = 1 + ε. (*Hint:* ln(1 + ε) ≈ ε − ε²/2 and 1/(1 + ε) ≈ 1 − ε + ε².) If ε is halved, what happens to the peak? And to the number infected in the end (Problem 3)?
- (d) R falls from 2.5 to 1.5. By which factor does the peak get lower, and by which the final number? What does flattening mainly do?
- (e) The growth rate is γ(R − 1). About how many times as long does the way up to the peak take?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 0.3/5 = 6 per cent.

(b) R = 1.5: 1 − 1.4055/1.5 = 0.063, just too much. R = 1.4: 1 − 1.3365/1.4 = 0.045, enough.

(c) (1 + ln R)/R ≈ (1 + ε − ε²/2)(1 − ε + ε²) ≈ 1 + ε − ε²/2 − ε − ε² + ε² = 1 − ε²/2. Half the ε, a *quarter* of the peak, but only half of the final number.

(d) The peak: 0.233/0.063 = 3.7 times lower. The final number: 89 to 58 per cent, 1.5 times lower. *It protects the hospitals more than the people.* But where a hospital still has beds, fewer of the ill die.

(e) 1.5/0.5 = 3 times as long. The town needs patience.

**Check.** For (c) with ε = 0.1: 0.005, and the formula gives 0.0043.

**Answer:** (a) 6 per cent. (b) 1.5 no, 1.4 yes. (c) A quarter; half. (d) 3.7 and 1.5. (e) Three times.

</details>

## In a paper

Alan Demers and others, "Epidemic Algorithms for Replicated Database Maintenance", *Proceedings of the Sixth Annual ACM Symposium on Principles of Distributed Computing* (1987). The quotations and tables are from the edition of 1989 by Xerox PARC.

**The task.** The company Xerox had a network with several hundred computers in many countries. Each of them held a copy of the same address book. If somebody changed an entry at one place, all the others had to hear of it. To send it to everybody at once was not reliable: some letters got lost, and no computer knew a complete list of all the others. To compare whole address books each night, and to send letters about every difference, made up to 90,000 letters a night, and the network broke down under them.

**The idea.** Let the news spread like a disease. A computer that has news calls another one at random and tells it. That one does the same. When a computer notices that its news is no longer news, it loses interest. The authors say what is different from medicine: "… we would be pleased with the rapid and complete spread of an update". *They want an epidemic that catches everybody.*

**Count along.** Let s be the share of computers that have not heard the news, and i the share of those that pass it on. In one unit of time each active one makes one call. With the chance 1/k it gives up after a call that was not needed:

$$s' = -s\,i \qquad i' = s\,i - \tfrac1k\,(1 - s)\,i$$

The second term is new. One does not "get well" by itself, but by calling somebody who knows it already. Such calls have the share 1 − s.

**Work it.**

- (a) Divide the laws. Find i as a function of s, with i = 0 at s = 1.
- (b) When is i = 0 again? Walk to the solution for k = 1 and k = 2. The paper says: "… at k = 1 this formula suggests that 20% will miss that rumor, while at k = 2 only 6% will miss it."
- (c) Which R₀ has a disease that ends in the same way?
- (d) Let m be the number of calls per computer, from the beginning to the end. Show from the first law alone that $$s_{\infty} = e^{-m}$$, *whatever the rule for giving up is.*

<details class="check" markdown="1">
<summary>Solution</summary>

(a) di/ds = −1 + (1 − s)/(ks) = −(k + 1)/k + 1/(ks). So i = ((k + 1)/k)(1 − s) + (ln s)/k.

(b) (k + 1)(1 − s) = −ln s, so $$s = e^{-(k+1)(1-s)}$$. For k = 1 it is 0.203, for k = 2 it is 0.0595. Both sentences are right.

(c) It is the equation of Step 7 with R₀ = k + 1.

(d) Each active computer makes one call per unit of time, so m is the integral of i over the whole time. And s′/s = −i. Integrate: ln s goes from 0 to $$\ln s_{\infty}$$, and this is −m.

</details>

Part (d) is the most beautiful line of the paper. *Whoever pays for m calls per computer leaves out e to the minus m of them, no matter how clever the rule for giving up is.* A better rule can only be quicker. This holds as long as each call goes to somebody drawn by lot, for only then is the share of useful calls equal to s. (The authors show it by chance, as in Problem 12. And they find a way around it: if the computers *ask* for news instead of telling it, far fewer are left out.)

**What came out.** They let 1,000 computers play it. Here are two of their tables. In the first a computer counts its useless calls and gives up at k. In the second it throws a coin after *each* call and gives up with the chance 1/k.

| k | left out, counter | calls | left out, coin | calls |
| --- | --- | --- | --- | --- |
| 1 | 0.18 | 1.7 | 0.96 | 0.04 |
| 2 | 0.037 | 3.3 | 0.20 | 1.6 |
| 3 | 0.011 | 4.5 | 0.060 | 2.8 |
| 4 | 0.0036 | 5.6 | 0.021 | 3.9 |
| 5 | 0.0012 | 6.7 | 0.008 | 4.9 |

{% include figure.html name="nl-gossip" caption="All ten rows of the two tables. Calls per computer to the right, the share left out upwards, on a logarithmic scale. The line is e to the minus m." %}

The coin is an ordinary disease: a computer makes k calls on average and then stops, so R₀ = k. For k = 2 the formula of Step 7 says 0.203, for k = 3 it is 0.0595 and for k = 4 it is 0.0198. And k = 1 is *exactly the threshold*. There is no wave, and 96 per cent never hear of it.

One method of the paper, the comparing of whole books with a cleverly chosen partner, was built into the address book at Xerox. Rumours of this kind run today in large databases that are spread over many machines. There one calls it *gossip*.

**Read closely.** Three things.

First, *a rule that is not written down.* If you program the counter as the text says ("… we lose interest only after k unnecessary contacts"), you get 0.048 for k = 2, and not 0.037. Try something: after each *useful* call the counter goes back to 0. Now the program gives 0.036, 0.010, 0.0037 and 0.0013, and the calls fit as well: 3.30, 4.54, 5.64, 6.68. So this is very probably what they did. (It is no proof. Another unwritten rule could give the same numbers.) In the paper it stands only in the small print under Table 3, and there it is about another method. *When a table does not come out, look for a rule that the authors thought too obvious to write down.*

Second, they say what they cannot prove. $$s = e^{-m}$$ needs m to be nearly the same in each run. This is "… a fact that we have observed empirically, but have not proven". Sentences like this one make a paper trustworthy.

Third, there is a price. Some computers never hear the news, and *nobody knows which.* So the authors do not rely on the rumour alone. From time to time each computer still compares its whole book with another one. The quick method does most of the work, and a slow and safe one sweeps up the rest.

**Four things for a reader.**

1. If a paper says "by analogy with", write down both laws one above the other, and look for the term that is different.
2. Look for a relation that does not contain the details, such as $$s = e^{-m}$$. It tells you what no cleverness can improve.
3. Check a table against the formula of the same paper. Here it fits in all ten rows.
4. If you cannot reproduce a table, do not think at once that you are wrong, or that they are. Change one unwritten rule at a time.

## In code

Optional. Nothing later depends on it.

The program lets a rumour run through 1,000 sites, sixty times for each k, and compares with the tables of the paper.

```python
import math
import random


def final(R):
    """The share that never hears of it: walk to s = e^(-R(1 - s))."""
    if R <= 1:
        return 1.0
    s = 0.0
    for _ in range(2000):
        s = math.exp(-R * (1 - s))
    return s


def spread(n, k, rule, rng):
    """One rumour among n sites. Returns (share left out, calls per site)."""
    knows = {0}
    active = {0: 0}
    calls = 0
    while active:
        before = set(knows)
        for site in list(active):
            other = rng.randrange(n - 1)
            other += other >= site
            calls += 1
            wasted = other in before
            if other not in knows:
                knows.add(other)
                active[other] = 0
            if rule == "coin":
                tired = rng.random() < 1 / k
            else:
                if wasted:
                    active[site] += 1
                elif rule == "reset":
                    active[site] = 0
                tired = active[site] >= k
            if tired:
                del active[site]
    return 1 - len(knows) / n, calls / n


def average(k, rule, runs=60, n=1000):
    rng = random.Random(1987 + k)
    pairs = [spread(n, k, rule, rng) for _ in range(runs)]
    return [sum(p[j] for p in pairs) / runs for j in (0, 1)]


COUNTER = [(0.18, 1.7), (0.037, 3.3), (0.011, 4.5), (0.0036, 5.6),
           (0.0012, 6.7)]
COIN = [(0.96, 0.04), (0.20, 1.6), (0.060, 2.8), (0.021, 3.9), (0.008, 4.9)]

if __name__ == "__main__":
    print("Table 1    paper            counter          counter, reset")
    print(" k     left  calls      left  calls      left  calls")
    for k, paper in enumerate(COUNTER, 1):
        rows = [paper, average(k, "count"), average(k, "reset")]
        print(f"{k:2} ", "    ".join(f"{s:7.4f} {m:5.2f}" for s, m in rows))
    print("Table 2    paper            ours          epidemic, R0 = k")
    for k, paper in enumerate(COIN, 1):
        rows = [paper, average(k, "coin")]
        print(f"{k:2} ", "    ".join(f"{s:7.4f} {m:5.2f}" for s, m in rows),
              f"   {final(k):7.4f}")
```

It prints:

```text
Table 1    paper            counter          counter, reset
 k     left  calls      left  calls      left  calls
 1   0.1800  1.70     0.1747  1.75     0.1747  1.75
 2   0.0370  3.30     0.0485  3.03     0.0362  3.30
 3   0.0110  4.50     0.0159  4.15     0.0099  4.54
 4   0.0036  5.60     0.0059  5.20     0.0037  5.64
 5   0.0012  6.70     0.0019  6.22     0.0013  6.68
Table 2    paper            ours          epidemic, R0 = k
 1   0.9600  0.04     0.9586  0.04     1.0000
 2   0.2000  1.60     0.2056  1.59     0.2032
 3   0.0600  2.80     0.0614  2.80     0.0595
 4   0.0210  3.90     0.0203  3.92     0.0198
 5   0.0080  4.90     0.0071  4.97     0.0070
```

The middle columns of Table 1 are the rule as it is written, the right ones the rule with the reset. In Table 2 the last column does not come from a simulation at all. It is the formula of Step 7.

**Your turn.** Check Step 4. Let the law of fish and sharks run from three different starts exactly once round, and take the averages.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def sea(x, y):
    return x * (0.6 - 0.12 * y), y * (0.02 * x - 0.7)


def one_round(y0, h=0.001):
    """Start at (35, y0) above the rest point; go once round."""
    x, y, t, sum_x, sum_y, top = 35.0, y0, 0.0, 0.0, 0.0, 0.0
    half = False
    while t < 100:
        a, b = sea(x, y)
        c, d = sea(x + h * a / 2, y + h * b / 2)
        new_x, new_y = x + h * c, y + h * d
        sum_x += h * (x + new_x) / 2
        sum_y += h * (y + new_y) / 2
        t += h
        half = half or (new_x > 35 and new_y < 5)
        back = half and x > 35 >= new_x
        x, y, top = new_x, new_y, max(top, new_x)
        if back:
            break
    return t, sum_x / t, sum_y / t, top


for y0 in (5.5, 8, 15):
    t, mean_x, mean_y, top = one_round(y0)
    print(f"sharks from {y0:4}: {t:5.2f} years, fish up to {top:4.1f},"
          f" means {mean_x:.2f}, {mean_y:.3f}")
```

It prints:

```text
sharks from  5.5:  9.70 years, fish up to 38.2, means 35.00, 5.000
sharks from    8:  9.89 years, fish up to 54.2, means 35.00, 5.000
sharks from   15: 11.09 years, fish up to 98.1, means 35.00, 5.001
```

The loops are of very different size, and the time for a round is not the same. The averages are. *That is what it means to know something about a motion that one cannot solve.*

</details>
