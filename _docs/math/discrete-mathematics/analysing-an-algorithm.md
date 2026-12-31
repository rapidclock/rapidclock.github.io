---
title: "Analysing an Algorithm"
description: "Kaja works in the cloakroom of an opera house. On an evening with 400 guests the four people there walk 16 kilometres together. Next year the new hall opens, with four times as many guests, and the manager wants to hire four times as many people. All of them would give notice within a week. In this lesson you learn to see such a thing beforehand: choose what is counted, turn every repetition into a sum, catch the sum between two bounds, and ask on which day it gets worst. You find a gate in the fog, line up children for a photograph, rescue a calculation that somebody had given up for no reason, and drop two telephones from a tower. In the paper you read how two authors marry off a whole town, prove that the wedding day comes, and say on which day at the latest."
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/limits-and-continuity/orders-of-growth/
  - /math/integral-calculus/sums-and-integrals/
  - /math/discrete-mathematics/divide-and-conquer-recurrences/
next:
  - /math/discrete-mathematics/graphs/
---

## The problem

Behind the counter of the cloakroom hangs one long rail. It has a hook every 5 centimetres, and it carries 400 coats. It is 20 metres long. Kaja takes a coat from a guest, walks to the next free hook and comes back. After the performance it goes the other way round: walk to the coat, walk back, hand it over.

{% include figure.html name="al-rail" caption="The first coat is quickly fetched. The last one hangs 20 metres away." %}

One evening Kaja and three colleagues carry pedometers for fun. At midnight they add up: 16 kilometres, four for each.

Next year the new hall opens. There will be 1,600 guests in place of 400. "Four times as many guests," says the manager. "So I hire four times as many people. Then nothing changes for you."

Kaja takes a pencil and asks three questions.

- How far will we walk together with 1,600 coats, *before* anybody has walked a single metre?
- Will nothing change for each of us?
- *And if it is bad, is it our legs, or is it the rail?*

## Building the idea

### Step 1: Say what is counted

An **algorithm** is a method that says for each situation what is to be done next, so exactly that nobody has to think about it any more. "Take the coat, go to the next free hook, come back" is one. So is adding two numbers in columns, and so is every computer program.

To *analyse* an algorithm means to say in advance how much it will cost. For this one must first choose *what* is counted. Kaja could count coats, words, minutes or metres. The legs hurt from the metres. So we count metres.

And one must say by *what* the cost is measured. Here it is the number n of coats.

It sounds like nothing. But two people who quarrel about which method is better have very often counted different things. In Problem 10 nothing better than five exchanges is possible. But count lifts in place of exchanges, and 15 of them can become 11.

### Step 2: A repetition is a sum

The coat with the number k hangs at 0.05 · k metres. There and back that is 0.1 · k metres. Kaja does this for every coat. "For every" is the word for a sum:

$$\sum_{k=1}^{n} 0.1\,k = 0.1 \cdot \frac{n(n+1)}{2}$$

For 400 coats it is 0.1 · 80,200 = 8,020 metres. Bringing and fetching together makes 16,040 metres. That is what the pedometers said.

*Nobody had to say in which order the guests come.* In a sum the order does not matter. Every coat is fetched once, whether its owner is in a hurry or not.

And with 1,600 coats: 2 · 0.1 · 1,600 · 1,601/2 = 256,160 metres. That is not four times as much but **sixteen times**: four times as many walks, and each of them on average four times as long. With sixteen people everybody would walk 16 kilometres in place of 4.

> Whenever you read "for each", "again and again" or "until", write a ∑ in the margin. Below it stands where the repetition begins, above it where it ends, and behind it what *one* round costs.

### Step 3: Catch a sum between two bounds

There was a formula for this sum. Often there is none. But for the *growth* one does not need it. Look at the bars.

{% include figure.html name="al-stair" caption="The bars are the walks. The large square is certainly too much, the small one certainly too little." %}

*From above.* No walk is longer than the last one, 0.1 · n. There are n walks. So together it is at most 0.1 · n².

*From below.* Look only at the far half. There are n/2 coats, and each walk is at least half as long as the last one, 0.05 · n. So together it is at least 0.025 · n².

$$0.025\,n^2 \;\le\; \text{all walks} \;\le\; 0.1\,n^2$$

For bringing 400 coats the walk is between 4 and 16 kilometres. The truth was 8. We do not know it exactly now, but we know *how it grows*: like n², no more and no less. In the language of [lesson 8.6](/math/limits-and-continuity/orders-of-growth/) it is Θ(n²).

For this verdict two halves are needed, and they are different work. The bound from above must hold for **all** walks. For the bound from below it is enough to find **enough large ones**.

### Step 4: Best, worst, average

Until now each coat had a number, and Kaja knew where to go. On the last evening of the season the numbers have run out. Now Kaja goes along the rail and shows one coat after the other, from the front. "This one?" "No." "This one?" "Yes!" The coat goes away, and the others move up.

How many coats are looked at? This depends on who comes when.

- **Best case.** Each time the first coat is the right one. That makes n looks, for 400 guests 400.
- **Worst case.** Each time it is the last one. With m coats on the rail that is m looks: 400 + 399 + … + 1 = 80,200.
- **Average case.** If the guests come in random order, the right one is equally likely to be at each place. Among m coats it is on average the one with the number (m + 1)/2. Add this up:

$$\sum_{m=1}^{n} \frac{m+1}{2} = \frac{n(n+3)}{4}$$

For 400 guests it is 40,300.

{% include figure.html name="al-looks" caption="The same method, the same number of guests. Only the order in which they come is different." %}

So "how much does it cost for 400 guests?" is not one question but three. When people say nothing else, they mean the worst case. It is the only one of the three that is a *promise*: more than this it will never be, whoever comes.

For the average one must always ask: *the average over what?* Here it was "random order". But those who leave in a hurry are not random people. Perhaps they came late, too, and their coats hang at the back. Then every evening is almost the worst one.

### Step 5: A repetition inside a repetition

"For each guest, go through all coats." Here there is a sum inside a sum. One works it out from the inside to the outside: first, what does the inner one cost, for a *fixed* round i of the outer one? Then add up over i.

Most people see two loops, one inside the other, and say "n²". Look at what may lie behind it.

{% include figure.html name="al-grid" caption="Two loops, one inside the other, for n = 12. Each row is one round of the outer loop, each dot one step of the inner one." %}

| For i from 1 to n | Sum | Like |
| --- | --- | --- |
| every j | ∑ n | n² |
| j up to i | ∑ i | n² |
| j in strides of i | ∑ n/i | n log n |
| j doubles up to i | ∑ log i | n log n |

The second one has only half as many steps as the first, but it grows in the same way. The third one is something else altogether. The first row is full, but the rows thin out quickly: n + n/2 + n/3 + …, and this is n times the harmonic number ([lesson 10.13](/math/integral-calculus/sums-and-integrals/)). *One has to look at how the inner loop depends on the outer one. The number of loops alone does not tell.*

### Step 6: Who pays?

On a rainy evening each guest puts a wet umbrella into the stand beside the counter. Now and then, when Kaja has a moment, all umbrellas that are in it are carried to the drying room.

What does this cost? "There are 400 guests," says somebody. "In the time between two of them up to 100 umbrellas may have to be carried away. So it may be 40,000 umbrellas."

Every single word is true, and the result is absurd. There are only 400 umbrellas. *Each of them is carried away once.*

That is a second way of counting. Do not ask "what does the most expensive round cost, times the number of rounds?" Ask **"how often can one and the same thing be touched?"** Then let each thing pay for itself. 400 umbrellas, once each: 400.

