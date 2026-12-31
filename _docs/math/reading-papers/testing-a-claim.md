---
title: "Testing a Claim"
description: "A flyer says that the new street lamps of a town save 14 million kilowatt hours a year. It is printed in large figures, and it sounds good. It is also impossible, and you can show that in three minutes with the numbers on the same flyer. This lesson is about such tests. You make a big number small by asking for one lamp, one person, one day. You look for a ceiling that nothing can break. You check whether the numbers of one page fit together, and you learn which of them say nothing because they were calculated from each other. Then you learn how much a passed test is worth, and what to do before you accuse anybody. In the paper a famous estimate for the energy of a computer program turns out to be about nineteen times too high, and you find the reason in the paper itself, with numbers that everybody could have compared."
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/reading-papers/filling-the-gaps/
  - /math/algebra-refresher/units-estimates-and-checks/
  - /math/probability-and-statistics/conditional-probability-and-bayes-rule/
next:
  - /math/reading-papers/a-derivation-together/
---

## The problem

Levke finds a flyer in the letterbox. The town hall has printed it, on good paper.

> **8,000 new lamps for our town!**
>
> All our street lamps now have LEDs. Where 110 watts used to burn, 40 are enough. A lamp of ours burns for about 4,000 hours a year.
>
> This saves **14 million kilowatt hours a year**, as much electricity as **4,000 households** use.
>
> The town pays **340,000 euros** less every year.
>
> The new lamps last for 25,000 hours.

Fourteen million is a big number. Is it a big number *for this*? Levke has no idea, and neither has anybody else in the house. "They will have calculated it," says a neighbour. "It is on the town's own paper. And they even checked it against the households."

- Can the 14 million be right? Levke has no electricity bill of the town, no measuring device and no friend in the town hall. There is only the flyer.
- If it is wrong, are the euros wrong as well? And the households?
- And what does one do then? Write a furious letter?

You are in this position every day, and in front of every paper. There is a claim with a number in it, and the person who made it knows more than you do. You cannot repeat the measurement. **But a number is not alone. It has to live with all the other numbers, and that can be tested at a kitchen table.** In [lesson 1.11](/math/algebra-refresher/units-estimates-and-checks/) you learned to check your own results. Now we turn the same eye on the results of others, and we add some tests that are sharper than a rough look.

## Building the idea

### Step 1: Say it as one sentence with a number

Before you test a claim you must know what it says. Write it down as a single sentence that contains four things: *how much, of what, in which time, compared with what.*

*The new lamps together use 14 million kilowatt hours less in each year than the old lamps did.*

That sounds like a school exercise, but it does work. "Our town is becoming greener" cannot be tested. "Saves up to 14 million" cannot be tested either, for "up to" allows everything below. And "saves 14 million", without a year, is a different claim. Keep this in mind. It will be important.

If you cannot write the sentence, then you have found something already. *The claim has a hole*, and you can ask: 14 million in what time? Less than what?

### Step 2: Make it small

Nobody has a feeling for 14 million kilowatt hours. But everybody has a feeling for one lamp. So divide until something is left that you could hold in your hand.

$$\begin{aligned} \text{one lamp:}\quad & \frac{14{,}000{,}000}{8{,}000} = 1{,}750\text{ kWh} \\[4pt] \text{one hour:}\quad & \frac{1{,}750\text{ kWh}}{4{,}000\text{ h}} = 0.4375\text{ kW} \end{aligned}$$

So in every hour in which it burns, each lamp saves 0.4375 kilowatts, and that is about 440 watts. But the old lamp used 110. *A lamp cannot save more than it used.* That is the whole test. It took two divisions.

**A big number says nothing. Divided by the number of things, by the number of people or by the number of days it begins to speak.** Choose the division that ends at something you know from your own life. Here are some sizes that are worth carrying around. They fit on a small card, and they are good for years.

| thing | size |
| --- | --- |
| a person at rest gives off | 100 watts |
| a person eats, in a day | about 2.5 kWh |
| a kettle takes | 2,000 watts |
| a household in Europe, in a year | 3,000 to 4,000 kWh |
| an electric car, for 100 km | 20 kWh |
| a litre of petrol holds | 9 kWh |
| walking | 5 km an hour |
| a cubic metre of water weighs | 1,000 kg |
| a day has | 86,400 seconds |
| a year has | 8,760 hours |

### Step 3: Look for a ceiling

"440 watts is too much" was more than an estimate. It was a proof. Why? Because we compared it with something that *cannot* be passed. Such a thing is a **ceiling**: the most that it could possibly be, if everything went as well as one can imagine.

For the flyer the ceiling is easy to find. The best street lamp that one can imagine uses nothing at all. How much would the town save if it simply switched all lamps off?

$$\begin{aligned} & 8{,}000\cdot0.110\text{ kW}\cdot4{,}000\text{ h} \\[4pt] &= 3{,}520{,}000\text{ kWh} \end{aligned}$$

Three and a half million. All the old lamps together have never used more, so nobody can save more. The flyer claims four times as much.

{% include figure.html name="tc-flyer" caption="Three amounts of electricity in a year. The flyer says that the town saves four times as much as the old lamps ever used. The true saving, from the numbers on the same flyer, is the shortest bar." %}

And what is it really? Each lamp now takes 40 watts in place of 110, so it saves 70.

$$\begin{aligned} & 8{,}000\cdot0.070\text{ kW}\cdot4{,}000\text{ h} \\[4pt] &= 2{,}240{,}000\text{ kWh} \end{aligned}$$

There is a great difference between a ceiling and an estimate. An estimate says: *that would surprise me.* It rests on what you believe to be usual, and you can be wrong about that. A ceiling says: *that cannot be.* So look for a ceiling first. There are not many kinds, and it is worth knowing them all:

- **The whole.** Nobody saves more than was used, and no part is larger than the thing it belongs to.
- **All of them.** Not more customers than people in the town, and not more than 100 per cent.
- **All the time.** Nothing runs for more than 24 hours a day or 8,760 hours a year.
- **All of the energy or mass.** What comes out must have gone in. That was the wind wheel of [lesson 20.3](/math/reading-papers/filling-the-gaps/).
- **All of the space.** Only so many fit in.

### Step 4: The numbers of one page must fit together

The flyer has more than one number. Each of them was printed because it sounded good by itself. *But they are all about the same lamps, so they have to fit.*

Take the euros. 340,000 euros for 14 million kilowatt hours, what would a kilowatt hour cost then?

$$\frac{340{,}000}{14{,}000{,}000} = 0.024\text{ euros}$$

Two and a half cents. Nobody in the town gets electricity at this price. With the 2.24 million that we have calculated, it is

$$\frac{340{,}000}{2{,}240{,}000} = 0.152\text{ euros}$$

Fifteen cents. That is what a town might well pay. So *the euros are on our side*. They do not fit the 14 million, and they do fit the 2.24 million.

This is the most powerful test for papers, too. A paper is full of numbers that belong together: a sum and its parts, a share and a count, a mean and a number of people, a speed and a time. In [lesson 20.2](/math/reading-papers/notation-you-have-never-seen/) you saw that $$t(38)$$ tells you how many people took part. If the text says something else, one of the two is wrong. **You do not need to know the truth in order to see that two numbers contradict each other.**

Some of these tests are so sharp that they look like magic. Seven people say how many bicycles they own, and the report says "2.35 bicycles on the average". That is impossible, whatever the seven have said. For the average is a whole number divided by 7, and $$\tfrac{16}{7} = 2.29$$ and $$\tfrac{17}{7} = 2.43$$. There is nothing in between.

{% include viz.html type="function-plot" family="grain" caption="Which averages can occur at all? On the left all hundred endings from .00 to .99, with those marked that a mean of n whole numbers can have. On the right the printed mean under a magnifying glass, with the marks at k/n and the room that rounding leaves." %}

*Try it:* begin with 7 people and move the mean from 2.29 to 2.43. Nothing in between is possible. Then leave the mean at 2.35 and let the number of people grow. For how many people does it become possible for the first time? What does the picture on the left look like for 90 people, and what does the test still tell you then?

### Step 5: Which numbers are children?

What about the households? 14 million divided by 4,000 is 3,500 kilowatt hours for each. That is a very ordinary household. So the number fits, and it fits perfectly. *Does it speak for the 14 million?*

It does not. Think of how the flyer was made. Somebody had the 14 million on a piece of paper. They wanted to make it easy to picture. So they looked up what a household uses, found 3,500, and divided. The 4,000 households *come from* the 14 million. If the 14 had been wrong by another factor, the households would be wrong by the same one, and the two would still fit.

Such a number is the **child of another number**. **A child always agrees with its parent, so its agreement is worth nothing.** The true number is 2,240,000 ÷ 3,500 = 640 households.

{% include figure.html name="tc-net" caption="The numbers of the flyer and how they hang together. A full line joins numbers that fit, a crossed line numbers that do not. The households were calculated from the 14 million. That is a broken arrow, and it cannot confirm anything." %}

The euros are different. The treasurer has a bill from the electricity company, and nobody needed the 14 million for that. They come from another source. That is why their word counts.

So ask of each number: *was it measured or counted for itself, or was it calculated from its neighbour?* Often you can see it from how well it fits. Two independent numbers fit roughly. A child fits to the last digit.

