---
title: "Stage 12 Mixed Practice"
description: "Twenty-four problems from the whole stage on linear algebra, in no order and without labels, each with a complete solution. A piano on three legs, a phone that has to find north, a bank note with two harmless deviations that together are suspicious: in each of them a table of numbers is hiding, and nobody tells you what to do with it. You practise asking the right question first. Is this a system, a machine, a form, or a set of directions?"
kind: practice
level: Beginner
time: 3 h
math: true
prereqs:
  - /math/linear-algebra/reading-matrix-formulas/
next:
  - /math/linear-algebra/paper-lab/
---

A lesson on eigenvalues asks for eigenvalues. Outside, nobody asks for them. You are asked whether the piano will break through the floor, or why it gets louder and louder in a restaurant. The table of numbers is not there at first. You have to write it down yourself, and then you have to decide what it is.

This page has twenty-four problems from all sixteen lessons, in no order.

## How to work

The four moves stay the same, in writing:

1. **Asked.** A list, a table, a number, a yes or no? What are the unknowns, and in which unit?
2. **Plan.** Ask what the table *does*. Does it turn amounts into totals, and the totals are known? Then it is a **system**. Is it applied again and again? Then look for **eigenvalues**. Are there more measurements than unknowns? **Least squares.** Does it stand between the same list twice, or do squares and products occur? A **quadratic form**. Does it describe the same thing in another net? A **change of basis**.
3. **Work.** Write the shapes next to the letters. They find half of the mistakes.
4. **Close.** Put the answer back. Then ask what could happen if one number were slightly wrong.

Every solution opens with a line called **Recognise it**. It says what in the wording gives the kind of problem away. Read it even where you were right.

Do them in two sittings of twelve.

## Problems 1 to 12

**1.** Answer without calculating, or nearly. One line of reason for each.

- (a) Three equations, five unknowns. Can there be exactly one solution?
- (b) A table with four rows and columns has the trace 10. Three of its eigenvalues are 1, 2 and 3. What is its determinant?
- (c) **x** has six numbers, **y** has four. What shape and what rank has $$\mathbf x\mathbf y^{\mathsf T}$$?
- (d) A symmetric table has 3, −1 and 8 on its diagonal. Can all its eigenvalues be positive?
- (e) A has 100 rows and only 3 columns, and these are independent. Which of $$A^{\mathsf T}\!A$$ and $$AA^{\mathsf T}$$ has an inverse?
- (f) A² = I. Must A be I or −I?
- (g) In space, two arrows have the dot product 0 *and* the cross product **0**. What do you know?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** None of these wants a calculation. Each asks for one fact that you can say in a sentence. If a sentence is missing, that lesson deserves a second visit.

(a) No. At least two unknowns stay free. So there is none, or there are infinitely many (lesson 12.6).

(b) The fourth eigenvalue is 10 − 6 = 4. The determinant is the product, 24 (lesson 12.11).

(c) Six rows, four columns. All rows are multiples of **y**, so the rank is 1, unless one of the arrows is **0** (lesson 12.9).

(d) No. $$\mathbf e_2^{\mathsf T}A\mathbf e_2 = -1$$. If all eigenvalues were positive, no arrow could give a negative value (lesson 12.14).

(e) $$A^{\mathsf T}\!A$$, with three rows and columns. $$AA^{\mathsf T}$$ has 100 rows and only the rank 3 (lesson 12.13).

(f) No. Every mirror gives I if you use it twice (lesson 12.7).

(g) One of them is **0**. From $$\lvert\mathbf a\rvert\lvert\mathbf b\rvert\cos\theta = 0$$ and $$\lvert\mathbf a\rvert\lvert\mathbf b\rvert\sin\theta = 0$$ it follows, since cosine and sine are never 0 together (lesson 12.3).

**Check.** (f) The table with the rows (0, 1), (1, 0) swaps two numbers. Swapping twice changes nothing ✓.

**Answer:** (a) No. (b) 24. (c) 6 by 4, rank 1. (d) No. (e) The first. (f) No. (g) One of them is **0**.

</details>

**2.** *The piano upstairs.* A concert grand weighs 480 kilograms and stands on three legs. Seen from above, in decimetres, they are at A = (0, 0), B = (12, 0) and C = (3, 15). The centre of gravity lies above G = (6, 3). The owner wants to know what each leg presses on the old wooden floor.

{% include figure.html name="lm-piano" caption="The three legs seen from above, and the point above which the centre of gravity lies." %}

- (a) Which three equations hold for the three loads?
- (b) Solve them.
- (c) A guest of 80 kilograms sits down on the closed lid, above P = (12, 6). How do the loads change? Does the piano tip over?
- (d) Compare the load on C with the areas of the triangles ABG and ABC. What do you notice, and why is it so?
- (e) "Four legs would spread the load better." Which question can you then no longer answer?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Three unknowns and one balance. A body at rest gives one equation for the total and one for each direction in which it could tip.

(a) With shares a, b, c of the weight: they add up to 1, and G is the point that they mix from the legs:

$$\begin{aligned} a + b + c &= 1 \\ 0a + 12b + 3c &= 6 \\ 0a + 0b + 15c &= 3 \end{aligned}$$

(b) From below: c = 0.2, b = (6 − 0.6)/12 = 0.45, a = 0.35. That is **168, 216 and 96 kilograms**. *No leg carries a third.*

(c) The same for P: c = 0.4, b = (12 − 1.2)/12 = 0.9, a = −0.3. So the guest adds −24, +72 and +32. *A negative share means: the guest lifts there,* because P lies outside the triangle. New loads: **144, 288, 128**. Leg A still presses on the floor, so the piano stays. It would tip over only if somebody at P weighed more than 168/0.3 = 560 kilograms.

(d) ABG has the area ½ · 12 · 3 = 18, ABC has 90. The quotient is 0.2 = c. This is Cramer's rule (lesson 12.8): c is a quotient of two determinants, and these are areas. *The nearer the weight is to a leg, the larger the triangle on the other side.*

(e) How much each leg carries. Three equations and four unknowns leave one direction free. In real life the floor decides, by its own bends. One leg may even hang in the air, as with the cooker in lesson 12.9.

**Check.** 168 + 216 + 96 = 480 ✓. And 0.45 · 12 + 0.2 · 3 = 6 ✓.

**Answer:** (b) 168, 216, 96 kg. (c) 144, 288, 128 kg, it does not tip. (d) The share of C is the quotient of the two areas, by Cramer's rule. (e) The share of each single leg.

</details>

**3.** *Turning the mattress.* A mattress lasts longer if it is turned now and then. There are three moves after which it fits the bed again: *roll* it about its long axis, *flip* it about its short axis, or *spin* it by half a turn lying flat. Let x run along the bed, y across it, z upwards.

- (a) Write each move as a matrix.
- (b) Calculate roll times flip, and roll times roll. Does the order matter?
- (c) How many different positions are there? Somebody does the same move twice a year, because it is easy to remember. What is wrong with that?
- (d) Find a rule that is nearly as simple and uses all positions.
- (e) A *square* mattress can also be spun by a quarter turn. Does the order still not matter? How many positions are there now?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "One move after another" is a product of matrices. The moves are turns in space, each leaving one axis alone.

(a) What stays and what turns round? X = diag(1, −1, −1) for the roll, Y = diag(−1, 1, −1) for the flip, Z = diag(−1, −1, 1) for the spin.

(b) XY = diag(−1, −1, 1) = **Z**. *Rolling and flipping together is a spin.* And XX = I. The order does not matter, since diagonal matrices may be swapped. For turns in space that is a rare exception.

(c) **Four**: as it was, X, Y and Z. Every product of these is again one of them. Whoever always repeats the same move goes to and fro between two positions, for X · X = I. *Two of the four positions never get their turn.* Whoever only rolls it always has the head at the same end, and whoever only spins it never sleeps on the other face.

(d) Alternate two of the moves: roll in spring, flip in autumn. The positions are then I, X, YX = Z, XZ = Y, YY = I. All four appear in two years.

