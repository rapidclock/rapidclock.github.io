---
title: "Notation You Have Never Seen"
description: "A juggler leaves a slip of paper with the lines 3, 51, 531 and 432, and then nobody can be asked. Papers do the same to their readers. This lesson is about a sign that nobody has explained to you: where its explanation is most likely to hide, how to say what kind of thing it is before you know what it means, and how to find the meaning by putting in small numbers until every line on the page is true. You read a line about mushrooms, find out how much the vote of Luxembourg was worth in 1958, and see an order for steel pins fail on a letter and a bracket. With the same method you decode a weather report for pilots, the turns of a cube and the brackets of a physicist. In the paper Donald Knuth asks the world for two new notations and shows what a good sign can do."
level: Advanced
time: 5 h
math: true
prereqs:
  - /math/reading-papers/anatomy-of-a-paper/
  - /math/reading-and-reasoning/reading-a-formula-aloud/
  - /math/discrete-mathematics/modular-arithmetic/
next:
  - /math/reading-papers/filling-the-gaps/
---

## The problem

Tibor has been juggling three balls for a month. It goes well, and Tibor asks a friend from the club what to learn next. The next morning the friend is off to sea for half a year, without a telephone. In the bag with the balls lies a slip of paper.

> 3: you can do that already.
>
> 51: learn this next.
>
> 531: then this.
>
> 441: my favourite.
>
> 432: does not work. Nobody can do it.
>
> 97531: one day.

That is all. No drawing, no word of explanation.

- What does Tibor have to do for 531?
- Why can nobody do 432? It looks so harmless.
- How many balls does Tibor need for the last line?

You will meet this slip again and again. It is called a paper, and the line with the strange sign stands on page 3. The author knew what it meant and did not notice that you do not. *You cannot ask. But you are not helpless.* A page that uses a sign six times has told you a great deal about it.

## Building the idea

### Step 1: Somebody has explained it. Look in four places

Most signs in a paper are explained, only not where you are standing. Before you begin to guess, spend two minutes on the search. There is an order that works.

1. **Backwards from the sign.** Go to the *first* place where it appears, not to the next one. Look for the small words around it: *let*, *where*, *denote*, *we write*, *stands for*. The explanation is often in the half sentence after the formula.
2. **In a section called "Notation" or "Preliminaries"**, or in a table at the very end.
3. **In the work that is cited beside it.** "Following [12], we define …" often means: the signs come from there.
4. **In the habits of the field.** What everybody in the room knows is not explained. This is the list at the end of Step 7.

On the slip there is no first place and no table. So Tibor has to find the meaning alone. That can be done, and it can even be done *safely*: at the end you will know that it is right.

### Step 2: Say what kind of thing it is

Do not ask at once what 531 means. Ask first *what kind of thing* it is. That is a smaller question, and it is answered by looking at how the sign is used.

- A line stands for a *way of juggling*. "3" is something that Tibor can do.
- A line is made of digits, in an order. It may have one digit or five.
- The digits are *numbers of something* or *names of something*.

For a formula the question sounds like this: **is it a number, a list, a table, a set, a function, or a claim?** What goes in, and what comes out? Which unit does it have? If someone writes $$\lVert Ax - b\rVert$$ and you do not know the double bars, then look around them. The result is made smaller and smaller, so it is a number. What stands inside is a list. So the bars turn a list into a number, and it is probably a size. You have not looked anything up yet.

### Step 3: Find a line that you already understand

This is the most important step, and most people leave it out. *Somewhere on the page there is a line whose content you know from elsewhere.* It is your key. When scholars could read Egyptian writing again, it was because of a stone on which the same text stood in Greek.

Tibor's key is the first line. "3: you can do that already." What can Tibor do? Throw with the right hand, then the left, then the right again, always one throw after the other in an even beat. Every ball flies in a high arc to the other hand. There are three balls, and they take turns: the first, the second, the third, the first again.

And what is 3 about it? Write down *all* guesses, not only the first one.

| guess | the digit is … |
| --- | --- |
| A | the number of balls |
| B | how high the ball is thrown |
| C | after how many beats this ball is thrown again |

All three fit the first line. That is why you must not stop here.

{% include figure.html name="nt-three" caption="The line that Tibor understands. Each arc is a throw, from the beat at which a ball is thrown to the beat at which the same ball is thrown again. Each arc is three beats long." %}

### Step 4: Guess, feed, test

Now take another line and *feed* it to each guess. That means: calculate what would follow, and compare it with what is written.

*Guess A, number of balls.* "51" would be fifty-one balls, or five and then one. Neither is something to learn next. A is dead.

*Guess B, height.* "51": one high, one low, in turns. That could be. "441": two of medium height, one low. That could be, too. "432": three throws of about medium height. *Nothing about that is impossible.* But the slip says that nobody can do it. B is dead as well.

*Guess C, beats until the same ball is thrown again.* Count the beats from 0. In "531" the throws 5, 3, 1 are repeated for ever.

| beat | throw | again at |
| --- | --- | --- |
| 0 | 5 | 0 + 5 = 5 |
| 1 | 3 | 1 + 3 = 4 |
| 2 | 1 | 2 + 1 = 3 |
| 3 | 5 | 3 + 5 = 8 |
| 4 | 3 | 4 + 3 = 7 |
| 5 | 1 | 5 + 1 = 6 |

At the beats 3, 4, 5, 6, 7, 8 exactly one ball arrives, each time. (What comes down at the beats 0, 1 and 2 was thrown before we began to count.) A hand that has one ball to throw at each beat is happy. And now the line that annoyed us.

- Beat 0, throw 4: the ball is back at 4.
- Beat 1, throw 3: the ball is back at 4.
- Beat 2, throw 2: the ball is back at 4.

*Three balls come down at once*, and at the beats 3 and 5 there is none. Nobody can do that. C explains the line that A and B could not explain.

{% include figure.html name="nt-collide" caption="Above 531: at every beat one ball arrives. Below 432: three arcs end at the same beat." %}

> **The meaning is found when it makes every line on the page true, above all the one that annoyed you.**

A line that forbids something is worth more than five that allow something. In a paper these are the exceptions, the error messages, the sentence "note that this is not …".

### Step 5: Write it out in longhand, once

You know the meaning. Now make it yours, and write *one* line without the notation. The hands take turns: right at the even beats, left at the odd ones. So an *odd* number brings the ball to the other hand, and an even one brings it back to the same hand. Then:

- **3** is the throw that Tibor knows, across to the other hand.
- **5** goes across too, but higher, because there must be more time.
- **1** goes across within one beat: the ball is passed quickly from hand to hand.
- **4** goes straight up and comes back to the same hand.
- **2** comes back to the same hand after two beats. For that one need not throw at all. One holds the ball.
- **0** is a beat at which the hand is empty.

"51" in longhand: the right hand always throws high, and the left hand always passes the ball back. The balls run round in a circle. *So that is what it is called on paper.* This is what people draw who cannot juggle.

Look back at guess B now. It was not foolish. A ball that is to stay up longer must be thrown higher, and the height grows with the square of the time. A 5 flies about $$(5/3)^2 = 2.8$$ times as high as a 3, if one neglects the time in the hand. **A wrong guess is often a consequence of the right one.** It explains some lines and not others.

### Step 6: Ask what the sign makes easy

Nobody invents a notation for fun. It makes something short that the author does often, and something visible that was hidden. So ask: *what can I see now that I could not see before?*

Here it is a lot. Tibor can check a trick on the bus, without a ball. It takes an addition: do two balls arrive at the same beat? And there is a second thing. Follow the arcs of each trick to count its balls, and lay the average of the digits beside it.

| line | sum | average | balls |
| --- | --- | --- | --- |
| 3 | 3 | 3 | 3 |
| 51 | 6 | 3 | 3 |
| 531 | 9 | 3 | 3 |
| 441 | 9 | 3 | 3 |

*The average of the digits is the number of balls.* You will prove it below. So 97531 has the sum 25 in five throws, and it needs *five* balls. Now you know why the slip says "one day".

This notation was invented in California in 1981, and again in 1985 by students in California and in Cambridge. They wrote down rows of numbers that passed the test and then tried to throw them. In this way they found tricks that nobody had seen in centuries of juggling. The pattern 441 is one of them. Their notation is called **siteswap**. **A good notation knows more than the person who uses it.**

{% include viz.html type="function-plot" family="juggle" caption="A trick with three throws that are repeated. Each arc is a throw and ends where the same ball is thrown again. Arcs with the same mark belong to the same ball. A cross means that two balls arrive at once." %}

*Try it:* set 5, 3, 1, then 4, 4, 1. How many balls are there each time? Then set 4, 3, 2 and look for the cross. Leave these three digits, but change their order. Which orders can be juggled? At the end find a trick with four balls in which one digit is 1.

### Step 7: The same sign, another meaning

There is a trap that the slip does not have. In a paper you may *know* the sign, and it means something else here.