If one shares out a sum in this way over all rounds, each guest costs one umbrella, though a single round may cost a hundred. This is called the **amortised cost**.

### Step 7: Does it end at all?

"For each coat" ends when the coats are used up. But many methods say "*as long as* something is wrong, repair it". Will this ever come to an end? The repair may break something else.

Here one looks for **a number that can only fall**. Say the coats hang in the wrong order, and Kaja goes along the rail and swaps two neighbours whenever the left one has the larger number. After a swap other neighbours may be wrong that were right before. So "the number of wrong neighbours" does not help, since it can rise. But take *all pairs* of coats, near and far, and count those that hang the wrong way round. A swap of two neighbours turns exactly one pair, the two themselves. All other pairs stay as they are. So this number falls by exactly 1 with each swap. It is never negative. After as many swaps as there were wrong pairs, all is in order.

*That one number says it all: that it ends, when it ends, and that everything is right when it does.* In the paper of this lesson you will find another one.

### Step 8: Change the rail

Now back to the new hall. The cost grows like n², because the walks get longer. More people do not change this. A different *arrangement* does.

{% include figure.html name="al-comb" caption="Four short rails in place of one long one. Every coat is near." %}

Hang the coats on r short rails, one behind the other, with one metre between them. To a coat one walks first to its rail and then along it. Add up both parts, there and back:

- to the rails: there are n/r coats at each of the distances 1, 2, …, r metres. That makes n(r + 1).
- along the rails: n/r coats on each, 5 centimetres apart. That makes 0.05 · n(n/r + 1).

$$W = n(r+1) + 0.05\,n\left(\frac nr + 1\right)$$

With many rails the first part gets large, with few rails the second one. For bringing 1,600 coats (fetching them costs the same again):

| Rails | Metres |
| --- | --- |
| 1 | 131,280 |
| 4 | 40,080 |
| 8 | 30,480 |
| 10 | 30,480 |
| 16 | 35,280 |
| 40 | 68,880 |

(Even the single rail costs a little more here, because it stands one metre away.) The best is when both parts are equally large, r² = 0.05 · n, so about 9 rails. Then bringing and fetching take 61 kilometres in place of 256.

And how does it grow now? If r grows like √n, both parts are like n · √n. For four times as many guests it takes *eight* times as long, not sixteen. That is the power of a better method: with 400 guests it saves one half, with 1,600 three quarters, and with each larger hall more.

{% include viz.html type="function-plot" family="ticks" caption="Two loops, one inside the other. Each dot is one step. Choose how the inner loop runs, how large n is, and with which growth you compare." %}

*Try it:* begin with "j up to i" and compare with n². Push n up and watch the quotient: it settles near one half. That is what "grows like n²" looks like. Then compare the same loop with n log n. The quotient climbs and climbs. Now take "strides of i". With which growth does the quotient settle?

## Where the formula comes from

**The two bounds, for any sum that grows.** Let the round k cost f(k), and let f never fall. Then all n rounds together cost at most n · f(n). From the middle on, each round costs at least f(n/2), and there are at least n/2 such rounds:

$$\frac n2\, f\!\left(\frac n2\right) \;\le\; \sum_{k=1}^{n} f(k) \;\le\; n\,f(n)$$

If f is a power, f(n/2) is a fixed part of f(n), and so the sum is Θ(n f(n)). The same is true for k log k, for √k and for the logarithm itself. For $$f(k) = 2^k$$ it fails: f(n/2) is only the *root* of f(n). There the last round alone is half of everything, and the sum is Θ(f(n)), without the factor n. For *falling* rounds, such as n/k, it fails too, and one takes the area below a curve.

**The average in Step 4.** Each of the m places is equally likely, so the expected value is $$\tfrac1m(1 + 2 + \dots + m) = \tfrac{m+1}{2}$$. The expected value of a sum is the sum of the expected values ([lesson 14.4](/math/probability-and-statistics/expectation/)), so we may add up over the evening:

$$\begin{aligned} \sum_{m=1}^{n} \frac{m+1}{2} &= \frac12\left(\frac{n(n+1)}{2} + n\right) \\[4pt] &= \frac{n(n+3)}{4} \end{aligned}$$

**Why the worst case needs two proofs.** Suppose that somebody claims: "In the worst case it is n(n + 1)/2 looks." That is two claims in one.

1. *It is never more.* With m coats on the rail one looks at m at most. This holds for every evening.
2. *It can really be so much.* For this one evening is enough: everybody comes in the reverse order.

If you only have the first, you have an upper bound, and the truth may be far below. If you only have the second, you have an example, and there may be worse ones.

**Who pays, written as a rule.** Let round i cost $$c_i$$. If each step of round i can be charged to a thing, and no thing is charged more than s times in the whole course, then

$$c_1 + \dots + c_n \;\le\; s \cdot (\text{number of things})$$

That is all. The skill lies in finding the thing: an umbrella, a wrong pair, a name on a list that is crossed out.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** What do I count, and by what do I measure it? Where it says "for each", I write a sum. For the growth it is enough to know the largest round and to look at the bigger half. For the worst case I need a reason that holds for all, and one example that gets there. If a round can be expensive but not every round, I ask how often each thing can be touched. And if it says "as long as", I look for a number that can only fall.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The gate in the fog

Liv comes down from the mountain in thick fog and walks into a long stone wall. Somewhere there is a gate, to the left or to the right. How far, Liv does not know, and one sees the gate only when one stands before it. If Liv goes to the right and the gate is on the left, the walk never ends.

So Liv must turn back at some time, and try the other side. Two plans:

- **Plan A.** 10 metres to the right, back, 20 metres to the left, back, 30 metres to the right, back, and so on. Each time 10 metres further.
- **Plan B.** 10 metres to the right, back, 20 metres to the left, back, 40 metres to the right, back, and so on. Each time twice as far.

{% include figure.html name="al-gate" caption="Both plans from above, the start in the middle. The second one turns back less often." %}

**Asked.** The gate is 500 metres away. How far does Liv walk with each plan? How does the way grow with the distance d of the gate? And what is the worst that can happen with plan B?

**Plan.** We count metres, and we measure by d. Each turn before the last one costs the way there *and back*, the last one only the way to the gate. So: twice the sum of all turning distances before the last one, plus d.

**Work.** *Plan A, gate on the right.* On the right Liv turns at 10, 30, 50, …, 490. Only the next one, 510, reaches the gate. Before it come the turns 10, 20, …, 500:

$$\begin{aligned} & 2 \cdot 10 \cdot (1 + 2 + \dots + 50) + 500 \\[4pt] &= 25{,}500 + 500 = 26{,}000 \end{aligned}$$

*26 kilometres for a gate that is 500 metres away.* On the left it is 25 kilometres.

*Plan B, gate on the right.* On the right Liv turns at 10, 40 and 160, and the next one is 640. Before it come 10, 20, …, 320:

$$\begin{aligned} & 2 \cdot (10 + 20 + \dots + 320) + 500 \\[4pt] &= 2 \cdot 630 + 500 = 1{,}760 \end{aligned}$$

If the gate is on the left, the turns there are 20, 80, 320 and 1,280. Before the last one come 10, 20, …, 640: 2 · 1,270 + 500 = 3,040 metres.

*How it grows.* In plan A there are about d/10 turns, and the sum of the numbers up to d/10 is about ½(d/10)². So the way is about

$$2 \cdot 10 \cdot \tfrac12 \left(\tfrac{d}{10}\right)^2 = \frac{d^2}{10}$$