(e) Let Q be the quarter turn, $$\mathbf e_1$$ to $$\mathbf e_2$$ and $$\mathbf e_2$$ to $$-\mathbf e_1$$. First roll, then Q: $$\mathbf e_1$$ goes to $$\mathbf e_2$$. First Q, then roll: $$\mathbf e_1$$ goes to $$\mathbf e_2$$ and then to $$-\mathbf e_2$$. *Now the order matters.* There are **8** positions: two faces, and four directions for the head end.

**Check.** All three moves have the determinant (−1)² = 1, as every real turn must have. A mirror would have −1 ✓.

**Answer:** (b) A spin, and I. No. (c) Four, but one move repeated reaches only two. (d) Alternate roll and flip. (e) It matters, 8 positions.

</details>

**4.** *Duckweed on two ponds.* A shady pond and a sunny one lie next to each other, and on both floats duckweed. The small plants multiply quickly, and ducks that fly to and fro carry some of them along on their feet. If x and y are the green areas on the shady and on the sunny pond in square metres, then after one week (the numbers are invented)

$$\begin{aligned} x' &= 1.2x + 0.8y \\ y' &= 0.3x + 1.4y \end{aligned}$$

- (a) What does one square metre on the shady pond become within a week, counted on both ponds? And one on the sunny pond?
- (b) Find the eigenvalues and the eigenvectors.
- (c) At first there is one square metre on each pond. Find a formula for the areas after k weeks, and calculate them for six weeks.
- (d) After some time the areas have the same proportion, no matter how it all began. Why? How fast does this happen?
- (e) The second eigenvector has a negative number, and there is no negative duckweed. Is something wrong? And could an unlucky start mean that the largest eigenvalue never appears?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The same rule is applied week after week. That asks for the directions that are only stretched.

(a) Add up the columns: 1.2 + 0.3 = **1.5** and 0.8 + 1.4 = **2.2**.

(b) Trace 2.6, determinant 1.68 − 0.24 = 1.44: λ² − 2.6λ + 1.44 = 0, so λ = 1.3 ± 0.5. **1.8** with (4, 3), **0.8** with (2, −1). *The growth of the whole lies between the two numbers of (a), as a mean of them must.*

(c) (1, 1) = 0.3 · (4, 3) − 0.1 · (2, −1). So

$$0.3\cdot1.8^k\begin{pmatrix} 4 \\ 3 \end{pmatrix} - 0.1\cdot0.8^k\begin{pmatrix} 2 \\ -1 \end{pmatrix}$$

After six weeks $$1.8^6$$ = 34.01 and $$0.8^6$$ = 0.26: about **(40.8, 30.6)**.

(d) The first part grows, the second dies away. What remains is the proportion 4 to 3. Compared with the whole, the deviation is multiplied by 0.8/1.8 = 0.44 each week, so it loses more than half.

(e) Nothing is wrong. The second arrow is no pair of areas, it is a *difference* between two: too much of x and too little of y. And the first part is always there. For the start (x, y) its amount is (x + 2y)/10. This is positive for every real start, and a single leaf on a duck's foot is enough. *The formula says something more:* a leaf on the sunny pond is worth twice as much in the long run as one in the shade.

**Check.** (1.2 · 4 + 0.8 · 3, 0.3 · 4 + 1.4 · 3) = (7.2, 5.4) = 1.8 · (4, 3) ✓.

**Answer:** (a) 1.5 and 2.2. (b) 1.8 with (4, 3), 0.8 with (2, −1). (c) About 40.8 and 30.6. (d) 4 to 3, and the deviation is multiplied by 0.44 each week. (e) No, and no.

</details>

**5.** *After the journey.* Four friends have paid for one another on the way. At home they find five notes: A owes B 30 euros. B owes C 50. C owes A 20. C owes D 15. D owes A 40.

{% include figure.html name="lm-debts" caption="Five debts between four friends. Each arrow points to the one who is to get the money." %}

- (a) Let **x** be the list of the five debts. Write down the table M that turns it into the four balances: what each one is to get, all in all.
- (b) Find the balances, and settle everything with as few payments as possible.
- (c) Find the null space of M. What does an arrow in it mean in everyday words?
- (d) What is the sum of each column of M, and what follows for the balances?
- (e) Show that n people never need more than n − 1 payments.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Many notes, few accounts. A table with more columns than rows must lose something. What gets lost is just what you may leave out.

(a) Each debt is −1 for the one who owes and +1 for the one who gets:

$$M = \begin{pmatrix} -1 & 0 & 1 & 0 & 1 \\ 1 & -1 & 0 & 0 & 0 \\ 0 & 1 & -1 & -1 & 0 \\ 0 & 0 & 0 & 1 & -1 \end{pmatrix}$$

(b) M · (30, 50, 20, 15, 40) = **(30, −20, 15, −25)**. So B pays 20 to A, D pays 10 to A, and D pays 15 to C. *Three payments in place of five, and 45 euros on the move in place of 155.* Two are not enough. They would split the four into two groups that have nothing to do with each other, and in each group the balances would have to cancel. But no pair does that here, and nobody has the balance 0.

(c) The rank is 3, so 5 − 3 = 2 free directions. (1, 1, 1, 0, 0) is the circle A, B, C, A. (0, 0, −1, 1, 1) goes from C over D to A and back against the third arrow. *A circle of debts is no debt.* If each of the three owed 10 euros more in the circle, nobody would have to pay a cent more.

(d) 0. So the balances always add up to 0. *This is the test of every bookkeeping:* if the sum is not 0, something has been written down wrongly.

(e) Take somebody who owes and somebody who gets. Pay the smaller of the two amounts. Then at least one of them is done, and the balances still add up to 0. After at most n − 1 payments only one is left, and that one has 0.

**Check.** 30 − 20 + 15 − 25 = 0 ✓.

**Answer:** (b) (30, −20, 15, −25), three payments. (c) Circles of debts. (d) 0, so the balances add up to 0. (e) Each payment finishes at least one person.

</details>

**6.** *How large was the plate?* An archaeologist holds a piece of the rim of a plate. Laid on squared paper, the rim passes through (−5, 0), (0, 1) and (5, 0), in centimetres. How large was the plate?

- (a) The equation of a circle is $$(x - p)^2 + (y - q)^2 = r^2$$. Is it a linear system for p, q and r? Turn it into one by choosing the unknowns cleverly.
- (b) Find the radius from the three points.
- (c) Two more points have been measured: (−3, 0.6) and (3, 0.6). They do not lie exactly on that circle. Find the best circle for all five points. (By symmetry p = 0.)
- (d) The middle point was perhaps measured 1 millimetre too high. What radius would you get from the first three points with (0, 0.9)? What do you learn about small pieces of a rim?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** More points than unknowns, and measured by hand: least squares. The obstacle is that the unknowns appear in squares. Multiply out and look which *combinations* appear in a linear way.

(a) No, the unknowns are squared. Multiplied out:

$$x^2 + y^2 = 2p\,x + 2q\,y + (r^2 - p^2 - q^2)$$

Call the bracket s. *For the unknowns 2p, 2q and s this is linear.* The left side is known for every point.

(b) (5, 0) and (−5, 0) give p = 0 and s = 25. (0, 1) gives 1 = 2q + 25, so q = −12. Then r² = 25 + 144 = 169, **r = 13 cm**.

(c) Unknowns u = 2q and s, one row (y, 1) per point, right sides 25, 25, 9.36, 9.36, 1. The normal equations are

$$\begin{aligned} 1.72\,u + 2.2\,s &= 12.232 \\ 2.2\,u + 5\,s &= 69.72 \end{aligned}$$

So u = (5 · 12.232 − 2.2 · 69.72)/(8.6 − 4.84) = −24.53 and s = 24.74. Then q = −12.26 and r² = 24.74 + 150.4 = 175.1, **r = 13.2 cm**.

(d) 0.81 = 1.8q + 25 gives q = −13.44, r = √(25 + 180.5) = **14.3 cm**. *One millimetre in the height has become 13 millimetres in the radius.* A flat arc hardly knows its circle. That is why archaeologists compare such pieces with sets of printed circles and give a range.

