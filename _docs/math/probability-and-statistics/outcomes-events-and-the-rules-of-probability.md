---
title: "Outcomes, Events and the Rules of Probability"
description: "Forty smoke detectors, each with one false alarm in a thousand nights. Adding the chances gives 4 per cent for a night, which is nearly right, and 120 per cent for a month, which is nonsense. You learn to list what can happen, to give each possibility its weight, and to know when chances are added, when they are multiplied, and when it is best to count what you do not want. Galileo explains to dice players why 10 comes more often than 9, a water supply shows where a spare part helps most, and four dice beat each other in a circle. In the paper a search engine finds copies among thirty million web pages by comparing a hundred numbers for each."
level: Beginner
time: 4 h
math: true
prereqs:
  - /math/advanced-algebra/counting/
  - /math/advanced-algebra/infinite-geometric-series/
  - /math/reading-and-reasoning/sets-and-intervals/
next:
  - /math/probability-and-statistics/conditional-probability-and-bayes-rule/
---

## The problem

A youth hostel has 40 rooms. The fire inspector asks for a smoke detector in each of them. The data sheet says: *one false alarm in 1,000 nights.* The detectors are linked. If one of them goes off, all of them howl, and the whole house stands in the street in pyjamas.

**How often will that happen?**

The warden says: "Once in 1,000 nights. That is once in three years. I can live with that."

A guest shakes their head. "That is for *one* detector. You have 40 of them. So it is 40 times 1/1000, which is 4 per cent. Every 25 nights."

The guest seems to be right. But go on in the same way. In a week there are 280 detector nights, and that makes 28 per cent. In a month of 30 nights there are 1,200, and that makes 120 per cent. In a year it is 1,460 per cent.

*No event has a chance of 120 per cent.* So adding the chances is nonsense for a month. Was it right for one night? When may chances be added at all? And why is the number for the year, 14.6, still good for something?

These questions need three rules. All three come from one picture: a list of everything that can happen.

## Building the idea

### Step 1: Write down everything that can happen

Take something small. Two dice are thrown, a blue one and a red one. How likely is the sum 7?

First make a list of all possible results. The blue die has 6 faces and the red one has 6, so there are 36 pairs, from (1, 1) to (6, 6). Such a complete list is called the **sample space**. Each entry on it is an **outcome**. Exactly one outcome happens in every throw.

"The sum is 7" is not one outcome. It is a whole group of them: (1, 6), (2, 5), (3, 4), (4, 3), (5, 2), (6, 1). Such a group is called an **event**. The event happens if the throw is one of its members.

If the dice are fair, no pair has an advantage over another one. So all 36 are equally likely, and the chance of an event is its share of the list:

$$P(\text{sum is 7}) = \frac{6}{36} = \frac16$$

The letter P stands for **probability**. It is a number between 0 and 1. The word *chance* means the same.

{% include figure.html name="pb-grid" caption="All 36 throws of two dice. The slanted line holds the six throws with the sum 7. The top row and the last column hold the throws with at least one six." %}

**The list is your choice. The equal weights are not.** Here is a famous trap. Two coins are thrown. What can happen? "Two heads, two tails, or one of each. Three possibilities, so each has the chance ⅓." But paint one coin blue and the other one red. Now there are four results: HH, HT, TH, TT. "One of each" is two of them. Its chance is ½. The coins do not know whether you have painted them. So it is ½ without the paint as well.

*How do you know which list is the fair one?* Ask of each entry whether anything favours it. If the entries were built by independent equal choices, one after the other, as here, the full list of all chains is fair. If in doubt, throw the coins 100 times and count.

### Step 2: Give each outcome a weight

Often no symmetry helps. A weather service says about tomorrow: dry 0.55, rain 0.30, snow 0.10, thunderstorm 0.05. That is also a sample space, and every outcome has its own weight. Only two things are demanded of the weights:

- no weight is negative
- all weights together make 1, because something must happen

*The probability of an event is the sum of the weights of its outcomes.* "It will be wet in some way" is 0.30 + 0.10 + 0.05 = 0.45. The fair dice are the special case in which each weight is 1/36.

Where do the weights come from? There are three sources.

1. *Symmetry.* Nothing distinguishes the six faces of a die.
2. *Counting.* Of 1,000 nights in the test laboratory, one had a false alarm.
3. *Judgement.* A geologist believes with 30 per cent that there is water under this field. It cannot be repeated a thousand times.

People have argued for three hundred years about which of these is the "true" meaning. You need not decide it now. *The rules for calculating are the same for all three.*

### Step 3: "Or" adds, and what is counted twice is taken off again

How likely is it that at least one of the two dice shows a six?

The blue one shows a six in 6 of 36 throws. The red one as well. Together 12 of 36? Look at the grid. The pair (6, 6) lies in the row *and* in the column. It was counted twice. So it is 6 + 6 − 1 = 11 throws, and the chance is 11/36.

In general, for two events A and B:

$$P(A\text{ or }B) = P(A) + P(B) - P(A\text{ and }B)$$

"A or B" means here: at least one of them happens (lesson 2.3).

If the two events have no outcome in common, they are called **mutually exclusive**, and nothing is taken off:

$$P(A\text{ or }B) = P(A) + P(B)$$

So this is when you may simply add: *when the two cannot happen together.* A sum of 7 and a sum of 8 exclude each other. An alarm in room 3 and an alarm in room 17 do not.

{% include figure.html name="pb-overlap" caption="If you add the two chances, the part in the middle is counted twice." %}

**The other side of the coin.** Either an event happens or it does not, and never both. So the two chances make 1:

$$P(\text{not }A) = 1 - P(A)$$

"Not A" is called the **complement** of A. This tiny rule saves more work than all others. "No six at all" means that both dice show one of five faces: 5 · 5 = 25 throws of 36. So "at least one six" is 1 − 25/36 = 11/36. ✓ *The words "at least one" are a signal. Turn around and calculate "none".*