| sign | in one text | in another |
| --- | --- | --- |
| $$\log n$$ | to the base 2 | to the base e, or 10 |
| $$\sin^{-1}x$$ | the angle | (rarely) 1/sin x |
| $$f^2(x)$$ | $$f(x)\cdot f(x)$$ | $$f(f(x))$$ |
| $$x'$$ | the slope of x | another x |
| (3, 5) | a point | all numbers between |
| $$A\subset B$$ | A is smaller | or equal |
| $$\nabla^2 f$$ | a number | a table |
| N(5, 4) | scatter 2 | scatter 4 |

And it goes the other way round. One and the same thing has many signs. The product of two lists is written $$\mathbf x\cdot\mathbf y$$, $$\mathbf x^T\mathbf y$$, $$\langle \mathbf x, \mathbf y\rangle$$ or $$x_iy_i$$. An expected value is $$E[x]$$, $$\langle x\rangle$$ or μ. *A new sign need not be a new thought.* (But $$\bar x$$ is mostly another one: the average of the values that were measured. It is only an estimate of μ.)

In both cases the remedy is Step 4. Look for a number that the paper prints, and feed. If a paper says that a search among a million entries takes "about log n = 20 steps", then the base is 2, for $$2^{20}$$ is about a million. You need not ask anybody.

Here is the list that nobody prints because everybody in the room knows it. Do not learn it. Come back when you need it.

<details class="check" markdown="1">
<summary>Signs that papers seldom explain, for looking up</summary>

*Sets, logic and small words.*

| sign | say |
| --- | --- |
| $$x\in A$$ | x is one of the things in A |
| $$\{0,1\}^n$$ | all rows of n zeros and ones |
| $$\mathbb R^{n\times d}$$ | all tables of numbers with n rows and d columns |
| $$[n]$$ | the numbers 1, 2, …, n |
| $$A\setminus B$$ | what is in A and not in B |
| $$\lvert A\rvert$$ | how many things A has |
| $$2^A$$ | the set of all subsets of A |
| $$\forall$$, $$\exists$$ | for all, there is |
| s.t. | such that; after "min" or "max": subject to, and then come the conditions |
| iff | if and only if, exactly if |
| w.l.o.g. | without loss of generality: the other cases go the same way |
| i.e., e.g. | that is; for example |
| □ or q.e.d. | the proof ends here |

*Functions and formulas.*

| sign | say |
| --- | --- |
| $$f\colon X\to Y$$ | f takes things from X and gives things in Y |
| $$x\mapsto x^2$$ | the function that sends x to its square |
| $$f\circ g$$ | first g, then f |
| $$:=$$, $$\equiv$$, $$\triangleq$$ | is by definition. But ≡ is also: has the same remainder ([lesson 19.2](/math/discrete-mathematics/modular-arithmetic/)), or: is equal for every x |
| $$\arg\max_x f(x)$$ | the x at which f is largest, not the value |
| $$\lfloor x\rfloor$$, $$\lceil x\rceil$$ | round down, round up |
| $$x^+$$ | x if it is positive, otherwise 0 |
| $$a\wedge b$$, $$a\vee b$$ | the smaller, the larger; in logic: and, or |
| $$\mathbf 1[\dots]$$, $$[\dots]$$ | 1 if the thing in the bracket is true, 0 if not |
| $$\lVert x\rVert$$ | the size of x; a small 1, 2 or ∞ says how it is measured |
| $$\partial_t u$$, $$u_t$$ | the slope of u in the direction of t |
| $$\sup$$, $$\inf$$ | the least upper bound, the greatest lower bound |
| $$\odot$$ | multiplied place by place |
| $$\otimes$$ | all products of the one with the other |

*Chance, size and data.*

| sign | say |
| --- | --- |
| $$X\sim P$$ | X is drawn by the chances P |
| $$\mathbb E_{x\sim P}[f(x)]$$ | the average of f(x) if x is drawn by P |
| i.i.d. | drawn independently, all by the same chances |
| $$p_\theta(x)$$ | the chance of x if the settings of the model are θ |
| $$P(A\mid B)$$, $$P(x;\theta)$$ | the chance of A if B is known; the chance of x with the setting θ |
| $$\hat x$$, $$x^*$$ | an estimate of x; the best x |
| $$\propto$$ | equal up to a fixed factor |
| $$\lesssim$$ | smaller, up to a fixed factor |
| $$f\sim g$$ | the quotient goes to 1 |
| $$O(n)$$, $$\tilde O(n)$$ | at most a multiple of n; the same, with factors like log n swept away |
| $$1.25(3)$$ | 1.25, uncertain by 0.03 |
| w.h.p. | with a chance that goes to 1 |

</details>

## Where the formula comes from

The juggler's notation has two rules, and both can be proved. *That is a good exercise in what a notation is*: from three digits follows what happens in the air for ever.

Let the trick have n throws, $$a_0, a_1, \dots, a_{n-1}$$, and then they are repeated. The throw $$a_i$$ happens at the beat i, and again at i + n, i + 2n and so on. It ends at the beat $$i + a_i$$, and again n, 2n, … beats later.

**Rule 1: when can it be juggled?** At every beat exactly one ball must arrive. When do two throws, number i and number j, arrive at the same beat? The ends of the first are at $$i + a_i$$, plus any multiple of n. The ends of the second are at $$j + a_j$$, plus any multiple of n. They meet exactly if these two numbers have the same remainder on division by n ([lesson 19.2](/math/discrete-mathematics/modular-arithmetic/)). So:

> The trick can be juggled exactly if the n numbers $$i + a_i$$ have n different remainders on division by n.

Is there then also a ball at *every* beat? Yes. There are n different remainders and only n possible ones. So each occurs once, and no beat is left out. And the 0? A throw 0 "ends" at the beat at which it begins. No ball is thrown there and none arrives, and that fits.

- 531: the numbers are 5, 4, 3, and their remainders on division by 3 are 2, 1, 0 ✓.
- 432: 4, 4, 4, with the remainders 1, 1, 1 ✗.

**Rule 2: how many balls?** Let there be b balls. We count one heap in two ways, as in [lesson 19.8](/math/discrete-mathematics/counting-arguments/). Watch for a long time, m rounds of n beats each. The heap: for each ball, all the beats that go by.

*By balls.* Each of the b balls is there during all m · n beats. That makes b · m · n.

*By throws.* Each ball is always on its way from one throw to the next one. A throw with the number a uses up a beats of its ball. In m rounds these are $$m\,(a_0 + a_1 + \dots + a_{n-1})$$.

{% include figure.html name="nt-lanes" caption="531, sorted by balls. Each row is one ball, and its throws lie one after the other without a gap. Three full rows: three balls." %}

The two counts differ only at the edges, by throws that began before the first beat or end after the last. That is at most a fixed number, however long we watch. Divide both by m · n and let m grow. What the edges contribute goes to zero, and what is left is

$$b = \frac{a_0 + a_1 + \dots + a_{n-1}}{n}$$

**The number of balls is the average of the digits.** Now read the formula once more, as you would in a paper. What does it *not* say? It does not say that every row with a whole average can be juggled. 432 has the average 3 and is impossible. The arrow goes one way: *if* it can be juggled, *then* the average is the number of balls. But that is worth a lot. A row whose average is not whole, such as 52, is out at once.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** I look for the first place where the sign stands, and for a list of signs. If there is nothing, I ask what kind of thing it is: a number, a list, a set, a function, a claim. Then I look for a line that I already understand, and write down everything that the sign could be. I put small numbers into each guess and compare with the other lines, above all with the one that says what is not possible. When every line is true, I write one out in longhand. At last I ask what the sign makes easy, for that is why it was invented.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A line about mushrooms

Xenia collects mushrooms and wants to build an app that recognises them. In a paper Xenia finds this, and nothing before or after it says what the signs mean:

> We train the model by minimising
>
> $$\begin{aligned} L(\theta) = -\,\mathbb E_{(x,y)\sim\mathcal D}\Bigl[\,&\sum_{c=1}^{C}\mathbf 1[y=c] \\[4pt] &\cdot\log p_\theta(c\mid x)\Bigr] \end{aligned}$$
>
> A model that has learned nothing has L = 1.10 on our three kinds.

There is a table in the appendix, "outputs on four test photographs":

| photo | kind | $$p(1)$$ | $$p(2)$$ | $$p(3)$$ |
| --- | --- | --- | --- | --- |
| 1 | 1 | 0.7 | 0.2 | 0.1 |
| 2 | 3 | 0.1 | 0.1 | 0.8 |
| 3 | 2 | 0.3 | 0.6 | 0.1 |
| 4 | 3 | 0.4 | 0.4 | 0.2 |

**Asked.** What does the line tell you to do? How large is L for the four photographs?

**Plan.** Kinds first, from the inside to the outside. Then the key: "1.10" is a number that the paper prints. Then feed the table.

**Work.** *Kinds.* The outermost sign on the left is L, and L is 1.10, so it is a **number**. It depends on θ. What is θ? It also hangs on the p, and p is what the model gives. So θ is what can be turned in the model, its settings.

