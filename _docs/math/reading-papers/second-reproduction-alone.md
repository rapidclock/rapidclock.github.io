---
title: "A Second Reproduction Alone: Dasgupta and Gupta 2003"
description: "Two people have each written down a thousand temperatures and want to know how different their lists are, but only ten numbers get through the radio. It works, and it would work just as well for a million temperatures. In 2003 Sanjoy Dasgupta and Anupam Gupta prove why, on less than three pages. This time there are no hints. You get the lines of the paper and, folded away, the final equations to compare with. You close every gap of the proof, find a case in which the printed lemma is false, and measure how much of its promise is caution."
kind: practice
level: Advanced
time: 12 h
math: true
prereqs:
  - /math/reading-papers/first-reproduction-alone/
  - /math/probability-and-statistics/tail-bounds/
  - /math/probability-and-statistics/the-normal-distribution-in-one-and-many-dimensions/
  - /math/linear-algebra/orthogonality-and-least-squares/
  - /math/multivariable-calculus/the-gaussian-integral/
next:
  - /math/reading-papers/third-reproduction-alone/
---

Solveig and Magnus keep the weather on two islands. Every day at noon each of them writes one temperature into a book. After a thousand days they want to know how different the two climates really are.

There is only the radio, and tonight it is bad. A handful of numbers will get through before the connection breaks, certainly not a thousand. So what should they tell each other?

"The average," says Magnus. They try it: 11.4 on both islands. Then the climates are the same? Hardly. On Solveig's island the summers are hot and the winters bitter. On that of Magnus it is mild all year.

"Then ten of the days," says Solveig. Better. But which ten? If the two lists differ on a few days only, in one week of heat perhaps, then ten days will miss it.

{% include figure.html name="jl-climates" caption="Two climates with the same average. The mean says that nothing is different." %}

Ingrid is visiting and has listened. On the shelf stands the old telephone directory, and the same one stands on the other island. "Begin at the top of page 80," says Ingrid, "and look at the last digit of each number. If it is even, *add* the temperature of the day. If it is odd, *subtract* it. One line of the directory for each day, a thousand lines. Then tell me the total."

Solveig gets 212. Magnus gets 187. Two numbers without any meaning, temperatures added and subtracted at random.

"The difference is 25," says Ingrid, "and 25 times 25 is 625. That is one guess at what you want to know: all thousand differences, each squared, added up. A bad guess. Now begin at page 90 and do it again. After ten rounds the average of the guesses is quite good. And if your lists had a million days, ten rounds would do as well."

*How can ten senseless numbers know how far apart two lists are?* And why does nobody ask how long the lists are?

## The paper

- Sanjoy Dasgupta and Anupam Gupta, "An elementary proof of a theorem of Johnson and Lindenstrauss", *Random Structures and Algorithms*, volume 22, January 2003, pages 60 to 65.

Six pages, and the last one holds only references. It contains one theorem, one lemma and two proofs, with no experiment and no figure. The theorem was nearly twenty years old at the time. William Johnson and Joram Lindenstrauss had found it in 1984. The new thing is that the proof needs nothing but the tools of Stage 14.

## How to work on this page

In the last lesson you had hints. Now you have the lines of the paper, and nothing else. Below each problem there are two folded boxes.

1. **"Only the result" contains the final equations and numbers, and no way to them.** Open it when you have a result yourself. If both agree, go on. *That is how it is with every paper: it prints the final equation, and you find the way.*
2. **If they do not agree, do not open the second box yet.** Look for the difference yourself. Is it a factor of 2, a sign, a square? Put in the smallest case and see which of the two results is right. Take ten minutes for this. It is the most useful work on this page.
3. **"Solution" is for afterwards.** Read it even if your result was right, for it often contains a second way or a warning.
4. **Nobody asks the seven questions for you any more.** You know them from the last page:

*What kind of thing is it? What happens in the smallest case? What is the mean, and what is the scatter? What do they share? What only goes one way? What must it add up to? What changes if I turn one screw?*

The notebook has its four columns as before: *claimed, assumed, checked, open.* A pocket calculator with ln and √ is enough.

Take five sittings: Parts 1 and 2, Part 3, Part 4, Part 5, Parts 6 and 7.

## The question

This is the whole theorem, as it is printed:

> **Theorem 2.1.** For any 0 < ε < 1 and any integer n, let k be a positive integer such that
>
> $$k \ge 4\left(\epsilon^2/2 - \epsilon^3/3\right)^{-1}\ln n \qquad (2.1)$$
>
> Then for any set V of n points in $$\mathbf{R}^d$$, there is a map $$f : \mathbf{R}^d \to \mathbf{R}^k$$ such that for all u, v ∈ V,
>
> $$\begin{aligned} (1-\epsilon)\lVert u - v\rVert^2 &\le \lVert f(u) - f(v)\rVert^2 \\[4pt] &\le (1+\epsilon)\lVert u - v\rVert^2. \end{aligned}$$
>
> Furthermore, this map can be found in randomized polynomial time.

Read it with the two islands. A point is a list. It has d entries, one for each day, so d = 1,000. There are n lists, one from each island. The map f turns a long list into a short one with k numbers, and these k numbers go over the radio. The distance between two lists is the root of all squared differences ([lesson 12.1](/math/linear-algebra/vectors-in-any-number-of-dimensions/)). And the theorem promises: *from the short lists one can read off all distances, each with an error of at most the share ε in its square.*

Look at the first line once more. It says how long the short lists must be. In it stand n and ε. **There is no d.**

A map that takes long lists to short ones in this way, by chance and without looking at them, is called a **random projection** today. The theorem itself is known as the **Johnson–Lindenstrauss lemma**.

## Part 1: Tossed sums

Before the paper, the radio. We call Ingrid's number a **tossed sum**: each entry of a list gets a plus or a minus by the toss of a coin, and then all is added up. In the paper there is a randomly turned plane instead. But the heart is the same, and with coins you can hold it in your hand.

**1.** *Eight days.* A small case first. The four columns of signs come from four rounds with the directory, and on both islands they are the same.

| Day | Solveig | Magnus | Signs |
| --- | ---: | ---: | :---: |
| 1 | 12 | 14 | − + − − |
| 2 | 15 | 12 | − − + + |
| 3 | 9 | 10 | + − − − |
| 4 | 14 | 14 | + + + − |
| 5 | 17 | 12 | + + − + |
| 6 | 11 | 13 | + − − + |
| 7 | 8 | 11 | − + − − |
| 8 | 13 | 13 | − − − + |

- (a) What does the average say about the two lists? What is the true squared distance, the sum of all squared differences?
- (b) Calculate the four tossed sums of Solveig and the four of Magnus, and from each pair the squared difference.
- (c) What is the average of the four squares? How good would you have been with only one round?
- (d) On the way you can save work. Magnus could have calculated with other numbers than the temperatures and would have found the same four differences. With which?
- (e) Magnus takes by mistake the directory of another year. What comes out?

<details class="check" markdown="1">
<summary>Only the result</summary>

(a) 99/8 on both sides; 52. (b) Solveig 3, 3, −41, 13; Magnus −1, 3, −47, 1; squares 16, 0, 36, 144. (c) 49. (d) With the differences of the two lists. (e) Something that has nothing to do with the distance.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Both lists have the sum 99, so the average is 12.4 on both islands and says "no difference". The differences are −2, 3, −1, 0, 5, −2, −3, 0. Their squares are

$$4 + 9 + 1 + 0 + 25 + 4 + 9 + 0 = 52$$

(b) First round, Solveig: −12 − 15 + 9 + 14 + 17 + 11 − 8 − 13 = **3**. Magnus: −14 − 12 + 10 + 14 + 12 + 13 − 11 − 13 = **−1**. The difference is 4, its square 16. The other rounds give 3 and 3, −41 and −47, 13 and 1, so the squares are **0, 36 and 144**.

(c) (16 + 0 + 36 + 144)/4 = **49**, and 52 is right. *With one round you might have got 0 and called the climates equal, or 144.* A single tossed sum is a very bad guess.

(d) If both use the same signs, then

$$\sum_i s_i a_i - \sum_i s_i b_i = \sum_i s_i\,(a_i - b_i)$$

The difference of two tossed sums is the tossed sum of the differences. *Each of the two needs only the list on the desk in front of them, and yet the result is as if somebody had both lists.* This is the reason why it can be done over a radio.

{% include figure.html name="jl-toss" caption="Above: the eight differences. Their plain sum is 0. Below: the same differences with the signs of the first round. Now the sum is 4." %}

(e) Then the signs $$s_i$$ and $$s'_i$$ have nothing to do with each other, and nothing is subtracted day by day. On average the square of $$\sum s_i a_i - \sum s'_i b_i$$ is the sum of all $$a_i^2$$ *and* all $$b_i^2$$, here 1,289 + 1,239 = 2,528. **The method needs a shared coin.** It has to be agreed on before anybody says a number.

**Check.** The plain sum of the differences is −2 + 3 − 1 + 0 + 5 − 2 − 3 + 0 = 0 ✓. This is why the average is blind. With a plus on every day it is a tossed sum too, only one of the 256 possible ones.

**Answer:** (a) 12.4 twice, 52. (b) Squares 16, 0, 36, 144. (c) 49. (d) With the differences. (e) About 2,528, without meaning.

</details>

**2.** *Right on average.* Ingrid said: on average the square is what you want. Let $$\delta_1, \ldots, \delta_d$$ be the differences, $$s_i$$ the signs from fair, independent coins, and $$S = \sum_i s_i \delta_i$$.

- (a) The smallest case that shows anything has two days, with the differences 3 and 5. Go through all four patterns of signs and take the average of $$S^2$$.
- (b) Prove it for every number of days.
- (c) Somebody wants to avoid the squares and takes the average of the amounts $$\lvert S\rvert$$. What comes out in (a), and what should have come out?
- (d) How much independence have you used in (b)? Would it be enough if any *two* of the coins were independent of each other?

<details class="check" markdown="1">
<summary>Only the result</summary>

(a) 34. (b) The mean of $$S^2$$ is $$\sum_i \delta_i^2$$. (c) 5, and it should be 5.83. (d) Yes, pairs are enough.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The sums are 8, −2, 2, −8, the squares 64, 4, 4, 64, and their average is **34** = 9 + 25.

(b) Multiply out:

$$S^2 = \sum_i s_i^2\,\delta_i^2 + \sum_{i \ne j} s_i s_j\,\delta_i\delta_j$$

In the first sum $$s_i^2 = 1$$, always. In the second the product $$s_i s_j$$ is +1 as often as −1, so its mean is 0. What remains is

$$E[S^2] = \sum_i \delta_i^2$$

*The squares cannot cancel, and the mixed products must.* That is the whole secret of the directory. A plain sum lets the differences cancel each other. A tossed sum also lets them cancel, but only in some rounds, and in others they pile up. The square of the pile makes good what is missing elsewhere.

(c) (8 + 2 + 2 + 8)/4 = **5**. The distance is √34 = **5.83**. *What kind of thing is it? A distance is a root, and a mean of roots is not the root of the mean.* First the squares, then the mean, and the root at the very end.