### Step 6: Where did the mistake come from?

You could stop here. The 14 million are wrong. But you will understand the matter much better, and you will be much surer, if you can say *how the wrong number came about.* So calculate by what factor it is wrong.

$$\frac{14{,}000{,}000}{2{,}240{,}000} = 6.25$$

Mistakes have favourite factors. Here they are:

| factor | what was mixed up |
| --- | --- |
| 2 | there and back, radius and diameter, each pair counted twice |
| 3.6 | km an hour and metres a second, kWh and megajoules |
| 7, 12, 52, 365 | per day, per week, per month, per year |
| 8 | bits and bytes |
| 10, 100, 1,000 | the decimal point, per cent, kilo and mega |
| 60 | minutes and hours |
| 1.6 and 2.2 | miles and kilometres, kilograms and pounds |
| a number of the page | per piece and for all, per year and for the whole life |

6.25 is not a famous factor. So try the last row. Which numbers on the flyer have we not used? "The new lamps last for 25,000 hours." And at 4,000 hours a year that is

$$\frac{25{,}000}{4{,}000} = 6.25\text{ years}$$

There it is. *A lamp saves 14 million kilowatt hours, together with its 7,999 sisters, over its whole life.* Somebody had calculated that, correctly. Somebody else shortened the sentence for the flyer and wrote "a year", because all the other numbers were for a year.

Now everything fits, and all numbers of the flyer are explained, the right ones and the wrong ones. When you reach this point you can be nearly sure. *Nearly*, because with enough factors one can explain anything. 6.25 is also 2.5 · 2.5, and it is 100 divided by 16. Two things speak for the lifetime: the factor is hit exactly, and there is a simple story of how it happened.

### Step 7: What may you say now?

A test has an outcome, and each outcome allows you to say something else. Most quarrels come from people who say one row too much.

| what happened | what you may say |
| --- | --- |
| a ceiling is broken | It cannot be so. |
| two numbers do not fit | At least one of them is wrong. |
| far from my estimate | I should like to see the source. |
| all tests passed | I have found nothing against it. |

In every row there is a silent addition: *if I have understood the claim correctly and if my assumptions are right.* The test does not test the claim alone. It tests the claim *together with everything that you took for granted*. In Example 3 this goes wrong.

Then comes the question that is most often forgotten. **Does it matter?** Take the claim that you have repaired and look at what people wanted to use it for. The new lamps need 40 watts in place of 110. They save 64 per cent, 2.24 million kilowatt hours and 340,000 euros a year. *The lamps are a good thing.* The number was wrong, and the matter is right. Whoever throws away the lamps together with the number has made a bigger mistake than the flyer.

So Levke does not write a furious letter. Levke writes four lines:

> *I am glad about the lamps. For the saving I get 8,000 × 70 watts × 4,000 hours = 2.24 million kilowatt hours a year, not 14. Over the 6.25 years of a lamp's life it would be 14 million. Can it be that this number was meant? Then it would be 640 households and not 4,000.*

This letter has four virtues. It says what is good. It shows the calculation, so that the other side can find Levke's mistake if there is one. It offers an explanation in which nobody is a liar. And it can be answered with "yes". Two days later the answer came, and it was exactly that word.

## Where the formula comes from

Three pieces of this lesson deserve a proper look: when two rounded numbers fit, which averages can occur, and what a passed test is worth.

**When do printed numbers fit?** A printed number is not a point. "8.9" stands for everything that is rounded to 8.9, and that is everything from 8.85 to 8.95. We call it the **rounding interval**, the room of the number. It reaches half a unit of the last printed place to each side.

Suppose somebody claims a · b = c, for positive numbers. The product is smallest when both factors are at the lower end of their room and largest when both are at the upper end. In between it takes every value. So:

> **The three numbers fit exactly if the room from (lowest a) · (lowest b) to (highest a) · (highest b) and the room of c have at least one point in common.**

How wide is the room of a product? Let a be uncertain by the share α and b by the share β. Then

$$\begin{aligned} a(1+\alpha)\cdot b(1+\beta) &= ab\,(1 + \alpha + \beta + \alpha\beta) \\[4pt] &\approx ab\,(1 + \alpha + \beta) \end{aligned}$$

for a hundredth of a hundredth can be left out. **The shares add up.** That is quick enough for the head. On the flyer the number of lamps may be off by 50, which is 0.6 per cent. The 70 watts may be off by one, that is 1.4 per cent. The hours may be off by 50, 1.3 per cent. Together 3.3 per cent, so the saving lies between 2.17 and 2.31 million. The 14 million, however generously rounded, begin at 13.5. *No rounding in the world makes a factor of six.*

**Which averages can occur?** Take n people, each of whom answers with a whole number. The sum S is a whole number, and the average is S/n. So all possible averages lie on a grid with the distance 1/n.

Now the average is printed with two decimals. The printed number m is possible exactly if there is a whole number S whose average is rounded to m. That is the first line, and multiplied by n it becomes the second:

$$\begin{aligned} \left\lvert \frac Sn - m\right\rvert &\le 0.005 \\[4pt] \lvert S - n\,m\rvert &\le \frac n{200} \end{aligned}$$

So the test is this: **multiply the mean by the number of people. The result must lie within n/200 of a whole number.** For 2.35 and 7 people: 7 · 2.35 = 16.45. The next whole number is 0.45 away, and only 0.035 is allowed. For 2.43: 7 · 2.43 = 17.01, only 0.01 away ✓.

{% include figure.html name="tc-grid" caption="Twenty people, whole numbers. The averages that can occur are 0.05 apart. A mean printed as 11.08 has a room that no mark reaches. The mean 11.80 sits exactly on a mark." %}

How sharp is the test? Between one whole number and the next there are n places on the grid, and with n below 100 they are more than 0.01 apart. So they give n different endings out of the hundred from .00 to .99. **An invented mean passes with the chance n/100.** With 20 people four out of five wrong means are caught. With 90 people it is only one in ten, and from 100 people on every ending is possible and the test sees nothing any more.

(If the third decimal is exactly a 5, as in 1/8 = 0.125, some people round up and some round down. Then allow both. With 8 people there are 12 endings for this reason, and not 8.)

This is the **GRIM test**. Nicholas Brown and James Heathers published it in 2017. The letters stand for "granularity-related inconsistency of means". They took 260 articles from well-known journals of psychology. The test could be used on 71 of them, and in 36 of these at least one mean was impossible. Then they asked the authors for the data of 21 articles, and nine sent them. In all nine there was at least one mistake in the report, and three needed extensive corrections. *All that was needed was a multiplication, and nobody had done it before the articles were printed.*

**What is a passed test worth?** Let d be the share of wrong claims among all claims of this kind, before you test anything. True claims always pass. A wrong claim passes by luck with the chance q. Now a claim has passed. How likely is it that it is wrong nevertheless?

Of all claims the share 1 − d is true and passes, and the share d · q is wrong and passes. So among those that pass, the share of wrong ones is

$$\frac{d\,q}{d\,q + (1-d)}$$

That is Bayes' rule of [lesson 14.2](/math/probability-and-statistics/conditional-probability-and-bayes-rule/). Put in some numbers. Let one mean in ten be wrong, d = 0.1.

| the test | q | wrong, after it has passed |
| --- | --- | --- |
| grid, 20 people | 0.2 | 2.2 per cent |
| grid, 90 people | 0.9 | 9.1 per cent |
| a child | 1 | 10 per cent |
| two tests, each 0.2 | 0.04 | 0.4 per cent |

{% include figure.html name="tc-worth" caption="A hundred means, ten of them wrong. The grid test with 20 people catches eight of the ten. Among the 92 that pass, two are still wrong." %}

The third row is Step 5 as a formula. A child passes the test whether its parent is right or wrong. So q = 1, and the doubt is afterwards exactly as large as before. The last row says why it pays to look for *several* tests. If they are independent of each other, their q's are multiplied. And in the whole table there is only one question: **would this test have noticed a mistake?** A test that nothing can fail is not a test.

If a test *fails*, there is no such formula. A true claim does not fail, so something is wrong with certainty: the claim, or something that you have assumed.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** I write the claim as one sentence: how much, of what, in which time, compared with what. Then I make it small, for one thing, one person, one hour. I ask what is the most that it could be. I let the numbers of the page test each other, with the room that rounding leaves, and I do not listen to children. If something does not fit, I look for the factor and for a story in which nobody lies. Then I say exactly as much as the test allows, I ask whether it matters at all, and I put my own calculation on the table, because the mistake may be mine.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Does music help?

Arvid teaches languages in evening classes and would like to know whether music helps when people learn words. In a paper Arvid finds this:

> Forty people learned a list of 30 words, twenty of them with music and twenty in silence. A day later each of them wrote down as many words as possible. With music people remembered M = 14.35 words (SD = 3.1), in silence M = 11.08 words (SD = 2.9). The difference is significant, $$t(38) = 2.69$$, p = .011. *With music people learned 22 per cent more.*

M is the mean, SD the standard deviation of the single people. You know the rest from [lesson 14.13](/math/probability-and-statistics/hypothesis-tests-and-p-values/): t is the difference of the two means, divided by its standard error, and for two groups of twenty this error is $$\sqrt{(s_1^2+s_2^2)/20}$$.

