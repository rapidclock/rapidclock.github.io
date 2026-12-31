---
title: "Conditional Probability and Bayes' Rule"
description: "A runner tests positive for a banned substance. The test is right 99 times out of 100, so the runner is guilty with 99 per cent? No, more likely innocent. You learn to turn a question round, to multiply odds instead of fractions, and to ask of every second opinion whether it is one. A bunch of keys is found faster, a quiz master gives something away without wanting to, a treatment is better in every group and worse for all together, and a match of one in a million is not enough. In the paper the first mail filter that learns weighs every word of a letter, and four numbers of its table give away exactly which letters it lost."
level: Advanced
time: 4 h
math: true
prereqs:
  - /math/probability-and-statistics/outcomes-events-and-the-rules-of-probability/
  - /math/exponentials-and-logarithms/laws-of-logarithms/
next:
  - /math/probability-and-statistics/random-variables-and-their-distributions/
---

## The problem

After a big race 10,000 runners are tested for a banned substance. The federation knows from questionnaires without names that about 1 runner in 100 takes it. The test is good:

- of the runners who take the substance, it finds 90 out of 100
- of the clean runners, it accuses only 1 out of 100

One runner tests positive and says: "I have taken nothing."

The federation answers: "The test is wrong in only 1 of 100 clean cases. So you are guilty with a probability of 99 per cent." The newspapers write it, the sponsor leaves.

**How likely is it that this runner has taken the substance?**

Count it out. Among 10,000 runners there are about 100 who take it. The test finds 90 of them. There are 9,900 clean ones. One in a hundred of those is accused by mistake: 99 runners.

So 189 runners get the bad letter, and 90 of them deserve it.

$$\frac{90}{189} = 0.476$$

*More than half of the accused are innocent.* The test is not bad. The federation has done something else wrong. It has answered a question that nobody had asked. What was the question, and what is the way from the one to the other?

## Building the idea

### Step 1: News makes the list shorter

You throw a die and cover it with your hand. How likely is a six? One in six. Now somebody peeps under your hand and says: "It is an even number."

The outcomes 1, 3 and 5 are gone. Three are left, 2, 4 and 6, and nothing favours any of them. So the six has ⅓ now.

That is all there is to it. *News crosses out a part of the list. What is left becomes the new whole.*

One writes $$P(A\mid B)$$ and says "the probability of A, **given** B". It is called a **conditional probability**:

$$P(A\mid B) = \frac{P(A\text{ and }B)}{P(B)}$$

Below stands what is left of the list. Above stands the part of it in which A happens. (So P(B) must not be 0. If nothing is left, there is nothing of which A could have a share.) In the last lesson this was called "A after B". But time plays no role here. The die lay still when the news came. Only *your knowledge* has changed.

### Step 2: The two directions are two different questions

In the race there are two such numbers:

$$\begin{aligned} P(\text{positive}\mid\text{clean}) &= 0.01 \\[4pt] P(\text{clean}\mid\text{positive}) &= \tfrac{99}{189} = 0.524 \end{aligned}$$

The same two words, in a different order. The first number asks about all clean runners and says how many of them get a letter. The second one asks about all letters and says how many of them go to clean runners. *The laboratory can only measure the first. The runner needs the second.*

If this confuses you, take words that cannot be mixed up. Nearly every professional basketball player is tall. Is nearly every tall person a professional basketball player?

{% include figure.html name="by-crowd" caption="Each dot is one of 1,000 runners. Of 10 who take the substance 9 are found. Of 990 clean ones about 10 are accused. The crowd on the left is small, so its large share is as many people as the small share of the large crowd." %}

So how do you get from the one to the other? You need a third number, and the federation forgot it: how common the substance is at all. This number is called the **base rate**. Look what it does to the same positive letter:

| of 100 runners take it | of the accused are guilty |
| --- | --- |
| 0.1 | 8 per cent |
| 1 | 48 per cent |
| 10 | 91 per cent |
| 30 | 97 per cent |

*The same test, the same letter, and four different meanings.* A test result alone says nothing about guilt. It says how much you have to change what you believed before.

### Step 3: Bayes' rule

Now with letters. Let D mean "takes the substance" and + mean "tests positive". We want $$P(D\mid +)$$. By Step 1 this is a fraction.

*Above:* runners who take it and are positive. Along the tree that is $$P(D)\cdot P(+\mid D)$$.

*Below:* all who are positive. They come on two paths, and these exclude each other. So add them:

$$\begin{aligned} P(+) &= P(D)\,P(+\mid D) \\[4pt] &\quad + P(\text{not }D)\,P(+\mid\text{not }D) \end{aligned}$$

This is called the **law of total probability**: sort all cases by their cause, and add. Together:

$$P(D\mid +) = \frac{P(D)\,P(+\mid D)}{P(+)}$$

This is **Bayes' rule**, named after the English minister Thomas Bayes. His essay came out in 1763, two years after his death. With the numbers: 0.01 · 0.9 = 0.009 above, and 0.009 + 0.99 · 0.01 = 0.0189 below. The quotient is 0.476. ✓

Two words belong to it. What you believed before the news is the **prior**, here 0.01. What you believe afterwards is the **posterior**, here 0.476.

{% include figure.html name="by-tree" caption="Two paths lead to a positive test. Bayes' rule asks: of everything that arrives there, how much came along the upper path?" %}

### Step 4: Odds make it easy

There is a way to do this in your head. Do not say "1 per cent take it". Say: *1 takes it for 99 who do not.* This is called the **odds**, here 1 : 99.

How do the odds change if we look only at the positives? Of those who take it, 0.90 remain. Of those who do not, 0.01 remain. So multiply the left side by 0.90 and the right side by 0.01:

$$1\cdot0.90 : 99\cdot0.01 = 0.90 : 0.99 = 90 : 99$$

