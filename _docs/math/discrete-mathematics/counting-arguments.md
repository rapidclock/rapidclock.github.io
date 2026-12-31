---
title: "Counting Arguments"
description: "Yrsa sells ten things at a flea market and may choose the prices. Anton bets that two people can always fill their baskets so that both pay exactly the same, whatever the price tags say. Anton is right, and has not even looked. This lesson is about proofs that only count: more things than boxes, one heap counted in two ways, and taking away too much and giving it back. You learn to choose the boxes yourself, to see when silence is not a no, and to prove that something exists before anybody has found it. With it you seat a cooking club, wait for the last figure in the cereal, split sixty nurses into two shifts by tossing coins, draw names for presents, and find order in any row of ten books. In the paper you count how many patterns a single artificial neuron can learn by heart, and find the point at which it can no longer do it."
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/reading-and-reasoning/contradiction-and-contrapositive/
  - /math/advanced-algebra/counting/
  - /math/discrete-mathematics/graphs/
next:
  - /math/discrete-mathematics/mixed-practice/
---

## The problem

Yrsa has a stall at the flea market with ten things on it. The prices are whole euros, two digits, from 10 to 99.

"I bet you a cake," says Anton. "Two people come to your stall, and each fills a basket. Nothing is in both baskets, of course. And both pay *exactly the same*. It always works, whatever prices you choose."

Yrsa thinks that this cannot be. There are so many different sums. Yrsa takes new price tags and writes the nastiest numbers that come to mind: 99, 98, 96, 93, 87, 79, 66, 53, 37, 12.

{% include figure.html name="ca-stall" caption="Ten things, prices chosen by Yrsa. Are there two baskets that cost the same?" %}

- Is Anton right for these prices?
- Is Anton right for *all* prices? There are more than ten billion billion ways to write ten price tags, and nobody has tried them.
- How can Anton be so sure without having seen a single tag?

## Building the idea

### Step 1: More baskets than prices

Do not look at the price tags. Count.

*How many baskets are there?* Each of the ten things is in the basket or not. That is $$2^{10} = 1{,}024$$ possibilities. The empty basket does not count, so 1,023.

*How much can a basket cost?* At least 10. And at most? If two things have the same price, Anton has won at once: one here, one there. So let all prices be different. Then the whole stall costs at most 99 + 98 + … + 90 = 945. So every basket costs something between 10 and 945. That is 936 different amounts.

Now imagine 936 boxes with the amounts written on them, and put each basket into the box with its amount. *1,023 baskets do not fit singly into 936 boxes.* In some box there are at least two.

{% include figure.html name="ca-boxes" caption="More baskets than boxes. Somewhere two must lie together." %}

You know this argument from [lesson 2.7](/math/reading-and-reasoning/contradiction-and-contrapositive/). It is called the **pigeonhole principle**: more pigeons than holes, so some hole has at least two.

We are nearly there. The two baskets may still have things in common, say a lamp. Take it out of both. Both become cheaper by the same amount, so they still cost the same. Go on until nothing is in both. Can one of them have become empty? Then the other one would also cost 0 euros, so it would be empty, too, and the two baskets would have been equal from the beginning. They were not.

*Anton is right for all prices, and has not looked at a single one.*

And Yrsa's tags? 99 against 87 + 12. There are 60 such pairs in all.

### Step 2: What the count does not say

The proof says that there are two baskets. It does not say *which*. Anton still has to find them, and the proof is of no help. There are 28,501 ways to choose two separate baskets from ten things, so a computer is through in no time. But take a thousand things, with prices of up to 298 digits. There are $$2^{1000}$$ baskets, more than $$10^{301}$$, and no basket costs more than $$10^{301}$$. So again two of them must cost the same. *This is certain, and nobody knows a method that would find them in a reasonable time.* (With a hundred things and prices of 28 digits the count works just as well. But there a computer can find a pair in seconds, with a clever method that does not try all baskets.)

To know that something is there, and to have it, are two different things.

Now turn it round. Yrsa sells only eight things. Then there are 255 baskets, and at most 755 amounts. There is a box for every basket. Does it follow that Yrsa can win?

No. It only follows that *this count does not decide it*. Here Yrsa can indeed win, but that has to be shown by an example: with 40, 60, 71, 77, 80, 82, 83 and 84 all 255 sums are different. And with nine things? 511 baskets, at most 846 amounts. The count is silent again. But this time Anton would win all the same. Somebody has searched by computer: if nine prices give only different sums, the dearest one is at least 161 euros.

> If there are more things than boxes, two *must* share. If there are fewer, they *may* share or not. **The silence of a count is not a no.**

{% include viz.html type="function-plot" family="baskets" caption="Each bar is a box: how many baskets cost exactly this amount? Choose how many things there are, how dear they may be, and draw new prices." %}

*Try it:* begin with ten things up to 99 euros and draw new prices as often as you like. There is always a bar of height 2 or more. Now take eight things. The count no longer forces anything, but you will have to draw for a long time before all bars have the height 1. With six things it happens about every third time. Then allow prices up to 500 euros. From how many things on does the *count* make it certain? (It may be certain earlier, as with the nine things above.)

### Step 3: You choose the boxes

At the stall the boxes were easy to see. Usually they are not there until somebody thinks of them. That is where the art lies.

Anton is a baker. In the morning seven trays stand in a row with 5, 3, 8, 2, 6, 4 and 9 rolls. A bag holds seven. "I can always take *some trays that stand next to each other* so that their rolls fill bags exactly," says Anton, "with nothing left over. Whatever lies on them."

What are the pigeons here? Seven trays, seven rolls in a bag. That fits nothing. So ask the other way round: *which two things would have to be equal so that Anton wins?*

Write down the running totals from the left: 5, 8, 16, 18, 24, 28, 37. Trays that stand next to each other are the *difference of two totals*. It fills bags exactly if it is a multiple of seven, that is, if both totals leave the same remainder. There they are, the boxes: the places on the dial of 7 from [lesson 19.2](/math/discrete-mathematics/modular-arithmetic/).

{% include figure.html name="ca-trays" caption="The running totals on the dial of 7. One of them stands at 0, and two stand at the same place." %}

There are seven totals. If one of them stands at 0, all trays up to there will do. If none does, seven totals share the six places 1 to 6. Two stand at the same place, and the trays between them will do. Here both happens: the first six trays have 28 rolls, and the last four have 21.

> Do not look for boxes. Ask which equality would help you, and make *that* the box.

### Step 4: Some box holds at least the average

"At least two" is only the smallest case. If N things lie in n boxes, a box holds N/n of them on average. *Not all boxes can be below the average.* So some box holds at least N/n, and since things come in whole numbers, one may round up.

In a town with 1,200,000 people, for example, nobody has more than 150,000 hairs on their head. That makes 150,001 boxes, from 0 on, and on average 7.99995 people in each. So somewhere there are at least *eight* people with exactly the same number of hairs.

The other direction is just as true and just as useful: some box holds *at most* the average. And here is the finest use of it. Suppose somebody makes a plan by tossing coins, and one calculates that such a plan has 0.9 mistakes on average. No plan has 0.9 mistakes. Some have more, so some must have fewer, and fewer than 0.9 is *none at all*. So there is a plan without a mistake. Nobody has seen it yet. In Problem 9 you find it.

### Step 5: One heap, counted twice

In Yrsa's town 240 children go to clubs. Each of them is in exactly three. On average a club has 18 children. How many clubs are there?

Think of a large table. Each child has a row, each club a column, and there is a cross where a child is in a club. *How many crosses are there?* Row by row: 240 · 3 = 720. Column by column: number of clubs times 18. It is the same heap of crosses. So there are 720/18 = 40 clubs. This is called **double counting**.