(d) Only $$E[s_i s_j] = 0$$ was used, for two different days at a time. So **pairs are enough**. That is not a subtlety. There is a way to make a million signs from twenty coins so that any two are independent: take every possible group of the coins, and for each group multiply its signs ([lesson 14.2](/math/probability-and-statistics/conditional-probability-and-bayes-rule/) has the smallest case, three events from two coins). For the scatter, in the next problem, one needs a little more.

**Check.** With 0 in place of the 5 the sums are ±3, and the average of the squares is 9 ✓.

**Answer:** (a) 34. (b) The sum of the squares. (c) 5 in place of 5.83. (d) Yes.

</details>

**3.** *How bad is one round?* The mean is right. Now the scatter.

- (a) Show that $$E[S^4] = 3\bigl(\sum_i\delta_i^2\bigr)^2 - 2\sum_i\delta_i^4$$. (Which products of four signs have a mean that is not 0?)
- (b) So what is the variance of $$S^2$$? Test it with the differences 3 and 5. When is it 0?
- (c) Now let there be many days, none of which stands out. Write D for the squared distance. How large is the standard deviation of $$S^2$$, measured in D? And that of the average over k rounds?
- (d) How accurate are ten rounds, in the square and in the distance itself?
- (e) How many rounds does one need for an error of 5 per cent in the distance? Where does the number of days come in?

<details class="check" markdown="1">
<summary>Only the result</summary>

(b) $$2D^2 - 2\sum_i\delta_i^4$$, for 3 and 5 it is 900. (c) $$\sqrt2\,D$$, and $$\sqrt{2/k}\,D$$. (d) 45 per cent and 22 per cent. (e) 200 rounds. Nowhere.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$S^4$$ is a sum over all products $$s_i s_j s_l s_m\,\delta_i\delta_j\delta_l\delta_m$$. If any sign occurs an odd number of times, the mean is 0. There remain the terms with all four equal, $$\delta_i^4$$, and those with two pairs. Two different days i and j can be spread over the four places in 3 ways if we count (i, j) and (j, i) separately. So

$$E[S^4] = \sum_i\delta_i^4 + 3\sum_{i\ne j}\delta_i^2\delta_j^2$$

The last sum is $$D^2 - \sum\delta_i^4$$, and this gives the formula.

(b) Subtract the square of the mean:

$$\operatorname{Var}(S^2) = 2D^2 - 2\sum_i\delta_i^4$$

With 3 and 5: 2 · 1,156 − 2 · (81 + 625) = **900**. Directly: the squares are 64 and 4, each 30 away from 34, and 30² = 900 ✓. The variance is 0 if only one day differs, for then $$S = \pm\delta$$ and its square is always right.

(c) If no day stands out, $$\sum\delta_i^4$$ is small compared with D². (With d equal differences it is D²/d.) So one round has the standard deviation **√2 D**, more than the thing itself. The average over k independent rounds has the variance 2D²/k:

$$\text{scatter} = \sqrt{\frac2k}\;D$$

*Remember this formula. What the paper proves on three pages is, at its core, this line.*

{% include figure.html name="jl-fan" caption="Sixty tries each with 1, 10 and 100 rounds. The line in the middle is the true squared distance." %}

(d) √(2/10) = **45 per cent** in the square. A root halves small relative errors ([lesson 9.9](/math/differential-calculus/linear-approximation-and-error-propagation/)), so about **22 per cent** in the distance. That is what Ingrid called quite good. It is enough to tell a mild island from a harsh one.

(e) 5 per cent in the distance are 10 per cent in the square: 2/k = 0.01, so **k = 200**. The number of days does not occur. *It is like a survey: how accurate it is depends on how many people you ask, not on how many live in the country.* Here a round is one question, and each round asks all the days at once.

**Check.** For the eight days $$\sum\delta_i^4$$ = 16 + 81 + 1 + 625 + 16 + 81 = 820, so the variance is 2 · 2,704 − 1,640 = 3,768, the scatter of one round 61, and that of four rounds 31. We were off by 3. That was luck ✓.

**Answer:** (a) See above. (b) 2D² minus twice the sum of fourth powers. (c) √2 D and √(2/k) D. (d) 45 and 22 per cent. (e) 200; nowhere.

</details>

**4.** *Ten days or ten rounds?* Solveig is not convinced. "If I read out ten days, chosen at random, and multiply the sum of the squares by 100, then that is right on average too."

- (a) Is this correct?
- (b) A thousand days, and the lists agree everywhere except on one day. There Magnus has written 71 instead of 17. What does Solveig's method report, and how often? What do ten rounds with the directory report?
- (c) How large is the scatter of Solveig's method in (b), measured in D? How many days would have to be read out so that it is as good as ten rounds usually are?
- (d) Find two lists for which Solveig's method is better than Ingrid's.
- (e) So what do the coins do that the sample does not?

<details class="check" markdown="1">
<summary>Only the result</summary>

(a) Yes. (b) 0 in 99 of 100 cases, else 291,600; the rounds always 2,916. (c) 9.95 D; 833 days. (d) Two lists whose difference is the same every day.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Yes. Each day is read out with the chance 1/100 and then counts a hundred times. *Being right on average is cheap.*

(b) The true value is 54² = 2,916. Ten days contain the wrong one with the chance 1/100. So the report is **0 in 99 of 100 cases, and 291,600 once**. The mean is right, and not one single report is useful. The rounds: only one difference is not 0, so every tossed sum of the differences is 54 or −54, and its square is **2,916, in every round**.

(c) A quantity that is 100 D with the chance 1/100 and otherwise 0 has the mean D and the variance (100 − 1)D². The scatter is **√99 D = 9.95 D**. With m days it is √(1,000/m − 1) D. For 45 per cent 1,000/m − 1 = 0.2 is needed, and m = **833 days**. Then one could just as well read out everything.

(d) **If the difference is the same on all days**, for instance one degree always, then any ten days give exactly the right value, and ten rounds still scatter by 45 per cent.

(e) **They put every difference into every round.** In the sample a day is either there or not. In a tossed sum every day is always there. *Whoever does not know where the difference sits should take the coins, for they do not need to know.* This is also the reason why the theorem can say "for any set V".

**Check.** With m = 1,000 in √(1,000/m − 1) the scatter is 0: whoever reads out everything makes no error ✓.

**Answer:** (a) Yes. (b) 0 or 291,600 against 2,916 always. (c) 9.95 D, 833 days. (d) The same difference every day. (e) They put each difference into every round.

</details>

*Write in the notebook:* "Tossed sum: mean of the square = D, scatter √(2/k) D. No d. Needs a shared coin."

## Part 2: What is promised

Now the paper. Begin with the numbers, before you look at any proof. A theorem that you have not calculated once, you do not know yet.

**5.** *Put numbers in.* For the calculation write $$c(\epsilon) = \epsilon^2/2 - \epsilon^3/3$$. Then line (2.1) says $$k \ge 4\ln n/c(\epsilon)$$.

- (a) How large is k for 300 islands and ε = 0.5? For 300 islands and ε = 0.1? For 10,000 lists with each of the two values?
- (b) What happens to k if the number of lists doubles? If it is squared? What happens if ε is halved, for small ε?
- (c) The lists get a thousand times as long. What happens to k?
- (d) The paper compares itself with an older one: "Frankl and Maehara [7] showed that $$k = \lceil 9(\epsilon^2 - 2\epsilon^3/3)^{-1}\ln n\rceil + 1$$ dimensions are sufficient". (The brackets ⌈ ⌉ mean: round up.) A 9 against a 4. How much better is the new result?

<details class="check" markdown="1">
<summary>Only the result</summary>

(a) 274; 4,889; 443; 7,895. (b) Plus $$4\ln 2/c(\epsilon)$$; doubled; four times as large. (c) Nothing. (d) By one ninth.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) c(0.5) = 0.125 − 0.041667 = 1/12, so k ≥ 48 ln n. And c(0.1) = 0.005 − 0.000333 = 0.0046667, so k ≥ 857.1 ln n.

| Lists | ε = 0.5 | ε = 0.1 |
| ---: | ---: | ---: |
| 300 | 274 | 4,889 |
| 10,000 | 443 | 7,895 |

(b) ln(2n) = ln n + ln 2, so k grows by $$4\ln2/c$$, whatever n was. For ε = 0.5 these are 33 more numbers. ln n² = 2 ln n, so squaring **doubles** k. For small ε the cube hardly counts, c is about ε²/2, and half the ε makes k **four times as large**. *More islands cost almost nothing, more accuracy costs a lot.*

(c) **Nothing.** There is no d in (2.1).

(d) The two brackets are not the same. $$\epsilon^2 - 2\epsilon^3/3 = 2\,c(\epsilon)$$. So the old result is $$4.5\ln n/c$$, and the new one 4 ln n/c, **one ninth less**. For 300 lists and ε = 0.5 it is 310 against 274. *What is new is not the number. It is how short the proof is.* The title says so: "An Elementary Proof".

**Check.** 48 · ln 300 = 48 · 5.704 = 273.8 ✓. And 9/(0.25 − 0.08333) = 54, 54 · 5.704 = 308.0, just above 308, so 309 + 1 = 310 ✓.

**Answer:** (a) 274, 4,889, 443, 7,895. (b) A fixed addition; doubled; fourfold. (c) Nothing. (d) By one ninth.

</details>

**6.** *Does it say anything at all?* A theorem can be true and say nothing. Test it against the simplest thing that one could do instead.

- (a) Show that n points of $$\mathbf{R}^d$$ can always be described by n − 1 numbers each, with all distances *exactly* right.
- (b) What does the theorem say about 300 islands with ε = 0.1?
- (c) From how many lists on does the theorem ask for no more numbers than (a), if ε = 0.5? And for ε = 0.1? (The equation cannot be solved for n. Try.)
- (d) All 300 lists lie on one straight line. How many numbers per list are really needed? Does this contradict the theorem?

<details class="check" markdown="1">
<summary>Only the result</summary>

(b) Nothing: 4,889 is more than 299. (c) From 270 lists on, and from 7,668 on. (d) One. No.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Take one of the points as the origin. The other n − 1 are arrows from there, and they span a space of at most n − 1 dimensions ([lesson 12.9](/math/linear-algebra/subspaces-basis-dimension-and-rank/)). Choose axes in this space that stand at right angles and have length 1 ([lesson 12.13](/math/linear-algebra/orthogonality-and-least-squares/)). In them every point has n − 1 coordinates, and no distance has changed. *This is what three points do: they always lie in one plane, however many dimensions there are around them.*

(b) **Nothing.** It says that 4,889 numbers per island are enough, and with 299 it can be done without any error. And if there are only a thousand days, one could simply send the lists.

(c) For ε = 0.5 look for the first n with 48 ln n ≤ n − 1. For 269: 268.5 against 268, not yet. For 270: 268.7 against 269. So **from 270 lists on**. For ε = 0.1 the same search ends at **7,668**. *So the theorem lives where there are very many points: thousands of texts, millions of pictures.* For two islands it is no use, and Problem 3 is the tool that helps.