Done. And you see that only the *ratio* of the two numbers matters. It is 0.90/0.01 = 90:

$$\begin{aligned} &\text{odds afterwards} \\[4pt] &\quad = \text{odds before}\times\frac{P(\text{news}\mid D)}{P(\text{news}\mid\text{not }D)} \end{aligned}$$

The fraction is called the **likelihood ratio**. It says how many times better D explains the news than its opposite does. *It is the weight of the news.* A ratio of 90 is strong evidence. A ratio of 1 is no evidence at all, however impressive the news may sound. And a ratio below 1 speaks for the other side: a negative test has 0.10/0.99 = 0.101. It turns 1 : 99 into about 1 : 980.

From odds a : b back to a probability: a/(a + b). So 90 : 99 is 90/189.

*Strong evidence against small odds gives a draw.* That is the whole story of the runner.

{% include viz.html type="function-plot" family="news" %}

*Try it:* start with 1 per cent, 90 and 1, as in the race. Then lower the base rate to 0.1 per cent. How far does the arrow reach? Now improve the test. What helps more, finding 99 instead of 90 of the guilty, or accusing 0.5 instead of 1 of the clean? (Halving the false alarms doubles the weight of the news. Finding *all* of the guilty would raise it only by a ninth.)

### Step 5: A second opinion, and what is none

The federation tests again. The second test is positive as well. If it is a fresh piece of news, the same factor works once more:

$$90 : 99 \;\longrightarrow\; 90\cdot90 : 99 \;=\; 8100 : 99$$

That is 98.8 per cent. *Two pieces of evidence multiply.* Now the federation can be fairly sure.

But is it a fresh piece of news? Suppose the clean runners who test positive all share a reason. They took a food supplement that was dirty, or their body makes a similar substance by nature. Then the same reason is still there at the second test. A clean runner who was positive once will be positive again, almost for certain. So the second result has the ratio 0.90/1 or thereabouts, and the odds stay nearly where they were.

*Testing the same bottle twice only finds the mistakes of the laboratory. It does not find the mistakes of the idea.*

Now the word "independent" can be made exact. A and B are **independent** if the news of one does not change the other:

$$P(A\mid B) = P(A)$$

This is the same as $$P(A\text{ and }B) = P(A)\cdot P(B)$$, the product rule of the last lesson. In the second form you see that it is mutual: if A does not care about B, then B does not care about A.

Look at the two tests again. Are they independent? No, not even good ones. A runner who tests positive once is more likely to be positive the second time (0.434 instead of 0.019), *because* the first result makes guilt more likely. They are independent only *for a clean runner*, and only *for a guilty one*. This is called **conditional independence**, given the cause. For multiplying ratios it is exactly what you need. And exactly this is what the dirty supplement destroys.

## Where the formula comes from

**One product, written twice.** "A and B" is the same as "B and A". So take the tree in both orders:

$$P(B)\,P(A\mid B) = P(A)\,P(B\mid A)$$

Divide by P(B):

$$P(A\mid B) = \frac{P(A)\,P(B\mid A)}{P(B)}$$

That is Bayes' rule, and there is nothing more behind it. What makes it strong is that the right side often consists of things that one can measure, and the left side is what one wants to know.

**Total probability, for any number of causes.** Let $$H_1, H_2, \dots, H_n$$ be explanations of which exactly one is true. Then the event B splits into the pieces "$$H_i$$ and B". They exclude each other, and together they are B:

$$P(B) = \sum_{i=1}^n P(H_i)\,P(B\mid H_i)$$

So for each explanation:

$$P(H_i\mid B) = \frac{P(H_i)\,P(B\mid H_i)}{\sum_j P(H_j)\,P(B\mid H_j)}$$

*You never need to remember the lower line. It is the sum of all the upper ones.* So work like this: for every explanation write down prior times likelihood, add up the column, and divide.

**The odds.** Divide the rule for D by the rule for "not D". The P(+) below is the same in both, and it cancels:

$$\begin{aligned} &\frac{P(D\mid +)}{P(\text{not }D\mid +)} \\[6pt] &\quad = \frac{P(D)}{P(\text{not }D)}\cdot\frac{P(+\mid D)}{P(+\mid\text{not }D)} \end{aligned}$$

Nobody has to calculate P(+) any more. That is why it goes so fast.

**Many pieces of news.** For three events the tree has three steps (AB is short for "A and B"):

$$P(ABC) = P(A)\,P(B\mid A)\,P(C\mid AB)$$

and so on for more. This always holds. If the pieces of news are independent given D, and also given "not D", then the ratios simply multiply. Take logarithms, and they *add*:

$$\begin{aligned} \log(\text{odds afterwards}) &= \log(\text{odds before}) \\[4pt] &\quad + \sum\log(\text{ratios}) \end{aligned}$$

*Evidence is something that you can put on a scale, piece by piece.* In Bletchley Park, where the code of the German navy was broken, Alan Turing gave such weights a unit, the ban. You will use it in Problem 12.

**Independent is not "exclusive".** The two words are often mixed up, and they are nearly opposites. If A and B exclude each other, then the news "B has happened" makes A impossible. No news could say more about A. So two events that exclude each other, both with a positive probability, are *never* independent.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Imagine 10,000 cases and count. Or write the odds, "how many for how many", and multiply each side by the share that survives the news. Then test with the two extreme cases: if the news is equally common on both sides, nothing may change. If it never occurs on one side, that side must disappear.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Where are the keys?

**Asked.** You have lost your keys. You think: with 60 per cent they are in the car, with 30 per cent in the winter jacket, with 10 per cent at the office. You search the car. If the keys are there, you find them with a chance of 80 per cent, because there are many cracks. You find nothing.

- Where do you search next?
- The jacket has been searched too, and there you would have found them with 90 per cent. Nothing. And now?

