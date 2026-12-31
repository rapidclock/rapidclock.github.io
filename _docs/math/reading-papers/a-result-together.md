---
title: "A Result Reproduced Together: Sutton 1988"
description: "A button wanders over seven squares, moved by a coin. Two friends keep books about its chances. One waits for the end of each game, the other corrects a guess with the next guess, and that sounds foolish. In 1988 Richard Sutton claims that the second book learns faster, and he shows it with an experiment that fits on a kitchen table. You repeat the whole experiment: the rule, the proof that both books are two ends of one dial, the three pictures. You find that one picture in the print is the wrong one, you work out by hand how fast each book must learn, and then your numbers do not agree with the printed ones. So you find out what must have happened."
kind: practice
level: Beginner
time: 12 h
math: true
prereqs:
  - /math/reading-papers/a-derivation-together/
  - /math/reading-papers/testing-a-claim/
  - /math/linear-algebra/eigenvalues-and-eigenvectors/
  - /math/probability-and-statistics/expectation/
  - /math/probability-and-statistics/confidence-intervals-and-error-bars/
next:
  - /math/reading-papers/first-reproduction-alone/
---

It has been raining on the tent for three days. Kaija draws seven squares on the back of a cereal box and writes the letters A to G into them. Bosse cuts a button from an old raincoat and puts it on D, in the middle. Heads, one square to the right. Tails, one square to the left. If the button reaches G, Bosse does the dishes. If it reaches A, Kaija does.

After an hour they no longer care about the dishes. They have a better question. *The button is on E. What is the chance that it will leave on the right?* And on C? And on F? Each of them opens a notebook, writes the five letters B to F, puts 0.5 next to each, and wants to improve these numbers from game to game.

Bosse says: "I wait until the game is over. Then I know what really happened. If it ended in G, I move the number of every square that was visited a little towards 1. If it ended in A, a little towards 0."

Kaija does not wait. "When the button goes from E to F, then E was about as good as F. So I move my number for E a little towards my number for F."

"But your number for F is only a guess! You correct a guess with a guess."

"Yes," says Kaija.

They watch the same games. *Whose book is closer to the truth after ten of them?* And is there an answer that does not depend on luck?

{% include figure.html name="sd-strip" caption="The strip with the button. The game ends in A or in G. Below it the notebook of both friends before the first game." %}

## The papers

- Richard S. Sutton, "Learning to Predict by the Methods of Temporal Differences", *Machine Learning*, volume 3, 1988, pages 9 to 44. This is the paper that we rebuild. Its main experiment is exactly the game in the tent.
- "Erratum", in the same volume, page 377. One page. We open it only when we need it, in Problem 13.

## How to work on this page

In [lesson 20.5](/math/reading-papers/a-derivation-together/) you rebuilt a derivation. This time you rebuild a *result*: three pictures that came out of a computer. That needs other habits, because a picture can be wrong although every formula on the page is right, and nobody can see it by reading.

1. **Do the step, then open the solution.** As before.
2. **Before you look at a result, write down what you expect.** One number and one reason. A reproduction without an expectation finds only what it wants to find.
3. **Keep a list of everything that the paper does not say** and that you had to decide yourself. In Problem 17 you compare it with ours.
4. **If your number differs from the printed one, do not change anything yet.** First ask how large the difference is, measured in errors of chance. Then ask what could cause it.

The notebook has the four columns of the stage index: *claimed, assumed, checked, open.*

You need no computer. The pictures of the paper need many thousand games, and we have played them for you. Every number that decides something, you work out by hand. If you want to play the games yourself, the program is at the end, and a coin and a button do it too: ten games take about 90 throws.

Take four sittings: Parts 1 and 2, Parts 3 and 4, Part 5, Parts 6 and 7.

## The question

A forecast usually does not come once. The weather service says something about Saturday on Monday, on Tuesday, on Wednesday. A doctor's opinion changes with every new finding. A chess player thinks something about the end of the game at every move. *How does one learn to forecast better, if there is a whole row of forecasts for one ending?*

The usual way is Bosse's: wait for the ending, compare every forecast with it. The paper calls it **supervised learning**, because the ending is the teacher. The other way is Kaija's. The paper says about it:

> Whereas conventional prediction-learning methods assign credit by means of the difference between predicted and actual outcomes, the new methods assign credit by means of the difference between *temporally successive predictions*.

This is a **temporal difference**, in short TD: the difference between a forecast and the next one. If Monday's forecast for Saturday is 50 per cent rain and Tuesday's is 75 per cent, then Kaija moves the number for "days like Monday" up on Tuesday already. Bosse waits for Saturday.

## Part 1: The first round

**1.** Here are three sentences from the abstract, on the first page:

> Here we prove their convergence and optimality for special cases and relate them to supervised-learning methods. For most real-world prediction problems, temporal-difference methods require less memory and less peak computation than conventional methods *and* they produce more accurate predictions. We argue that most problems to which supervised learning is currently applied are really prediction problems of the sort to which temporal-difference methods can be applied to advantage.

(The second sentence holds two claims, so we count four.) And this is what stands in the paper: Theorem 1, that one TD method makes exactly the same corrections as the usual one. Theorem 2, that Kaija's method finds the right numbers on average if it sees more and more games. Theorem 3, that Kaija's method, if it reads the same few games again and again, ends at a forecast that is the best in a certain sense. Figures 3 to 5, the experiment with the strip. And a long part with ideas for other cases.

- (a) Give each of the four claims one of the marks of [lesson 20.1](/math/reading-papers/anatomy-of-a-paper/): P for proved, M for measured, S for only said. Say on which part of the paper it would have to rest.
- (b) Which claim goes furthest beyond what the paper can show?
- (c) At the very end of the paper stands: "Empirically, TD methods appear to learn faster than supervised-learning methods". Compare this with the abstract. What do you do with such a pair?
- (d) What is *the* result that is worth rebuilding here?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) "Prove their convergence and optimality for special cases": **P**, on Theorems 2 and 3. "Less memory and less peak computation": **P** for the counting, since one can count what each method must store, but "for most real-world problems" is **S**. "More accurate predictions": **M**, on Figures 3 to 5. "Most problems … to advantage": **S**. The author says so himself: "We argue".

(b) **"For most real-world prediction problems … they produce more accurate predictions."** The paper has one strip with seven squares and one coin. From there to most problems of the world is a long way. Theorem 3 helps a little, because it holds for many strips and not only for one, but it speaks about reading the same games again and again.

(c) The end is much more careful. "Empirically" says: in the experiment. "Appear" says: we have seen it, not proved it. *An abstract is written to be read by everybody, and the conclusion by those who have read the paper.* If the two differ, take the careful one as the claim. That is the one which the paper can answer for.

(d) The learning speed, so **Figures 3 to 5**. The theorems can be checked by reading. The figures cannot. And the main claim, "learn faster", rests on them alone.

**Check.** Take the figures away. Then the paper still has three theorems, but none of them says that Kaija is closer to the truth after ten games. The paper admits it in the text of section 4.2: "this has not been proved for any general case" ✓.

**Answer:** (a) P, P with S, M, S. (b) "More accurate" for most real problems. (c) The conclusion is more careful, and it counts. (d) Figures 3 to 5.

</details>

**2.** Now the letters. The paper describes a game as a row $$x_1, x_2, \dots, x_m, z$$. "Each $$x_t$$ is a vector of observations available at time t in the sequence, and z is the outcome of the sequence." The forecasts are $$P_1, \dots, P_m$$, "each of which is an estimate of z". They depend on "a vector of modifiable parameters or weights, w", in the linear case like this:

$$P_t = w^T x_t = \sum_i w(i)\,x_t(i)$$

And after a game the weights are changed. This is equation (1), and below it the usual rule, equation (2):

$$w \leftarrow w + \sum_{t=1}^m \Delta w_t$$

$$\Delta w_t = \alpha\,(z - P_t)\,\nabla_w P_t$$

For the strip the paper says: "The vectors $$\{x_i\}$$ were the unit basis vectors of length 5, that is, four of their components were 0 and the fifth was 1 (e.g., $$x_D = (0, 0, 1, 0, 0)^T$$)", and z = 1 for the right end, z = 0 for the left.

- (a) Make the dictionary for the tent: what are $$x_t$$, w, $$P_t$$, z, m and α there? What does m count in the game D C D E F G?
- (b) What is $$\nabla_w P_t$$ for the strip? (Lesson 13.10 has the rule.)
- (c) Show that (1) and (2) are exactly Bosse's rule. By how much does a number move if its square was visited three times in one game?
- (d) Which line of the text is the key line for you, the one after which everything is clear?

<details class="check" markdown="1">
<summary>Solution</summary>

(a)

| Sign | In the tent | Kind |
| --- | --- | --- |
| $$x_t$$ | where the button is | list of five |
| w | the page in the notebook | list of five |
| $$P_t$$ | the number of this square | number |
| z | how it ended | 0 or 1 |
| m | squares visited, G not counted | number |
| α | "a little" | number |

In D C D E F G the button stands on five squares before the end, so **m = 5**. That is also the number of throws.

(b) $$P_t = w^T x_t$$ is linear in w, so the gradient is $$x_t$$ itself: **1 at the place of the present square and 0 elsewhere**. The gradient says which numbers one can turn to change this forecast. Here it is only one.

(c) $$\Delta w_t = \alpha(z - P_t)\,x_t$$ changes only the number of the square on which the button stands at time t, and by α times "ending minus number". Added over the game: each visited square moves towards z, once for each visit. During the game the notebook is not touched, so $$P_t$$ stays the same. **After three visits the number moves by 3α(z − number).** Remember this. It will make trouble in Part 5.

(d) For us it is: "the prediction $$P_t = w^T x_t$$ was simply the value of the i-th component of w". It stands on page 19, six pages after the definition. *All the vectors are only a way to say "look at the line of this square".* The paper writes it so generally because the same rule should also work when the squares are not known and only signs of them are seen.

**Check.** Dimensions: z and $$P_t$$ are chances, α is a number without unit, and $$x_t$$ is a list of zeros and a one. So $$\Delta w_t$$ is a list of five chances, as w ✓.

**Answer:** (a) The table; m = 5. (b) $$x_t$$. (c) Each visit adds α(z − number); three visits 3α(z − number). (d) $$P_t$$ is just the number in the notebook at the present square.

</details>

*Write in the notebook:* "claimed: learns faster. Rests on Figures 3 to 5 only. Notebook = w."

**3.** Before one can say who is closer to the truth, one needs the truth. The paper gives it without a calculation: "These are ⅙, ⅓, ½, ⅔ and ⅚ for states B, C, D, E and F, respectively."