- *(x, y)* is a **pair**. In the table each photograph has two things that are known: the picture and its true kind. So x is a photograph and y its kind.
- $$\mathcal D$$ is where the pairs come from: a **set**, the collection of photographs.
- *c* runs from 1 to C. The table has columns from 1 to 3. So c is a **kind**, and C = 3.
- $$p_\theta(c\mid x)$$ is a **number** between 0 and 1. The chance that the model gives for kind c when it sees x. The rows of the table add up to 1 ✓.
- $$\mathbf 1[y=c]$$ contains a **claim**, "y equals c", and is multiplied with a number. So it turns a claim into a number. A 1 if it is true, a 0 if not.
- $$\mathbb E_{(x,y)\sim\mathcal D}$$ has a pair below and a whole expression behind it. The average over all pairs of the collection.

*The inner sum in longhand,* for photograph 1. Its kind is y = 1.

$$\begin{aligned} &1\cdot\log 0.7 + 0\cdot\log 0.2 + 0\cdot\log 0.1 \\[4pt] &= \log 0.7 \end{aligned}$$

*Now you see what the sum is for.* The bracket is 1 only once. So the sum adds nothing up. It *picks*: from the three chances the one of the true kind. **A sum with such a bracket is a choice.**

{% include figure.html name="nt-loss" caption="The same line, taken apart from the inside to the outside, with the numbers of photograph 2. Many signs, and one sentence." %}

*The key.* Which logarithm? A model that has learned nothing gives each kind the chance 1/3. Then L = −log(1/3) = log 3. To the base e that is 1.0986. To the base 2 it would be 1.58, to the base 10 it would be 0.48. The paper says 1.10. *So it is the natural logarithm,* and no sentence in the paper had to say so. At the same time we have tested the minus and the average. Without the minus it would be −1.10, and with a sum over all photographs in place of the average it would be far more. *But the choice has not been tested.* All three chances are 1/3, so 1.10 comes out whichever of them is picked. That it is the chance of the true kind we know from the bracket alone. To test it one needs a line with unequal chances.

*Feed.*

$$\begin{aligned} L &= -\frac{\ln 0.7 + \ln 0.8 + \ln 0.6 + \ln 0.2}{4} \\[4pt] &= \frac{0.357 + 0.223 + 0.511 + 1.609}{4} \\[4pt] &= 0.675 \end{aligned}$$

**Close.** In words: *for each photograph take the chance that the model gave to the truth, take minus its logarithm, and average.* It is the cost from [lesson 14.16](/math/probability-and-statistics/information-entropy-cross-entropy-and-divergence/). Photograph 4 alone gives more than half of it: the model had given the truth only 0.2. A line with six different signs looked like a whole theory. It is one sentence.

### Example 2: Your move. How much is a vote worth?

A paper on voting has this definition, and one line below it an example.

> For a rule $$f\colon\{0,1\}^n\to\{0,1\}$$ let
>
> $$\mathrm{Inf}_i[f] = \Pr_{x\sim\{0,1\}^n}\bigl[f(x)\ne f(x^{\oplus i})\bigr].$$
>
> For the majority of three, every $$\mathrm{Inf}_i$$ is 1/2.

You want to use it for something real. When the European Economic Community began in 1958, six countries voted in its council. Germany, France and Italy had 4 votes each, Belgium and the Netherlands 2 each, and Luxembourg 1. That makes 17. A proposal of the Commission was accepted with at least 12 votes.

- (a) What kind of thing is $$\{0,1\}^3$$, how many elements does it have, and what does f do? What does the small line below Pr say?
- (b) What is $$x^{\oplus i}$$? Write down two or three guesses, and let the majority of three decide.
- (c) Write the rule of the council as a formula with a bracket. Find the value of Luxembourg.
- (d) Find the values of Belgium and of Germany.
- (e) Somebody concludes: "Luxembourg was cheated." What does the definition assume, and what does it leave out?

Give it ten honest minutes before you open the parts.

<details class="check" markdown="1">
<summary>Part (a): the kinds</summary>

$$\{0,1\}^3$$ is a set. Its elements are rows of three digits, each 0 or 1: 000, 001, up to 111. There are 2 · 2 · 2 = 8.

It is about voting, so a digit is a vote: 1 is yes and 0 is no. A row says how all have voted. f takes such a row and gives 0 or 1: rejected or accepted. *So a voting rule is a function.*

$$x\sim\{0,1\}^n$$ below Pr says how x is drawn: from this set. Nothing else is said, so each row is equally likely. Everybody tosses a coin.

**Answer:** A set of 8 rows; f says what comes out; x is drawn, all rows equally likely.

</details>

<details class="check" markdown="1">
<summary>Part (b): the plus in the circle</summary>

f is applied to it, so $$x^{\oplus i}$$ must again be a row of n digits. It is not a power. Guesses:

- *A:* the vote number i is turned round, 0 into 1 or 1 into 0.
- *B:* the vote number i is set to 1.
- *C:* i is added to the row.

C is dead at once: all votes for i = 5 would become numbers that are not 0 or 1. Now feed the majority of three, with i = 1.

*A:* When does the result change if vote 1 is turned? Exactly if the other two disagree: 01 or 10. That is 2 of 4 cases, *one half* ✓.

*B:* Setting vote 1 to 1 changes something only if it was 0 before *and* the others disagree. That is one quarter ✗.

**Answer:** x with the vote number i turned round. So $$\mathrm{Inf}_i$$ is the chance that this one vote decides. It is called the **influence** of the vote.

</details>

<details class="check" markdown="1">
<summary>Part (c): Luxembourg</summary>

With the bracket that is 1 if the thing in it is true:

$$\begin{aligned} f(x) = [\,&4x_1+4x_2+4x_3 \\[4pt] &+2x_4+2x_5+x_6\ge 12\,] \end{aligned}$$

Luxembourg, number 6, decides if the others together have exactly 11 votes. Then its one vote makes 12. But the others have only the votes 4, 4, 4, 2, 2. *These are even numbers, and a sum of even numbers is never 11.*

$$\mathrm{Inf}_6[f] = 0$$

{% include figure.html name="nt-council" caption="All sums that the five other countries can reach. None of them is 11, and only from 11 would one more vote lead to 12." %}

In fifteen years there could not be a single such vote in which it mattered how Luxembourg voted.

**Answer:** 0.

</details>

<details class="check" markdown="1">
<summary>Part (d): Belgium and Germany</summary>

*Belgium* has 2 votes. It decides if the others have 10 or 11. The others are 4, 4, 4, 2, 1. For 10: two of the fours and the 2, that is 3 ways. For 11: the same and the 1, again 3. That is 6 of $$2^5 = 32$$ cases.

$$\mathrm{Inf}_4 = \tfrac{6}{32} = \tfrac{3}{16}$$

*Germany* has 4. It decides if the others have 8, 9, 10 or 11. The others are 4, 4, 2, 2, 1.

- 8: both fours, or one four and both twos: 1 + 2 = 3.
- 9: the same three and the 1: 3.
- 10: both fours and one two: 2.
- 11: the same two and the 1: 2.

That is 10 of 32.

$$\mathrm{Inf}_1 = \tfrac{10}{32} = \tfrac{5}{16}$$

*Look at the proportions.* Germany has twice the votes of Belgium and only 5/3 of its influence. Four votes to two to one, and 5 to 3 to 0. **Votes are not influence.**

**Answer:** 3/16 and 5/16.

</details>

<details class="check" markdown="1">
<summary>Part (e): what the definition leaves out</summary>

It assumes that all countries vote independently of each other, each with one half for yes. Real countries make agreements, and they speak before they vote. A small country can convince others. And the definition speaks only of proposals of the Commission, for which 12 votes were enough. For other proposals there was a further condition, and for the most important questions all had to agree. There Luxembourg could stop everything.

So a value of 0 is a true statement about *the rule*, and only about the rule. It is still a serious one. By its votes per inhabitant Luxembourg looked like the best treated of the six.

**Answer:** Independent votes, equal chances, only the rule. It does not measure what a country can do outside the vote.

</details>

**Close.** Two signs were unknown, the plus in a circle and the small line below Pr. One printed example, "the majority of three gives 1/2", was enough to decide between the guesses. *And then the notation did its work.* It asked a question that a table of votes does not ask.

### Example 3: Off the usual path. The pins that nobody wanted

Frida builds wind pumps and needs steel pins of 8 millimetres. They fit if the diameter is between 7.90 and 8.10. In the data sheet of a maker it says:

> Diameter: N(8.00, 0.04), in mm.

Frida knows this sign. It is the bell curve from [lesson 14.8](/math/probability-and-statistics/the-normal-distribution-in-one-and-many-dimensions/), and in the bracket stand the mean and the variance.

**The wrong turn.** So the variance is 0.04, and the scatter is σ = √0.04 = 0.2 mm. The limits lie 0.10 on either side, half a σ. Outside of half a σ there are 62 per cent of a bell. *More than half of these pins do not fit!* Frida writes an angry mail and buys from somebody else at twice the price.