{% include viz.html type="function-plot" family="dice" %}

*Try it:* choose "the sum is 7" and "at least one six", and look at "A or B". Which two throws were counted twice? Then find two events that have nothing in common. For which pair is "A and B" the same as A?

### Step 4: "And then" multiplies

In a box there are 10 light bulbs. Three of them are dead, but you cannot see which. You take out two, one after the other. How likely is it that both are dead?

The first one is dead with the chance 3/10. If so, 9 bulbs are left, and 2 of them are dead. So in these cases the second one is dead with the chance 2/9.

Imagine 90 people who do this. In 27 cases the first bulb is dead. Of these 27, two ninths take a dead one again. That is 6. So it is 6 of 90:

$$\frac{3}{10}\cdot\frac{2}{9} = \frac{6}{90} = \frac{1}{15}$$

*A share of a share is a product* (lesson 1.1). Draw it as a **tree**. Every branch carries the chance of this step, *given that you have come this far*. Along a path you multiply. Over several paths you add, because two different paths exclude each other.

{% include figure.html name="pb-tree" caption="Two bulbs from a box with 3 dead ones and 7 good ones. Along a path the chances are multiplied. The four results at the end add up to 1." %}

$$P(A\text{ and then }B) = P(A)\cdot P(B\text{ after }A)$$

Read the second factor carefully. It is not the chance of B in general. It is the chance of B in those cases in which A has happened.

**Sometimes the second step does not care about the first.** If you put the first bulb back and shake the box, the second draw knows nothing of the first one. Then "B after A" is just B:

$$P(A\text{ and }B) = P(A)\cdot P(B)$$

Such events are called **independent**. The next lesson makes this word exact. For now ask yourself: *if I knew that A has happened, would I change my guess about B?* If not, multiply.

### Step 5: Back to the hostel

"At least one false alarm tonight" is a signal. Turn around: no alarm at all. Each detector keeps quiet with the chance 0.999. If the detectors do not care about each other, then

$$\begin{aligned} P(\text{no alarm}) &= 0.999^{40} = 0.9608 \\[4pt] P(\text{alarm}) &= 1 - 0.9608 = 0.0392 \end{aligned}$$

The guest said 0.04, and that was nearly right. Now for longer times:

| detector nights | sum | exact |
| --- | --- | --- |
| 40, one night | 0.04 | 0.0392 |
| 280, one week | 0.28 | 0.244 |
| 1,200, one month | 1.2 | 0.699 |
| 14,600, one year | 14.6 | 0.9999995 |

*Here the sum is always too large.* It counts a night with two alarms twice. As long as such nights are rare, the error is tiny. When they become common, the sum is worthless as a chance.

But the warden has to know: with 40 rooms it is every 25 or 26 nights, and in a month it is more likely than not.

{% include figure.html name="pb-alarm" caption="The chance of at least one false alarm. The straight line is the sum of the chances, the curve is the exact value if the detectors are independent, and the flat line at the bottom holds if they all go off together." %}

**What does the 14.6 mean?** It is not a chance. It is a *number of alarms*. In a year you will count about 14 or 15 of them. The sum of chances always answers the question "how many, on the average?", and it does so even when it is larger than 1. Lesson 14.4 is about this.

**And if the detectors do care about each other?** Suppose the false alarms come from thunderstorms, and a thunderstorm sets off all of them. Then one night in 1,000 is bad for all 40 at once, and the warden is right. In reality the truth lies between the two. What is certain, whatever the cause may be, is this:

$$P(A\text{ or }B) \;\le\; P(A) + P(B)$$

and the same for 40 events or for 40 million. This is the **union bound**. *Nobody has to know how the events hang together. If the sum is small, you are safe.* Engineers and computer scientists live on this one line. You will meet it again in this lesson, in Problem 7 and in the paper.

## Where the formula comes from

**Everything comes from weights.** An event is a group of outcomes, and its probability is the sum of their weights. From this the rules follow by looking.

*Adding.* If A and B have no outcome in common, then the weights of "A or B" are the weights of A and those of B, each once.

*Not.* A and "not A" have no outcome in common, and together they are the whole list. So the two probabilities make 1.

*Or, in general.* Go through the outcomes one by one. One that lies only in A is counted once in P(A) + P(B). So is one that lies only in B. One that lies in both is counted twice. So subtract the weights of "A and B" once.

*Three events.* The same game gives

$$\begin{aligned} &P(A\text{ or }B\text{ or }C) \\[2pt] &\quad = P(A) + P(B) + P(C) \\[2pt] &\qquad - P(AB) - P(AC) - P(BC) \\[2pt] &\qquad + P(ABC) \end{aligned}$$

where AB stands for "A and B". Test it with an outcome that lies in all three. It is counted 3 − 3 + 1 = 1 time. ✓ With an outcome in exactly two: 2 − 1 = 1. ✓ This is called **inclusion and exclusion**. You know the case of two from lesson 2.2.

*The union bound.* P(A and B) is not negative. So leave it out, and the right side can only grow. For three events first join two of them: P(A or B or C) ≤ P(A or B) + P(C) ≤ P(A) + P(B) + P(C). And so on, one more each time (lesson 5.5).

*And then.* P(B after A) *means*: of all the weight in A, which share lies in B as well? So

$$P(B\text{ after }A) = \frac{P(A\text{ and }B)}{P(A)}$$

Multiply by P(A), and you have the rule of the tree. Nothing was proved here. The rule is the definition, read from the other side.

**A list without an end.** You throw one die until a six comes. When does it come? The outcomes are 1, 2, 3, 4 and so on, and there is no last one. The six comes for the first time in throw k if there were k − 1 other faces and then a six:

$$P(k) = \left(\tfrac56\right)^{k-1}\cdot\tfrac16$$