One warning about (c): what has been made small is not the distance of the points from the circle, but the error in the equation of (a). For points close to the circle this makes little difference.

**Check.** The distance from (0, −12) to (5, 0) is √(25 + 144) = 13 ✓.

**Answer:** (b) 13 cm. (c) About 13.2 cm. (d) 14.3 cm, so a small piece says little.

</details>

**7.** *Which way is short?* In a high warehouse a crane fetches boxes from a wall of shelves. One motor moves it sideways, one up and down, each at 1 metre per second, and both can run at the same time. A mechanic climbs along the beams, sideways or up, never slanted. A drone flies straight.

- (a) A shelf is 30 metres to the side and 40 metres up. How many seconds does each of the three need, all at 1 metre per second? Which norm is it?
- (b) What does the region look like that each of them can reach within 10 seconds?
- (c) The program of the crane chooses the next box by the straight distance. It has the choice between (28, 28) and (0, 38). What does it do, and what does it cost?
- (d) How bad can this mistake be at most, as a factor?
- (e) The sideways motor is made twice as fast. Which norm measures the time now?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The question "how long?" for a list of two numbers. There is more than one answer, since it depends on who is moving. That is what the small signs on the bars are for.

(a) The crane: the longer of the two ways counts, $$\lVert(30, 40)\rVert_\infty$$ = **40 s**. The mechanic: the sum, $$\lVert(30, 40)\rVert_1$$ = **70 s**. The drone: $$\lVert(30, 40)\rVert_2$$ = **50 s**. *The crane is faster than the drone.*

(b) The crane: a square with the side 20. The mechanic: a square standing on its tip. The drone: a disc between the two.

(c) Straight distances 39.6 and 38. It takes (0, 38) and needs 38 seconds. The other box would have needed only 28.

(d) For every arrow in the plane max ≤ length ≤ √2 · max. If the program chooses Q in place of P, then

$$\begin{aligned} \lVert Q\rVert_\infty &\le \lVert Q\rVert_2 \le \lVert P\rVert_2 \\ &\le \sqrt2\,\lVert P\rVert_\infty \end{aligned}$$

So the detour costs at most **41 per cent**. In (c) it is 36 per cent, nearly the worst case.

(e) $$\max(\lvert x\rvert/2, \lvert y\rvert)$$, the largest norm after a diagonal matrix: $$\lVert D\mathbf x\rVert_\infty$$ with D = diag(½, 1). *In general: a norm measures an effort. Change the machine, and the norm changes.*

**Check.** 38/28 = 1.357, below 1.414 ✓.

**Answer:** (a) 40, 70, 50 s: largest, sum, root of squares. (c) It takes (0, 38), 10 seconds too slow. (d) 41 per cent. (e) $$\max(\lvert x\rvert/2, \lvert y\rvert)$$.

</details>

**8.** *When will the cat go out?* A flat has a kitchen, a bedroom and a hall. The kitchen and the bedroom each have a door to the other and one to the hall. The hall has a door to the kitchen, one to the bedroom, and a cat flap to the garden. Every hour the cat gets bored and goes through one of the doors of its room, each with the same chance (the flap counts as a door). Once in the garden, it stays there.

- (a) Let $$t_K$$, $$t_B$$, $$t_H$$ be the mean number of hours until it is in the garden. Write down one equation for each.
- (b) Solve them.
- (c) Write the equations as (I − Q)**t** = **1**. What does the table $$N = (I - Q)^{-1} = I + Q + Q^2 + \dots$$ tell you?
- (d) Why does this sum converge, although two rows of Q add up to 1?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "How long on average until": the answer for one room depends on the answers for the neighbouring rooms. That is a system of equations, not a series that you must guess.

(a) One hour passes in any case, and then the cat is somewhere else:

$$\begin{aligned} t_K &= 1 + \tfrac12t_B + \tfrac12t_H \\ t_B &= 1 + \tfrac12t_K + \tfrac12t_H \\ t_H &= 1 + \tfrac13t_K + \tfrac13t_B \end{aligned}$$

(b) By symmetry $$t_K = t_B$$, so $$t_K = 2 + t_H$$. Then $$t_H = 1 + \tfrac23(2 + t_H)$$, and $$\tfrac13t_H = \tfrac73$$. So **7 hours from the hall, 9 from the kitchen or the bedroom**. *In the hall the flap is only one door away, and yet it takes seven hours on average.*

(c) $$(Q^k)_{ij}$$ is the chance to be in room j after k hours, if it began in room i. The sum over all k is the mean number of hours that it spends in j. So **N counts the visits**, and **t** = N**1** adds them up over the rooms.

(d) The garden can be reached from every room, in at most two steps. So the rows of Q² all add up to less than 1. The largest sum is q = 5/6, and after 2k steps at most $$q^k$$ is left. *What matters is not each single step, but that there is always a way out.*

**Check.** For the hall: 1 + ⅓ · 9 + ⅓ · 9 = 7 ✓.

**Answer:** (b) 9, 9 and 7 hours. (c) The mean number of hours in each room. (d) Because the garden can be reached from everywhere.

</details>

**9.** *The smudge on the price list.* Three price lists have become wet, and in each the last number cannot be read any more.

| list 1 | small | medium | large |
| --- | --- | --- | --- |
| short | 6 | 10 | 16 |
| middle | 9 | 15 | 24 |
| long | 15 | 25 | ? |

| list 2 | small | medium | large |
| --- | --- | --- | --- |
| short | 6 | 10 | 16 |
| middle | 9 | 13 | 19 |
| long | 15 | 19 | ? |

- (a) Which rule lies behind each list? Find the missing prices. How do you tell the two rules apart with four numbers only?
- (b) What rank do the two complete lists have? Why can a list of the second kind never have a rank above 2?
- (c) Of a third list you know only that its rank is 2: (1, 2, 3), (4, 5, 6), (7, 8, ?). Find the number.
- (d) And with (1, 2, 3), (2, 4, 7), (5, 10, ?)?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A number is missing, and only the *order* in the table can bring it back. The exact word for order in a table is low rank.

(a) List 1 multiplies: the rows are as 6 to 9 to 15, so **40**. List 2 adds: the rows are 3 and 9 euros above the first one, so **25**. Take four numbers at the corners of a rectangle. In list 1 the *products* across are equal, 6 · 15 = 10 · 9. In list 2 the *sums* across are equal, 6 + 13 = 10 + 9.

(b) List 1 is $$\mathbf x\mathbf y^{\mathsf T}$$, rank **1**. List 2 is $$\mathbf x\mathbf 1^{\mathsf T} + \mathbf 1\mathbf y^{\mathsf T}$$, a sum of two layers, so its rank is at most 2. Here it is **2**.

(c) The determinant must be 0: 1 · (5z − 48) − 2 · (4z − 42) + 3 · (32 − 35) = −3z + 27. So z = **9**. And the first two rows are not multiples of each other, so the rank is really 2 and not 1.

(d) The factor of z in the determinant is 1 · 4 − 2 · 2 = 0. The determinant is 0 *whatever z is*. **Any number fits.** The first two columns lie on one line, so the third row says nothing about the third column. *A missing number can only be filled in if the rest of the table holds it fast.*

Programs that guess what film you would like do the same thing with a table of people and films, in which nearly everything is smudged.

**Check.** List 1: 40 · 6 = 240 = 15 · 16 ✓. List 2: 25 + 6 = 31 = 15 + 16 ✓.

**Answer:** (a) 40 and 25. (b) 1 and 2. (c) 9. (d) Every number is possible.

</details>

**10.** *How a phone finds north.* A phone lies in somebody's hand, tilted. It has two sensors, and both give their arrows in the net of the phone: x to the right, y towards the upper edge, z out of the screen. The first says where "up" is: (6.54, −6.54, 3.27). The second gives the magnetic field, (−23.3, 43.3, −1.7), in millionths of a tesla. In Europe the field does not lie flat. It points north and steeply down into the ground.