That is Θ(d²). In plan B we add up a geometric series. It is always about twice its last member. So the way is Θ(d).

*The worst case of plan B.* It is the worst when Liv turns back *just before* the gate. Say Liv turns at D, and the gate is one step further. Then come the turn 2D on the other side, and only then 4D on the right side. All turns before that add up to less than twice the last one, so to less than 4D. The whole way is less than

$$2 \cdot 4D + D = 9D$$

*However far the gate is and on whichever side: plan B costs less than nine times the way that somebody would walk who knows the place.* (This holds as soon as the gate is further away than the first turn, 10 metres. For a gate that is nearer still, the first try in the wrong direction counts for more.)

**Close.** Put in the bad case: Liv turns at 320 on the left, and the gate is at 320.01. The way is 2 · (10 + … + 640) + 320 = 2 · 1,270 + 320 = 2,860 metres, and 2,860/320 = 8.94 ✓.

Would another factor be better than 2? With the factor q in place of 2 the same calculation gives $$1 + \tfrac{2q^2}{q - 1}$$. For q = 1.5 that is 10, for q = 3 it is 10, for q = 2 it is 9. The slope is zero just at q = 2. *One must risk something, but not too much.* It has been proved that no other plan at all can promise less than 9.

### Example 2: Your move. The photograph

Pim, who takes photographs in schools, wants the children in a row by height, the smallest on the left. Pim has no list and does not want to shout. The rule is: *if the child on your left is taller than you, change places.* Five children stand there. Counted by height their row is 5 2 4 1 3.

Try it for ten minutes before you open the rest.

- (a) Carry out the rule until nothing changes any more. How many changes of place does it take? Do it a second time in another order. Does the number change?
- (b) Prove what you have seen.
- (c) n children. How many changes in the best case, in the worst case, and on average, if they come in random order? Take n = 30.
- (d) Every change takes 4 seconds. Pim blows a whistle, and *everybody* who can, changes at the same time. How many whistles are needed at least in the worst case?
- (e) Is there a better rule that also only lets neighbours change places?

<details class="check" markdown="1">
<summary>Part (a): two ways</summary>

One way: 52413, 25413, 24513, 24153, 24135, 21435, 12435, 12345. That is seven changes.

Another way, from the right: 52413, 52143, 52134, 51234, 15234, 12534, 12354, 12345. Seven again.

**Answer:** Seven, in both orders.

</details>

<details class="check" markdown="1">
<summary>Part (b): why always seven</summary>

Take the number of *turned pairs*: two children, near or far, of whom the taller one stands on the left. In 5 2 4 1 3 these are 52, 54, 51, 53, 21, 41, 43: seven.

When two neighbours change places, this pair is put right. For every other pair nothing changes, since no third child stood between the two. So the number falls by exactly 1. If there is still a turned pair, somewhere two *neighbours* are turned, too. (If all neighbours stood right, the whole row would rise from left to right.) So the rule goes on until the number is 0, and it takes exactly as many steps as there were turned pairs.

{% include figure.html name="al-swap" caption="Each child has a line from the place above to the right place below. Two lines cross exactly when the two children stand the wrong way round." %}

**Answer:** Each change removes exactly one turned pair. There are seven of them.

</details>

<details class="check" markdown="1">
<summary>Part (c): best, worst, average</summary>

*Best:* the row is in order, 0 changes. *Worst:* the row is exactly the wrong way round. Then all pairs are turned, n(n − 1)/2. *Average:* for each single pair it is equally likely that the taller one stands on the left or on the right. So each pair counts one half on average, together n(n − 1)/4.

For n = 30: 0, 435 and 217.5.

**Answer:** 0, n(n − 1)/2 and n(n − 1)/4. Both worst case and average are Θ(n²).

**Close.** For the 5 children the average would be 5. Our row, with 7, was a little worse.

</details>

<details class="check" markdown="1">
<summary>Part (d): the whistle</summary>

Say the smallest child stands at the far right. It has to go n − 1 places to the left, one place with each whistle. So at least n − 1 whistles are needed, for 30 children 29. That is about two minutes in place of half an hour.

One must take care that nobody has to change with two others at once. So at the first whistle only the pairs 1–2, 3–4, … look at each other, at the second one 2–3, 4–5, …, and so on in turn. It has been proved that n whistles are then always enough.

**Answer:** At least n − 1.

**Close.** The *work* is still up to 435 changes. The *time* is the longest chain. It is the difference that you know from [the last lesson](/math/discrete-mathematics/divide-and-conquer-recurrences/).

</details>

<details class="check" markdown="1">
<summary>Part (e): a better rule?</summary>

No. Part (b) says more than it seems at first. *Every* change of two neighbours, by whatever rule, removes one turned pair at most. (It may even make a new one.) So a row with 435 turned pairs needs 435 changes, whatever one thinks up.

**Answer:** No. A better method must let children change places that stand far apart.

**Close.** Here we have a bound from below for *all* methods of a kind, also for those that nobody has thought of yet. If Pim says "you, the smallest, come to the front", a single walk removes 29 turned pairs at once.

</details>

### Example 3: Off the usual path. Given up too early

Jago has hung a microphone in a wood. In one month it has recorded 40,000 bird calls, each with the time. A thermometer beside it has written down 40,000 readings, each with the time, too. Jago wants to know for each call how warm it was, so the *last reading before the call*. Both lists are in the order of time.

The program is short. It has two pointers, one on each list:

> For each call: as long as the *next* reading is still before the call, move the reading pointer forward by one. Then write down the reading.

**Asked.** One look takes a thousandth of a second. How long does the program run?

**The wrong turn.** "There is a loop inside a loop. The outer one runs 40,000 times. The inner one may have to run through all 40,000 readings. That makes 1,600 million looks, or 18 days. I don't have so much time." Jago takes only every 40th call. The rare birds are gone from the results.

**What went wrong.** The sentence "at most 1,600 million" is *true*. But it is a bound from above, and Jago has taken it for the answer. Look at the second pointer. *It is never put back.* It goes forward by one each time, and it can do so at most 40,000 times, not for each call but *in the whole month*.

{% include figure.html name="al-fingers" caption="Every place in the field is one call with one reading. The program does not visit the field. It walks along one staircase from corner to corner." %}

**How to notice.** Take five calls and five readings, and carry out the program with a finger on each list. You make about ten moves and not twenty-five. Then ask *why*. Or ask from the start for the lower bound: can I name a month in which it really needs 1,600 million looks? One tries, and it does not work. *A bound from above that no example comes near is a bound that waits for a better one.*

**The right way.** Who pays? Each look either moves the reading pointer forward or finishes a call. The first happens at most 40,000 times, the second exactly 40,000 times. So it is at most 80,000 looks, or 80 seconds.

A colleague reads this and says: "So loops inside loops are no problem", and in another program lets the reading pointer start at the first reading *for every call*. Now the pointer does go back. For call number k in the list it has to walk past about k readings again, and the sum is 40,000 · 40,001/2, or 800 million looks. That is 9 days. The two programs differ in one single line.

**Close.** Test both with n = 5 and n = 10. If the looks grow from 10 to 20, the program is of the first kind. If they grow from 15 to 55, it is of the second. *Doubling n is the cheapest test there is.*

## What people get wrong

**1. The worst round times the number of rounds.** It is a true bound, but often a useless one. *How to notice:* ask whether *every* round can be the worst one. The umbrellas cannot.

**2. "Upper bound" and "worst case" are not the same.** Worst, best and average are three questions. For each of them there is a bound from above and one from below. *How to notice:* after "O(…)" ask: O of *what*, of the worst case or of the average?