**Asked.** Can this paragraph be trusted, before Arvid buys a loudspeaker?

**Plan.** The claim is already one sentence with a number. There is no ceiling in danger: 14 of 30 words is possible. But the paragraph contains a dozen numbers about the same forty people. Let them test each other. First the means against the grid, then t, then the per cent.

**Work.** *The grid.* Words are counted, so each person gives a whole number. With twenty people the mean, multiplied by 20, must lie within 20/200 = 0.1 of a whole number.

$$\begin{aligned} 20\cdot14.35 &= 287 \quad\checkmark \\[4pt] 20\cdot11.08 &= 221.6 \quad\text{(not possible)} \end{aligned}$$

The second mean cannot be. Twenty people cannot have 221.6 words together. The averages next to it are 11.05 and 11.10.

*The value of t.* Does it at least fit the difference that is printed?

$$\begin{aligned} \text{standard error} &= \sqrt{\frac{3.1^2+2.9^2}{20}} = 0.949 \\[4pt] t &= \frac{14.35-11.08}{0.949} = 3.44 \end{aligned}$$

The paper says 2.69. Could that be rounding? The two standard deviations may be larger or smaller by 0.05. That moves the error between 0.933 and 0.965, and t between 3.39 and 3.50. *It is far away.* So we have two independent signs, and both of them point at the same number.

*The per cent.* 14.35/11.08 = 1.295. That would be 30 per cent more, and the text says 22.

Three tests have failed, and in all three of them the number 11.08 took part. The number 14.35 has passed its test. It looks as if *one* number were wrong. Can we find the right one? Turn both calculations round.

$$\begin{aligned} \text{from } t:\quad & 14.35 - 2.69\cdot0.949 = 11.80 \\[4pt] \text{from 22\%:}\quad & 14.35 \div 1.22 = 11.76 \end{aligned}$$

With the room that rounding leaves, the first one allows everything from 11.75 to 11.84 and the second one everything from 11.71 to 11.81. On the grid of twenty people there are only two marks that both of them allow, 11.75 and 11.80.

{% include figure.html name="tc-paper" caption="Where can the mean of the group in silence lie? The strip from t and the strip from the 22 per cent overlap, and two marks of the grid lie in both. The printed 11.08 is far to the left of all this." %}

And now look at the digits. 11.**80** and 11.**08**. *Somebody has swapped two keys.*

**Close.** With 11.80 everything fits: 236 words together, t = 2.69, p = .011, and 14.35/11.80 is 22 per cent more. The misprint is in one place only, and all the conclusions were calculated with the right number. So the claim of the paper stands exactly as before. Arvid can write in the margin: *11.08 must be 11.80, see t and the per cent.*

Now the other half. We have tested whether the *report* is in order. We have not tested whether the *experiment* was good. Who chose the groups? Did the twenty with music come in the morning and the others after work? And is a difference on one list, a day later, what Arvid wants in class? No arithmetic can answer that. **These tests find out whether somebody has written it down properly. They do not find out whether it is true.** But where the writing is careless in three places, one begins to wonder about the rest.

### Example 2: Your move. A hundred thousand or twenty-two thousand?

Ilka writes for a small newspaper. On Saturday people demonstrated for the hospital. "There were 100,000 of us," say the organisers. "There were 22,000," say the police. Ilka's editor says: "Write that opinions differ." But a number of people is not an opinion.

Ilka has a map and a photograph. The square is 160 metres long and 90 metres wide. The photograph was taken from the church tower at three o'clock, when the speeches began. In the middle of the picture Ilka marks a piece of 5 by 5 metres and counts 45 heads.

- (a) At a concert, right in front of the stage, four people stand on each square metre. They can hardly turn round. How many people can be on the square at the most? What do you know now about the 100,000?
- (b) Estimate the number at three o'clock from the photograph. In which direction is this estimate probably wrong?
- (c) Ilka calls the organisers. "We counted at the bridge," they say. "The march needed almost two hours to pass." The street on the bridge is 12 metres wide. Suppose that there were 1.5 people on each square metre and that they walked at 3 kilometres an hour. How many people pass in an hour? How long do 100,000 need?
- (d) So can both be right? How long would each person have stayed on the square on the average? Use Little's law from [lesson 10.12](/math/integral-calculus/averages-and-accumulated-quantities/): number inside = number that comes per hour, times the stay.
- (e) What does Ilka write? And which number is still untested?

Give it ten honest minutes before you open the parts.

<details class="check" markdown="1">
<summary>Part (a): the ceiling</summary>

The square has 160 · 90 = 14,400 square metres. With four people on each of them:

$$14{,}400\cdot4 = 57{,}600$$

**Answer:** Even if the whole square had been as tight as the front rows of a concert, there would have been fewer than 58,000. For 100,000 there would have to be seven on each square metre, everywhere. *At three o'clock there were not 100,000 people on this square.*

Is that a ceiling? Be strict: four is a very full place, but people can be pressed together more tightly. From about six on a square metre on they can no longer move by themselves, and it becomes a danger to life. So the 57,600 is an estimate, and a generous one. The real ceiling is a good deal higher, somewhere near the 100,000. But seven on *each* square metre, from wall to wall, would have been a disaster and not a meeting, and the photograph shows nothing of the kind.

</details>

<details class="check" markdown="1">
<summary>Part (b): the estimate</summary>

45 heads on 25 square metres are 1.8 per square metre. If it is like this everywhere, 14,400 · 1.8 ≈ 26,000.

{% include figure.html name="tc-square" caption="Two pieces of the square, each 5 by 5 metres, seen from above. In the first one stand 45 people, as in the photograph. In the second one stand 100, four on each square metre." %}

Ilka chose the piece *in the middle of the picture*. In the middle people stand closer together than at the edges, and somewhere there is a stage. So the true number is probably smaller.

**Answer:** About 26,000, probably rather fewer. The 22,000 of the police fit. To do better, one would count five or six pieces, some at the edge, and *choose them before looking at the heads.*

</details>

<details class="check" markdown="1">
<summary>Part (c): at the bridge</summary>

In one hour 3,000 metres of march pass, 12 metres wide, with 1.5 people on each square metre.

$$3{,}000\cdot12\cdot1.5 = 54{,}000 \text{ people an hour}$$

That is 15 people a second. For 100,000 it takes 100,000/54,000 = 1.85 hours, or one hour and 51 minutes.

**Answer:** 54,000 an hour. "Almost two hours" fits the 100,000 very well.

</details>

<details class="check" markdown="1">
<summary>Part (d): both of them</summary>

54,000 people an hour come over the bridge to the square, and about 22,000 are there at one time. By Little's law

$$\begin{aligned} 22{,}000 &= 54{,}000\cdot W \\[4pt] W &= 0.41 \text{ h} \approx 24\text{ minutes} \end{aligned}$$

So the two numbers fit together if people stayed for about 24 minutes on the average and then went home. *Is that plausible?* It is, for a march that ends on the square. For a meeting with two hours of speeches it is not.

But look at what was put in. Little's law speaks of *averages*, over a time in which the square does not go on filling up. The 22,000 belong to a single moment, and it is the moment when the speeches *began*. So there is a second way: 24 minutes after the first people arrive, 22,000 are there even if nobody has left, and the rest of the march is still in the streets. Later not all of them can have been there at once, for that (a) is in the way. A second photograph, an hour later, would show which of the two it was.

**Answer:** Yes, if most people left soon, or if many were still on their way at three. One number counts people *who came*, the other one people *who were there at three*. These are two different quantities.

</details>

<details class="check" markdown="1">
<summary>Part (e): the sentence for the newspaper</summary>

**Answer:** For example: *"At three o'clock about 22,000 people stood on the square. The organisers count everybody who crossed the bridge in the course of the afternoon, and they arrive at 100,000."* That is not "opinions differ". It tells the reader what each number means.

Untested are the 1.5 people per square metre and the 3 kilometres an hour. Ilka has only taken them as an example. With one person per square metre and 2.5 kilometres an hour it would be 30,000 an hour and not much more than 55,000 in all. *The organisers' number stands or falls with a photograph of the bridge.* So Ilka asks for one.

</details>

**Close.** The two numbers looked like a quarrel about the truth, and in the middle of it stood a quarrel about a *word*: "there were". Whenever two careful people give numbers that differ by a factor of five, ask first whether they count the same thing. Amount and flow are the most frequent pair: people on the square and people over the bridge, patients in the hospital and patients in a year, water in the lake and water in the river. The ceiling of (a) helped twice. It showed that something could not be meant in the way it sounded, and so it led to the question that solved everything.

### Example 3: Off the usual path. "They have invented their data!"

Birte has read about the grid test and is delighted. One evening it hits. In a paper about sleep there stands: *"Twenty-five people took part. Their mean age was 22.17 years."* Birte multiplies: 25 · 22.17 = 554.25. Allowed is a distance of 25/200 = 0.125 from a whole number, and it is 0.25. Impossible!

**The wrong turn.** Birte writes on a public page: "The mean age in this paper cannot exist. Ages are whole numbers. 554 years give 22.16 and 555 give 22.20. *These data have been invented.*" By midnight two hundred people have shared it.