- (a) Find the unit arrow **u** for "up".
- (b) The program calculates **m** × **u** and makes its length 1. Why is this *east*, although **m** points mostly downwards?
- (c) How do you get north? Calculate it.
- (d) In which direction does the upper edge of the phone point?
- (e) In which position of the phone does this answer make no sense any more?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two arrows are given, and a whole right-angled net is wanted. That is what the cross product is for.

(a) The length is 9.81, so **u** = **(2, −2, 1)/3**.

(b) **m** = h · north + v · up, with some number v. The product of up with up is **0**. *So the wrong part falls away by itself.* There remains h · (north × up), and this is h · east: bend the fingers of the right hand from north towards up, and the thumb points east. (With **u** × **m** you would get west.) Numbers: (43.3 · 1 − 1.7 · 2, −1.7 · 2 + 23.3 · 1, 23.3 · 2 − 43.3 · 2)/3 = (39.9, 19.9, −40.0)/3 = (13.3, 6.6, −13.3). Its length is about 20, so **e** ≈ **(2, 1, −2)/3**.

(c) **n** = **u** × **e** = (4 − 1, 2 + 4, 2 + 4)/9 = **(1, 2, 2)/3**.

(d) The upper edge is (0, 1, 0). Its address in the net of east, north and up is found by dot products: (1/3, 2/3, −2/3). So on the map it points twice as far north as east: arctan(½) = **27° east of north**. And it points down by arcsin(⅔) = 42°.

(e) When the upper edge points straight up or down. Its shadow on the ground is then **0**, and it has no direction. Near this position the direction jumps about wildly. *A good compass program then takes the direction of the back of the phone instead.*

**Check.** **e** · **n** = (2 + 2 − 4)/9 = 0, and **n** · **u** = (2 − 4 + 2)/9 = 0 ✓.

**Answer:** (a) (2, −2, 1)/3. (b) The part along "up" has no cross product with "up". (c) (1, 2, 2)/3. (d) 27° east of north, 42° downwards. (e) Upper edge straight up or down.

</details>

**11.** *Two harmless deviations.* A machine checks bank notes. It measures length and width and notes the deviations from the target, each in units of its usual spread. Paper swells when it is damp, so with genuine notes both numbers are mostly too large together or too small together. Many genuine notes have given the table

$$S = \begin{pmatrix} 1 & 0.8 \\ 0.8 & 1 \end{pmatrix}$$

(The 0.8 says how closely the two go together.) The machine calculates $$q = \mathbf d^{\mathsf T}S^{-1}\mathbf d$$ and rejects a note if q is above 9.

- (a) Calculate q for the deviations (1.5, 1.5) and (1.2, −1.2). What is surprising?
- (b) Find the eigenvalues and eigenvectors of S, and write q without a mixed product.
- (c) What shape is the region of the accepted notes? Give its half-axes.
- (d) A simpler machine rejects a note if one of the two deviations is larger than 2 in size, whether too large or too small. What does it do with (1.2, −1.2), and what with (2.2, 2.0)? Who is right?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The same list stands on both sides of a table. That is a quadratic form, and it measures a distance that is not equally long in all directions.

(a) $$S^{-1} = \frac1{0.36}\begin{pmatrix} 1 & -0.8 \\ -0.8 & 1 \end{pmatrix}$$. For (1.5, 1.5): (2.25 − 3.6 + 2.25)/0.36 = **2.5**. For (1.2, −1.2): (1.44 + 2.304 + 1.44)/0.36 = **14.4**. *The second note has the smaller deviations and is rejected.* Longer and at the same time narrower: water does not do that.

(b) 1.8 with (1, 1)/√2 and 0.2 with (1, −1)/√2. With $$u = (d_1 + d_2)/\sqrt2$$ and $$v = (d_1 - d_2)/\sqrt2$$

$$q = \frac{u^2}{1.8} + \frac{v^2}{0.2}$$

(c) An ellipse, slanted at 45°, with the half-axes 3 · √1.8 = **4.02** along (1, 1) and 3 · √0.2 = **1.34** along (1, −1).

(d) It accepts (1.2, −1.2), which is suspicious. It rejects (2.2, 2.0), although q = 8.82/1.8 + 0.02/0.2 = 5.0: just a damp note. *Two simple limits are a square. The truth is a slanted ellipse. In two corners the square is too generous, in the two others too strict.*

{% include figure.html name="lm-notes" caption="The accepted region of both machines. The slanted ellipse knows that length and width swell together." %}

The root of q is called the *Mahalanobis distance*, after the statistician. You find it wherever something unusual is to be noticed: fraud, a machine that begins to fail, a strange pair of blood values.

**Check.** The eigenvalues of S: product 0.36 = 1 − 0.64 ✓.

**Answer:** (a) 2.5 and 14.4. (b) 1.8 and 0.2. (c) An ellipse, 4.02 and 1.34. (d) It accepts the first and rejects the second, both wrongly.

</details>

**12.** *What was yesterday?* In a small town people go to work by bus or by bicycle. From one day to the next, 80 of 100 bus riders stay with the bus, and 20 change to the bicycle. Of 100 cyclists 70 stay, and 30 change to the bus.

- (a) Today 54 per cent take the bus. How many will it be tomorrow?
- (b) How many were it yesterday, if the rule held?
- (c) On another day only 10 per cent took the bus. What do you get for the day before? What do you conclude?
- (d) Between which limits must the bus share lie if the rule held on the day before?
- (e) Go back day by day from the 54 per cent. For how many days at most can the rule have held?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Forwards it is a product, backwards an inverse. The trap is in the word "yesterday": the inverse always exists here, but its result need not be a pair of shares.

(a) 0.8 · 0.54 + 0.3 · 0.46 = 0.432 + 0.138 = **57 per cent**.

(b) The determinant is 0.56 − 0.06 = 0.5. So

$$\begin{pmatrix} 0.8 & 0.3 \\ 0.2 & 0.7 \end{pmatrix}^{-1} = \begin{pmatrix} 1.4 & -0.6 \\ -0.4 & 1.6 \end{pmatrix}$$

1.4 · 0.54 − 0.6 · 0.46 = 0.756 − 0.276 = **48 per cent**.

(c) 1.4 · 0.1 − 0.6 · 0.9 = −0.4. *Minus 40 per cent.* That cannot be. So on that day the rule did not hold. Perhaps the bus drivers were on strike. *A nonsensical answer is an answer too. It is about the model.*

(d) If everybody took the bicycle yesterday, 30 per cent take the bus today. If everybody took the bus, 80. So between **30 and 80 per cent**.

(e) The rule has the eigenvalue 1 with (0.6, 0.4) and 0.5 with (1, −1). Forwards, the distance from 60 per cent is halved each day. *Backwards it is doubled:* 6, 12, 24, 48, 96. The share was 54, 48, 36, 12, and then −36. So for at most **three days**.

This is the reason why one cannot calculate back in many processes. Mixing forgets, and the inverse has to invent what has been forgotten.

**Check.** From 48: 0.8 · 48 + 0.3 · 52 = 38.4 + 15.6 = 54 ✓.

**Answer:** (a) 57 per cent. (b) 48 per cent. (c) −40 per cent, so the rule did not hold. (d) 30 to 80 per cent. (e) Three days.

</details>

## Problems 13 to 24

**13.** *A page of notes.* Before an examination somebody has written down eight sentences. Which are true? For the others give the smallest counterexample that you can find. (A and B are square and of the same size, except in (e).)

- (a) det(A + B) = det A + det B
- (b) The eigenvalues of A + B are the sums of the eigenvalues of A and B.
- (c) The rank of A + B is at most the rank of A plus the rank of B.
- (d) If AB = 0, then A = 0 or B = 0.
- (e) A has five rows and three columns, and these are independent. Then A**x** = **b** always has a solution.
- (f) det(2A) = 2 det A
- (g) A and $$A^{\mathsf T}$$ have the same eigenvalues.
- (h) If A is symmetric and all its numbers are positive, then A is positive definite.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Each sentence except (e) is true for ordinary numbers, that is, for tables with one row and one column. Two rows are nearly always enough to break it. So try diagonal tables, tables with a single 1, and mirrors.

(a) *False.* A = B = I with two rows: 4 against 2.