(d) **One number**, the place on the line. There is no contradiction. The theorem says that k numbers are *sufficient*, for every set, also for the worst. It does not say that they are necessary, and least of all for your set.

But there is a difference that the paper does not mention at this point. For (a) and (d) one needs to know all the lists before one can choose the axes. *The tossed sums are chosen before anybody has seen a list.* Every island can do its work alone, and a new island can join tomorrow.

**Check.** 857.14 · ln 7,668 = 857.14 · 8.9448 = 7,667.0, and n − 1 is 7,667 ✓.

**Answer:** (a) n − 1 arrows span at most n − 1 dimensions. (b) Nothing. (c) 270 and 7,668. (d) One; no contradiction.

</details>

**7.** *Distance or square?* The introduction of the paper promises an embedding "without distorting the distances between any pair of points by more than a factor of (1 ± ε)". The theorem speaks of the squares of the distances.

- (a) Does the theorem prove what the introduction promises?
- (b) Which error in the distance itself does the theorem allow for ε = 0.1?
- (c) You only need the distances to 10 per cent, up and down. How large may ε be in the theorem? Which k is then sufficient, compared with ε = 0.1? (Treat the two sides separately. For the lower side the proof below will need only $$k \ge 8\ln n/\epsilon^2$$.)

<details class="check" markdown="1">
<summary>Only the result</summary>

(a) Yes, and more. (b) Between −5.1 and +4.9 per cent. (c) 0.19 below and 0.21 above; k = 222 ln n in place of 857 ln n.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) **Yes.** From the squares follow the distances with the factors √(1 − ε) and √(1 + ε). A root of a number between 0 and 1 is larger than the number, so √(1 − ε) ≥ 1 − ε. And √(1 + ε) ≤ 1 + ε. The distances stay within the promised limits, and even within narrower ones.

(b) √0.9 = 0.949 and √1.1 = 1.049. So **−5.1 to +4.9 per cent**. About half of ε, as always with a root.

(c) The distance may shrink to 0.9, so its square to 0.81: **ε = 0.19** below. It may grow to 1.1, its square to 1.21: **ε = 0.21** above. The lower side needs 8/0.19² = 221.6, times ln n. The upper one needs 4/c(0.21) = 4/(0.02205 − 0.003087) = 210.9, times ln n. The larger one counts: **k = 222 ln n**, about a quarter of 857 ln n. *Whoever has not noticed the small ² pays four times too much.*

**Check.** Twice the error in the square means a quarter of the numbers, by Problem 5 (b). 857/4 = 214, near 222 ✓.

**Answer:** (a) Yes. (b) −5.1 to +4.9 per cent. (c) 0.19 and 0.21; 222 ln n.

</details>

**8.** *Read closely.* On page 61 the authors explain the idea of their proof:

> It shows that the squared length of a random vector is sharply concentrated around its mean when the vector is projected onto a random k-dimensional subspace. Specifically, with probability O(1/n²), its (scaled) length is not distorted by more than (1 ± ε). The theorem then follows from a union bound.

- (a) Take the second sentence at its word, with n = 1,000. What does it say?
- (b) What must it say? Find two ways to repair it.
- (c) The text calls the paper of Johnson and Lindenstrauss [13], that of Indyk and Motwani [12], one on graphs [14], and one on algorithms without chance [15]. The list at the end has as its last four entries: [10] Indyk and Motwani, [11] Johnson and Lindenstrauss, [12] Linial, London and Rabinovich on "The geometry of graphs", [13] Sivakumar on "Algorithmic derandomization". What has happened? How does one find the right entry?

<details class="check" markdown="1">
<summary>Only the result</summary>

(a) Success with the chance of about one in a million. (b) "is distorted", or "1 − O(1/n²)". (c) From [12] on the text is two ahead of the list.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) That the length *stays right* with a chance of about 1/1,000,000. Then the method would be worthless.

(b) Either "with probability O(1/n²), its length **is** distorted by more than …", or "with probability **1 − O(1/n²)**, its length is not distorted …". *A "not" too many or a "1 −" too few.* The rest of the paper shows what was meant: for one pair, it says on the next page, the chance of a bad distortion "is at most 2/n²".

One finds such a slip only by putting in a number. The sentence sounds right, and all its parts are right.

(c) The numbers 12, 13, 14, 15 of the text are the entries 10, 11, 12, 13 of the list. **Two entries are missing before number 10**, or two were joined with others at a late moment, and the text was not changed. For [1] to [9] everything fits. *So go by the name, never by the number alone.* Whoever looks up [13] for the original paper lands in an article of 2002 about something else.

**Check.** The text cites [15], and the list ends with [13]. This alone proves that something has shifted ✓.

**Answer:** (a) A chance of a millionth. (b) Without "not", or with "1 −". (c) Shifted by two from [12] on; go by the names.

</details>

*Write in the notebook:* "claimed: k ≥ 4 ln n/c, for the *squares*. Useless below 270 points (ε = 0.5) or 7,668 (ε = 0.1). Slip p. 61: 'not distorted'."

## Part 3: From the lemma to the theorem

The paper puts all the hard work into a lemma and first shows what it is good for. Here is the setting. A random vector of length 1 in d dimensions is projected onto its first k coordinates, and L is the squared length of what remains. Of d squares that add up to 1, L contains the first k. So its mean is μ = k/d. How far does it stray?

> **Lemma 2.2.** Let k < d. Then
>
> a. If β < 1, then
>
> $$\begin{aligned} &\Pr\Bigl[L \le \frac{\beta k}{d}\Bigr] \\[4pt] &\le \beta^{k/2}\Bigl(1 + \frac{(1-\beta)k}{d-k}\Bigr)^{(d-k)/2} \\[4pt] &\le \exp\Bigl(\frac k2(1 - \beta + \ln\beta)\Bigr). \end{aligned}$$
>
> b. If β > 1, then
>
> $$\begin{aligned} &\Pr\Bigl[L \ge \frac{\beta k}{d}\Bigr] \\[4pt] &\le \beta^{k/2}\Bigl(1 + \frac{(1-\beta)k}{d-k}\Bigr)^{(d-k)/2} \\[4pt] &\le \exp\Bigl(\frac k2(1 - \beta + \ln\beta)\Bigr). \end{aligned}$$

In words: the chance that L is only the share β of its mean, or β times as large as its mean, falls exponentially with k. For the moment believe it. In this part you get from the lemma to the theorem.

**9.** *Two lids for the logarithm.* For β = 1 − ε and β = 1 + ε the paper uses

> the inequality ln(1 − x) ≤ −x − x²/2, valid for all 0 ≤ x < 1

and

> the inequality ln(1 + x) ≤ x − x²/2 + x³/3 (which is valid for all x ≥ 0)

- (a) Prove both.
- (b) The first one stops after the square. Why does the second one drag a cube along? Would ln(1 + x) ≤ x − x²/2 not be nicer?
- (c) Put β = 1 − ε and β = 1 + ε into the lemma. What are the two bounds for the chance that L deviates by more than εμ, below and above?
- (d) Which of the two sides decides about k? Compare the two with each other for ε = 0.5.

<details class="check" markdown="1">
<summary>Only the result</summary>

(b) It is false, for example for x = 0.5. (c)

$$\exp\Bigl(-\frac{k\epsilon^2}{4}\Bigr),\quad \exp\Bigl(-\frac{k(\epsilon^2/2 - \epsilon^3/3)}{2}\Bigr)$$

(d) The upper side.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Take the right side minus the left side. At x = 0 the result is 0. Then look at the derivative. For the first one:

$$\begin{aligned} h(x) &= -x - \tfrac{x^2}{2} - \ln(1-x) \\[4pt] h'(x) &= -1 - x + \frac{1}{1-x} = \frac{x^2}{1-x} \ge 0 \end{aligned}$$

For the second one:

$$\begin{aligned} h(x) &= x - \tfrac{x^2}{2} + \tfrac{x^3}{3} - \ln(1+x) \\[4pt] h'(x) &= 1 - x + x^2 - \frac{1}{1+x} = \frac{x^3}{1+x} \ge 0 \end{aligned}$$

*What only goes one way?* The gap h begins at 0 and can only grow. So the right side is never below the left one.

(b) Nicer, but **false**: ln 1.5 = 0.405, and 0.5 − 0.125 = 0.375. The series of the logarithm explains it ([lesson 11.5](/math/series-and-approximation/the-series-everyone-uses/)). In ln(1 − x) all terms are negative. Leave some out, and you are above. In ln(1 + x) the signs alternate. Then you are above only if you stop after a plus.

{% include figure.html name="jl-lids" caption="Left: ln(1 − x) and the lid above it. Right: ln(1 + x). Without the cube the curve would lie below the logarithm." %}

(c) Below: 1 − (1 − ε) + ln(1 − ε) ≤ ε − ε − ε²/2 = −ε²/2. Times k/2 this is **−kε²/4**. Above: 1 − (1 + ε) + ln(1 + ε) ≤ −ε + ε − ε²/2 + ε³/3 = −c(ε). Times k/2 it is **−k c(ε)/2**.

(d) The bound that falls more slowly decides. c(ε)/2 = ε²/4 − ε³/6 is smaller than ε²/4, so it is **the upper side**. For ε = 0.5 it is k/24 against k/16. With k = 48 ln n the upper side has the bound $$n^{-2}$$ and the lower one $$n^{-3}$$. *It is easier for L to be too large than to be too small, because downwards there is a wall at 0 and upwards there is room.*

**Check.** For small x the first lid must be close: x = 0.1 gives ln 0.9 = −0.10536 and −0.105 ✓.

**Answer:** (a) By the derivative of the gap. (b) It is false. (c) See above. (d) The upper side.

</details>

**10.** *All pairs at once.* The paper goes on:

> Using the trivial union bound, the chance that some pair of points suffers a large distortion is at most $$\binom n2 \times 2/n^2 = 1 - 1/n$$. Hence f has the desired properties with probability at least 1/n.

- (a) Where do the 2/n² come from? Show with (2.1) that each side has at most the chance 1/n².
- (b) Work out the product. What does it say for n = 2?
- (c) 300 lists have 44,850 pairs, and many pairs share a list. In the last lesson a hundred lanterns shared nine numbers, and a formula of the paper was wrong because of it. Why does the sharing do no harm here?
- (d) What is so special about the 4 in (2.1)? Try 3.9 and 4.1 for n = 1,000.

<details class="check" markdown="1">
<summary>Only the result</summary>

(b) (n − 1)/n; success with a chance of at least ½. (c) The union bound adds, it does not multiply. (d) The sum of all chances is at most 1.41 with 3.9, and 0.71 with 4.1. With 4 it stays just below 1.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From (2.1) follows k c(ε)/2 ≥ 2 ln n. So the upper side has at most the chance exp(−2 ln n) = 1/n². For the lower side ε²/4 is even larger than c(ε)/2, so the same holds. Both sides together: **2/n²**.

(b) There are n(n − 1)/2 pairs:

$$\frac{n(n-1)}{2}\cdot\frac{2}{n^2} = \frac{n-1}{n} = 1 - \frac1n$$