**3. Hidden loops.** "Look whether the name is on the list" is one line, and it goes through the whole list. *How to notice:* ask of each single line what it costs when n is a million.

**4. Counting what is cheap.** Somebody counts comparisons, and what hurts is the carrying. *How to notice:* measure once by hand which step takes the time.

**5. An average without "over what".** Random orders are rare in life. Lists are often almost sorted, and errors come in groups. *How to notice:* try to finish the sentence "all … are equally likely".

**6. The half trick in the wrong place.** For rounds that get cheaper, such as n/k, the far half says next to nothing. For $$2^k$$ the last round is everything. *How to notice:* ask what part of the last round is left at half the way. If it is a fixed part, the trick works.

**7. "It always ended until now."** Without a number that can only fall one has no proof that it ends. *How to notice:* say aloud what is smaller after each round than before. And ask whether it is a *whole* number. A distance that is halved in each round only falls, too, and it never arrives: 1, ½, ¼, and so on for ever. A whole number that falls each time and never goes below 0 must come to an end.

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more.

### Warm-up

**1.** Write each of these as a sum, find its exact value for n = 16, and say how it grows.

- (a) For i from 1 to n, and for each j above i up to n: one step.
- (b) Begin with i = n. As long as i is larger than 1: one step, then halve i.
- (c) For i from 1 to n: ten steps.
- (d) For i from 1 to n, and for j = i, 2i, 3i, … up to n: one step.
- (e) For i = 1, 2, 4, 8, … up to n, and for j from 1 to i: one step.
- (f) For all i < j < k up to n: one step.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (n − 1) + (n − 2) + … + 0 = n(n − 1)/2. For 16 it is 120. Like n².

(b) 16, 8, 4, 2: four steps, $$\log_2 n$$. Like log n.

(c) 10n = 160. Like n.

(d) ∑ n/i, each rounded down: 16 + 8 + 5 + 4 + 3 + 2 + 2 + 2 and eight times 1. That is 50. Like n log n.

(e) 1 + 2 + 4 + 8 + 16 = 31. If n is a power of two, that is 2n − 1, and for every other n it is less (n = 10: 1 + 2 + 4 + 8 = 15). So it grows like **n**, although there is a loop inside a loop.

(f) Three different numbers out of 16: 16 · 15 · 14/6 = 560. Like n³.

**Check.** (e) from above by "worst round times number of rounds": 16 · 5 = 80. True, but far off. (a) and the diagonal make the triangle of Step 5: 120 + 16 = 136 = 16 · 17/2 ✓.

**Answer:** (a) 120, n². (b) 4, log n. (c) 160, n. (d) 50, n log n. (e) 31, n. (f) 560, n³.

</details>

**2.** S = √1 + √2 + … + √100. There is no simple formula for it.

- (a) Catch S between two bounds with the far half.
- (b) Catch it more closely with the area below the curve √x.
- (c) How does the sum up to n grow?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From above: 100 · √100 = 1,000. From below: from 51 to 100 there are 50 numbers, each root is above √50 = 7.07, so S is above 353.

(b) The root climbs. So each √k is larger than the area below the curve from k − 1 to k, and smaller than the one from k to k + 1. The area from 0 to 100 is $$\tfrac23 \cdot 100^{3/2} = 666.7$$. The area from 1 to 101 is $$\tfrac23 (101^{3/2} - 1) = 676.0$$. S lies between the two.

(c) Like n · √n, and more exactly like ⅔ n√n.

**Check.** Added up by a program, S = 671.46. It lies in both intervals ✓, and almost in the middle of the narrow one: the mean of 666.7 and 676.0 is 671.4.

**Answer:** (a) Between 353 and 1,000. (b) Between 666.7 and 676.0. (c) Θ(n√n).

</details>

**3.** From n different numbers you want the largest *and* the smallest. You count comparisons.

- (a) First look for the largest one, then for the smallest one among the rest. How many comparisons for n = 100?
- (b) Now make pairs first and compare the two in each pair. How does one go on, and how many comparisons does it take?
- (c) What do the two methods have in common, and what is different?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For the largest of 100 one needs 99 comparisons: each comparison throws out one number. For the smallest among the other 99 one needs 98. Together 197.

(b) 50 comparisons in the pairs. The largest number is among the 50 winners, that takes 49 comparisons. The smallest is among the 50 losers, 49 again. Together 148.

(c) Both are Θ(n). In front of the n stands a 2 in one case and a 3/2 in the other. Θ does not see it.

**Check.** With n = 4: (a) 3 + 2 = 5. (b) 2 + 1 + 1 = 4. Take 7, 2, 9, 4: pairs 7 > 2 and 9 > 4, then 9 > 7 and 2 < 4. Four comparisons, largest 9 and smallest 2 ✓.

**Answer:** (a) 197, in general 2n − 3. (b) 148, for even n it is 3n/2 − 2. (c) The same growth, but a quarter less work.

</details>

**4.** Three programs were timed, in seconds.

| n | A | B | C |
| --- | --- | --- | --- |
| 1,000 | 0.8 | 1.0 | 0.50 |
| 2,000 | 3.2 | 2.2 | 0.50 |
| 4,000 | 12.9 | 4.7 | 0.51 |

- (a) What happens in each column when n doubles? Which growth fits?
- (b) How long will A and B take for n = 64,000?
- (c) What can one say about C, and what can one not say?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A: times 4 each time, so n². B: times 2.2 and 2.1, a little more than 2. This fits n log n, whose factor is 2 · (log 2n)/(log n) and comes slowly down to 2. C: does not change.

(b) From 4,000 to 64,000 there are four doublings. A: 12.9 · 4⁴ = 12.9 · 256 = 3,302 seconds, 55 minutes. B: the quotient of n log n at the two places is 16 · (log 64,000)/(log 4,000) = 16 · 15.97/11.97 = 21.3, so 4.7 · 21.3 = 100 seconds.

(c) Perhaps C does not depend on n. But perhaps it takes half a second to start, and the part that grows is still hidden behind it. One must go on doubling.

**Check.** A at 1,000 seconds is reached at about 35,000: 12.9 · (35/4)² = 988 ✓ (between 32,000 with 826 and 64,000 with 3,302).

**Answer:** (a) n², n log n, no growth. (b) About 55 minutes and about 100 seconds. (c) It has not grown *yet*.

</details>

**5.** True or false? Give a reason.

- (a) A method is O(n²). So for n = 1,000 it takes about a million steps.
- (b) To show that the worst case is at least like n², one bad input for each n is enough.
- (c) First a part with Θ(n²) is done, then a part with Θ(n log n). Together it is Θ(n²).
- (d) The average is the mean of the best and the worst case.
- (e) If every round costs at most 30 and there are n rounds, the whole costs at most 30n.
- (f) If the best case is Θ(n) and the worst case is Θ(n²), then the method is Θ(n²).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *False,* for two reasons. O is only a bound from above, and it leaves out the factor in front.

(b) *True.* The worst case is at least as bad as any example.

(c) *True.* The smaller part disappears beside the larger one. One method after the other is a sum, and in a sum the larger one wins.

(d) *False.* In Step 4 it happened to come out exactly so, (400 + 80,200)/2 = 40,300, because there every place was equally likely. For the sorting with the first slip in the last lesson the best case and the average are both like n log n, and the worst one is like n².

(e) *True.* But it may be far less.

(f) *False.* Then the *worst case* is Θ(n²). The method alone has no single Θ.

**Check.** (d) with numbers: for 100,000 slips the average was 2 million comparisons. The best case is about 1.5 million, the worst one 5,000 million. The mean of these two is 2,500 million.