You used this in the last lesson, when the degrees added up to twice the lines. It works wherever things of two kinds belong to each other. And it works with "at least" and "at most", too: if every child is in *at least* three clubs and no club takes more than 20, there are at least 720/20 = 36 clubs.

It is also a lie detector. After a ball with as many men as women a newspaper asks around. The men say that they danced with 7 different women on average, the women with 4 different men. Think of the table: men in the rows, women in the columns, a cross for each pair that danced. With n men and n women it would have 7n crosses counted in one way and 4n in the other. *It is one table.* So somebody does not remember correctly, and you know this without having been there.

### Step 6: Take away too much, and give it back

Yrsa lives at a crossing and wants to record the blackbird outside the window. But there is a tram every second minute, a bus every third, and a lorry every fifth. All three have just gone by. *How many of the next 1,000 minutes are quiet?*

*Take the loud ones away.* A tram comes in 500 of the minutes, a bus in 333, a lorry in 200. Together that is 1,033, and 1,000 − 1,033 = −33. Certainly too much has been taken away. In minute 6 there is a tram *and* a bus. It was only one minute, and it was taken away twice.

*Give it back.* Tram and bus together come every sixth minute, 166 times. Tram and lorry come every tenth, 100 times. Bus and lorry come every fifteenth, 66 times. That gives 332 minutes back, and we stand at 299. Is that the answer? Look at minute 30. All three come. It was taken away three times, and given back three times, once for each pair. So it is still counted as quiet, and it is the loudest of all.

*Take it away once more.* That happens every thirtieth minute, 33 times. 299 − 33 = 266.

{% include figure.html name="ca-quiet" caption="Thirty minutes at the crossing. Below each minute stands its account: one, minus its marks, plus its pairs, minus its threes. Only the quiet minutes come out at 1." %}

*266 quiet minutes.* The rule behind it: take away everything with one fault, give back everything with two, take away everything with three, and so on. It is called **inclusion and exclusion**. For two or three sets you know it from [lesson 14.1](/math/probability-and-statistics/outcomes-events-and-the-rules-of-probability/).

## Where the formula comes from

**The principle with an average.** Suppose that each of n boxes holds at most k things. Then together they hold at most n · k. Turned round: *if there are more than n · k things, some box holds at least k + 1.* That is all. For k = 1 it is the pigeonhole principle.

**Inclusion and exclusion.** There is a heap of things, and there are n possible faults. We want to count the things without any fault. Let $$S_1$$ be the sum over all single faults: how many things have it? Let $$S_2$$ be the sum over all pairs of faults: how many have both? And so on. The claim is

$$\text{without fault} = \text{all} - S_1 + S_2 - S_3 + \dots$$

*Look at a single thing.* Suppose it has exactly m faults. How often is it counted on the right? Once in "all". In $$S_1$$ it is counted m times, in $$S_2$$ once for each pair of its faults, and in $$S_k$$ altogether $$\tbinom mk$$ times. So its account is

$$\begin{aligned} &1 - \binom m1 + \binom m2 - \binom m3 + \dots \\[4pt] &= (1-1)^m \end{aligned}$$

by the binomial theorem. If m is 1 or more, that is 0: things with faults cancel out, however many faults they have. If m is 0, it is 1. So exactly the things without a fault are left, each once. ∎