- (a) Why must the true numbers $$p_B, \dots, p_F$$ satisfy $$p_i = \tfrac12 p_{i-1} + \tfrac12 p_{i+1}$$, with $$p_A = 0$$ and $$p_G = 1$$? Which shape does a row have in which each number is the mean of its neighbours?
- (b) Section 4.1 has the general way: $$p = (I - Q)^{-1}h$$. Q holds the chances to go from one inner square to another, and h the chances to go straight to G. Write Q and h down, and check the result without calculating an inverse.
- (c) Let $$d_i$$ be the mean number of visits to square i in one game. Every game begins in D. Show that $$d_i$$ is half of the visits to the inner neighbours, plus 1 for D. Find all five. How many throws does a game last on average?
- (d) "As a measure of the performance … we used the root mean squared (RMS) error." Before the first game all numbers are 0.5. How large is this error then? The printed Figure 4 shows a first point at about 0.235, where α = 0, so where nothing is ever changed. What have you learned from this one point?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From square i the coin sends the button with chance ½ to each neighbour, and from there the chance is that of the neighbour. The coin does not remember. (Law of total probability, lesson 14.2.) A row in which each number is the mean of its neighbours has equal steps, so it is a **straight line**. From 0 to 1 in six equal steps: ⅙, 2/6, 3/6, 4/6, ⅚ ✓.

(b)

$$Q = \begin{pmatrix} 0 & \tfrac12 & 0 & 0 & 0 \\ \tfrac12 & 0 & \tfrac12 & 0 & 0 \\ 0 & \tfrac12 & 0 & \tfrac12 & 0 \\ 0 & 0 & \tfrac12 & 0 & \tfrac12 \\ 0 & 0 & 0 & \tfrac12 & 0 \end{pmatrix}, \quad h = \begin{pmatrix} 0 \\ 0 \\ 0 \\ 0 \\ \tfrac12 \end{pmatrix}$$

$$p = (I - Q)^{-1}h$$ means the same as $$p = h + Qp$$. Put the straight line in. The first line: 0 + ½ · 2/6 = ⅙ ✓. The third: ½ · (2/6 + 4/6) = ½ ✓. The last: ½ + ½ · 4/6 = ⅚ ✓. *Nobody who only wants to check a solution needs the inverse.*

(c) Every visit to a square is either the start or comes from a neighbour, and a neighbour sends half of its visits here. So

$$\begin{aligned} & d_B = \tfrac12 d_C, \quad d_C = \tfrac12(d_B + d_D) \\[4pt] & d_D = 1 + \tfrac12(d_C + d_E) \end{aligned}$$

and the mirror image on the right. From the first two $$d_C = 2d_B$$ and $$d_D = 3d_B$$. Then $$3d_B = 1 + 2d_B$$, so $$d_B = 1$$. **The visits are 1, 2, 3, 2, 1.** Together **9 throws** on average.

(d) The distances from 0.5 are ⅓, ⅙, 0, ⅙, ⅓. So

$$\sqrt{\frac{\tfrac19 + \tfrac1{36} + 0 + \tfrac1{36} + \tfrac19}5} = \sqrt{\frac1{18}} = 0.236$$

The printed point agrees. *This tells us exactly how the error was formed:* the squares are divided by 5, every square of the strip counts the same, and the root is taken. Without the division it would be 0.53, and the mean distance without squares would be 0.20. The words "root mean squared" could have been read in several ways. The first point of a figure, where nothing has happened yet, decides it. **Always look for the point of a figure that you can calculate without any theory.**

**Check.** The mean number of throws in another way: with i the place from 1 to 5, the known answer is i(6 − i), for D 3 · 3 = 9 ✓.

**Answer:** (a) A straight line. (b) p = h + Qp holds in every row. (c) 1, 2, 3, 2, 1; 9 throws. (d) 0.236; the error is the root of the mean over the five squares.

</details>

## Part 2: Two books, one dial

Now comes Theorem 1. It says that Bosse, who waits, and a certain friend who does not wait write exactly the same numbers. First Bosse.

**4.** The first two games in the tent were D C D E F G and D E F E D C B A. All numbers stand at 0.5, and "a little" is α = 0.1.

- (a) Bosse's book after the first game?
- (b) The same book after the second game? (Take the new numbers as the start.)
- (c) Bosse gets impatient and corrects the number at once for every visit: after the first game the visits are gone through one after another, and the second visit to D already uses the new number. What comes out for D after the first game? How large is the difference, in terms of α?
- (d) Which of the two does the paper want? Find the words in Problem 2.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) z = 1. Each visit moves the number by 0.1 · (1 − 0.5) = 0.05. D was visited twice, C, E and F once, B not at all: **B 0.5, C 0.55, D 0.6, E 0.55, F 0.55.**

(b) z = 0. Now each visit takes away one tenth of the number. D and E were visited twice, C, B and F once: D 0.6 · 0.8 = 0.48, E 0.55 · 0.8 = 0.44, F and C 0.55 · 0.9 = 0.495, B 0.5 · 0.9 = 0.45. So **B 0.45, C 0.495, D 0.48, E 0.44, F 0.495.** Look at this book. Two games, and it says that E is worse than B. Bosse needs patience.

(c) First visit: 0.5 + 0.1 · 0.5 = 0.55. Second visit: 0.55 + 0.1 · 0.45 = **0.595**. Against 0.6 this is a difference of 0.005 = α² · 0.5. In general: with n visits, all at once gives the distance to z the factor 1 − nα, and one after another the factor $$(1 - \alpha)^n$$. These agree up to terms with α². For a small α nobody notices, but for a large α it is a different method. *Keep this in your list: it is a choice that must be read out of the paper.*

(d) All at once. Equation (1) adds all $$\Delta w_t$$ and then changes w. The text says "For the moment we assume that w is updated only once for each complete observation-outcome sequence and thus does not change during a sequence."

**Check.** Bosse's numbers always stay between 0 and 1 as long as nα ≤ 1, because then the new number lies between the old one and z ✓. And if nα > 1? Part 5.

**Answer:** (a) 0.5, 0.55, 0.6, 0.55, 0.55. (b) 0.45, 0.495, 0.48, 0.44, 0.495. (c) 0.595 instead of 0.6, a difference of α²/2. (d) All at once.

</details>

**5.** *The heart of the paper is half a page of sums.* The author writes the error of Bosse's forecast as a sum of small changes:

$$z - P_t = \sum_{k=t}^m (P_{k+1} - P_k)$$

"where $$P_{m+1} \overset{\text{def}}{=} z$$". From this he gets, in three lines, a new rule that is to be used with (1). It is equation (3):

$$\Delta w_t = \alpha\,(P_{t+1} - P_t)\sum_{k=1}^t \nabla_w P_k$$

- (a) Why is the first line true? Write it out for t = 2, m = 4.
- (b) Put it into the sum of (2) over the whole game. You get a double sum over t and k. Draw a square grid with t to the right and k upwards for m = 4 and mark the pairs that occur.
- (c) Read the same marks the other way: first fix k, and ask which t belong to it. Write the double sum in the new order.
- (d) In the last line the paper exchanges the names of t and k. Why may one do that? And say equation (3) in the words of the tent.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$(P_3 - P_2) + (P_4 - P_3) + (z - P_4)$$. Everything in the middle appears once with plus and once with minus, and $$z - P_2$$ remains. It is a telescoping sum (lesson 5.3). *The way from my forecast to the truth is the sum of all changes of opinion on the way.*

(b) The sum is

$$\alpha\sum_{t=1}^m \sum_{k=t}^m (P_{k+1} - P_k)\,\nabla_w P_t$$

All pairs with t ≤ k occur. That is the triangle on and above the diagonal.

{% include figure.html name="sd-triangle" caption="The marks for m = 4. Left: Bosse goes through the visits and collects all later changes for each one. Right: for each change one collects all earlier visits. The marks are the same." %}

(c) For a fixed k, t runs from 1 to k:

$$\alpha\sum_{k=1}^m \sum_{t=1}^k (P_{k+1} - P_k)\,\nabla_w P_t$$

And the bracket does not depend on t, so it may stand in front of the inner sum:

$$\alpha\sum_{k=1}^m (P_{k+1} - P_k)\sum_{t=1}^k \nabla_w P_t$$

This is the same exchange as for double integrals over a triangle (lesson 13.11).

(d) t and k are only names for a place in the row, as x under an integral. Nothing outside the sum knows them. After the exchange of the names the term for t is equation (3).

In the tent: **"At each throw, look at how much the forecast changes from this square to the next, and move the numbers of *all squares that were visited so far* by α times this change, once for each visit."** The last change is the one from the last square to the ending itself.

So a rule that looks only at neighbouring forecasts does the same as Bosse's rule. This holds for every game, every w and every dependence of P on w, as long as w stands still during the game.

**Check.** Count the marks for m = 4: by columns 4 + 3 + 2 + 1 = 10, by rows 1 + 2 + 3 + 4 = 10 ✓.

**Answer:** (a) Telescoping. (b) All pairs t ≤ k. (c) First over k, then t from 1 to k. (d) Names of a running index are free; every change of forecast is passed on to all visits so far.

</details>

**6.** Try it. The book says B 0.2, C 0.3, D 0.5, E 0.6, F 0.8, the game is D C D E F G, and α = 0.1.

- (a) Bosse's changes by rule (2)?
- (b) Now rule (3), throw by throw. Keep a second list with the number of visits so far. Add up.
- (c) The paper says: "all observations and predictions made during a sequence must be remembered until its end … In other words, (2) cannot be computed incrementally." And: "under many circumstances (3) will require only 1/Mth of the memory and speed required by (2)", where M is the greatest length of a game. What must Bosse remember in the tent? Really the whole game?
- (d) Show that it works for every linear P: Bosse gets along with two running lists of the length of w. Then read footnote 3 of the paper: "Strictly speaking, there are other incremental procedures for implementing the combination of (1) and (2), but only the TD rule (3) is appropriate for updating w on a per-observation basis." What is left of the claim?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) C: 0.1 · (1 − 0.3) = **0.07**. D, twice: 0.2 · 0.5 = **0.10**. E: 0.1 · 0.4 = **0.04**. F: 0.1 · 0.2 = **0.02**. B: **0**.

(b) The changes of the forecast on the way are

| Throw | Change | Visited so far |
| --- | --- | --- |
| D to C | −0.2 | D |
| C to D | +0.2 | D, C |
| D to E | +0.1 | D twice, C |
| E to F | +0.2 | D twice, C, E |
| F to G | +0.2 | D twice, C, E, F |

D gets −0.2 + 0.2 + 2 · (0.1 + 0.2 + 0.2) = 1.0, times α is 0.10 ✓. C gets 0.2 + 0.1 + 0.2 + 0.2 = 0.7, so 0.07 ✓. E gets 0.4, so 0.04 ✓. F gets 0.2, so 0.02 ✓. **The same, to the last digit.** On the way the numbers were different, for instance D had to go down first.