**Plan.** Three explanations. For each of them write prior times likelihood of the news. The news is "searched and not found". Add up the column and divide.

**Work.** *After the car.* If the keys are in the car, you miss them with 0.2. If they are somewhere else, you find nothing in the car for certain, so 1.

| place | before | likelihood | product | after |
| --- | --- | --- | --- | --- |
| car | 0.60 | 0.2 | 0.12 | 0.23 |
| jacket | 0.30 | 1 | 0.30 | 0.58 |
| office | 0.10 | 1 | 0.10 | 0.19 |

The products add up to 0.52. Each one divided by 0.52 gives the last column. So go to the jacket.

*After the jacket.* The old last column is the new second one. But dividing can wait. Just go on with the products:

- car: 0.12 · 1 = 0.12
- jacket: 0.30 · 0.1 = 0.03
- office: 0.10 · 1 = 0.10

The sum is 0.25. So the car has 0.48, the jacket 0.12, the office 0.40.

**Close.** *Search the car a second time.* That sounds foolish, but the car was the best place at the start, and one search in five misses. (To be exact, two things count: how likely the keys are in a place, and how well you search there. The car offers 0.48 · 0.8 = 0.38. The office offers at most 0.40, and only if you overlook nothing. That is nearly a draw, so take the shorter way. In the first round it was clear: the jacket offered 0.58 · 0.9 = 0.52, and the car only 0.23 · 0.8 = 0.18.) Of course a second search should not repeat the first one. If the keys lie in a crack where you have already looked and cannot see them, then the second look has not the chance 0.8 but nearly 0. This way of searching is used for ships and aeroplanes at the bottom of the sea. There the map of the sea floor is filled with such numbers, and every day without a find moves the weight to other places. *Finding nothing is news as well.*

### Example 2: Your move. The coin with two heads

In a tin there are 10 coins. Nine are ordinary. One has a head on both sides. You take one without looking and throw it. Work with odds, "two heads : ordinary".

- (a) What are the odds before the first throw?
- (b) The coin shows heads. What are the odds now, and what is the probability?
- (c) It shows heads three times in a row. And after five times? After how many heads is it more likely than not that you hold the special coin?
- (d) In the sixth throw it shows tails. What are the odds now?
- (e) Somebody is *absolutely certain* that there is no such coin in the tin. How many heads convince this person?

<details class="check" markdown="1">
<summary>Part (a): before</summary>

One for nine: 1 : 9.

</details>

<details class="check" markdown="1">
<summary>Part (b): one head</summary>

The special coin shows heads with 1, the ordinary one with ½. The ratio is 2. So 2 : 9, and the probability is 2/11 = 0.18. It has risen from 0.10.

</details>

<details class="check" markdown="1">
<summary>Part (c): more heads</summary>

Each head doubles the left side. The throws are independent for each kind of coin.

- three heads: 8 : 9, probability 8/17 = 0.47
- five heads: 32 : 9, probability 32/41 = 0.78

After four heads it is 16 : 9. So from the fourth head on it is more likely than not.

</details>

<details class="check" markdown="1">
<summary>Part (d): one tail</summary>

With two heads a tail is impossible. The left side is multiplied by 0: 0 : 9. All the heads of before count for nothing. *A theory can collect evidence for years, and one single fact that it forbids will end it.*

</details>

<details class="check" markdown="1">
<summary>Part (e): the closed mind</summary>

Odds of 0 : 1 stay 0 : 1, whatever they are multiplied with. No number of heads will ever convince this person. *Whoever gives something the probability 0 has decided not to learn.* So leave a small rest for the things that you do not believe, if they are possible at all.

</details>

### Example 3: Off the usual path. The quiz master opens a box

**Asked.** In a show there are three boxes. In one of them there is a prize, and the two others are empty. You choose box 1. Now comes a rule that is the same every evening: the quiz master, who knows where the prize is, opens one of the two other boxes, always an empty one, and lets you change. (If both are empty, a coin decides which one.) Tonight it is box 3. You may now change to box 2. Should you?

**The wrong turn.** "The news is: the prize is not in box 3. Cross out box 3. Two boxes are left, and nothing favours either of them. So it is ½ for each, and changing brings nothing." This is exactly Step 1, and thousands of people wrote angry letters when a columnist said something else in 1990.

**What went wrong.** The news is *not* "box 3 is empty". The news is "the quiz master has opened box 3". The quiz master may open neither your box nor the one with the prize. So the choice of box 3 depends on where the prize is.

**How to notice.** Ask: how could it be that I hear just *this* news, under each of the explanations? If the answers differ, then crossing out is not enough.

**The right way.** Three explanations, and the likelihood of "opens box 3":

- *The prize is in box 1, your box.* Then the quiz master may open box 2 or box 3, and takes box 3 with ½.
- *The prize is in box 2.* Then only box 3 can be opened: 1.
- *The prize is in box 3.* Then it is never opened: 0.

The priors are all ⅓. So the products are as ½ : 1 : 0, and that is ⅓ for box 1 and ⅔ for box 2. *Change, and you double your chance.*

{% include figure.html name="by-quiz" caption="The three explanations and the likelihood of what you have seen. If the prize is in box 2, the quiz master had no choice." %}

**Close.** Now the same scene with another story. The quiz master stumbles, falls against a box by chance, and the lid of box 3 flies open. It is empty. Now the likelihoods are different. A stumble hits box 3 with the same chance in all three cases, but an *empty* box 3 is seen only if the prize is in 1 or 2. So 1 : 1 : 0, and it is ½ for each. You see the same open box, and it means something else. *What a piece of news is worth depends on how it came to you.*

## What people get wrong