**What went wrong.** The maker's software writes the *scatter* in the second place, not the variance. Many programs do, and many books on statistics do not. With σ = 0.04 the limits are 2.5 σ away, and outside of that there are

$$2\cdot 0.0062 = 0.0124$$

*About one pin in 80.* The formula was right, the calculation was right, and the sign was known. It was just another author's sign.

{% include figure.html name="nt-pins" caption="Both readings of the same line. The dashed limits are 7.90 and 8.10. On the left most pins lie outside, on the right hardly any." %}

**How to notice.** There were two signs, and either would have been enough.

- *The unit.* It says "in mm". The scatter of a length is a length. Its variance is an area, in mm². A 0.04 in mm can only be the scatter. (Step 2: what kind of thing is it?)
- *Common sense.* A maker who throws away 62 per cent of the pins does not stay in business for long. **If your reading makes the author a fool, look at your reading first.**

**The right way.** Feed something that the author prints. On the same sheet there are ten measured pins: 7.97, 8.05, 8.01, 7.95, 8.02, 7.99, 8.04, 7.96, 8.06, 7.95. Their mean is 8.00, and their scatter is 0.042. That is the 0.04, and it is not 0.2. *This takes two minutes, and it is cheaper than an angry mail.*

**Close.** N(8.00, 0.04) can mean two things, and the sign itself does not say which. If you write a paper yourself, write N(8.00, 0.04²) or "with σ = 0.04 mm". It costs you one sign, and it saves every reader the two minutes.

## What people get wrong

**1. They skip the sign.** "It will become clear later." It does not, and three lines further on two more signs stand on this one. *How to notice:* you read the words between the formulas and not the formulas.

**2. They guess and do not test.** The first guess always fits the line on which it was made. *How to notice:* you have fed your guess to no second line.

**3. They take the habit of the last book with them.** A log, an N(5, 4), an x′. *How to notice:* a number comes out wrong by a factor of 2.3, 1.44 or by a square root. These are the traces of ln against $$\log_{10}$$, of ln against $$\log_2$$, and of variance against scatter.

**4. They calculate with a label.** $$x^{(2)}$$ is the second photograph and not a square, and $$x^{\oplus i}$$ is not a power. *How to notice:* what stands above is not a number, or it stands in a bracket. With a bare number, as in $$f^{-1}$$ or $$f^2$$, you do not notice it by looking. There only a printed value decides (Problem 4).

**5. They type the sign into a search engine and take the first answer.** The same plus in a circle means something else in each of four fields. *How to notice:* the page that you have found does not come from the same field as your paper. Search with the *name* of what you think it is.

**6. They ask for the meaning and never for the kind.** Then they add a list to a number, or look for the value of something that is a function. *How to notice:* you cannot say what comes out, a number or a table.

**7. They take a heavy line for a deep one.** Signs are short for what the author does often, and that may be quite simple. *How to notice:* you admire the formula. Put in n = 2 and look again.

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more. Write your answer down before you open the solution.

### Warm-up

**1.** Six lines for a juggler: 423, 633, 543, 52, 7333, 40.

- (a) Which of them can be juggled, and with how many balls?
- (b) Put the digits of 543 into an order that can be juggled.
- (c) Write 40 in longhand. What do you see?
- (d) Are 531, 315 and 153 three tricks or one?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Add the place to each digit, beginning with place 0, and look at the remainders.

| line | ends | remainders | works |
| --- | --- | --- | --- |
| 423 | 4, 3, 5 | 1, 0, 2 | yes |
| 633 | 6, 4, 5 | 0, 1, 2 | yes |
| 543 | 5, 5, 5 | 2, 2, 2 | no |
| 52 | 5, 3 | 1, 1 | no |
| 7333 | 7, 4, 5, 6 | 3, 0, 1, 2 | yes |
| 40 | 4, 1 | 0, 1 | yes |

The averages are 3 for 423, 4 for 633, 4 for 7333 and 2 for 40. With 52 one need not calculate any ends: its average is 3.5.

(b) 534: the ends are 5, 4, 6 with the remainders 2, 1, 0 ✓. Four balls. (453 and 345 are the same trick, begun elsewhere.)

(c) At the even beats the right hand throws straight up, and the ball comes back to it. At the odd beats the left hand is empty. *Two balls in one hand, and the other hand in the pocket.*

(d) One. The digits are repeated for ever: … 5 3 1 5 3 1 5 …, and it does not matter where one begins to write.

**Check.** For (d): the ends of 153 are 1, 6, 5 with the remainders 1, 0, 2 ✓, and of 315 they are 3, 2, 7 with 0, 2, 1 ✓.

**Answer:** (a) 423 with 3, 633 with 4, 7333 with 4, 40 with 2. (b) 534. (c) Two balls in one hand. (d) One.

</details>

**2.** A is a table with 3 rows and 4 columns, x a list of 4 numbers, y a list of 3 numbers, and X a number that depends on chance. Say for each sign what kind of thing it is: number, list, table, set, function or claim.

- (a) $$Ax$$ and $$y^TAx$$ and $$y\,x^T$$
- (b) $$\max_i x_i$$ and $$\arg\max_i x_i$$
- (c) $$Ax = y$$ and $$\{x : Ax = y\}$$ and $$x\mapsto Ax$$
- (d) $$P(X>2)$$ and $$X>2$$
- (e) Which of these cannot be right, whatever they mean? $$\lVert Ax\rVert = y$$; $$A + x$$; $$\lVert y - Ax\rVert < 0.1$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$Ax$$ is a list of 3. $$y^TAx$$ is a number: a list of 3 written as a row, times a list of 3 written as a column. $$y\,x^T$$ is a table with 3 rows and 4 columns, all products.

(b) $$\max_i x_i$$ is a number, the largest value. $$\arg\max_i x_i$$ is one of the numbers 1 to 4: a *place*. For x = (5, 9, 2, 7) the first is 9 and the second 2.

(c) A claim, which is true or false. The set of all lists for which it is true. A function that takes a list of 4 and gives a list of 3. *Three thoughts, made of almost the same signs.*

(d) A number between 0 and 1. Inside of P stands a claim about X, which chance makes true or false.

(e) The first: a size is a number, and y is a list. The second: a table and a list cannot be added place by place. (Some programs do it all the same, by a rule of their own.) The third is a good claim: "the two lists hardly differ".

**Check.** For $$y^TAx$$ write the sizes in a row: 1 × 3, 3 × 4, 4 × 1. Neighbours agree, and 1 × 1 is left ✓.

**Answer:** (a) List, number, table. (b) Number, place. (c) Claim, set, function. (d) Number, claim. (e) The first two.

</details>

**3.** The upright line has at least seven jobs. What does it say here, and what is the value (or is it true)?

- (a) $$\lvert -3\rvert$$
- (b) $$\lvert\{2, 3, 5, 7\}\rvert$$
- (c) $$\lvert A\rvert$$ for the table A with the rows (1, 2) and (3, 4)
- (d) $$\lvert 3+4i\rvert$$
- (e) $$3 \mid 12$$
- (f) $$\{\,n : 1\le n\le 20,\ 7 \mid n\,\}$$, read with a colon, and the same with a line in place of the colon
- (g) $$P(\text{rain}\mid\text{cloud})$$
- (h) $$x^2\Big\vert_1^3$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The distance from zero: 3.

(b) How many things are in the set: 4.

(c) The determinant: 1 · 4 − 2 · 3 = −2. *It can be negative.* So it is not a size, although it looks like one.

(d) The length of the arrow: $$\sqrt{9+16} = 5$$.

(e) "3 divides 12". A claim, and it is true.

(f) "All n from 1 to 20 that are divisible by 7": 7 and 14. With a line it would be $$\{\,n \mid \dots\ 7\mid n\,\}$$. The first line says "for which", the second "divides". *That is why many authors take the colon.*

(g) "if one knows that": the chance of rain on a cloudy day. No value is given.

(h) "at 3 minus at 1": 9 − 1 = 8.

**Check.** In each case the *kind* of what stands inside or beside it has decided: a number, a set, a table, an arrow, two whole numbers, two events, a function with two limits.

**Answer:** 3; 4; −2; 5; true; 7 and 14; the chance of rain given cloud; 8.

</details>

**4.** Let f(x) = 2x + 6. A small −1 or 2 above a sign can be a power or a label. Decide by the number that stands in the text.

- (a) "$$f^{-1}(10) = 2$$"
- (b) "$$f(10)^{-1} = 1/26$$"
- (c) "$$f^2(1) = 22$$"
- (d) "$$f^2(1) = 64$$"
- (e) "$$\sin^{-1}(0.5) = 30^\circ$$" and "$$\sin^2 30^\circ = 0.25$$" in the same book.
- (f) "$$x^{(2)} = 7.1$$, while $$x^{(1)} = 5.2$$"

<details class="check" markdown="1">
<summary>Solution</summary>

(a) f(2) = 10. So $$f^{-1}$$ is the function that goes back ([lesson 3.5](/math/functions/inverse-functions/)). 1/f(10) would be 1/26.

(b) f(10) = 26. Here the −1 stands behind the finished value and is a power.

