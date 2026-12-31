---
title: "Divide-and-Conquer Recurrences"
description: "A box with 4,096 slips stands on the table, and three people want something from it before midnight. One wants the slips sorted, one wants only the middle one, one wants each slip compared with each form. All three jobs can be shared out in the same way, by cutting the box in halves. One then takes 14 hours, one two hours and one half a year. You learn to see this from the rule alone, before anybody touches a slip: count the jobs, see how much smaller they get, and ask whether the work sits at the top, at the bottom or everywhere. With it you plan the photographs of a painted ceiling, find out why sixty helpers are hardly faster than ten, look into a lung, and catch three slips in a famous paper of five authors."
level: Advanced
time: 5 h
math: true
prereqs:
  - /math/advanced-algebra/recurrences/
  - /math/limits-and-continuity/orders-of-growth/
next:
  - /math/discrete-mathematics/analysing-an-algorithm/
---

## The problem

The city run is over. 4,096 people have run, and at the finish each of them has thrown a slip with name and time into a box. The computer is down. It is six in the evening, and three people stand around the table of Zora, who is in charge of the results.

*The announcer* wants the slips **sorted**, from the fastest to the slowest.

*The newspaper* wants only **the middle one**: the time that half of the runners have beaten.

*The referee* wants each slip **compared** with each of the 4,096 entry forms, side by side. Somebody has started twice under two names, and only the handwriting can show it.

Zora has one idea for all three. "Cut the job in halves and give the halves away. Whoever gets a half does the same. In the end each person has almost nothing to do."

{% include figure.html name="dq-cut" caption="The box is cut in halves, and the halves again. After twelve cuts each heap is a single slip." %}

It is a good idea, and it is used in thousands of programs. But see what comes out when each movement of a slip or each comparison takes one second:

| Job | Seconds | That is |
| --- | --- | --- |
| sorting | 49,152 | 14 hours |
| the middle | 8,190 | 2¼ hours |
| comparing (without the carrying) | 16.8 million | half a year |

The same box, the same idea, the same twelve cuts.

- Why are the three so different, although each of them is cut in the same way?
- How can one see it *from the rule*, before anybody begins?
- *And where must one save, if one wants to save?*

## Building the idea

### Step 1: Sorting, or every row the same

First the announcer. A person with a heap of n slips cuts it in the middle, has both halves sorted and gets them back. Then this person lays the two sorted halves together: look at the two top slips, take the faster one, and so on. Each slip is moved once. That makes n seconds. (This way of sorting is called **merge sort**.)

Write T(n) for all the seconds that a heap of n slips costs, with everything that is done further down. Then

$$T(n) = 2\,T\!\left(\tfrac n2\right) + n$$

Cutting a problem into smaller ones of the same kind is called **divide and conquer**, and such a rule a **divide-and-conquer recurrence**. You met this one in [lesson 5.6](/math/advanced-algebra/recurrences/). There you solved it with a change of the variable. Here we look at it row by row, because this way works for *all* rules of the kind.

In the top row there is one job, and it costs 4,096. In the next row there are two jobs with 2,048 each. Together they cost 4,096. In the row below there are four with 1,024 each: 4,096. *Each row costs the same.* From 4,096 to 1 there are twelve halvings, so twelve rows.

$$12 \cdot 4{,}096 = 49{,}152$$

In general that is n · $$\log_2 n$$. This picture with its rows is called the **recursion tree**.

### Step 2: The middle, or the top counts

Now the newspaper. Take a slip out of the box, say with the time 52 minutes. Make two heaps, faster and slower. That costs about n seconds. Now count. If there are 2,300 slips in the faster heap, the middle one, number 2,048, must be in it. *The other heap can go back into the box.* No one has to look at it again.

Suppose for now that the slip that you take always cuts the heap nearly in the middle, without being the wanted one itself. (That is a bold assumption. Example 3 and the paper are about it.) Then

$$M(n) = M\!\left(\tfrac n2\right) + n$$

There is only *one* job in each row, and it is half as large as the one before:

$$4{,}096 + 2{,}048 + 1{,}024 + \dots + 2 = 8{,}190$$

This is a geometric series with the ratio ½ ([lesson 5.4](/math/advanced-algebra/infinite-geometric-series/)). However long it is, the sum stays below 2n. The first row alone is half of everything. *All the other rows together are only an echo of the first.*

### Step 3: Comparing, or the bottom counts

The referee has two boxes, n slips and n forms. Cut both in halves. Then there are *four* jobs: first half with first half, first with second, second with first, second with second. If one of them is left out, some pair is never compared. Carrying the halves to the four tables costs, let us say, n seconds.

$$C(n) = 4\,C\!\left(\tfrac n2\right) + n$$

In the top row: one job, 4,096 seconds. Next row: four jobs with 2,048 each, so 8,192. Next row: sixteen with 1,024, so 16,384. *Each row costs twice as much as the one above.* The last row, where one slip lies beside one form, has $$4^{12}$$ jobs. That is 4,096², or 16.8 million: each slip beside each form, once.

Here the rows *above* are the echo. All of them together, with all the carrying in twelve rows, cost about as much as the last row alone. (The table at the beginning shows only the comparing. With the carrying it is 33.6 million seconds, more than a year.)

{% include figure.html name="dq-three" caption="Where the work sits. The three trees have the same number of rows." %}

### Step 4: One number decides

What was different? In each tree, two things happen from one row to the next.

- There are more jobs: **a** times as many.
- Each job is smaller: its size is divided by **b**. So its own cost falls, too.

If the cost on the spot is $$n^c$$, then a job with a size divided by b costs $$b^c$$ times less. So from row to row the cost is multiplied by

$$\text{factor} = \frac{a}{b^c}$$

| Job | a | b | c | Factor |
| --- | --- | --- | --- | --- |
| sorting | 2 | 2 | 1 | 1 |
| the middle | 1 | 2 | 1 | ½ |
| comparing | 4 | 2 | 1 | 2 |

That is the whole secret. *Factor below 1: the rows fade away, and the top row counts. Factor above 1: the rows swell, and the bottom row counts. Factor exactly 1: all rows count, and one has to know how many there are.*

{% include figure.html name="dq-tree" caption="The general tree. From row to row there are a times as many jobs, and each is b times smaller." %}

### Step 5: How wide is the bottom?

If the bottom counts, one must know how many jobs there are in it. After k cuts the size is $$n/b^k$$. It is 1 when $$b^k = n$$, so after $$k = \log_b n$$ cuts. By then there are $$a^k$$ jobs:

$$a^{\log_b n} = n^{\log_b a}$$

The two sides are the same number. Take the logarithm of both and you get $$\log_b n \cdot \log_b a$$ twice. The right side is the useful one, since it says how the bottom grows with n: like a power, with the exponent $$\log_b a$$.

For comparing it is $$n^{\log_2 4} = n^2$$. For sorting it is $$n^{\log_2 2} = n$$, one job for each slip. For the middle it is $$n^{\log_2 1} = n^0 = 1$$, a single job.

### Step 6: The master theorem

Now everything can be put into one table. It has a proud name, the **master theorem**. Let a ≥ 1 and b > 1 be fixed, and

$$T(n) = a\,T\!\left(\tfrac nb\right) + n^c$$

| Factor a/bᶜ | What counts | T(n) grows like |
| --- | --- | --- |
| below 1 | the top row | $$n^c$$ |
| exactly 1 | all rows | $$n^c \log n$$ |
| above 1 | the bottom row | $$n^{\log_b a}$$ |

"Grows like" is the Θ of [lesson 8.6](/math/limits-and-continuity/orders-of-growth/): up to a constant factor, for large n.

Many people learn this table by heart, and mix up the cases a year later. You need not. *Work out the factor and see in your mind which way the bars run.*

{% include viz.html type="function-plot" family="sharing" caption="The rows of a tree as bars, from the top row down. Choose how many jobs each job makes, how much smaller they are, and how the cost on the spot grows." %}

*Try it:* begin with 2 jobs, half the size, cost n. All bars are alike. Now go to 3 jobs and look how the weight moves down. Then change the cost to n². It jumps back to the top. For 4 jobs of half the size, which cost makes all rows alike?