For n = 2 there is only one pair. It fails with a chance of at most ½.

(c) Because nobody has claimed that the pairs are independent. *The chance that at least one of many things happens is at most the sum of the single chances* ([lesson 14.1](/math/probability-and-statistics/outcomes-events-and-the-rules-of-probability/)). If the things happen together, the sum counts something twice, and then it is too large, never too small. **An "at most" survives every kind of sharing.** The formula of the last lesson was a product, (1 − P)¹⁰⁰, and an "about". That is another kind of thing.

{% include figure.html name="jl-union" caption="Four bad events. Together they cover at most as much as the sum of their areas. If they overlap, it is less." %}

(d) With another number a in place of 4 one side has the chance $$n^{-a/2}$$, and all together have at most $$n^{2-a/2}$$, nearly. For n = 1,000: a = 3.9 gives $$1{,}000^{0.05}$$ = **1.41**. A chance of at most 1.41, that is no information. a = 4.1 gives $$1{,}000^{-0.05}$$ = **0.71**. *The 4 is the smallest number for which the sum of all bounds stays below 1 for every n.* Two comes from the pairs, because there are about n² of them, and another 2 from the root in the exponent k/2. That the map exists for a = 3.9 is not refuted. Only this proof does not see it.

**Check.** For n = 300: 44,850 · 2/90,000 = 0.99667 = 1 − 1/300 ✓.

**Answer:** (a) 2 ln n in the exponent, twice. (b) 1 − 1/n; at least ½. (c) A sum of chances is an upper bound also for things that hang together. (d) At 4 the sum gets below 1.

</details>

**11.** *The price of certainty.* A chance of 1/n that everything is right is not much. The paper: "Repeating this projection O(n) times can boost the success probability to the desired constant".

- (a) You have 10,000 lists and ε = 0.1. How many tries are needed, so that at least one succeeds with 99 per cent, if each succeeds only with the chance 1/n?
- (b) How do you notice which try has succeeded? How much work is that?
- (c) There is a cheaper way. Take a somewhat larger k. Derive a formula for the k with which the *first* try fails with at most the chance p. What does it give in the example, for p = 0.01?
- (d) What do the words "randomized polynomial time" mean?

<details class="check" markdown="1">
<summary>Only the result</summary>

(a) 46,050 tries. (c)

$$k \ge \frac{4\ln n + 2\ln(1/p)}{\epsilon^2/2 - \epsilon^3/3}$$

In the example 9,869 in place of 7,895, one try.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) All m tries fail with the chance (1 − 1/n)ᵐ, which is about $$e^{-m/n}$$. This is to be 0.01, so m = n ln 100 = 4.605 n, about **46,050**.

(b) After each try one has to compare all pairs, 5 · 10⁷ of them, each once in the long lists and once in the short ones. The long distances have to be calculated only once. The short ones 46,050 times. *And whoever has calculated all the long distances might not need the short lists any more.*

(c) The chance of failure is at most n² · exp(−k c/2), leaving out the small factor (n − 1)/n. This is to be at most p:

$$\begin{aligned} \frac{k\,c(\epsilon)}{2} &\ge 2\ln n + \ln\frac1p \\[4pt] k &\ge \frac{4\ln n + 2\ln(1/p)}{c(\epsilon)} \end{aligned}$$

In the example (36.84 + 9.21)/0.0046667 = 9,868.2, so **9,869**. A quarter more numbers in each short list, and in exchange one try in place of 46,050, and no comparison at all. *In an exponent, certainty is cheap.*

Johnson and Lindenstrauss knew this in 1984. Their proof says that the projection works "with positive probability (which can be made arbitrarily close to one by adjusting k)". And Dimitris Achlioptas has it in his theorem of 2001 in the form 4 + 2β in place of 4.

(d) *Randomized*: coins are used, and it may take several tries. *Polynomial*: one try takes a number of steps that is bounded by a power of n and d, and on average n tries are enough. It is not promised after which try it is over. That the map *exists* would already follow from a chance above 0. *One proves that something exists by showing that chance finds it sooner or later.*

**Check.** p = 1/e adds 2/c, for ε = 0.1 these are 429 numbers. And p = 1 − 1/n, nearly 1, adds nothing: this is (2.1) ✓.

**Answer:** (a) 46,050. (b) By comparing all pairs. (c) 9,869. (d) Chance decides about the number of tries; each try is short.

</details>

**12.** *The factor in front.* "Now set the map $$f(v_i) = (\sqrt{d/k})\,v'_i$$", where v′ is the projection of v. And in the discussion at the end the authors describe the map of Indyk and Motwani: take a table A with k rows and d columns, fill it with independent standard normal numbers, and set $$f(x) = \tfrac{1}{\sqrt d}(Ax)$$.

- (a) Why √(d/k)?
- (b) In the proof only the length of a single vector is studied. Why is that enough for distances between two points?
- (c) Calculate the mean of $$\lVert f(x)\rVert^2$$ for the second map. Is it what the theorem needs?
- (d) Is the factor $$1/\sqrt d$$ a misprint? What was meant? Which factor would you write?
- (e) Would it matter in practice?

<details class="check" markdown="1">
<summary>Only the result</summary>

(a) The projection keeps on average only the share k/d of the square. (b) f is linear. (c) $$\tfrac kd\lVert x\rVert^2$$; no. (d) $$1/\sqrt k$$.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Of the squared length only the share k/d remains on average. The factor d/k in the square, **√(d/k) in the length**, makes good for it.

(b) Projecting is linear, and so is multiplying by a number: **f(u) − f(v) = f(u − v)**. So the distance between the images is the length of the image of the difference. It is Problem 1 (d) once more. *Without this, one would have to look at each pair of positions. With it, a single arrow is enough.*

(c) Each coordinate of Ax is a sum $$\sum_j a_{ij}x_j$$ of independent normal numbers. Its mean is 0 and its variance $$\sum_j x_j^2 = \lVert x\rVert^2$$. So each of the k squares has the mean ‖x‖², and

$$E\,\lVert f(x)\rVert^2 = \frac1d\cdot k\,\lVert x\rVert^2 = \frac kd\,\lVert x\rVert^2$$

The theorem needs ‖x‖². For k = 7,895 and lists of a million entries every distance would come out at 9 per cent of its true value.

(d) It is not simply a misprint, since it stands there twice. The rows of A have about the length √d. Divided by √d they are nearly unit vectors, and they stand nearly at right angles to each other. So $$\tfrac1{\sqrt d}A$$ is *nearly the projection*, and this is just what the text says there: "this mapping is almost the same as projecting onto a random k-dimensional subspace". What has been forgotten is the stretch by √(d/k) afterwards. Both together are

$$\sqrt{\frac dk}\cdot\frac{1}{\sqrt d} = \frac{1}{\sqrt k}$$

So for f one must write **1/√k**.

(e) Whoever only asks which of two distances is larger does not notice it, for all distances shrink by the same factor. Whoever compares a short distance with a true one gets nonsense. *A factor that is the same for everybody hides well. One finds it by calculating the mean.*

**Check.** The smallest case: d = k. Then both factors agree, and nothing has to be stretched ✓.

**Answer:** (a) To make up for the lost share. (b) Because f is linear. (c) (k/d)‖x‖², no. (d) 1/√k; the stretch is missing. (e) Only where lengths are compared with true ones.

</details>

*Write in the notebook:* "Lemma ⇒ theorem: two lids for ln, then sum over all pairs. Sharing is harmless, since 'at most'. 1/n is only what the proof guarantees."

## Part 4: The lemma

This is the heart of the paper, one page in print. The printed final equations stand in the problems. The way to them is yours.

**13.** *Turn the stage.* The authors begin with two sentences that contain no calculation:

> Hence the aim is to estimate the length of a unit vector in $$\mathbf{R}^d$$ when it is projected onto a random k-dimensional subspace. However, this length has the same distribution as the length of a random unit vector projected down onto a fixed k-dimensional subspace.

Then they take d independent standard normal numbers $$X_1, \ldots, X_d$$ and set $$Y = \tfrac{1}{\lVert X\rVert}(X_1, \ldots, X_d)$$. "It is easy to see that Y is a point chosen uniformly at random from the surface". The first k coordinates of Y form the vector Z, and L = ‖Z‖². "Clearly the expected squared length of Z is μ = E[L] = k/d."

- (a) Why may one exchange "fixed arrow, random plane" for "random arrow, fixed plane"?
- (b) Why is Y uniform on the sphere? Which property of the normal distribution is needed?
- (c) Somebody takes numbers that are uniform between −1 and 1 in place of the normal ones. What goes wrong? Compare in two dimensions the directions along an axis and along a diagonal.
- (d) Prove what is "clearly" true: E[L] = k/d.
- (e) The smallest case is d = 2 and k = 1. How likely is it that L is at most half its mean?

<details class="check" markdown="1">
<summary>Only the result</summary>

(c) The diagonal gets twice as much as the axis. (d) d equal means with the sum 1. (e) ⅓.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Only the position of the two *to each other* matters. Turn the whole stage so that the plane lies where you want it. Then the arrow points somewhere at random. No length has changed.

{% include figure.html name="jl-stage" caption="Left: the arrow stands still and the line is random. Right: the same picture, turned until the line lies flat. The shadow has the same length." %}

(b) The density of X is the product of d bells:

$$e^{-x_1^2/2}\cdots e^{-x_d^2/2} = e^{-(x_1^2+\cdots+x_d^2)/2}$$

It depends **only on the distance from the origin**, not on the direction. So no direction is preferred. Dividing by the length throws the distance away and keeps the direction. This is the round hill of [lesson 14.8](/math/probability-and-statistics/the-normal-distribution-in-one-and-many-dimensions/).

(c) Then the points fill a square evenly, and a square reaches further along its diagonals. In a narrow wedge of angle α lies the area αr²/2, where r is the way to the edge. Along an axis r = 1, along a diagonal r = √2. **The diagonal gets twice as many points.** In many dimensions it becomes much worse, for a cube of dimension d reaches √d times as far into its corners.

(d) The squares $$Y_1^2, \ldots, Y_d^2$$ add up to 1, always. So their means add up to 1. No coordinate is distinguished from the others, so all d means are equal, and each is 1/d. The first k together have the mean **k/d**. *Two questions were enough: what must it add up to, and what do they share? They share the same role.*

(e) In the plane Y = (cos φ, sin φ) with a uniform angle, and L = cos² φ with the mean ½. L ≤ ¼ means that $$\lvert\cos\varphi\rvert$$ ≤ ½, so φ lies between 60° and 120° or opposite. That is 120° of 360°, **one third**.

**Check.** For k = d the mean is 1, and L is always 1 ✓.

**Answer:** (a) Only the mutual position counts. (b) The density depends only on the length. (c) Twice as many points along the diagonal. (d) See above. (e) ⅓.

</details>

**14.** *An "easily-proved fact".* The authors write: "We use the easily-proved fact that if X ∼ N(0, 1), then $$E[e^{sX^2}] = 1/\sqrt{1-2s}$$, for $$-\infty < s < \tfrac12$$."