(c) No. During the game the book stands still. So Bosse needs only **the number of visits to each square**, five small numbers, and at the end each is multiplied by α(z − number). A game with 40 throws needs no more than one with 5.

(d)

$$\sum_t (z - P_t)\,x_t = z\sum_t x_t - \sum_t P_t\,x_t$$

Both sums can grow during the game: one list for $$\sum x_t$$, one for $$\sum P_t x_t$$. At the end comes z. So "(2) cannot be computed incrementally" is **not true as it stands**, and the footnote takes it back. What is left: only with (3) can the change for each throw be entered *at once*, before the ending is known. And that is worth something in a game that lasts for months, or in one that never ends.

*A footnote with "Strictly speaking" is a place where the author knows that the text above says too much.* Read such footnotes twice.

**Check.** The sum of all changes in (b) is −0.2 + 0.2 + 0.1 + 0.2 + 0.2 = 0.5 = 1 − 0.5, the way from the first forecast to the ending ✓.

**Answer:** (a) 0, 0.07, 0.10, 0.04, 0.02. (b) The same. (c) Only the five visit counts. (d) Two running sums are enough; what remains is that (3) can correct during the game.

</details>

*Write in the notebook:* "checked: Theorem 1. The saving of memory holds against storing everything, not against clever counting (footnote 3)."

## Part 3: The dial

In rule (3) every change of the forecast is passed on to all squares visited so far, and to all in the same way. The paper now turns a dial: squares visited long ago get less. This is equation (4), with a number λ between 0 and 1:

$$\Delta w_t = \alpha\,(P_{t+1} - P_t)\sum_{k=1}^t \lambda^{t-k}\,\nabla_w P_k$$

The family is called TD(λ). Think of footprints in wet sand. Where the button stands, it leaves a fresh print of depth 1, and with each throw all prints fade by the factor λ. A change of the forecast moves each number by as much as its print is deep.

**7.** Take again the book B 0.2, C 0.3, D 0.5, E 0.6, F 0.8, the game D C D E F G and α = 0.1.

- (a) Let $$e_t$$ be the sum in (4), the list of the footprints after the t-th square. Show $$e_{t+1} = \nabla_w P_{t+1} + \lambda e_t$$. Why is this worth a line of its own?
- (b) Write down the footprints for λ = 0.5 after each square of the game.
- (c) What does the whole game change for λ = 0.5, and what for λ = 0? One of the numbers *falls* for λ = 0, although the game was won. Is that a mistake?
- (d) What is $$\lambda^{t-k}$$ for λ = 0 and k = t? Which λ is Bosse, and which is Kaija?
- (e) The paper has the example D, E, F, then the ending 1, with all numbers at 0.5. "TD(0) will change only F's prediction, whereas the other procedures will also change E's and D's to decreasing extents." Check this with the footprints.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) In $$e_{t+1}$$ the last term, k = t + 1, has the factor $$\lambda^0 = 1$$ and is $$\nabla_w P_{t+1}$$. All others have one more factor λ than in $$e_t$$. So the list can be carried along: **fade everything, then add the new print**. Nothing has to be looked up. (Today this list is called an **eligibility trace**.) The paper names this as the reason for just this kind of weighting. Weights such as 1/(t − k + 1) would also make old squares count less, but then one would have to keep the whole game.

(b)

| Square | D | C | E | F |
| --- | --- | --- | --- | --- |
| D | 1 | 0 | 0 | 0 |
| C | 0.5 | 1 | 0 | 0 |
| D | 1.25 | 0.5 | 0 | 0 |
| E | 0.625 | 0.25 | 1 | 0 |
| F | 0.3125 | 0.125 | 0.5 | 1 |

B was never visited and stays at 0.

{% include figure.html name="sd-prints" caption="The footprints at the end of the game, just before the button falls to G. The last change of the forecast moves each number by as much as its print is deep." %}

(c) The changes of the forecast are −0.2, 0.2, 0.1, 0.2, 0.2. Multiply each with the line of the table and add down the columns. For D: −0.2 + 0.1 + 0.125 + 0.125 + 0.0625 = 0.2125. With α the whole list is **D +0.021, C +0.033, E +0.030, F +0.020**.

For λ = 0 only the fresh print counts. D: −0.2 (when the button went to C) + 0.1 (when it went to E) = −0.1, C: +0.2, E: +0.2, F: +0.2. With α: **D −0.01, C +0.02, E +0.02, F +0.02.**

No mistake. Kaija has seen that the button went from D once to a square with the number 0.3, and once to one with 0.6. The mean is 0.45, less than 0.5. *That the game was won later is news about F, not about D.* It will reach D, but on the way over E.

(d) It must be 1: the fresh print has the depth 1 for every λ. So here $$0^0 = 1$$, as always in such sums. **λ = 1 is Bosse, λ = 0 is Kaija.**

(e) As long as the button goes over D, E and F, all numbers are 0.5, and no forecast changes. Only the last step has a change, 0.5. The prints are then F 1, E λ, D λ². So F changes by 0.5α, E by 0.5αλ, D by 0.5αλ². For λ = 0 **only F** ✓.

**Check.** For λ = 1 the footprints are the numbers of visits, and (b) of Problem 6 comes out: the last line would be D 2, C 1, E 1, F 1 ✓.

**Answer:** (a) Fade, then add. (b) The table. (c) λ = 0.5: D 0.021, C 0.033, E 0.030, F 0.020; λ = 0: D −0.01, C, E, F 0.02; no mistake. (d) 1; Bosse λ = 1, Kaija λ = 0. (e) F, E, D change by 0.5α times 1, λ, λ².

</details>

**8.** *Why should it be good to correct a guess with a guess?* The paper has an example for this, Figure 1. In a board game there is a position that you know well: "bad". From it you have lost in 90 per cent of the games and won in 10. Today you reach a position that you have never seen: "novel". From there the game goes to "bad", and then, against all expectation, you win.

- (a) What does Bosse write for "novel" after this one game, if the number is simply set to what was seen? What does Kaija write? Who is closer to the truth, if "novel" always leads to "bad" and the game does not remember how it got there? And if you had lost?
- (b) How large is the usual error of Bosse's number after n games through "novel"? How many games are needed for an error of 0.03? What does Kaija's error depend on?
- (c) The author himself shows where his method fails: "Suppose the bad state is usually followed by defeats except when it is preceded by the novel state, in which case it always leads to a victory." Let one of ten visits to "bad" come from "novel", and let all others be lost. What stands in the two books in the end?
- (d) Which condition was broken in (c)? How can Kaija repair the notebook without giving up the rule?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Bosse: **1**. Kaija: **0.1**. Whatever the game does after "bad", it does with the chances of "bad". So 0.1 is the truth for "novel" too. Kaija is right, and Bosse is wrong by 0.9. If the game had been lost, Bosse would write 0 and be wrong by 0.1. *Bosse's number is right on average, but on the way it jumps between 0 and 1. The ending contains all the luck that comes after "bad", and this luck has nothing to do with "novel".*

(b) Bosse's number is a share from n throws with the chance 0.1. Its scatter is $$\sqrt{0.1 \cdot 0.9/n} = 0.3/\sqrt n$$ (lesson 14.5). For 0.03 this needs **n = 100**. Kaija's error is that of the number for "bad", and "bad" has been visited in many other games. After N visits it is $$0.3/\sqrt N$$. *The new square profits from the experience of the old one.* This is the whole secret of the method.

(c) In the long run "bad" gets the share of its wins: one in ten, so 0.1. Kaija writes for "novel" what stands at "bad": **0.1**. Bosse writes **1**, and that is right. Kaija never finds out, not after a million games.

(d) The condition is: *what happens next depends only on where one is, not on how one got there.* The paper calls such a game a Markov process, and Theorems 2 and 3 are proved only for these. (You met Markov chains in lesson 12.12.) The repair: "bad" is not *one* square. Split it into **"bad, coming from novel" and "bad, otherwise"**. Then the first gets the number 1, and "novel" learns it from there. *If the past matters, write it into the present.*

**Check.** In (c) let x be the share of the visits that come from "novel". Then "bad" gets x · 1 + (1 − x) · 0 = x, with x = 0.1 ✓. Only for x = 1 does Kaija get it right.

**Answer:** (a) 1 and 0.1; Kaija is right; after a loss Bosse is wrong by 0.1. (b) 0.3/√n; 100 games; on how well "bad" is known. (c) Kaija 0.1, Bosse 1. (d) The next step may depend only on the present square; split "bad" in two.

</details>

*Write in the notebook:* "assumed: the coin does not remember. True for the strip. For real problems this is the first question."

## Part 4: The first experiment

Now to the figures. The paper describes the data like this:

> In order to obtain statistically reliable results, 100 training sets, each consisting of 10 sequences, were constructed for use by all learning procedures.

So a **training set** is an evening with ten games, and there are a hundred evenings. In the first experiment each evening is read again and again:

> Each training set was presented repeatedly to each learning procedure until the procedure no longer produced any significant changes in the weight vector. For small α, the weight vector always converged in this way, and always to the same final value, independent of its initial value.

The changes were collected over the whole evening and entered after each reading. *Where do the two books come to rest?* This can be calculated, without repeating anything. We take an evening with only three games:

$$\begin{aligned} & \text{D E F E D C B A} \\[4pt] & \text{D C D E F G} \\[4pt] & \text{D C B C D C B A} \end{aligned}$$

**9.** First Bosse.

- (a) What must hold for the number of a square if one more reading changes nothing? Say it in words.
- (b) Count visits and find the final book.
- (c) How does the distance to the final number change with one reading? With α = 0.05, how large is it for D after ten readings, if it began at ⅙?
- (d) For which α does it not come to rest? What does "for small α" mean for an evening with ten games?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The changes of all visits must cancel: the sum of (z − number) over all visits to this square is 0. So the number is **the share of the visits that were followed by a win**.

(b) A visit is followed by a win only in the second game.

| Square | Visits | Of these won | Bosse |
| --- | --- | --- | --- |
| B | 3 | 0 | 0 |
| C | 5 | 1 | ⅕ |
| D | 6 | 2 | ⅓ |
| E | 3 | 1 | ⅓ |
| F | 2 | 1 | ½ |

(c) With N visits, one reading moves the number by Nα times the distance. So the distance gets the factor **1 − Nα**. For D: 1 − 6 · 0.05 = 0.7, and after ten readings ⅙ · $$0.7^{10}$$ = **0.0047**.

(d) If 1 − Nα is below −1, so if **α > 2/N**, the distance grows with each reading and changes its sign each time. On an evening with ten games D is visited about 30 times, so α must stay below about 2/30 = **0.067**, and on an evening with long games further below. The paper does not name its α. *For the final value this does not matter, as long as it is small enough.* This is why the first experiment is a good one to repeat: the answer does not depend on something that we do not know.