(c) f(1) = 8 and f(8) = 22. *Apply twice.*

(d) 8 · 8 = 64. *Square the value.* Both ways of writing exist, and a careful author says which one is meant.

(e) sin 30° = 0.5. So the −1 goes back, and the 2 squares: 0.5² = 0.25. *The same place, two jobs, one book.* It is a bad habit two hundred years old, and you will not get rid of it.

(f) If it were a square, 7.1 would have to be a square of something called x, and 5.2 would be that x. But 5.2² = 27. So these are labels: the second and the first measurement.

**Check.** For (a): f(2) = 4 + 6 = 10 ✓. For (c): 2 · 8 + 6 = 22 ✓.

**Answer:** (a) The way back. (b) One over. (c) Twice. (d) Squared. (e) Back, and squared. (f) Labels.

</details>

**5.** Four lines from a page: "3 ∧ 5 = 3", "3 ∨ 5 = 5", "4⁺ = 4", "(−2)⁺ = 0".

- (a) What do the signs mean?
- (b) Further down it says: "Every number is $$x = x^+ - x^-$$." What is $$x^-$$? And what is $$x^+ + x^-$$?
- (c) Prove: $$a\wedge b + a\vee b = a + b$$.
- (d) An insurance pays $$(X-500)^+\wedge 10{,}000$$ euros for a damage X. How much for X = 300, 2,000 and 20,000? Say the rule in words.
- (e) In logic ∧ means "and", and ∨ means "or". Is that an accident?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ∧ takes the smaller one, ∨ the larger one. (The guess "∧ takes the first one, ∨ the second" fits too, and it even passes (c), for the first plus the second is a + b as well. Look for a line like "5 ∧ 3 = 3". Or use (e): "true and false" is 1 ∧ 0. It must be 0, and the first one would be 1.) The small plus: x if it is positive, otherwise 0.

(b) For x = 4: 4 = 4 − $$x^-$$, so $$x^-$$ = 0. For x = −2: −2 = 0 − $$x^-$$, so $$x^-$$ = 2. It is *minus x if x is negative, otherwise 0*, and never negative itself. The sum is $$\lvert x\rvert$$: 4 and 2.

(c) One of the two numbers is the smaller one, and the other the larger one (or they are equal). So on the left stand the same two numbers as on the right, perhaps in another order.

(d) 300: 300 − 500 is negative, so 0. 2,000: 1,500. 20,000: 19,500, but at most 10,000. In words: *you pay the first 500 yourself, and the insurance pays the rest, at most 10,000.* One line of signs in place of two paragraphs.

(e) No. Write 1 for true and 0 for false. "A and B" is true only if both are 1, and that is the smaller of the two. "A or B" is the larger.

**Check.** (c) for 3 and 5: 3 + 5 = 8 ✓. (e): 1 ∧ 0 = 0, and "true and false" is false ✓.

**Answer:** (a) Smaller, larger, the positive part. (b) The negative part; $$\lvert x\rvert$$. (d) 0, 1,500, 10,000. (e) No, it is the same with 0 and 1.

</details>

### In the wild

**6.** Nele reads tables of physics. There it says: "m = 12.48(3) g", and in the picture beside it a bar goes from 12.45 to 12.51. Further down: "length 0.450(12) m" with a bar from 0.438 to 0.462.

- (a) What does the bracket mean?
- (b) Write in the same way: 2.7183 ± 0.0004, and 150 ± 20 with the last digit of 150 not certain at all.
- (c) The constant of gravity is given as $$6.674\,30(15)\cdot 10^{-11}$$. By how much is it uncertain, in per cent? And the speed of light is given as 299,792,458 m/s without a bracket. Did somebody forget it?
- (d) Two groups measure g in the same cellar, in m/s², and find 9.8112(4) and 9.8127(9). Do they contradict each other?
- (e) Nele's program reads "12.48(3)" from a file and makes 37.44 of it. What has happened?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A sign that everybody in the field knows. The key is in the pictures.

(a) 12.48 ± 0.03: from 12.45 to 12.51 ✓. And 0.450 ± 0.012 ✓. *The bracket gives the uncertainty, counted in the last digits.* A bracket with two digits stands under the last two.

(b) 2.7183(4). For 150 ± 20 write 1.5(2) · 10², so that no digit is printed that nobody knows.

(c) 0.00015 of 6.6743 are 0.000022, so 0.0022 per cent. (That is much for a constant of nature. Others are known a million times better.) The speed of light has no uncertainty: since 1983 the metre is *defined* by it. No bracket is information, too.

(d) The difference is 0.0015. Its uncertainty is $$\sqrt{0.0004^2+0.0009^2} = 0.00098$$. That is 1.5 times the uncertainty, and that happens often by chance ([lesson 14.12](/math/probability-and-statistics/confidence-intervals-and-error-bars/)). No contradiction.

(e) 12.48 · 3 = 37.44. The program took the bracket for a multiplication. *It guessed and did not test.*

**Check.** For (b): 1.5(2) means from 1.3 to 1.7, times 100 is 130 to 170 ✓.

**Answer:** (a) The uncertainty in the last digits. (b) 2.7183(4), 1.5(2) · 10². (c) 0.0022 per cent; no, it is exact. (d) No. (e) It multiplied.

</details>

**7.** Rasmus reads studies about learning. In four of them it says:

- Study 1, 40 students in 2 groups: "t(38) = 2.10, p = .042"
- Study 2, 26 students in 2 groups: "t(24) = 2.50, p = .020"
- Study 3, 60 students in 3 groups: "F(2, 57) = 4.21, p = .020"
- Study 4: "F(3, 76) = 1.10, p = .354"

Parts:

- (a) What do the numbers in the brackets count? Find the rule from the first three.
- (b) How many groups and how many students did Study 4 have?
- (c) Study 1 adds: "d = 0.66". Rasmus guesses that d is the difference of the two means, divided by the scatter. For two groups of 20 this is $$t\cdot\sqrt{2/20}$$. Is the guess right?
- (d) For F(2, m) there is a short formula: $$p = (1 + 2F/m)^{-m/2}$$. Check Study 3.
- (e) In a fifth study it says "t(38) = 2.10, p = .021". What has the author probably done?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Three lines with a known content, and one without. That is a key and a lock.

(a) 38 = 40 − 2 and 24 = 26 − 2: students minus groups. In F(2, 57) the second number is 60 − 3 = 57, again students minus groups. The first is 3 − 1: groups minus one. (The letters say which test it was. What stands in the brackets are the *degrees of freedom*: how many values are still free after the means have been calculated.)

(b) Groups minus one is 3, so 4 groups. Students minus 4 is 76, so 80 students.

(c) $$2.10\cdot\sqrt{0.1} = 0.664$$ ✓. So d says how *large* the effect is, two thirds of a scatter, and p only says how surprising it is.

(d) $$(1 + 8.42/57)^{-28.5} = 1.1477^{-28.5} = 0.0197$$ ✓.

(e) .021 is half of .042. The author has counted only one side: the chance of a difference *in this direction*. That is allowed if it was planned before. If it is not said, it is a silent halving, and one should ask.

**Check.** With one group more in Study 4, 5 groups and 80 students, it would be F(4, 75), so the two numbers fix both unknowns ✓.

**Answer:** (a) Students minus groups; before it groups minus one. (b) 4 and 80. (c) Yes. (d) 0.0197. (e) Tested on one side only.

</details>

**8.** In a second-hand shop Ollie buys a cube with 3 × 3 × 3 coloured pieces. On a note it says: "R U R′ U′. Six times, and all is as before." The box explains only: "R: turn the right face a quarter turn clockwise. U: the same with the upper face."

- (a) R four times leads back to the beginning. What could R′ mean? Give two guesses, and say how one test with the cube decides between them.
- (b) The note is read from left to right. In which order would $$f\circ g\circ h$$ be read? Why is this a trap?
- (c) Which row of letters undoes R U R′ U′?
- (d) Ollie looks closely. After one round three edge pieces have changed places in a ring, and the corners have changed places in two pairs. When the corners are back at their places after two rounds, they are twisted by a third of a turn. After how many rounds is every edge right, every corner in its place, and every corner right?
- (e) What would R U alone do? "It needs 105 rounds." Which three numbers could the lengths of the rings have been, if 105 is the first round at which all is right?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A notation for doing things one after the other. So ask: which order, and how does one go back?

(a) *Guess A:* R backwards, a quarter turn against the clock. *Guess B:* another face, the left one, for example. Do R and then R′. With A the cube is as before. With B it is not. (It is A.) The test also shows the sense of the prime here: neither a slope nor another x, but *undo*.

(b) From right to left: first h, then g, then f ([lesson 3.4](/math/functions/composing-functions/)). Whoever reads the note like this turns U′ first and gets something else. *Two notations for the same thought, with opposite directions.*

(c) Undo the last one first: U R U′ R′. (U′ is undone by U, R′ by R, and so on.) Not U′ R′ U R.