**What if you stop early?** Then the account of a thing with m faults is not 0. After the step with $$S_k$$ it stands at $$(-1)^k\tbinom{m-1}{k}$$. (For k = 1 it is 1 − m, and each further step gives the next one, by the rule of Pascal's triangle.) The sign is the same for *all* things. So if you stop after a minus, the result is too small or just right, and if you stop after a plus, it is too large or just right. That is very practical: *two neighbouring steps catch the truth between them.*

**When all faults are alike.** Often it does not matter *which* k faults one looks at, only how many. Say that $$N_k$$ things have k given faults (and perhaps others). There are $$\tbinom nk$$ ways to choose the k faults, so

$$\begin{aligned} &\text{without fault} \\[4pt] &= N_0 - \binom n1 N_1 + \binom n2 N_2 - \dots \end{aligned}$$

Here $$N_0$$ is the number of all things. You met such a case in Problem 11 of lesson 14.1: n people draw names, and nobody should draw their own. If k given people have their own names, the others can draw in (n − k)! ways, so $$\tbinom nk N_k = n!/k!$$. Hence the part of good draws is 1 − 1 + 1/2! − 1/3! + …, the beginning of the series for $$e^{-1}$$.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** What must be equal so that I have what I want? That is my box. Then I count: more things than boxes, so two share; or at least the average, rounded up. If there are too few things, I have learned nothing. If two kinds of things belong to each other, I think of a table with crosses and count it by rows and by columns. If I want the things without a fault, I take away the single faults, give back the pairs, take away the threes. And I check with one thing that has m faults: its account must come out at zero.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Nine people, three stoves

Selma runs a cooking club with nine people. On each evening there are three stoves, and three people cook at each. In the end everybody should have cooked with *everybody else*, and nobody wants to come more often than necessary.

**Asked.** The smallest number of evenings, and a plan.

**Plan.** First count, to find a number below which nothing can work. Then look for a plan that reaches it. The things to count are not people but *pairs*.

**Work.** There are $$\tbinom92 = 36$$ pairs of people. At a stove with three people there are 3 pairs, so on one evening 9 pairs cook together. So at least 36/9 = 4 evenings are needed.

*Do four suffice?* The count does not say. But it says something about how such a plan would have to look: four evenings have room for exactly 36 pairs, so no pair may ever meet twice. There is no slack at all. That helps with the search.

Write the nine people in a square.

{% include figure.html name="ca-cooks" caption="Rows, columns, and two kinds of slanting lines that come in again on the other side." %}

First evening: the rows. Second evening: the columns. For the third and fourth take the slanting lines, and if a line leaves the square, let it come in again on the other side, as on a dial of 3:

| evening | stove 1 | stove 2 | stove 3 |
| --- | --- | --- | --- |
| 1 | 1 2 3 | 4 5 6 | 7 8 9 |
| 2 | 1 4 7 | 2 5 8 | 3 6 9 |
| 3 | 1 6 8 | 2 4 9 | 3 5 7 |
| 4 | 1 5 9 | 2 6 7 | 3 4 8 |

*Does everybody meet everybody?* Here the count works for us a second time. There are 36 places for pairs in the plan and 36 pairs. If no pair meets twice, none can be missing. So it is enough to look for a pair that appears twice, and two different lines of this kind have at most one person in common. You can check it with person 1: 2 3, 4 7, 6 8, 5 9. All eight others, each once.

**Close.** Four evenings, and fewer is impossible. The proof has two halves: the count says "not below four", the plan says "four is possible". *One half without the other is worth little.* How little, you see with 36 people at tables of six. Everybody has 35 others to meet, five each evening, so seven evenings, and all divisions come out even. Yet there is no such plan. That was shown in 1901, by going through the cases by hand, after Euler had suspected something of the kind in 1782. A count that comes out even is not a yes.

### Example 2: Your move. The last figure in the cereal

In each packet of cereal there is one of six figures. All are equally frequent, and one cannot see from outside which one it is. Kilian's child wants all six.

- (a) How likely is it that after 12 packets the pirate is still missing? What do you get if you add this up for all six figures, and what does that number tell you?
- (b) How likely is it that after 12 packets all six are there?
- (c) How many packets are needed so that all six are there with a chance of at least 95 per cent?
- (d) Kilian buys that many and still has no astronaut. On the internet one reads that the astronaut is in only one packet out of a hundred, and the other five share the rest equally. How good was the chance really?

Try each part before you open it.

<details class="check" markdown="1">
<summary>Part (a): one figure is missing</summary>

Each packet is without the pirate with the chance 5/6, so all twelve are with the chance $$(5/6)^{12} = 0.1122$$.

Six times that is 0.6729. This is not the chance that something is missing. A collection in which two figures are missing is counted twice in it. So the true chance is smaller. We know only: *something is missing with a chance of at most 67 per cent*, so all are there with at least 33 per cent.

**Answer:** 0.112 for the pirate; the sum 0.673 is an upper limit for "something is missing".

**Close.** The first step of the method is already useful: it is a limit that costs one line.

</details>

<details class="check" markdown="1">
<summary>Part (b): all six</summary>

The faults are "figure i is missing". That k given figures are missing has the chance $$((6-k)/6)^{12}$$, and there are $$\tbinom6k$$ choices:

$$1 - 6\left(\tfrac56\right)^{12} + 15\left(\tfrac46\right)^{12} - 20\left(\tfrac36\right)^{12} + \dots$$

In numbers: 1 − 0.6729 + 0.1156 − 0.0049 = 0.4378. The further terms change nothing in the fourth place.

**Answer:** about 0.438.

**Check.** The steps give 1, then 0.3271, then 0.4427, then 0.4378. Too large, too small, too large, as it should be, and any two neighbours catch the truth between them.

**Close.** Twelve packets are twice as many as there are figures, and still something is missing more often than not.

</details>

<details class="check" markdown="1">
<summary>Part (c): 95 per cent</summary>

Begin with the first step alone. Something is missing with a chance of at most $$6\,(5/6)^N$$. That should be 0.05 or less:

$$N \ge \frac{\ln(6/0.05)}{\ln(6/5)} = \frac{4.787}{0.1823} = 26.3$$

So 27 packets are certainly enough. Are fewer enough? The first step could have been too strict. With the second term, 26 packets give 1 − 0.0524 + 0.0004 = 0.9480. That is too few. And 27 give 0.9566.

**Answer:** 27 packets.

**Close.** When the faults are rare, two at once are very rare. Then the first step alone is as good as the whole formula.

</details>

<details class="check" markdown="1">
<summary>Part (d): the astronaut</summary>

After 27 packets the astronaut is missing with the chance $$0.99^{27} = 0.762$$. One of the other five, each with 19.8 per cent, is missing with a chance of at most $$5\cdot 0.802^{27} = 0.013$$. So all six are there with a chance of about 0.23.

For 95 per cent one needs $$0.99^N \le 0.05$$, so N = 299 packets.

**Answer:** about 0.234 instead of 0.957; it would take 299 packets.

**Check.** The whole formula with unequal chances gives 0.2339.

**Close.** The formula with $$\tbinom6k$$ took for granted that all figures are equally frequent. The sum over the faults is still right when they are not, but then each fault must be calculated by itself. *And the rarest one decides nearly alone.*

</details>

You have now seen inclusion and exclusion from both sides: as an exact formula, and as a quick limit. In [lesson 14.4](/math/probability-and-statistics/expectation/) an album was filled *on average*. Here you know how sure you can be.

### Example 3: Off the usual path. Twelve medals

Tova organises a chess evening for twelve people. Everybody plays against whoever they like, but not twice against the same person. Tova has an idea for the end: twelve medals, one for "played against nobody", one for "played against one person", and so on up to eleven. The evening should be such that everybody gets a different medal.

**The wrong turn.** Tova counts, as in Step 1. "Twelve people. The possible numbers are 0, 1, 2, …, 11. That is twelve. As many boxes as people, so nobody *has to* share. The principle has nothing against it. So with a bit of planning it must work."

Tova plans. For an hour. There are always two with the same medal.

**What went wrong.** Two things at once. The first is the conclusion: the principle is silent, and Tova took its silence for a yes. The second is the count. If all twelve boxes are to be used, somebody must have played against nobody, *and* somebody against all eleven others, so also against the first one. That cannot be. The boxes 0 and 11 are never both in use.

**How to notice.** Test the boxes, not only their number. *Can all of them be full at the same time?* Try the smallest case. With two people the numbers are 0 and 1. If one has played, so has the other. So both have 0 or both have 1. It already fails there, and the reason is the same.

**The right way.** At any evening one of the two boxes 0 and 11 stays empty. So twelve people share at most eleven boxes, and two have the same number. *Always, whatever is played.*

And how close can one come? Number the people from 1 to 12, and let two of them play if their numbers add up to 13 or more. Then person 1 plays only against person 12, person 2 against 11 and 12, and so on:

| person | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| opponents | 1 | 2 | 3 | 4 | 5 | 6 |

| person | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- |
| opponents | 6 | 7 | 8 | 9 | 10 | 11 |

Only persons 6 and 7 share. So eleven different medals are possible, twelve are not.

**Close.** The same sentence holds for every group of two or more people: there are always two who know equally many others in the group. In the language of the last lesson: in every graph with at least two points, without loops and without double lines, two points have the same degree. And if somebody may play against the same person several times and *games* are counted, it is wrong: with three people who play 1, 2 and 0 games against each other the numbers are 1, 2 and 3. The box 0 and the largest box then no longer exclude each other.

## What people get wrong

**Reading silence as a no.** "There are fewer things than boxes, so all can be different." They can only if somebody shows how. *How to notice:* the sentence begins with "so it is possible", but there is no example.

**Hearing more than the count says.** Among 13 people two were born in the same month. That does not mean that somebody was born in *your* month, or that every month occurs, or that somewhere there are exactly two. *How to notice:* put all things into one single box. Is your sentence still true?

**Forgetting a box, or counting one that is never used.** From 10 to 99 there are 90 numbers, not 89. "0 hairs" is a box. And 0 and 11 opponents exclude each other. *How to notice:* count the boxes for a tiny case, one by one, and ask whether all could be full at once.

**Letting a thing lie in two boxes.** The principle needs each thing in exactly one box. If boxes overlap, as with "speaks French" and "speaks Spanish", the numbers in the boxes add up to more than there are things. *How to notice:* add up the boxes. Do you get the number of things?

**Adding what overlaps.** "30 per cent have no garden and 20 per cent no balcony, so 50 per cent lack something." It is at most 50 per cent, and at least 30. *How to notice:* could one and the same person be in both groups? Then the sum is a limit and not a number.

**Stopping in the middle and calling it the result.** After an odd number of steps inclusion and exclusion gives too little, after an even number too much. *How to notice:* give the next step as well. If the two agree in the places you need, you may stop.

**Believing that existence is a method.** The count promises two equal baskets and does not hand them over. In some cases nobody can. *How to notice:* ask "how would I find it?" If the only answer is "try everything", work out how long that takes before you promise anything.

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more. For each one ask first: *what are the things, and what are the boxes?*

### Warm-up

**1.** Four small questions. Say each time what the boxes are.

- (a) How many people must be in a hall so that two of them surely have the same initials (one letter for the first name, one for the last, 26 letters each)?
- (b) From cards with the numbers 1 to 100 you take some without looking. How many must you take so that two of them surely add up to 101?
- (c) Five glasses stand on a square table with sides of 2 metres. Show that two of them are at most 1.42 metres apart.
- (d) There are 500 people in a train with 8 coaches. What can you say for sure about the fullest coach, and what about the emptiest?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The boxes are the pairs of letters, 26 · 26 = 676. So 677 people. With 676 it could just go well.

(b) The boxes are the pairs that add up to 101: 1 and 100, 2 and 99, …, 50 and 51. That is 50 boxes, and each card lies in exactly one. So 51 cards.

(c) Divide the table into four squares with sides of 1 metre. Five glasses, four squares: two stand in the same one (a glass on a border is put into one of its squares). Within a small square no distance is larger than the diagonal, $$\sqrt2 = 1.414$$ metres.

(d) On average 62.5 people are in a coach. So the fullest has at least 63, the emptiest at most 62.

**Check.** For (b): the cards 1 to 50 are fifty cards, and no two of them add up to 101. So 50 are really not enough.

**Answer:** (a) 677. (b) 51. (c) Four squares with a diagonal of 1.414 m. (d) At least 63, and at most 62.

</details>

**2.** One heap, counted twice.

- (a) A theatre puts on 5 plays with 12 roles each. Every member of the company has exactly 4 roles. How many members are there?
- (b) In a tower with 20 floors each lift stops at only 6 of them. Every floor should be served by at least 3 lifts. How many lifts are needed at least?
- (c) A school has 360 pupils. Each takes 5 courses, and a course has 24 places. How many courses are needed at least?
- (d) From n people a team of any size is chosen, with one of them as captain. Count the teams in two ways, and so show that $$1\tbinom n1 + 2\tbinom n2 + \dots + n\tbinom nn = n\,2^{n-1}$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Count the crosses in the table of members and roles. There are 5 · 12 = 60 roles, and each has one cross. Each member has 4. So 60/4 = 15 members. (A table of members and *plays* would be the wrong one: whoever has two roles in one play would get only one cross there.)

(b) Crosses for "this lift stops at this floor": at least 20 · 3 = 60, and each lift has only 6. So at least 10 lifts. (Whether 10 suffice has to be shown by a plan. It works: let each lift serve six floors in a row, on a dial of 20, and begin with each lift two floors further on.)

(c) 360 · 5 = 1,800 places are needed, so at least 1,800/24 = 75 courses.

(d) *First the team, then the captain:* for each size k there are $$\tbinom nk$$ teams and k possible captains. *First the captain, then the team:* n captains, and each of the other n − 1 people is on the team or not. It is the same heap, so the two numbers are equal.

**Check.** n = 4: 1 · 4 + 2 · 6 + 3 · 4 + 4 · 1 = 32 and 4 · 2³ = 32. ✓

**Answer:** (a) 15. (b) At least 10. (c) At least 75. (d) Team first or captain first.

</details>

**3.** In [lesson 19.3](/math/discrete-mathematics/inverses-fermat-and-euler/) φ(n) was the number of numbers from 1 to n that are relatively prime to n. There it was found with two dials. Now find it by taking away and giving back.

- (a) Find φ(420) in this way. The primes in 420 are 2, 3, 5 and 7.
- (b) Multiply out $$\left(1-\tfrac12\right)\left(1-\tfrac13\right)\left(1-\tfrac15\right)$$ and compare with the steps for the quiet minutes in Step 6. What do you notice?
- (c) So how do you get φ(420) in one line?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Single faults: 420/2 + 420/3 + 420/5 + 420/7 = 210 + 140 + 84 + 60 = 494.

Pairs: 420/6 + 420/10 + 420/14 + 420/15 + 420/21 + 420/35 = 70 + 42 + 30 + 28 + 20 + 12 = 202.

Threes: 420/30 + 420/42 + 420/70 + 420/105 = 14 + 10 + 6 + 4 = 34.

All four: 420/210 = 2.

420 − 494 + 202 − 34 + 2 = 96.

(b) It gives 1 − ½ − ⅓ − ⅕ + 1/6 + 1/10 + 1/15 − 1/30. *These are exactly the steps*: take away three single parts, give back three pairs, take away one three. From each bracket one takes either the 1 or the fault, and each choice is one group of faults. The product does all steps at once.

(c) 420 · ½ · ⅔ · ⅘ · 6/7 = 96. This works because every division comes out even. For the 1,000 minutes it did not: 1,000 · 8/30 = 266.7, but there are 266.

**Check.** The table of dials gives φ(4)φ(3)φ(5)φ(7) = 2 · 2 · 4 · 6 = 96. ✓

**Answer:** (a) 96. (b) The terms of the product are the steps. (c) 420 · ½ · ⅔ · ⅘ · 6/7 = 96.

</details>

**4.** Seven different jobs at a village festival are given to three helpers. A helper may get several jobs.

- (a) In how many ways can this be done if nobody is to be without a job?
- (b) The jobs are given out by lot, each one separately. How likely is it that everybody has something to do?
- (c) Now the seven jobs are only to be put into three groups, none of them empty, and it does not matter who does which group. How many ways are there?
- (d) Someone calculates (a) differently: "First give each of the three one job, 7 · 6 · 5 ways. Then the other four jobs go anywhere, 3⁴ ways. That makes 17,010." There are only 3⁷ = 2,187 ways in all. Where is the mistake?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The faults are "helper i has nothing". They are all alike. If k given helpers have nothing, there are $$(3-k)^7$$ ways:

$$\begin{aligned} &3^7 - 3\cdot 2^7 + 3\cdot 1^7 - 0 \\ &= 2{,}187 - 384 + 3 = 1{,}806 \end{aligned}$$

(b) 1,806/2,187 = 0.826.

(c) Each division into three groups can be given to the three people in 3! = 6 ways. So 1,806/6 = 301.

(d) *The same result is counted several times.* If a helper ends up with three jobs, any of the three could have been "the first". So one and the same distribution turns up in many of the 17,010.

**Check.** Small case: three jobs for three helpers. The formula gives 27 − 24 + 3 = 6 = 3!. ✓

**Answer:** (a) 1,806. (b) 0.826. (c) 301. (d) The "first job" of a person is not fixed, so most ways are counted several times.

</details>

**5.** True or false? Give a reason or a counterexample.

- (a) Among 8 whole numbers there are always two whose difference is a multiple of 7.
- (b) If 20 things lie in 6 boxes, some box holds exactly 4.
- (c) If 20 things lie in 6 boxes, some box holds at most 3.
- (d) In a club each member has exactly 3 tasks, and each task is done by exactly 4 members. Such a club can have 22 members.
- (e) If plans made by lot have 0.4 mistakes on average, at least 60 per cent of them have none.
- (f) If plans made by lot have 1.3 mistakes on average, there is no plan without a mistake.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. The boxes are the seven places on the dial of 7. Two of the eight numbers stand at the same place.

(b) False. All 20 may lie in one box. *At least* 4 is right.

(c) True. The average is 3.33, and some box is not above it.

(d) False. The crosses would be 22 · 3 = 66, and 66 is not a multiple of 4.

(e) True. Each plan with a mistake contributes at least 1 to the sum. If more than 40 per cent had a mistake, the average would be above 0.4.

(f) False. Half of them could have no mistake and the other half 2.6 on average. The count is silent, and its silence is not a no.

**Answer:** (a) True. (b) False. (c) True. (d) False. (e) True. (f) False.

</details>

### In the wild

**6.** Juna writes a program that tidies up photo collections. For each photo it calculates a fingerprint, a number of fixed length. If two photos have the same fingerprint, it deletes one.

- (a) A photo has millions of bits, a fingerprint 128. Prove that there are two different photos with the same fingerprint. Is the program therefore useless?
- (b) An older version used fingerprints of 32 bits. A customer has 200,000 different photos. How many pairs with the same fingerprint are to be expected?
- (c) The same with 128 bits.
- (d) How many bits are needed so that among a billion photos one expects less than a millionth of a pair?
- (e) All of this takes for granted that fingerprints behave like numbers drawn by lot. When is that dangerous?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Things: the photos. Boxes: the fingerprints. In (a) *all possible* photos count, in (b) to (d) only those that somebody really has.

(a) There are far more than $$2^{128}$$ possible photos and only $$2^{128}$$ fingerprints. So two photos share one, and there are even gigantic numbers of such pairs. But the proof does not say that anybody will ever *meet* such a pair. To judge the program one has to calculate what happens with the photos that exist.

(b) There are $$\tbinom{200{,}000}{2} \approx 2.0\cdot10^{10}$$ pairs, and each agrees with the chance $$1/2^{32}$$, where $$2^{32} = 4.29\cdot10^9$$. So about 4.7 pairs. *Several photos are gone for ever, and nobody gets a message.*

(c) $$2\cdot10^{10}/2^{128} = 5.9\cdot10^{-29}$$. That will not happen.

(d) A billion photos have $$5\cdot10^{17}$$ pairs. So $$5\cdot10^{17}/2^b \le 10^{-6}$$, hence $$2^b \ge 5\cdot10^{23}$$, and $$b \ge 78.7$$. So 79 bits.

(e) If somebody *wants* a collision. Chance does not look for the bad case, people do. For MD5, a well-known fingerprint with 128 bits, one can today make two different files with the same fingerprint on an ordinary computer in a short time. For tidying up holiday photos that hardly matters. For checking a signature it does.

**Check.** 10 more bits make the expected number about a thousand times smaller. From 32 to 128 bits: $$4.7/2^{96} = 5.9\cdot10^{-29}$$. ✓

**Answer:** (a) More photos than fingerprints; but existing is not meeting. (b) About 4.7. (c) $$5.9\cdot10^{-29}$$. (d) 79 bits. (e) When somebody looks for collisions on purpose.

</details>

**7.** Three couples draw names for presents. Nobody should have to give to themselves *or to their own partner*. All six names are in the hat, and if something is wrong, the whole draw is repeated.

- (a) Make a table: six rows for those who draw, six columns for the names. Which fields are forbidden? What does a draw look like in the table?
- (b) How many of the 720 draws are good?
- (c) How many draws are needed on average until one is good?
- (d) Pia thinks this is too slow. "Whoever draws a forbidden name just puts it back and draws another." Show that this can get stuck.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A fault is a forbidden field that is used. We want the draws without a fault: take away, give back.

{% include figure.html name="ca-couples" caption="Six rows, six names. The filled fields are forbidden." %}

(a) The forbidden fields are three blocks of 2 by 2, one for each couple. A draw uses exactly one field in each row and in each column.

(b) We need the number of ways to choose k forbidden fields so that no two lie in the same row or column. In *one* block: 1 way for none, 4 for one, 2 for two (the diagonals). Three blocks together:

$$\begin{aligned} (1 + 4x + 2x^2)^3 = {}& 1 + 12x + 54x^2 \\ & {}+ 112x^3 + 108x^4 \\ & {}+ 48x^5 + 8x^6 \end{aligned}$$

If k fields are fixed, the other 6 − k people can draw in (6 − k)! ways:

| k | ways | rest | step | sum |
| --- | --- | --- | --- | --- |
| 0 | 1 | 720 | +720 | 720 |
| 1 | 12 | 120 | −1,440 | −720 |
| 2 | 54 | 24 | +1,296 | 576 |
| 3 | 112 | 6 | −672 | −96 |
| 4 | 108 | 2 | +216 | 120 |
| 5 | 48 | 1 | −48 | 72 |
| 6 | 8 | 1 | +8 | 80 |

80 good draws.

(c) The chance is 80/720 = 1/9. So 9 draws on average.

(d) Call the couples A, B and C. The two As draw the two Bs, the two Bs draw the two As. All allowed. Now only the two C names are left in the hat, and only the two Cs have to draw. And even if it does not get stuck, the 80 good draws are no longer equally likely.

**Check.** Count directly. The two As draw both Bs (2 ways): then the Cs must draw the As (2) and the Bs the Cs (2), which is 8. They draw both Cs: 8 again. They draw one B and one C: 8 ways. Then the B that is left can only go to a C (2 choices), the C that is left only to a B (2), and the two As are shared by the remaining two people (2): 8 · 8 = 64. Together 80. ✓

**Answer:** (a) Three blocks of 2 by 2. (b) 80. (c) 9. (d) The As draw the Bs, the Bs draw the As, and the Cs are left with themselves.

</details>

**8.** Nils is looking for a flat. A website lists 200. Of these 70 per cent have a balcony, 75 per cent a lift, 80 per cent a bathtub and 85 per cent a cellar. Nils wants all four.

- (a) How many flats with all four are there at least? *Hint: add up what is lacking.*
- (b) Show that it can really be so few.
- (c) How many are there at most?
- (d) A friend multiplies: 0.7 · 0.75 · 0.8 · 0.85 = 0.357, so about 71 flats. What does the friend take for granted? Is it likely?
- (e) Now Nils also wants a garden, which 85 per cent have. What does the method of (a) say?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "At least, whatever the overlaps are" is the first step of taking away.

(a) There is no balcony in 30 per cent, no lift in 25, no tub in 20, no cellar in 15. Even if nothing overlaps, at most 90 per cent lack something. So at least 10 per cent have everything: 20 flats.

(b) Number the flats. Let 1 to 60 have no balcony, 61 to 110 no lift, 111 to 150 no tub, 151 to 180 no cellar. All percentages are right, and exactly 181 to 200 have everything.

(c) At most as many as have the rarest thing: 70 per cent, 140 flats. This happens if the flats without a lift, tub or cellar are all among those without a balcony.

(d) That the four things are independent. In real houses they are not: a new building tends to have both lift and balcony. *Then there are probably more than 71.* The numbers alone allow everything from 20 to 140.

(e) The lacks add up to 105 per cent. So at least −5 per cent have everything. That says nothing. It can be zero, but it can also be 140 flats.

**Check.** For two wishes the method gives 70 + 75 − 100 = 45 per cent, and the usual formula for two overlapping groups says the same. ✓

**Answer:** (a) 20. (b) Lay the lacks one after the other. (c) 140. (d) Independence; hardly. (e) Nothing.

</details>

(A puzzle of this kind, with the same four percentages, is in Lewis Carroll's book "A Tangled Tale" of 1885.)

**9.** A hospital has sixty nurses. For each of 500 kinds of emergency there is a list with the ten nurses who are trained for it. Zoe is to divide the sixty into two shifts so that in *each* shift there is somebody from *each* list. The 500 lists overlap wildly, and Zoe has no idea where to begin.

- (a) Toss a coin for each nurse. How likely is it that a given list ends up completely in one shift?
- (b) How many such bad lists are to be expected? What follows?
- (c) Now Zoe knows that a plan exists. How can it be found? How many attempts will be needed at most on average?
- (d) Both shifts should have exactly 30 nurses. Does the argument still work?
- (e) Next year there are 600 lists. What do the coins say, and what do you do?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Is there a plan at all?" and many conditions that overlap. *Take one by lot and count the mistakes on average.*

(a) All ten in the first shift: $$1/2^{10}$$. All ten in the second: the same. Together 2/1,024 = 1/512.

(b) On average 500/512 = 0.977 bad lists. A plan has a whole number of bad lists. If each plan had at least one, the average would be at least 1. So *there is a plan with none*. How the lists overlap was not used anywhere, since averages may always be added.

(c) Toss coins, and check the 500 lists. A computer does that in a moment. A plan has a mistake with a chance of at most 0.977, so it is good with a chance of at least 0.023. That means at most 512/12, so about 43 attempts on average. *Here the proof of existence is a method as well*, because a plan is easy to check.

(d) Choose 30 of the 60 by lot. All ten nurses of a list are in the first shift with the chance

$$\frac{30\cdot29\cdots21}{60\cdot59\cdots51} = 0.000399$$

Twice that is 0.0008, and times 500 it is 0.40. So such plans exist, too, and at least 60 per cent of all attempts succeed.

(e) With coins: 600/512 = 1.17. The count is silent. But with shifts of equal size it is 600 · 0.0008 = 0.48, and that is less than 1. So there is a plan. *When a count is silent, change what you draw.*

**Check.** In (d) the chance is smaller than with coins. It has to be: once nine nurses of a list are in the first shift, only 21 of its 30 places are left for the tenth, among 51 people. ✓

**Answer:** (a) 1/512. (b) 0.977, so a plan without a bad list exists. (c) Toss and check, at most about 43 times on average. (d) Yes, 0.40. (e) Coins say nothing, equal shifts give 0.48.

</details>

**10.** Wanda practises the cello for a competition: thirty days, every day at least one hour, always whole hours, and 45 hours in all.

- (a) Show that there are some days in a row on which Wanda practises exactly 14 hours in total. *Hint: take the running totals, and the same totals plus 14.*
- (b) The same argument with 15 hours. What happens?
- (c) Try other boxes for 15: put a running total into the box of its place on the dial of 15. Include the total 0 before the first day. How many totals may lie in one box if no two of them differ by exactly 15?
- (d) What about 31 hours?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Some in a row" means a difference of two running totals, as with the trays.

(a) The totals after each day are $$t_1 < t_2 < \dots < t_{30} = 45$$. Look at the thirty numbers $$t_i$$ and the thirty numbers $$t_i + 14$$. That is 60 numbers, all between 1 and 59. So two are equal. The $$t_i$$ are all different, and so are the $$t_i + 14$$. So there is a pair with $$t_i = t_j + 14$$, and from day j + 1 to day i Wanda practises exactly 14 hours.

(b) Now 60 numbers lie between 1 and 60. They fit. *The argument is silent.*

(c) With the total 0 there are 31 totals, from 0 to 45. In the box of place 0 the numbers 0, 15, 30 and 45 are possible, in the box of place 7, for example, 7, 22 and 37. If no two of them may be neighbours, at most two of them can be there, in every box. So 15 boxes hold at most 30 totals. There are 31. So two of them do differ by 15. *It is certain after all. Only the boxes were badly chosen.*

(d) Here Wanda can avoid it: one hour on each of the first 13 days, two on the 14th, one on each of the next 15, and 15 hours on the last day. The totals are 0 to 13, 15 to 30, and 45. No two differ by 31. (With the method of (c) one can show that every number from 1 to 30 is certain. The program below checks it.)

**Check.** In (d): 13 + 2 + 15 + 15 = 45 hours on 13 + 1 + 15 + 1 = 30 days. ✓

**Answer:** (a) 60 numbers up to 59. (b) It is silent. (c) At most two, so at most 30 in all, but there are 31. (d) It can be avoided.

</details>

### Stretch

**11.** Six people are at Vito's party. Any two of them know each other or do not.

- (a) Show that there are three who all know each other, or three of whom no two know each other. *Hint: take one person and look at the other five.*
- (b) Show that with five people this can fail.
- (c) Show that with six people there are always at least *two* such threes. *Hint: count the corners. A corner is a person together with two others, of whom they know exactly one.*
- (d) Give a party with exactly two.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Take Vito. Of the other five Vito knows at least three, or does not know at least three (some box has at least the average, 2.5). Suppose Vito knows three. If two of these know each other, they are a three together with Vito. If no two of them do, these three are strangers to one another. The other case goes the same way, with the roles exchanged.

{% include figure.html name="ca-party" caption="Five people in a ring. Solid: they know each other. Dashed: they do not. Neither kind of line closes a triangle." %}

(b) Let five people sit in a circle, and let each know exactly the two neighbours. Three who all know each other would be a ring of length 3 in a ring of length 5: there is none. The strangers form a ring of five as well (each knows two and does not know two).

(c) There are $$\tbinom63 = 20$$ threes. Call a three *mixed* if it is not of the kind we look for. Look at the corners. A person who knows r of the five others has r(5 − r) corners with one known and one unknown person. That is 0, 4 or 6, so at most 6. So there are at most 36 corners in all. Now from the other side: a mixed three has exactly two such corners. (If exactly one pair knows each other, these are the corners at the two people of this pair, and in the same way if exactly one pair does not.) So there are at most 36/2 = 18 mixed threes, and at least 20 − 18 = 2 of the kind we look for.

(d) Two groups of three. Within a group everybody knows everybody, and between the groups nobody. Each group is one such three. Any other three has two people from one group and one from the other, and is mixed.

**Check.** In (d) every person knows 2 and does not know 3, which is 6 corners each, so 36: the limit is reached. ✓

**Answer:** (a) At least three of the five on one side. (b) The ring of five. (c) At most 36 corners, two for each mixed three, so at most 18 mixed. (d) Two groups of three.

</details>

**12.** Runa's class has n pupils and n seats, and once a month the seats are drawn by lot. Let D(n) be the number of ways in which *nobody* gets their old seat. (Such a new order is called a **derangement**.)

- (a) Show without inclusion and exclusion that D(n) = (n − 1)(D(n − 1) + D(n − 2)). *Hint: the first pupil gets the seat of pupil k. Does k get the first pupil's seat or not?*
- (b) Calculate D(1) to D(8), beginning with D(1) = 0 and D(2) = 1.
- (c) In how many ways do exactly j pupils keep their seat? What becomes of the chance for large n?
- (d) How many pupils keep their seat on average? Count one heap in two ways.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The first pupil gets the seat of somebody else, k. There are n − 1 choices. *Case 1:* k gets the first pupil's seat. The two have exchanged, and the other n − 2 have to avoid their old seats: D(n − 2) ways. *Case 2:* k does not get it. Then n − 1 people are left (all except the first), and n − 1 seats (all except that of k). Each has exactly one seat that is not allowed: the others their old one, and k that of the first pupil. That is the old problem with n − 1 people: D(n − 1) ways.

(b) Step by step:

$$\begin{aligned} D(3) &= 2\,(1 + 0) = 2 \\ D(4) &= 3\,(2 + 1) = 9 \\ D(5) &= 4\,(9 + 2) = 44 \\ D(6) &= 5\,(44 + 9) = 265 \\ D(7) &= 6\,(265 + 44) = 1{,}854 \\ D(8) &= 7\,(1{,}854 + 265) = 14{,}833 \end{aligned}$$

(c) Choose the j who stay, and let the others all move: $$\tbinom nj D(n-j)$$ ways. (For j = n nobody is left to move, and that can be done in one way, so D(0) = 1.) Divided by n! this is $$\tfrac{1}{j!}\cdot\tfrac{D(n-j)}{(n-j)!}$$, and the second factor tends to 1/e. So the chance for j is nearly $$\tfrac{e^{-1}}{j!}$$: 0.368 for none, 0.368 for one, 0.184 for two, 0.061 for three. That is the Poisson distribution with the mean 1. *Many small chances, almost independent, lead to it again.*

(d) Table with a row for each of the n! ways, a column for each pupil, and a cross for "keeps the seat". Each column has (n − 1)! crosses, so there are n · (n − 1)! = n! in all. On average one in each row. *Exactly one, for every n.*

**Check.** For n = 5 the numbers from j = 0 to 5 are 44, 45, 20, 10, 0, 1. Together 120 = 5!. ✓ And exactly four can never stay: where would the fifth go?

**Answer:** (a) Exchange or not. (b) 0, 1, 2, 9, 44, 265, 1,854, 14,833. (c) $$\tbinom nj D(n-j)$$, chance about $$e^{-1}/j!$$. (d) One.

</details>

**13.** On Oskar's shelf stand ten books, all of different heights, in any order.

{% include figure.html name="ca-books" caption="Ten books as they happen to stand. Are there four from left to right that become taller each time, or four that become shorter? They need not stand side by side." %}

- (a) For the row in the picture, find four that rise or four that fall.
- (b) Give each book two numbers: how long is the longest rising selection that ends with it, and how long the longest falling one? Show that no two books have the same pair of numbers.
- (c) Conclude that there are always four rising or four falling, whatever the order. Give a row of nine books for which it is not so.
- (d) Take 101 readings in the order in which they were made. What do you know for sure? Somebody shows you eleven of them that rise steadily, and calls it a trend. What do you say?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From left to right the heights are 24, 17, 30, 21, 19, 27, 15, 22, 32, 20. For example 17, 21, 27, 32 rise. (And 24, 21, 19, 15 fall.)

(b) Take two books, one to the left of the other. If the right one is taller, any rising selection that ends with the left one can be continued by it. So its first number is larger. If it is shorter, its second number is larger in the same way. *In each case the pairs differ.*

(c) Suppose there were neither four rising nor four falling. Then both numbers would be 1, 2 or 3 for each book. That is only 3 · 3 = 9 pairs, and ten books would need ten different ones. So it cannot be.

Nine books can avoid it, with three falling groups, each taller than the one before: 3, 2, 1, 6, 5, 4, 9, 8, 7.

(d) With 101 = 10 · 10 + 1 readings there are always eleven that rise or eleven that fall, in *any* row, also in one from a table of random numbers. So the eleven prove nothing. *Whoever may choose from 101 readings always finds eleven that rise or eleven that fall.* The theorem does not promise which of the two. But if the readings are nothing but chance, a rise of eleven is practically always there: a computer that shuffles 101 numbers again and again finds a longest rise of about 17 on average. Ask for the other ninety.

**Check.** The pairs for 3, 2, 1, 6, 5, 4, 9, 8, 7 are (1, 1), (1, 2), (1, 3), (2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (3, 3). All nine boxes are used exactly once. ✓

**Answer:** (a) 17, 21, 27, 32. (b) The right one of two has a larger first or a larger second number. (c) Ten books, nine pairs; 3, 2, 1, 6, 5, 4, 9, 8, 7. (d) Eleven rising or eleven falling are always there, so they are no sign of a trend.

</details>

The statement of Problem 13 was proved in 1935 by Paul Erdős and George Szekeres. The proof with the two numbers is from Abraham Seidenberg, 1959.

## In a paper

Thomas M. Cover, "Geometrical and Statistical Properties of Systems of Linear Inequalities with Applications in Pattern Recognition", *IEEE Transactions on Electronic Computers*, volume EC-14, June 1965, pages 326 to 334.

**The task.** In the early sixties people built machines that learned to sort pictures. The heart of such a machine is what the paper calls a linear threshold device, and what today is called an artificial neuron. A picture comes as a list of d numbers. The device multiplies each by a weight of its own and adds. If the sum is positive it says "yes", if it is negative "no". Learning means turning the d weights until the answers are right.

Now somebody shows such a machine 150 pictures with the right answers, and after a while it gets all 150 right. *Has it understood anything?* Or has it only learned them by heart? To judge that, one must know how much a device with d weights can learn by heart at all. The answer is a count.

**The idea.** Do not look at the pictures. Take N of them, in any position. There are $$2^N$$ ways to write "yes" or "no" under them. *How many of these can the device produce, if the weights may be anything?* Cover calls this number C(N, d).

To see it, take points in the plane and separate them with a line, yes on one side, no on the other. A line has three weights: $$w_1x + w_2y + w_3 > 0$$. So that is d = 3. (The third is multiplied by a 1 that is the same for all points.) If a line can do it, the labelling is called **linearly separable**.

{% include figure.html name="ca-cover" caption="Four points and a line. Of the 16 ways to label them, 14 can be made with a line. In the last picture no line does it." %}

**Count along.** Suppose the count for N points is done. Now a new point comes. Take any labelling of the old points that some line can make. The line can be drawn so that it misses the new point, so the new one gets a label as well. The question is only whether it can get *either* label. The paper's Lemma 1 says when: exactly if one of the lines that make the old labelling can be drawn *through the new point*. Then a tiny shift one way gives it "yes", and a tiny shift the other way "no".

{% include figure.html name="ca-swing" caption="A line that sorts the old points and runs through the new one. A small shift decides which label the new point gets." %}

How many labellings of the old points have such a line? A line that must go through a given point has one freedom less: it can only turn about this point. So there are as many as with d − 1 weights. In the plane you can count them. Turn the line once all the way round the new point. It passes over each of the N old points twice, and each time one label changes. That makes 2N labellings, and 2N is also what the rule gives for two weights. Hence

$$C(N+1, d) = C(N, d) + C(N, d-1)$$

with C(1, d) = 2 and C(N, 0) = 0. This is the rule of Pascal's triangle, with another beginning. It does not matter where the points are, as long as they are in **general position**. In the plane this means that no three lie on a line. For d weights it means that any d of the lists of numbers are linearly independent.

**Work it.** Four steps. Do each one before you open it.

- (a) Make a table of C(N, d) for N up to 6 and d up to 4. Which two of the sixteen labellings of four points are missing for d = 3?
- (b) Show that $$C(N,d) = 2\left[\tbinom{N-1}{0} + \tbinom{N-1}{1} + \dots + \tbinom{N-1}{d-1}\right]$$. Suppose the labels are given by tossing coins. What has the chance P(N, d) that the device can learn them to do with *another* series of coin tosses? What is P(2d, d)?
- (c) A device with 100 weights has learned 150 pictures without a mistake. Another one with 100 weights has learned 300. What do you think of each?
- (d) Ten points in the plane have been sorted with a line. Let each labelling that a line can make be equally likely. An eleventh point comes. How likely is it that the ten do not settle its label?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each number is the one above it plus the one above on the left.

| N | d = 1 | d = 2 | d = 3 | d = 4 |
| --- | --- | --- | --- | --- |
| 1 | 2 | 2 | 2 | 2 |
| 2 | 2 | 4 | 4 | 4 |
| 3 | 2 | 6 | 8 | 8 |
| 4 | 2 | 8 | 14 | 16 |
| 5 | 2 | 10 | 22 | 30 |
| 6 | 2 | 12 | 32 | 52 |

If the four points are the corners of a square, the two missing ones are "yes" on one diagonal and "no" on the other, and the reverse. (If one point lies inside the triangle of the other three, the inner one against the three outer ones is missing, and the reverse. Different labellings, the same number.)

(b) For N = 1 the formula gives 2. And the step fits: $$\tbinom{N}{k} = \tbinom{N-1}{k} + \tbinom{N-1}{k-1}$$, added up for k from 0 to d − 1, gives exactly the rule. Now divide by $$2^N$$:

$$P(N,d) = \frac{1}{2^{N-1}}\left[\tbinom{N-1}{0} + \dots + \tbinom{N-1}{d-1}\right]$$

*That is the chance that N − 1 tosses of a coin show at most d − 1 heads.* For N = 2d there are 2d − 1 tosses. Either there are at most d − 1 heads, or at most d − 1 tails, never both and never neither. So by symmetry P(2d, d) = ½, for every d.

(c) With 150 random labels: 149 tosses, at most 99 heads. On average there would be 74.5, with a spread of 6.1. So this is nearly certain, 0.99998. *The device could have learned almost any 150 labels, even nonsense.* So its success proves nothing. With 300 labels: 299 tosses and at most 99 heads, where 149.5 are to be expected, with a spread of 8.6. The chance is 2.6 · 10⁻⁹. Random labels it could not have learned. So there must be a connection between these pictures and their labels.

(d) The label is open exactly if a line that sorts the ten can pass through the eleventh. That holds for C(10, 2) of the C(10, 3) labellings, so 20 of 92. That is 5/23 = 0.217.

**Check.** For d = 3 the table is N² − N + 2: 4, 8, 14, 22, 32. ✓ And below, the program lays a line through each pair of random points and really counts.

**Answer:** (a) The two diagonals. (b) At most d − 1 heads in N − 1 tosses; ½. (c) 150: worth nothing, 300: remarkable. (d) 5/23.

</details>

**What came out.** For large d there is a sharp edge at N = 2d. A little below it almost every labelling can be learned, a little above it almost none.

{% include figure.html name="ca-edge" caption="The chance that random labels can be learned. The more weights, the steeper the fall at two points per weight." %}

The largest number of random labels that can be learned is on average exactly 2d. In the words of the paper: a linear threshold device has "an information storage capacity" of "two patterns per variable weight". It says how many examples such a machine must have learned before its success means something.

**Read closely.** Three things.

*First, 2d or 2(d − 1)?* Some pictures matter more than others: those which alone already force the border, so that all others could be forgotten. The paper finds for their average number the formula $$2N\,C(N-1, d-1)/C(N, d)$$, and says at the end that it "tends to 2d as the number of consistent inequalities tends to infinity". Try the smallest case, d = 2. Then C(N, 2) = 2N and C(N − 1, 1) = 2, so the formula gives 2N · 2/(2N) = 2. *Not 4, but 2, for every N.* And one can see why: with two weights the border is a line that can only turn about the origin. It turns to the left until it meets a picture, and to the right until it meets another one. These two hold it. For d = 3 the formula tends to 4, and in general to 2(d − 1). The paper's own calculation is right. It lets N and d grow *together*, and shows that the ratio to 2d goes to 1. There a missing 2 no longer counts. Only the sentence in words has turned this into something else.

*Second, a right number with a wrong name.* For five points in the plane the paper gives C(5, 3) = 22 for lines, C(5, 4) = 30 for circles and C(5, 5) = 32 for curves of second degree. According to its own table such a curve has 6 weights and not 5 (for x², xy, y², x, y and 1). It should be C(5, 6). That is also 32, because with five points everything is possible in both cases. So nobody stumbles over it, except someone who does the count again.

*Third, what "random" means here.* The labels are tossed, not the pictures. This is the right question for "learned by heart". Real labels are not tossed: a picture of a cat is called a cat for a reason. So a device may well sort many more than 2d real pictures. *That is not against the theorem. It is exactly the sign that there was something to learn.*

**Four things for a reader.**

- When a paper says "tends to", ask what grows and what stays fixed. Then put in the smallest value of what stays fixed.
- When you see a sum of binomial coefficients over a power of 2, look for a series of coin tosses. Then mean and spread tell you at a glance what the formula does.
- When a machine gets everything right, ask how much it could have learned by heart. Today's networks often have far more weights than examples. Then no count can rule out learning by heart, and only new examples tell.
- When a number is independent of the position of the points, ask for the condition in small print. Here it is "general position". With three points on one line there are only 6 labellings instead of 8.

## In code

Optional. Nothing later depends on it. The first table compares the rule with a real count: for random points in the plane the program lays a line through each pair. The second one shows the edge at two points per weight. And the last lines finish Problem 10.

```python
"""Counting what can be sorted, and boxes for running totals."""
import random
from itertools import combinations


def sortable(points, weights):
    """Labellings of points in general position that a device can make.

    A new point adds the labellings with a border right through it.
    """
    row = [0] + [2] * weights
    for _ in range(points - 1):
        row = [0] + [row[d] + row[d - 1] for d in range(1, weights + 1)]
    return row[weights]


def by_lines(dots):
    """All labellings of points in the plane that a line can make.

    Lay a line through each pair. All others are left or right of it.
    A tiny turn or shift gives the two points on it any labels.
    """
    found = set()
    for i, j in combinations(range(len(dots)), 2):
        (ax, ay), (bx, by) = dots[i], dots[j]
        side = [(bx - ax) * (y - ay) - (by - ay) * (x - ax) > 0
                for x, y in dots]
        for first in (False, True):
            for second in (False, True):
                side[i], side[j] = first, second
                found.add(tuple(side))
                found.add(tuple(not s for s in side))
    return len(found)


def roomy(step, total):
    """How many numbers from 0 to total fit, no two of them step apart."""
    return sum((len(range(place, total + 1, step)) + 1) // 2
               for place in range(step))


def main():
    random.seed(1908)
    print("points  weights 1    2    3    4    5   by lines   all")
    for n in range(2, 9):
        dots = [(random.random(), random.random()) for _ in range(n)]
        row = "".join(f"{sortable(n, d):5d}" for d in range(1, 6))
        print(f"{n:6d}      {row}{by_lines(dots):11d}{2 ** n:6d}")
    print()
    print("chance that random labels can be learned")
    print("points per weight    1.0    1.5    2.0    2.5    3.0")
    for d in (4, 20, 100):
        chances = [sortable(n * d // 2, d) / 2 ** (n * d // 2)
                   for n in range(2, 7)]
        print(f"{d:4d} weights     "
              + "".join(f"{c:7.4f}" for c in chances))
    print()
    sure = [k for k in range(1, 46) if roomy(k, 45) < 31]
    print("30 days, 45 hours: a stretch of k hours is certain for")
    print(f"k = {sure[0]} to {sure[-1]}, that is {len(sure)} values")


if __name__ == "__main__":
    main()
```

It prints:

```text
points  weights 1    2    3    4    5   by lines   all
     2          2    4    4    4    4          4     4
     3          2    6    8    8    8          8     8
     4          2    8   14   16   16         14    16
     5          2   10   22   30   32         22    32
     6          2   12   32   52   62         32    64
     7          2   14   44   84  114         44   128
     8          2   16   58  128  198         58   256

chance that random labels can be learned
points per weight    1.0    1.5    2.0    2.5    3.0
   4 weights      1.0000 0.8125 0.5000 0.2539 0.1133
  20 weights      1.0000 0.9693 0.5000 0.0762 0.0043
 100 weights      1.0000 1.0000 0.5000 0.0007 0.0000

30 days, 45 hours: a stretch of k hours is certain for
k = 1 to 30, that is 30 values
```

The column "by lines" agrees with the column for three weights in every row. That the points were random does not matter, and you may check it with others.

**Your turn.** Back to the flea market. Write a function that sorts all baskets into boxes by what they cost. Find two equal baskets for Yrsa's ten prices. Then let the program draw prices from 10 to 99 at random, for 4 to 10 things, and count how often *all* baskets have different prices.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.


def baskets(prices):
    """All baskets, sorted into boxes by what they cost."""
    boxes = {}
    for size in range(1, len(prices) + 1):
        for basket in combinations(sorted(prices), size):
            boxes.setdefault(sum(basket), []).append(basket)
    return boxes


tags = [99, 98, 96, 93, 87, 79, 66, 53, 37, 12]
boxes = baskets(tags)
print()
print(len(boxes), "boxes in use, fullest:", max(map(len, boxes.values())))
cost, pair = min((c, b[:2]) for c, b in boxes.items() if len(b) > 1)
print("cheapest pair:", cost, "euros,", *pair)

random.seed(8)
print("things   the seller wins, of 2,000 draws")
for things in range(4, 11):
    wins = 0
    for _ in range(2000):
        drawn = random.sample(range(10, 100), things)
        wins += len(baskets(drawn)) == 2 ** things - 1
    print(f"{things:6d}{wins:10d}")
```

It prints, below the lines from above:

```text

480 boxes in use, fullest: 5
cheapest pair: 99 euros, (99,) (12, 87)
things   the seller wins, of 2,000 draws
     4      1816
     5      1440
     6       636
     7        34
     8         0
     9         0
    10         0
```

With ten things the seller can never win. That was proved. With nine, too, but this comes from a long search, not from our count. With eight the seller can win, as 40, 60, 71, 77, 80, 82, 83 and 84 show, but in 2,000 random draws it did not happen once. *"Possible" and "you will see it" are two different things.*

</details>