**Check.** The visits together: 3 + 5 + 6 + 3 + 2 = 19, and the games have 7 + 5 + 7 = 19 throws ✓.

**Answer:** (a) The share of visits followed by a win. (b) 0, ⅕, ⅓, ⅓, ½. (c) Factor 1 − Nα; 0.0047. (d) α > 2/N; for ten games below about 0.067.

</details>

**10.** Now Kaija, on the same three games.

- (a) What must hold for Kaija's number of a square at rest?
- (b) Count for each square how often the button went to the right from there and how often to the left.
- (c) Let $$u_0 = p_B - 0$$, $$u_1 = p_C - p_B$$, … , $$u_5 = 1 - p_F$$ be the steps between neighbouring numbers. Show that at each square: (moves to the right) · (step to the right) = (moves to the left) · (step to the left). Find all numbers with it.
- (d) Lay both books next to the truth. Where does Kaija know something that Bosse does not know?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The sum of (next number − own number) over all visits is 0. So the number is **the mean of the numbers to which the button went from there**, with 0 for A and 1 for G.

(b)

| Square | Right | Left |
| --- | --- | --- |
| B | 1 | 2 |
| C | 2 | 3 |
| D | 2 | 4 |
| E | 2 | 1 |
| F | 1 | 1 |

(c) At a square with R moves to the right and L to the left, R · (right neighbour − own) + L · (left neighbour − own) = 0. The first bracket is the step to the right, the second is minus the step to the left. So R · (step right) = L · (step left).

Begin with $$u_0 = 1$$ in an unknown unit. Then $$u_1 = 2$$, $$u_2 = \tfrac32 \cdot 2 = 3$$, $$u_3 = \tfrac42 \cdot 3 = 6$$, $$u_4 = \tfrac12 \cdot 6 = 3$$, $$u_5 = 3$$. Together 18, and that must be 1. So the unit is 1/18:

$$\tfrac1{18}, \;\; \tfrac3{18} = \tfrac16, \;\; \tfrac6{18} = \tfrac13, \;\; \tfrac{12}{18} = \tfrac23, \;\; \tfrac{15}{18} = \tfrac56$$

(d)

{% include figure.html name="sd-books" caption="The books at rest after the three games. The line is the truth. Both friends have seen exactly the same games." %}

For E and F Kaija has hit the truth exactly, and Bosse has ⅓ and ½. Both saw E three times, and two of these visits belonged to the first game, which was lost in the end. But it was not lost at E. The button first had to go back over D, C and B. Kaija knows that: from E it went twice to F and once to D. And what a visit to D is worth is known from all six visits to D, not only from those that came from E. *Bosse asks "how did it end after E?" Kaija asks "where does one go from E, and how good is it there?"*

(To hit ⅔ and ⅚ exactly is luck. But to be closer on most evenings is not. With ten games it happens on about four of five evenings.)

**Check.** D: the mean of the next numbers is (2 · ⅔ + 4 · ⅙)/6 = 2/6 = ⅓ ✓.

**Answer:** (a) The mean of the numbers after it. (b) The table. (c) 1/18, ⅙, ⅓, ⅔, ⅚. (d) At E and F: Kaija uses what is known about the neighbours.

</details>

**11.** The paper stops here and wonders:

> It is well known that, under repeated presentations, the Widrow-Hoff procedure minimizes the RMS error between its predictions and the actual outcomes in the training set (Widrow & Stearns, 1985). How can it be that this optimal method performed worse than all the TD methods for λ < 1?

(The Widrow-Hoff procedure is Bosse.) Settle it with the three games.

- (a) First exam, *the games that were seen*: for each of the 19 visits take the squared distance between number and ending, form the mean, and the root. Calculate it for Bosse's and Kaija's final book.
- (b) Second exam, *the truth*: the RMS error over the five squares, as in Problem 3. Calculate it for both.
- (c) Now let the truth itself, ⅙, ⅓, ½, ⅔, ⅚, take the first exam. What do you get? What does this say about the first exam?
- (d) Answer the question of the paper in one sentence.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Take a square with N visits, a share s of them won, and the number q in the book. The sum of the squares is N · s(1 − s) + N · (q − s)² (lesson 14.5: scatter plus squared distance from the mean). For Bosse q = s, so the second part is 0 everywhere, and nobody can do better.

| Square | N · s(1 − s) | Kaija's extra |
| --- | --- | --- |
| B | 0 | 3 · (1/18)² = 0.009 |
| C | 0.8 | 5 · (1/30)² = 0.006 |
| D | 1.333 | 0 |
| E | 0.667 | 3 · (⅓)² = 0.333 |
| F | 0.5 | 2 · (⅓)² = 0.222 |

Bosse: 3.3/19 = 0.174, root **0.417**. Kaija: 3.870/19 = 0.204, root **0.451**. Bosse wins the first exam.

(b) Bosse's distances from the truth are ⅙, 2/15, ⅙, ⅓, ⅓. The mean of the squares is 0.0591, the root **0.243**. Kaija's are 1/9, ⅙, ⅙, 0, 0, the mean of the squares 0.0136, the root **0.117**. Kaija wins the second exam, by a factor of two.

(c) For q = truth the extra parts are 3 · (⅙)², 5 · (2/15)², 6 · (⅙)², 3 · (⅓)², 2 · (⅓)², together 0.894. So 4.194/19 = 0.221, root **0.470**. *The truth is the worst of the three.* An exam that the truth does not pass best does not measure how close one is to the truth. It measures how well one has learned these three games by heart.

(d) **Bosse's method is the best at describing the games that it has seen, and that is something else than being good at the games to come.** The paper: it "only minimizes error on the training set; it does not necessarily minimize error for future experience." Whoever fits a curve through too few points knows this trap (lesson 14.14).

**Check.** In exam 1 no q can beat Bosse, since N(q − s)² is never negative, and the order 0.417 < 0.451 < 0.470 obeys this ✓.

**Answer:** (a) 0.417 and 0.451. (b) 0.243 and 0.117. (c) 0.470, the worst; the exam rewards learning by heart. (d) Best on the seen games is not best on the coming ones.

</details>

**12.** Theorem 3 says that Kaija's resting place is not just somewhere. It is the exact answer to a question.

- (a) From C the button went twice to the right and three times to the left. Which chance r makes exactly this most likely? (Lesson 14.11: the maximum-likelihood estimate.) And which r for the other squares?
- (b) Now pretend that these counted chances are the true ones, and calculate the chance to end in G from each square. Which equations do you get? Compare with Problem 10.
- (c) The author warns: "The word optimal can be misleading because it suggests a universally agreed upon criterion". In which sense is Kaija's book the best, and in which not?
- (d) "And always to the same final value, independent of its initial value." Look for the evening on which this is false. How often does the button never visit F in a game? In ten games? How many of 100 evenings with ten games have a square that was never visited?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The chance is $$r^2(1 - r)^3$$. Its logarithm has the derivative 2/r − 3/(1 − r), which is 0 at **r = ⅖**, the share. So for all squares: ⅓ for B, ⅖ for C, ⅓ for D, ⅔ for E, ½ for F. The chance of all three games together is a product with one such factor for each square, so each may be maximised by itself.

(b) p = r · (right neighbour) + (1 − r) · (left neighbour), with 0 and 1 at the ends. With r = R/(R + L) this is exactly the condition of Problem 10 (a). **The same equations, so the same numbers.** *Kaija never counts and builds no model of the game, and yet arrives at what someone gets who has counted everything and then calculated exactly.* The paper proves this for every such game.

(c) The best in this sense: if the counted chances were exactly right, then Kaija's book would be exactly right. It is **not** proved that it is closer to the truth than Bosse's on every evening, nor that nobody can be better. Somebody who already knows that the coin is fair would not count at all.

(d) If F is never visited, its number stays what it was at the beginning, and so it *does* depend on the start. From D the button reaches F before A with the chance ⅗ (a straight line from A to F in five steps, D is the third). So it misses F with the chance ⅖ in one game and with $$(\tfrac25)^{10} = 0.0001$$ in ten games. The same holds for B, so together 0.0002. In 100 evenings that is **0.02**, so most likely none. The sentence is false in principle and harmless in practice. Theorem 3 is worded more carefully: it speaks only of the squares that were observed.

Keep the number ⅖. If an evening had only *five* games, it would be $$(\tfrac25)^5 = 0.01$$ for each side, and about two of 100 evenings would have a square without a visit.

**Check.** ⅖ and ⅗: C, D and E are visited more surely than F, and D always ✓.

**Answer:** (a) The shares: ⅓, ⅖, ⅓, ⅔, ½. (b) The same equations. (c) Exact if the counted chances were true; nothing is said about every evening. (d) F is missed with ⅖ in one game, 0.0001 in ten; about 0.02 of 100 evenings.

</details>

**13.** *And now the picture.* The result of the first experiment is Figure 3 on page 20. This is what the text says about it: "Seven different values were used for λ. These were λ = 1, … λ = 0, … and also λ = 0.1, 0.3, 0.5, 0.7, and 0.9". And: "we found that performance improved rapidly as λ was reduced below 1 (the supervised-learning method) and was best at λ = 0 (the extreme TD method), as shown in Figure 3."

{% include figure.html name="sd-printed" caption="Figure 3 as it was printed in 1988, redrawn by us from the page. The words at the side are those of the print." %}

- (a) Compare picture and text. Find three places where they do not fit.
- (b) What would you write in your notebook if you had only this print? What may you still use?
- (c) The picture is exactly Figure 5, which belongs to the second experiment, where the α matters. What has probably happened?
- (d) Later, page 377 of the same volume brought the right picture. Its values are 0.189, 0.190, 0.191, 0.194, 0.200, 0.218 and 0.247, for λ = 0, 0.1, 0.3, 0.5, 0.7, 0.9 and 1. Does it fit the text? The caption says: "For each data point, the standard error is approximately σ = 0.01, so the differences between the Widrow-Hoff procedure and the other procedures are highly significant." Is that right?
- (e) A small one from page 44, in a proof: "the only number that equals its own inverse is 0". Which word is wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) **The label:** "error using best α". But in the first experiment α does not matter, the final value is the same for each small α (Problem 9). There is no "best α". **The points:** eleven, at 0, 0.1, 0.2, … , 1. The text has seven values, and 0.2, 0.4, 0.6 and 0.8 are not among them. **The lowest point:** it lies near λ = 0.2 to 0.3, and at λ = 0 the curve is higher again. The text says "best at λ = 0".

(b) "Figure 3 contradicts the text in three ways. Not usable." The *sentence* of the text can still be used: fast improvement below 1, best at 0. But without a number.

(c) Two pictures of the same shape, and one of them was put in twice. *Nothing in the picture itself is wrong. It only stands in the wrong place, and that is why one sees it only by comparing.*