Do these weights make 1? It is a geometric series (lesson 5.4): ⅙ · 1/(1 − ⅚) = 1. ✓ And what is the chance that the six comes in an even throw? Add the weights of 2, 4, 6 and so on:

$$\frac{\tfrac56\cdot\tfrac16}{1 - \tfrac{25}{36}} = \frac{5}{11}$$

Less than one half, since throw 1 has the first chance. So the adding rule is needed for endless lists as well. In 1933 Andrei Kolmogorov wrote down what is needed, and it is not more than you have seen: no weight is negative, the whole list has the weight 1, and for events that exclude each other, also for an endless row of them, the probabilities add up. All the rest of this stage is built on these three sentences.

One thing is new, though. On the list 1, 2, 3, … the outcome "never a six" is missing. It can be imagined. But its weight is what is left over, and that is 1 − 1 = 0. *On an endless list, "probability 0" and "impossible" are not the same.*

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Draw two overlapping areas in a frame of the size 1. "Or" is what they cover together. "Not" is the rest of the frame. "And then" is a share of a share. If you are not sure whether to add or to multiply, test with something certain: "and" can never be more likely than each part, and "or" can never be less likely.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Three eggs out of twelve

**Asked.** In a box there are 12 eggs. Two of them are bad, and nobody knows which. A cake needs three. If you break three eggs straight into the bowl, how likely is it that the dough is spoilt?

**Plan.** The dough is spoilt if *at least one* egg is bad. So turn around and calculate "all three are good", along a path of the tree. Then do it a second way, by counting.

**Work.** The first egg is good with 10/12. Then 11 eggs are left, 9 of them good. Then 10, with 8 good ones.

$$P(\text{all good}) = \frac{10}{12}\cdot\frac{9}{11}\cdot\frac{8}{10} = \frac{720}{1320} = \frac{6}{11}$$

So the dough is spoilt with the chance 5/11 = 0.4545.

*The second way.* All choices of 3 eggs out of 12 are equally likely, and there are $$\tbinom{12}{3}$$ = 220 of them (lesson 5.7). Choices from the 10 good ones: $$\tbinom{10}{3}$$ = 120. And 120/220 = 6/11. ✓ In the tree the order counted, in the second way it did not. Both are fine, as long as you do the same above and below the fraction bar.

*A bound without any calculation.* How likely is it that the *second* egg is bad? Many people say: "That depends on the first." It would, if you knew the first one. But nobody has told you anything. For you, the second egg is just some egg from the box, and it is bad with 2/12. By the tree:

$$\frac{2}{12}\cdot\frac{1}{11} + \frac{10}{12}\cdot\frac{2}{11} = \frac{22}{132} = \frac16$$

✓ So each of the three eggs is bad with 1/6, and the union bound says: at most 3 · 1/6 = ½. That took five seconds, and the exact value is 0.45.

**Close.** Break each egg into a cup first. And note the difference between two questions. "How likely is a bad second egg?" has the answer 1/6. "How likely is a bad second egg, now that I have seen the first one?" has the answer 1/11 or 2/11. *A probability belongs to what you know, not to the egg.*

### Example 2: Your move. The village and its water

A village gets its water from a well. The electric supply works with the chance 0.98 on a given day. There are two pumps, and each of them works with the chance 0.90. One working pump is enough, but without electricity none of them runs. Assume at first that nothing influences anything else.

- (a) How likely is it that both pumps fail?
- (b) How likely is it that the village has water?
- (c) There is money for one thing: a third pump of the same kind, or an emergency generator that starts with the chance 0.90. Which one is better?
- (d) Both pumps were built in on the same day and pump the same sandy water. So they may well fail together. What can you still say for certain, if each single number is right?

{% include figure.html name="pb-pump" caption="The water needs the electricity and at least one of the two pumps." %}

<details class="check" markdown="1">
<summary>Part (a): and</summary>

Pump 1 fails *and* pump 2 fails: 0.10 · 0.10 = 0.01.

</details>

<details class="check" markdown="1">
<summary>Part (b): and, with an "at least one" inside</summary>

At least one pump works: 1 − 0.01 = 0.99. The electricity must work too: 0.98 · 0.99 = 0.9702. So on about 3 days of 100 there is no water.

</details>

<details class="check" markdown="1">
<summary>Part (c): where is the weak place?</summary>

*Third pump.* All three fail with 0.1³ = 0.001. So water with 0.98 · 0.999 = 0.979. That leaves 2.1 per cent of dry days.

*Generator.* The electricity is missing if the line *and* the generator fail: 0.02 · 0.10 = 0.002. So water with 0.998 · 0.99 = 0.988. That leaves 1.2 per cent.

The generator is better. The third pump repairs a place where the village was already good. *A chain is improved at its weakest link,* and here this is the single line that everything hangs on.

</details>

<details class="check" markdown="1">
<summary>Part (d): only the sum is safe</summary>

"Both pumps fail" cannot be more likely than "pump 1 fails". So it is at most 0.10. "The electricity fails" is 0.02. There is no water if the one *or* the other happens. By the union bound that is at most 0.12.

So water comes on at least 88 of 100 days. That is much less than 97. *The product in (a) was a hope, and the sum is a promise.* Whether the truth is near 0.97 or near 0.88 is decided by the sand, and only a look into the village's records will tell.

</details>

### Example 3: Off the usual path. Why ten comes more often than nine

**Asked.** Some time after 1600 a question was put to Galileo Galilei. Dice players throw three dice and bet on the sum. The sums 9 and 10 seem to be equally good. But people who had played for years noticed that 10 comes a little more often. Is that superstition?

**The wrong turn.** Count the ways:

- 9 is 1+2+6, 1+3+5, 1+4+4, 2+2+5, 2+3+4, 3+3+3
- 10 is 1+3+6, 1+4+5, 2+2+6, 2+3+5, 2+4+4, 3+3+4