**Turning the question round without noticing.** "Only 1 in 100 clean runners tests positive" is not "only 1 in 100 positive runners is clean". *How to notice:* ask of every percentage, *of whom?* What stands behind the word "of" is the condition.

**Forgetting the base rate.** *How to notice:* a sentence about guilt, illness or fraud in which only the quality of the test is mentioned cannot be complete.

**Counting one piece of evidence twice.** Three newspapers report it, but all three have copied from the same agency. *How to notice:* ask what the second witness would have said if the first one was wrong.

**Taking the fact for the news.** "Box 3 is empty" and "I was shown that box 3 is empty" have different likelihoods. *How to notice:* ask what else could have been shown to you, and who chose it.

**Reading "independent" as "exclusive".** *How to notice:* if one of them makes the other impossible, they depend on each other as strongly as anything can.

**Believing that evidence proves.** Strong evidence against small odds gives a draw. *How to notice:* write the odds as "how many for how many" and look at the smaller number.

**Thinking that "no result" is no news.** A search that finds nothing, a dog that does not bark, a letter that does not come: each has a likelihood. *How to notice:* ask how surprised you would be under each explanation.

**Adding up groups of different sizes and comparing the totals.** Problem 8 shows how a whole can say the opposite of all its parts. *How to notice:* ask who decided which case came into which group.

## Your turn

Thirteen problems. Work each one on paper before you open its solution. When you are unsure, imagine 1,000 cases.

### Warm-up

**1.** A company asked 200 employees how they come to work and whether they were late last week.

| | late | on time | together |
| --- | --- | --- | --- |
| bus | 18 | 42 | 60 |
| car | 21 | 79 | 100 |
| bicycle | 6 | 34 | 40 |
| together | 45 | 155 | 200 |

- (a) How likely is it that a person who comes by bus was late?
- (b) How likely is it that a person who was late comes by bus?
- (c) How likely is it that a random person comes by bus *and* was late?
- (d) Are "by car" and "late" independent in this table?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Of the 60 bus people 18: 0.30.

(b) Of the 45 late people 18: 0.40.

(c) Of all 200 people 18: 0.09.

(d) Of all people 45/200 = 0.225 were late, of the car people 21/100 = 0.21. That is close, but not equal. In the table they are not independent. (Whether such a small difference means anything in reality is another question. Lesson 14.13 is about it.)

**Check.** (c) must be the product along both trees: 0.30 · 0.30 = 0.09 and 0.40 · 0.225 = 0.09. ✓

**Answer:** (a) 0.30. (b) 0.40. (c) 0.09. (d) Not exactly.

</details>

**2.** Two dice are thrown, a blue one and a red one. How likely is it that both show a six

- (a) if you know nothing
- (b) if you know that the blue one shows a six
- (c) if you know that at least one shows a six
- (d) if you know that the sum is 10 or more

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1/36.

(b) Six pairs are left, (6, 1) to (6, 6). So 1/6.

(c) Eleven pairs are left. So 1/11.

(d) Left are (4, 6), (5, 5), (6, 4), (5, 6), (6, 5), (6, 6). So 1/6.

**Check.** (b) and (c) sound alike. But "at least one" leaves more pairs over, five more in which only the red one shows a six. So the chance must be smaller. ✓

**Answer:** (a) 1/36. (b) 1/6. (c) 1/11. (d) 1/6.

</details>

**3.** On 30 per cent of the days it rains. On a rainy day the bus is late with the chance 0.4, on a dry day with 0.1.

- (a) How likely is it that the bus is late on a random day?
- (b) The bus is late. You are still in bed. How likely is it that it rains?
- (c) The bus is on time. How likely is it that it rains?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Two paths: 0.3 · 0.4 + 0.7 · 0.1 = 0.12 + 0.07 = 0.19.

(b) Of these 0.19 the rainy path has 0.12: 0.12/0.19 = 0.632.

(c) On time: 0.3 · 0.6 = 0.18 with rain, 0.7 · 0.9 = 0.63 without. So 0.18/0.81 = 0.222.

**Check.** The mean of the two answers, weighted with how often the news comes, must be the prior: 0.19 · 0.632 + 0.81 · 0.222 = 0.12 + 0.18 = 0.30. ✓ *Before you hear the news, you cannot expect it to move you in one certain direction.*

**Answer:** (a) 0.19. (b) 0.632. (c) 0.222.

</details>

**4.** Practise with odds.

- (a) Write as odds: 0.2, 0.5, 0.75, 0.001.
- (b) Write as probabilities: 3 : 2, 1 : 9, 40 : 1.
- (c) The odds are 1 : 200. Now comes news with the ratio 50. What is the probability afterwards?
- (d) How large must a ratio be to turn 1 : 1,000 into at least 10 : 1?
- (e) News has the ratio 5, and a second, independent piece has the ratio 0.2. What remains?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1 : 4, 1 : 1, 3 : 1, 1 : 999.

(b) 3/5 = 0.6, 1/10 = 0.1, 40/41 = 0.976.

(c) 50 : 200 = 1 : 4, so 0.2.

(d) 10,000.

(e) 5 · 0.2 = 1. Nothing has changed.

**Check.** In (c): of 201,000 cases 1,000 are of the first kind. If 50 of 100 of these survive and 1 of 100 of the others, then 500 and 2,000 are left, and 500/2,500 = 0.2. ✓

**Answer:** (a) 1 : 4, 1 : 1, 3 : 1, 1 : 999. (b) 0.6, 0.1, 0.976. (c) 0.2. (d) 10,000. (e) The old odds.

</details>

**5.** True or false? Give a reason or a counterexample.