### Step 7: Where one must save

The table also says where saving helps.

*If the top counts,* it is no use to polish the lower rows. The first cuts matter. With the newspaper's job, whoever can do the first row in half the time saves 2,048 of the 8,190 seconds, a quarter of everything. The same trick in all of the last six rows together saves 63 seconds.

*If the bottom counts,* the big box at the top hardly matters. The first cut costs the referee 4,096 of 33 million seconds. And even if all the carrying were free, the last row would still be there: half of everything, and it grows like n². What counts is the number a of jobs. Suppose somebody finds a trick by which *three* jobs of half the size are enough in place of the four. That sounds like a saving of a quarter. But the quarter is saved in every row, twelve times over:

$$\left(\tfrac34\right)^{12} = 0.032$$

Only 3 per cent of the jobs in the bottom row are left. The exponent has fallen from 2 to $$\log_2 3 = 1.585$$. For comparing slips there is no such trick, but for multiplying long numbers there is one. Anatoly Karatsuba found it in 1960, and in the paper lab of this stage you read how.

*If all rows count,* one can save in two ways: less work in each row, or fewer rows.

### Step 8: Parts of different size

Real cuts are not always even. The method of the paper at the end leads, with columns of five, to a rule with two different parts:

$$T(n) = T\!\left(\tfrac n5\right) + T\!\left(\tfrac{7n}{10}\right) + n$$

The table of Step 6 does not have it. But the picture does. In the second row there are 0.2n and 0.7n, together 0.9n. In the third row each of the two is cut again in the same way, and that leaves 0.9 of 0.9. *Each row is a tenth shorter than the one above.*

{% include figure.html name="dq-uneven" caption="One part with a fifth and one with seven tenths. What counts is that the two shares together are less than 1." %}

So it is a geometric series with the ratio 0.9, and the sum is at most 10n. The top counts, and T(n) grows like n.

> Add the shares. If the sum is below 1, the work on the spot (here n) wins, and T(n) grows like n. If the sum is exactly 1, all rows are alike, and it is n log n.

## Where the formula comes from

**The sum of the rows.** Let $$n = b^k$$, and let a heap of size 1 cost 1. In row number j, counted from 0, there are $$a^j$$ jobs with the size $$n/b^j$$. The row costs

$$\begin{aligned} a^j \left(\frac{n}{b^j}\right)^{\!c} &= n^c \left(\frac{a}{b^c}\right)^{\!j} \\[4pt] &= n^c\, r^j \qquad\text{with } r = \frac{a}{b^c} \end{aligned}$$

The rows 0 to k − 1 are of this kind, and row k has $$a^k = n^{\log_b a}$$ jobs of cost 1. That is $$n^c r^k$$, since $$n^c = b^{ck}$$. So the last row fits into the same pattern, and

$$T(n) = n^c \left(1 + r + r^2 + \dots + r^k\right)$$

Now look at the bracket.

1. **r < 1.** The bracket lies between 1 and 1/(1 − r), however large k is. So T(n) lies between $$n^c$$ and a fixed multiple of it.
2. **r = 1.** The bracket is k + 1, so $$T(n) = n^c(\log_b n + 1)$$.
3. **r > 1.** The largest member is the last one, $$r^k$$. Read the sum from the end: $$r^k(1 + \tfrac1r + \tfrac1{r^2} + \dots)$$, and that is less than $$r^k \cdot \tfrac{r}{r - 1}$$. So T(n) lies between $$n^c r^k = n^{\log_b a}$$ and a fixed multiple of it.

That is the whole proof.

**When n is no power of b.** 4,096 is a kind number. With 5,000 slips one gets halves of 2,500, 1,250, 625, and then 312 and 313. Must everything be done again? No. If T never gets smaller when n grows, 5,000 lies between 4,096 and 8,192, and so does T. Between two neighbouring powers of b, both $$n^c$$ and $$n^{\log_b a}$$ change by a fixed factor at most. So the way it grows does not change.

**When the parts are uneven.** Let the shares be $$s_1, s_2, \dots$$, each below 1, with the sum s < 1, and let the work on the spot be n. Guess that T(n) ≤ kn, and find out which k makes the guess carry itself:

$$\begin{aligned} T(n) &\le k s_1 n + k s_2 n + \dots + n \\[4pt] &= (ks + 1)\,n \end{aligned}$$

This is at most kn if ks + 1 ≤ k, so if

$$k \ge \frac{1}{1 - s}$$

With s = 0.9 that is k = 10. This is an induction ([lesson 5.5](/math/advanced-algebra/induction/)): the claim for the smaller heaps gives the claim for the larger one. The small heaps at the start must be checked by themselves.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Three questions: how many jobs, how much smaller, how much work on the spot? Multiply the cost of one row by "how many", divide it by "how much cheaper", and you have the factor from row to row. If the rows fade, take the top one. If they swell, count the bottom. If they stay alike, take one row times the number of rows. And if the parts are uneven, add up their shares.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The painted ceiling

Marit documents the ceiling of an old church, painted all over. From a scaffold Marit has taken 4,096 photographs, 64 rows with 64 each. Now they are joined. Four squares are put together to a larger square, and four of these to a still larger one, until there is one picture.

{% include figure.html name="dq-tiles" caption="Joining eight by eight photographs: first the many small seams, then the longer ones, at the end one large cross." %}

At each seam the lines of the painting must meet. For a seam as long as one photograph Marit needs one minute, and this does not depend on how large the photograph is. The last cross goes through the whole ceiling. It is 128 photographs long, and Marit dreads it.

**Asked.** How long does it take in all? Is it worth buying a program that does the last great cross by itself? And how long would it take with photographs of half the width and half the height, for a sharper picture?

**Plan.** Set up the rule. n is the number of photographs in a square, so the side is √n photographs long. Find the factor from row to row.

**Work.** A square of n photographs is made of four squares with n/4. Then there is a cross to be joined, two lines with the length √n each:

$$T(n) = 4\,T\!\left(\tfrac n4\right) + 2\sqrt n$$

So a = 4, b = 4 and c = ½. The factor is

$$\frac{a}{b^c} = \frac{4}{4^{1/2}} = 2$$

*The rows swell. The bottom counts.* The bottom has $$n^{\log_4 4} = n$$ jobs, so T(n) grows like n.

Now the numbers, row by row:

| Squares | Side | Cross | Together |
| --- | --- | --- | --- |
| 1 | 64 | 128 | 128 |
| 4 | 32 | 64 | 256 |
| 16 | 16 | 32 | 512 |
| 64 | 8 | 16 | 1,024 |
| 256 | 4 | 8 | 2,048 |
| 1,024 | 2 | 4 | 4,096 |

The sum is 8,064 minutes, that is 134 hours, more than three weeks of work.

The great cross that Marit dreads takes 128 of these minutes, *less than 2 per cent*. The smallest seams, between single photographs, take half of all the time. A program must help **there**. It is the dullest part of the work, and it is the one that counts.

With photographs of half the width and height there are four times as many. T grows like n, so it takes about four times as long, 4 · 8,064 = 32,256 minutes.

**Close.** Here one can count in a completely different way. In each of the 64 rows there are 63 seams between neighbours, and the same holds for the columns: 2 · 64 · 63 = 8,064 ✓. For four times as many it is 2 · 128 · 127 = 32,512 ✓.

One more look. Suppose that after each join the brightness of the *whole* joined square must be evened out, a quarter of a minute for each photograph. This adds n/4 to the rule. Its own factor is $$4/4^1 = 1$$. So all rows cost the same, 1,024 minutes, six times. That makes 6,144 minutes more. *For each single photograph the seams cost about two minutes, however large the ceiling is. A cost over the whole surface comes back in each row, so on a larger ceiling each photograph costs more.*

### Example 2: Your move. Many hands

Zora is alone with the 4,096 slips, and sorting takes 14 hours. Then Bodo comes through the door, and behind Bodo a whole athletics club. "There are enough of us," says Bodo. "Take as many as you like."

The rule of Step 1 counted *work*: all seconds of all people. The announcer asks something else: *When is it ready?*

Try it for ten minutes before you open the rest.