**Answer:** True are (b), (c) and (e).

</details>

### In the wild

**6.** *The wheels of the odometer.* The odometer in Sten's old lorry has six wheels with digits. With each kilometre the last wheel moves on by one digit. When a wheel goes from 9 to 0, it takes the wheel on its left along.

- (a) How many wheels move at most in one kilometre?
- (b) The lorry has driven 1,000,000 kilometres, from 000000 until the odometer shows 000000 again. How many times has a wheel moved, all in all?
- (c) How many is that for each kilometre? Why so little, when in (a) it was so much?
- (d) How is it with an odometer that has only the digits 0 and 1?
- (e) For a test the lorry drives one kilometre forward and one back, again and again, just where the odometer goes from 099999 to 100000. It turns back when the lorry does. What happens now, and why does the calculation of (c) no longer hold?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A round can be expensive, but not every round. So ask each *wheel* how often it moves.

(a) All six, from 099999 to 100000. (And from 999999 to 000000.)

{% include figure.html name="al-odometer" caption="The most expensive kilometre of all." %}

(b) The last wheel moves with each kilometre, the next one with every tenth, and so on:

$$10^6 + 10^5 + \dots + 10^2 + 10 = 1{,}111{,}110$$

(c) 1.11 for each kilometre. The kilometre with six wheels comes ten times in a million, the one with five a hundred times or so. "At most six in each, so 6 million" would be true and more than five times too large.

(d) The last wheel moves always, the next one each second time, then each fourth: 1 + ½ + ¼ + …, less than 2 on average, however many wheels there are.

(e) Now all six wheels move with *every* kilometre. In (c) each wheel had to wait until the one on its right had gone once around. This held because the lorry always drove forward. *A saving that comes from "it happens rarely" is gone if somebody can make it happen again and again.*

**Check.** (b) with two wheels, 100 kilometres: the last one 100 times, the first one 10 times, 110, so 1.1 for each kilometre ✓.

**Answer:** (a) Six. (b) 1,111,110. (c) 1.11. (d) Less than 2. (e) Six each time, because going back wins no time for the left wheels.

</details>

**7.** *Two letters for one person.* An aid organisation has 12,000 addresses. Some people are on the list twice, and get two letters. Dilys should find them.

- (a) Compare each address with each other one. How many comparisons is that?
- (b) First sort the list by name, and people of the same name by address, about $$n \log_2 n$$ comparisons. Why is it enough then to compare each address with the next one? How many comparisons are there in all?
- (c) "Meyer, Oak St. 5" and "Meier, Oak Street 5" are the same person. Sorting does not bring them together. Dilys therefore compares each with each, but only within the same postal code. There are 300 codes with about 40 addresses each. How many comparisons are needed?
- (d) In (c) it was said "about 40 each". The true list has one code with 3,000 addresses, a big city. What does it change?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Each with each" is a sum that grows like n². Ask who can be a match at all.

(a) 12,000 · 11,999/2 = 71,994,000.

(b) In a sorted list equal addresses stand side by side. If between two equal ones there were a third, it would have to be equal, too. So 11,999 comparisons are enough. Sorting: 12,000 · 13.55 = 162,609. Together about 174,600, that is 412 times fewer.

(c) In each code 40 · 39/2 = 780 pairs. 300 · 780 = 234,000.

(d) This one code alone has 3,000 · 2,999/2 = 4.5 million pairs, almost twenty times as many as all the 300 together before. *In a sum of squares the largest group decides, not the average one.* For such a city one needs a second division, for example by the first letter of the street. And whoever has moved to another code is not found at all.

**Check.** (c) in another way: 12,000 addresses, each with 39 others, each pair counted twice: 12,000 · 39/2 = 234,000 ✓.

**Answer:** (a) 71,994,000. (b) Equal ones stand side by side; about 174,600. (c) 234,000. (d) One code with 3,000 addresses costs 4.5 million.

</details>

**8.** *Two phones and a tower.* Kerstin tests cases for telephones. A tower has 100 floors. From some floor on the phone breaks, and Kerstin wants to know the highest floor from which it still survives. A phone that has survived can be used again. A broken one is broken.

- (a) There is only one phone. How must Kerstin go about it, and how many drops can it take?
- (b) There are two phones. Kerstin lets the first one fall from 10, 20, 30, … What does one do when it breaks? How many drops are there in the worst case?
- (c) The worst case in (b) comes when the first phone breaks late. Make it equally bad for every floor: let the steps get shorter by one each time. How large must the first step be?
- (d) How does the number grow with the number n of floors, for one phone, for two phones, and for as many as you like?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The worst case is a sum of two parts, and the second part depends on where the first one ends.

(a) From floor 1, then 2, then 3. One may leave out no floor, because after the first break there is no second chance. In the worst case 100 drops.

(b) If it breaks at 70, then one knows: it survived 60. With the second phone try 61, 62, …, 69. It is worst if the phone breaks only from floor 99 on, or only from floor 100 on. Then the first phone falls ten times (it breaks at 100), and the second one must try 91 to 99, nine times: **19**.

(c) If the first step is f floors, the next f − 1, and so on, then a break at the j-th drop leaves f − j floors for the second phone. Together f in every case. The steps must reach the top: f(f + 1)/2 must be at least 100. 13 · 14/2 = 91 is too little, 14 · 15/2 = 105 is enough. So 14, 27, 39, 50, …, and at most **14** drops.

{% include figure.html name="al-phones" caption="The first phone falls from these floors. The gaps get shorter, so that the total stays the same." %}

(d) One phone: n. Two phones: f²/2 is about n, so f is about √(2n). As many as you like: one can halve each time, $$\log_2 n$$, for 100 floors 7 drops.

**Check.** (c) Break at the first drop, floor 14: then 13 floors with the second phone, 1 + 13 = 14 ✓. Break at the third drop, floor 39: floors 28 to 38 are left, 11, and 3 + 11 = 14 ✓.

**Answer:** (a) Floor by floor, up to 100. (b) 19. (c) 14. (d) n, √(2n) and $$\log_2 n$$.

</details>

**9.** *A word of twelve letters.* Edda looks for a word of 12 letters in a piece of genetic text with 3,000,000 letters. There are only the letters A, C, G and T. The simple method lays the word below the text at the first place and compares letter by letter until one does not fit. Then it moves the word on by one place and begins again.

- (a) How many comparisons are there in the worst case? Find a text and a word for which it really happens.
- (b) In a text in which all letters are equally frequent and drawn at random, how many comparisons does each place take on average?
- (c) There really are long pieces like ACACACAC… in genetic text. What does this mean for (a) and (b)?
- (d) In 1977 Knuth, Morris and Pratt found a method in which the pointer in the text *never goes back*. After a letter that does not fit, the word is pushed forward, and one goes on at the same place of the text. Show that this takes at most 6,000,000 comparisons. (Who pays?)

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two loops, one inside the other. How long is the inner one, on the worst day and on an ordinary day?

(a) At each place at most 12 comparisons, so at most 36 million. It comes nearly to that with a text of nothing but A and the word AAAAAAAAAAAC, eleven times A and one C: at each place 11 letters fit, and only the twelfth does not.

(b) One always makes the first comparison. The second one only if the first letter fits, chance ¼. The third one with chance 1/16, and so on:

$$1 + \tfrac14 + \tfrac1{16} + \dots < \frac{1}{1 - \frac14} = \frac43$$

So about 4 million in all. The length of the word hardly plays a role.