(b) *False.* A with the rows (0, 1), (0, 0) and B with the rows (0, 0), (1, 0) have only the eigenvalue 0. Their sum has 1 and −1. It is true if one basis consists of eigenvectors of both. Then you add the two numbers that belong to the same arrow.

(c) *True.* Every column of A + B is mixed from the columns of A and those of B. So the net needs at most as many arrows as both have together.

(d) *False.* The shadow on the x axis, then the shadow on the y axis: nothing is left. Neither of the two is 0.

(e) *False.* The three columns reach only a three-dimensional part of a space with five directions. If there is a solution, there is only *one*. That is something else.

(f) *False.* Every column becomes twice as long, so det(2A) = 2ⁿ det A.

(g) *True.* det(A − λI) does not change if you turn the table round. (The eigenvectors are different in general.)

(h) *False.* The rows (1, 2), (2, 1): the eigenvalues are 3 and −1.

**Check.** (h) (1, −1) gives 1 − 4 + 1 = −2, below 0 ✓.

**Answer:** True: (c) and (g). False: the others.

</details>

**14.** *The robot that never arrives.* A mowing robot is to drive straight across a large lawn. After every 2 metres it corrects its direction. But one wheel is worn, and with every correction it turns to the left by the angle with cos α = 0.8 and sin α = 0.6. It starts at (0, 0) along the x axis.

- (a) Where is it after one, two and three stretches?
- (b) Let R be the turn and **d** = (2, 0). Show that each position follows from the one before by $$\mathbf p' = R\mathbf p + \mathbf d$$.
- (c) Which point does this rule leave where it is? Calculate it, and find the distances of the first four positions from it.
- (d) How large is the circle if the robot turns by only 1° after each metre?
- (e) What happens to the calculation in (c) if the wheel is repaired?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The same step again and again, with something added each time. As in the lessons on sequences, look for the fixed point first. Here it is a point on the lawn.

(a) $$R\mathbf d$$ = (1.6, 1.2), $$R^2\mathbf d$$ = (0.56, 1.92). So the positions are **(2, 0), (3.6, 1.2), (4.16, 3.12)**.

(b) After k stretches $$\mathbf p = \mathbf d + R\mathbf d + \dots + R^{k-1}\mathbf d$$. If you turn all this by R and add **d**, you get the same sum with one term more ✓.

(c) **c** = R**c** + **d** means (I − R)**c** = **d**:

$$\begin{aligned} I - R &= \begin{pmatrix} 0.2 & 0.6 \\ -0.6 & 0.2 \end{pmatrix} \\[4pt] (I - R)^{-1} &= \begin{pmatrix} 0.5 & -1.5 \\ 1.5 & 0.5 \end{pmatrix} \end{aligned}$$

So **c = (1, 3)**. The distances of (0, 0), (2, 0), (3.6, 1.2), (4.16, 3.12) are all √10 = **3.16 metres**. *It drives in a circle.* This must be so: the rule turns everything about **c**, and a turn keeps distances.

{% include figure.html name="lm-robot" caption="The first nine stretches of the robot. All corners lie on one circle about the fixed point." %}

(d) The stretch of 1 metre is the chord of 1°, so $$2r\sin 0.5°$$ = 1 and r = **57 metres**. One degree a metre is hardly visible. *In thick fog people do the same,* since nobody goes exactly straight without something to look at.

(e) Then R = I, and I − R = 0 has no inverse. There is no fixed point, and there should be none: the robot drives straight on.

**Check.** R(1, 3) + (2, 0) = (0.8 − 1.8 + 2, 0.6 + 2.4) = (1, 3) ✓.

**Answer:** (a) (2, 0), (3.6, 1.2), (4.16, 3.12). (c) (1, 3), always 3.16 m. (d) Radius 57 m. (e) I − R has no inverse, and there is no circle.

</details>

**15.** *Two lenses in one frame.* A cylinder lens bends the light in one direction only. If its strength is C (in dioptres) and **p** is the unit arrow of this direction, opticians describe it by the table $$C\,\mathbf p\mathbf p^{\mathsf T}$$. In the direction **n** the strength is then $$\mathbf n^{\mathsf T}(C\,\mathbf p\mathbf p^{\mathsf T})\mathbf n$$. If two thin lenses are placed one behind the other, their tables are added.

- (a) Write the table of a lens with C = 2 along the x axis, and of one with C = 2 at 45°.
- (b) Put both into one frame. In which directions is the effect strongest and weakest, and how strong is it there?
- (c) What do you get at 90° and at 0° between the two?
- (d) Find a formula for two equal lenses with the angle φ between them.
- (e) However many such lenses are put together, the optician always needs only three numbers on the prescription: a strength for all directions, one cylinder and its angle. Why?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "How strong in the direction **n**" with **n** on both sides of a table: a quadratic form. Strongest and weakest are its eigenvectors.

(a) $$\begin{pmatrix} 2 & 0 \\ 0 & 0 \end{pmatrix}$$ and $$\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$$.

(b) The sum has the rows (3, 1), (1, 1). Trace 4, determinant 2: λ = 2 ± √2, so **3.41 and 0.59**. For 3.41 the eigenvector is (1, 0.414), at **22.5°**, just half-way between the two lenses. The weakest direction is at a right angle to it. *Two cylinders together are not one stronger cylinder. A part of them works in all directions.*

(c) At 90° the table is 2I, the same in all directions: an ordinary round lens. At 0° it is one cylinder of 4.

(d) The arrows **p** + **q** and **p** − **q** are the eigenvectors, by symmetry. $$(\mathbf p\mathbf p^{\mathsf T} + \mathbf q\mathbf q^{\mathsf T})(\mathbf p \pm \mathbf q) = (1 \pm \cos\varphi)(\mathbf p \pm \mathbf q)$$. So the strengths are **C(1 + cos φ) and C(1 − cos φ)**.

(e) Every sum of such tables is a *symmetric* table with two rows. It has two eigenvalues $$\lambda_1 \ge \lambda_2$$ with directions at right angles, so it is $$\lambda_2I + (\lambda_1 - \lambda_2)\,\mathbf q\mathbf q^{\mathsf T}$$. *One round lens and one cylinder can replace any pile of lenses.* The spectral theorem is written on every prescription for glasses.

**Check.** (d) with 45°: 2 · 1.707 = 3.41 and 2 · 0.293 = 0.59 ✓.

**Answer:** (b) 3.41 at 22.5°, 0.59 at right angles to it. (c) 2 in all directions, and a cylinder of 4. (d) C(1 ± cos φ). (e) Because every symmetric table with two rows is a round part plus one cylinder.

</details>

**16.** *Do fire engines cause damage?* A town has looked at five fires. A newspaper reads the table and writes: "Each additional fire engine makes the damage larger." (The damage is given in thousands of euros.)

| fire | size | engines | damage |
| --- | --- | --- | --- |
| A | 1 | 3 | 14 |
| B | 2 | 9 | 15 |
| C | 3 | 10 | 18 |
| D | 4 | 11 | 23 |
| E | 5 | 17 | 30 |

- (a) Subtract the mean from each column. How large is the cosine between "engines" and "damage"?
- (b) Which slope would the newspaper find for the damage per engine?
- (c) Take from both lists their shadow on "size". How large is the cosine now?
- (d) What does a fit find that uses *both* columns, size and engines?
- (e) What must one know in order to ask question (c) at all?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two lists rise together. Before you believe in cause and effect, look for a third list that pulls both. In the language of arrows: take away the shadow on the third.

(a) Size (−2, −1, 0, 1, 2), engines (−7, −1, 0, 1, 7), damage (−6, −5, −2, 3, 10). The dot product of the last two is 42 + 5 + 0 + 3 + 70 = 120. The lengths are 10 and √174 = 13.19. So the cosine is **0.91**.

(b) 120/100 = **1.2**, that is 1,200 euros per engine.