- (a) Let S(n) be the time until a heap of n slips is sorted, if there is a person free for each job. Two halves can now be sorted at the same moment. What is the rule for S?
- (b) How long does it take for 4,096 slips?
- (c) How many people are busy on the average?
- (d) Compare 8 helpers with 64 helpers. Each first sorts an equal share alone, then they lay the heaps together, two and two.
- (e) Which row holds everything up? Find a way to do it in half the time.
- (f) How much do 64 helpers bring for the newspaper's job, the middle slip?

<details class="check" markdown="1">
<summary>Part (a): the rule for the time</summary>

The two halves are sorted side by side. So one waits for one of them, not for two. Then one person lays them together, n seconds.

$$S(n) = S\!\left(\tfrac n2\right) + n$$

**Answer:** S(n) = S(n/2) + n. It is the rule of the newspaper.

**Close.** The same tree is read in two ways. *Work* is the sum over all jobs. *Time* is the sum along one branch from the top to the bottom.

</details>

<details class="check" markdown="1">
<summary>Part (b): 4,096 slips</summary>

4,096 + 2,048 + … + 2 = 8,190 seconds.

**Answer:** 8,190 seconds, a little more than 2¼ hours.

</details>

<details class="check" markdown="1">
<summary>Part (c): how many are busy</summary>

49,152 seconds of work are done in 8,190 seconds. 49,152/8,190 = 6.0.

**Answer:** Six, on the average. In the first seconds there are 2,048, and in the last hour there is one.

**Close.** In general it is n $$\log_2 n$$ divided by 2n, so half the number of rows. Even for a million slips it is only ten.

</details>

<details class="check" markdown="1">
<summary>Part (d): 8 or 64</summary>

*8 helpers.* Each sorts 512 slips alone: 9 · 512 = 4,608 seconds. Then heaps of 1,024, 2,048 and 4,096 are made: 7,168 seconds. Together 11,776.

*64 helpers.* Each sorts 64 slips alone: 6 · 64 = 384 seconds. Then heaps of 128 up to 4,096: 8,064 seconds. Together 8,448.

**Answer:** 11,776 and 8,448 seconds, so 3¼ and 2⅓ hours. Eight times as many people are 1.4 times as fast.

</details>

<details class="check" markdown="1">
<summary>Part (e): the last merge</summary>

The top counts. The last merge takes 4,096 seconds, half of the whole time, and one person does it while all the others watch.

{% include figure.html name="dq-hands" caption="Who works when. Half of the time belongs to a single person." %}

But two people can do it. One begins at the front and always takes the *faster* of the two slips. The other one begins at the back and always takes the *slower* one. They meet in the middle. Each merge then takes n/2 seconds:

$$S(n) = S\!\left(\tfrac n2\right) + \tfrac n2$$

The sum is 2,048 + 1,024 + … + 1 = 4,095.

**Answer:** The top row. With one person at each end every merge takes half as long, and so does everything: 4,095 seconds.

</details>

<details class="check" markdown="1">
<summary>Part (f): the middle with many hands</summary>

Here the first row is not a merge. It is a comparison of each slip with *one* chosen slip, and such comparisons do not get in each other's way. Each of 64 helpers takes 64 slips and makes two heaps: 64 seconds. Then the 64 pairs of numbers are added up. The next row takes 32 seconds, then 16, and so on.

**Answer:** The slips take about 128 seconds in place of 8,190. Adding up the numbers comes on top of it, in each row. If they are added two and two, as in a tournament, that is 6 more steps in each of the twelve rows, about 70 in all.

**Close.** Sorting took 64 people to a sixth of the time. The middle slip took them to about a fortieth, with the adding up. *Not the amount of work decides how well it can be shared, but the longest chain of things that must wait for each other.*

</details>

### Example 3: Off the usual path. Fast in the test, slow on the day

A year later the computer is back. Greta has written a program that sorts the results. It is the method called quicksort, and it works like the newspaper's job, only that both heaps are followed up: take the first slip as the *cutting slip*, make a heap of the faster ones and a heap of the slower ones, and sort each of them in the same way. Then nothing needs to be laid together at the end.

"Two halves, and n comparisons on the spot," says Greta. "$$T(n) = 2T(n/2) + n$$, factor 1, so n log n." In the test with 100,000 invented times the program is ready after a tenth of a second. On the day of the great run it gets the 100,000 real times. It runs for four minutes. The announcer has gone home.

**Asked.** What happened?

**The wrong turn.** "The rule is right, and n is the same as in the test. So it cannot be the method. The computer must have been busy with something else." Greta orders a faster computer.

**What went wrong.** The times came from the finish. *They were in order already.* The first slip was the fastest of all. The program compared it with 99,999 others and found that one heap was empty and the other had 99,999 slips. Then it took the first one of these, again the fastest.

{% include figure.html name="dq-lopsided" caption="The same number of slips, cut in the middle and cut at the edge." %}

Nobody had promised that the first slip cuts the heap in the middle. In the rule the n/2 was a hope. On this day the true rule was

$$T(n) = T(n-1) + (n - 1)$$

and that is n(n − 1)/2, or 5,000 million comparisons. In the test it had been about 2 million.

**How to notice.** Ask of each part in a rule: "*Who guarantees this?*" In merging, somebody counts the slips and cuts in the middle. That is a promise. In the program the first slip decides, and it owes nobody anything. Then test with the inputs that people really have: in order, in reversed order, with many equal times. An invented random list is the friendliest input there is.

**The right way.** Let chance choose the cutting slip, freshly each time. Then no order of the slips is bad any more. (Against many *equal* times the lot does not help. If all slips show the same time, one heap is empty whichever slip is drawn. For them make a third heap, "just as fast as the cutting slip". It is finished at once.) It is the idea of [the lesson before last](/math/discrete-mathematics/inverses-fermat-and-euler/): the lot is in your hand, and not in the data. The average then holds for *every* order, and it is the one that you found in Problem 8 of [lesson 5.11](/math/advanced-algebra/partial-fractions/): for 100,000 slips about 2 million comparisons.

Must one be afraid of a bad draw now and then? Not much. Say that each cut is as uneven as 30 to 70. Then

$$T(n) = T(0.3\,n) + T(0.7\,n) + n$$

The shares add up to 1, so all rows are alike: at most n in each. Only their number grows. The larger part shrinks by 0.7 each time, and for 100,000 slips that makes 32 rows in place of 17. Still n log n. *An uneven cut costs little, even if it happens each time. A cut at the very edge each time costs everything.* And a slip drawn by lot misses the outer 30 per cent on both sides in four draws out of ten.

**Close.** With 100,000 slips in order: 100,000 · 99,999/2 = 4,999,950,000. At 20 million comparisons in a second that is 250 seconds, a little more than four minutes ✓. And there *is* a way to find a cutting slip that is guaranteed to be good, without any chance. The paper is about it.

## What people get wrong

**1. The wrong row.** Somebody knows that "the larger one wins" and compares n with a. *How to notice:* work out the factor $$a/b^c$$, and say aloud which way the bars run.

**2. Forgetting the logarithm.** With factor 1, one row is not the answer. T(n) = 2T(n/2) + n is not n but n log n. *How to notice:* ask how many rows there are.

**3. n/2 and n − 2.** T(n) = 2T(n − 1) + 1 looks similar, but it doubles with *each single step*. It is $$2^n$$. *How to notice:* does the size get divided, or is something taken away? With "taken away", the master theorem says nothing.

**4. A constant that is thrown away too early.** 100n and n² are not decided by the letter Θ if n is 50. *How to notice:* put in the real n. Problem 10 shows what this means for small heaps.

**5. An exponent that is almost the same.** The cost on the spot is n log n and not n. Then the table of Step 6 does not have the case. The factor from row to row is near 1, but not the same in every row. *How to notice:* there is no c with $$n \log n = n^c$$. Write down the rows (Problem 13).

**6. An average taken for a promise.** "It cuts in the middle" was true on average and false on the day. *How to notice:* ask who guarantees it (Example 3).

**7. Work taken for time.** Many people at once make the waiting shorter and not the work. And they do not make it shorter than the longest chain. *How to notice:* ask whether you add up all jobs, or the jobs along one branch.

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more.

### Warm-up