(c) In such pieces a word like ACACACACACAG costs 12 comparisons at every second place. The average of (b) holds for random text, and nobody has promised that the text is random.

(d) With every comparison one of two things happens. Either the letter fits: then the pointer in the text moves on by one, at most 3 million times. Or it does not fit: then the word is pushed forward by at least one place (or the text pointer moves on). This too can happen at most 3 million times, since the word only goes forward. Together at most 6 million.

**Check.** (b) for a text with 26 equally frequent letters: 1/(1 − 1/26) = 1.04. The more letters, the sooner one sees that it does not fit ✓.

**Answer:** (a) 36 million; only A in the text. (b) Less than 4/3. (c) The worst case is no invention. (d) Each comparison moves either the text pointer or the word forward.

</details>

**10.** *Heavy barrels.* In Vera's cellar eight barrels of wine stand side by side, in the order 3 5 1 8 2 7 4 6. They should stand in the order 1 to 8. Looking at a number costs nothing. Moving a barrel costs a lot of strength.

- (a) Vera's helper only knows how to exchange two neighbours. How many exchanges are needed?
- (b) Vera exchanges any two barrels: first the one that belongs in place 1 is brought there, then the one for place 2, and so on. How many exchanges are there?
- (c) At the end of the row there is one free place. An exchange takes three moves: one barrel to the free place, the other one over, the first one back. Show how one can do with 11 moves in all, instead of three for each exchange.
- (d) What decides about the number of moves in (c)? How many moves are needed at most for 8 barrels?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** What is counted? In (a) turned pairs, in (c) barrels that are lifted.

(a) As many as there are turned pairs (Example 2). 3 stands before 1 and 2; 5 before 1, 2 and 4; 8 before 2, 7, 4 and 6; 7 before 4 and 6. That is 2 + 3 + 4 + 2 = 11.

(b) 1 changes with 3: 1 5 3 8 2 7 4 6. 2 with 5: 1 2 3 8 5 7 4 6. 3 stands right. 4 with 8: 1 2 3 4 5 7 8 6. 5 stands right. 6 with 7: 1 2 3 4 5 6 8 7. 7 with 8. That makes five exchanges, so fifteen moves.

(c) Ask each place: *whose barrel belongs here, and where does it stand now?* Place 1 waits for barrel 1, which stands in place 3. Place 3 waits for barrel 3, which stands in place 1. This closes a **ring** of two. Places 2 and 5 are a ring, too. And 4, 7, 6, 8: place 4 waits for barrel 4 (in place 7), place 7 for barrel 7 (in place 6), place 6 for barrel 6 (in place 8), place 8 for barrel 8 (in place 4).

{% include figure.html name="al-barrels" caption="Three rings. Within a ring each barrel can go straight to its place, as soon as one has been set aside." %}

For each ring: set the first barrel aside, then fill place after place, at the end put back the first one. A ring with m barrels takes m + 1 moves: 3 + 3 + 5 = 11.

(d) Number of barrels in the wrong place, plus the number of rings. At most half as many rings as barrels are possible, all of them rings of two: 8 + 4 = 12.

**Check.** (b) and (c) fit together: a ring with m barrels takes m − 1 exchanges, 1 + 1 + 3 = 5 ✓. And (a) has nothing to do with it: 11 is a coincidence. With exchanges of three moves each it would be 33.

**Answer:** (a) 11. (b) 5. (c) Three rings, 3 + 3 + 5 moves. (d) Wrong barrels plus rings; at most 12.

</details>

### Stretch

**11.** *Crossing out.* To find all primes up to n, write down 2 to n. Take the smallest number that is not crossed out and has not been taken yet, and cross out all its multiples, from its double on. Go on until this number is above √n. What is left is prime.

- (a) How many strokes are made for n = 100? (Some numbers are crossed out more than once. Count each stroke.)
- (b) Why may one stop at √n?
- (c) Give a simple bound from above for n = 1,000,000, by pretending that one crosses out the multiples of *every* number up to 1,000, not only those of primes.
- (d) The sum of 1/p over the primes up to 1,000 is 2.198. How many strokes are there really? What would be the cost of testing each number by itself, by dividing by all numbers up to its root?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Taken are 2, 3, 5 and 7. For p there are 100/p multiples, rounded down, without p itself: 49 + 32 + 19 + 13 = 113.

(b) If a number up to n is not prime, it is a product of two factors, and one of them is at most √n. This one has a prime factor that is at most √n, too. So it has been crossed out.

(c) The number i has fewer than n/i multiples. Together fewer than

$$n\left(\tfrac12 + \tfrac13 + \dots + \tfrac1{1000}\right) = 6.49\,n$$

So fewer than 6.5 million.

(d) About 2.198 n less 168 (each of the 168 primes up to 1,000 does not cross out itself), about 2.2 million. Two strokes for each number. The sum of 1/p grows incredibly slowly, like the logarithm of the logarithm. Testing each number by itself ends early for most numbers, but a prime p really costs √p divisions. There are 78,498 primes up to a million, and their roots add up to 51 million.

**Check.** A program that counts the strokes gives 2,197,839 ✓. In (a) 74 numbers up to 100 are not prime and larger than 1. They get 113 strokes, so many get two or more, for example 6 and 30.

**Answer:** (a) 113. (b) One factor is at most √n. (c) 6.5 million. (d) 2.2 million; more than 50 million.

</details>

**12.** *A bound for everybody.* With one comparison one learns "yes" or "no". So after k comparisons a method has seen one of at most $$2^k$$ different rows of answers.

- (a) Five numbers can stand in 5! = 120 orders. Why does no method in the world sort five numbers with only six comparisons?
- (b) Somebody thinks of a number from 1 to 1,000. How many yes-or-no questions are needed at least? Is that enough?
- (c) Two sorted heaps with 5 slips each are laid together. In how many ways can the slips of the two heaps be mixed? What follows? The method of the last lesson takes 9 comparisons at most.
- (d) A post office sorts 5,000 letters by a code with 4 digits: first into ten boxes by the *last* digit, then all together again in that order into ten boxes by the third, then by the second, then by the first. That takes 20,000 throws. But $$\log_2(5000!) = 54{,}200$$. Has the post office broken the bound?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Two different orders must lead to different rows of answers. Otherwise the method would do the same thing for both of them, and one of the two would come out wrong. Six comparisons give at most 64 rows of answers, fewer than 120. So at least seven are needed. (Seven are enough, too, but the method is too long for this page. It is the one behind the numbers h(7) = 13 and h(9) = 19 in the paper of the last lesson.)

(b) $$2^9 = 512$$ is too little, $$2^{10} = 1{,}024$$ is enough: at least ten. And ten do it, if each question halves what is left.

(c) Among the 10 places choose the 5 for the first heap: 252 ways. $$2^7 = 128$$ is too little, so at least 8. Between 8 and 9 this bound leaves a gap. (For two heaps of the same size n the truth is 2n − 1, so 9. One needs a finer argument for that.)

(d) No. The bound counts yes-or-no answers. A look at a digit has *ten* possible answers. The bound now reads: with k looks at most $$10^k$$ rows of answers. And the post office may only do this because the codes are short.

**Check.** (d) $$\log_{10}(5000!) = 16{,}300$$, and the post office needs 20,000 looks. No contradiction ✓.

**Answer:** (a) 64 is less than 120. (b) Ten, and that is enough. (c) 252; at least 8. (d) No, it asks questions with ten answers.

</details>

**13.** *The average of the last lesson.* The sorting method with a random cutting slip compares each slip of a heap with the cutting slip and then goes on in both parts. Give the slips their final ranks 1 to n. Take two ranks i < j.