"Six ways each. So the chances are equal, and the players are mistaken."

**What went wrong.** The list is complete, but its entries do not have equal weights. Give the dice three colours. "1+2+6" can happen in 3! = 6 ways: each of the three numbers can be on the blue die, and so on. "1+4+4" can happen in only 3 ways, since the only question is which die shows the 1. And "3+3+3" can happen in just one way.

**How to notice.** Add up how many entries such a list has for all sums from 3 to 18. There are 56. But three dice have 6 · 6 · 6 = 216 results, and 216 is not a multiple of 56. *So these 56 entries cannot all have the same weight.*

**The right way.** Count the coloured results:

- 9: 6 + 6 + 3 + 3 + 6 + 1 = 25
- 10: 6 + 6 + 3 + 6 + 3 + 3 = 27

So P(9) = 25/216 = 0.1157 and P(10) = 27/216 = 0.125.

{% include figure.html name="pb-galileo" caption="All 216 results of three dice, sorted by their sum. The two middle columns are the highest, with 27 each." %}

**Close.** Galileo wrote down this table for all sums. The difference is less than 1 in 100 throws. To feel it, somebody must have played thousands of times, and he writes: "it is known that long observation has made dice-players consider 10 and 11 to be more advantageous than 9 and 12." *The players had the better data, and the list with equal weights had the prettier argument.* When counting and experience disagree, look at the weights first.

## What people get wrong

**Adding chances of things that can happen together.** The sum counts the common cases twice. *How to notice:* ask whether both can happen on the same day. And if a "chance" is larger than 1, you have already done it.

**"It happens or it does not, so it is fifty-fifty."** Two outcomes need not have equal weights. *How to notice:* try the same argument on winning the lottery.

**Multiplying things that hang together.** Two pumps in the same sand, two flights in the same storm, two copies of a file on the same disk. *How to notice:* look for one cause that could hit both.

**Reading "at least one" as "one".** "Exactly one six" with two dice is 10/36, "at least one six" is 11/36. *How to notice:* ask what should happen with the case in which both occur.

**Believing that 1,000 tries with the chance 1/1000 must succeed.** The chance is 1 − 0.999¹⁰⁰⁰ = 0.63. *How to notice:* a die thrown six times does not always show a six.

**Taking a number of cases for a chance.** "1.2 alarms a month" is a fine sentence. "The chance of an alarm is 1.2" is not. *How to notice:* say what is being counted.

**Finding a story more likely because it has more details.** "It rains tomorrow and the train is late" sounds more like real life than "the train is late". But it can never be more likely. *How to notice:* every "and" throws outcomes away.

**Confusing somebody with a certain person.** That *you* win the lottery is very unlikely. That *somebody* wins is not. *How to notice:* ask how many tries are hidden in the word "somebody".

## Your turn

Thirteen problems. Work each one on paper before you open its solution. Write the list or the tree first.

### Warm-up

**1.** A wheel at a fair stops at one of the numbers 1 to 20, all equally likely. How likely is it that the number is

- (a) a multiple of 3
- (b) a multiple of 3 or of 5
- (c) neither
- (d) a multiple of 5, but not of 3

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 3, 6, 9, 12, 15, 18: six numbers, 6/20 = 0.3.

(b) Multiples of 5 are 5, 10, 15, 20: four numbers. The 15 is in both groups. So 6 + 4 − 1 = 9, and 9/20 = 0.45.

(c) The complement of (b): 11/20 = 0.55.

(d) 5, 10, 20: 3/20 = 0.15.

**Check.** (a) and (d) exclude each other, and together they are (b): 0.3 + 0.15 = 0.45. ✓

**Answer:** (a) 0.3. (b) 0.45. (c) 0.55. (d) 0.15.

</details>

**2.** In a country 41 per cent of the people have the blood group O, 43 per cent A, 11 per cent B and 5 per cent AB. A patient with the group B can take blood from O and from B. A patient with the group O can only take O. (Other factors of the blood are left out here.)

- (a) How likely is it that a random donor suits a patient with the group B?
- (b) A patient with the group O is waiting. Three donors come in by chance. How likely is it that at least one suits?
- (c) How likely is it that two random people have the same group?
- (d) How many random donors are needed, so that the patient with the group O gets blood with a chance of at least 99 per cent?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) O and B exclude each other: 0.41 + 0.11 = 0.52.

(b) "At least one": turn around. None of the three suits with 0.59³ = 0.2054. So 0.795.

(c) Both O, or both A, or both B, or both AB. Four paths that exclude each other: 0.41² + 0.43² + 0.11² + 0.05² = 0.1681 + 0.1849 + 0.0121 + 0.0025 = 0.3676.

(d) Wanted is $$0.59^n \le 0.01$$. So n ≥ ln 0.01/ln 0.59 = 4.605/0.5276 = 8.73. Nine donors.

**Check.** $$0.59^8$$ = 0.0147 is too much, $$0.59^9$$ = 0.0087 is enough. ✓

**Answer:** (a) 0.52. (b) 0.795. (c) 0.368. (d) 9.

</details>

**3.** In a tin there are 9 tea bags without labels, 4 of green tea and 5 of black tea. You take two without looking.

- (a) Draw the tree with all four paths.
- (b) How likely is it that both are of the same sort?
- (c) How likely is it that the second one is green?
- (d) How likely is it that at least one is green?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) green, green: 4/9 · 3/8 = 12/72. green, black: 4/9 · 5/8 = 20/72. black, green: 5/9 · 4/8 = 20/72. black, black: 5/9 · 4/8 = 20/72.

(b) 12/72 + 20/72 = 32/72 = 4/9.

(c) Two paths end in green: 12/72 + 20/72 = 32/72 = 4/9. That is the same as for the first one. As long as you know nothing about the first bag, the second one is just some bag.

(d) Turn around: 1 − 20/72 = 52/72 = 13/18 = 0.722.