**1.** Six rules. For each one work out the factor from row to row, say which row counts, and say how T(n) grows.

- (a) T(n) = 3T(n/3) + n
- (b) T(n) = 2T(n/4) + √n
- (c) T(n) = 9T(n/3) + n
- (d) T(n) = T(n/2) + 1
- (e) T(n) = 5T(n/2) + n²
- (f) T(n) = 2T(n/2) + n²

<details class="check" markdown="1">
<summary>Solution</summary>

The factor is always "how many jobs" divided by "how much cheaper each one is".

| Rule | Factor | Counts | Grows like |
| --- | --- | --- | --- |
| (a) | 3/3 = 1 | all | n log n |
| (b) | 2/2 = 1 | all | √n log n |
| (c) | 9/3 = 3 | bottom | n² |
| (d) | 1/1 = 1 | all | log n |
| (e) | 5/4 | bottom | $$n^{2.32}$$ |
| (f) | 2/4 = ½ | top | n² |

In (b) a job with a quarter of the size costs *half*, since the root of ¼ is ½. In (d) the cost on the spot is 1 = $$n^0$$, and this never gets cheaper. This is the search in a telephone book: open it in the middle, throw one half away. In (e) the exponent is $$\log_2 5 = 2.32$$.

**Check.** (c) and (f) both give n², for opposite reasons. In (c) there are $$9^{\log_3 n} = n^2$$ tiny jobs. In (f) there is one big one. Try n = 9 in (c) with T(1) = 1: T(3) = 9 + 3 = 12, T(9) = 108 + 9 = 117. The bottom has 81 of these 117. Try n = 8 in (f): 64 + 32 + 16 + 8 = 120, and the top has 64.

**Answer:** (a) n log n. (b) √n log n. (c) n². (d) log n. (e) About $$n^{2.32}$$. (f) n².

</details>

**2.** T(n) = 3T(n/2) + n, and T(1) = 1.

- (a) Find T(2), T(4) and T(8) by hand.
- (b) Somebody says that there is an exact formula for the powers of two, $$T(n) = 3n^{\log_2 3} - 2n$$. Test it with your three numbers.
- (c) Get the formula from the rows. (Write n = $$2^k$$, and add up.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) T(2) = 3 · 1 + 2 = 5. T(4) = 3 · 5 + 4 = 19. T(8) = 3 · 19 + 8 = 65.

(b) For n = 2 we have $$2^{\log_2 3} = 3$$, and 9 − 4 = 5 ✓. For n = 4 it is 9, and 27 − 8 = 19 ✓. For n = 8 it is 27, and 81 − 16 = 65 ✓.

(c) Row j costs $$n(3/2)^j$$, for j from 0 to k. The sum of a geometric series:

$$\begin{aligned} n \cdot \frac{(3/2)^{k+1} - 1}{3/2 - 1} &= 2n\left(\tfrac32\left(\tfrac32\right)^k - 1\right) \\[4pt] &= 3n\,\frac{3^k}{2^k} - 2n \end{aligned}$$

With n = $$2^k$$ the first part is $$3 \cdot 3^k$$, and $$3^k = 3^{\log_2 n} = n^{\log_2 3}$$.

**Check.** Put the formula into the rule: three times $$(3 \cdot 3^{k-1} - 2 \cdot 2^{k-1})$$ is $$3 \cdot 3^k - 3 \cdot 2^k$$, and with $$2^k$$ added it is $$3 \cdot 3^k - 2 \cdot 2^k$$ ✓.

**Answer:** (a) 5, 19, 65. (b) It gives the same three numbers. (c) It is the sum of the rows $$n(3/2)^j$$.

</details>

**3.** T(n) = 4T(n/2) + n², and T(1) = 1. Take n = 16.

- (a) Write down for each row how many jobs there are, how large they are and what the row costs.
- (b) How large is T(16)?
- (c) Give a formula for all powers of two.

<details class="check" markdown="1">
<summary>Solution</summary>

(a)

| Row | Jobs | Size | Cost |
| --- | --- | --- | --- |
| 0 | 1 | 16 | 256 |
| 1 | 4 | 8 | 256 |
| 2 | 16 | 4 | 256 |
| 3 | 64 | 2 | 256 |
| 4 | 256 | 1 | 256 |

(b) 5 · 256 = 1,280.

(c) There are $$\log_2 n$$ + 1 rows, each with n²: T(n) = n²($$\log_2 n$$ + 1).

**Check.** From below: T(2) = 4 + 4 = 8, T(4) = 32 + 16 = 48, T(8) = 192 + 64 = 256, T(16) = 1,024 + 256 = 1,280 ✓.

**Answer:** (b) 1,280. (c) n²($$\log_2 n$$ + 1).

</details>

**4.** Write each of these as a plain power of n. Then test it with n = 64.

- (a) $$4^{\log_2 n}$$
- (b) $$3^{\log_9 n}$$
- (c) $$2^{\log_8 n}$$
- (d) $$7^{\log_2 n}$$

<details class="check" markdown="1">
<summary>Solution</summary>

The two numbers may change places: $$a^{\log_b n} = n^{\log_b a}$$.

(a) $$n^{\log_2 4} = n^2$$. For 64: $$4^6 = 4{,}096 = 64^2$$ ✓.

(b) $$n^{\log_9 3} = n^{1/2}$$, the root of n. For 64 it is 8.

(c) $$n^{\log_8 2} = n^{1/3}$$. For 64: $$\log_8 64 = 2$$, and $$2^2 = 4$$, the cube root of 64 ✓.

(d) $$n^{\log_2 7} = n^{2.807}$$. For 64: $$7^6 = 117{,}649$$. This number stands in the rule of Strassen for multiplying matrices, seven jobs of half the size (paper of [lesson 5.6](/math/advanced-algebra/recurrences/)).

**Check.** (b) directly: $$\log_9 64 = 1.893$$, and $$3^{1.893} = 8.00$$ ✓. (d) 64³ = 262,144. The saving against the third power is more than one half, already for 64.

**Answer:** (a) n². (b) √n. (c) $$n^{1/3}$$. (d) $$n^{2.807}$$.

</details>

**5.** True or false? Give a reason or an example against it.

- (a) 2T(n/2) + n and 2T(n/2) + 100n grow in the same way.
- (b) 2T(n/2) + n and 3T(n/2) + n grow in the same way.
- (c) If the bottom row counts, one may forget the cost on the spot.
- (d) In T(n) = 2T(n − 1) + 1 there are two jobs, and the cost on the spot is 1. So T(n) grows like n.
- (e) Cutting into three heaps in place of two is faster, since the tree has fewer rows.
- (f) If the factor is below 1, the top row costs more than all the others together.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *True.* Both are like n log n. The second one takes up to a hundred times as long, and that is no small thing in real life. But it stays a hundred, for all n.

(b) *False.* n log n against $$n^{1.585}$$. The one small number in front of T changes the growth.

(c) *False.* It does not change the growth, but it changes the number. In comparing two boxes the carrying was half of all the work.

(d) *False.* The size is not divided here, one is only taken away. There are n rows, and the last one has $$2^{n-1}$$ jobs. T(n) is about $$2^n$$.

(e) *False,* at least not for this reason. There are fewer rows, $$\log_3 n$$ in place of $$\log_2 n$$. But laying three heaps together takes up to two looks for each slip: which of the three top slips is the fastest? Two looks times $$\log_3 n$$ is 1.26 · $$\log_2 n$$.

(f) *False.* With the factor 0.9 the top row is only a tenth of the whole. It is true for factors up to ½.

**Check.** (e) 2/$$\log_2 3$$ = 2/1.585 = 1.26 ✓. (f) The whole sum is at most 1/(1 − r) times the top row. For r = 0.9 this is 10, for r = ½ it is 2.

**Answer:** Only (a) is true.

</details>

### In the wild

**6.** *An unfair silver medal.* In 1883 Lewis Carroll, who wrote "Alice's Adventures in Wonderland" and taught mathematics, complained in a newspaper about tennis tournaments. Whoever loses a match is out. The winner of the final is the best player, and the second prize goes to the loser of the final. Suppose that there is a clear order among 32 players, and the better one always wins.