(c) Engines with size: 14 + 1 + 1 + 14 = 30, divided by 10 gives 3. What remains is (−1, 2, 0, −2, 1). Damage with size: 12 + 5 + 3 + 20 = 40, that gives 4, and what remains is (2, −1, −2, −1, 2). The dot product of the two rests is −2 − 2 + 0 + 2 + 2 = **0**. *Once the size has been taken out of both lists, nothing is left of the connection between engines and damage.* A fire with more engines than its size suggests did not do more damage than its size suggests.

(d) Damage = 4 · size + **0** · engines, measured from the means. The number in front of a column is the shadow of the damage on what this column has *of its own* (lesson 12.13). Of its own, "engines" has only the rest from (c).

(e) That the size of the fire matters. *No calculation finds a column that is not in the table.* So the first question is never "how large is the cosine", but "what could be behind both".

**Check.** The rest of the engines stands at a right angle to the size: 2 + (−2) + 0 + (−2) + 2 = 0 ✓.

**Answer:** (a) 0.91. (b) 1.2 thousand euros per engine. (c) 0. (d) 4 for the size and 0 for the engines. (e) That the size of the fire is behind both.

</details>

**17.** *Why it gets so loud.* In a small restaurant there are three tables. Each group speaks with the loudness 1 (in some unit) if it is quiet. If the others are talking, it adds the share a of the loudness of *both* other groups together, in order to be understood.

- (a) Write down the system for the three loudnesses.
- (b) Solve it for a = 0.3 and for a = 0.4.
- (c) Find the determinant of the table for any a. For which positive a is there no solution?
- (d) For a = 0.6 the system has exactly one solution. Calculate it. What is really happening in the restaurant?
- (e) How large may a be in a room with n tables? What can the owner do?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Each unknown depends on the others: a loop. A loop gives a system for the state in which nothing changes any more. It does *not* say whether this state is ever reached.

(a) x = 1 + a(y + z), and the same for y and z:

$$\begin{pmatrix} 1 & -a & -a \\ -a & 1 & -a \\ -a & -a & 1 \end{pmatrix}\begin{pmatrix} x \\ y \\ z \end{pmatrix} = \begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix}$$

(b) Subtract the second equation from the first: (1 + a)(x − y) = 0, so x = y, and in the same way y = z. All three are equal, so x = 1 + 2ax and x = 1/(1 − 2a). For 0.3: **2.5**. For 0.4: **5**.

(c) The table is (1 + a)I minus a times the table of ones. The table of ones has the eigenvalues 3, 0, 0. So here they are 1 − 2a, 1 + a, 1 + a, and the determinant is **(1 − 2a)(1 + a)²**. It is 0 for **a = ½**. Then x = 1 + x is asked for, and there is no such number.

(d) x = 1/(1 − 1.2) = **−5**. A loudness of −5 does not exist. Let it run: 1, then 1 + 1.2 · 1 = 2.2, then 1 + 1.2 · 2.2 = 3.64, then 5.4, and so on without end. *The solution is the fixed point, but everything runs away from it.* The number 2a is the eigenvalue of the loop (lesson 12.12). Below 1 it settles, above 1 it explodes. In reality it stops when everybody shouts as loudly as they can.

(e) Each group hears n − 1 others: a < 1/(n − 1). More tables make it worse. Curtains, carpets and more space make a smaller. *Just below the limit a little helps a lot:* from 0.45 to 0.4 the loudness falls from 10 to 5.

That people raise their voice in noise is called the Lombard effect.

**Check.** (b) 1 + 0.4 · (5 + 5) = 5 ✓.

**Answer:** (b) 2.5 and 5. (c) (1 − 2a)(1 + a)², none for a = ½. (d) −5, in truth it gets louder and louder. (e) a < 1/(n − 1).

</details>

**18.** *An average that lies.* A step counter shows for each day the mean of three days: the day before, the day itself and the day after.

- (a) Somebody walks 4,000 steps on one day and 10,000 on the next, always in turn. What does the app show on the lazy days, and what on the busy ones?
- (b) The averaging is a matrix. What does it do to a wave $$x_t = \cos(\theta t)$$? Find the factor.
- (c) How much of a weekly rhythm (θ = 360°/7) is left?
- (d) Which rhythm does the app wipe out completely? Which ones does it turn upside down?
- (e) A programmer takes the weights ¼, ½, ¼ instead. What is better now?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A rule that treats every day alike, and the day before like the day after. Such a rule only stretches waves. They are its eigenvectors, whatever the weights are. (A mean of today and the two days *before* would also make every wave late.)

(a) On a lazy day (10,000 + 4,000 + 10,000)/3 = **8,000**. On a busy day (4,000 + 10,000 + 4,000)/3 = **6,000**. *The app shows more for the lazy days than for the busy ones.*

(b) cos(θt − θ) + cos(θt + θ) = 2 cos θ · cos(θt), by the angle sums. So the mean is the same wave times

$$\lambda = \frac{1 + 2\cos\theta}3$$

(c) cos 51.43° = 0.6235, so λ = **0.75**. A quarter is lost.

(d) λ = 0 for cos θ = −½, so θ = 120°: a rhythm of **exactly three days** disappears. That is clear, since every mean then contains one whole round. For angles above 120°, that is for **periods from two to below three days**, λ is negative. High and low are exchanged. The to-and-fro of (a) has θ = 180° and λ = −⅓: from ±3,000 around 7,000 become ∓1,000.

(e) The factor is then (1 + cos θ)/2. *It is never negative.* The to-and-fro disappears, and nothing is turned upside down. Of the weekly rhythm 81 per cent is left.

Who takes a mean "to see it more clearly" should know what the mean does to each rhythm. A mean can even make a cycle appear where there was nothing but chance.

**Check.** (a) 7,000 − ⅓ · (−3,000) = 8,000 for the lazy day ✓.

**Answer:** (a) 8,000 and 6,000. (b) (1 + 2 cos θ)/3. (c) 75 per cent. (d) Three days is wiped out, two to below three days is turned upside down. (e) No factor is negative.

</details>

**19.** *Four bolts for one pane.* A large square pane of glass is to be fixed on a slanted front of a building. Three bolts have been measured, in metres: A = (0, 0, 0), B = (2, 1, 2), C = (2, −2, −1). The fourth is said to be at D = (4.02, −0.98, 0.97).

- (a) Do AB and AC suit a square? How long is its side?
- (b) Where should D be?
- (c) How far does the bolt D stand out of the plane of the other three? A pane of this kind may be bent by 1 centimetre. Is it all right?
- (d) A second person says: "D is wrong by 2, 2 and 3 centimetres. That is about 4 centimetres in all, so turn the bolt in by 4 centimetres and it fits." Are they right this time? Are they always?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "How far out of the plane": this is the shadow on the arrow that stands at right angles to the plane. So a cross product first, then a dot product.

(a) The dot product is 4 − 2 − 2 = 0, a right angle. Both have the length √9 = **3 metres** ✓.

(b) At B + C = **(4, −1, 1)**.

(c) The cross product of B and C is (−1 + 4, 4 + 2, −4 − 2) = (3, 6, −6), its length 9. So **n** = (1, 2, −2)/3. The shadow of D is (4.02 − 1.96 − 1.94)/3 = 0.12/3 = **0.04 metres**. Four centimetres. *The pane would break.*

(d) This time, nearly. The error of D is (0.02, 0.02, −0.03), its length 0.0412. Of this, 0.040 stands at right angles to the plane, and only 0.01 lies in it. If you turn the bolt in by 4 centimetres, it is wrong by 1 centimetre *within* the plane, and that is what the holes in the glass allow for. But in general the length of the error says nothing. An error of 4 centimetres within the plane bends nothing at all. *First split the error, then judge it.*

**Check.** **n** is at a right angle to B: 2 + 2 − 4 = 0, and to C: 2 − 4 + 2 = 0 ✓.

**Answer:** (a) Yes, 3 m. (b) (4, −1, 1). (c) 4 cm, not all right. (d) This time nearly, but not in general.

</details>

**20.** *Turning a picture without losing a point.* A picture consists of rows of points. If you turn it by some angle, the points fall between the places of the new net. Gaps appear, and others are hit twice. Programs have a trick: they never turn. They push rows and columns sideways, three times.