- (a) Prove it.
- (b) What happens at s = ½ and beyond?
- (c) Expand both sides in powers of s, up to s². Which means can you read off?
- (d) What follows for the scatter of $$X_1^2 + \cdots + X_k^2$$? Where have you met the result before?

<details class="check" markdown="1">
<summary>Only the result</summary>

(b) The mean is infinite. (c) E[X²] = 1 and E[X⁴] = 3. (d) Mean k, variance 2k, so the scatter is √(2/k) of the mean: Problem 3.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Write down the mean as an integral and join the exponents:

$$E[e^{sX^2}] = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{\infty} e^{-(1-2s)x^2/2}\,dx$$

This is a bell curve again, only wider or narrower. With $$u = x\sqrt{1-2s}$$ we have $$dx = du/\sqrt{1-2s}$$, and the bell in u has the area √(2π):

$$E[e^{sX^2}] = \frac{1}{\sqrt{1-2s}}$$

(b) At s = ½ the exponent is 0, and one adds up the height 1 over the whole line. Beyond that the height even grows. **The mean is infinite.** *The bell falls like* $$e^{-x^2/2}$$*, and it can only carry what grows more slowly.* This limit ½ turns up again in the next problem.

(c) On the left $$1 + s\,E[X^2] + \tfrac{s^2}{2}E[X^4] + \cdots$$, on the right by the binomial series $$(1-2s)^{-1/2} = 1 + s + \tfrac32 s^2 + \cdots$$. Comparing gives **E[X²] = 1** and **E[X⁴] = 3**.

(d) Var(X²) = 3 − 1 = 2. For k independent squares the mean is k and the variance 2k. The scatter is √(2k), and this is **√(2/k)** of the mean. *It is the same formula as for the coins in Problem 3.* With coins there was one more term, $$-2\sum\delta_i^4$$. A coin always throws ±1, and a bell sometimes throws 0.1 and sometimes 3. So the coins are never worse.

**Check.** For s = 0 both sides are 1 ✓. For s = −4: the mean of $$e^{-4X^2}$$ is 1/√9 = ⅓, a number between 0 and 1, as it must be ✓.

**Answer:** (a) A bell with another width. (b) Infinite. (c) 1 and 3. (d) √(2/k) of the mean, as with the coins.

</details>

**15.** *Six lines.* Now the chain at the centre of the paper. S stands for the first k squares, $$X_1^2 + \cdots + X_k^2$$, and T for all d of them. Let β < 1.

$$\begin{aligned} &\Pr[\,d\,S \le k\beta\,T\,] \\[4pt] &= \Pr[\,k\beta\,T - d\,S \ge 0\,] \\[4pt] &= \Pr\bigl[\exp\{t(k\beta\,T - d\,S)\} \ge 1\bigr] \\[4pt] &\le E\bigl[\exp\{t(k\beta\,T - d\,S)\}\bigr] \\[4pt] &= E[e^{tk\beta X^2}]^{\,d-k}\;E[e^{t(k\beta-d)X^2}]^{\,k} \\[4pt] &= (1-2tk\beta)^{-(d-k)/2}\,\bigl(1-2t(k\beta-d)\bigr)^{-k/2} \end{aligned}$$

- (a) Why is the first line the chance from the lemma?
- (b) Give the reason for each of the five steps. Which of them need t > 0, which need the independence?
- (c) The last line is called g(t). For which t is it valid?
- (d) What is g(0)? What does the bound say there?
- (e) Is it worth going away from 0? Calculate the slope of ln g at t = 0.

<details class="check" markdown="1">
<summary>Only the result</summary>

(c) For $$0 < t < \dfrac{1}{2k\beta}$$. (d) 1. (e) kd(β − 1), negative for β < 1.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) L = S/T, for Y is X divided by its length. So L ≤ βk/d is the same as dS ≤ kβT. *The fraction is gone, and with it the only thing that was hard to handle.*

(b) One after the other:

1. Everything on one side.
2. Multiplying by t **> 0** keeps the direction. The exponential function only grows, so the event stays the same. And $$e^0 = 1$$.
3. **Markov's inequality** ([lesson 14.9](/math/probability-and-statistics/tail-bounds/)). The exponential is never negative, so the chance for "at least 1" is at most the mean divided by 1.
4. Sort by the X. Each of the first k occurs in both sums and gets the factor t(kβ − d). Each of the other d − k occurs only in T and gets tkβ. The exponential of a sum is a product, and **because of the independence** the mean of the product is the product of the means.
5. The fact of Problem 14, once with s = tkβ and once with s = t(kβ − d).

(c) Both s must be below ½. For the first one t < 1/(2kβ). The second one is smaller than the first, since d has been subtracted, so it gives nothing new. The paper says: it "is subsumed by the former".

(d) **g(0) = 1**. A chance is at most 1. True, and worth nothing.

(e) Take the logarithm and then the derivative at 0:

$$\begin{aligned} (\ln g)'(0) &= (d-k)\,k\beta + k(k\beta - d) \\[4pt] &= kd\beta - kd = kd(\beta - 1) \end{aligned}$$

For β < 1 this is **negative**. So g falls when t leaves 0, and the bound becomes better than 1. For β > 1 it is positive. Then one would have to go to the other side, and exactly this is what part (b) of the lemma does.

*The slope at 0 is the mean of kβT − dS.* If this mean is negative, the event "≥ 0" is an exception, and one can have a bound for it. If it is positive, there is nothing to prove.

**Check.** The mean of kβT − dS is kβd − dk = kd(β − 1) ✓, the same as the slope.

**Answer:** (a) L = S/T. (b) t > 0 in the second step, independence in the fourth. (c) 0 < t < 1/(2kβ). (d) 1. (e) kd(β − 1).

</details>

**16.** *The best t.* The bound holds for every permitted t, so take the best. "Now, to minimize g(t), we maximize", says the paper,

$$f(t) = (1-2tk\beta)^{d-k}\,\bigl(1-2t(k\beta-d)\bigr)^{k}$$

and "we get that the maximum is achieved at"

$$t_0 = \frac{1-\beta}{2\beta(d-k\beta)}$$

"which lies in the permitted range". Then $$g(t_0) = 1/\sqrt{f(t_0)}$$ is to be the bound of the lemma.

- (a) Why f in place of g?
- (b) Find $$t_0$$. (It is one line shorter with the logarithm.)
- (c) Is it really a maximum? Does it lie in the permitted range?
- (d) Calculate $$f(t_0)$$ and from it the bound.
- (e) Put in d = 4, k = 2 and β = ½. Draw g.

<details class="check" markdown="1">
<summary>Only the result</summary>

(d)

$$\begin{aligned} f(t_0) &= \Bigl(\frac{d-k}{d-k\beta}\Bigr)^{d-k}\Bigl(\frac1\beta\Bigr)^{k} \\[4pt] g(t_0) &= \beta^{k/2}\Bigl(1 + \frac{k(1-\beta)}{d-k}\Bigr)^{(d-k)/2} \end{aligned}$$

(e) $$t_0 = \tfrac16$$, g = 0.75.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$g = f^{-1/2}$$. Where f is largest, g is smallest, and f has no roots and no negative exponents.

(b) ln f = (d − k) ln(1 − 2tkβ) + k ln(1 − 2t(kβ − d)). Its derivative is 0 if

$$\frac{(d-k)\,k\beta}{1-2tk\beta} = \frac{k\,(d-k\beta)}{1+2t(d-k\beta)}$$

Here −(kβ − d) was written as d − kβ, which is positive. Divide by k and multiply crosswise:

$$\begin{aligned} &(d-k)\beta + 2t(d-k)\beta(d-k\beta) \\[4pt] &= (d-k\beta) - 2tk\beta(d-k\beta) \end{aligned}$$

Bring everything with t to the left. There (d − k) + k = d remains:

$$\begin{aligned} 2t\,\beta d\,(d-k\beta) &= (d-k\beta) - (d-k)\beta \\[4pt] &= d(1-\beta) \end{aligned}$$

Divide by $$2\beta d(d-k\beta)$$, and $$t_0$$ stands there.

(c) ln f is a sum of logarithms of straight lines, with positive factors. Each of them is curved downwards everywhere, so their sum is too. Such a curve has only one peak, and this is it. *No second derivative is needed.* The range: $$t_0 > 0$$ because β < 1. And $$t_0 < 1/(2k\beta)$$ means k(1 − β) < d − kβ, that is, **k < d**. The assumption of the lemma is needed exactly here.

(d) The two brackets at $$t_0$$:

$$1 - 2t_0k\beta = 1 - \frac{k(1-\beta)}{d-k\beta} = \frac{d-k}{d-k\beta}$$

$$1 + 2t_0(d-k\beta) = 1 + \frac{1-\beta}{\beta} = \frac1\beta$$

This gives $$f(t_0)$$. The root of its reciprocal is $$\beta^{k/2}\bigl(\tfrac{d-k\beta}{d-k}\bigr)^{(d-k)/2}$$. And d − kβ = (d − k) + k(1 − β), so the fraction is 1 + k(1 − β)/(d − k). **This is line (2.2) of the paper.**

(e) $$t_0$$ = ½/(2 · ½ · 3) = **1/6**. f = (2/3)² · 2² = 16/9, and g = **3/4**.

{% include figure.html name="jl-best" caption="The bound g(t) for d = 4, k = 2, β = ½. It begins at 1, dips to 0.75 and then shoots up. The dashed line is the true chance." %}

**Check.** The formula of the lemma: β(1 + (1 − β) · 2/2) = ½ · 1.5 = 0.75 ✓. The true chance is 0.25 (Problem 19). The bound is right, and not close.

**Answer:** (a) f has no roots. (b) Set the derivative of ln f to 0. (c) Yes, a single peak; yes, because k < d. (d) See above. (e) 1/6 and 0.75.

</details>

**17.** *The second lid.* The lemma has another line below it: the bound is at most $$\exp\bigl(\tfrac k2(1-\beta+\ln\beta)\bigr)$$. The paper does not say why.

- (a) Prove it.
- (b) What has disappeared? What does that mean for the islands?
- (c) Compare the three numbers for d = 4, k = 2 and β = ½: the truth, the first bound and the second one.
- (d) Show that near β = 1 the second bound becomes the bell $$e^{-k(\beta-1)^2/4}$$. What does the lemma say for β = 1 itself?

<details class="check" markdown="1">
<summary>Only the result</summary>

(a) From $$1 + x \le e^x$$. (b) d. (c) 0.25, 0.75, 0.82. (d) 1, so nothing.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Take x = (1 − β)k/(d − k) in $$1 + x \le e^x$$ and raise to the power (d − k)/2. The d − k cancels:

$$\Bigl(1 + \frac{(1-\beta)k}{d-k}\Bigr)^{(d-k)/2} \le e^{(1-\beta)k/2}$$

And $$\beta^{k/2} = e^{(k/2)\ln\beta}$$. Multiply both. One has to take care of one thing only: for the power the left bracket must not be negative. For β < 1 it is larger than 1.