- (a) How many matches are played, and in how many rounds? Write a rule in the style of this lesson for each of the two.
- (b) The players are drawn at random. How likely is it that the second best gets the second prize?
- (c) Who can be the second best? How many candidates are there after the final?
- (d) Find the true second best with as few further matches as you can. How many matches are played in all?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A tournament is a tree that is read from the bottom to the top. Two halves each find their best player, then there is one match.

(a) Matches: W(n) = 2W(n/2) + 1, with W(1) = 0. The factor is 2, the bottom counts: 16 + 8 + 4 + 2 + 1 = 31. Quicker: each match throws out one player, and 31 must go. Rounds: R(n) = R(n/2) + 1, that is $$\log_2 32$$ = 5.

(b) The best player stands somewhere in one half of the draw. For the second best 31 places are left, and 16 of these are in the other half. Only from there one meets the best in the final and not before. 16/31 = 0.52.

(c) The second best loses against nobody but the best. So look at the five players who have lost to the winner, one in each round.

{% include figure.html name="dq-knockout" caption="With eight players: only those who have lost to the winner can be the second best." %}

(d) Five candidates, and four matches find the best of them. 31 + 4 = 35.

**Check.** In general n − 1 + $$\log_2 n$$ − 1 = n + $$\log_2 n$$ − 2, for 32 players 32 + 5 − 2 = 35 ✓. With 4 players: 3 matches, then the two who lost to the winner play once. That is 4 = 4 + 2 − 2 ✓. In 1964 S. S. Kislitsin proved that no other plan can do with fewer in the worst case.

**Answer:** (a) 31 matches in 5 rounds. (b) 16/31, a little more than one half. (c) The five who lost to the winner. (d) 35.

</details>

**7.** *Sixteen times branching.* The windpipe branches into two tubes, each with a diameter of 1.2 cm and a length of 4.8 cm. These two are the first generation. Each tube branches again into two, and so on, sixteen generations in all. In a simple model each branch has 0.794 times the diameter and 0.794 times the length of the tube before ($$0.794 = 2^{-1/3}$$).

- (a) By which factor does the volume of all tubes change from generation to generation? What is the volume of the first generation, and of all sixteen?
- (b) The same for the inner surface. In which generations does most of it lie?
- (c) Half a litre of air flows in each second. How fast is it in the first generation, and how fast in the sixteenth?
- (d) A spray should cover the inside of all tubes. What does the tree say?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** a = 2, and the size shrinks by b = $$2^{1/3}$$. The volume has the exponent 3, the surface the exponent 2, both in the length.

(a) The factor is $$2/(2^{1/3})^3 = 2/2 = 1$$. *Every generation has the same volume.* The first one: 2 · π/4 · 1.2² · 4.8 = 10.9 cm³. All sixteen: 174 cm³.

(b) The factor is $$2/(2^{1/3})^2 = 2^{1/3} = 1.26$$. The first generation has 2 · π · 1.2 · 4.8 = 36.2 cm². The sixteenth has $$2^{15/3} = 32$$ times as much, 1,158 cm². The sum is

$$36.2 \cdot \frac{2^{16/3} - 1}{2^{1/3} - 1} = 5{,}475 \text{ cm}^2$$

The last three generations alone have 51 per cent of it.

{% include figure.html name="dq-lung" caption="The same tree, measured in two ways. The volume is the same in all rows, the surface sits at the bottom." %}

(c) The cross-section also has the exponent 2 and grows by 1.26 each time, from 2.26 cm² to 72.4 cm². So the speed falls from 500/2.26 = 221 cm in a second to 6.9 cm in a second.

(d) The spray must get far down, where half of the surface is. A spray that lands in the first five generations reaches less than 6 per cent of it.

**Check.** The sum of the last three: 1,158 · (1 + 0.794 + 0.630) = 2,807, and 2,807/5,475 = 0.51 ✓. The first five: 36.2 + 45.6 + 57.5 + 72.4 + 91.2 = 303 cm², and 303/5,475 = 0.055 ✓.

In real lungs the tubes are not so regular. For the volume of the airways one measures about 150 cm³ in adults, and the model is not far from it.

**Answer:** (a) By 1; 10.9 cm³ and 174 cm³. (b) By 1.26; half of it in the last three. (c) 2.2 metres and 7 centimetres in a second. (d) It must reach the finest tubes.

</details>

**8.** *How alike are two tastes?* Faye has put eight films in order, from the best to the worst, and numbered them 1 to 8. Dov orders the same films. In Faye's numbers Dov's list reads 3 1 4 8 2 5 7 6. Two films are *turned round* if Faye and Dov disagree about which of the two is better.

- (a) How many pairs of films are there, and how many of them are turned round? Compare each with each.
- (b) Cut Dov's list in the middle. How many turned pairs are inside the left half, inside the right half, and across?
- (c) Sort both halves. Now lay them together and find a way to count the pairs across *while you do it*.
- (d) A music service compares two people with 131,072 (= $$2^{17}$$) songs each. How many steps does it take with (c), and how many if each pair is looked at?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The pairs inside the halves are two jobs of the same kind. The pairs across are the work on the spot.

(a) There are 8 · 7/2 = 28 pairs. Turned round are those where the larger number stands first: 3 before 1 and 2; 4 before 2; 8 before 2, 5, 7, 6; 7 before 6. That is 2 + 1 + 4 + 1 = 8.

(b) Left half 3 1 4 8: one (3 before 1). Right half 2 5 7 6: one (7 before 6). Across: 8 − 2 = 6.

(c) The halves are now 1 3 4 8 and 2 5 6 7. Always take the smaller top number. *Each time you take one from the right heap, all that are still in the left heap are larger and stood before it.* So write down how many are left there.

| Taken | Left heap still has | Pairs |
| --- | --- | --- |
| 1 | not asked | 0 |
| 2 | 3 4 8 | 3 |
| 3, 4 | not asked | 0 |
| 5 | 8 | 1 |
| 6 | 8 | 1 |
| 7 | 8 | 1 |

3 + 1 + 1 + 1 = 6 ✓.

(d) It is the rule T(n) = 2T(n/2) + n: 17 · 131,072 = 2.2 million steps. Looking at each pair takes 131,072 · 131,071/2 = 8,590 million, almost 4,000 times as many.

**Check.** Sorting the halves did not change the count across: a pair across depends only on who stood left and who stood right, not on the order inside. And the pairs inside were counted before they were sorted.

From the 8 one often makes a number between −1 and 1, *Kendall's tau*: 1 − 2 · 8/28 = 0.43. It is 1 for the same order and −1 for the opposite one.

**Answer:** (a) 28 pairs, 8 turned round. (b) 1, 1 and 6. (c) Add the number of films in the left heap each time one is taken from the right. (d) 2.2 million against 8,590 million.

</details>

**9.** *A million digits.* Oda wants √2 with 1,048,576 (= $$2^{20}$$) digits, and uses Newton's method ([lesson 9.16](/math/differential-calculus/newtons-method/)): from x go to (x + 2/x)/2. In each round the number of correct digits doubles. Dividing two numbers with n digits takes about n² steps when it is done as in school.

- (a) Oda begins with one correct digit. How many rounds are needed?
- (b) "If there are only four correct digits, why do I carry a million?" Oda works in each round with just as many digits as will be correct after it. Write down a rule for the number R(n) of steps, and solve it.
- (c) How much is saved against a million digits in each round?
- (d) With a faster way of dividing, n digits cost $$n^{1.585}$$ steps. How large is the sum now, measured by the last round?
- (e) May one really drop digits on the way? In most calculations this is a sin.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** One job of half the size, then work on the spot: the rule of the newspaper.

(a) 1, 2, 4, …, $$2^{20}$$: 20 rounds.

(b) R(n) = R(n/2) + n². The factor is $$1/2^2 = \tfrac14$$. So the sum is at most $$n^2 \cdot \tfrac{1}{1 - 1/4} = \tfrac43 n^2$$. *All earlier rounds together cost a third of the last one.*

(c) 20 rounds with full length cost 20n². 20/(4/3) = 15. It is 15 times as fast.

(d) The factor is $$1/2^{1.585} = \tfrac13$$. The sum is $$\tfrac32$$ of the last round, and the saving is 20/1.5 = 13 times.