- (a) $$P(A\mid B)$$ and $$P(B\mid A)$$ are equal only if P(A) = P(B), or if both are 0.
- (b) If A and B are independent, then so are A and "not B".
- (c) If A and B exclude each other, they are independent.
- (d) $$P(A\mid B) + P(\text{not }A\mid B) = 1$$
- (e) $$P(A\mid B) + P(A\mid\text{not }B) = 1$$
- (f) $$P(A\mid B)$$ is never smaller than P(A and B).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. Both have P(A and B) above. If this is not 0, the fractions are equal only if the numbers below are equal.

(b) True. P(A and not B) = P(A) − P(A)P(B) = P(A)(1 − P(B)) = P(A)P(not B).

(c) False, if both can happen at all. Then P(A and B) = 0 is not P(A)P(B).

(d) True. Given B, the rest of the list is a whole list of its own.

(e) False. These are shares of two *different* groups. In Problem 3 it is 0.4 + 0.1 for a late bus with and without rain.

(f) True. You divide by P(B), and that is at most 1.

**Check.** (b) with two dice: A = "blue is even", B = "red is a six". P(A and not B) = 15/36 = ½ · ⅚. ✓

**Answer:** True: (a), (b), (d), (f). False: (c), (e).

</details>

### In the wild

**6.** A burglar has left a trace of blood. Its profile matches one person in a million. In a data bank the police find a person whose profile matches. There is nothing else against this person. The prosecutor says: "The chance of innocence is one in a million." About 5 million people could have done it.

- (a) What is right about the number, and what is wrong about the sentence?
- (b) How likely is it that the person did it?
- (c) A witness now says that the burglar limped. The accused limps, and so does one person in 200. What are the odds after that?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A number of the form P(news given innocent) is sold as P(innocent given news).

(a) One in a million is the chance that an *innocent person* matches. The sentence turns it round.

(b) Before: one burglar for 4,999,999 others. The ratio is 1/10⁻⁶ = 1,000,000. So the odds are 1,000,000 : 4,999,999, very nearly 1 : 5. The probability is 1/6. In plain words: besides the burglar, about five more people in the area match by chance.

(c) If the limp has nothing to do with the blood, the ratio is 1/(1/200) = 200. So 200 : 5, which is 40 : 1, and 0.976. *A weak piece of evidence can decide after a strong one has done its work.*

**Check.** Of the five others, how many limp? 5/200 = 0.025. One guilty for 0.025 innocents is 40 : 1. ✓

**Answer:** (a) It is the chance of a match for an innocent person. (b) 1/6. (c) 40 : 1.

</details>

**7.** Cameras in a large railway station compare every face with a list of 100 wanted persons. The maker promises: a wanted person is recognised in 80 per cent of the cases, and only 1 passer-by in 1,000 raises a false alarm. Every day 300,000 people walk through the station. Assume that 2 of them are on the list.

- (a) How many alarms are there per day, and how many of them are right?
- (b) An alarm goes off. How likely is it that it is a wanted person?
- (c) The maker improves the false alarms by a factor of 10. What now?
- (d) At the entrance of a small prison the same camera checks 50 visitors a day, and the warden suspects that 1 of them is on a list. How good is an alarm there?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A rare thing is searched for in a very large crowd. The base rate decides.

(a) Right ones: 2 · 0.8 = 1.6. False ones: 299,998/1,000 = 300. So about 302 alarms.

(b) 1.6/301.6 = 0.0053. One in 190.

(c) 1.6 against 30: 1.6/31.6 = 0.051. Still 19 of 20 alarms are false.

(d) 0.8 against 49/1,000 = 0.049: 0.8/0.849 = 0.94. *The same camera is useless in one place and excellent in another.* What has changed is only the crowd.

**Check.** With odds in (b): 2 : 299,998 times 800 is 1,600 : 299,998, about 1 : 187.5. ✓

**Answer:** (a) About 302, of which 1.6 are right. (b) 0.5 per cent. (c) 5 per cent. (d) 94 per cent.

</details>

**8.** A study of 1986 compared two ways of removing kidney stones, an open operation (A) and one through a small hole (B).

| | A | B |
| --- | --- | --- |
| small stones | 81 of 87 | 234 of 270 |
| large stones | 192 of 263 | 55 of 80 |

The numbers say how many patients were free of stones afterwards.

- (a) Which way is better for small stones? For large ones?
- (b) Add up. Which way is better for all patients together?
- (c) How can that be? Write the total rate of A as a sum over the two sizes.
- (d) A patient comes in and does not know the size of the stone yet. Which way would you recommend?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Groups of very different sizes were added up.

(a) Small: 93 per cent against 87. Large: 73 per cent against 69. A is better for both.

(b) A: 273 of 350, 78 per cent. B: 289 of 350, 83 per cent. *Now B is better.*

(c) By the law of total probability:

$$\begin{aligned} P(\text{free}\mid A) &= \tfrac{87}{350}\cdot0.931 + \tfrac{263}{350}\cdot0.730 \\[4pt] P(\text{free}\mid B) &= \tfrac{270}{350}\cdot0.867 + \tfrac{80}{350}\cdot0.688 \end{aligned}$$

The weights are different. The doctors gave the difficult cases to A. So A has mostly large stones, and large stones are hard for everybody. *B looks good because it got the easy patients.*

(d) A. Whatever the size turns out to be, A was better in that group. The total answers another question: how did the patients do whom the doctors had *chosen* for A? (Stay careful even now. If the doctors also went by something that is not in the table, such as age, the same trap may be waiting a second time. And the table does not say how hard an open operation is on the patient.)

This is called **Simpson's paradox**. It is no contradiction. It is a mean with hidden weights.

{% include figure.html name="by-stones" caption="The size of a dot shows how many patients were in the group. A is higher in both groups, but its total hangs near its large lower dot." %}

**Check.** The first line: 0.2486 · 0.931 + 0.7514 · 0.730 = 0.2314 + 0.5485 = 0.780. ✓

**Answer:** (a) A for both. (b) B. (c) A got the hard cases. (d) A.