(d) Now it fits: seven values, no "best α", and the lowest point at λ = 0. The difference between Bosse and Kaija is 0.247 − 0.189 = 0.058. If the two errors of chance were independent, the difference would have the error 0.01 · √2 = 0.014, so it would be 4 times its error. That is much. (In truth it is even safer. Both learned from the same evenings, and an evening with much bad luck is bad for both. In the difference this luck largely cancels.) But the caption speaks of *all* the other procedures. For λ = 0.9 the difference is only 0.247 − 0.218 = 0.029, and that is two errors of 0.014. Here one really needs the common evenings. When we play the experiment again, this difference scatters by only 0.0035 for 100 evenings. So it is about eight errors, and the caption is right. But between λ = 0, 0.1 and 0.3 the difference is 0.002. With an error of 0.01 each, one cannot tell from separate sets which is best. The claim "best at λ = 0" needs the common evenings.

(e) **Inverse.** The number 1 is its own inverse too, because 1 · 1 = 1. Meant is the *negative*: only 0 equals its own negative. The proof is right.

**Check.** The values in the redrawn figure: 0.114 at λ = 0, 0.105 at 0.2 and 0.3, 0.203 at 1. None of them agrees with the erratum, not even roughly ✓.

**Answer:** (a) The label, the number of points, the place of the minimum. (b) Only the sentence. (c) The picture of the second experiment was printed twice. (d) Yes; clearly significant between λ = 1 and the small λ, not among the small ones. (e) "Inverse" should be "negative".

</details>

*Write in the notebook:* "checked: Figure 3 of the print is Figure 5. Use page 377."

## Part 5: The second experiment

Reading the same evening a hundred times is not what one wants in life. One wants to learn from each game once, when it comes. The second experiment does this. Its rules, from the text: each training set is presented once. The numbers are changed after each game. All of them begin at 0.5. And each method is tried with many values of α. Then the RMS error after the evening is formed and averaged over the 100 evenings.

{% include figure.html name="sd-four" caption="Figure 4 of the paper, redrawn by us from the points of the print. Each point is the mean error after an evening, over 100 evenings." %}

These are the values that we read from the print. The last digit is uncertain by about 2.

| α | λ = 0 | 0.3 | 0.8 | 1 |
| --- | --- | --- | --- | --- |
| 0 | 0.236 | 0.236 | 0.236 | 0.236 |
| 0.1 | 0.175 | 0.166 | 0.157 | 0.221 |
| 0.2 | 0.132 | 0.121 | 0.146 | 0.315 |
| 0.3 | 0.114 | 0.105 | 0.183 | 0.455 |
| 0.4 | 0.143 | 0.120 | 0.240 | 0.686 |
| 0.5 | 0.259 | 0.163 | 0.313 | |
| 0.6 | 0.524 | 0.246 | 0.430 | |

Before you repeat such a picture, find out what *must* come out. Two pieces of it can be calculated by hand: how fast Kaija moves for small α, and why Bosse goes wild for large α.

**14.** *How fast does Kaija get away from 0.5?* Theorem 2 of the paper looks at the mean book, over all evenings that could happen. Let $$v_i$$ be the mean number of square i minus the truth.

- (a) In one game the button goes from i to each neighbour $$\tfrac12 d_i$$ times on average, with the visits d = 1, 2, 3, 2, 1 of Problem 3. Show that one game changes the mean distance by

$$v_i \to v_i + \alpha\,d_i\big(\tfrac12 v_{i-1} + \tfrac12 v_{i+1} - v_i\big)$$

Here $$v_A = v_G = 0$$, because at the ends nobody has to guess.

- (b) What are the five $$v_i$$ at the start? Why does $$v_D$$ stay 0 for ever, and why does it suffice to follow $$v_B$$ and $$v_C$$? Write down their two equations.
- (c) Find the two eigenvalues of the matrix in these equations, and split the start into its two eigenvectors. (Lesson 12.12.) What does the mean book look like after n games?
- (d) Calculate the RMS distance of the *mean* book for α = 0.1 after ten games. The error in the picture is the mean of the errors of single books. Can it be smaller than this? Compare with the table.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) During a game the book stands still. So the change of number i is α times the sum of (next number − own number) over all moves from i, and on average there are $$\tfrac12 d_i$$ moves to each side. The games of tomorrow know nothing of the book of today, so the mean of the product is the product of the means. That gives $$\alpha d_i(\tfrac12 w_{i-1} + \tfrac12 w_{i+1} - w_i)$$. The truth makes this bracket 0 (Problem 3), so one may subtract it, and w becomes v. At the ends nothing is learned, and v = 0.

(b) v = ⅓, ⅙, 0, −⅙, −⅓. The right side is the mirror image of the left with the opposite sign, and the rule treats both sides alike. So it stays that way, and $$v_D = 0$$, since it is its own mirror image. With $$v_D = 0$$:

$$\begin{aligned} & v_B \to v_B - \alpha\,(v_B - \tfrac12 v_C) \\[4pt] & v_C \to v_C - \alpha\,(2v_C - v_B) \end{aligned}$$

(c) The matrix is

$$M = \begin{pmatrix} 1 & -\tfrac12 \\ -1 & 2 \end{pmatrix}$$

with the trace 3 and the determinant 1.5. So μ² − 3μ + 1.5 = 0, and

$$\mu = \frac{3 \pm \sqrt3}2 = 0.634 \text{ and } 2.366$$

From the first line, $$1 - \tfrac12 y = \mu$$, the eigenvectors are (1, 0.732) and (1, −2.732). The start (⅓, ⅙) is 0.311 times the first plus 0.022 times the second. So it consists almost only of the *slow* one. After n games

$$\begin{aligned} & v_B = 0.311\,q^n + 0.022\,r^n \\[4pt] & v_C = 0.228\,q^n - 0.061\,r^n \end{aligned}$$

with q = 1 − 0.634α and r = 1 − 2.366α.

*This is the clock of Kaija's book.* With each game about 0.634α of the distance is gone, and it is slow because the news must come in from the ends.

{% include figure.html name="sd-clock" caption="The mean book after 0, 5, 10 and 20 games with α = 0.1. The ends turn first, and the squares near the middle follow." %}

(d) With α = 0.1 the factors are 0.9366 and 0.7634, and after ten games $$0.9366^{10} = 0.519$$ and $$0.7634^{10} = 0.067$$. So $$v_B = 0.163$$ and $$v_C = 0.114$$, and the RMS over the five squares is

$$\sqrt{\tfrac25\,(0.163^2 + 0.114^2)} = 0.126$$

A single book scatters around the mean book, and the scatter can only make the mean error larger. (The length of a mean arrow is never larger than the mean length of the arrows.) So the picture must show **at least 0.126**. It shows 0.175. That is allowed. But the difference is large. For so small an α Kaija's book is changed only by small steps, and one would expect that it hardly scatters.

Write it down with a question mark, and do not change anything yet.

**Check.** One game with α = 0.1 directly from (b): $$v_B = 0.3333 - 0.1 \cdot 0.25 = 0.3083$$ and $$v_C = 0.1667 - 0.1 \cdot 0 = 0.1667$$. From (c) with n = 1: 0.311 · 0.9366 + 0.022 · 0.7634 = 0.308 ✓.

**Answer:** (a) From the mean number of moves. (b) ⅓, ⅙, 0, −⅙, −⅓; mirror symmetry. (c) 0.634 and 2.366; almost everything lies in the slow direction. (d) At least 0.126; the picture has 0.175.

</details>

*Write in the notebook:* "open: λ = 0, α = 0.1. Mean book 0.126 after ten games, picture 0.175. Where does the rest come from?"

**15.** *Why does Bosse go wild?* Look only at the square D. Let n be the number of visits to D in one game.

- (a) After each visit to D the button comes back to D, before the game ends, with the chance ⅔. Why? What is the chance of at least j visits? Show that the mean of n is 3 and the mean of n² is 15.
- (b) Let v be the distance of Bosse's number from the truth ½. Show that after a game it is $$(1 - \alpha n)\,v + \alpha n\,(z - \tfrac12)$$, and that the mean V of v² follows

$$V \to (1 - 6\alpha + 15\alpha^2)\,V + \tfrac{15}4\alpha^2$$

- (c) Where does V come to rest for α = 0.1? For which α does it not come to rest at all?
- (d) What happens to v in a game with ten visits to D, if α = 0.4? How often does such a game occur? Why does Figure 4 end at α = 0.4 for λ = 1?
- (e) The other squares can be treated in the same way. For α = 0.1 and ten games the mean squares are 0.0316, 0.0607, 0.0831, 0.0607, 0.0316. What RMS error follows? The picture has 0.221. The paper forms the RMS error for each evening and then the mean over the evenings. Why must this give less?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From D the button goes to C or E. From C it reaches D before A with the chance ⅔, since the numbers go in a straight line from 0 at A to 1 at D. From E the same by symmetry. So $$P(n \ge j) = (\tfrac23)^{j-1}$$. The mean is the sum of these chances, $$1/(1 - \tfrac23) = 3$$ ✓, as in Problem 3. For the square use n² = 1 + 3 + 5 + … + (2n − 1). So the mean of n² is $$\sum (2j - 1)\,q^{j-1}$$ with q = ⅔, which is

$$\frac2{(1-q)^2} - \frac1{1-q} = 18 - 3 = 15$$

(b) Each visit adds α(z − number), so the new number is number + αn(z − number). Subtract ½ on both sides, and write number = ½ + v.

Now square and take the mean. Whether the game ends left or right after the last visit to D has nothing to do with how often D was visited, and nothing with the old book. And z − ½ is ±½, with mean 0. So the mixed term falls away. The mean of $$(1 - \alpha n)^2$$ is 1 − 2α · 3 + α² · 15, and the mean of $$\alpha^2n^2 \cdot \tfrac14$$ is α² · 15/4.

(c) For α = 0.1 the factor is 0.55 and the addition 0.0375, so V = 0.0375/0.45 = 0.083. The usual distance is the root, **0.29**. It never gets better, however many games are played, for a fixed α. *Each game shakes the number as much as the forgetting calms it.*

The factor is below 1 exactly when 15α² < 6α, so for **α < 0.4**. At α = 0.4 the factor is 1, and each game adds 0.6. Above that V grows without limit.

(d) The factor is 1 − 4 = −3: **the distance to the ending is tripled and changes its sign.** Say D stands at 0.5 and the game is won. Then the new number is 0.5 + 4 · 0.5 = 2.5, as if there were a chance of 250 per cent. (With the v of (b): v becomes −3v + 2 after a win and −3v − 2 after a loss.) Bosse does not move *towards* the ending but far beyond it. The chance of ten or more visits is $$(\tfrac23)^9 = 0.026$$. In 100 evenings with ten games that is about 26 games. The mean error is ruled by these few. Figure 4 ends there because the curve leaves the paper: the next point would lie above the upper border. It is tempting to say that one sees the edge of (c) there. *But that is a coincidence.* The edge says what happens after very many games. After ten games the mean error simply grows, 0.46 at α = 0.3, 0.68 at 0.4 and 1.16 at 0.5, and nothing special happens at 0.4. Where the curve leaves the paper depends on how high the paper is.