(d) The edges are right after every 3rd round. The corners are in their places after every 2nd round. The twist of a third needs three such double rounds, so the corners are quite right after every 6th. All together: the first number that is divisible by 3 and by 6, *six* ✓.

(e) 105 = 3 · 5 · 7. Rings of 3, 5 and 7, for example. It is the least common multiple. (In fact seven edge pieces run in a ring and five corners in another, and the corners are twisted by thirds.)

**Check.** For (c) write both rows one after the other: R U R′ U′ U R U′ R′. In the middle U′ U does nothing and falls out. Then R′ R stands in the middle and falls out, then U U′, then R R′. Nothing is left ✓. (It is as with socks and shoes: the shoes went on last, so they come off first.)

**Answer:** (a) Backwards, or another face; do R, then R′. (b) From the right. (c) U R U′ R′. (d) 3, 2, 6. (e) 3, 5, 7.

</details>

**9.** Willa learns to fly. At the airfield a sheet hangs on the wall with an old weather report and its translation.

> 120950Z 26008KT 9999 FEW040 18/09 Q1021
>
> *The 12th, 9:50 world time. Wind from 260 degrees with 8 knots. Visibility 10 km or more. A few clouds at 4,000 feet. 18 degrees, dew point 9. Air pressure 1021.*

Today's report is not translated: "311420Z 24015G28KT 3000 RA BKN012 03/M01 Q0998".

- (a) Translate what you can by comparing. Which signs are new?
- (b) What could M01 be? The dew point is never above the temperature.
- (c) What could G28 be? The author of the report could have written a second wind, but wrote it into the same word.
- (d) The runway has the number 29. It points to 290 degrees. How strong is the wind across it, for 15 and for 28 knots?
- (e) Willa's small aeroplane may land with at most 15 knots from the side. Willa has skipped the G28: "I will ask later." What follows?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The old report is the stone with two languages. Lay the lines under each other.

(a) The 31st, 14:20. Wind from 240 degrees with 15 knots. Visibility 3,000 metres. Something, RA. Clouds of another kind, BKN, at 1,200 feet. 3 degrees, dew point M01. Pressure 998. New are G28, RA, BKN and M.

RA is rain. BKN says how much of the sky is covered: "broken", more than half. For these two one has to look in the list. *Comparison has its limits, and it shows you exactly what to look up.*

(b) Not +1 with a letter for nothing: then the M would not be needed, as 18/09 shows. M is *minus*: −1 degree. (The sign − was taken already. Before the rain it means "light".)

(c) Gusts: 15 knots on average, and up to 28 in between.

(d) The wind comes from 240 degrees and the runway points to 290, so the angle is 50 degrees. Across: 15 · sin 50° = 11.5 knots and 28 · sin 50° = 21.4 knots.

(e) With the average alone it would be allowed: 11.5 is less than 15. With the gusts it is not: 21.4. **The sign that one skips is not always the unimportant one.** Willa stays on the ground.

**Check.** If the wind came along the runway, from 290, the part across would be 28 · sin 0° = 0 ✓.

**Answer:** (a) New: G28, RA, BKN, M. (b) Minus 1. (c) Gusts up to 28. (d) 11.5 and 21.4 knots. (e) A landing beyond the limit.

</details>

**10.** Sanne collects sentences with "log" and no base.

- (a) "A concentration of 0.001 has the pH value −log c = 3."
- (b) "Among a million sorted entries one needs log n = 20 steps."
- (c) "A model that chooses blindly among 50,000 words has the loss −log p = 10.8."
- (d) Paper A gives its model a loss of 2.10 "per letter", Paper B gives another one 3.03 "bits per letter". Which one is better?
- (e) "The method needs O(log n) steps." Which base?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The same sign in five fields. Each sentence prints the number that decides.

(a) 0.001 = 10⁻³. Base 10. Chemists have used it since the time of printed tables.

(b) $$2^{20} = 1{,}048{,}576$$. Base 2: each step halves.

(c) ln 50,000 = 10.8 ✓, while $$\log_2$$ gives 15.6 and $$\log_{10}$$ gives 4.7. Base e.

(d) Paper A does not say its unit. "Bits" says that B took the base 2. If A took the base e, its loss in bits is 2.10/ln 2 = 3.03. *Then both models are equally good*, and the smaller number is only another unit. (If A also took the base 2, A is better. Look for a line like (c).)

(e) None is needed. Another base changes the logarithm only by a fixed factor, and O swallows fixed factors ([lesson 4.4](/math/exponentials-and-logarithms/laws-of-logarithms/)). *Here the author has not forgotten anything.*

**Check.** In (d): $$2^{3.03} = 8.17$$ and $$e^{2.10} = 8.17$$. Both models are as unsure as if they chose among about 8 letters ✓.

**Answer:** (a) 10. (b) 2. (c) e. (d) Equally good, if A used ln. (e) Any.

</details>

### Stretch

**11.** On a page you read: $$5^{\underline 2} = 20$$, $$5^{\underline 3} = 60$$, $$7^{\underline 2} = 42$$, $$3^{\underline 4} = 0$$.

- (a) What does the line under the exponent mean? Test your guess with the last one.
- (b) Show: $$(x+1)^{\underline 2} - x^{\underline 2} = 2x$$. And in general $$(x+1)^{\underline m} - x^{\underline m} = m\,x^{\underline{m-1}}$$. What does this remind you of?
- (c) Conclude: $$0^{\underline m} + 1^{\underline m} + \dots + (n-1)^{\underline m} = \frac{n^{\underline{m+1}}}{m+1}$$.
- (d) $$k^2 = k^{\underline 2} + k^{\underline 1}$$. Find 1 + 4 + 9 + … + 81 without adding up.
- (e) Check $$k^3 = k^{\underline 3} + 3k^{\underline 2} + k^{\underline 1}$$, and find 1 + 8 + 27 + … + 729.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 20 = 5 · 4, 60 = 5 · 4 · 3, 42 = 7 · 6. A power whose factors *fall by one each time*. And 3 · 2 · 1 · 0 = 0 ✓. It is called a **falling power** and read "5 to the 3 falling".

(b) (x + 1)x − x(x − 1) = x · 2. In general both terms contain the factors x, x − 1, …, x − m + 2, and these are $$x^{\underline{m-1}}$$. The first term has (x + 1) in addition, the second (x − m + 1). The difference of the two is m. *It is the rule for the slope of a power* ([lesson 9.3](/math/differential-calculus/powers-multiples-and-sums/)), for steps of length 1.

(c) Divide (b) by m + 1, with m + 1 in place of m: $$k^{\underline m}$$ is the step of $$k^{\underline{m+1}}/(m+1)$$ from k to k + 1. Add these steps from k = 0 to n − 1. Everything between falls out, and $$n^{\underline{m+1}}/(m+1)$$ minus 0 is left.

(d) With n = 10: $$\frac{10\cdot 9\cdot 8}{3} + \frac{10\cdot 9}{2} = 240 + 45 = 285$$.

(e) k(k − 1)(k − 2) + 3k(k − 1) + k = k³ − 3k² + 2k + 3k² − 3k + k = k³ ✓. The sum: $$\frac{10\cdot 9\cdot 8\cdot 7}{4} + 3\cdot\frac{10\cdot 9\cdot 8}{3} + \frac{10\cdot 9}{2}$$ = 1,260 + 720 + 45 = 2,025.

*With the ordinary power such sums are hard work. With another sign for almost the same thing they are one line.* The coefficients 1, 3, 1 have a meaning. You will meet them in the paper below.

**Check.** 2,025 = 45², the square of 1 + 2 + … + 9 ✓.

**Answer:** (a) Falling factors. (b) The slope of a power. (d) 285. (e) 2,025.

</details>

**12.** New tricks from old ones. Take two neighbours a, b in a trick and write b + 1, a − 1 in their place (if a is at least 1). The last and the first digit are neighbours, too.

- (a) Begin with 333 and change the first two digits, then the last two, then the first two.
- (b) Why can the new row be juggled if the old one could? Look at the ends of the two throws.
- (c) Do the same three steps with 555. How many balls does the result need?
- (d) What does the step do to the sum of the digits?
- (e) Show: every trick comes from a row of equal digits in this way. (Go backwards. As long as the digits are not all equal, there is a digit that is larger than its right neighbour. Then what happens to the sum of the squares?)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 333, then 4 2 3, then from 2, 3: 4 4 1, then from 4, 4: 5 3 1. *From the pattern that Tibor can do to 441 and 531, in three steps.*

{% include figure.html name="nt-swap" caption="Two throws exchange the places where they end. Nobody else notices it." %}

(b) a at place i ends at i + a, and b at i + 1 ends at i + 1 + b. The new ones: b + 1 at place i ends at i + b + 1, and a − 1 at i + 1 ends at i + a. *The same two ends, exchanged.* So the remainders are the same as before, and all are still different.

(c) 5 5 5, 6 4 5, 6 6 3, 7 5 3. The average is still 5: five balls.

(d) It stays: b + 1 + a − 1 = a + b. So the average stays, as it must, for no ball has been added.