</details>

**9.** In a city half of the restaurants have good food, and half have a good view. The two have nothing to do with each other. You only visit restaurants that have at least one of the two. The others you forget at once.

- (a) Of the restaurants with a good view that you visit, how many have good food?
- (b) Of the restaurants without a view that you visit, how many have good food?
- (c) "The better the view, the worse the food," you tell your friends. What do you say to yourself after this problem?
- (d) Give another example of the same mistake.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** You never see the whole list. A part of it was crossed out before you began to count.

(a) Take 100 restaurants: 25 have both, 25 only the food, 25 only the view, 25 nothing. You visit 75. With a view: 50, and 25 of them have good food. So ½.

(b) Without a view you visit only the 25 with good food. So 1, all of them.

(c) The rule is true for the restaurants *that you visit*, and false for the city. Your own selection has made it. The missing quarter, bad food without a view, would have shown it.

{% include figure.html name="by-view" caption="One hundred restaurants. In the part that you see, food and view seem to avoid each other." %}

(d) For instance: among well known actors, those who are less beautiful seem to act better. Somebody who can do neither never becomes well known. Or: among the patients of a hospital two illnesses seem to be connected, because each of them alone can bring you there.

**Check.** In the whole city food and view are independent: 25/50 = 25/50. ✓

**Answer:** (a) ½. (b) All. (c) The selection made the rule.

</details>

**10.** You have invited a friend by letter and heard nothing. You know: this friend forgets to answer in 10 per cent of the cases. The post loses 5 per cent of all letters, on each of the two ways.

- (a) How likely is it that no answer comes?
- (b) No answer has come. How likely is it that your friend has forgotten? (If the invitation was lost, there was nothing to forget.)
- (c) Would you call and complain?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** News that consists of silence. List the causes and their paths.

(a) An answer arrives if the invitation arrives, the friend does not forget, and the answer arrives: 0.95 · 0.90 · 0.95 = 0.81225. So no answer with 0.18775.

(b) Three causes that exclude each other:

- invitation lost: 0.05
- arrived, but forgotten: 0.95 · 0.10 = 0.095
- arrived, answered, answer lost: 0.95 · 0.90 · 0.05 = 0.04275

So forgotten: 0.095/0.18775 = 0.506.

(c) It is a coin toss. Call, but ask first whether the letter has arrived.

**Check.** 0.05 + 0.095 + 0.04275 = 0.18775. ✓

**Answer:** (a) 0.188. (b) 0.51. (c) Ask before you complain.

</details>

### Stretch

**11.** Two coins are thrown, a blue one and a red one. A: the blue one shows heads. B: the red one shows heads. C: both show the same side.

- (a) Show that any two of the three events are independent.
- (b) Show that the three together are not.
- (c) What must one demand so that P(A and B and C) = P(A)P(B)P(C) may be used?
- (d) An engineer has checked for 10 parts that any two of them fail independently. Is that enough for the product rule for all ten?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each has ½. "A and B" is HH: ¼. "A and C" is HH: ¼. "B and C" is HH: ¼. Each time ½ · ½. ✓

(b) "A and B and C" is HH, with ¼. The product would be ⅛. And if you know A and B, then C is certain.

(c) That *every* group of them obeys the product rule, the pairs and the three together. Then no combination of news about some of them says anything about another one. In general the word "independent", for more than two events, means exactly this.

(d) No. As with the coins, a third one can hang on the first two. In practice such cases are rare, but common causes are not. A test by pairs finds many of those, but not all.

**Check.** The list has only four outcomes, HH, HT, TH, TT. A = {HH, HT}, B = {HH, TH}, C = {HH, TT}. ✓

**Answer:** (b) ¼ against ⅛. (c) The product rule for every group. (d) No.

</details>

**12.** Turing measured the weight of evidence in *bans*: the logarithm to the base 10 of the likelihood ratio. A tenth of a ban, the deciban, is about the smallest change that a person can feel.

- (a) How many decibans are the ratios 2, 10, 90 and 0.5?
- (b) A coin may be fair, or it may show heads with 0.55. How many decibans does one head bring for "0.55 against fair"? How many does one tail bring?
- (c) The coin really is of the second kind. How much evidence does a throw bring on the average?
- (d) About how many throws are needed to collect 20 decibans, so that even odds become 100 : 1?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$10\log_{10}2$$ = 3.0. For 10: 10. For 90: 19.5. For 0.5: −3.0.

(b) A head has the ratio 0.55/0.5 = 1.1, so 0.41393 decibans. A tail has 0.45/0.5 = 0.9, so −0.45757 decibans.

(c) Heads come with 0.55, tails with 0.45: 0.55 · 0.41393 − 0.45 · 0.45757 = 0.22766 − 0.20591 = 0.02175 decibans.

(d) 20/0.02175 = 920 throws, on the average. *Small effects need long series.* Every single throw says next to nothing, and if you round, it says nothing at all. Together they are proof.

**Check.** By lesson 11.5, ln 1.1 is about 0.1 − 0.005 and ln 0.9 about −0.1 − 0.005. So with natural logarithms the mean of (c) is about 0.55 · 0.095 − 0.45 · 0.105 = 0.005. One unit of ln is 10/ln 10 = 4.343 decibans, and 0.005 · 4.343 = 0.0217. ✓ (Lesson 14.16 explains this number. It is called a divergence.)

**Answer:** (a) 3.0, 10, 19.5, −3.0. (b) 0.414 and −0.458. (c) 0.0218. (d) About 920.

</details>

**13.** Two people play for coins. In every round one coin goes from the loser to the winner. You have a coins, the other one has b, and the game ends when somebody has nothing left. You win a round with the chance p, and lose it with q = 1 − p.