(e) The mean of the five is 0.0535, the root **0.231**. The paper forms the root first and the mean afterwards. The root is a curve that is bent downwards, so the mean of the roots is at most the root of the mean (Jensen's inequality, lesson 9.10). **It must be below 0.231**, and 0.221 is ✓. Our evenings give 0.210 for ten games. With an error of chance of 0.010 that fits too.

**Check.** The best factor in (b) is at α = 0.2, where 1 − 1.2 + 0.6 = 0.4. A larger α makes even the forgetting slower ✓.

**Answer:** (a) Straight line; $$(\tfrac23)^{j-1}$$; 3 and 15. (b) Independence removes the mixed term. (c) 0.083; no rest from α = 0.4 on. (d) Factor −3; about 26 of 1,000 games; there is the edge. (e) 0.231, and the mean of the roots is smaller.

</details>

**16.** *Why is λ = 0 not the best in the second experiment?* In the picture λ = 0.3 beats λ = 0 for every α above 0. The paper explains it: "TD(0) is relatively slow at propagating prediction levels back along a sequence."

- (a) All numbers are 0.5, α = ½, and three times in a row the game D E F G is played. Write down Kaija's numbers for D, E, F after each game.
- (b) What does Bosse have for D, E and F after the first game alone?
- (c) The paper has a remedy: go through the game *backwards*, and use the new number of F at once for E. What do you get after one game? What is the price?
- (d) Why did this slowness not matter in the first experiment?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) In the first game only the last step has a difference.

| Game | D | E | F |
| --- | --- | --- | --- |
| start | 0.5 | 0.5 | 0.5 |
| 1 | 0.5 | 0.5 | 0.75 |
| 2 | 0.5 | 0.625 | 0.875 |
| 3 | 0.5625 | 0.75 | 0.9375 |

**The news of the win needs three games to reach D**, one square per game.

(b) All three at once: **0.75**. With λ in between the news reaches D at once, but weakened by λ².

(c) F: 0.75. E: 0.5 + ½ · (0.75 − 0.5) = 0.625. D: 0.5 + ½ · (0.625 − 0.5) = 0.5625. **In one game what took three.** The price: one must keep the whole game until its end. That was the very thing Kaija did not have to do.

(d) There the same games were read again and again until nothing changed. The news had all the time in the world, and only the place of rest counted.

**Check.** In (a) each new number lies halfway between the old number and the old number of the next square: game 3, E: (0.625 + 0.875)/2 = 0.75 ✓.

**Answer:** (a) The table. (b) 0.75 for all. (c) 0.5625, 0.625, 0.75; the whole game must be stored. (d) With repeated reading only the resting place matters.

</details>

## Part 6: We repeat it

You know what must come out. Now it is done. We have let a program play the experiment as the text describes it.

**17.** *What does the paper not say?* Before one plays, one must decide everything. Here is the list that we made while writing the program.

1. In experiment 1, how small is α, and when exactly is reading stopped?
2. Which numbers stand in the book before experiment 1?
3. Are the numbers changed after each throw, after each game or after the evening?
4. Is the RMS error formed for each evening and then averaged, or the other way round?
5. What happens with very long games? Was there a limit?
6. Which values of α were tried in experiment 2?
7. How were the random throws made?

- (a) For which of these does the paper give an answer, in the words that you have seen so far?
- (b) Which of the open ones can change the result, and which cannot? Use Problems 9 and 12.
- (c) If somebody wanted to do the whole thing with a coin: how many throws are needed for 100 evenings with ten games?
- (d) *Write down what you expect,* for ten games and 100 evenings: Bosse's error at rest in experiment 1, roughly. (Hint: Bosse's number for D is a share of wins. If the 30 visits were 30 independent throws of a coin, how large would its error be? Is it really that small?)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) **3:** after the evening in the first experiment, after each game in the second. **4:** "This measure was averaged over 100 training sets": first the root, then the mean. **6:** the points in Figure 4 stand at 0, 0.05, 0.1, … , 0.6. The others are open.

(b) **1 cannot**, as long as α is small and one reads long enough: the resting place does not depend on it. **2 hardly**: only for squares that were never visited, so on 1 of 5,000 evenings. **7 should not**, if the generator is good. **5 can:** without the long games other evenings arise. We have tried it. If all games with more than ten throws are left out, Kaija's error rises from 0.121 to 0.147, but Bosse's stays almost the same, 0.173 instead of 0.176. Keep that in mind.

(c) 100 · 10 · 9 = **9,000 throws**. At ten throws a minute that is 15 hours.

(d) With 30 independent throws it would be $$\sqrt{0.25/30} = 0.09$$. But the visits of one game all end in the same way. There are only *ten* endings, and long games count more than short ones. With ten independent throws it would be $$\sqrt{0.25/10} = 0.16$$, and through the unequal weights a little more. So one expects **something like 0.16 to 0.2**. *Always ask how many independent things have really been seen.*

**Check.** The weights: for shares with unequal weights the mean square is about ¼ · (mean of n²)/(10 · (mean of n)²) = ¼ · 15/90 = 0.042, the root 0.20 for the square D ✓.

**Answer:** (a) 3, 4 and 6. (b) 5 can; 1, 2 and 7 cannot or hardly. (c) 9,000. (d) About 0.16 to 0.2.

</details>

**18.** Here is the first experiment. "Ours" is the mean of 40,000 evenings with ten games each, so our own error of chance is below 0.001. Next to it stands the corrected figure.

| λ | Ours | Page 377 |
| --- | --- | --- |
| 0 | 0.121 | 0.189 |
| 0.1 | 0.121 | 0.190 |
| 0.3 | 0.122 | 0.191 |
| 0.5 | 0.125 | 0.194 |
| 0.7 | 0.130 | 0.200 |
| 0.9 | 0.147 | 0.218 |
| 1 | 0.176 | 0.247 |

- (a) The error of single evenings scatters by 0.076 at λ = 0. How large is then the error of chance of a mean over 100 evenings? How many such errors lie between the two values at λ = 0?
- (b) What *does* agree?
- (c) Which claim of the paper does the experiment support, although the numbers do not agree?
- (d) Look through the list of Problem 17 for a cause. Can one of the points explain the difference?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 0.076/√100 = **0.0076**. The difference is 0.068, so **nine errors**. Chance does not do that. *Either we have done something else than the author, or the text does not describe what was done.*

(b) **The order and the shape.** Both columns rise from λ = 0 to 1, almost flat at first and then steeply. From λ = 0 to λ = 1 it is 0.055 for us and 0.058 for the paper. Below λ = 0.3 nothing can be told apart in either column.

(c) "Performance improved rapidly as λ was reduced below 1 … and was best at λ = 0." **This has been reproduced.** What has not been reproduced is the size of the errors.

(d) Not 1 and 2. Reading stopped too early gives smaller errors for Kaija, not larger (we have tried it: the numbers then stay near 0.5, and 0.5 is not a bad guess). Not 4: with the root of the mean one gets 0.143 and 0.195, too small in both places. Point 5 raises Kaija's error, but not Bosse's. It would push the two together, and the print has them further apart. **None of them fits.**

**Check.** The caption of page 377 gives the error of chance as "approximately σ = 0.01". Ours is 0.008, which would be rounded to the same ✓. This at least fits.

**Answer:** (a) 0.0076; nine errors. (b) Order, shape and the difference between the ends. (c) TD is better at rest, best at λ = 0. (d) No.

</details>

*Do not explain it away.* This is the most valuable moment of a reproduction, and the most uncomfortable one. There are three possible reasons: an error of yours, an error in the paper, or a difference in a point that nobody has mentioned. **Look for the first one the longest.** We had two programs written in two different ways, one that reads again and again and one that solves the equations of Problem 10, and both gave the left column.

Then comes the question of [lesson 20.4](/math/reading-papers/testing-a-claim/): *what one number would have to be different so that everything fits?*

**19.** You have two clues: the size of the errors at rest, and the question mark from Problem 14.

- (a) An error at rest comes from the luck in the endings, and it shrinks about like 1/√(number of games). With ten games it is 0.176 for Bosse. With how many games would it be 0.247? Do the same with Kaija's 0.121 and 0.189.
- (b) In Problem 14 the RMS distance of the mean book was a function of the number of games, for α = 0.1. Calculate it for four, five and six games. Which fits 0.175?
- (c) So there is a guess. A guess must be able to fail. The best α for λ = 0 in our evenings with ten games is 0.2. In the print it is 0.3. What should come out with the new number of games, larger or smaller than 0.2? Give a reason before you look.
- (d) Now test it with the picture below. Set the slider so that the curve goes through the points, for one λ. Then change *only* λ. What must happen if the guess is right?

{% include viz.html type="function-plot" family="evening" caption="The dots are the points of the printed Figure 4. The curve is what comes out if the experiment is repeated with the number of games that you choose." %}

*Try it:* begin with ten games and λ = 0. Watch the left end first. There the curve is ruled by the clock of Problem 14, and chance plays hardly any part.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Bosse: 10 · (0.176/0.247)² = **5.1**. Kaija: 10 · (0.121/0.189)² = **4.1**.

(b)

| Games | First factor | Second | RMS |
| --- | --- | --- | --- |
| 4 | 0.770 | 0.340 | 0.184 |
| 5 | 0.721 | 0.259 | 0.173 |
| 6 | 0.675 | 0.198 | 0.162 |

A little scatter comes on top of it, so the picture should be slightly above. **Five games** fit 0.175.

(c) With fewer games there is less time, so Kaija must hurry: **a larger α**. And the danger of a wild long game is smaller, if there are fewer games. Both push the best α up.

(d) If the guess is right, *all four curves* must fit with the same number of games. Nothing may be adjusted for each λ. And they do:

| α | λ | Print | Ten | Five |
| --- | --- | --- | --- | --- |
| 0.1 | 0 | 0.175 | 0.131 | 0.175 |
| 0.2 | 0 | 0.132 | 0.090 | 0.134 |
| 0.3 | 0 | 0.114 | 0.120 | 0.118 |
| 0.4 | 0 | 0.143 | 0.339 | 0.148 |
| 0.5 | 0 | 0.259 | 1.82 | 0.266 |
| 0.3 | 0.3 | 0.105 | 0.114 | 0.110 |
| 0.5 | 0.3 | 0.163 | 0.405 | 0.179 |
| 0.1 | 0.8 | 0.157 | 0.121 | 0.159 |
| 0.4 | 0.8 | 0.240 | 0.264 | 0.241 |
| 0.2 | 1 | 0.315 | 0.319 | 0.321 |