(e) Let a be larger than its right neighbour b. a = b + 1 is impossible, for then both throws would end at the same beat. So a is at least b + 2. After the step the squares have changed by (b + 1)² + (a − 1)² − a² − b² = −2(a − b − 1), and that is negative. *The sum of the squares is a number that can only fall* ([lesson 19.6](/math/discrete-mathematics/analysing-an-algorithm/)), so it ends. It ends only when no digit is larger than its right neighbour. All round the ring that means: all are equal. And the step is its own way back: do it twice at the same place, and a, b becomes b + 1, a − 1 and then a, b.

**Check.** 441 to 531: the ends of 4, 4 at the places 0, 1 are 4 and 5. The ends of 5, 3 are 5 and 4 ✓.

**Answer:** (a) 423, 441, 531. (b) The ends are only exchanged. (c) 753 with five balls. (d) Nothing. (e) The sum of the squares falls until all digits are equal.

</details>

**13.** How many tricks are there? Count rows of n digits for b balls. (531 and 315 count as two rows. A digit may be larger than 9.)

- (a) n = 2. Show that every row with the sum 2b can be juggled. How many are there?
- (b) n = 3, b = 1. Find all.
- (c) Write the results for b = 1 and n = 1, 2, 3 and for b = 2 and n = 1, 2 into a small table. Guess a formula with powers.
- (d) Prove it. Order the balls by when they come down next. At each beat there are b + 1 possibilities: no ball comes down, or the first ball comes down and is thrown so that it is now the 1st, 2nd, …, b-th to come down.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The digits are a and 2b − a. The ends are a and 1 + 2b − a. Their difference is 2a − 2b − 1, an odd number, so on division by 2 they have different remainders ✓. a may be 0, 1, …, 2b. That makes 2b + 1.

(b) The sum is 3. 111; 300, 030, 003; 120, 201, 012. The rows 210, 102, 021 fail: for 210 the ends are 2, 2, 2. So there are 7.

(c)

| balls | n = 1 | n = 2 | n = 3 |
| --- | --- | --- | --- |
| b = 1 | 1 | 3 | 7 |
| b = 2 | 1 | 5 | 19 |

1, 3, 7 are 2 − 1, 4 − 1, 8 − 1. 1, 5 are 3 − 2, 9 − 4. The guess is $$(b+1)^n - b^n$$. For b = 2 and n = 3 that gives 27 − 8 = 19.

(d) Make n such choices, one per beat, and repeat them for ever. Then it is fixed when each ball comes down, so each throw has its number. The other way round, a trick tells you the choice at each beat. So there are as many rows as there are lists of n choices: $$(b+1)^n$$. But not all of them need b balls. If the choice "thrown to the b-th place" never occurs, then the last ball never comes down. It hangs in the air for ever and is not there at all. And if the choice does occur? Then in every round one ball goes to the very end, and all the others move up by one place. No ball ever moves back except by its own throw. So each of them comes down at last, and all b are in play. These lists are the tricks with at most b − 1 balls, and there are $$b^n$$. Take them away:

$$(b+1)^n - b^n$$

*Three balls and three throws: 64 − 27 = 37.*

**Check.** b = 1, n = 3: 8 − 1 = 7, as counted by hand ✓. And (a): $$(b+1)^2 - b^2 = 2b+1$$ ✓.

**Answer:** (a) 2b + 1. (b) 7. (c), (d) $$(b+1)^n - b^n$$.

</details>

## In a paper

Donald E. Knuth, "Two Notes on Notation", *American Mathematical Monthly*, volume 99, 1992, pages 403 to 422. We read the version that the author put on the internet in May 1992.

**The task.** Most papers want you to believe a theorem. This one wants you to write differently. The author had taught a class for many years and noticed that two small signs made everything easier. The first one comes from Kenneth Iverson, who used it in 1962. The paper opens its case like this:

> Mathematical notation evolves like all languages do. As new experiments are made, we sometimes witness the survival of the fittest, sometimes the survival of the most familiar.

And it names its goal without any shyness: "I hope that within five years everybody will be able to use these notations in published papers without needing to explain what they mean."

**The idea.** *The first sign*, the **Iverson bracket**, you know already. Put a claim in square brackets. The bracket is 1 if the claim is true, and 0 if it is false. That is all. What is it good for? It brings the conditions of a sum *up from below*. In place of

$$\sum_{1\le k\le n,\ k\text{ odd}} f(k)$$

one writes

$$\sum_k f(k)\,[1\le k\le n]\,[k\text{ odd}]$$

Below the Σ the conditions are words, and one can only look at them. On the line they are *numbers*, and one can calculate with them: multiply, exchange, take them apart.

*The second sign* is for two families of numbers that come up again and again in counting. They are called **Stirling numbers**, and each author had another letter for them. Knuth writes them like $$\tbinom nk$$, only with other brackets:

- $$\left[{n \atop k}\right]$$ is the number of ways to arrange n things in k rings,
- $$\left\{ {n \atop k}\right\}$$ is the number of ways to divide n things into k heaps, none of them empty.

Rings are often written in square brackets and sets in curly ones. *So the sign reminds you of its meaning.*

**Count along.** Four things 1, 2, 3, 4 into two heaps: one thing alone, that is 4 ways. Or two and two: 1 with 2, with 3, or with 4, that is 3 ways. Together $$\left\{ {4 \atop 2}\right\} = 7$$. In two rings: if one thing is alone, the other three form a ring, and that goes in two directions, so 4 · 2 = 8. Two and two: 3. Together $$\left[{4 \atop 2}\right] = 11$$ ✓. The paper prints both lists.

For larger numbers there is a rule for each. Where can the last thing go, number n + 1? *Heaps:* into one of the k heaps that are there already, or alone. *Rings:* behind any of the n things that already sit in rings, or alone.

$$\begin{aligned} \left\{ {n+1 \atop k}\right\} &= k\left\{ {n \atop k}\right\} + \left\{ {n \atop k-1}\right\} \\[4pt] \left[{n+1 \atop k}\right] &= n\left[{n \atop k}\right] + \left[{n \atop k-1}\right] \end{aligned}$$

**Work it.** Five steps. Do each one before you open it.

- (a) Iverson's first example was $$[x>0]-[x<0]$$. What is it for x = 5, 0 and −3? And the paper writes $$[k\text{ even}] = \sum_m [k=2m]$$, where m runs over all whole numbers. Why is this right, for k = 6 and for k = 7?
- (b) "I used to have trouble understanding and/or explaining why" one may exchange the order here: $$\sum_{j=1}^{n}\sum_{k=1}^{j} f(j,k)$$. Write both conditions on the line, find the sum in the other order, and test it with n = 3 and f = j · k.
- (c) lg means the logarithm to the base 2. The paper shows with brackets that $$\sum_{k\ge 1}\tbinom{n}{\lfloor \lg k\rfloor} = 3^n$$. Test it for n = 2. Then find the reason: how many k have $$\lfloor\lg k\rfloor = m$$?
- (d) Calculate $$\left\{ {5 \atop 2}\right\}$$ and $$\left[{5 \atop 2}\right]$$ with the two rules. Then look back at Problem 11 (e). Where did the coefficients 1, 3, 1 come from?
- (e) On page 12 the paper defines $$C_k(n)$$ as the "sums of products of combinations of the numbers {1, 2, …, n} taken k at a time", each number used at most once, and gives an example: $$C_4(4) = 1\cdot2\cdot3+1\cdot2\cdot4+1\cdot3\cdot4+2\cdot3\cdot4 = 50$$. Feed the definition. Then compare with the formula printed below it, $$C_k(n) = \left[{n+1 \atop n+1-k}\right]$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1 − 0 = 1; 0 − 0 = 0; 0 − 1 = −1. The sign of x. For k = 6 exactly one of the brackets is 1, the one with m = 3. For k = 7 none is. *At most one bracket can be 1*, for there is at most one m with k = 2m. So the sum is 1 or 0, as it should be.

(b) $$[1\le j\le n]\,[1\le k\le j]$$ is the same as $$[1\le k\le j\le n]$$, and that is the same as $$[1\le k\le n]\,[k\le j\le n]$$. So

$$\sum_{j=1}^{n}\sum_{k=1}^{j} f(j,k) = \sum_{k=1}^{n}\sum_{j=k}^{n} f(j,k)$$

{% include figure.html name="nt-pairs" caption="All pairs with k at most j. The same dots, once collected by columns and once by rows." %}

Test: first by j: 1 · 1 + 2 · (1 + 2) + 3 · (1 + 2 + 3) = 1 + 6 + 18 = 25. Then by k: 1 · (1 + 2 + 3) + 2 · (2 + 3) + 3 · 3 = 6 + 10 + 9 = 25 ✓.

(c) k = 1: $$\tbinom20 = 1$$. k = 2, 3: $$\tbinom21 = 2$$ each. k = 4, 5, 6, 7: $$\tbinom22 = 1$$ each. From k = 8 on it is 0. The sum is 1 + 4 + 4 = 9 = 3² ✓. In general $$\lfloor\lg k\rfloor = m$$ for the k from $$2^m$$ to $$2^{m+1}-1$$, and these are $$2^m$$ numbers. So the sum is $$\sum_m\tbinom nm 2^m = (1+2)^n$$ by the binomial theorem ([lesson 5.8](/math/advanced-algebra/binomial-theorem/)).