- (a) Let w(k) be the chance that you win everything if you now have k coins. Use the law of total probability for the next round.
- (b) Solve it for p = ½.
- (c) Solve it for p ≠ ½. *Hint: look at the differences w(k + 1) − w(k).*
- (d) In a casino you win a round on red with p = 18/37. You come with 10 coins and want to leave with 20. How likely is that? And with 100 coins, if you want 200?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) After the next round you have k + 1 or k − 1 coins, and the game goes on as if it were new:

$$w(k) = p\,w(k+1) + q\,w(k-1)$$

with w(0) = 0 and w(a + b) = 1.

(b) w(k) is the mean of its two neighbours. So the differences are all equal, and w is a straight line: w(a) = a/(a + b).

(c) Write the left side as p·w(k) + q·w(k). Then p(w(k + 1) − w(k)) = q(w(k) − w(k − 1)). So each difference is r = q/p times the one before. The differences are a geometric sequence (lesson 5.2), and w(k) is its sum. With d for the first difference, w(1) − w(0), this sum is $$d\,(1 + r + \dots + r^{k-1})$$, and that is $$d\,\tfrac{1-r^k}{1-r}$$. You do not know d. But w(a + b) must be 1. So divide w(a) by w(a + b), and d and 1 − r cancel:

$$w(a) = \frac{1 - r^a}{1 - r^{a+b}}$$

(d) r = 19/18. Since $$1 - r^{20} = (1 - r^{10})(1 + r^{10})$$, the fraction gets shorter. For 10 and 20: $$w = 1/(1 + r^{10})$$ = 1/(1 + 1.717) = 0.368. For 100 and 200: $$1/(1 + r^{100})$$ = 1/(1 + 222.9) = 0.0045. *The same doubling, and the tiny disadvantage, 48.6 per cent in each round in place of 50, has eaten nearly all of the hope, because the game lasted longer.*

**Check.** For r near 1 the formula (c) must go over into (b): $$1 - r^a \approx a(1 - r)$$, and the quotient is a/(a + b). ✓

**Answer:** (b) a/(a + b). (c) $$(1 - r^a)/(1 - r^{a+b})$$ with r = q/p. (d) 0.368 and 0.0045.

</details>

## In a paper

Mehran Sahami, Susan Dumais, David Heckerman and Eric Horvitz, "A Bayesian Approach to Filtering Junk E-Mail", presented at a workshop of the AAAI in 1998. At that time people wrote rules for unwanted mail by hand: if the subject says "FREE!", throw it away. Such rules say yes or no, and the senders soon learn them. The authors wanted something else. The program should read old letters that were already sorted, learn from them, and give each new letter a *probability*.

**The method.** For each word (and for other signs, such as the time of day or many symbols in the subject) the program counts: in what share of the junk letters does it occur, and in what share of the good ones? Then it uses the rule that you know, formula (1) in the paper, with $$c_k$$ for "junk" or "good" and **x** for everything that is seen in the letter:

$$P(C = c_k\mid\mathbf x) = \frac{P(\mathbf x\mid c_k)\,P(c_k)}{P(\mathbf x)}$$

The difficult part is $$P(\mathbf x\mid c_k)$$. Nearly every new letter differs from all the old ones, so nobody can count how often exactly this one occurs. Formula (2) helps with an assumption:

$$P(\mathbf x\mid c_k) = \prod_i P(x_i\mid c_k)$$

You know it from Step 5: given the kind of letter, the words are independent of each other. This is called **naive Bayes**. The name is honest.

**Work it.** Take a tiny filter with three words. In old mail, 4 letters of 5 were junk.

| word | in junk | in good mail |
| --- | --- | --- |
| free | 0.30 | 0.03 |
| money | 0.20 | 0.02 |
| meeting | 0.01 | 0.12 |

- (a) A letter contains "free" and "money", but not "meeting". Find the odds and the probability that it is junk. (A missing word is news as well.)
- (b) The authors throw a letter away only if the probability of junk is above 99.9 per cent. Does it go? Suppose that losing a good letter is C times as bad as having to read a junk one. Which C belongs to 99.9 per cent?
- (c) In truth the two words hang together, as in "free money". Suppose that "money" never comes without "free". What are the right odds, and what has the naive filter done?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Before: 4 : 1. The ratios are 0.30/0.03 = 10, 0.20/0.02 = 10, and for the missing "meeting" 0.99/0.88 = 1.125. Together 4 · 10 · 10 · 1.125 = 450. So 450 : 1, and 450/451 = 0.9978.

(b) It stays, since 0.9978 is less than 0.999. If you throw it away, you lose C with the chance 1 − p. If you keep it, you lose 1 with the chance p. Throw it away if (1 − p)C < p, so if the odds p : (1 − p) are larger than C. For p = 0.999 that is 999. *The limit says: one lost letter is as bad as 999 junk letters that somebody has to read.*

(c) A letter with both words is then simply a letter with "money", and the ratio for that is 0.20/0.02 = 10. Once you have seen "money", the word "free" is no news, and its ratio is 1. So the odds are 4 · 10 · 1.125 = 45, that is 45 : 1. The naive filter has counted one piece of evidence twice. Its *direction* is right, but it is far too sure of itself.

</details>

The authors know this. They write that they

> do not believe that the Naive Bayesian classifier (due to its independence assumption) provides a very accurate probability estimate for classification

and use it nevertheless, because the letters come out in a useful order.

**What came out.** They test with 251 letters. Table 1 gives four percentages for each version of the filter. "Precision" is the share of the right ones among all that were called junk, so P(junk given called junk). "Recall" is P(called junk given junk). *These are the two directions of Step 2, and here both of them have a name.*

| | words | phrases | all signs |
| --- | --- | --- | --- |
| junk precision | 97.1 | 97.6 | 100.0 |
| junk recall | 94.3 | 94.3 | 98.3 |
| good precision | 87.7 | 87.8 | 96.2 |
| good recall | 93.4 | 94.7 | 100.0 |