**Check.** All four paths together: 12 + 20 + 20 + 20 = 72. ✓

**Answer:** (b) 4/9. (c) 4/9. (d) 13/18.

</details>

**4.** True or false? Give a reason or a counterexample.

- (a) If P(A) = 0.7 and P(B) = 0.6, then A and B cannot exclude each other.
- (b) P(A and B) is always P(A) times P(B).
- (c) P(A or B) is never more than P(A) + P(B).
- (d) If every outcome of A also lies in B, then P(A) is not larger than P(B).
- (e) If three events each have the probability ⅓, then one of them must happen.
- (f) An event with the probability 0 is impossible.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. If they excluded each other, "A or B" would have the probability 1.3. They must share at least 0.3.

(b) False. Take A and B as the same event, a coin that shows heads. "A and B" has ½, not ¼.

(c) True. This is the union bound.

(d) True. B has all the weights of A, and perhaps more.

(e) False. They may overlap. "The die shows 1 or 2", "the die shows 1 or 3" and "the die shows 2 or 3" each have ⅓. With a 5 none of them happens.

(f) False on endless lists. "Never a six, however long I throw" has the probability 0, but no law forbids it. On a short list where every entry can really happen, it is true.

**Check.** For (a) take the wheel with the numbers 1 to 10: A = up to 7, B = from 5 on. They share 5, 6, 7, exactly 0.3. ✓

**Answer:** True: (a), (c), (d). False: (b), (e), (f).

</details>

**5.** A bank gives each customer a random number of four digits, from 0000 to 9999. How likely is it that

- (a) it has at least one 7
- (b) all four digits are different
- (c) no two neighbouring digits are equal
- (d) it reads the same from both sides, like 3883

<details class="check" markdown="1">
<summary>Solution</summary>

(a) No 7 in any place: 0.9⁴ = 0.6561. So 0.3439.

(b) The first digit is free, the second must differ from one, and so on: 1 · 0.9 · 0.8 · 0.7 = 0.504.

(c) Each of the last three must only differ from the one before it: 0.9³ = 0.729.

(d) The first two are free, the third must equal the second and the fourth the first: 0.1 · 0.1 = 0.01.

**Check.** (b) is a part of (c), and 0.504 < 0.729. ✓ So half of all customers have some digit twice.

**Answer:** (a) 0.3439. (b) 0.504. (c) 0.729. (d) 0.01.

</details>

### In the wild

**6.** In 1654 the Chevalier de Méré, a French nobleman who gambled, complained to Blaise Pascal. If you throw one die four times, it pays to bet on "at least one six". He reasoned: with two dice a double six is six times as rare. So one should need six times as many throws, and 24 throws should be as good. But they are not.

- (a) Calculate both chances.
- (b) What is right in his reasoning, and where does it break?
- (c) How many throws of two dice are needed until the bet is good?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Twice "at least one". So twice the complement.

(a) One die: 1 − (5/6)⁴ = 1 − 625/1296 = 671/1296 = 0.5177. Two dice: 1 − (35/36)²⁴ = 0.4914.

(b) The *number* of sixes that he can expect is the same: 4 · 1/6 = ⅔ and 24 · 1/36 = ⅔. That is the sum of the chances. But the chance of at least one is less than this sum, and how much less depends on how often several sixes come together. The same average can be spread in different ways. Pascal wrote to Fermat that the chances for one die are "as 671 is to 625", and that de Méré had been so shocked that he said "haughtily that the theorems were not consistent and that arithmetic was demented".

(c) (35/36)ⁿ < ½ means n > ln 2/ln(36/35) = 0.6931/0.02817 = 24.6. So 25 throws: 0.5055.

**Check.** For a rare event with the chance p, half is reached at about 0.69/p tries (lesson 4.3). For 1/36 that is 24.95, and for 1/6 it is 4.2. ✓

**Answer:** (a) 0.5177 and 0.4914. (b) The sums are equal, the chances are not. (c) 25.

</details>

**7.** A satellite has 2,000 soldered joints. If one of them breaks, the satellite is lost. The customer accepts a risk of at most 1 per cent for all joints together.

- (a) How good must each joint be? Use the union bound.
- (b) How good would it have to be if the joints fail independently and you calculate exactly? Was the bound wasteful?
- (c) An engineer tests 2,000 joints in the laboratory, and none of them breaks. Does that show that the joints are good enough? Calculate with a joint that breaks once in 10,000 cases.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "At least one of many" with a very small chance each. The sum is nearly exact, and it needs no independence.

(a) 2,000 · p ≤ 0.01 gives p ≤ 5 · 10⁻⁶. Five in a million.

(b) $$1 - (1 - p)^{2000} = 0.01$$ gives $$p = 1 - 0.99^{1/2000}$$ = 5.025 · 10⁻⁶. The bound costs half a per cent of the allowed value. That is nothing, and it holds even if all joints are shaken by the same rocket.

(c) No. With p = 10⁻⁴ all 2,000 joints survive the test with the chance $$0.9999^{2000}$$ = 0.819. So even joints that are 20 times too bad would pass this test in four of five cases.

**Check.** With p = 10⁻⁴ the satellite itself would be lost with 1 − 0.819 = 18 per cent. ✓

**Answer:** (a) At most 5 in a million. (b) 5.025 in a million, so hardly any waste. (c) No.

</details>

**8.** In a lottery six numbers of 49 are drawn. There are $$\tbinom{49}{6}$$ = 13,983,816 possible tickets. In one week 20 million tickets are filled in at random.

- (a) How likely is it that your one ticket has all six numbers?
- (b) How likely is it that somebody has them?
- (c) The numbers 1, 2, 3, 4, 5, 6 are drawn. A newspaper calls it a sensation. Is this result less likely than 8, 17, 23, 31, 40, 46?
- (d) In truth many people play their birthdays. What does this do to (b)?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** (a) is about one person, (b) about "at least one of very many".