(e) Here yes. Newton's method takes any x that is near enough and makes a better one from it. It does not ask where x comes from. A small mistake in x is treated like the error that is there anyway, and it is made much smaller by the next round. Only the last round must be done with all digits.

**Check.** Small numbers: x = 1.4 has two correct digits. One round: (1.4 + 1.428571…)/2 = 1.4142857, and √2 = 1.4142136. Of the 1.4142857 only about four digits are right. So keep only 1.4143 and make the next round: (1.4143 + 1.414127130)/2 = 1.414213565, and √2 = 1.414213562. With all digits of 1.4142857 one gets 1.414213564, no better in practice ✓. (If you also drop digits that are right and begin with 1.41, you get 1.4142199. That still helps, but it costs you a round.)

**Answer:** (a) 20. (b) R(n) = R(n/2) + n², about $$\tfrac43 n^2$$. (c) 15 times. (d) $$\tfrac32$$ of the last round. (e) Yes, since each round repairs the errors of the one before.

</details>

**10.** *When is a heap too small to be cut?* Hanno sorts paper forms. For a small heap Hanno takes one form after the other and puts it into its place. This takes about n²/4 seconds for n forms. Cutting a heap, carrying the halves away and laying them together takes 3n seconds.

- (a) Compare for n = 8 and n = 40: put them in their places at once, or cut *one time* and then put the halves in their places.
- (b) At which n are both equally fast?
- (c) Hanno has 4,096 forms and cuts until the heaps have 32, 16 or 8 forms. Then the rest is put in place. How long does each plan take? How long does it take to cut right down to single forms?
- (d) What does Θ say about these four plans?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The growth decides for large n. Here small heaps are the question, and so the numbers in front decide.

(a) *n = 8.* At once: 64/4 = 16. Cut first: 24 + 2 · 4²/4 = 24 + 8 = 32. Cutting is slower. *n = 40.* At once: 1,600/4 = 400. Cut first: 120 + 2 · 100 = 320. Cutting is faster.

(b) n²/4 = 3n + 2 · (n/2)²/4 = 3n + n²/8. So n²/8 = 3n, and n = 24.

{% include figure.html name="dq-small" caption="Below 24 forms one cut costs more than it saves." %}

(c) Each row of cutting costs 3 · 4,096 = 12,288 seconds. Down to 32, 16, 8 and 1 there are 7, 8, 9 and 12 rows.

| Stop at | Cutting | Placing | Sum |
| --- | --- | --- | --- |
| 32 | 86,016 | 32,768 | 118,784 |
| 16 | 98,304 | 16,384 | 114,688 |
| 8 | 110,592 | 8,192 | 118,784 |
| 1 | 147,456 | 0 | 147,456 |

(d) All four are like n log n, and Θ sees no difference. For Hanno it is a difference of nine hours.

**Check.** The heaps of 32 are larger than 24, so they should still be cut. Heaps of 16 should not. So 16 must be the best stop among the powers of two ✓. The programs that sort lists in many programming languages do the same: below a few dozen items they put each one in its place.

**Answer:** (a) 16 against 32, and 400 against 320 seconds. (b) At 24. (c) 118,784, 114,688, 118,784 and 147,456 seconds. (d) Nothing: all are of the size n log n.

</details>

### Stretch

**11.** *A cut at one third.* T(n) = T(n/3) + T(2n/3) + n.

- (a) What does a row cost as long as no branch has ended?
- (b) How many rows are there until the shortest branch ends, and how many until the longest one ends? Take n = 6,561 (= $$3^8$$) as an example.
- (c) Why does it follow that T(n) grows like n log n?
- (d) Put T(n) = k · n $$\log_2 n$$ into the rule and find k.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The shares are ⅓ + ⅔ = 1. So each full row costs n.

(b) The shortest branch always takes the third. It ends after $$\log_3 n$$ rows, for 6,561 after 8. The longest one always takes two thirds. It ends after $$\log_{1.5} n$$ rows, for 6,561 after 8.788/0.4055 = 21.7, so after about 22.

(c) The first $$\log_3 n$$ rows cost n each, so T(n) is at least n $$\log_3 n$$. No row costs more than n, and there are at most about $$\log_{1.5} n$$ of them. So T(n) is at most about $$n \log_{1.5} n$$. Both are fixed multiples of n log n.

(d) Put it in, and use $$\log_2 (n/3)$$ = $$\log_2 n$$ − $$\log_2 3$$ and $$\log_2 (2n/3)$$ = $$\log_2 n$$ − $$\log_2 1.5$$:

$$\begin{aligned} k n \log_2 n = {}& k n \log_2 n + n \\[4pt] &- k n\left(\tfrac13 \log_2 3 + \tfrac23 \log_2 1.5\right) \end{aligned}$$

What stands on both sides goes away. So k times the bracket is 1. The bracket is 0.918, and k = 1.089.

**Check.** The bracket is the *entropy* of a coin with the chances ⅓ and ⅔ ([lesson 14.16](/math/probability-and-statistics/information-entropy-cross-entropy-and-divergence/)): how much one learns by one such cut, in bits. A cut in the middle brings exactly 1 bit, and k = 1. A cut at 1 to 99 brings 0.081 bits, and k = 12.4. *A bad cut is one that tells you little.* And 1.089 lies between 1/$$\log_2 3$$ = 0.63 and 1/$$\log_2 1.5$$ = 1.71 ✓.

**Answer:** (a) n. (b) 8 and about 22. (c) It lies between two fixed multiples of n log n. (d) k = 1/0.918 = 1.089.

</details>

**12.** *The bottom of a crooked tree.* In a tree with equal parts the bottom has $$n^{\log_b a}$$ jobs. How many are there with unequal parts?

- (a) L(n) = L(n/2) + L(n/4) counts the ends of the branches. Take L(1) = 1, and 0 for everything below 1. Find L(2), L(4), … up to L(1,024). Which numbers are these?
- (b) Suppose that L(n) grows like $$n^p$$. Which equation must p satisfy? Solve it.
- (c) Test your p with L(1,024).
- (d) For the parts n/5 and 7n/10 of Step 8 the equation is $$0.2^p + 0.7^p = 1$$. Find p to two places. What does it say about the rule T(n) = T(n/5) + T(7n/10) + n?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) L(2) = L(1) + 0 = 1, L(4) = 1 + 1 = 2, L(8) = 2 + 1 = 3, then 5, 8, 13, 21, 34, 55, 89. The numbers of Fibonacci. L(1,024) = 89.

(b) Put $$n^p$$ in: $$n^p = (n/2)^p + (n/4)^p$$. Divide by $$n^p$$, and write x for $$2^{-p}$$: x + x² = 1. The positive solution is x = 0.618, so $$2^p = 1.618$$, the golden ratio, and p = $$\log_2 1.618$$ = 0.694.

(c) $$1{,}024^{0.694} = 1.618^{10} = 123$$. The true number is 89, that is 0.72 of it. For n = 512 the two are 76.0 and 55, again 0.72. *The growth is right, and a fixed factor is left over.*

(d) Try p = 0.8: 0.276 + 0.752 = 1.028, too much. p = 0.9: 0.235 + 0.725 = 0.960, too little. p = 0.84: 0.2587 + 0.7411 = 0.9998. So p = 0.84. The bottom has about $$n^{0.84}$$ jobs, much less than n. The work on the spot, n, wins: the top counts.

**Check.** For equal parts the equation gives what we know: $$a \cdot b^{-p} = 1$$ means $$b^p = a$$, so p = $$\log_b a$$ ✓. The general rule: compare p with the exponent c of the work on the spot, as in Step 6.

**Answer:** (a) 1, 2, 3, 5, …, 89, the Fibonacci numbers. (b) $$2^{-p} + 4^{-p} = 1$$, p = 0.694. (c) 123 against 89, a fixed factor of 0.72. (d) p = 0.84, below 1, so T(n) grows like n.

</details>

**13.** *On the border.* The table of Step 6 needs a cost of the form $$n^c$$. Here are three rules that do not fit. Take T(1) = 0 in (a) and (b).