With five games per evening the first experiment gives 0.181 at λ = 0 and 0.245 at λ = 1, with an error of chance of 0.011. The print has 0.189 and 0.247 ✓. And the best α for λ = 0 becomes 0.3 ✓.

*One number has been changed, and more than forty points fall into place.* This is quite another thing than turning seven screws until one curve fits.

**Check.** Look at the last row: for λ = 1 and α = 0.2 all three agree. This point *cannot* decide between five and ten. Whoever had looked only there would have said "reproduced" and gone home. That is why one looks for the points where the two guesses differ most: small α and large α at λ = 0.

**Answer:** (a) 5.1 and 4.1. (b) 0.184, 0.173, 0.162; five. (c) Larger, because there is less time. (d) All four curves fit with five games.

</details>

So what do we write? **"The text says ten sequences per training set. Figures 3 (corrected), 4 and 5 agree with five, and not with ten."** (Figure 5 holds the lowest point of each such curve. In print it has 0.114, 0.105 and 0.203 for λ = 0, 0.3 and 1. With five games we get 0.118, 0.110 and 0.207, with ten 0.090, 0.088 and 0.182.) More we do not know. Perhaps the figures came from an earlier run. Perhaps the ten games were counted differently somewhere. Nobody can read this from the paper, and it would be wrong to pretend. Others who have repeated the experiment from the text have noticed the same thing from the other side: their errors were smaller than the printed ones, and their best α was 0.2.

**20.** *Does it matter?* The claim was: "All of the TD methods with λ < 1 performed better both in absolute terms and over a wider range of α values than did the supervised-learning method."

- (a) With *ten* games the smallest errors, each with its best α, are 0.090 for λ = 0, 0.088 for 0.3, 0.121 for 0.8 and 0.182 for 1. Which part of the claim stands? Which λ is the best?
- (b) For α = 0.5 the mean errors with ten games are 1.82 for λ = 0 and 1.16 for λ = 1. With five games they are 0.27 and 1.00. What about the second part of the claim?
- (c) Why can Kaija explode? Take a game in which the button goes from D to E four times and three times back before it leaves E to the right. The numbers are D 0.5, E 0.7, F 0.7, and α = ½. Calculate Kaija's new numbers for D and E, and the difference between them before and after. What does Bosse do with the four visits?
- (d) We have played on. The table shows the *typical* error (the middle one of 3,000 books) for α = 0.5 after more and more games. What is the honest form of the claim?

| Games | λ = 0 | λ = 1 |
| --- | --- | --- |
| 10 | 0.26 | 0.56 |
| 30 | 1.45 | 0.55 |
| 100 | 63 | 0.57 |

<details class="check" markdown="1">
<summary>Solution</summary>

(a) **"In absolute terms" stands:** with its best α every λ below 1 beats λ = 1, and the small ones have only half of its error. λ = 0.3 is the best, but only just. The main claim of the paper does not depend on five or ten.

(b) **It depends on the number of games.** With five games Kaija is better at α = 0.5, as in the print. With ten games Bosse is. Whoever reads "over a wider range of α values" and then lets the program run for a long evening with a large α will be surprised.

(c) D: four moves to E, each adds ½ · (0.7 − 0.5) = 0.1, so 0.5 + 0.4 = **0.9**. E: three moves to D, each adds ½ · (0.5 − 0.7) = −0.1, and one to F with 0. So 0.7 − 0.3 = **0.4**. The difference E − D was +0.2 and is now **−0.5**. *Two neighbours have argued, and both gave way, each four or three times, without looking at how far the other had already come.* They have changed places and are further apart than before.

{% include figure.html name="sd-argue" caption="D and E before and after the game with α = ½. Both gave way, and both went too far." %}

The factor is 1 − 7α = −2.5. For Bosse, D has four visits, and the factor is 1 − 4α = −1. **A walk to and fro counts for Kaija on both sides.** So Kaija's book explodes at a smaller α than Bosse's.

(d) "TD methods come closer to the truth in the same number of games *if each method gets a good α*." A good α is not a tiny one. With α = 0.01 the mean error after ten games is 0.222 for λ = 0 and 0.212 for λ = 1, so there Bosse is ahead. No wonder: Bosse tells every visited square of the ending at once, and with Kaija the news has to walk (Problem 16). *Kaija does not win because the book moves faster. Kaija wins because the book shakes less, and so it can bear a larger α.* But not any α. In this version, in which the numbers are changed only after the game, the limit for α is *lower* for a small λ than for the usual method. In the long run the mean square stays bounded for λ = 0 only below α = 0.25, for λ = 0.3 below 0.32, and for λ = 1 below 0.40, the edge of Problem 15. (The first two we have found with the computer.) With five games one does not see it, because the explosion has no time.

The remedy is simple, and it is used today: change the numbers after *each throw*. Then the second move from D to E already sees the new numbers, and nobody gives way twice for the same reason. The paper mentions this in section 5.2.

**Check.** In (c) with α = 0.1 the factor for Kaija is 0.3 and for Bosse 0.6. Both calm down, and Kaija faster ✓. *The same thing that makes this book fast makes it explode.*

**Answer:** (a) "Absolute terms" stands; λ = 0.3. (b) Only for few games. (c) D 0.9, E 0.4; the difference goes from 0.2 to −0.5; Bosse's factor is −1. (d) Better with a good α for each; not for a tiny α, and for a small λ the limit for α is lower.

</details>

*Write in the notebook:* "reproduced: order of the methods, shape, best λ near 0.3. Not reproduced: the size of the errors with ten games; fits with five. Restricted: 'wider range of α' holds only for few games."

## Part 7: Without the paper

**21.** *A new question for the old notebook.* On the fourth day of rain the friends no longer ask who wins. They ask: "The button is on E. How many throws will there still be?" The paper says in section 5.1 how to change the rule: if each step costs something, then the next forecast *plus the cost of the step* is the better opinion.

- (a) The true numbers $$T_i$$: which equation holds between neighbours? What are $$T_A$$ and $$T_G$$? Check that $$T_i = i(6 - i)$$ with i = 1 to 5 solves it.
- (b) How does Kaija's rule read now? And Bosse's?
- (c) Let both read the three games of Problem 9 until nothing changes. What does Bosse write for D? (For each visit, count how many throws still came. The games have 7, 5 and 7 throws. In the games D E F E D C B A, D C D E F G and D C B C D C B A the button is on D before the 1st and 5th, the 1st and 3rd, the 1st and 5th throw.)
- (d) And Kaija? Use the moves to the right and left of Problem 10, and steps $$u_0, \dots, u_5$$ again. (Hint: at a square with R and L moves, $$R\,u_{\text{right}} = L\,u_{\text{left}} - (R + L)$$. Begin with an unknown $$u_0 = a$$. All steps together must be 0.)
- (e) Kaija's number for D is exactly the mean length of the three games. Is this luck?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A row of forecasts for one ending, and each step brings something known. That is the same machine with one more term.

(a) One throw is certain, and then one stands at a neighbour: $$T_i = 1 + \tfrac12 T_{i-1} + \tfrac12 T_{i+1}$$, with **0 at both ends**. For i(6 − i): the mean of (i − 1)(7 − i) and (i + 1)(5 − i) is i(6 − i) − 1 ✓. So 5, 8, 9, 8, 5.

(b) Kaija: move the number towards **1 + the number of the next square**. Bosse: move it towards **the number of throws that really came after it**.

(c) For D the throws still to come are 7 and 3, 5 and 3, 7 and 3. The mean is 28/6 = **4.67**.

(d) With B (1, 2), C (2, 3), D (2, 4), E (2, 1), F (1, 1):

$$\begin{aligned} & u_1 = 2a - 3 \\[4pt] & u_2 = \tfrac12(3u_1 - 5) = 3a - 7 \\[4pt] & u_3 = \tfrac12(4u_2 - 6) = 6a - 17 \\[4pt] & u_4 = \tfrac12(u_3 - 3) = 3a - 10 \\[4pt] & u_5 = u_4 - 2 = 3a - 12 \end{aligned}$$

The sum is 18a − 49 = 0, so a = 49/18 = 2.72. The numbers are **B 2.72, C 5.17, D 6.33, E 5.67, F 3.83.** The truth is 5, 8, 9, 8, 5. Bosse is at 4.67 for D, further away than Kaija.

(e) No. (7 + 5 + 7)/3 = 19/3 = 6.33. These numbers are the exact answer for the counted chances. In such a counted world the mean number of visits per game is just the counted one, 3/3, 5/3, 6/3, 3/3, 2/3, and together they are the mean length. (Why just the counted one? By Problem 3 (c) one balance fixes the visits: each visit is a start or comes from a neighbour. The counted visits fulfil it with the counted shares. For C: ⅓ of the 3/3 from B and ⅔ of the 6/3 from D are 5/3 ✓.) Every game starts at D, so **this must hold for every evening**. Bosse's number for D is lower, because the late visits count too, after which little was still to come. Both ask for the same truth, 9, and three short games know little about it.

**Check.** D from its neighbours: 1 + (2 · 5.67 + 4 · 5.17)/6 = 1 + 5.33 = 6.33 ✓.

**Answer:** (a) T = 1 + mean of the neighbours, 0 at the ends. (b) Towards 1 + next number; towards the counted throws. (c) 4.67. (d) 2.72, 5.17, 6.33, 5.67, 3.83. (e) It holds for every evening.

</details>

**22.** *The last problem is an empty sheet.* Close everything.

- (a) Write the whole paper on one page: the two rules, the telescope with the exchange of the sums, the dial, the two resting places, the clock of Kaija's book, and the edge of Bosse's.
- (b) Write a **report of the reproduction** in at most ten sentences. It must let a stranger know what was claimed, what you did, what you had to decide yourself, what agreed, what did not, and what you do not know.
- (c) Read your report as the author of the paper would read it. Is there a word in it that you cannot prove?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *The rules.* Bosse: $$\Delta w_t = \alpha(z - P_t)\,x_t$$. Kaija: $$\Delta w_t = \alpha(P_{t+1} - P_t)\,x_t$$, with $$P_{m+1} = z$$.

*The telescope.* $$z - P_t = \sum_{k \ge t}(P_{k+1} - P_k)$$. Sum over t, exchange the order over the triangle t ≤ k: each change goes to all visits so far.

*The dial.* Fade the visits by λ per throw. $$e_{t+1} = x_{t+1} + \lambda e_t$$. λ = 1 is Bosse, λ = 0 is Kaija.

*The resting places.* Bosse: the share of visits followed by a win. Kaija: the mean of the next numbers, and that is the exact answer for the counted chances.

*Kaija's clock.* Mean distance: v → v − αD(I − Q)v, where D has the visits 1, 2, 3, 2, 1 on the diagonal. The slow factor is 1 − 0.634α per game.