(a) 1/13,983,816 = 7.15 · 10⁻⁸.

(b) Nobody has them with $$(1 - 1/13{,}983{,}816)^{20{,}000{,}000}$$. That is $$e^{-1.430}$$ = 0.239 (lesson 4.2). So somebody has them with 0.76.

(c) No. Each of the 14 million results has the same chance. What is rare is the *group* "six numbers in a row" (there are 44 of them), and the second result belongs to a group that has no name.

(d) Birthdays go up to 31. So many tickets use only the numbers up to 31, and they are filled in several times, while others are not filled in at all. Fewer *different* tickets are in the game. So a week without a winner gets more common. The people may still choose independently of each other. But they do not choose all tickets equally often any more, and the calculation in (b) needed both.

**Check.** The sum of the chances is 20/13.98 = 1.43. That is the average number of winners, and not a chance. ✓

**Answer:** (a) 1 in 14 million. (b) 0.76. (c) No. (d) It makes a week without a winner more likely.

</details>

**9.** Some illnesses break out only if a child gets the damaged form of a gene from both parents. Two healthy parents each have one good and one damaged form. Each of them passes on one of the two, by chance.

- (a) List the outcomes for one child. How likely is it that the child is ill?
- (b) They have two children. How likely is it that at least one is ill? Exactly one?
- (c) Their first child is ill. "One in four", says one of the parents. "So the next three will be healthy." What do you say?
- (d) A child of theirs is healthy. How likely is it that this child also carries a damaged form?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two independent choices with two results: four equal outcomes.

(a) Good from both, good from the mother and damaged from the father, damaged from the mother and good from the father, damaged from both. Only the last one makes ill: ¼.

(b) None ill: ¾ · ¾ = 9/16. So at least one: 7/16. Exactly one: ¼ · ¾ + ¾ · ¼ = 6/16.

(c) The genes keep no record. For every child the choice is made anew, and the chance is ¼ each time. That all three next children are healthy has the chance (¾)³ = 27/64 = 0.42.

(d) Healthy children come from the first three outcomes, all equally likely. Two of them carry a damaged form. So ⅔.

**Check.** In (b): 9/16 + 6/16 + 1/16 = 1, for none, one and two. ✓

**Answer:** (a) ¼. (b) 7/16 and 3/8. (c) It is ¼ again every time. (d) ⅔.

</details>

**10.** A smuggler has hidden goods in 3 of 40 crates. A customs officer opens 5 crates at random.

- (a) How likely is it that nothing is found?
- (b) How many crates must be opened so that something is found with at least 90 per cent? *Hint: do not open crates. Imagine that the opened ones are fixed, and hide the three.*
- (c) How many must be opened to be *sure*?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "At least one of the opened crates." Turn around.

(a) As a path with five steps: 37/40 · 36/39 · 35/38 · 34/37 · 33/36. Most of it cancels, and what is left is (35 · 34 · 33)/(40 · 39 · 38) = 39,270/59,280 = 0.662.

(b) The hint explains why it cancels. Let n crates be opened. The smuggler puts the three pieces into three random crates, and all three must miss the opened ones:

$$\frac{40 - n}{40}\cdot\frac{39 - n}{39}\cdot\frac{38 - n}{38} \le 0.1$$

So the product m(m − 1)(m − 2), with m = 40 − n, may be at most 5,928. For m = 20 it is 6,840, for m = 19 it is 5,814. So m = 19 and n = 21. More than half of all crates.

(c) 38. As long as three crates are closed, everything may be in them.

**Check.** For n = 5 the formula gives 35 · 34 · 33 again. ✓

**Answer:** (a) 0.662. (b) 21. (c) 38.

</details>

### Stretch

**11.** In a club n people draw lots for presents: each name is on one slip, and everybody draws one. It is a nuisance if somebody draws their own name.

- (a) List all cases for n = 3. How likely is it that nobody draws their own name?
- (b) Let $$A_i$$ be the event that person i draws their own name. Find P(A₁), P(A₁ and A₂), and the probability for any k given people.
- (c) Use inclusion and exclusion to find the chance that nobody draws their own name, for every n.
- (d) What happens for large n?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) There are 3! = 6 ways. Nobody has their own name in two of them: everybody passes on to the right, or everybody to the left. So ⅓.

(b) All n! ways are equally likely. If k given people have their own names, the other n − k names can be spread in (n − k)! ways. So the probability is (n − k)!/n!. For k = 1 this is 1/n, for k = 2 it is 1/(n(n − 1)).

(c) "At least one of them" by inclusion and exclusion: add all single ones, subtract all pairs, add all threes, and so on. (Why may one go on like this? An outcome that lies in m of the events is counted $$m - \tbinom m2 + \tbinom m3 - \dots$$ times. By lesson 5.8, $$1 - m + \tbinom m2 - \tbinom m3 + \dots = (1-1)^m = 0$$. So it is counted exactly once.) There are $$\tbinom{n}{k}$$ groups of k people, and each contributes (n − k)!/n!. The product is

$$\binom{n}{k}\cdot\frac{(n-k)!}{n!} = \frac{1}{k!}$$

So "at least one" is 1 − 1/2! + 1/3! − …, and nobody:

$$1 - 1 + \frac{1}{2!} - \frac{1}{3!} + \dots \pm\frac{1}{n!}$$

(d) This is the start of the series for $$e^{-1}$$ (lesson 11.5). So it goes to 1/e = 0.3679, and very fast. *Whether ten people take part or ten thousand, the drawing has to be repeated with the chance 0.63.*

**Check.** n = 3: ½ − ⅙ = ⅓ ✓. n = 4: ½ − ⅙ + 1/24 = 9/24 = 0.375, and there are 9 such ways among 24. ✓

**Answer:** (a) ⅓. (b) (n − k)!/n!. (c) The start of the series of 1/e. (d) It goes to 0.368.