(d) $$\left\{ {5 \atop 2}\right\} = 2\cdot 7 + \left\{ {4 \atop 1}\right\} = 14 + 1 = 15$$. $$\left[{5 \atop 2}\right] = 4\cdot 11 + \left[{4 \atop 1}\right] = 44 + 6 = 50$$, for four things in *one* ring can be arranged in 3! = 6 ways. The coefficients of $$k^3$$ in Problem 11 were 1, 3, 1, and these are $$\left\{ {3 \atop 3}\right\}, \left\{ {3 \atop 2}\right\}, \left\{ {3 \atop 1}\right\}$$: three things in three heaps, in two, in one. The paper has this for every power: $$z^n = \sum_k\left\{ {n \atop k}\right\}z^{\underline k}$$. *That is why Stirling looked at these numbers at all, in 1730.*

(e) Four of the numbers 1, 2, 3, 4 at a time: there is only one product, 1 · 2 · 3 · 4 = 24. What stands there are the products of *three* at a time: 6 + 8 + 12 + 24 = 50. So it should be $$C_3(4)$$. The formula agrees: for k = 3 and n = 4 it is $$\left[{5 \atop 2}\right]$$, and that is 50 ✓, as you found in (d). *A slip of one small digit, in a paper on notation, by the most careful of authors.* (It stands in the version on the internet. Whether it is in the printed one as well, we have not checked.)

**Check.** The next line of the paper, $$\Gamma_3(3) = 90$$, with repetitions allowed: it lists ten products of three numbers, and 3 is right there ✓.

**Answer:** (a) 1, 0, −1; at most one bracket is 1. (b) j from k to n; 25. (c) 9; there are $$2^m$$. (d) 15 and 50; heaps of three things. (e) It must be $$C_3(4)$$.

</details>

**What came out.** Within five years? Not quite. Iverson's bracket is at home today wherever algorithms are analysed, and in many papers on learning machines, often as a bold 1 with the claim behind it, as in Example 1. But most authors still spend half a sentence on it, to be safe. The brackets for the Stirling numbers have friends and rivals to this day. *A notation is not voted on. It wins if others copy it.*

**Read closely.** Three things.

*First, why the brackets are square.* Out of the class had come a book, *Concrete Mathematics*, which Knuth wrote with Ronald Graham and Oren Patashnik. In its first edition the brackets were round, as Iverson had them. After some time this took its revenge: "the statements had been clear to me when I wrote them down, but they looked confusing when I came back to them several months later." And then: "A computer could readily parse each expression, but good notation must be engineered for human beings." Whoever has read a formula of their own after half a year knows what is meant.

*Second, every short form has a dark corner.* The sum of all 1/p over the primes p up to x becomes $$\sum_p [p\text{ prime}]\,[p\le x]/p$$. Now p runs over *all* whole numbers, and for p = 0 it says 0/0. The author sees it and makes a rule: a false bracket is a "very strong 0", so strong that it wipes out whatever stands beside it, even something that has no value. *The paper does not hide the place where its idea limps. It puts a bandage on it and tells you.*

*Third, what a sign can hide and show.* The two families of Stirling numbers are really one. If one lets n and k be negative, the table of the one continues into the table of the other, reflected. This had been known, and it had been forgotten, "primarily because previous notations for Stirling numbers made it impossible to state the identity in such a memorable form". In the new signs it is a line that one does not forget:

$$\left\{ {n \atop k}\right\} = \left[{-k \atop -n}\right]$$

**Four things for a reader.**

- Ask of a new sign what it makes easy. The author has suffered from something before inventing it. Usually it stands in the introduction.
- Work the printed example yourself, even if it looks too simple. It tests your reading. Now and then it tests the paper.
- If a formula with a new sign refuses to stay in your head, write its smallest case beside it.
- If you write yourself: explain each sign in half a sentence at the place where it first appears. It is the cheapest kindness in science.

## In code

Optional. Nothing later depends on it.

The program knows the two rules of the juggler. It finds the ends of a row, looks whether the remainders are different, and takes the average. At the end it counts all rows with b balls and n throws and compares the number with the formula of Problem 13.

```python
"""Decide which rows of digits can be juggled, and with how many balls."""


def ends(row):
    """The beat at which each throw comes down, for the first round."""
    return [beat + throw for beat, throw in enumerate(row)]


def works(row):
    """True if all ends have different remainders on division by n."""
    n = len(row)
    return len({end % n for end in ends(row)}) == n


def rows(n, total):
    """All rows of n digits, 0 or more, with the given sum."""
    if n == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in rows(n - 1, total - first):
            yield (first, *rest)


def report(text):
    row = [int(c) for c in text]
    n = len(row)
    average = sum(row) / n
    verdict = f"{average:g} balls" if works(row) else "impossible"
    print(f"{text:>6}  ends {str(ends(row)):16} {average:4.2f}  {verdict}")


if __name__ == "__main__":
    print("the slip:")
    for text in ("3", "51", "531", "441", "432", "97531"):
        report(text)
    print("Problem 1:")
    for text in ("423", "633", "543", "534", "52", "7333", "40"):
        report(text)
    print("how many rows can be juggled, and (b + 1)^n - b^n:")
    for b in (1, 2, 3):
        for n in (1, 2, 3, 4):
            good = sum(works(row) for row in rows(n, b * n))
            print(f"  b = {b}, n = {n}: {good:4d} {(b + 1)**n - b**n:4d}")
```

It prints:

```text
the slip:
     3  ends [3]              3.00  3 balls
    51  ends [5, 2]           3.00  3 balls
   531  ends [5, 4, 3]        3.00  3 balls
   441  ends [4, 5, 3]        3.00  3 balls
   432  ends [4, 4, 4]        3.00  impossible
 97531  ends [9, 8, 7, 6, 5]  5.00  5 balls
Problem 1:
   423  ends [4, 3, 5]        3.00  3 balls
   633  ends [6, 4, 5]        4.00  4 balls
   543  ends [5, 5, 5]        4.00  impossible
   534  ends [5, 4, 6]        4.00  4 balls
    52  ends [5, 3]           3.50  impossible
  7333  ends [7, 4, 5, 6]     4.00  4 balls
    40  ends [4, 1]           2.00  2 balls
how many rows can be juggled, and (b + 1)^n - b^n:
  b = 1, n = 1:    1    1
  b = 1, n = 2:    3    3
  b = 1, n = 3:    7    7
  b = 1, n = 4:   15   15
  b = 2, n = 1:    1    1
  b = 2, n = 2:    5    5
  b = 2, n = 3:   19   19
  b = 2, n = 4:   65   65
  b = 3, n = 1:    1    1
  b = 3, n = 2:    7    7
  b = 3, n = 3:   37   37
  b = 3, n = 4:  175  175
```

The counts agree, and that is a check of the program as much as of the formula. Look at the two lines for 543 and 534: the same digits, the same average, and one of them is impossible.

**Your turn.** Problem 12 claims that every trick comes from the plain one by exchanging ends. Write a function that does one such step, collect everything that comes from 333, and compare the number with the formula. Which tricks with three balls and three throws are there?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def step(row, i):
    """Exchange the ends of throw i and of its right neighbour."""
    j = (i + 1) % len(row)
    if row[i] == 0:
        return row
    new = list(row)
    new[i], new[j] = row[j] + 1, row[i] - 1
    return tuple(new)


def family(row):
    """All rows that come from this one by such steps."""
    found, new = {row}, [row]
    while new:
        old = new.pop()
        for i in range(len(old)):
            other = step(old, i)
            if other not in found:
                found.add(other)
                new.append(other)
    return found


for start in ((3, 3, 3), (5, 5, 5), (3, 3, 3, 3)):
    tricks = family(start)
    b, n = start[0], len(start)
    print(f"from {start}: {len(tricks)} rows, all work:",
          all(works(t) for t in tricks), "| formula", (b + 1)**n - b**n)
names = {max(t[k:] + t[:k] for k in range(3)) for t in family((3, 3, 3))}
print("three balls, three throws, each trick written once:")
print(" ", " ".join("".join(map(str, t)) for t in sorted(names)))
```

It prints, below the lines from above:

```text
from (3, 3, 3): 37 rows, all work: True | formula 37
from (5, 5, 5): 91 rows, all work: True | formula 91
from (3, 3, 3, 3): 175 rows, all work: True | formula 175
three balls, three throws, each trick written once:
  333 423 441 504 522 531 603 612 630 711 720 801 900
```

All 37 rows are found, so nothing is missing. Written once each there are 13 tricks. The slip has 333, 441 and 531 of them, and 423 is what the impossible line should have been. (A 9 is a very high throw, and at a 0 nobody does anything. So 900 is three balls, one of them thrown at every third beat.)

</details>