The first filter looks at single words only, the second at words and phrases, the third at everything.

**Count along.** The paper does not say how many of the 251 letters were junk. But the four percentages of one column give it away, and everything else too. Let a be the junk that was caught, b the junk that got through, c the good letters that were thrown away, d the good letters that were kept. Find all four from the first column. *Hint: write b, c and d as multiples of a.*

<details class="check" markdown="1">
<summary>Solution</summary>

Take the first column. From recall 0.943: b/a = 0.057/0.943 = 0.0604. From precision 0.971: c/a = 0.029/0.971 = 0.0299. From the good precision 0.877: b/d = 0.123/0.877 = 0.1403, so d/a = 0.0604/0.1403 = 0.4305.

So a, b, c, d are as 1 : 0.0604 : 0.0299 : 0.4305. These add up to 1.5208, and together they must be 251. So a = 251/1.5208 = 165.0, then b = 10.0, c = 4.9, d = 71.0.

*165, 10, 5 and 71.* There were 175 junk letters and 76 good ones. Test: 165/170 = 97.1, 165/175 = 94.3, 71/81 = 87.7 and 71/76 = 93.4 per cent. ✓ All four.

In the same way the second column gives 165, 10, 4 and 72. The third fits with 172, 3, 0 and 76. So "100.0 per cent" means: none of 76 good letters was lost. And the step from the first to the second column, from 93.4 to 94.7, is *one single letter*.

</details>

**Read closely.** Then they let the best filter work through one real week, 222 letters. It caught 36 of the 45 junk letters, and threw away 3 of the 177 good ones. So its ratio is 0.80/0.0169 = 47.

Now ask for the base rate. In the test above 175 of 251 letters were junk, 70 per cent. In the real week it was 45 of 222, 20 per cent. *Precision depends on this, and recall does not.* (And yet the recall fell as well, from 98.3 per cent in the table to 80. The base rate cannot do that. The junk of this week probably looked different from the junk of the test.) Take the filter that used words only. Its ratio was 0.943/0.0658 = 14.3. With 175 : 76 this gives a precision of 97 per cent. In the mailbox of the real week, with 45 : 177, the same filter would have odds of 3.6 : 1, a precision of 78 per cent. More than one in five of the letters thrown away would have been a good one. So a precision without a base rate is half a sentence.

Later the three lost letters are looked at one by one. One was a junk letter that somebody had forwarded with the words "Check out this spam...". The other two were news that did not matter much. That may be so. But the excuse was found after the result was known, and nobody looked for excuses on the other side. *Count first, and explain in a second column.*

**Four things for a reader.** First, for every percentage ask "of what?". Second, look for the base rate of the test data, and compare it with your own world. Third, turn percentages back into counts when the total is known. Often there are only a few cases behind them. Fourth, where evidence is multiplied, look for the sentence about independence, and think of a case in which it fails.

## In code

Optional. Nothing later depends on it.

The function `after` is Bayes' rule with odds. Then 1,000,000 runners are tested twice. Once the mistakes of the two tests have nothing to do with each other, and once they come from a dirty supplement that a runner takes all the time.

```python
import random


def after(prior, *ratios):
    """The probability after several pieces of news, by odds."""
    odds = prior / (1 - prior)
    for ratio in ratios:
        odds *= ratio
    return odds / (1 + odds)


def two_tests(runners, supplement):
    """Of all who are positive once, and twice: which share is guilty?"""
    once, twice = [0, 0], [0, 0]
    for _ in range(runners):
        guilty = random.random() < 0.01
        if guilty:
            first, second = random.random() < 0.9, random.random() < 0.9
        elif supplement:
            first = second = random.random() < 0.01
        else:
            first, second = random.random() < 0.01, random.random() < 0.01
        once[guilty] += first
        twice[guilty] += first and second
    return once[1] / sum(once), twice[1] / sum(twice)


if __name__ == "__main__":
    print(f"by hand: once {after(0.01, 90):.3f}, twice {after(0.01, 90, 90):.3f}")
    random.seed(1763)
    for supplement in (False, True):
        once, twice = two_tests(1_000_000, supplement)
        name = "one common cause " if supplement else "separate mistakes"
        print(f"{name}: once {once:.3f}, twice {twice:.3f}")
    for base in (0.001, 0.01, 0.1, 0.3):
        print(f"base rate {base:5}: guilty {after(base, 90):.3f}")
```

It prints:

```text
by hand: once 0.476, twice 0.988
separate mistakes: once 0.475, twice 0.987
one common cause : once 0.477, twice 0.450
base rate 0.001: guilty 0.083
base rate  0.01: guilty 0.476
base rate   0.1: guilty 0.909
base rate   0.3: guilty 0.975
```

**Your turn.** Play the show of Example 3 often. How often does changing win, if the quiz master knows where the prize is? And if a box flies open by chance, and only those shows count in which it was not your box and it was empty?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def show(knows):
    """One show: does changing win? None if the show does not count."""
    prize, mine = random.randrange(3), random.randrange(3)
    others = [box for box in range(3) if box != mine]
    if knows:
        opened = random.choice([box for box in others if box != prize])
    else:
        opened = random.randrange(3)
        if opened in (mine, prize):
            return None
    return prize not in (mine, opened)


random.seed(3)
for knows in (True, False):
    results = [show(knows) for _ in range(100000)]
    counted = [r for r in results if r is not None]
    share = sum(counted) / len(counted)
    name = "the master knows" if knows else "by chance       "
    print(f"{name}: {len(counted):6} shows count, changing wins {share:.3f}")
```

```text
the master knows: 100000 shows count, changing wins 0.667
by chance       :  44544 shows count, changing wins 0.503
```

</details>