$$\begin{aligned} S &= \begin{pmatrix} 1 & -t \\ 0 & 1 \end{pmatrix} \\[4pt] T &= \begin{pmatrix} 1 & 0 \\ s & 1 \end{pmatrix} \end{aligned}$$

{% include figure.html name="lm-shears" caption="The letter F, and what the three pushes make of it one after the other." %}

- (a) Calculate STS for t = 1/3 and s = 0.6. What do you get?
- (b) Show that for *every* angle the choice s = sin θ, t = tan(θ/2) gives the turn by θ.
- (c) What does each push do to a row of points? Why is no point lost?
- (d) The turn has complex eigenvalues, and each of the three pushes has only the eigenvalue 1. How do these fit together?
- (e) For which angle does the trick fail? What does a sensible program do with a picture that is to be turned by 170°?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "One after the other" is a product. The result is known, and the factors are asked for: a factorisation, as with LU or QR.

(a) TS has the rows (1, −1/3), (0.6, 0.8). Then STS has the first row (1 − 0.2, −1/3 − 0.8/3) = (0.8, −0.6) and the second (0.6, 0.8). **The turn with cos θ = 0.8 and sin θ = 0.6**, that is 36.9°.

(b) In general STS has the rows (1 − ts, −t(2 − ts)), (s, 1 − ts). By lesson 6.8 tan(θ/2) = (1 − cos θ)/sin θ. So ts = 1 − cos θ, and 1 − ts = cos θ ✓. And t(2 − ts) = tan(θ/2)(1 + cos θ) = sin θ ✓, since the same tangent is also sin θ/(1 + cos θ).

(c) S leaves y as it is and moves the row y sideways by ty. A whole row is pushed as one piece, by a rounded number of points. T does the same with the columns: column x moves up by sx. *Nothing is torn, nothing is covered.* The determinant is 1 each time, for area is neither made nor lost.

(d) They need not fit. *The eigenvalues of a product are not the products of the eigenvalues,* if the factors have different eigenvectors. Only the determinants multiply: 1 · 1 · 1 = 1, and $$\lvert\lambda\rvert^2 = 1$$ for the turn ✓.

(e) For 180°: the tangent of 90° does not exist. Near it t becomes huge, and the picture is pushed far apart in between. So first turn by 180° exactly (all points in the opposite order, no rounding), then by −10° with small pushes. *Quarter and half turns are free. Only what remains is pushed, and it is never above 45°.*

**Check.** (b) for 90°: t = 1, s = 1 gives the rows (0, −1), (1, 0) ✓.

**Answer:** (a) The turn by 36.9°. (c) A row is moved as a whole. (d) Eigenvalues do not multiply, determinants do. (e) 180°. Half a turn first, then −10°.

</details>

**21.** *Who is the best?* In a small league of boule four teams have played four matches. A beat B by 4 points, B beat C by 3, A beat C by 5, and C beat D by 2. You look for a strength r for each team, so that the difference of two strengths comes as near as possible to the result of the match.

- (a) Why is there no exact solution? How large is the contradiction?
- (b) Write down the normal equations.
- (c) Solve them. Take $$r_D = 0$$.
- (d) Why could you choose $$r_D$$? What would happen if a fifth team had played against nobody?
- (e) What result do you predict for A against D, who have never met? How much do you trust it?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Four measurements that contradict each other, and only *differences* are measured. So least squares, and a direction that nobody can see.

(a) A is 4 above B and B is 3 above C, so A should be 7 above C. It was 5. The circle has a contradiction of **2 points**.

(b) One row per match, with 1 for the winner and −1 for the loser. $$M^{\mathsf T}\!M$$ counts the matches on the diagonal, and has −1 where two have met. On the right stand the points won minus the points lost:

$$\begin{aligned} &\begin{pmatrix} 2 & -1 & -1 & 0 \\ -1 & 2 & -1 & 0 \\ -1 & -1 & 3 & -1 \\ 0 & 0 & -1 & 1 \end{pmatrix}\begin{pmatrix} r_A \\ r_B \\ r_C \\ r_D \end{pmatrix} \\ &\quad = \begin{pmatrix} 9 \\ -1 \\ -6 \\ -2 \end{pmatrix} \end{aligned}$$

It is the Laplace matrix of the league (lesson 12.16).

(c) $$r_C = 2$$. Then $$2r_A - r_B = 11$$ and $$-r_A + 2r_B = 1$$, so $$r_A = 23/3$$ and $$r_B = 13/3$$. **(7.67, 4.33, 2, 0)**. *The contradiction of 2 has been shared out evenly over the three matches of the circle:* 3⅓, 2⅓ and 5⅔ in place of 4, 3 and 5.

(d) (1, 1, 1, 1) lies in the null space: if all are stronger by the same amount, no result changes. A team without a match would bring a second free direction, and it could not be placed at all. *A comparison needs a chain of matches.*

(e) **7.67** points. The path to D leads over a single match, C against D. If that was a lucky day, the number is wrong by just as much. And teams are not numbers: A may dislike the way in which D plays. Then no list of strengths fits.

**Check.** Each row of the table adds up to 0, and so does the right side: 9 − 1 − 6 − 2 = 0 ✓.

**Answer:** (a) 7 against 5. (c) 7.67, 4.33, 2, 0. (d) Only differences count. (e) A wins by about 7.7, on the word of a single match.

</details>

**22.** *Where is the stork?* A stork carries a small transmitter. Two antennas stand near each other and find the direction from which the signal comes. So each gives a straight line on the map. The two lines meet at an angle of 10°. Each line may be shifted sideways by up to 50 metres.

- (a) Put the origin at the true place, the x axis half-way between the lines. With the measuring errors $$e_1$$ and $$e_2$$ the calculated place obeys $$-x\sin5° + y\cos5° = e_1$$ and $$x\sin5° + y\cos5° = e_2$$. Explain this.
- (b) Find the singular values of this table.
- (c) How far can the calculated place be from the true one, along x and along y?
- (d) How would it be with two antennas whose lines meet at a right angle?
- (e) A third antenna stands far to the side. It gives a line at right angles to the x axis, also with an error of up to 50 metres. What does it bring? Would a third antenna next to the first two have been as good?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two nearly equal rows. The determinant is not 0, so there is always exactly one answer. Whether it is worth something is told by the smallest singular value.

(a) A straight line consists of all points with the same shadow on the unit arrow **n** at right angles to it. The two arrows are (−sin 5°, cos 5°) and (sin 5°, cos 5°). A line shifted by e has the shadow e.

(b) $$A^{\mathsf T}\!A$$ = diag(2 sin² 5°, 2 cos² 5°). So the singular values are √2 · cos 5° = **1.41** and √2 · sin 5° = **0.123**.

(c) Subtract the two equations: $$x = (e_2 - e_1)/(2\sin5°)$$, at most 50/0.0872 = **574 metres**. Add them: $$y = (e_1 + e_2)/(2\cos5°)$$, at most **50 metres**. *The two lines know very well how far to the side the stork is, and hardly how far away.* The possible places fill a long narrow diamond.

{% include figure.html name="lm-stork" caption="Each antenna gives a strip 100 metres wide. The stork is somewhere in the long diamond where both strips overlap." %}

(d) 45° in place of 5°: at most 50/sin 45° = **71 metres** in each of the two directions.

(e) It gives x directly, up to 50 metres. In the least squares solution the worst error along x is (0.0872 · 100 + 50)/1.0152 = **58 metres** in place of 574. (More than 50? Yes. Least squares is best on average, not in the worst case. It listens a little to the two poor lines as well.) An antenna beside the others brings a row that is nearly the same again. The errors get a little smaller on average, but the long diamond remains long. *A new measurement helps as much as it is different.*

**Check.** The product of the singular values is 2 sin 5° cos 5° = sin 10° = 0.174, the determinant ✓.

**Answer:** (b) 1.41 and 0.123. (c) 574 m along x, 50 m along y. (d) 71 m. (e) 58 m in place of 574, and no.

</details>

**23.** *Reading a formula from medicine.* A paper wants to predict three blood values from the activity of 20,000 genes. There are 50 patients. It says:

> $$W = (X^{\mathsf T}\!X + kI)^{-1}X^{\mathsf T}Y \qquad (3)$$

(X: one row per patient, one column per gene. Y: one row per patient, one column per blood value.)

- (a) Give the shape of every matrix, W included. How do you predict the values of a new patient?
- (b) What rank has $$X^{\mathsf T}\!X$$ at most? Why does the formula make no sense for k = 0, and why does it make sense for every k > 0?
- (c) Prove that W is also equal to $$X^{\mathsf T}(XX^{\mathsf T} + kI)^{-1}Y$$.
- (d) How much cheaper is this second form? (An inverse with n rows costs about n³ multiplications.)
- (e) One patient, three genes, one value: X = (1, 2, 2), Y = 9. Find W for k = 9 and for a tiny k. What does k do?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Ridge regression from lesson 12.13. The shapes tell you that something is unusual here: many more columns than rows.

(a) X is 50 by 20,000, Y is 50 by 3. $$X^{\mathsf T}\!X$$ is 20,000 by 20,000, W is **20,000 by 3**. A new patient is a row **x** with 20,000 numbers, and **x**W has three.

(b) At most **50**. So for k = 0 the inverse does not exist: many different W fit the 50 patients exactly. The eigenvalues of $$X^{\mathsf T}\!X$$ are never negative, so those of $$X^{\mathsf T}\!X + kI$$ are at least k. *None is 0, and the inverse exists.*

(c) $$X^{\mathsf T}(XX^{\mathsf T} + kI) = (X^{\mathsf T}\!X + kI)X^{\mathsf T}$$. Both sides are $$X^{\mathsf T}\!XX^{\mathsf T} + kX^{\mathsf T}$$. Multiply by one inverse from the left and by the other from the right ✓. *The factor* $$X^{\mathsf T}$$ *has been pushed through the bracket.*

(d) 20,000³ = 8 · 10¹² against 50³ = 125,000. The most expensive part is then the product $$XX^{\mathsf T}$$, with 50 · 50 · 20,000 = 5 · 10⁷. So more than **a hundred thousand times cheaper**. The authors will have calculated it like this, but they have not written it.

(e) $$XX^{\mathsf T}$$ = 9. So W = $$X^{\mathsf T}\cdot 9/(9 + k)$$. For k = 9: **(0.5, 1, 1)**, and the prediction for this patient is 4.5 in place of 9. For a tiny k: nearly **(1, 2, 2)**, prediction 9. This is the shortest W that fits exactly. *k pulls all the numbers towards 0.* It pays with an error for the known patients, in the hope of a smaller one for the unknown.

**Check.** (e) 0.5 · 1 + 1 · 2 + 1 · 2 = 4.5 ✓.

**Answer:** (a) W is 20,000 by 3, prediction **x**W. (b) 50. With k > 0 no eigenvalue is 0. (d) By more than a factor of 100,000. (e) (0.5, 1, 1) and nearly (1, 2, 2).

</details>

**24.** *Where to hang the wet towel?* A washing line is stretched over 4 metres with the force F = 100 newtons. At 1, 2 and 3 metres hang three things with the weights $$w_1 = 10$$, $$w_2 = 20$$ and $$w_3 = 5$$ newtons. The line itself weighs nothing. As long as it hangs only a little, a peg is in balance if

$$F\cdot\frac{(y_i - y_{i-1}) + (y_i - y_{i+1})}{1\text{ m}} = w_i$$

where y is the depth below the straight line, and y = 0 at both ends.

{% include figure.html name="lm-line" caption="The washing line with its three pegs. The depths are drawn three times too large." %}

- (a) Write this as K**y** = **b** and solve it with the inverse

$$K^{-1} = \frac14\begin{pmatrix} 3 & 2 & 1 \\ 2 & 4 & 2 \\ 1 & 2 & 3 \end{pmatrix}$$

- (b) What does the entry (1, 3) of $$K^{-1}$$ say in words? What does it mean that the table is symmetric?
- (c) In which order do you hang the three things so that the deepest point is as high as possible?
- (d) Show that $$\mathbf y^{\mathsf T}K\mathbf y = y_1^2 + (y_1 - y_2)^2 + (y_2 - y_3)^2 + y_3^2$$. What follows for K?
- (e) Let **y** be the solution. Show that every other shape **y** + **h** has a larger value of $$E = \tfrac12\mathbf y^{\mathsf T}K\mathbf y - \mathbf b^{\mathsf T}\mathbf y$$. What does that mean?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Three balances with neighbours: a system with 2 on the diagonal and −1 beside it. Its table is symmetric, and behind a symmetric system there is always an energy.

(a) K has the rows (2, −1, 0), (−1, 2, −1), (0, −1, 2), and **b** = **w**/F = (0.1, 0.2, 0.05) metres. So

$$\begin{aligned} \mathbf y &= \tfrac14(0.3 + 0.4 + 0.05,\ 0.2 + 0.8 + 0.1, \\ &\qquad\ 0.1 + 0.4 + 0.15) \end{aligned}$$

That is **18.75, 27.5 and 16.25 centimetres**.

(b) How deep peg 1 sinks if a weight of size F hangs at peg 3: 0.25 metres. *Symmetric means: peg 3 sinks just as much if the same weight hangs at peg 1.* This is not obvious at all. It holds for every bridge and every shelf, as long as they bend only a little, and engineers save half of their measurements with it.

(c) The number in the middle of $$K^{-1}$$ is the largest. So the *lightest* thing belongs in the middle. (10, 5, 20): $$\tfrac14$$(0.3 + 0.1 + 0.2, 0.2 + 0.2 + 0.4, 0.1 + 0.1 + 0.6) = (0.15, 0.2, 0.2). **20 centimetres in place of 27.5.** Only what hangs in the middle matters for the choice, since the two ends may be exchanged. The third case, 10 in the middle, gives 22.5.

(d) Multiply out: $$2y_1^2 - 2y_1y_2 + 2y_2^2 - 2y_2y_3 + 2y_3^2$$ ✓. A sum of squares is never negative. It is 0 only if $$y_1 = 0$$, then $$y_2 = 0$$, then $$y_3 = 0$$. So K is **positive definite**, and there is always exactly one solution.

(e) Put in **y** + **h**, and use K**y** = **b**. The terms with one **h** are $$\mathbf h^{\mathsf T}K\mathbf y - \mathbf b^{\mathsf T}\mathbf h = 0$$. What is left is $$E + \tfrac12\mathbf h^{\mathsf T}K\mathbf h$$, and by (d) this is larger. *The line does not solve a system. It looks for the lowest energy, and the system is the condition for that.* The first part of E is the work of stretching the line, the second what the sinking weights give.

**Check.** Peg 2: 2 · 0.275 − 0.1875 − 0.1625 = 0.2 ✓.

**Answer:** (a) 18.75, 27.5, 16.25 cm. (b) A weight at 3 lowers 1 as much as the same weight at 1 lowers 3. (c) The lightest in the middle: 20 cm. (d) Positive definite. (e) The line takes the shape with the lowest energy.

</details>

## After the twenty-four

Look at what went wrong for you, and sort it.

- **You did not see the table.** Then write the unknowns in a column next time, before you do anything else, and ask what each of them is multiplied by. (Problems 2, 5, 8 and 17.)
- **You solved a system that should have been fitted, or the other way round.** Count: how many measurements, how many unknowns, and could they contradict each other? (Problems 6, 16 and 21.)
- **You found one solution and overlooked that it is worth little.** Ask what a small change does. (Problems 6, 9, 12, 17 and 22.)
- **You calculated correctly and did not know what the number meant.** Give every row and every column a name in everyday words. (Problems 4, 8, 11 and 24.)
- **You trusted a rule from ordinary numbers.** Do Problems 1 and 13 again in a week.

One thing runs through all of it. *A table is not a heap of numbers. It does something.* Whoever asks first what it does, to what, and into what, has done the largest part of the work. In the lab you meet three famous tables: one that finds web pages, one that finds faces, and one that found the shape of the Earth.