- (a) T(n) = 2T(n/2) + n $$\log_2 n$$. Write down the rows for n = 1,024. How does T(n) grow?
- (b) T(n) = 2T(n/2) + n/$$\log_2 n$$. The same.
- (c) T(n) = 2T(√n) + $$\log_2 n$$. The size is not divided, one takes its root. (Hint: write n = $$2^m$$.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Row j has $$2^j$$ jobs of size $$n/2^j$$, and the logarithm of the size is 10 − j. The row costs n · (10 − j): first 10 · 1,024, then 9 · 1,024, down to 1 · 1,024. The sum is 1,024 · 55 = 56,320. In general, with k = $$\log_2 n$$, it is $$n \cdot \tfrac{k(k+1)}{2}$$. This grows like n (log n)².

(b) The row costs n/(10 − j): 1,024 · (1/10 + 1/9 + … + 1) = 1,024 · 2.929 = 2,999. The bracket is the harmonic number of k = $$\log_2 n$$, and this grows like ln k. So T(n) grows like n · log log n.

(c) With n = $$2^m$$ the root is $$2^{m/2}$$. Write S(m) for $$T(2^m)$$. Then S(m) = 2S(m/2) + m. That is the rule of sorting, and it grows like m log m. Back again: T(n) grows like log n · log log n.

**Check.** (a) From below: T(2) = 2, T(4) = 4 + 8 = 12, T(8) = 24 + 24 = 48, and the formula says 8 · 3 · 4/2 = 48 ✓. (b) T(2) = 2, T(4) = 4 + 2 = 6, and the formula says 4 · (1 + ½) = 6 ✓.

In all three cases the rows are *almost* alike, and that "almost" adds up. The picture of the rows still works where the table is silent.

**Answer:** (a) 56,320; like n (log n)². (b) 2,999; like n log log n. (c) Like log n · log log n.

</details>

## In a paper

Manuel Blum, Robert W. Floyd, Vaughan Pratt, Ronald L. Rivest and Robert E. Tarjan, *Time Bounds for Selection*, Journal of Computer and System Sciences 7, 1973, pages 448 to 461.

**The task.** It is the newspaper's: out of n numbers find the middle one, or more generally the one with rank i. One can sort all of them and count, and that takes n log n comparisons. But this finds out far more than was asked. Does it take less if one wants only one single number? Before this paper nobody had a method that promised it. Taking a random cutting slip is fast *on average*. In the worst case it is as slow as in Example 3. The authors begin with

> the (surprising) result that the cost of selection is at most a linear function of the number of input items.

**The idea.** In the newspaper's rule somebody must promise that a good part is thrown away in every round. So one needs a cutting number that is surely near the middle. How does one get it, if the middle is the very thing that one is looking for? *By asking the same question about a smaller heap.* The method is called PICK:

1. Lay the numbers in columns of five, and sort each column.
2. Take the middle of each column. Of these n/5 numbers find the middle one, m, **with the same method**.
3. Compare every other number with m.
4. Now m has a rank. If it is the one that was wanted, stop. If it is too large, throw away m and all larger ones. If it is too small, throw away m and all smaller ones. Begin again with the rest.

**Count along.** Here are 25 numbers, in five columns of five:

| 1st | 2nd | 3rd | 4th | 5th |
| --- | --- | --- | --- | --- |
| 89 | 13 | 24 | 79 | 62 |
| 42 | 69 | 57 | 23 | 45 |
| 55 | 41 | 70 | 86 | 33 |
| 93 | 16 | 92 | 11 | 59 |
| 77 | 30 | 58 | 37 | 90 |

The middle of each column is 77, 30, 58, 37 and 59. The middle of these five is m = 58. *How bad can this number be?* Put the columns in the order of their middles:

{% include figure.html name="dq-pick" caption="Each column is sorted, and the columns are put in order by their middle. In two corners one knows the answer without looking." %}

Three columns have a middle of at most 58, and in each of them two more numbers are still smaller. So at least nine numbers are at most 58. In the same way at least nine are at least 58. In fact 58 has the rank 14. If the 10th smallest is wanted, then 58 and the 11 larger ones go away, and 13 numbers are left.

The columns are put in order only for the picture. The method does not do it. It is enough that one *could*.

**Work it.** Let P(n) be the largest number of comparisons that PICK can need for n numbers. We leave out all rounding, as the paper does in this place.

- (a) Columns of five. Five numbers can be sorted with 7 comparisons. How large a part of n is surely thrown away? Set up the rule for P(n), and find a k with P(n) ≤ kn.
- (b) The paper itself takes columns of 21, which can be sorted with 66 comparisons each. Show that then P(n) ≤ 66n/21 + P(n/21) + n + P(31n/42). Which k comes out?
- (c) Columns of three can be sorted with 3 comparisons. What happens?
- (d) The authors write that c, the length of the columns, must be at least 5. Try c = 4 (5 comparisons for a column). Take from each column the *second smallest* number. And from these n/4 numbers do not take the middle one, but the one with the rank 3n/20. How much is surely thrown away?
- (e) "To minimize P(n) we choose c = 21." For columns of odd length c the paper gives a number h(c) of comparisons that is enough to sort them: h(7) = 13, h(9) = 19, h(11) = 26, h(13) = 34, h(15) = 42. Write down k as a formula in c, and find the best one of these.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) There are n/5 columns. Half of them, n/10, have a middle of at most m, and each of these brings 3 numbers that are at most m: together 3n/10. The same holds on the other side. So at least 3n/10 are thrown away, and at most 7n/10 are left. The work: sorting n/5 columns with 7 comparisons each, finding m among n/5, comparing with m, and the rest.

$$P(n) \le \tfrac75 n + P\!\left(\tfrac n5\right) + n + P\!\left(\tfrac{7n}{10}\right)$$

The shares are 1/5 + 7/10 = 9/10. This is the rule of Step 8, with 12n/5 in place of n: k = (12/5)/(1/10) = 24.

(b) n/21 columns, half of them n/42. Each brings 11 numbers, so 11n/42 are thrown away and 31n/42 are left. The shares are 2/42 + 31/42 = 33/42 = 11/14, and what is missing to 1 is 3/14. On the spot 66/21 + 1 = 87/21 = 29/7. So

$$k = \frac{29/7}{3/14} = \frac{58}{3} = 19.33$$

(c) n/3 columns, half of them n/6, each brings 2: a third is thrown away, two thirds are left. The shares are 1/3 + 2/3 = 1. *Nothing fades any more.* All rows cost the same, and the bound becomes n log n, no better than sorting.

(d) There are n/4 = 5n/20 columns. In 3n/20 of them the second smallest number is at most m, and each brings 2: 6n/20. In the other 2n/20 it is larger than m, and then the two above it are larger too: 3 numbers each, again 6n/20. So 3n/10 are thrown away in both cases. The shares: 1/4 + 7/10 = 19/20. That is **below 1**. With 5/4 + 1 = 9/4 on the spot, k = (9/4) · 20 = 45. *Columns of four work.*

(e) Of the n/c columns one half brings (c + 1)/2 numbers each, so (c + 1)/(4c) of all are thrown away:

$$k = \frac{h(c)/c + 1}{\dfrac{c + 1}{4c} - \dfrac1c} = \frac{4\,(h(c) + c)}{c - 3}$$

| c | h(c) | k |
| --- | --- | --- |
| 5 | 7 | 24 |
| 7 | 13 | 20 |
| 9 | 19 | 18.67 |
| 11 | 26 | **18.5** |
| 13 | 34 | 18.8 |
| 15 | 42 | 19 |
| 21 | 66 | 19.33 |

The best length is 11, not 21.

{% include figure.html name="dq-columns" caption="The bound for each length of the columns. Between 9 and 15 it hardly matters." %}

**Check.** Put k into the rule once: for (b) 58/3 · 33/42 + 29/7 = 15.19 + 4.14 = 19.33 ✓. For (d) 45 · 19/20 + 9/4 = 42.75 + 2.25 = 45 ✓. For (e) with c = 5: 4 · 12/2 = 24 ✓, and with c = 3 one would divide by zero ✓.

**Answer:** (a) 3/10; k = 24. (b) k = 58/3 = 19.33. (c) The shares add up to 1, and it is n log n. (d) 3/10; k = 45. (e) k = 4(h(c) + c)/(c − 3), best at c = 11 with 18.5.