**What went wrong.** The multiplication is right. Everything else is not. The test does not say "the data are invented". It says: *these four things cannot all be true at once.*

- The mean is 22.17.
- There are 25 values in it.
- Each value is a whole number.
- It is an ordinary mean, rounded in the ordinary way.

Birte has attacked the first one and has not even seen the others. Look at the third one. *Is an age a whole number?* If somebody asks "How old are you?", yes. But in a sleep laboratory they ask for the date of birth. Then the age is 22 years and 5 months, and the values are twelfths of a year. The grid for 25 people then has the distance 1/300, and

$$22.17\cdot300 = 6{,}651$$

is a whole number. The mean fits as well as it possibly could.

Now the second one. Perhaps one person did not want to tell their age. Then the mean is over 24 people: 24 · 22.17 = 532.08, only 0.08 from a whole number, and 0.12 is allowed ✓. *A single empty box on a questionnaire is enough.*

{% include figure.html name="tc-ages" caption="The printed mean 22.17 with its room, and three grids. Whole years with 25 people have no mark in it. Whole years with 24 people have one, and months with 25 people have several." %}

**How to notice.** Three signs, and each of them was there beforehand.

- *The sentence contains a word that the test does not contain.* The test says "impossible". Birte says "invented". Between the two lies the whole question of how it came about, and Birte has not looked at that for one second.
- *It feels wonderful.* Whoever is pleased about a mistake of somebody else has stopped looking for the harmless explanation. That is the moment to look for it.
- *You cannot say what you have assumed.* Before you use a test, write down its conditions. For the grid there are three: whole numbers, this many of them, an ordinary mean. Next to each one belongs a line from the paper where it stands. For "whole numbers" there was none.

**The right way.** First make a list of harmless reasons and test each of them. Here that takes five minutes, and two of them fit. Then there is nothing left to report. If none of them had fitted, one would write to the authors, not about them: *"I do not get the mean age. With 25 people and whole years 22.17 does not seem possible. Did you count in months, or was a value missing?"* If somebody then sends the table, everybody has gained something. And if nobody ever answers and five other means do not fit either, one may say that in public, exactly like this and not one word more.

**Close.** Birte deleted the text the next morning and wrote an apology. It was shared by four people. **A failed test is a question, not a verdict.** It is sharp, and it is always aimed at the claim and at your assumptions together. Of the two, your assumptions are the ones that nobody has checked before you.

## What people get wrong

**1. Precise numbers seem to be true.** "13.7 per cent" sounds measured, "about an eighth" sounds guessed. But decimals show only that somebody has divided. The flyer's 4,000 households were exact to the last digit, and they were wrong by a factor of six. *How to notice:* ask how one could possibly know the last digit.

**2. Checking the calculation in place of the claim.** 14 million ÷ 3,500 = 4,000 is calculated correctly. So was the fuel in lesson 1.11. If you repeat the author's steps, you repeat the author's mistake. *How to notice:* your test uses the number that it is supposed to test.

**3. Taking an estimate for a ceiling.** "Nobody can carry 80 kilograms up a mountain" is not a ceiling. It is a lack of imagination, for some people do that every day. A ceiling needs a reason that does not depend on what is usual. *How to notice:* try to finish the sentence "It cannot be more, because …". If "because I have never heard of it" comes next, it is an estimate.

**4. Comparing things of different kinds.** Per year and for the whole life, people who came and people who were there, watts and watt hours. The numbers may both be right, and still no comparison is possible. *How to notice:* write the full unit next to each number, with "a year" and "per person". Units that differ cannot be compared, however similar they sound.

**5. "It passed the test, so it is true."** It has passed *this* test. Perhaps a wrong number would have passed it as well. *How to notice:* change the claim to something false, for example to double the size, and test again. If it passes once more, your test cannot see a mistake of this size. Then try ten times the size. If even that passes, the test is worth nothing.

**6. Testing only what one does not like.** Everybody calculates when a number is annoying. A number that pleases us is passed on. In this way one collects wrong numbers that all point in the same direction. *How to notice:* try to remember when you last tested a claim that you agreed with. If nothing comes to mind, begin today.

**7. Stopping at the mistake.** It is found, and the paper is put away. But a wrong number in a table can be a swapped digit that nothing depends on, and it can be the ground on which everything stands. *How to notice:* you can say what is wrong and cannot say what follows from it. Repair the number, go along the arrows of the map from [lesson 20.1](/math/reading-papers/anatomy-of-a-paper/), and look at what falls.

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more. Write your answer down before you open the solution.

### Warm-up

**1.** Torben is training for a first marathon. In a running magazine there is a table, and one row says: "42.195 km, finish in 3:30:00, that is 4:45 minutes for each kilometre, or 12.1 km an hour."

- (a) Four numbers stand in this row. How many of them can one choose freely? Which are children of the others?
- (b) One number is wrong. Which one, and what must it be?
- (c) For which finishing time would the wrong number be right? What has probably happened?
- (d) Is the mistake harmless for Torben?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Two. The distance and the time fix everything else: the time for one kilometre is time by distance, and the speed is distance by time. Both are children.

(b) 3:30:00 is 210 minutes, and 210/42.195 = 4.977 minutes. The .977 of a minute is 59 seconds, so it must be **4:59**. The speed is 42.195/3.5 = 12.06 km an hour, which gives 12.1 ✓. *Two children that contradict each other:* one of them was not calculated from these parents.

(c) 4:45 is 4.75 minutes. 42.195 · 4.75 = 200.4 minutes, which is 3 hours and 20 minutes. So somebody has probably taken the number from the row for 3:20.

(d) No. Torben would run each kilometre 14 seconds too fast, from the first one on. For a person who can just manage 3:30 this ends badly somewhere after kilometre 30.

**Check.** 4:59 · 42.195 = 4.983 · 42.195 = 210.3 minutes ✓.

**Answer:** (a) Two; the pace and the speed are children. (b) The 4:45 must be 4:59. (c) For 3:20. (d) No, it is 14 seconds too fast for each kilometre.

</details>

**2.** Four sentences from a local newspaper. Make each of them small, and say whether it can be true.