- (a) Look at the ranks from i to j. As long as the cutting slip is outside of them, they stay together. Show: i and j are compared with each other exactly when the first cutting slip *from this group* is i or j.
- (b) What is the chance for that?
- (c) Add up over all pairs for n = 3.
- (d) Do it for general n, and compare with the formula $$2(n+1)H_n - 4n$$ of [lesson 5.11](/math/advanced-algebra/partial-fractions/).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) If the first cutting slip from the group is strictly between i and j, then i goes to one part and j to the other, and they never meet again. If it is i or j itself, it is compared with all others of the heap, so also with the other one.

(b) The group has j − i + 1 slips, and each of them is equally likely to be the first. Two of them are good: 2/(j − i + 1).

(c) Neighbours, 1–2 and 2–3: chance 2/2 = 1 each. And 1–3: 2/3. Together 8/3.

(d) There are n + 1 − m pairs whose group has m slips, for m from 2 to n:

$$\begin{aligned} & \sum_{m=2}^{n} (n + 1 - m)\,\frac2m \\[4pt] &= 2(n+1)(H_n - 1) - 2(n - 1) \end{aligned}$$

That is $$2(n+1)H_n - 2n - 2 - 2n + 2$$, and so $$2(n+1)H_n - 4n$$ ✓.

**Check.** n = 3: 2 · 4 · 11/6 − 12 = 44/3 − 12 = 8/3 ✓.

In lesson 5.11 the same formula came from a rule for the whole heap. Here we have not asked how the method goes on at all. We have asked every *pair* of slips only one question: "will you meet?" *An average of a sum may be added up piece by piece, even if the pieces hang together.*

**Answer:** (b) 2/(j − i + 1). (c) 8/3. (d) It is the same formula, $$2(n+1)H_n - 4n$$.

</details>

## In a paper

David Gale and Lloyd S. Shapley, *College Admissions and the Stability of Marriage*, The American Mathematical Monthly 69, number 1, January 1962, pages 9 to 15.

**The task.** Students apply to colleges. Each student has an order of the colleges in mind, each college an order of the students. Who goes where? If a college simply writes to the best ones, half of them have already said yes elsewhere. If it waits, the good ones are gone. The authors ask for something modest. Whatever comes out, one thing must not happen: that a student and a college who are *not* together would both rather have each other than what they got. Such a pair would go off together the next day, and the whole plan would come apart. The authors call a plan without such a pair *stable*. Today one speaks of a **stable matching**.

To begin with they make the problem smaller. Every college takes only one student. Then it is no longer about colleges. "A certain community consists of n men and n women", and everybody has ranked everybody on the other side. Is there always a stable set of marriages?

**The idea.** The authors do not prove it by thinking about all sets of marriages. *They write down an algorithm that finds one.*

> To start, let each boy propose to his favorite girl. Each girl who receives more than one proposal rejects all but her favorite from among those who have proposed to her. However, she does not accept him yet, but keeps him on a string to allow for the possibility that someone better may come along later.

Whoever has been rejected goes to the next name on the list. Again each of those asked keeps only the best one so far. And so on, until everybody has been asked. Then all the strings become marriages. We will say *the side that asks* and *the side that is asked*, because the method does not care who is who.

**Count along.** Here is the paper's first example, three on each side. The Greek letters ask, the Latin ones are asked. In each field the first number says how high the Greek letter ranks the Latin one, the second number says it the other way round.

| asks | A | B | C |
| --- | --- | --- | --- |
| **α** | 1, 3 | 2, 2 | 3, 1 |
| **β** | 3, 1 | 1, 3 | 2, 2 |
| **γ** | 2, 2 | 3, 1 | 1, 3 |

α asks A, β asks B, γ asks C. Everybody has been asked, and it is over after one stage. The Greek letters all have their first choice, the Latin ones all their *last*. Is it stable? A would rather have β, but β is happy. In every pair that is not together somebody does not want to change.

Now the other side asks. A asks β, B asks γ, C asks α. Over again, and now it is the other way round. Both results are stable.

**Work it.**

- (a) In the same table there is a third stable set of marriages. Find it.
- (b) The paper gives an example with four on each side, "which requires ten iterations". Carry it out. Write into each field the stage in which the Greek letter asks the Latin one.

| asks | A | B | C | D |
| --- | --- | --- | --- | --- |
| **α** | 1, 3 | 2, 2 | 3, 1 | 4, 3 |
| **β** | 1, 4 | 2, 3 | 3, 2 | 4, 4 |
| **γ** | 3, 1 | 1, 4 | 2, 3 | 4, 2 |
| **δ** | 2, 2 | 3, 1 | 1, 4 | 4, 1 |

- (c) The method ends "in at most $$n^2 - 2n + 2$$ stages". The paper gives no reason for this number. Find one. (Who pays?)
- (d) Why is the result stable?
- (e) Take the first table again. The Greek letters ask. A decides to lie and lets everybody know: "I would rather stay alone than have α." What happens? Who wins, who loses?
- (f) Four students want to share two rooms, two and two. α likes β best, β likes γ best, γ likes α best, and all three like δ least. Show that no way of sharing is stable.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Everybody gets the second choice: α with B, β with C, γ with A. Test: α would rather have A, but A has γ and ranks α last. In the same way for β and B, and for γ and C.

(b)

| asks | A | B | C | D |
| --- | --- | --- | --- | --- |
| **α** | 1 | 5 | **9** | – |
| **β** | 1 | 2 | 6 | **10** |
| **γ** | **7** | 1 | 3 | – |
| **δ** | 4 | **8** | 1 | – |

At first A gets two requests and rejects β. β asks B, and B rejects γ. γ asks C, and C rejects δ. So it goes round and round, one rejection in each stage, until in stage 10 somebody has to ask D. The result, in bold: α with C, β with D, γ with A, δ with B.

(c) *Each stage except the last one has at least one rejection.* Otherwise it would have been over. So count the rejections. One of the Latin letters is asked last of all, for the first time. When this happens, everybody has been asked, and each of them holds one Greek letter. So nobody is free any more, and it is over. This one therefore never rejects anybody. Each of the n − 1 others can reject n − 1 Greek letters at most, because one is kept. So there are at most (n − 1)² rejections, and at most

$$(n-1)^2 + 1 = n^2 - 2n + 2$$

stages. In (b) this is 16 − 8 + 2 = 10. *The authors' example reaches the bound.*

(d) Suppose that α would rather have A than the partner whom α has got. α asks from the top of the list down. So α has asked A before, and was rejected for somebody whom A liked better. From then on A has only ever changed to somebody still better. So A does not want α, and there is no such pair.

(e) α is rejected and asks B. B likes α better than β and rejects β. β asks C, and C rejects γ. γ asks A, and A says yes. After four stages the result of (a) has come out. A now has the second choice in place of the last one, *by a lie*. B and C have profited, too. All three Greek letters have lost.

(f) One of the three must share with δ. Say it is α. Then β and γ are together. But γ likes α best, and α likes everybody better than δ. So γ and α go off together. The three stand in a ring, so it is the same with β or γ in the room with δ.

**Check.** (c) for n = 1: one stage, 1 − 2 + 2 = 1 ✓. For n = 2 the bound is 2: both ask the same one, one of them is rejected and asks the other one ✓. (b) has 3 + 4 + 3 + 3 = 13 requests. There were 9 = 3² rejections, and 4 requests were kept ✓.