*Bosse's edge.* For D: 1 − 6α + 15α² < 1, so α < 0.4.

(b) Our report:

> Sutton (1988) claims that methods which correct a forecast with the next forecast learn faster than methods which wait for the ending, and supports this with a random walk over seven squares. We repeated both experiments from the description in the text, with 40,000 instead of 100 training sets. The text does not give the learning rate of the first experiment, the rule for stopping, or a limit for the length of a walk. The first two do not influence the result, and we set no limit. As claimed, the error at rest is smallest for λ = 0 and largest for λ = 1, and with a single presentation the best λ is near 0.3. The printed errors are larger than ours, by nine standard errors at λ = 0. With five walks per training set instead of the ten of the text, both experiments agree with the print within the error of chance. We do not know the reason. The statement that small λ are better "over a wider range of α" holds for five walks, but not for ten. The claim of the paper stands if each method gets its best α. With a very small α the usual method is ahead, and with a large α and many walks the methods with a small λ are the first to diverge.

(c) Look for words such as "wrong", "obviously", "the author forgot". None of them can be proved from the paper. "Agree with five" can. *A report says what fits and what does not. It does not say what went on in the head of the author.*

**Answer:** (a) and (b) The sheet and the report above. (c) Cross out every word about motives.

</details>

Now lay your notebook next to this:

| Claimed | Checked | Result |
| --- | --- | --- |
| Theorem 1 | Problems 5, 6 | holds |
| Less memory | 6 | against storing all |
| Theorem 2 | 14 | by hand, here |
| Theorem 3 | 10, 12 | holds |
| Figure 3 | 13, 18 | wrong picture; order |
| Figures 4, 5 | 14 to 19 | with five games |
| Wider range of α | 20 | few games only |

*Assumed:* the coin does not remember; the book stands still during a game; every square is visited. *Open:* why five.

## What became of the paper

The author left a question open: do the methods with λ between 0 and 1 also find the right numbers on average? In 1992 Peter Dayan proved it. And the paper says that the squares need not be known, and that a network can make the forecast. For that the first great example came quickly. Around 1992 Gerald Tesauro let a network play backgammon against itself and learn with TD(λ), without a teacher. TD-Gammon soon played nearly as well as the best people in the world, and it liked some openings that experts had thought bad. They changed their minds.

Then the rule turned up where nobody had put it. In 1997 Wolfram Schultz, Peter Dayan and Read Montague compared it with nerve cells in the brains of monkeys, which release dopamine. Once the animal has learned what announces the juice, the cells no longer fire when the juice comes. They fire when the *forecast* of juice changes: at the first sign of it. And if the expected juice stays away, they fall silent at just that moment. It looks as if the brain keeps Kaija's book.

Today the rule is a part of most programs that learn by trying. Whoever teaches a program to play video games, or a robot to grip, usually moves a guess towards the next guess. Usually, not always: the program AlphaGo, which beat one of the best Go players in the world in 2016, learned to judge a position from the *results* of whole games. That is Bosse's book. The question from the tent is still asked anew for each task. Richard Sutton and his teacher Andrew Barto received the Turing Award for 2024.

And the game with the button, which was meant as "one of the simplest", has been repeated by very many students. It is a good exercise because one can do it on a kitchen table, and because the numbers do not come out.

## What to take from this page

- **Look for the point of a figure that you can calculate.** At α = 0 nothing has been learned yet, and this one point told you how the error was formed.
- **A sum over a triangle can be read in two directions.** The whole of Theorem 1 is this one exchange.
- **Good on the seen cases is not good on the coming ones.** The truth itself failed the first exam.
- **A guess may correct a guess, if the next guess knows more.** It knows more if the past does not matter. Ask this first.
- **Compare every figure with its text.** Label, number of points, place of the minimum: three looks, and the wrong picture was found.
- **Work out what must come out before you let the computer run.** Without the 0.126 of Problem 14 you would have had no clue.
- **Write down what the paper does not say.** Then find out which of it matters.
- **If the numbers do not agree, measure the disagreement in errors of chance.** Nine errors are not bad luck.
- **Change one thing, and demand that everything fits.** One screw for forty points is an explanation. Seven screws for one curve are none.
- **Look where two explanations differ most.** At λ = 1 and α = 0.2 five and ten games give the same.
- **A claim can stand although its numbers do not.** Say which part you have reproduced and which not.

## Read the original

Read it now, all 36 pages. The English is clear and calm, and you know everything that is needed. Begin with the introduction and the weather example, then go on straight to section 3. When you come to Figure 3 on page 20, you will smile.

In section 4 take your time with the proof of Theorem 2. It is Problem 14 in the general case: the clock is the matrix D(I − Q), and one must show that it always runs in the right direction. For this the proof uses positive definite matrices (lesson 12.14), and complex eigenvalues at the end. Look for the place where the coin's missing memory is needed.

Section 6 is a walk through the older literature, with Arthur Samuel's program for checkers of 1959, which used the idea before anybody had a name for it. Note what the author says about it: without a fixed ending, the numbers can come to rest at something useless, for instance at the same number everywhere. Each square would then agree perfectly with its neighbours.

## In code

Optional. Nothing later depends on it.

The program plays the evenings and repeats both experiments. For the first one it does not read the evening again and again. It solves the equations of the resting place at once. (Each step from a square with the footprints e to the next square gives a part of a system of five equations.) It does everything twice, with ten and with five games per evening.

```python
import random

TRUTH = [k / 6 for k in range(1, 6)]          # B, C, D, E, F


def game():
    """One game: the places 0 to 4 for B to F, and the ending, 0 or 1."""
    place, way = 2, []
    while 0 <= place <= 4:
        way.append(place)
        place += random.choice((-1, 1))
    return way, 1 if place == 5 else 0


def corrections(book, way, end, dial):
    """Sum of (next number - number) * footprints over one game."""
    prints, total = [0.0] * 5, [0.0] * 5
    for t, place in enumerate(way):
        prints = [dial * p for p in prints]
        prints[place] += 1
        after = book[way[t + 1]] if t + 1 < len(way) else end
        change = after - book[place]
        for k in range(5):
            total[k] += change * prints[k]
    return total


def solve(m, r):
    """Five equations with five unknowns, by elimination."""
    m = [row[:] + [x] for row, x in zip(m, r)]
    for c in range(5):
        best = max(range(c, 5), key=lambda k: abs(m[k][c]))
        m[c], m[best] = m[best], m[c]
        for k in range(5):
            if k != c:
                f = m[k][c] / m[c][c]
                m[k] = [a - f * b for a, b in zip(m[k], m[c])]
    return [m[k][5] / m[k][k] for k in range(5)]


def at_rest(evening, dial):
    """The book that one more reading of the evening does not change."""
    zero = [0.0] * 5
    right = zero
    for way, end in evening:
        right = [a + b for a, b in zip(right, corrections(zero, way, end, dial))]
    columns = []
    for k in range(5):
        unit = [1.0 if j == k else 0.0 for j in range(5)]
        column = zero
        for way, end in evening:
            part = corrections(unit, way, 0, dial)
            column = [a - b for a, b in zip(column, part)]
        if not any(way.count(k) for way, end in evening):
            column, right[k] = unit, 0.5      # never visited: stays at 0.5
        columns.append(column)
    rows = [[columns[k][j] for k in range(5)] for j in range(5)]
    return solve(rows, right)


def read_once(evening, dial, alpha):
    book = [0.5] * 5
    for way, end in evening:
        total = corrections(book, way, end, dial)
        book = [b + alpha * x for b, x in zip(book, total)]
    return book


def error(book):
    return (sum((b - t) ** 2 for b, t in zip(book, TRUTH)) / 5) ** 0.5


def mean(values):
    values = list(values)
    return sum(values) / len(values)


if __name__ == "__main__":
    random.seed(1988)
    for games in (10, 5):
        evenings = [[game() for _ in range(games)] for _ in range(1000)]
        print(f"{games} games per evening")
        print("  read again and again, dial 0, 0.3, 0.7, 1:")
        rest = [mean(error(at_rest(e, d)) for e in evenings)
                for d in (0, 0.3, 0.7, 1)]
        print("       ", "  ".join(f"{x:.3f}" for x in rest))
        print("  read once, a line for each alpha, dial 0, 0.3, 1:")
        for alpha in (0.1, 0.2, 0.3, 0.4):
            row = [mean(error(read_once(e, d, alpha)) for e in evenings)
                   for d in (0, 0.3, 1)]
            print(f"   {alpha}  ", "  ".join(f"{x:.3f}" for x in row))
```

It prints:

```text
10 games per evening
  read again and again, dial 0, 0.3, 0.7, 1:
        0.116  0.117  0.125  0.172
  read once, a line for each alpha, dial 0, 0.3, 1:
   0.1   0.130  0.119  0.204
   0.2   0.088  0.086  0.313
   0.3   0.115  0.111  0.445
   0.4   0.258  0.172  0.639
5 games per evening
  read again and again, dial 0, 0.3, 0.7, 1:
        0.187  0.190  0.199  0.248
  read once, a line for each alpha, dial 0, 0.3, 1:
   0.1   0.176  0.167  0.228
   0.2   0.134  0.125  0.318
   0.3   0.119  0.111  0.435
   0.4   0.153  0.128  0.606
```

With 1,000 evenings the last digit is uncertain, by about 3 for the first table. The last lines of the second table jump from run to run, because a few wild games rule them. Compare with the table of Problem 19.

**Your turn.** In Problem 20 the page says that Kaija's explosions would be tamed if the numbers were changed after each throw. Check it. Write a function that changes the book after every single throw, and let it play with λ = 0 and α = 0.5: ten games, and then a hundred. Compare the typical error (the middle one) with the version of the paper.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def each_throw(evening, alpha):
    """Dial 0, but the book is changed after every single throw."""
    book = [0.5] * 5
    for way, end in evening:
        for t, place in enumerate(way):
            after = book[way[t + 1]] if t + 1 < len(way) else end
            book[place] += alpha * (after - book[place])
    return book


def middle(values):
    values = sorted(values)
    return values[len(values) // 2]


print("\ngames  after the game  after each throw")
for games in (10, 100):
    evenings = [[game() for _ in range(games)] for _ in range(300)]
    late = middle(error(read_once(e, 0, 0.5)) for e in evenings)
    soon = middle(error(each_throw(e, 0.5)) for e in evenings)
    print(f"{games:4d}{late:14.2f}{soon:17.2f}")
```

It prints, below the lines from above:

```text
games  after the game  after each throw
  10          0.28             0.14
 100         64.20             0.16
```

After each throw the new number lies between the old one and the next one, so a number can never leave the range from 0 to 1. *There is nothing that could explode.* With α = 0.5 the book does not become exact, it follows the last few games too eagerly. But it stays a book.

</details>