</details>

**What came out.** With a good deal more care, and with columns of 15 that are not sorted anew each time, the authors press the bound down to 5.43 n. Later methods came to a little less than 3n, and it is known that no method can do with fewer than 2n in the worst case. Where exactly the best number lies is open to this day. In practice programs take a random or a quickly chosen cutting number. A careful one watches whether enough is thrown away. If not, it changes over to a method like PICK. *The promise is kept in the drawer, for the bad day.*

**Read closely.** Three things.

*First, calculate the last line.* The paper prints formula (7) as 58n/3 = $$19.\dot{6}\,n$$, and the dot above the 6 stands for a six that goes on for ever. But 58/3 is 19.3 with a three that goes on for ever. And the summary on the first page says 5.4305, where Theorem 2 says 5.4303. Neither of the two does any harm to the theorem. But suppose that you program the method and measure 19.5 comparisons for each number. Then it matters which of the two you believe: with 19.6 all is well, and with 19.3 you have found a fault in your program or in the proof.

*Second, "to minimize".* According to the paper's own formula, 11 is better than 21, and even 9 is. We do not know what else the authors had in mind when they wrote the word. For the theorem it is of no importance, since *any* k would be good enough. That is the point: a proof needs a number that works, and not the best one. When a paper says "optimal", ask: among which possibilities, and measured by what?

*Third, "must".* "Note that we must have c ≥ 5 for PICK to run in linear time." This is true if m is the middle of the middles. The authors had left the choice of m open a page before, and with the choice of part (d) columns of four are long enough. In 2014 Ke Chen and Adrian Dumitrescu ("Selection Algorithms with Small Groups") showed that even columns of three are enough, if one goes about it cleverly. That shorter columns must fail, they write, "has been perpetuated in the literature", and the usual reasons "fall short of proving this claim". *A "must" in a paper is a claim like any other. Look for the place where it is proved.*

**Four things for a reader.**

- If a method calls itself, write down its rule first: how many jobs, how large, how much on the spot. Then you know what to look for in the text.
- Ask where the promise comes from that a part is small enough. Here it is a count of numbers in two corners of a picture.
- Keep "a number that is good enough for the proof" apart from "the best number".
- The authors have humour. They thank the referee for the sentence "The authors have a right to optimize (if they don't, someone else will)." And of their best method they write: "we do not expect the average reader to wade through it!" So they tell you which part of the paper you may skip at first. Take such an offer.

## In code

Optional. Nothing later depends on it.

The program adds up the rows of five trees. Then it carries out PICK and counts every comparison.

```python
import random


def rows(n, jobs, smaller, spot, single=0):
    """What each row of the tree costs. A job of size 1 costs "single"."""
    out, many = [], 1
    while n > 1:
        out.append(many * spot(n))
        n, many = n // smaller, many * jobs
    return out + [many * single] if single else out


class Slip:
    """A number that counts how often it is compared with another one."""

    looks = 0

    def __init__(self, value):
        self.value = value

    def __lt__(self, other):
        Slip.looks += 1
        return self.value < other.value


def in_order(items):
    """Put one slip after the other in its place, halving the search."""
    out = []
    for x in items:
        low, high = 0, len(out)
        while low < high:
            mid = (low + high) // 2
            if x < out[mid]:
                high = mid
            else:
                low = mid + 1
        out.insert(low, x)
    return out


def pick(items, i, length=5, up=3, share=1 / 2):
    """The i-th smallest slip, as in the paper of 1973."""
    if len(items) <= 40:
        return in_order(items)[i - 1]
    columns = [in_order(items[k:k + length])
               for k in range(0, len(items) - length + 1, length)]
    marks = [c[up - 1] for c in columns]
    m = pick(marks, max(1, round(share * len(marks))), length, up, share)
    below, above = [], []
    for x in items:
        if x is not m:
            (below if x < m else above).append(x)
    if i == len(below) + 1:
        return m
    if i <= len(below):
        return pick(below, i, length, up, share)
    return pick(above, i - len(below) - 1, length, up, share)


def looks_per_slip(n, rounds=20, **how):
    """Find the middle one of n slips, again and again: average and worst."""
    counts = []
    for _ in range(rounds):
        slips = [Slip(v) for v in random.sample(range(10 * n), n)]
        Slip.looks = 0
        found = pick(slips, n // 2, **how)
        counts.append(Slip.looks / n)
        assert sum(s.value <= found.value for s in slips) == n // 2
    return sum(counts) / rounds, max(counts)


if __name__ == "__main__":
    n = 4096
    for name, tree in (
        ("sorting", rows(n, 2, 2, lambda s: s)),
        ("the middle", rows(n, 1, 2, lambda s: s)),
        ("comparing", rows(n, 4, 2, lambda s: s, 1)),
        ("three jobs", rows(n, 3, 2, lambda s: s, 1)),
        ("the ceiling", rows(n, 4, 4, lambda s: 2 * s**0.5)),
    ):
        whole = sum(tree)
        print(f"{name:12}{whole:12,.0f}   top row {tree[0] / whole:7.2%}"
              f"   bottom row {tree[-1] / whole:7.2%}")
    random.seed(1973)
    print("comparisons for each slip, columns of 5: average and worst")
    for n in (100, 1_000, 10_000):
        average, worst = looks_per_slip(n)
        print(f"{n:9,} slips: {average:6.2f} {worst:6.2f}")
```

It prints:

```text
sorting           49,152   top row   8.33%   bottom row   8.33%
the middle         8,190   top row  50.01%   bottom row   0.02%
comparing     33,550,336   top row   0.01%   bottom row  50.01%
three jobs     1,586,131   top row   0.26%   bottom row  33.51%
the ceiling        8,064   top row   1.59%   bottom row  50.79%
comparisons for each slip, columns of 5: average and worst
      100 slips:   4.89   5.58
    1,000 slips:   6.37   6.93
   10,000 slips:   7.29   7.58
```

The numbers of the first part are those of the lesson, down to the last second. (For the comparing it is the sum with the carrying.) In the second part each slip is compared about seven times, far fewer than the bound of 24 allows. A bound covers the worst day, and these were ordinary days. But look how the average rises from row to row and slows down, as the sum of a fading series does. Sorting would need about 12 comparisons for each of 10,000 slips, and more for each larger heap.

**Your turn.** Make the table of k for all odd lengths c up to 199 and find the best one. The numbers h(c) come from a formula of the paper: add up the logarithm to the base 2 of 3j/4, rounded up to a whole number, for j from 1 to c. Then let PICK run with columns of four, as in part (d), and with columns of eleven.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
from math import ceil, log2


def sorting_cost(c):
    """Comparisons for sorting c slips by the method of Ford and Johnson."""
    return sum(ceil(log2(3 * j / 4)) for j in range(1, c + 1))


def bound(c):
    """The k of P(n) <= kn for columns of odd length c."""
    left = 1 / c + 1 - (c + 1) / (4 * c)
    return (sorting_cost(c) / c + 1) / (1 - left)


print("columns", *(f"{c:6}" for c in range(5, 23, 2)))
print("bound k", *(f"{bound(c):6.2f}" for c in range(5, 23, 2)))
print("best length:", min(range(5, 200, 2), key=bound))
random.seed(4)
for n in (100, 1_000, 10_000):
    fours, _ = looks_per_slip(n, length=4, up=2, share=3 / 5)
    longer, _ = looks_per_slip(n, length=11, up=6)
    print(f"{n:9,} slips: columns of 4 {fours:6.2f}   of 11 {longer:6.2f}")
```

It prints, below the lines from above:

```text
columns      5      7      9     11     13     15     17     19     21
bound k  24.00  20.00  18.67  18.50  18.80  19.00  19.14  19.25  19.33
best length: 11
      100 slips: columns of 4   5.25   of 11   5.83
    1,000 slips: columns of 4   7.15   of 11   7.36
   10,000 slips: columns of 4   8.08   of 11   7.69
```

For the bound 11 is the best length. In the ordinary case five is better, since short columns are cheap to sort. The bound and the average have different favourites. And columns of four work without any trouble, although many books say that they cannot.

</details>