(b) **The number of days d.** This is the place in the proof where the theorem becomes independent of the length of the lists. For very long lists the two sides agree in the limit, since (1 + a/m)ᵐ tends to eᵃ. So nothing is given away there.

(c) The truth 0.25, the first bound 0.75, the second exp(½ + ln ½) = **0.82**.

(d) With β = 1 + x and ln(1 + x) ≈ x − x²/2 we have 1 − β + ln β ≈ −x²/2. Times k/2 it is −kx²/4. **At β = 1 the bound is 1.** That is as it must be. L is below its mean about half the time. That is no rare event, so no honest bound can call it rare.

**Check.** A bell with the scatter √(2/k) has at the distance x the height $$e^{-x^2/(2\cdot 2/k)} = e^{-kx^2/4}$$ ✓. *The lemma is the bell of Problem 3, with a proof.*

**Answer:** (a) $$1 + x \le e^x$$. (b) d; the length of the lists plays no part. (c) 0.25, 0.75, 0.82. (d) The bell; 1.

</details>

**18.** *"Almost exactly the same".* So the paper begins the proof of part (b), for β > 1. "The same calculations show" that the chance is at most g(−t), "for 0 < t < 1/2(d − kβ)", where the whole product 2(d − kβ) stands under the 1. And: "this is minimized at $$-t_0$$, where $$t_0$$ is as defined in the previous proof. This does lie in the desired range (0, 1/2(d − kβ)) for β > 1".

- (a) Which signs have turned round, and why is $$-t_0$$ positive now?
- (b) Test the claim about the range.
- (c) Read the condition on t once more. For which β can no t fulfil it? What is the true chance then?
- (d) Put d = 400, k = 274 and β = 1.5 into the lemma. What does the first bound say?
- (e) Is the lemma false? Is the theorem in danger? How would you mend the text?

<details class="check" markdown="1">
<summary>Only the result</summary>

(b) True, because (β − 1)/β < 1. (c) For kβ ≥ d; then the chance is 0. (d) $$(1.5)^{137}\cdot(-\tfrac{11}{126})^{63}$$, a negative number. (e) As printed yes; no; add "kβ < d, else the chance is 0".

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Now the question is about dS ≥ kβT, so the difference dS − kβT stands in the exponent, the old one with a minus. That is the same as −t in place of t. And $$t_0$$ contains 1 − β, which is negative now, so $$-t_0$$ is **positive**. By Problem 15 (e) this is the right direction.

(b) $$-t_0 = \dfrac{\beta-1}{\beta}\cdot\dfrac{1}{2(d-k\beta)}$$. The first fraction is less than 1. ✓

(c) If **kβ ≥ d**, then d − kβ is 0 or negative, and there is no such t. But then nothing has to be calculated. L is a part of a sum of squares that is 1, so L ≤ 1. The claim L ≥ βk/d would need at least 1. **The chance is 0.** (For kβ = d it would need all other coordinates to be exactly 0, and this has the chance 0 as well.)

(d) The bracket is 1 + (1 − 1.5) · 274/126 = 1 − 137/126 = **−11/126**. The exponent (d − k)/2 is 63, an odd number. So the first bound is **negative**. A chance is to be at most a negative number.

(e) **As printed, the first inequality of part (b) is false for such numbers.** The second bound stays true, since 0 is less than any exponential. And the proof of the theorem uses only the second one. So the theorem is safe, but it does need the case: with ε = 0.5 and k = 274 all lists with 275 to 411 entries belong to it. One sentence mends it: *"If kβ ≥ d, the probability is 0. So let kβ < d."*

*How does one find such a thing? Not by checking the calculation, for the calculation is right. One asks of every condition whether it can be empty.*

**Check.** Is d = 400 permitted at all? The lemma demands only k < d: 274 < 400 ✓.

**Answer:** (a) t becomes −t; 1 − β is negative. (b) It is true. (c) kβ ≥ d, chance 0. (d) A negative number. (e) The first bound fails there, the theorem holds; one more sentence.

</details>

*Write in the notebook:* "Lemma: Markov for an exponential, then the best t. d falls out through 1 + x ≤ eˣ. Gap: kβ ≥ d is missing in part (b). Harmless for the theorem."

## Part 5: How careful is the paper?

A proof gives a bound. It does not say how close it is. You find that out by comparing it with the truth, wherever the truth can be had.

**19.** *Two cases that can be calculated exactly.* Take k = 2. For two standard normal numbers the chance that $$X_1^2 + X_2^2 \ge r$$ is $$e^{-r/2}$$. ([Lesson 13.13](/math/multivariable-calculus/the-gaussian-integral/) has this as a problem.)

- (a) Let d = 4. Show that L is uniform between 0 and 1. So what is the chance in Problem 16 (e)?
- (b) Let d be very large. Then the sum of all d squares is almost exactly d. What is the chance that L is at least β times its mean? Compare it with the second bound of the lemma, for β = 2 and β = 3.
- (c) By which factor is the bound too large in (b)? Does this factor matter?

<details class="check" markdown="1">
<summary>Only the result</summary>

(a) β/2, so 0.25. (b) $$e^{-\beta}$$ against $$\beta e^{1-\beta}$$: 0.135 against 0.74, and 0.050 against 0.41. (c) By eβ.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Write A = $$X_1^2 + X_2^2$$ and B = $$X_3^2 + X_4^2$$. They are independent, and both have the tail $$e^{-r/2}$$. L = A/(A + B) is larger than x exactly when A > qB with q = x/(1 − x). For a fixed B this has the chance $$e^{-qB/2}$$. Now take the mean over B, which has the density ½$$e^{-b/2}$$:

$$\int_0^\infty e^{-qb/2}\cdot\tfrac12e^{-b/2}\,db = \frac{1}{1+q} = 1 - x$$

So Pr[L ≤ x] = x: **L is uniform**. The mean is ½ = k/d, as it should be. With x = βk/d = β/2 and β = ½ the chance is **0.25**. The bound was 0.75.

(b) L ≥ 2β/d means A ≥ 2β, and this has the chance $$e^{-\beta}$$. The bound with k = 2 is $$\exp(1 - \beta + \ln\beta) = \beta e^{1-\beta}$$. For β = 2: **0.135 against 0.74**. For β = 3: **0.050 against 0.41**.

(c) By the factor **eβ**, so 5.4 and 8.2. For a single pair that is a lot. But look at the exponents. Both fall with $$e^{-\beta}$$. *The bound has the right speed and the wrong height.* How much that matters, the next problem shows.

**Check.** In (a) Pr[L ≤ 1] = 1 and Pr[L ≤ 0] = 0 ✓.

**Answer:** (a) 0.25. (b) 0.135 and 0.74; 0.050 and 0.41. (c) eβ; it changes the height and not the speed.

</details>

**20.** *The whole paper in one line.* For large k the sum of k independent squares is nearly a bell. If d is much larger than k, then the sum of all d squares is almost exactly d, as in Problem 19 (b), and by Problem 14 the scatter of L is √(2/k) of its mean. (For a smaller d it is smaller, and for d = k it is 0.)

- (a) A deviation by the share ε, how many standard deviations z is that?
- (b) The tail of the bell behaves mostly like $$e^{-z^2/2}$$. Demand that this is 1/n², and solve for k. Compare with (2.1).
- (c) 10,000 lists, ε = 0.1, k = 7,895. Beyond z the bell has the area $$e^{-z^2/2}/(z\sqrt{2\pi})$$, nearly. What is the chance that one pair is bad? What is the sum over all pairs? Compare with the guarantee of the paper.
- (d) Where does the difference come from?
- (e) With k = 6,610 the exact chances of all pairs add up to 0.69, and $$e^{-0.69}$$ = ½. So already about every second try should succeed. What has been assumed here? And is the paper careful or careless?

<details class="check" markdown="1">
<summary>Only the result</summary>

(a) $$z = \epsilon\sqrt{k/2}$$. (b) $$k = 8\ln n/\epsilon^2$$. (c) 3.4 · 10⁻¹⁰; 0.017. The try succeeds with 98 per cent, the paper guarantees 0.01 per cent. (e) Very careful in the chance, much less so in k.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ε divided by √(2/k): **z = ε√(k/2)**.

(b) z²/2 = kε²/4 is to be 2 ln n, so

$$k = \frac{8\ln n}{\epsilon^2}$$

This is (2.1) without the cube, for 4/(ε²/2) = 8/ε². *A mean of k squares, its scatter, a bell, and n² pairs: that is the theorem.* You could have guessed it after Problem 3. The proof is needed because the bell is only approximately right, and least of all so far out in the tail.

(c) z = 0.1 · √3,947.5 = 6.283. $$e^{-19.74}$$ = 2.68 · 10⁻⁹, divided by 6.283 · 2.507 = 15.7, both sides together: **3.4 · 10⁻¹⁰**. Times 49,995,000 pairs: **0.017**. So one try succeeds with **98 per cent**. The paper guarantees 1/n, one in ten thousand. (With the exact distribution of the sum of squares, which leans a little to the right, the sum is 0.030, so 97 per cent.)

(d) From two places. The lid lies above the tail by the factor z√(2π) = 15.7. And for the upper side the cube was subtracted, so k is larger than 8 ln n/ε² = 7,368. That gives the factor $$e^{19.74 - 18.42}$$ = 3.7. Together 59, and 2/n² = 2 · 10⁻⁸ is 59 times 3.4 · 10⁻¹⁰.

*But only the lid is caution.* Without the cube the inequality for the logarithm is false (Problem 9 (b)). The sum of squares leans to the right, so on the upper side the truth is worse than the bell, and the cube pays for that. With the exact chances it is 5.6 · 10⁻¹⁰ above and 0.4 · 10⁻¹⁰ below. Together that is 33 times less than 2/n²: about 18 for the lid, and almost 2 because the proof reckons the lower side as high as the upper one.

(e) The ½ treats the pairs as independent, so it is an estimate and no guarantee. For certain one has only 1 − 0.69 = 31 per cent. (The next problem shows that the truth lies even a little above the estimate.)

Careful or careless? **Both.** In the chance the paper is off by a factor of ten thousand. But the k that comes out, 7,895, is only a fifth larger than 6,610. *Whatever stands in front of an exponential is cheap, what stands in the exponent is expensive.* So the authors could afford to throw away factors in front, and that made the proof short. And whoever reads "with probability at least 1/n" and prepares for ten thousand tries has taken a guarantee for a forecast.

With few lists and a large ε the k is further off, because ln n is small there and the factors in front weigh more. With 300 lists and ε = 0.5 the theorem asks for 274, and 181 are enough for every second try (Problem 21).

**Check.** Back from z to k: 2z²/ε² = 2 · 39.48/0.01 = 7,896 ✓.

**Answer:** (a) ε√(k/2). (b) 8 ln n/ε². (c) 3.4 · 10⁻¹⁰, 0.017; 98 per cent against 0.01. (d) From the lid, which is caution, and from the cube, which is needed. (e) Careful in the chance, much less so in k.

</details>

**21.** *An experiment.* The paper contains none, so we have made one. 300 lists, each with a 1 in a place of its own and else only zeros. So all 44,850 distances are equal. The table A was filled with normal numbers, 600 to 2,000 times for each k, and ε was 0.5. We counted the tries in which every pair stayed within the limits, and the pairs that did not.