**Answer:** (a) α–B, β–C, γ–A. (b) Ten stages; α–C, β–D, γ–A, δ–B. (c) At most (n − 1)² rejections, and one last stage. (d) Whoever was rejected, was rejected for somebody better. (e) A moves up to the second choice, and all who ask lose. (f) Somebody always wants to get away from δ and finds a partner.

</details>

**What came out.** There is always a stable set of marriages, and the method finds it. Then the authors go back to the colleges. A college with 100 places simply keeps the 100 best ones on its string. In the last section they ask themselves whether this has any use, and they say only that some of the ideas "might usefully be applied to certain phases of the admissions problem". They did not know that something like it had been in use since 1952: in this way young doctors in the USA were shared out among the hospitals, year after year. Alvin Roth pointed this out later. In 2012 Roth and Shapley received the Nobel Prize in Economic Sciences for work that includes this method. David Gale was no longer alive.

**Read closely.** Three things.

*First, a number in brackets.* "Eventually (in fact, in at most $$n^2 - 2n + 2$$ stages) every girl will have received a proposal". Then the text goes on, as if nothing had been said. In a bracket like this there is often an hour of work, and it is yours. And look at the example "which requires ten iterations". The authors do not say that ten is *exactly* their bound for n = 4. Together the two are what "Why the worst case needs two proofs" asked for, at least for n = 4: never more, and really so much. The examples of a good paper are chosen with care. Put them into the formulas.

*Second, "optimal" for whom?* The second theorem says that every student is at least as well off as under any other stable plan. So the method is called optimal. For the *colleges* it is the worst of all stable plans. The first example shows how bad it can be: three first choices on one side, three last ones on the other. (That it is *always* the worst for the side that is asked needs a proof. It was given later.) The authors do not hide that they have chosen: "the colleges exist for the students rather than the other way around". That is a decision and not a theorem. *When you read "optimal", ask: for whom, and among what?*

*Third, what is not in the paper.* The proof assumes that everybody tells the truth. Part (e) shows that somebody who is asked may win by a lie. Later it was proved that nobody of those who *ask* can win anything by lying alone. So if one builds such a system, one should let those ask whose honesty one needs. And the shared rooms of part (f) show that the two sides are needed: without them there may be no stable plan at all.

**Four things for a reader.**

- To show that something exists, one may give a method that finds it. Then two things are to be proved: that the method ends, and that the result is right.
- For the end, look for what is used up. Here it is the names on the lists.
- Take the smallest example of the paper and turn it round: let the other side ask, let one of them lie.
- There are nearly no formulas in this paper. The authors are proud of it, and in the end they say what mathematics is for them: "any argument which is carried out with sufficient precision is mathematical".

## In code

Optional. Nothing later depends on it.

The program counts the inner steps of three double loops and divides by a growth. Then it lets the method of Gale and Shapley run on the slowest tables there are. They are built after the example with the ten stages.

```python
import random
from math import log2


def steps(n, inner):
    """Count the inner steps of two loops, one inside the other."""
    return sum(1 for i in range(1, n + 1) for _ in inner(i, n))


def doubling(i, _):
    j = 1
    while j <= i:
        yield j
        j *= 2


def court(asking, answering):
    """Gale and Shapley. asking[a] lists whom a wants, best first.
    answering[b] lists the same for b. Gives pairs, stages, requests."""
    place = [{a: k for k, a in enumerate(row)} for row in answering]
    tried = [0] * len(asking)
    held, free, stages = {}, list(range(len(asking))), 0
    while free:
        stages += 1
        sent_away = []
        for a in free:
            b = asking[a][tried[a]]
            tried[a] += 1
            if b in held and place[b][held[b]] < place[b][a]:
                sent_away.append(a)
            else:
                if b in held:
                    sent_away.append(held[b])
                held[b] = a
        free = sent_away
    return held, stages, sum(tried)


def slowest(n):
    """The table of the paper with ten stages, for any size n."""
    m = n - 1
    asking = [[(s + k) % m for k in range(m)] + [m]
              for s in [0] + list(range(m))]
    answering = [[(b + 2 + k) % n for k in range(n)] for b in range(n)]
    return asking, answering


if __name__ == "__main__":
    loops = (
        ("j up to i", lambda i, n: range(1, i + 1), lambda n: n * n),
        ("strides of i", lambda i, n: range(i, n + 1, i),
         lambda n: n * log2(n)),
        ("j doubles", doubling, lambda n: n * log2(n)),
    )
    for name, inner, growth in loops:
        counts = [steps(n, inner) for n in (250, 500, 1000)]
        print(f"{name:13}", *(f"{c:8,}" for c in counts), "   quotient",
              *(f"{c / growth(250 * 2**k):.3f}" for k, c in enumerate(counts)))
    for n in (4, 5, 10, 30):
        _, stages, asked = court(*slowest(n))
        print(f"n = {n:2}: {stages:3} stages, bound {n * n - 2 * n + 2:3};"
              f" {asked:3} requests, bound {n * n - n + 1:3}")
```

It prints:

```text
j up to i       31,375  125,250  500,500    quotient 0.502 0.501 0.500
strides of i     1,421    3,190    7,069    quotient 0.714 0.712 0.709
j doubles        1,753    3,998    8,987    quotient 0.880 0.892 0.902
n =  4:  10 stages, bound  10;  13 requests, bound  13
n =  5:  17 stages, bound  17;  21 requests, bound  21
n = 10:  82 stages, bound  82;  91 requests, bound  91
n = 30: 842 stages, bound 842; 871 requests, bound 871
```

The first quotient settles at ½. The second goes down very slowly to ln 2 = 0.693, the third goes up slowly towards 1. Slowly means: the difference shrinks like 1/log n. With such quotients one must not lose patience. That the bound of the paper is true was proved in (c). The lower half shows that for these n it cannot be made smaller: for each of them there is a table that reaches it.

**Your turn.** With three on each side there are $$6^3 \cdot 6^3 = 46{,}656$$ different tables. Let the method run on all of them, and count how many stages it takes. Then draw large tables at random and compare the average number of requests with n times the harmonic number.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
from collections import Counter
from itertools import permutations, product

rows = list(permutations(range(3)))
tables = list(product(rows, repeat=3))
found = Counter(court(a, b)[1] for a in tables for b in tables)
print("all tables for n = 3:", *(f"{s}: {found[s]:,}" for s in sorted(found)))

random.seed(1962)
for n in (10, 30, 100):
    rounds = 500
    asked = 0
    for _ in range(rounds):
        side = [[random.sample(range(n), n) for _ in range(n)]
                for _ in range(2)]
        asked += court(*side)[2]
    harmonic = sum(1 / k for k in range(1, n + 1))
    print(f"n = {n:3}: {asked / rounds:9,.1f} requests on average,"
          f" n times H(n) is {n * harmonic:9,.1f}")
```

It prints, below the lines from above:

```text
all tables for n = 3: 1: 10,368 2: 18,144 3: 14,256 4: 3,240 5: 648
n =  10:      24.2 requests on average, n times H(n) is      29.3
n =  30:     106.4 requests on average, n times H(n) is     119.8
n = 100:     499.4 requests on average, n times H(n) is     518.7
```

Five stages, the bound for n = 3, are needed in 648 of 46,656 tables, one in 72. For n = 100 the worst case has 9,901 requests, and the average has about five hundred. *The worst day is real, but it must be built by hand.*

That the average stays below n times the harmonic number has a simple reason. As long as somebody has not been asked yet, every new request goes to a name drawn at random. It is the sticker album: it takes n · H requests on average until each of the n names has been drawn once ([lesson 14.4](/math/probability-and-statistics/expectation/)). And names that have already said no are not asked again, which saves a little.

</details>