</details>

**12.** Two people throw a die in turn. Whoever throws the first six wins.

- (a) How likely is it that the one who begins wins? Add up the series.
- (b) Find the same number without a series. *Hint: what is the situation after the first throw has failed?*
- (c) Now three people play in turn. Find their three chances.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The beginner wins in throw 1, 3, 5, …:

$$\tfrac16 + \left(\tfrac56\right)^2\tfrac16 + \left(\tfrac56\right)^4\tfrac16 + \dots = \frac{\tfrac16}{1 - \tfrac{25}{36}} = \frac{6}{11}$$

(b) Let p be the chance of the one who is to throw next. Either the six comes at once, or the other one is now to throw next, and has the chance p. Then the first one wins with 1 − p. So

$$p = \tfrac16 + \tfrac56\,(1 - p)$$

which gives 11p/6 = 1, p = 6/11. *The game after a failed throw is the same game with the roles exchanged.* That replaces the whole series.

(c) Each player has ⅚ of the chance of the one before, since one more failure is needed. So the chances are as 1 : ⅚ : 25/36, or 36 : 30 : 25. The sum is 91. So 36/91, 30/91 and 25/91, or 0.396, 0.330 and 0.275.

**Check.** With two players 1 : ⅚ gives 6/11 and 5/11, as in the lesson. ✓

**Answer:** (a), (b) 6/11. (c) 36/91, 30/91, 25/91.

</details>

**13.** Four dice carry these numbers:

- A: 4, 4, 4, 4, 0, 0
- B: 3, 3, 3, 3, 3, 3
- C: 6, 6, 2, 2, 2, 2
- D: 5, 5, 5, 1, 1, 1

You may choose a die first, then your opponent chooses one of the others. Both throw, and the higher number wins.

- (a) How often does A win against B?
- (b) How often does B win against C, and C against D?
- (c) Now let D play against A. What do you notice?
- (d) Would you like to choose first?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) B always shows 3. A wins with a 4: 4/6 = ⅔.

(b) B wins against C if C shows a 2: ⅔. For C against D: a 6 always wins (⅓). A 2 wins only against a 1: ⅔ · ½ = ⅓. Together ⅔.

(c) A 5 always wins against A (½). A 1 wins only against a 0: ½ · ⅓ = ⅙. Together ⅔. *So A beats B, B beats C, C beats D, and D beats A, each time with ⅔.* There is no best die.

(d) No. Whatever you choose, there is one that beats it. The second one to choose wins two games of three.

{% include figure.html name="pb-round" caption="Each die beats the next one along the arrow, in two games of three." %}

**Check.** 36 pairs each: A against B 4 · 6 = 24, C against D 2 · 6 + 4 · 3 = 24, D against A 3 · 6 + 3 · 2 = 24. ✓ These dice were invented by the statistician Bradley Efron. "Better" sounds like "larger", and we expect that it can be passed on, from A to B to C. *For chances of winning that is false. So "method 1 beats method 2 in most tests" does not give a ranking list.*

**Answer:** (a), (b), (c) ⅔ each time, in a circle. (d) No.

</details>

## In a paper

Andrei Broder, "On the resemblance and containment of documents", 1997. Broder worked at the research laboratory of the computer maker Digital, which ran the search engine AltaVista. In that year the web had grown to many millions of pages, and a large part of them were copies: the same manual on fifty servers, the same page with a new date. A search engine should show each of them once. *But how do you find pairs that are nearly the same among thirty million pages?* Nobody can compare every page with every other one word by word.

**The first idea: a number for "roughly the same".** Cut a text into all runs of w neighbouring words. Broder calls such a run a *shingle*, like the wooden tiles that overlap on a roof. The text "a rose is a rose is a rose" has, for w = 3, the different shingles

(a, rose, is), (rose, is, a), (is, a, rose)

So a text becomes a *set*. Now take a second text B. The **resemblance** of A and B is the share of the common shingles among all of them:

> $$r_w(A, B) = \frac{\lvert S(A, w)\cap S(B, w)\rvert}{\lvert S(A, w)\cup S(B, w)\rvert}$$

The upright strokes mean "how many" (lesson 2.2). Two equal texts have the resemblance 1. Two texts without a common run have 0.

**Count along.** His example is A = "a rose is a rose is a rose" and B = "a rose is a flower which is a rose". He says that A resembles B

> 60% for size 1, 50% for size 2, 42.85% for size 3, etc.

Take size 3. A has the three shingles above. B has 9 words and so 7 shingles: (a, rose, is), (rose, is, a), (is, a, flower), (a, flower, which), (flower, which, is), (which, is, a), (is, a, rose). Three are common, and there are 7 in all. So r = 3/7 = 0.42857… (Rounded that is 42.86 and not 42.85. A tiny slip, and you have found it because you counted.)

**The second idea: compare a few, chosen by chance.** Put *all possible shingles* into one random order, the same order for all texts. For each text note only the shingle that comes first in this order. That is one entry for a whole page. Now the claim:

$$P(\text{same first shingle}) = r_w(A, B)$$

**Work it.**

- (a) Prove the claim. *Hint: look at the shingle that comes first among all those of A and B together.*
- (b) One comparison says only yes or no. So he keeps for each text not only the first shingle of the order, but the first 100. Then he looks at the first 100 of both texts together and takes the share of the common ones. For long texts that is nearly the same as 100 separate comparisons, and he calculates it in this way himself. For texts with r = ½, how likely is a share of more than 90 per cent, so that two half different pages are taken for copies? Do as he does: take 100 comparisons, each with ½, and assume that they are independent. You may use $$\tbinom{100}{91}$$ = 1.90 · 10¹², and that the sum of all from 91 to 100 is 2.11 · 10¹². And $$2^{100}$$ = 1.268 · 10³⁰.
- (c) The collection has 30 million pages. How many pairs are there? How likely is it, at most, that *any* pair with r = ½ is taken for a pair of copies?
- (d) What would happen with 50 comparisons in place of 100? The chance for one pair is then 2.23 · 10⁻¹⁰.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let U be all shingles of A and B together. In a random order each member of U has the same chance to be the first one of U. Call this first one s. If s belongs to both texts, then it is the first of A *and* the first of B, and the two entries are equal. If s belongs only to A, then it is the first of A. The first of B is some other one, since s is not in B. So the entries are equal exactly if s is a common shingle. The chance of that is the number of common ones divided by the number of all: r. ✓