| k | All good | Bad pairs | Predicted |
| ---: | ---: | ---: | ---: |
| 120 | 0.2 % | 14.3 | 14.6 |
| 150 | 12 % | 3.2 | 3.2 |
| 181 | 58 % | 0.69 | 0.68 |
| 210 | 86 % | 0.16 | 0.16 |
| 274 | 99.4 % | 0.007 | 0.007 |

"All good" is the share of tries without a bad pair, and "Bad pairs" the mean number per try. "Predicted" is the number of pairs times the exact chance of one pair.

- (a) What does the theorem guarantee for k = 274, and what was found?
- (b) The mean number of bad pairs was predicted well, although the pairs share lists. Why?
- (c) With k = 181 there are 0.68 bad pairs on average. If they were scattered independently, how many tries would be without any? Why were there more?
- (d) With k = 120 hardly one try succeeds. How bad is it really? Which question would you ask before you decide on k?
- (e) Now 300 lists on one straight line, for example the multiples 1, 2, …, 300 of the same list. The chance for a single pair to be good is 0.54 with k = 4. How many of the tries are good for *all* pairs? What does this say about the table?

<details class="check" markdown="1">
<summary>Only the result</summary>

(a) At least 0.33 per cent; 99.4. (b) Means always add up. (c) 51 per cent; bad pairs come in lumps. (d) 14 of 44,850 pairs, 0.03 per cent. (e) 54 per cent.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At least 1/300 = **0.33 per cent**. Found were **99.4 per cent**.

(b) **The mean of a sum is the sum of the means, whether the things hang together or not** ([lesson 14.4](/math/probability-and-statistics/expectation/)). This is why the union bound is so safe. It uses only the mean number of bad pairs. If the mean is 0.007, then at most 0.7 per cent of the tries can have one.

(c) $$e^{-0.68}$$ = **51 per cent**. Found were 58. If one column of A has turned out too long, then this list is too far away from *many* others. So bad pairs come in lumps, and then more tries stay free of them. *It is the same as with the lanterns in the last lesson.* There a hundred of them shared nine numbers, and 0.40 became 0.60. Here each list shares its column with 299 pairs, and that is a weaker tie.

(d) 14 of 44,850 are **0.03 per cent**. All the others are within the limits. *Do I need all pairs, or nearly all?* For "nearly all" k = 120 is plentiful: the scatter is √(2/120), so 13 per cent in the square and 6 in the distance. The ln n in the theorem is the price for the word "all".

(e) If all lists lie on a line, then all differences are multiples of one arrow. f is linear, so all 44,850 distances are distorted by the same factor. **Either all are good or none is: 54 per cent**, with k = 4. In the table 181 numbers were needed for about the same success. *Between 4 and 181 lies only one thing: how much the pairs have in common.* The theorem must hold for every set, so it counts as if they had nothing in common.

{% include figure.html name="jl-corners" caption="Share of tries in which all pairs are good. The curve on the right belongs to the 300 lists of the table, the one on the left to 300 lists on a line." %}

**Check.** For k = 4 the chance can be calculated with the tail $$e^{-r/2}(1 + r/2)$$ of four squares. Between 2 and 6 lie $$2e^{-1} - 4e^{-3}$$ = 0.736 − 0.199 = 0.537 ✓.

**Answer:** (a) 0.33 against 99.4 per cent. (b) Means add up in any case. (c) 51 per cent; lumps. (d) 0.03 per cent of the pairs; "all or nearly all?" (e) 54 per cent; the need for k comes from what the pairs do not share.

</details>

{% include viz.html type="function-plot" family="squeeze" caption="Each dot is a pair of lists. To the right its true distance, upwards the distance after the map. On the slanting line nothing has changed. Between the two other lines the square is right within the share ε." %}

*Try it:* begin with k = 1 and turn it up slowly. The cloud closes around the line, quickly at first and then more and more slowly. Leave k alone and add lists: the cloud keeps its width, only its edge sends out more stragglers. Then throw again, at the last slider, and see which pairs leave the wedge. Compare your k with the one that the theorem demands.

*Write in the notebook:* "Guarantee 1/n, truth 97 per cent. k only a fifth too large (ε = 0.1), half too large (ε = 0.5). The ln n pays for 'all'."

## Part 6: What does not come through

**22.** *What gets lost?* All distances survive. That sounds as if everything survived. Test it.

- (a) For arrows of length 1 the dot product measures how similar their directions are. Show that $$u\cdot v = \tfrac14\bigl(\lVert u+v\rVert^2 - \lVert u-v\rVert^2\bigr)$$. How wrong can the dot product be after the map, if both squares are right within the share ε?
- (b) Two texts have the similarity 0.90, two others 0.02, and ε = 0.1. What do you still know after the map?
- (c) One island is 10 away from Solveig's, another one 10.5. How large must k be, so that the tossed sums tell which one is nearer, with a safety of two standard deviations? Let the errors of the two be independent.
- (d) The short list of an island has ten numbers. Can one find out from it what the temperature was on the 200th day?

<details class="check" markdown="1">
<summary>Only the result</summary>

(a) By at most ε. (b) 0.8 to 1; −0.08 to 0.12. (c) About 1,690. (d) No.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Multiply out: ‖u + v‖² = 1 + 2u·v + 1 and ‖u − v‖² = 1 − 2u·v + 1. The difference is 4u·v ✓. Each square may be wrong by ε times its value, so the dot product by at most

$$\frac\epsilon4\bigl(\lVert u+v\rVert^2 + \lVert u-v\rVert^2\bigr) = \frac\epsilon4\cdot4 = \epsilon$$

(Then the theorem must be applied to the sums of the lists as well, so there are more points. This costs little, by Problem 5 (b).)

(b) 0.90 has become something **between 0.8 and 1**: similar, that is certain. 0.02 has become something **between −0.08 and 0.12**. Whether there was any similarity at all, nobody knows any more. *The error is ε as such, not ε of the value.* Large similarities survive, small ones drown.

(c) The squares are 100 and 110.25, with the difference 10.25. The scatters are √(2/k) times these values, and independent errors add up as squares: √(2/k) · √(100² + 110.25²) = 148.8 √(2/k). Twice this is to be 10.25:

$$k = 2\Bigl(\frac{2\cdot148.8}{10.25}\Bigr)^2 \approx 1{,}690$$

**More numbers than the lists have days.** *For close decisions the tossed sums are the wrong tool.* In practice one uses them for a first choice, "these fifty come into question", and compares the fifty in the original.

(d) **No.** Ten equations do not determine a thousand unknowns. There is a guess that is right on average, the sign of this day times the tossed sum. But all the other 999 days sit in it as noise. With temperatures around 12 this noise is about √999 · 12 = 380 degrees per round. *A short list answers the question for which it was made, and hardly any other.*

**Check.** For ε = 0 the bound in (a) is 0 ✓. If u = v, the dot product is 1, and only the length of 2u can be wrong: 4ε/4 = ε ✓.

**Answer:** (a) At most ε. (b) 0.90 stays similar; 0.02 is lost. (c) About 1,690. (d) No.

</details>

## Part 7: Away from the radio

Two cases from other places. Nobody says what they have to do with the paper.

**23.** On a coast 600 gulls get coloured rings on their legs, so that one can tell them apart through a telescope. The ringing group has eight colours. Each gull gets r rings, one above the other, and the colour of each ring is drawn at random.

- (a) Is r = 5 enough, so that no two gulls look the same?
- (b) How large must r be, so that with 99 per cent certainty no two gulls look the same?
- (c) Next year there are ten times as many gulls. How many more rings does each need?
- (d) In bad light two rings are often misread. So any two gulls should differ in at least three places. How large must r be now? What do you think of this as advice for a ringing group?
- (e) What would you do in place of drawing at random? Why can Solveig and Magnus not do it that way?

<details class="check" markdown="1">
<summary>Only the result</summary>

(a) No, 5.5 equal pairs are expected. (b) 9. (c) 2 or 3. (d) 12. (e) Hand the patterns out from a list.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Many pairs, and all of them must be good at once. The chance of a bad pair falls exponentially with the number of rings. So the number of rings grows with the logarithm of the number of gulls, and it does so twice, since there are about n² pairs.

(a) 600 gulls form 179,700 pairs. A certain pair is equal with the chance 1/8⁵ = 1/32,768. On average there are **5.5 equal pairs**. This hardly ever goes well, although there are 55 times as many patterns as gulls.

(b) 179,700/8ʳ ≤ 0.01 needs 8ʳ ≥ 17,970,000. 8⁸ = 16,777,216 is just too small, so **r = 9**.

(c) A hundred times as many pairs need 8ˣ = 100, x = 2.2. So **two or three rings more**. For our gulls it is two: the 9 of (b) had something to spare, and 11 are enough.

(d) Two gulls are too similar if they differ in 0, 1 or 2 places:

$$\Bigl(\frac18\Bigr)^{r}\Bigl(1 + 7r + 49\,\frac{r(r-1)}{2}\Bigr)$$

Times 179,700 this gives 0.058 for r = 11 and 0.0087 for **r = 12**. Twelve rings on a gull: good mathematics and bad advice.

(e) **Hand them out from a list.** With four rings there are 4,096 patterns, and one can give 600 different ones to 600 gulls, with certainty. If they are to differ in three places, one chooses the patterns as in the lab of [Stage 5](/math/advanced-algebra/paper-lab/), where Hamming chose his code words. *Chance is needed only where nobody has the overview.* The ringing group has it. Solveig and Magnus do not. Each of them knows only one of the two lists, and that is the whole point of the coins.

**Check.** For r = 0 all gulls look the same, and the formula gives 1 for each pair ✓.

**Answer:** (a) No, 5.5 pairs. (b) 9. (c) 2 or 3. (d) 12. (e) A list; the islands cannot see each other's data.

</details>

**24.** Glass fibres make plastic stiff. In a clear sample they lie in all directions, all of the same length. A microscope looks from above and shows only what one sees from there: each fibre as a line, shorter than it is.

{% include figure.html name="jl-fibres" caption="Eight fibres of the same length. Below them, on the ground, what the microscope sees." %}

- (a) The root of the mean square of the visible lengths is 0.41 millimetres. How long are the fibres?
- (b) For a random direction in space the height of the tip above the middle is distributed uniformly. (Archimedes knew it: zones of a sphere of equal height have equal areas, [lesson 10.11](/math/integral-calculus/areas-volumes-and-lengths/).) What share of the fibres appears shorter than half their length?
- (c) In another sample 35 per cent appear shorter than half. What do you suspect, and what would you ask?
- (d) In a third sample the lengths are different. What does the calculation of (a) give then?

<details class="check" markdown="1">
<summary>Only the result</summary>

(a) 0.50 mm. (b) 13 per cent. (c) The directions are not random. (d) The root of the mean square of the lengths.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A random arrow is projected onto a fixed plane. That is L with d = 3 and k = 2. The mean share of the square is 2/3.