- (a) "The bakeries of our town (60,000 people) bake 45,000 tonnes of bread a year."
- (b) "The library of the town owns 250,000 books and lends 800,000 a year."
- (c) "A good cow gives 10,000 litres of milk a year."
- (d) "A single beech tree takes one tonne of carbon dioxide out of the air each year." (Of 44 kilograms of carbon dioxide 12 are carbon, and half of dry wood is carbon.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *For one person:* 45,000,000 kg ÷ 60,000 = 750 kg a year, and that is 2 kilograms a day, babies included. Not possible, unless the bakeries feed the whole region. With a tenth of it, 4,500 tonnes, each person eats 205 grams a day. So probably a decimal point has slipped.

(b) *For one book:* 800,000 ÷ 250,000 = 3.2 times a year. *For one person:* 13 a year, about one a month. Nothing speaks against either of them. (Most books stand still, and a few go out every two weeks.)

(c) *For one day:* 10,000 ÷ 365 = 27 litres. That is a lot, and it is right for a modern dairy cow.

(d) *What must remain of it?* The carbon stays in the wood. One tonne of carbon dioxide holds 12/44 = 0.27 tonnes of carbon, and that is 0.55 tonnes of dry wood. So the tree would become half a tonne heavier each year, and after a hundred years it would weigh 55 tonnes. A loaded lorry weighs 40. A beech of this age weighs a few tonnes, so the sentence is wrong by a factor of ten or more.

**Check.** (d) is a ceiling of the kind "all of the mass". What the tree has taken in for good must stand there and can be weighed. (The leaves fall each autumn, but they rot, and their carbon goes back into the air.)

**Answer:** (a) No, ten times too much. (b) and (c) can be true. (d) No, at least ten times too much.

</details>

**3.** Use the grid. In (a) and (b) each person has given a whole number.

- (a) 18 people: can the mean be 4.28? Can it be 4.35?
- (b) 40 people: 3.45? 3.46?
- (c) Per cents lie on a grid, too. "35 per cent of 8 patients", "17 per cent of 12", "45 per cent of 21": which of them are possible?
- (d) 5 people, mean 3.7, printed with one decimal only. How large is the allowed distance now?
- (e) 150 people, mean 4.28. What does the test say?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 18 · 4.28 = 77.04, and 18/200 = 0.09 is allowed ✓. 18 · 4.35 = 78.3 is 0.3 away. Not possible.

(b) 40 · 3.45 = 138 ✓. 40 · 3.46 = 138.4, and only 0.2 is allowed. Not possible.

(c) A share is k/n, and a per cent without decimals has the room of half a per cent. So n times the share must lie within n/200 of a whole number, exactly as before. 8 · 0.35 = 2.8, allowed 0.04: not possible (2 of 8 are 25 per cent, 3 of 8 are 37.5). 12 · 0.17 = 2.04, allowed 0.06 ✓ (2 of 12). 21 · 0.45 = 9.45, allowed 0.105: not possible (9 of 21 are 43 per cent, 10 are 48).

(d) The room is now 0.05 to each side, so n · 0.05 = 0.25 is allowed. 5 · 3.7 = 18.5 is 0.5 away. Not possible. The means of five people end in .0, .2, .4, .6 or .8.

(e) 150 · 4.28 = 642 ✓. But it would say yes to *any* mean, for 150/200 = 0.75 is allowed, and nothing is that far from a whole number. The test has no teeth here.

**Check.** (a) once more from the other side: 77/18 = 4.2778 → 4.28 ✓, 78/18 = 4.333, 79/18 = 4.389. There is no 4.35.

**Answer:** Possible are 4.28, 3.45 and 17 per cent. Not possible are 4.35, 3.46, 35 per cent, 45 per cent and 3.7. (e) Nothing.

</details>

**4.** Do the three numbers fit? Use the room that rounding leaves.

- (a) A carpet of 2.4 by 3.7 metres has 8.9 square metres.
- (b) At 88 km an hour one drives 320 km in 3.5 hours.
- (c) 98 of 1,940 people, that is 5.2 per cent.
- (d) A tile of 1.3 by 1.3 metres has 1.8 square metres. (A calculator says 1.69.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2.4 · 3.7 = 8.88, which is rounded to 8.9 ✓. If the middle fits, you need not look at the ends.

(b) The middle is 308. The room goes from 87.5 · 3.45 = 301.9 to 88.5 · 3.55 = 314.2. "320" may stand for everything from 315 to 325. They do not touch. It is close, but it does not fit. *Quick, with shares:* half of 1 in 88 is 0.6 per cent, 0.05 in 3.5 is 1.4 per cent, together 2.0 per cent of 308, and that is 6. So 302 to 314.

(c) People are counted, so 98 and 1,940 have no room. 98/1,940 = 5.05 per cent, printed as 5.1. Not 5.2.

(d) The room goes from 1.25² = 1.5625 to 1.35² = 1.8225. "1.8" means 1.75 to 1.85. The two overlap, between 1.75 and 1.82. **It fits.** A tile of 1.33 metres would do it: 1.33² = 1.77.

{% include figure.html name="tc-room" caption="The room of the product and the room of the printed number, for (b) and for (d). In (b) there is a gap between them. In (d) they overlap." %}

**Check.** In (d) the author had the exact length and calculated with it. Only the reader sees 1.3. *That is normal, and it is no mistake.*

**Answer:** (a) and (d) fit, (b) and (c) do not.

</details>

**5.** Each of these five formulas is wrong. Find the quickest test that shows it: the units, a special case, a ceiling, or swapping two things that must be equal in rank. Then give the right formula.

- (a) The time for one swing of a pendulum with the length L: $$2\pi\sqrt{g/L}$$, where g is measured in metres per second squared.
- (b) The chance of at least one six in n throws of a die: n/6.
- (c) The number of handshakes when n people all greet each other: $$\tfrac12n^2$$.
- (d) A job takes one person a hours and another person b hours. Together they need $$\dfrac{ab}{a-b}$$ hours.
- (e) Two groups with $$n_1$$ and $$n_2$$ people have the means $$m_1$$ and $$m_2$$. All together have the mean $$\tfrac12(m_1+m_2)$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *Units.* g/L is 1 by a second squared, and the root is 1 by a second. That is no time. Right: $$2\pi\sqrt{L/g}$$. (Without units: a longer pendulum swings more slowly, and the formula says faster.)

(b) *Ceiling.* For n = 7 the chance would be larger than 1. Right: $$1 - (5/6)^n$$.

(c) *Special case.* One person alone shakes no hand, and the formula says ½. Right: $$\tfrac12n(n-1)$$.

(d) *Swap.* It cannot matter whom I call a. Swapped, the formula changes its sign, and one of the two times is negative. For a = b it says that they never finish. Right: $$\dfrac{ab}{a+b}$$.

(e) *Special case.* Let the first group be empty, or let it have one person and the second one a thousand. Then the first mean cannot count as much as the second. Right: $$\dfrac{n_1m_1+n_2m_2}{n_1+n_2}$$. For equal groups the formula is right, and *that is why the mistake is so frequent.*

**Check.** Do the right formulas pass the same tests? (b) for n = 1: 1/6 ✓. (d) for a = b: a/2, half of the time ✓.

**Answer:** Units, ceiling, special case, swap, special case. No single test finds all five.

</details>

### In the wild

**6.** Jutta reads a press release about a language app. "Three million people use our app. Together they learn for two billion minutes a year. That is more than 3,800 years of learning, every year! Everybody learns for 11 minutes a day."

- (a) Test the 3,800 years. What does the result tell you?
- (b) Make the two billion small: for one person, for one day.
- (c) Where do the 11 minutes come from?
- (d) Suppose that the 11 minutes a day are right all the same, but only for people who really use the app. How many of the three million can that be?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Four big numbers, all in one breath. Somebody wants you to be amazed. Look for the ones that were measured. The others are children.

(a) A year has 525,600 minutes. $$2\cdot10^9/525{,}600 = 3{,}805$$ ✓. It fits, and it tells you *nothing*. It is the two billion once more, in another coat.

(b) $$2\cdot10^9 \div 3\cdot10^6 = 667$$ minutes for each person in a year. That is 1.8 minutes a day. Eleven minutes a day would be six times as much.

(c) 667 minutes are 11.1 **hours**. So everybody learns for 11 hours a *year*. Somebody has kept the number and lost both units.

(d) One who learns for 11 minutes a day has 4,015 minutes in a year. $$2\cdot10^9/4{,}015 = 498{,}000$$. That is one person in six. The other five would have installed the app and never opened it. *That is possible, too.* For an app one always has to ask what "use" means.

**Check.** 498,000 · 11 · 365 = 2.0 billion ✓.

**Answer:** (a) It fits, but it is a child. (b) 667 minutes a year, 1.8 a day. (c) 11 hours a year. (d) About 500,000, one in six.

</details>

**7.** Lasse wants to go hiking for a week and buys a power bank with "20,000 mAh". The shop says: "Charges your phone four times." The phone's battery has 5,000 mAh, and 20 : 5 = 4. But milliampere hours are not energy. Energy is charge times voltage: 1,000 mAh at 1 volt are 1 watt hour. The cells inside the power bank have 3.7 volts, the battery of the phone has 3.85.

- (a) How often can the power bank fill the empty phone at the most?
- (b) About a fifth is lost as heat on the way. How often really?
- (c) The shop says: "We have tested it! Four times, always from 20 to 100 per cent." Does this fit?
- (d) On the internet Lasse finds a power bank with "50,000 mAh, only 200 grams". The best cells of this kind that one can buy hold about 300 watt hours in a kilogram. What do you say?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two numbers with the same unit are divided, and that seems safe. But it is the unit of the wrong quantity. What moves from one battery into the other is energy.

(a) The power bank holds 20 · 3.7 = 74 watt hours, the phone 5 · 3.85 = 19.25. The ratio is **3.84**. That is a ceiling, for it assumes that nothing is lost. "Four times" is impossible for an empty phone.

(b) 0.8 · 74 = 59 watt hours arrive, and 59/19.25 = 3.1. About **three times**.

(c) Each time only 80 per cent of the battery is filled: 4 · 0.8 · 19.25 = 61.6 watt hours. That is 83 per cent of 74. A good power bank can do that. *So the shop has not lied. It has only not said what "charge" means.*

(d) 50 · 3.7 = 185 watt hours in 0.2 kilograms are 925 watt hours in a kilogram, three times the ceiling. And the box and the electronics weigh something as well. With 200 grams there can be at most 60 watt hours in it, about 16,000 mAh.

**Check.** The first one, for comparison: 74 watt hours at 300 in a kilogram need at least 250 grams of cells. Such a power bank weighs about 350 to 450 grams in the shop ✓.

**Answer:** (a) 3.8 times. (b) About three times. (c) Yes, that fits. (d) Impossible, the number is at least three times too high.

</details>

**8.** Pelle cleans the kitchen of a school. A salesperson offers a spray that "kills 99.9 per cent of all bacteria". On a cutting board after cooking there may be four million of them. On a warm and wet surface with something to eat they can double every 20 minutes.

- (a) How many are left after the spray?
- (b) How long does it take, at the fastest, until there are as many as before?
- (c) A dearer spray kills 99.99 per cent. How much time does it gain?
- (d) Hot water and a brush remove 90 per cent. When are the bacteria back? What helps much more than all of this, and why?
- (e) The claim of the salesperson is true. What is wrong with it?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A per cent close to 100. Do not look at what is gone. Look at what is *left*, and ask what it does next.

(a) One in a thousand: 4,000.

(b) It has to grow by the factor 1,000, and $$2^{10} = 1{,}024$$. Ten doublings are 200 minutes: **3 hours and 20 minutes.** In the evening everything is as before.

(c) Now it is the factor 10,000, and $$\log_2 10{,}000 = 13.3$$. That makes 266 minutes. Ten times as strong, and it gains **66 minutes**.

(d) The factor 10 takes $$\log_2 10 = 3.3$$ doublings, 66 minutes. Each further factor of ten gains the same 66 minutes, whatever it costs. *Drying the board helps much more.* Bacteria do not double on a dry surface. All the other measures change where the growth starts. This one stops the growth.

(e) It is true and it does not answer the question. Pelle wants to know whether the board is safe tomorrow morning. The claim says how it is in the next minute. **True but useless** is a comfortable way to mislead with a number, and no test of the number will find it. Only the question "And then?" does.

**Check.** 4,000 · 1,024 = 4.1 million ✓.

**Answer:** (a) 4,000. (b) 200 minutes. (c) 66 minutes. (d) After 66 minutes; drying, because then they do not double. (e) It answers another question.

</details>

**9.** In 480 before our era King Xerxes of Persia marched against Greece. Herodotus wrote down how many came with him, some fifty years later. In the seventh book of his *Histories* he does something that one does not expect there: he *calculates*.

- 1,207 warships with 200 men each, and 30 more soldiers on each of them
- 3,000 smaller ships, "assuming that there were eighty men, more or less," in each
- 1,700,000 soldiers on foot, 80,000 on horses, and 20,000 with camels and chariots, "assuming them"
- from Europe 120 more ships with 200 men each, and on land "I estimate that there were" 300,000
- servants and the crews of the supply ships: "I assume them to be equal in number with these, and neither at all more nor less"

(The quotations follow the English translation by G. C. Macaulay.)

- (a) Add it up. Herodotus arrives at 5,283,220.
- (b) Which of the numbers were counted, and which did Herodotus set? What do you think of the last three digits, 220?
- (c) Then he goes on: if everybody gets one choinix of wheat a day, that makes 110,340 medimnoi a day. A medimnos has 48 choinikes. Test it. Then do the division by hand, digit by digit, and find out where the 340 come from.
- (d) Now a ceiling, or nearly one. Let the soldiers on foot march four abreast, each row 1.5 metres behind the one before. How long is the column? If it moves 25 kilometres a day, how many days after the first row does the last one set out?
- (e) Herodotus himself is astonished. He does not wonder, he says, that some rivers ran dry, "but I wonder rather how the provisions were sufficient to feed so many myriads". What would you have said to him?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A long sum, exact to the last man. A sum cannot be better than its worst part.

(a) *At sea, from Asia:* 241,400 + 36,210 + 240,000 = 517,610. *On land, from Asia:* 1,800,000. Together 2,317,610. *From Europe:* 24,000 + 300,000. So there are 2,641,610 who fight, and twice as many altogether: **5,283,220** ✓. The addition is perfect.

(b) Counted were the ships, and in a way the soldiers on foot: ten thousand men were packed together, a wall was built around the place, and it was filled 170 times. *Set* by Herodotus are the 80 men, the 20,000, the 300,000 and the whole second half. The half with the servants is a child of the first half. It adds 2.6 million people and no information. And the 220 at the end come from 1,207 · 230, doubled. They look like precision, and they stand beside an assumption about 2.6 million people. **The exact sum of guesses is a guess.**

(c) 5,283,220/48 = 110,067. He says 110,340. By hand:

$$\begin{aligned} 110{,}000\cdot48 &= 5{,}280{,}000, &&\text{left: } 3{,}220 \\[4pt] 60\cdot48 &= 2{,}880, &&\text{left: } 340 \\[4pt] 7\cdot48 &= 336, &&\text{left: } 4 \end{aligned}$$

There are the 340. It is what was *left over* in the middle of the division. Somebody, Herodotus or a copyist, wrote it down as if it were the result. So a slip in a division has been standing there for perhaps 2,400 years, and anybody who multiplies back can see it: 110,340 · 48 = 5,296,320.

{% include figure.html name="tc-herodotus" caption="The sum of Herodotus in four blocks. The last block, half of everything, is by assumption exactly as large as the other three together." %}

(d) 1,700,000 ÷ 4 = 425,000 rows, and 425,000 · 1.5 m = 640 kilometres. At 25 kilometres a day the last row starts **25 days** after the first one. And that is without a single horse, cart or servant.

(e) That he has just found the test. A choinix of wheat weighs about 0.8 kilograms, so 5.3 million people need 4,200 tonnes a day, more than eight thousand ox carts, *every day*, and the oxen want to eat as well. The astonishment was right. It should have been turned against the number. Historians of today speak of one or two hundred thousand soldiers, and some of far fewer.

**Check.** 110,067 · 48 = 5,283,216, and 4 are left ✓.

**Answer:** (a) It is right. (b) Counted: ships and soldiers on foot. Half of the sum is an assumption. (c) 110,067; the 340 is a remainder. (d) 640 km, 25 days. (e) If the food cannot suffice, the number is wrong.

</details>

**10.** Gunda looks for an electric car. A leaflet says: "Battery 83 kWh. Charging power up to 150 kW. From 10 to 80 per cent in only 12 minutes!"

- (a) How much energy goes into the battery between 10 and 80 per cent? How long does this take at least, at 150 kW?
- (b) Is the 12 therefore impossible, or only unlikely? For which car would it be possible?
- (c) At home Gunda finds the same car on another page: "150 km of range in 12 minutes." The car uses 20 kWh for 100 km. Does this fit? What has happened in the leaflet?
- (d) While a battery fills up it takes less and less power. A test driver measured 35 minutes from 10 to 80 per cent. What was the average power?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Energy, power and time in one sentence. They belong together as energy = power · time, so two of them test the third.

(a) 0.7 · 83 = 58.1 kWh. At 150 kW this takes 58.1/150 = 0.387 hours, and that is **23 minutes**.

(b) *Impossible for this car*, for "up to 150 kW" is the leaflet's own ceiling. In 12 minutes, a fifth of an hour, it would need 5 · 58.1 = 290 kW. There are cars and chargers that can do this. So nothing in nature forbids it, only the other number in the same leaflet does.

{% include figure.html name="tc-power" caption="Energy is an area here: power times time. In 12 minutes at the highest power the battery gets 30 kWh. It would need 58." %}

(c) 150 kW for a fifth of an hour are 30 kWh, and with 20 kWh for 100 km they are enough for 150 km ✓. So this claim fits perfectly, at full power. The 12 minutes belong to *these* 30 kWh, from 10 to 46 per cent. In the leaflet the time of one claim stands next to the per cents of another one.

(d) 58.1 kWh in 35 minutes: 58.1 ÷ 0.583 = **100 kW**. So on the average it takes two thirds of the highest power. That is usual. "Up to" is a word for the best minute.

**Check.** 100 kW · 35/60 h = 58.3 kWh ✓.

**Answer:** (a) 58.1 kWh, at least 23 minutes. (b) Impossible for this car, possible for one with 290 kW. (c) Yes; two claims were mixed. (d) 100 kW.

</details>

### Stretch

**11.** The grid test as a piece of theory. A mean is printed with two decimals, and n is the number of people. (Leave out the numbers n for which a mean can end exactly in 5 at the third decimal.)

- (a) Show: for n below 100 exactly n of the hundred endings .00 to .99 can occur.
- (b) Somebody has invented two means for two groups of 28 people, without knowing the test. With what chance do both pass?
- (c) A questionnaire has three questions, each answered by a whole number from 1 to 7. For each person the mean of the three is taken, and then the mean over 28 people. On which grid does the result lie? How sharp is the test now?
- (d) Give a rule for means that are printed with one decimal, and one for means with three. What should a journal therefore ask of its authors?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The means between one whole number and the next are 0/n, 1/n, …, (n − 1)/n. There are n of them, and neighbours are 1/n apart, which is more than 0.01. *Two numbers that are more than 0.01 apart cannot be rounded to the same two decimals*, because the room of each ending is only 0.01 wide. So n different means give n different endings. (Even the last one, (n − 1)/n, lies below 0.99, so it is not rounded up to the next .00.) The other 100 − n endings remain empty.

(b) One passes with 28/100, both with $$0.28^2 = 0.078$$. In more than nine cases out of ten the invention is noticed.

(c) The sum over all answers is a whole number, and it is divided by 3 · 28 = 84. So the grid is that of 84 "people", and 84 of the hundred endings are possible. A wrong mean now passes in five cases out of six.

(d) With one decimal there are ten endings. The test bites only for n below 10. With three decimals there are a thousand, and it bites up to n = 1,000. *So a journal should ask for one decimal more.* It costs nothing, and it makes mistakes visible.

**Check.** (a) for n = 4: .00, .25, .50, .75 ✓, four endings. (c) with a number: the mean 4.30 cannot come from 28 whole numbers, for 28 · 4.30 = 120.4, and only 0.14 is allowed. With three questions it can: 84 · 4.30 = 361.2, and 0.42 is allowed ✓. The finer grid lets it through.

**Answer:** (b) 7.8 per cent. (c) Grid of 1/84, it finds only one mistake in six. (d) One decimal: n below 10. Three: n below 1,000.

</details>

**12.** Silas works for a fishing authority and gets a list with the lengths of 60 trout in millimetres. A helper has measured them on the boat. Silas counts the last digits.

| digit | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **fish** | 15 | 3 | 5 | 4 | 6 | 12 | 4 | 3 | 5 | 3 |

{% include figure.html name="tc-digits" caption="The last digits of 60 lengths. If the last digit says nothing about the fish, all bars should be about as high as the dashed line." %}

- (a) How often should the last digit be a 0 or a 5, if all digits are equally likely? How large is the standard deviation of this number?
- (b) How far away is the list? Is it chance?
- (c) Give a harmless explanation. Does the mistake matter for the mean length of the 60 fish?
- (d) A second helper sends a list of 60 lengths too, and *not one* of them ends in 0 or 5. How likely is this by chance? What do you think?
- (e) Silas tests 200 lists in this way and reports each list whose number lies more than two standard deviations from 12. What will happen?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Two digits out of ten: 60 · 0.2 = 12. For a count of independent cases the variance is n·p·(1 − p) = 9.6, so the standard deviation is **3.1**.

(b) There are 27. That is 15 too many, 4.8 standard deviations. By chance something like this happens in about one list out of a hundred thousand. *Something has produced these digits.*

(c) The helper read the ruler to the half centimetre when the fish was jumping. Nobody lies here. The error of such a reading is at most 2.5 mm, and all errors in between are equally likely. Its standard deviation is $$5/\sqrt{12} = 1.4$$ mm. For the mean of 60 fish it is 0.2 mm. **It does not matter at all**, as long as the helper rounds up as often as down. It would matter if somebody wanted to know how many trout are longer than a legal limit of, say, 250 mm.

(d) $$0.8^{60} = 1.5\cdot10^{-6}$$, a little more than one in a million. This is *more* suspicious than the first list. A person who measures has favourite digits. A person who *invents* numbers avoids the round ones, because they do not look like chance. But ask first. Perhaps the ruler has no marks at the fives.

(e) By chance alone three or four of a hundred honest lists lie that far away. (For the bell curve it would be five.) In 200 lists these are **about seven honest helpers**. A test that is used two hundred times needs a higher bar. That was the problem of [lesson 14.13](/math/probability-and-statistics/hypothesis-tests-and-p-values/) as well.

**Check.** The table: 15 + 3 + 5 + 4 + 6 + 12 + 4 + 3 + 5 + 3 = 60 ✓.

**Answer:** (a) 12 ± 3.1. (b) 4.8 standard deviations, no chance. (c) Rounding by eye; for the mean it is harmless. (d) 1.5 in a million, very suspicious. (e) About seven honest helpers get into trouble.

</details>

**13.** Aino teaches yoga and has 30 people fill in a card: "How well did you sleep?", from 1 (badly) to 7 (well). In a similar study Aino finds "n = 30, M = 2.1, SD = 2.9". The grid says nothing here: with one decimal and thirty people every mean passes. But something bothers Aino about the standard deviation.

- (a) A mean of 2.1 is close to the lower end. What must the answers be like if they are to be as widely spread as possible? Guess first.
- (b) Show for each answer x between 1 and 7: $$(7-x)(x-1) \ge 0$$. Take the mean over all people and conclude: the mean of the squared deviations is at most $$(7-M)(M-1)$$.
- (c) The standard deviation of a sample divides by n − 1 in place of n. How large can it be at the most for M = 2.1? What about the 2.9?
- (d) Another line says "n = 30, M = 6.2, SD = 1.9". Possible? What do the thirty answers roughly look like, and what would you want to ask these people?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) As widely as possible means: everybody at one of the ends, only 1 and 7. For a mean of 2.1 most people must say 1 and a few 7.

(b) For x between 1 and 7 both brackets are 0 or positive, so the product is as well. Multiply out: $$-x^2 + 8x - 7 \ge 0$$. This holds for each person, so it holds for the mean. Write $$\overline{x^2}$$ for the mean of the squares:

$$\begin{aligned} \overline{x^2} &\le 8M - 7 \\[4pt] \overline{x^2} - M^2 &\le 8M - 7 - M^2 \\[4pt] &= (7-M)(M-1) \end{aligned}$$

On the left stands the mean of the squared deviations ([lesson 14.5](/math/probability-and-statistics/variance-and-covariance/)). Equality holds exactly if each person gives 1 or 7. That was the guess of (a).

(c) (7 − 2.1)(2.1 − 1) = 4.9 · 1.1 = 5.39. With n − 1 it is 5.39 · 30/29 = 5.58, and the root is **2.36**. And with the room of the printed numbers? The mean may be as large as 2.15, and then it is 2.40. The 2.9 may be as small as 2.85. They do not touch. A standard deviation of 2.9 is not possible, whatever the people have answered.

{% include figure.html name="tc-spread" caption="The largest possible standard deviation for 30 answers from 1 to 7. The point at 2.1 lies above the curve and cannot occur. The point at 6.2 lies just below it." %}

(d) (0.8)(5.2) · 30/29 = 4.30, and the root is 2.07. So 1.9 is possible, but it is *nearly the largest possible value*. Then nearly everybody must stand at the ends. How many exactly? What is missing to the largest value is the mean of the products from (b), $$(7-x)(x-1)$$. The largest mean square is 0.8 · 5.2 = 4.16, and an SD of 1.9 means 1.9² · 29/30 = 3.49. So 0.67 is missing, for all thirty together about 20. An answer at an end adds 0, and any other one adds at least 5. So only about four people can have given a number from 2 to 6. For example 26 people with 7 and 4 people with 1 have exactly the mean 6.2 and the standard deviation 2.07. So most people slept wonderfully, and four or so slept terribly. **The mean 6.2 describes nobody.** One should ask these four people what happened.

**Check.** 26 · 7 + 4 · 1 = 186, and 186/30 = 6.2 ✓.

**Answer:** (c) At most 2.36, so 2.9 is impossible. (d) Possible, with nearly all answers at the two ends.

</details>

## In a paper

Emma Strubell, Ananya Ganesh and Andrew McCallum, "Energy and Policy Considerations for Deep Learning in NLP", *Proceedings of the 57th Annual Meeting of the Association for Computational Linguistics*, 2019, pages 3645 to 3650. And as the second voice: David Patterson, Joseph Gonzalez, Quoc Le, Chen Liang, Lluis-Miquel Munguia, Daniel Rothchild, David So, Maud Texier and Jeff Dean, "Carbon Emissions and Large Neural Network Training", 2021.

**The task.** How much electricity does it take to train a computer program that understands language? In 2019 hardly anybody asked. Strubell, Ganesh and McCallum measured it, calculated costs and carbon dioxide, and printed everything in a table so that others could check it. One of the lines became famous. It concerns the search for the best design of a program, in which a computer tries out thousands of designs. The result was 626,155 pounds of carbon dioxide, five times as much as a car causes in its whole life, with fuel. *"Training a single AI model can emit as much carbon as five cars in their lifetimes"* was the headline in a well-known magazine. Two years later the second paper says that this number is much too high.

Now to the question of this lesson. **Could a reader have noticed it in 2019, with nothing but the first paper?**

**The idea.** The method takes up five lines. Measure the power of the machine in watts, multiply it by the hours, and add what the building needs for cooling. In 2018 this was a factor of 1.58 on the average in the world. In the United States one kilowatt hour causes 0.954 pounds of carbon dioxide on the average. So with the power P in watts and t hours:

$$\begin{aligned} \text{energy in kWh} &= \frac{1.58\cdot t\cdot P}{1000} \\[4pt] \text{pounds of CO}_2 &= 0.954\cdot\text{energy} \end{aligned}$$

These are five lines from the paper's third table. (P100 and V100 are graphics cards, TPU is a chip made by Google. "Search" is the famous line.)

| program | machine | watts | hours |
| --- | --- | --- | --- |
| **base** | 8 P100 | 1,416 | 12 |
| **big** | 8 P100 | 1,515 | 84 |
| **BERT** | 64 V100 | 12,042 | 79 |
| **search** | 8 P100 | 1,515 | 274,120 |
| **search** | 1 TPU | | 32,623 |

| program | kWh | pounds | dollars, at most |
| --- | --- | --- | --- |
| **base** | 27 | 26 | 140 |
| **big** | 201 | 192 | 981 |
| **BERT** | 1,507 | 1,438 | 12,571 |
| **search** | 656,347 | 626,155 | 3,201,722 |
| **search, TPU** | not given | not given | 146,848 |

**Count along.** The line "base": 1.58 · 12 · 1,416/1000 = 26.8, printed 27 ✓. Then 0.954 · 26.8 = 25.6, printed 26 ✓. The table is calculated properly, so far.

**Work it.** Five steps. Do each one before you open it.

1. Test the famous line. Do the watts, the hours, the kilowatt hours, the pounds and the five cars fit together? (A car: 126,000 pounds.) What does your result say about whether the number is *true*?
2. The search tried out 979 million small steps of training. The paper says that 300,000 steps take 10 hours on one TPU, and 84 hours on 8 P100. Calculate the hours for both. One of the two printed numbers is slightly wrong. Which line of the table shows it?
3. The same work is done once in 32,633 hours on *one* chip and once in 274,120 hours on *eight* cards. How many hours of one P100 replace one hour of a TPU? For BERT the paper gives a pair like this as well: 64 V100 for 79.2 hours, or 16 TPU for 96 hours. How many hours of a V100 replace one hour of a TPU there? What do you conclude?
4. Read the two sentences again: "the Transformer **big** model … was trained for 3.5 days (84 hours; 300k steps)" and "their **base** model requires 10 hours to train for 300k steps on one TPUv2 core". What happened?
5. In the second paper the calculation is done anew. In the search a small design was used that costs 2.3 times less for each step, and it was fed with 8 times fewer examples at once. What remains of the 626,155 pounds, and of the five cars?

<details class="check" markdown="1">
<summary>Solution</summary>

**Step 1.** With the more exact 1,515.43 watts from the paper: 1.58 · 274,120 · 1.51543 = 656,347 kilowatt hours ✓, and times 0.954 it is 626,155 ✓. Divided by 126,000 that makes 4.97 cars ✓. *Everything fits, down to the last digit.* And that is exactly why it says nothing. All of these numbers are **children** of one number, the 274,120 hours. The hours decide everything, and none of these tests can see them.

**Step 2.** 979,000,000/300,000 = 3,263.3 trainings. On the TPU: 3,263.3 · 10 = **32,633** hours. Printed is 32,623. On the eight cards: 3,263.3 · 84 = 274,120 ✓. The costs show it. For a TPU the paper uses 4.50 dollars an hour as the upper price: 32,633 · 4.50 = 146,848.50 ✓. With 32,623 it would be 146,804. *So the authors calculated with the right number and typed the wrong one.* The second paper writes 32,633, too. This slip is harmless.

**Step 3.** 8 · 274,120 = 2,192,960 hours of a P100 against 32,633 hours of a TPU. That is **67** to 1. For BERT: 64 · 79.2 = 5,069 against 16 · 96 = 1,536, and that is **3.3** to 1.

{% include figure.html name="tc-hours" caption="How many hours of a graphics card replace one hour of the other chip? Two answers from the same table. They should be of about the same size." %}

A V100 is newer than a P100 and faster, by a factor of two or three. So one might expect something like 5 or 10 in the first case. (The second paper has measured it for the big program: 4.3.) It is 67. *One of the two hours is wrong by a factor of roughly ten.* This needs one piece of knowledge about computers, how the two cards compare, and one can look that up. And it needs somebody who asks: is this the same work?

**Step 4.** It is not the same work. The 84 hours belong to the **big** program, the 10 hours to the **base** program. So the 274,120 hours are calculated as if every one of the many designs had been tried at full size. The two words stand in the same paragraph of the paper, a few lines apart. (Did you stumble over "core"? For BERT the paper counts *chips*, and a chip of this kind has two cores. Taken at its word this would make the gap of Step 3 twice as wide. But it is a slip. The authors of the search write of "a single TPU V.2 chip", as one can read in the second paper.)

**Step 5.** 2.3 · 8 = 18.4. The second paper calculates with more digits and gets 33,544 pounds in place of 626,155, a factor of **18.7**. Divided by 126,000 it is 0.27: *a quarter of a car in place of five cars.* And the real search did not run on such cards but on the TPUs, in a building that needs much less for cooling. For that the second paper measured 208 watts for each chip and gets 7,096 pounds, 88 times less than the famous number.

**Answer:** The line fits perfectly, because everything in it comes from one number. The hours of the two machines betray that this number is too large, by a factor of roughly ten. With the small design of the search it becomes 18.7.

</details>

**What came out.** The second paper says about the first one that "despite considerable effort on their part" the estimate "ended up 18.7X too high for the average organization". It also says why. In the paper about the search the information about the small design "was scattered in several subsections". For the authors of the second paper this is the reason for a request: whoever trains a large program should measure the energy and print it, "rather than counting on others to estimate it retrospectively".

Now ask the question of Step 7. *Does it matter?* For the headline it matters a great deal. For the first paper much less. Its other lines stand. Its second large calculation, 239,942 hours of computing for the development of one single program, comes from the authors' own log, and the second paper says nothing against it. And its main demand was that authors should report how much computing they use. The paper with the correction asks for the same thing. *A paper can be wrong in its most famous number and right in what it wanted.*

**Read closely.** Three things.

*Who corrects whom?* Most authors of the second paper work at Google, and some of them had carried out the search themselves. They know the facts better than anybody else, and they have an interest in the result. Both are true at once. So do not ask "Can I trust these people?" Ask "What can I check without them?" You have just done it. That the number is too large, and by a factor of roughly ten, follows from the *first* paper, if one knows how fast the two cards are. The full 18.7 needs the 8 times fewer examples. They are not in the first paper, but they are in the paper about the search, which anybody can read. The remaining step from 18.7 to 88 rests on numbers that only Google has measured, the 208 watts and the cooling of its own building. It is plausible, but there you have to take their word.

*The correction has a slip as well.* In its appendix the second paper gives the time for the small design as 117,780 hours of a P100. But 979,000,000 steps at 12 hours for 100,000 steps are 117,480. Test it with the result: 117,480 · 0.2855296 pounds an hour = 33,544 ✓. With 117,780 it would be 33,630. *So here, too, the calculation used the right number and the print has a wrong one.* It means nothing at all, except that this happens to everybody. That includes the people who find the mistakes of others, and it will include you.

*The name of a formula.* The first paper calls the 1.58 · t · P/1000 "power". But watts times hours are energy, and so the line has to be read as kilowatt hours. Who takes the word seriously and looks for watts gets lost. The unit decides, not the name.

**Four things for a reader.**

- Fit is no proof. First find out which numbers are children of the same one, and then test the one that they all come from.
- Whenever the same work is described in two ways, compare them. Two machines, two years, two countries, two methods. Papers do this often and hardly ever do the comparison themselves.
- The word next to the number is a part of the number: *base*, *big*, *per year*, *peak*. Most large errors are not in the digits.
- A number that everybody quotes has not been tested by everybody. Mostly it was tested by nobody, because each one thought that somebody had.

## In code

Optional. Nothing later depends on it.

The program knows the room of a printed number. For this it must see the number *as it was printed*, as a piece of text. To a computer 2.40 and 2.4 are the same number, but the first one was printed with more care, and its room is ten times smaller. For large round numbers one writes "14e6": two digits are certain, and the unit is a million.

```python
"""Do printed numbers fit together, with the room that rounding leaves?"""
from decimal import Decimal
from math import ceil, floor


def room(printed):
    """The smallest and the largest number that would be printed so."""
    number = Decimal(printed)
    half = Decimal(1).scaleb(number.as_tuple().exponent) / 2
    return float(number - half), float(number + half)


def fits(result, *factors):
    """Can the product of the factors be rounded to the result?"""
    low = high = 1.0
    for factor in factors:
        smallest, largest = room(factor)
        low, high = low * smallest, high * largest
    smallest, largest = room(result)
    return low <= largest and smallest <= high


def possible_mean(printed, people, questions=1):
    """Can whole numbers from so many people have this mean?"""
    smallest, largest = room(printed)
    parts = people * questions
    return ceil(smallest * parts - 1e-9) <= floor(largest * parts + 1e-9)


CLAIMS = (
    ("flyer: lamps x kW x hours", "14e6", "8.0e3", "0.070", "4.0e3"),
    ("the same with 2.24 million", "2.24e6", "8.0e3", "0.070", "4.0e3"),
    ("households x kWh for each", "14e6", "4.0e3", "3.5e3"),
    ("carpet, 2.4 x 3.7 = 8.9", "8.9", "2.4", "3.7"),
    ("drive, 88 x 3.5 = 320", "32e1", "88", "3.5"),
    ("tile, 1.3 x 1.3 = 1.8", "1.8", "1.3", "1.3"),
)
MEANS = (("14.35", 20), ("11.08", 20), ("11.80", 20),
         ("22.17", 25), ("22.17", 24), ("4.28", 150))


def main():
    for name, result, *factors in CLAIMS:
        print(f"{name:<28}", "fits" if fits(result, *factors) else "NO")
    print()
    for printed, people in MEANS:
        answer = "possible" if possible_mean(printed, people) else "NO"
        print(f"mean {printed} of {people:>3} people        {answer}")


if __name__ == "__main__":
    main()
```

It prints:

```text
flyer: lamps x kW x hours    NO
the same with 2.24 million   fits
households x kWh for each    fits
carpet, 2.4 x 3.7 = 8.9      fits
drive, 88 x 3.5 = 320        NO
tile, 1.3 x 1.3 = 1.8        fits

mean 14.35 of  20 people        possible
mean 11.08 of  20 people        NO
mean 11.80 of  20 people        possible
mean 22.17 of  25 people        NO
mean 22.17 of  24 people        possible
mean 4.28 of 150 people        possible
```

The third line is the one to think about. The program says "fits" for the households. It cannot know that they are a child. *What the program tests is arithmetic. Which test is worth something you have to know yourself.*

**Your turn.** How much would the grid test notice? For 5, 10, 20, 50, 90 and 120 people count how many of the hundred means from 3.00 to 3.99 are possible. Then do the same for a questionnaire with three questions.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def possible_endings(people, questions=1):
    """How many of the means 3.00 to 3.99 can occur?"""
    means = (f"3.{ending:02d}" for ending in range(100))
    return sum(possible_mean(m, people, questions) for m in means)


print()
print("people   one question   three questions")
for people in (5, 10, 20, 50, 90, 120):
    print(f"{people:>6}{possible_endings(people):>11} %"
          f"{possible_endings(people, 3):>15} %")
```

It prints, below the lines from above:

```text

people   one question   three questions
     5          5 %             15 %
    10         10 %             30 %
    20         20 %             60 %
    50         50 %            100 %
    90         90 %            100 %
   120        100 %            100 %
```

Up to 90 people the number of possible endings is the number of people. From 100 on everything passes. With three questions the grid is three times as fine, and the test is blind from 34 people on. A larger study is better in every respect, *except that its mistakes are harder to see*.

</details>