{% include figure.html name="pb-hash" caption="The seven shingles of the two texts in a random order. The first one decides. It is common to both texts with the chance 3/7." %}

(b) All $$2^{100}$$ rows of yes and no are equally likely. In 2.11 · 10¹² of them there are 91 or more yes. So the chance is 2.11 · 10¹²/(1.268 · 10³⁰) = 1.66 · 10⁻¹⁸.

(c) $$\tbinom{30{,}000{,}000}{2}$$ = 4.5 · 10¹⁴ pairs. Whether two pairs fail is not independent, since they may share a page. The union bound does not care: at most 4.5 · 10¹⁴ · 1.66 · 10⁻¹⁸ = 7.5 · 10⁻⁴. *Less than one in a thousand, for all pairs together.*

(d) 4.5 · 10¹⁴ · 2.23 · 10⁻¹⁰ = 100,000. Now this is not a chance any more but a number of cases. If all pairs were half alike, about 100,000 of them would be taken for copies. Half the work, and the promise is gone.

</details>

**What came out.** You have just rebuilt the sentence with which Broder justifies the 100:

> However even for the entire web it is unlikely (probability less than 0.1%) that any pair of documents that resembles less than 50% will be estimated as resembling more than 90%.

He gives no calculation. It is the union bound over all pairs. With it, each page needs only a sketch of a few hundred bytes. They sorted 30 million pages into groups, and 12.3 million of them had at least one copy or near relative (a resemblance of about 50 per cent was enough). Today the method is called *MinHash*. It is still used to remove copies from the texts with which language models are trained.

**Read closely.** Three places are worth a second look.

- He gives a formula for the chance that the estimate lies within ε of r. Under the sum stands s(r − ε) ≤ k ≤ s(r − ε). As printed, the sum has at most one term. The second minus must be a plus. *An interval with two equal ends is always worth a question.*
- "Resembles less than 50 per cent" is calculated with exactly ½. Is that allowed? Yes: with a smaller r, a share above 90 per cent is even less likely. It is the worst case, and he could have said so.
- The proof needs a truly random order. Nobody can write down a random order of all possible shingles. In practice a formula mixes them, and one hopes that it behaves like chance. He says openly that this is only imagined, and sends the reader to another paper.

**Four things for a reader.** First, translate a similarity into a set and count one small case by hand. Second, ask for every "with high probability": for one case, or for all cases together? Third, where many things can go wrong, look for the union bound, even if its name is not mentioned. Fourth, look for the place where "random" is claimed, and ask who throws the dice.

## In code

Optional. Nothing later depends on it.

The program compares the sum and the exact chance for the hostel, and then lets 20,000 months go by. Then it counts Galileo's 216 results.

```python
import itertools
import random


def at_least_one(p, n):
    """The chance that at least one of n independent things happens."""
    return 1 - (1 - p) ** n


def month(rooms=40, nights=30, p=0.001):
    """The number of false alarms in one month, drawn at random."""
    return sum(random.random() < p for _ in range(rooms * nights))


def three_dice():
    """How many of the 216 results give each sum."""
    count = {}
    for throw in itertools.product(range(1, 7), repeat=3):
        count[sum(throw)] = count.get(sum(throw), 0) + 1
    return count


if __name__ == "__main__":
    print("nights      sum    exact")
    for nights in (1, 7, 30, 365):
        n = 40 * nights
        print(f"{nights:6} {n * 0.001:8.3f} {at_least_one(0.001, n):8.4f}")

    random.seed(14)
    alarms = [month() for _ in range(20000)]
    some = sum(k > 0 for k in alarms) / len(alarms)
    print(f"months with an alarm {some:.3f}, ", end="")
    print(f"alarms per month {sum(alarms) / len(alarms):.3f}")

    count = three_dice()
    print("sum ", *(f"{s:3}" for s in range(3, 11)))
    print("ways", *(f"{count[s]:3}" for s in range(3, 11)))
```

It prints:

```text
nights      sum    exact
     1    0.040   0.0392
     7    0.280   0.2443
    30    1.200   0.6990
   365   14.600   1.0000
months with an alarm 0.699, alarms per month 1.195
sum    3   4   5   6   7   8   9  10
ways   1   3   6  10  15  21  25  27
```

**Your turn.** Test the claim of the paper. Put the shingles of the two rose texts into 20,000 random orders. How often is the first shingle of A also the first one of B? Do it for the sizes 1, 2 and 3.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def shingles(text, w):
    words = text.split()
    return {tuple(words[i:i + w]) for i in range(len(words) - w + 1)}


first = "a rose is a rose is a rose"
second = "a rose is a flower which is a rose"
random.seed(3)
for w in (1, 2, 3):
    a, b = shingles(first, w), shingles(second, w)
    every = sorted(a | b)
    same = 0
    for _ in range(20000):
        random.shuffle(every)
        place = {s: k for k, s in enumerate(every)}
        same += min(a, key=place.get) == min(b, key=place.get)
    share = len(a & b) / len(a | b)
    print(f"size {w}: counted {share:.4f}, drawn {same / 20000:.4f}")
```

```text
size 1: counted 0.6000, drawn 0.5990
size 2: counted 0.5000, drawn 0.5033
size 3: counted 0.4286, drawn 0.4256
```

</details>