(a) Visible square = ⅔ · true square, on average. So the length is 0.41 · √1.5 = **0.50 mm**. *It is the factor √(d/k) of the paper.*

(b) Let the fibre have the length 1 and the height h, uniform between 0 and 1. The visible part is √(1 − h²). It is below ½ if h > √0.75 = 0.866. So the share is 1 − 0.866 = **13 per cent**. Most fibres appear almost in full length. The mean height is ½, and then one still sees 87 per cent.

(c) More than twice as many short ones as there should be. **Many fibres stand upright**, towards the microscope. That happens if the plastic was pressed through a nozzle or flowed in this direction. Ask how the sample was cut from the piece, and look at it once from the side. *The factor √1.5 holds only for random directions. If they are not random, it is wrong, and nothing in the picture (a) warns you.* The distribution in (b) does.

(d) The mean square of the visible lengths is ⅔ of the mean square of the true ones, if length and direction have nothing to do with each other. So one gets **the root of the mean square of the lengths**. This is larger than the mean length, because long fibres count more.

**Check.** The mean of 1 − h² is 1 − ⅓ = ⅔ ✓, the same as k/d.

**Answer:** (a) 0.50 mm. (b) 13 per cent. (c) Fibres that stand upright; ask for the cut. (d) The root mean square length.

</details>

**25.** *The report.* Write it now, in ten sentences at most: what is claimed, what you have proved yourself, where the print has a slip or a gap, how far the bound is from the truth, and what is open. Do it from the notebook. Only then compare.

<details class="check" markdown="1">
<summary>Solution</summary>

Ours:

"The paper proves that n points can be mapped into k ≥ 4 ln n/(ε²/2 − ε³/3) dimensions so that all squared distances stay right within the share ε. We have closed every step: the two inequalities for the logarithm, the mean of $$e^{sX^2}$$, the best t and its place in the permitted range, and the sum over all pairs. The proof needs no independence of the pairs. The statement is empty as long as k is larger than n − 1, for ε = 0.5 up to 269 points, for ε = 0.1 up to 7,667. The first bound in part (b) of the lemma has no meaning for kβ > d, and for some numbers it is even negative; the true chance is 0 there, and the theorem is not affected. The guaranteed success of 1/n is very cautious: for 10,000 points and ε = 0.1 it is 97 per cent. The k itself is a fifth larger than this method needs for ε = 0.1, and half as large again for ε = 0.5. For points with much in common, for instance on a line, far fewer numbers are enough. In an experiment with 300 points and k = 274 all pairs were good in 99.4 per cent of the tries. Open for us: whether another map could do with fewer numbers."

The slips: on page 61 "is not distorted" must be "is distorted". From [12] on the numbers in the text are two higher than in the list. The map of Indyk and Motwani needs the factor 1/√k, with 1/√d the stretch is missing.

**Check.** Mark each sentence with P for proved, M for measured, S for only said. Of the last sentence of the report one must be able to say who answers it. The next section does ✓.

**Answer:** Proved: the theorem. False as printed: the first bound for kβ > d. Measured: 99.4 per cent. Open: whether fewer are enough.

</details>

## What became of the paper

The theorem was born as a tool. In 1984 Johnson and Lindenstrauss wanted to know how well a function on a few points can be extended to a whole space. For this they needed, as they write, "a simply stated elementary geometric lemma". The article is about the functions. What is read today is the lemma.

Long before the radio of this page somebody else had the coins. In 1996 Noga Alon, Yossi Matias and Mario Szegedy asked how one can tell how unevenly the numbers in an endless stream of data are distributed, without keeping a count for each of them. Their answer is the tossed sum, and their proof is Problem 2 and Problem 3 of this page, almost sign for sign. The count-min sketch of [lesson 14.9](/math/probability-and-statistics/tail-bounds/) comes from the same family.

Achlioptas showed in 2001 that the coins are as good as the bells in this theorem too. And one may even leave out two thirds of the entries. His recipe for a database reads almost like Ingrid's: "throw away 2/3 of all attributes at random; partition the remaining attributes randomly into two equal parts", add up both parts, and take the difference.

That leaves the open question of the report. Is there a cleverer map, with fewer numbers? Dasgupta and Gupta quote a result of Alon: hardly, except for a factor log(1/ε). In 2017 Kasper Green Larsen and Jelani Nelson closed this gap too. For nearly the whole range of ε there are sets of n points for which *no* map whatever, however artfully chosen, gets by with fewer numbers than a fixed multiple of ln n/ε². *Ten senseless numbers from a telephone directory are, up to a constant factor, the best that is possible.*

## What to take from this page

- **A square of a sum with random signs is right on average.** Mixed products cancel, squares do not.
- **The scatter depends on the number of questions, not on the size of what is asked.**
- **Put numbers into a theorem before you read its proof.** Then you see whether it says anything at all.
- **Compare with the simplest thing.** n points always fit into n − 1 dimensions, without any theorem.
- **"At most the sum" needs no independence.** "About the product" does.
- **Markov for an exponential, then the best t.** This is the standard way to a bound that falls exponentially.
- **Ask of every condition whether it can be empty.** There the printed lemma breaks, and not in the calculation.
- **A guarantee is not a forecast.** 1/n was guaranteed, and 97 per cent happened.
- **In front of an exponential factors are cheap, in the exponent they are dear.** This is why a short proof may waste so much.
- **What the pairs share decides how much is needed.** The theorem has to be ready for the worst set, and yours is seldom the worst.

## Read the original

Six pages, and you have now worked through each line of the two proofs. Read them once more without stopping. You will notice that the paper is shorter than your notes, and that nothing essential is missing in it. That is what good papers are like.

Something is left for you alone. Achlioptas' second table has the entries √3, 0 and −√3, with the chances 1/6, 2/3 and 1/6. Show that the mean of a squared entry is 1 and that of its fourth power 3. What follows for the scatter of a tossed sum with such entries? Compare it with that of the coins and that of the bell. *You need no hint and no solution for this. Problem 3 has shown you the way, and the smallest case will tell you whether you are right.*

## In code

Optional. Nothing later depends on it.

The program does two things. First it lets Solveig and Magnus talk, with a thousand days and with the coins of the computer in place of the directory. Then it throws 20,000 random arrows in 100 dimensions and compares the lemma with what really happens.

```python
"""Tossed sums, and the lemma of Dasgupta and Gupta (2003) with dice."""
import math
import random


def tossed(list_a, list_b, rounds, coin):
    """Both add up their lists with the same signs, again and again."""
    total = 0
    for _ in range(rounds):
        signs = [coin.choice((-1, 1)) for _ in list_a]
        sum_a = sum(s * x for s, x in zip(signs, list_a))
        sum_b = sum(s * x for s, x in zip(signs, list_b))
        total += (sum_a - sum_b) ** 2
    return total / rounds


def share(k, d, coin):
    """L: what a random arrow has in its first k of d coordinates."""
    squares = [coin.gauss(0, 1) ** 2 for _ in range(d)]
    return sum(squares[:k]) / sum(squares)


def lids(beta, k, d):
    """The two bounds of Lemma 2.2, for k * beta < d."""
    inner = 1 + (1 - beta) * k / (d - k)
    first = beta ** (k / 2) * inner ** ((d - k) / 2)
    return first, math.exp(k / 2 * (1 - beta + math.log(beta)))


if __name__ == "__main__":
    coin = random.Random(80)
    days = range(1000)
    season = [math.sin(2 * math.pi * day / 365) for day in days]
    harsh = [round(11 + 14 * s + coin.gauss(0, 3)) for s in season]
    mild = [round(11 + 4 * s + coin.gauss(0, 3)) for s in season]
    true = sum((x - y) ** 2 for x, y in zip(harsh, mild))
    print("A thousand days. True distance:", round(math.sqrt(true), 1))
    for rounds in (1, 10, 100, 1000):
        guess = math.sqrt(tossed(harsh, mild, rounds, coin))
        print(f"after round {rounds:4d}: {guess:6.1f}")

    k, d, throws = 20, 100, 20000
    seen = [share(k, d, coin) for _ in range(throws)]
    print("Lemma 2.2 with k = 20, d = 100:")
    print(" beta   counted   first bound   second bound")
    for beta in (0.5, 0.7, 1.3, 1.5, 2.0):
        edge = beta * k / d
        hits = sum(x <= edge if beta < 1 else x >= edge for x in seen)
        first, second = lids(beta, k, d)
        counted = hits / throws
        print(f"{beta:5.1f} {counted:9.4f} {first:13.4f} {second:14.4f}")
```

It prints:

```text
A thousand days. True distance: 262.0
after round    1:   65.0
after round   10:  246.5
after round  100:  256.0
after round 1000:  262.4
Lemma 2.2 with k = 20, d = 100:
 beta   counted   first bound   second bound
  0.5    0.0215        0.1086         0.1449
  0.7    0.1387        0.5097         0.5674
  1.3    0.1477        0.6097         0.6864
  1.5    0.0472        0.2762         0.3885
  2.0    0.0010        0.0103         0.0465
```

The counted chances stay below both bounds, and they are about four to ten times smaller than the first one. Near β = 1 the two bounds are close to each other. At β = 2 they are not: there the second is more than four times the first. The step $$1 + x \le e^x$$ of Problem 17 is cheap only while x is small, and here x = (1 − β)k/(d − k) is −¼.

**Your turn.** Repeat the comparison at the end of Problem 21 on a small scale. Take 40 lists, once with a single 1 in different places, once on a straight line. Throw a map with k numbers and look whether *all* pairs stay within ε = 0.5. For which k does it succeed about half the time?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def all_good(points, k, coin, eps=0.5):
    """Throw one map; are all squared distances within the share eps?"""
    rows = [[coin.gauss(0, 1) for _ in points[0]] for _ in range(k)]
    short = [[sum(a * x for a, x in zip(row, p) if x) for row in rows]
             for p in points]
    for i, p in enumerate(points):
        for j in range(i):
            before = math.dist(p, points[j]) ** 2
            after = math.dist(short[i], short[j]) ** 2 / k
            if not (1 - eps) * before <= after <= (1 + eps) * before:
                return False
    return True


corners = [[float(i == j) for j in range(40)] for i in range(40)]
line = [[float(i + 1)] for i in range(40)]
coin = random.Random(40)
print("40 lists. Share of the maps with all pairs good:")
for name, points, throws, sizes in (
        ("corners", corners, 100, (50, 80, 95, 110, 160)),
        ("line", line, 500, (1, 4, 10, 40))):
    for k in sizes:
        good = sum(all_good(points, k, coin) for _ in range(throws))
        print(f"{name:8s} k = {k:3d}: {good / throws:.2f}")
```

It prints, below the lines from above:

```text
40 lists. Share of the maps with all pairs good:
corners  k =  50: 0.00
corners  k =  80: 0.29
corners  k =  95: 0.52
corners  k = 110: 0.72
corners  k = 160: 0.98
line     k =   1: 0.25
line     k =   4: 0.53
line     k =  10: 0.78
line     k =  40: 0.98
```

On the line there is only one question, on the corners there are 780. That is the whole difference.

</details>
