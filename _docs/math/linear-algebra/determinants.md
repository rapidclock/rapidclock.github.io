---
title: "Determinants"
description: "One number for a whole matrix: the factor by which it changes every area, or every volume. You find it by sliding, without a formula, and then you understand the formula. You learn what a minus sign says and what a zero says, how to get the number for a large matrix without waiting for a lifetime, and which popular use of it is simply wrong. In the paper a search engine uses volumes to show you five different things instead of five times the same."
level: Advanced
time: 4 h
math: true
prereqs:
  - /math/linear-algebra/the-inverse/
  - /math/linear-algebra/lines-planes-and-the-cross-product/
next:
  - /math/linear-algebra/subspaces-basis-dimension-and-rank/
---

## The problem

In a car factory a press makes doors out of flat steel sheets, 0.8 millimetres thick. The steel is pulled over the edges of the tool like cloth over a chair. Where it is pulled too much, it becomes too thin and tears later. This factory allows no spot that is thinner than 0.57 millimetres.

You cannot measure the thickness everywhere with a gauge. So the engineers use a trick. Before pressing they print a net of small squares on the sheet, one millimetre wide. Afterwards they look at the squares with a magnifying glass. In one spot, near the handle, a square has become a slanted tile. Its lower edge is now the arrow (1.3, 0.2), and its left edge is the arrow (0.3, 1.1), in millimetres.

Steel cannot be squeezed together. Its volume stays the same. So if the tile has become 1.3 times as large, the sheet there is 1.3 times as thin. Somebody calculates quickly: "1.3 wide and 1.1 high makes 1.43, and 0.8/1.43 is 0.56. Throw it away."

**Is that right? By what factor does the area really grow, and is it the same for every shape that you print on the sheet?**

## Building the idea

### Step 1: One factor for every area

Look only at the small spot. There the press works like a machine A (lesson 12.4). It carries (1, 0) to (1.3, 0.2) and (0, 1) to (0.3, 1.1):

$$A = \begin{pmatrix} 1.3 & 0.3 \\ 0.2 & 1.1 \end{pmatrix}$$

The net of squares becomes a net of slanted tiles, and all tiles are equal. So each square is enlarged by the same factor. What about a printed circle, or a cat? Lay a very fine net over it. The cat consists of very many tiny squares and a few cut ones at the edge. Each square is enlarged by the same factor, so the cat is too. It does not matter where on the spot it sits, how large it is, or which way it looks.

> **A machine changes all areas by one and the same factor.** This factor is called the **determinant** of A, written det A.

One look at the unit square is enough to know it. Its area is 1, so the area of the tile *is* the factor. The columns of A are the edges of the tile.

(The sign of the number will need a word more, in Step 3.)

### Step 2: Slide until it stands straight

How large is the slanted tile? Think of a pack of cards. If you push it so that it leans, it is still the same amount of paper. The same is true for a tile: *slide its upper edge along itself, and the area does not change.* The base stays, and the height stays.

So you may add to one edge any multiple of the other edge. Choose the multiple so that the picture becomes simple. Take 0.3/1.3 times the lower edge away from the left edge:

$$\begin{pmatrix} 0.3 \\ 1.1 \end{pmatrix} - \frac{0.3}{1.3}\begin{pmatrix} 1.3 \\ 0.2 \end{pmatrix} = \begin{pmatrix} 0 \\ 1.0538 \end{pmatrix}$$

Now this edge stands upright. Turn your head: it is a tile with the upright edge 1.0538, and the other edge goes 1.3 to the right. How much it climbs while doing so does not matter, for the same reason. The area is 1.3 · 1.0538 = 1.37.

The sheet has 0.8/1.37 = 0.584 millimetres left. *The door is good.* The quick calculation 1.3 · 1.1 has forgotten that the two edges lean towards each other.

{% include figure.html name="dt-slide" caption="The tile from the press. In the first step its left edge slides along the lower one until it stands upright. In the second the lower edge slides until it lies flat. The area is the same three times." %}

With letters it goes in the same way. The columns are (a, c) and (b, d). Take b/a times the first away from the second: (0, d − bc/a). The area is a times that. (For a = 0 this way is closed. The derivation below does not divide, and it gives the same formula.)

$$\det\begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad - bc$$

There it is again, the number from lesson 1.7 that decided whether two lines cross. In lesson 12.1 it was called D and decided whether two arrows reach the whole plane. And in lesson 12.7 the inverse had to be divided by it. *It is always the same number, because it is always the same question: how large is the tile between the two arrows?*

{% include viz.html type="function-plot" family="slide" caption="Slide the edges of the tile along each other, as often as you like, and the area stays. Then make one edge longer and compare." %}

### Step 3: What the sign says

If you calculate ad − bc for a mirror, you get a negative number:

$$\det\begin{pmatrix} -1 & 0 \\ 0 & 1 \end{pmatrix} = -1$$

A mirror does not change the size of anything. The 1 says so. And the minus says: *the sheet has been turned over.* A printed R now stands there as Я. You cannot turn it back in the plane, you would have to lift the sheet and lay it down with its back up.

There is a simple test for the arrows. If you have to turn against the clock to get from the first column to the second on the shorter way, the determinant is positive. With the clock, it is negative.

> **The size of the determinant is the factor for areas. The sign says whether the picture was mirrored.**

For the machines that you know by sight you can now write the number down without calculating:

| machine | det |
| --- | --- |
| turn, by any angle | 1 |
| slant (columns (1, 0) and (k, 1)) | 1 |
| mirror | −1 |
| diag(2, 5) | 10 |
| the shadow on a line | 0 |

### Step 4: What the zero says

If det A = 0, then every area becomes 0. The whole plane is pressed flat onto a line, or even onto a point. Different inputs land on the same spot, and nobody can find the way back. In lesson 12.7 there were four sentences that say the same for a square matrix. Here is the fifth:

- **det A is not 0.**

So the determinant is the quickest test for "has an inverse", as long as you calculate exactly. And if A enlarges all areas by the factor 5, the inverse must make them five times smaller again:

$$\det A^{-1} = \frac{1}{\det A}$$

### Step 5: In space it is a volume

A 3 × 3 machine turns the unit cube into a slanted box, whose edges are the three columns. The determinant is now the factor for *volumes*. You have already calculated the volume of a slanted box in lesson 12.3. It was the triple product $$\mathbf u\cdot(\mathbf v\times\mathbf w)$$. Put in the three columns (a, d, g), (b, e, h) and (c, f, i) and write out the cross product. You get six products: aei − ahf + dhc − dbi + gbf − gec. Sort them by a, b and c, the numbers of the first row, and you have a rule that you can do without thinking of space:

$$\begin{aligned} \det\begin{pmatrix} a & b & c \\ d & e & f \\ g & h & i \end{pmatrix} &= a\,(ei - fh) \\ &\quad - b\,(di - fg) \\ &\quad + c\,(dh - eg) \end{aligned}$$

*Read it like this:* walk along the first row. For each number cross out its row and its column. A small 2 × 2 table is left. Take its determinant, times the number. The signs go +, −, +.

For the barrels of the greenhouse (lesson 12.7) this is

$$\begin{aligned} &\det\begin{pmatrix} 2 & 1 & 0 \\ 0 & 1 & 1 \\ 1 & 0 & 1 \end{pmatrix} \\[4pt] &= 2\,(1 - 0) - 1\,(0 - 1) + 0 = 3 \end{aligned}$$

Do you remember that all numbers on the gardener's card were thirds? For two by two you had to divide by the determinant. For three by three it is the same, and Cramer's rule at the end of the next section shows why.

You may walk along any other row or column. The signs then follow a chessboard, with + at the upper left. *Choose the row or column with the most zeros.*

### Step 6: Large matrices take the stairs

For a 4 × 4 matrix crossing out leads to four 3 × 3 tables, for 5 × 5 to five times that. For n = 20 there are 2.4 · 10¹⁸ products. A computer with a billion of them per second would need 77 years. This is no way to do it.

But you know a way to make a matrix simple without changing the volume: sliding. Adding a multiple of one row to another is sliding too. (Rows and columns have equal rights here. The reason comes below.) So use the staircase of lesson 12.6, and keep an eye on three moves:

- *Add a multiple of one row to another:* the determinant stays.
- *Swap two rows:* the sign changes.
- *Multiply a row by k:* the determinant is multiplied by k.

At the end there is a triangle. And the determinant of a triangle is *the product of the diagonal*, because you can slide everything else away.

$$\begin{aligned} \det\begin{pmatrix} 0 & 2 & 1 \\ 1 & 3 & 2 \\ 2 & 4 & 7 \end{pmatrix} &= -\det\begin{pmatrix} 1 & 3 & 2 \\ 0 & 2 & 1 \\ 2 & 4 & 7 \end{pmatrix} \\[4pt] &= -\det\begin{pmatrix} 1 & 3 & 2 \\ 0 & 2 & 1 \\ 0 & -2 & 3 \end{pmatrix} \\[4pt] &= -\det\begin{pmatrix} 1 & 3 & 2 \\ 0 & 2 & 1 \\ 0 & 0 & 4 \end{pmatrix} \end{aligned}$$

That is −(1 · 2 · 4) = −8. The minus comes from the swap at the beginning. For n = 20 this way costs about 2,700 multiplications instead of 2.4 · 10¹⁸.

### Step 7: What you may do with it, and what not

**One after the other: multiply.** If A enlarges by 5 and B by 2, then "first A, then B" enlarges by 10:

$$\det(BA) = \det B \cdot \det A$$

So det(BA) = det(AB), although BA and AB are usually different machines.

**Twice the matrix is not twice the determinant.** In the machine 2A *both* edges are twice as long, so the area is four times as large. In space it is eight times: det(cA) = cⁿ det A.

**There is no rule for sums.** det I = 1, and det(I + I) = 4 in the plane, not 2.

**It is a factor for areas and not for lengths.** Pull a piece of sheet to twice its length and let it become half as wide. The determinant is 1, and still it may tear. *The number tells you nothing about the shape.* Lesson 12.15 finds the largest stretch of a machine.

**And it does not say how close a machine is to losing something.** Many programs test "is the determinant nearly 0?" to find out whether a matrix is dangerous. This is wrong, and Example 3 shows why.

## Where the formula comes from

The sliding works for every size. But how do you know that the rule with crossing out always gives the volume? It follows from three facts that you can see.

**Fact 1.** The unit square, or unit cube, has the volume 1.

**Fact 2.** *If two edges are equal, the volume is 0.* The tile is flat.

**Fact 3.** *In each single edge the volume is linear.* If one edge becomes k times as long, the volume becomes k times as large. And if one edge is a sum $$\mathbf v + \mathbf w$$, while all the others stay, the volumes add up:

$$\det(\mathbf u, \mathbf v + \mathbf w) = \det(\mathbf u, \mathbf v) + \det(\mathbf u, \mathbf w)$$

The base $$\mathbf u$$ is the same three times, and the heights add up. (Heights to the other side of the base count as negative. That is the true reason for the signs. Without signs Fact 3 would be wrong.)

{% include figure.html name="dt-add" caption="Three tiles on the same base. The third arrow is the sum of the two others, so its height is the sum of their heights, and the same is true for the areas." %}

**From this follows the sliding.** $$\det(\mathbf u, \mathbf v + k\mathbf u) = \det(\mathbf u, \mathbf v) + k\det(\mathbf u, \mathbf u)$$, and the last one is 0.

**And the change of sign.** Two equal edges give 0, so also $$\det(\mathbf u + \mathbf v, \mathbf u + \mathbf v) = 0$$. Multiply out like brackets. The parts with two equal edges vanish, and $$\det(\mathbf u, \mathbf v) + \det(\mathbf v, \mathbf u) = 0$$ is left. So a swap changes the sign.

**And the formula.** Write each column with the standard basis and multiply out:

$$\begin{aligned} &\det(a\mathbf e_1 + c\mathbf e_2,\; b\mathbf e_1 + d\mathbf e_2) \\[4pt] &= ab\cdot 0 + ad\cdot 1 + cb\cdot(-1) + cd\cdot 0 \end{aligned}$$

That is ad − bc. *There is only one number that obeys the three facts, and here it is.* In space the same calculation leaves six terms. Each takes one number out of every column, and never two from the same row, because otherwise two edges would be equal. Its sign is + or −, depending on whether you need an even or an odd number of swaps to put the basis in order. The rule with crossing out only sorts these six terms. In n dimensions there are n! terms. That is why Step 6 is needed.

**Rows and columns have equal rights.** "One number from every column, never two from one row" is the same as "one from every row, never two from one column". And the number of swaps is even or odd for both. So the same terms appear with the same signs: $$\det A^{\mathsf T} = \det A$$.

**The determinant of a product.** A enlarges every volume by det A, and then B enlarges the result by det B. For the signs count how often the picture was turned over.

**A formula for unknowns.** In $$x_1\mathbf a_1 + x_2\mathbf a_2 = \mathbf b$$ put $$\mathbf b$$ in place of the first column. Slide the part with $$\mathbf a_2$$ away:

$$\begin{aligned} \det(\mathbf b, \mathbf a_2) &= \det(x_1\mathbf a_1 + x_2\mathbf a_2,\; \mathbf a_2) \\ &= x_1\det(\mathbf a_1, \mathbf a_2) \end{aligned}$$

So each unknown is a *ratio of two areas*:

$$x_1 = \frac{\det(\mathbf b, \mathbf a_2)}{\det(\mathbf a_1, \mathbf a_2)}$$

This is called **Cramer's rule**. It works for any size: put $$\mathbf b$$ in place of the column whose unknown you want. For numbers the staircase is quicker. But if there are letters in the equations, this rule gives you the finished formula.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** The determinant is the area of the tile between the columns, and so the factor for all areas. Slide the edges until the tile stands straight, and multiply. A minus means mirrored, a zero means flattened. Volume is linear in each edge, and zero if two edges are equal. Everything else follows from that. And whoever asks about lengths, or about "nearly singular", needs another number.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: How heavy is copper?

The atoms in a piece of copper stand in order like oranges on a market stall. X-rays show the pattern. There are cubes with the edge a = 0.3615 nanometres, with an atom in each corner and one in the middle of each face. Take one corner of one cube. The nearest neighbours of this atom inside the cube are three, in the middle of the three faces that meet there. (With the cubes all around there are twelve.) A single atom has the mass 1.055 · 10⁻²² grams.

**Asked.** The mass of a cubic centimetre of copper, from these numbers alone.

**Plan.** Take the arrows to these three neighbours as edges of a slanted box. Copies of this box fill the whole space, and there is one atom for each box. So the density is the mass of one atom divided by the volume of one box, and the volume is a determinant.

**Work.** The middle of a face is half an edge away in two directions and not at all in the third:

$$A = \frac a2\begin{pmatrix} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{pmatrix}$$

*The table without the factor.* Cross out along the first row: 0 − 1 · (0 − 1) + 1 · (1 − 0) = 2.

*The factor* stands in front of *three* columns, so it counts three times:

$$\det A = \left(\frac a2\right)^3\cdot 2 = \frac{a^3}{4}$$

a³ = 0.04724 cubic nanometres, and a quarter of it is 0.01181. A centimetre has 10⁷ nanometres, so this is 1.181 · 10⁻²³ cubic centimetres. The density is

$$\frac{1.055\cdot 10^{-22}}{1.181\cdot 10^{-23}} = 8.93$$

grams for a cubic centimetre.

**Close.** Tables give values between 8.93 and 8.96. *From a pattern of X-rays and the mass of one atom you know how heavy a pot is.*

*Check in another way.* The cube has 8 corners, and each belongs to 8 cubes. It has 6 faces, and each belongs to 2. That makes 1 + 3 = 4 atoms in the volume a³, so one atom has a³/4 ✓.

*What if somebody chooses other neighbours?* Take the columns (1, 1, 0), (1, −1, 0) and (0, 1, 1), again times a/2. The table has the determinant 1 · (−1 − 0) − 1 · (1 − 0) + 0 = −2. The size is the same. It has to be, because there is still one atom for each box. The minus only says that these three arrows follow one another in the other direction.

### Example 2: Your move. The colours of a screen

Each point of a screen has three tiny lamps: red, green and blue. All other colours are mixtures. There is a chart in which every colour that people can see has a place. It is made so that *a mixture of two colours lies on the line between them,* closer to the one of which there is more. In this chart the lamps of an ordinary screen have the places

$$\begin{aligned} R &= (0.64,\; 0.33) \\ G &= (0.30,\; 0.60) \\ B &= (0.15,\; 0.06) \end{aligned}$$

- (a) Which colours can this screen show? Find the area of this region. (Begin at B, and take the arrows to R and to G.)
- (b) Daylight has the place (0.3127, 0.3290). In which shares must the three lamps be mixed to make this white? Use Cramer's rule.
- (c) A green laser pointer has the place (0.17, 0.80). Try to mix it.
- (d) A more expensive screen has the lamps (0.68, 0.32), (0.265, 0.69), and the same blue. By how much is its region larger?
- (e) The advertisement for the expensive screen says: "36 per cent more colours." What do you think of that?

{% include figure.html name="dt-colours" caption="The two screens in the colour chart. The smaller triangle is the ordinary screen, the larger one the expensive screen. The point in the middle is daylight." %}

<details class="check" markdown="1">
<summary>Part (a): the region</summary>

All mixtures of three lamps fill the triangle between them. The arrows are $$\mathbf r = R - B = (0.49, 0.27)$$ and $$\mathbf g = G - B = (0.15, 0.54)$$. The tile has

$$\begin{aligned} \det(\mathbf r, \mathbf g) &= 0.49\cdot 0.54 - 0.15\cdot 0.27 \\ &= 0.2241 \end{aligned}$$

The triangle is half of it: 0.112.

</details>

<details class="check" markdown="1">
<summary>Part (b): white</summary>

From B to daylight the arrow is $$\mathbf w = (0.1627, 0.2690)$$. We look for the shares with $$x_R\mathbf r + x_G\mathbf g = \mathbf w$$. What is left up to 1 is the share of blue.

$$\begin{aligned} \det(\mathbf w, \mathbf g) &= 0.1627\cdot 0.54 - 0.15\cdot 0.2690 \\ &= 0.0475 \\ \det(\mathbf r, \mathbf w) &= 0.49\cdot 0.2690 - 0.1627\cdot 0.27 \\ &= 0.0879 \end{aligned}$$

Red: 0.0475/0.2241 = 0.21. Green: 0.0879/0.2241 = 0.39. Blue: 0.40.

*What have you calculated?* Daylight cuts the triangle into three small ones. Each share is the part of the area that lies *opposite* the lamp. If the point moves towards red, the triangle opposite red grows.

</details>

<details class="check" markdown="1">
<summary>Part (c): the laser</summary>

$$\mathbf w = (0.02, 0.74)$$. For red: 0.02 · 0.54 − 0.15 · 0.74 = −0.1002, and −0.1002/0.2241 = −0.45. *A negative share.* You would have to take red light away, and a lamp cannot do that. The point lies on the other side of the line from B to G. No photo of a green laser on a screen shows its true colour. (This is also the reason why the sign of an area is useful. It tells you on which side of an edge you are.)

</details>

<details class="check" markdown="1">
<summary>Part (d): the expensive screen</summary>

The arrows are (0.53, 0.26) and (0.115, 0.63): 0.3339 − 0.0299 = 0.3040. And 0.3040/0.2241 = 1.36. The region is 36 per cent larger.

</details>

<details class="check" markdown="1">
<summary>Part (e): the advertisement</summary>

The number is right, and the sentence is not. An area in a chart is not a number of colours. It depends on the chart. If you drew the chart anew with a *matrix*, both triangles would be enlarged by the same factor, and the ratio would stay. But there is another common chart that is made so that equal distances look roughly equally different to the eye. It comes from the first one with a formula in which you also divide. That is not a matrix. There the same two screens have the ratio 1.26. *The ratio of two areas is only safe as long as everything is linear.*

</details>

### Example 3: Off the usual path. The instrument that was refused

A laboratory has an instrument with ten sensors. Each sensor reacts to one gas only and gives 0.1 volts for each unit. So its matrix is 0.1 times the identity, with ten rows. The program that is to calculate the amounts from the volts begins with a safety test: "If the determinant is smaller than 0.000001 (without its sign), stop. The matrix has practically no inverse."

A second instrument has two sensors, and both react to both gases. Its matrix is

$$\begin{pmatrix} 1000 & 999 \\ 999 & 998 \end{pmatrix}$$

**The wrong turn.** The program refuses the first instrument: the determinant is 0.1¹⁰ = 0.0000000001. It lets the second one through: 998,000 − 998,001 = −1. "That is far away from 0."

**What went wrong.** Look at the inverses. For the first it is 10 times the identity. Nothing could be more harmless. For the second it is

$$\begin{pmatrix} -998 & 999 \\ 999 & -1000 \end{pmatrix}$$

There was one unit of each gas in the room, so the true readings are 1,999 and 1,997. The first sensor shows 1,999.5. Then the program says: 1 − 998 · 0.5 = −498 units of the first gas and 1 + 999 · 0.5 = 500.5 of the second. *The program has thrown out the good instrument and trusts the useless one.*

The determinant depends on the units. Write the volts of the first instrument in millivolts. Then the matrix is 100 times the identity, and the determinant is 10²⁰. Not a single wire has changed.

**How to notice.** *Change the units in your head.* If your measure of danger changes with them, it does not measure danger. And think of the number of rows. A factor of 0.1 in each of ten directions is quite normal, and it makes 10⁻¹⁰.

**The right way.** Ask how large the tile *could* be with edges of these lengths. It is largest when all edges are at right angles to each other. Then its volume is the product of the lengths. So compare:

$$\frac{\lvert\det A\rvert}{\lvert\mathbf a_1\rvert\,\lvert\mathbf a_2\rvert\cdots\lvert\mathbf a_n\rvert}$$

This lies between 0 and 1, and the units cancel, as long as all outputs are in the same unit. (If one sensor shows volts and another one degrees, first divide each row by the error that its sensor can have.) For the first instrument it is 1, the best possible value. For the second it is 1/(1413.5 · 1412.1) = 0.0000005. The two columns point in almost the same direction. (For two columns this number is the sine of the angle between them.)

This is a good first look, and a column of small numbers does not frighten it. The whole truth about the errors comes with lesson 12.15.

{% include figure.html name="dt-two" caption="Two tiles. The one on the left is tiny, and its edges are at right angles. The one on the right has a larger area and is almost flat. Only the second one is dangerous." %}

## What people get wrong

**They take a small determinant for a sign of danger.** *How to notice:* the verdict changes if you write metres in place of centimetres.

**They write det(2A) = 2 det A.** The factor stands in every column. *How to notice:* think of a square whose sides are both doubled.

**They multiply a row in order to avoid fractions, and forget the factor.** For a system of equations this does no harm, for a determinant it does. *How to notice:* a move that is not "add a multiple of *another* row" is standing in your work without a note beside it.

**They use the pattern with the diagonals for 4 × 4.** For 3 × 3 some learn to add three products to the lower right and to take away three to the lower left. For 4 × 4 this gives 8 products, but there are 24. *How to notice:* count them.

**They think that a determinant of 1 changes nothing.** A slant has it, and so has a machine that stretches a thousand times and squeezes a thousand times. *How to notice:* ask for the lengths of the columns.

**They throw the minus away.** For an area you may do that. For the question "is this still the same, or a mirror image?" the minus is all that matters. *How to notice:* ask whether it would make a difference if the thing were a glove.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find the determinants. Say in one sentence what each number tells you.

- (a) $$\begin{pmatrix} 4 & 1 \\ 2 & 3 \end{pmatrix}$$
- (b) $$\begin{pmatrix} 2 & -3 \\ -4 & 6 \end{pmatrix}$$
- (c) $$\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$$
- (d) $$\begin{pmatrix} 1 & 2 & 0 \\ 3 & -1 & 2 \\ 0 & 4 & 1 \end{pmatrix}$$
- (e) $$\begin{pmatrix} 2 & 5 & 7 \\ 0 & 3 & 1 \\ 0 & 0 & -1 \end{pmatrix}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 12 − 2 = 10. Areas become ten times as large, and nothing is mirrored.

(b) 12 − 12 = 0. The plane is pressed onto a line. There is no inverse.

(c) 0 − 1 = −1. Areas stay, the picture is mirrored.

(d) Along the first row: 1 · (−1 − 8) − 2 · (3 − 0) + 0 = −9 − 6 = −15. Volumes become 15 times as large, and a left glove becomes a right one.

(e) A triangle: 2 · 3 · (−1) = −6. The 5, the 7 and the 1 could be anything.

**Check.** (d) along the third row: −4 · (1 · 2 − 0 · 3) + 1 · (−1 − 6) = −8 − 7 = −15 ✓. (The 4 stands on a − of the chessboard.)

**Answer:** 10, 0, −1, −15, −6.

</details>

**2.** A is a 3 × 3 matrix with det A = 5. What is the determinant of

- (a) $$A^{-1}$$
- (b) 2A
- (c) −A
- (d) A²
- (e) A with the first two columns swapped
- (f) A after four times column 1 was added to column 3
- (g) A with the second row multiplied by 3
- (h) $$A^{\mathsf T}A$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1/5. (b) 2³ · 5 = 40. (c) (−1)³ · 5 = −5. In the plane it would be +5, because there −A is a half turn. In space −A turns a left glove into a right one. (d) 25. (e) −5. (f) 5, that was only sliding. (g) 15. (h) 5 · 5 = 25. *A matrix of the form $$A^{\mathsf T}A$$ never has a negative determinant.*

**Check.** Try it with diag(5, 1, 1): 2A is diag(10, 2, 2), and that gives 40 ✓.

**Answer:** 1/5, 40, −5, 25, −5, 5, 15, 25.

</details>

**3.** *Two students, two results.* Both find the determinant of the same matrix with the staircase, and both begin with the same two moves (row 2 minus 2 times row 1, row 3 minus 3 times row 1):

$$\begin{aligned} &\begin{pmatrix} 2 & 1 & 3 \\ 4 & 5 & 1 \\ 6 & 2 & 4 \end{pmatrix} \\[4pt] &\to\begin{pmatrix} 2 & 1 & 3 \\ 0 & 3 & -5 \\ 0 & -1 & -5 \end{pmatrix} \end{aligned}$$

Student 1 adds a third of row 2 to row 3. Student 2 does not like fractions and replaces row 3 by "three times row 3 plus row 2".

- (a) What do the two get?
- (b) Who is right? Check by crossing out.
- (c) What should the other student have written beside the move?
- (d) If the matrix belongs to a system of equations, is the move of student 2 allowed there?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Student 1: the last row becomes (0, 0, −20/3), and 2 · 3 · (−20/3) = −40. Student 2: (0, 0, −20), and 2 · 3 · (−20) = −120.

(b) 2 · (20 − 2) − 1 · (16 − 6) + 3 · (8 − 30) = 36 − 10 − 66 = −40. Student 1 is right.

(c) "Row 3 was multiplied by 3, so divide by 3 at the end." −120/3 = −40.

(d) Yes. An equation stays true when both sides are multiplied by 3. The solutions do not change, but the size of the box does. *The staircase for solutions and the staircase for determinants have different bookkeeping.*

**Check.** −120 = 3 · (−40) ✓.

**Answer:** (a) −40 and −120. (b) Student 1. (c) Divide by 3. (d) Yes.

</details>

**4.** For which numbers k has this matrix no inverse? Describe for each of them what happens to space.

$$\begin{pmatrix} k & 1 & 1 \\ 1 & k & 1 \\ 1 & 1 & k \end{pmatrix}$$

<details class="check" markdown="1">
<summary>Solution</summary>

Crossing out: k(k² − 1) − (k − 1) + (1 − k) = k(k² − 1) − 2(k − 1). Take out k − 1, which you find in all parts:

$$\begin{aligned} &(k - 1)\,(k(k + 1) - 2) \\ &= (k - 1)(k^2 + k - 2) \\ &= (k - 1)^2(k + 2) \end{aligned}$$

*k = 1:* all three columns are (1, 1, 1). The whole space is pressed onto one *line*. (The factor k − 1 appears twice. It is no accident that two dimensions are lost.)

*k = −2:* the three columns add up to 0, so the third is a mixture of the two others. They still span a *plane*, and the space is pressed onto it.

**Check.** k = 3: 4 · 5 = 20. Directly: 3 · 8 − 2 − 2 = 20 ✓.

**Answer:** k = 1 (onto a line) and k = −2 (onto a plane).

</details>

**5.** True or false? A and B are square. Give a reason or a counterexample.

- (a) If det A = 1, then A changes no lengths.
- (b) If all numbers in A are positive, then det A is positive.
- (c) det(AB) = det(BA).
- (d) If all numbers in A are whole and det A is 1 or −1, then all numbers in $$A^{-1}$$ are whole.
- (e) If $$A^{\mathsf T}A = I$$, then det A is 1 or −1.
- (f) If det A = det B, then A = B.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *False.* The slant with the columns (1, 0) and (3, 1): the second arrow has become √10 long.

(b) *False.* Rows (1, 2) and (2, 1): −3.

(c) *True.* Both are det A · det B, and numbers may be swapped.

(d) *True.* By Cramer's rule each number in the inverse is one determinant of whole numbers divided by det A. In the numerator you only add and multiply whole numbers, and dividing by 1 or −1 leaves them whole. (That is why the inverse of the three weighing slips in lesson 12.7 had only whole numbers.)

(e) *True.* $$(\det A)^2 = \det A^{\mathsf T}\det A = \det I = 1$$. The turns have 1, the mirrors −1.

(f) *False.* A turn by 10° and the identity.

**Check.** (d) with the rows (2, 1) and (5, 3): det = 1, inverse (3, −1), (−5, 2) ✓.

**Answer:** (a) false, (b) false, (c) true, (d) true, (e) true, (f) false.

</details>

### In the wild

**6.** *How many trees?* A fruit grower plants apple trees in a regular net. From each tree there is an arrow $$\mathbf u$$ to the next tree in the row and an arrow $$\mathbf v$$ to a tree in the next row, in metres.

- (a) Square net: $$\mathbf u = (5, 0)$$, $$\mathbf v = (0, 5)$$. How many trees stand on a hectare (10,000 square metres)?
- (b) Now each second row is shifted by half a step, and the rows move closer: $$\mathbf v = (2.5, 4.33)$$. How far is it now from a tree to its nearest neighbours? How many trees are there on a hectare?
- (c) A drone measures the net of a neighbour: $$\mathbf u = (4, 1)$$, $$\mathbf v = (1, 5)$$. How many trees are there, and what is the smallest distance?
- (d) The neighbour describes the same orchard with the arrows (5, 6) and (9, 7). Is it the same net? Another person writes (5, 6) and (3, −4). And that?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each tree owns a tile of 25 square metres. 400 trees.

(b) In the row it is 5 metres. To the next row √(2.5² + 4.33²) = 5.00, and also to the tree on the other side. The tile has 5 · 4.33 = 21.65 square metres, so there are 462 trees. *Not a single tree has less room to its nearest neighbour, and there are 15 per cent more of them.*

(c) 20 − 1 = 19 square metres, 526 trees. The distances: √17 = 4.12, √26 = 5.10, and from the tip of one arrow to the tip of the other (3, −4), that is 5. The smallest is 4.12 metres.

(d) (5, 6) = $$\mathbf u + \mathbf v$$ and (9, 7) = $$2\mathbf u + \mathbf v$$. The tile has 35 − 54 = −19, so the same size. And the way back also needs only whole steps: $$\mathbf u$$ = (9, 7) − (5, 6), and $$\mathbf v$$ = 2 · (5, 6) − (9, 7). So the two nets have the same trees. For (5, 6) and (3, −4) it is −20 − 18 = −38. The tile is twice as large. This net reaches only every second tree.

*The same orchard can be described by very different tiles, and all of them have the same area.* The other way round you need more. The arrows (19, 0) and (0, 1) have the area 19 too, and they are another net. But if you know that both arrows lead from tree to tree, the area alone tells you whether the net misses some.

**Check.** 2 · (5, 6) − (9, 7) = (1, 5) ✓.

**Answer:** (a) 400. (b) 5.00 m, 462. (c) 526, 4.12 m. (d) Yes; no, that one misses half of the trees.

</details>

**7.** *Spearmint or caraway.* A carbon atom in a molecule holds four neighbours, which point to the corners of a pyramid. If all four are different, there are two such molecules. They are mirror images, like a left and a right glove. For the substance carvone one of them smells of spearmint and the other of caraway. A program finds out which one it has. It takes the arrows from the carbon to three of the neighbours, in a fixed order, and looks at the sign of the determinant.

$$\begin{aligned} \mathbf a &= (1, 1, 1) \\ \mathbf b &= (1, -1, -1) \\ \mathbf c &= (-1, 1, -1) \end{aligned}$$

- (a) Find the determinant with these three columns.
- (b) What happens to it when the whole molecule tumbles through the room? When a colleague lists b before a?
- (c) A file from another program counts the third coordinate downwards instead of upwards. What does the program say now? What would happen in the laboratory?
- (d) For another molecule the program finds 0.02 instead of a number near 4. What do you suspect?

<details class="check" markdown="1">
<summary>Solution</summary>

(a)

$$\begin{aligned} &\det\begin{pmatrix} 1 & 1 & -1 \\ 1 & -1 & 1 \\ 1 & -1 & -1 \end{pmatrix} \\ &= 1\cdot(1 + 1) - 1\cdot(-1 - 1) - 1\cdot(-1 + 1) \\ &= 4 \end{aligned}$$

(b) A turn R has the determinant 1, and det(RA) = det R · det A = 4. The answer does not depend on how the molecule lies. That is why this test is a good one. Another order of the first two gives −4. *So the order must be agreed on, or the sign means nothing.*

(c) diag(1, 1, −1) is a mirror, and the result is −4. The program takes spearmint for caraway. With a medicine this can be the difference between one that works and one that does not. All distances and all angles in the file are right, so no test that looks at these will notice it.

(d) First look at the lengths of the arrows, as in Example 3. In a file with units ten times as large, the same molecule has 0.004 in place of 4, and nothing is wrong with it. But if the arrows are about as long as usual, then they lie almost in one plane. For a carbon atom with four neighbours this is not possible. Probably an atom has been given a wrong place.

**Check.** The fourth arrow is −a − b − c = (−1, −1, 1). Taking a, b and this one: slide a and b away, and det(a, b, −c) = −4. *If you leave out another neighbour, you need the other order.*

**Answer:** (a) 4. (b) Stays; becomes −4. (c) −4, the wrong smell. (d) Other units, or, if the lengths are as usual, a wrong position in the file.

</details>

**8.** *Can moonlight set paper on fire?* In lesson 12.7 a lens was a matrix that works on height and slope of a ray. Take a magnifying glass with 50 millimetres diameter and f = 100, and a piece of paper 100 millimetres behind it:

$$\begin{aligned} &\begin{pmatrix} 1 & 100 \\ 0 & 1 \end{pmatrix}\begin{pmatrix} 1 & 0 \\ -0.01 & 1 \end{pmatrix} \\ &= \begin{pmatrix} 0 & 100 \\ -0.01 & 1 \end{pmatrix} \end{aligned}$$

- (a) Find the determinant of the lens, of the distance, and of the whole. Why does every arrangement of lenses and distances have the same one?
- (b) The Sun is not a point. Its rays arrive with slopes between −0.00465 and 0.00465. At the lens they fill a rectangle in the plane of heights and slopes. How large is its area? How large is the spot on the paper?
- (c) How many times stronger is the light in the spot than plain sunlight? (Compare the areas of the lens and the spot.)
- (d) Somebody wants to make the spot smaller with more lenses. What does the determinant say about that? Take slopes between −1 and 1 as the utmost that is possible, and find the smallest spot and the greatest strength.
- (e) The full Moon looks just as large as the Sun. Its light is about 400,000 times weaker. Can any lens in the world set paper on fire with it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each lens has 1 · 1 − 0 = 1 and each distance too. The whole has 0 · 1 − 100 · (−0.01) = 1. A product of ones is one.

(b) The rectangle is 50 wide and 0.0093 high, and has the area 0.465. On the paper the height is 100 · u, whatever the height at the lens was. So it lies between −0.465 and 0.465, and the spot is 0.93 millimetres wide. *The burning spot is a picture of the Sun.*

(c) (50/0.93)² = 2,890 times.

(d) The area 0.465 in the plane of heights and slopes *cannot become smaller*, because every arrangement has the determinant 1. If you want fewer heights, you need more slopes. The slopes reach from −1 to 1 at most, that is 2. Then the spot is at least 0.465/2 = 0.2325 millimetres wide, and the light at most (50/0.2325)² times as strong, about 46,000 times.

(e) 46,000 times moonlight is only about a ninth of plain sunlight. *You cannot even warm the paper as much as the Sun does.* No lens can help, however large. (A larger lens collects more light, but its rectangle is larger too, and so is the spot.)

**Check.** 2 · 0.2325 = 0.465, the old area ✓. 46,000/400,000 = 0.12 ✓.

**Answer:** (a) 1 each time. (b) 0.465; 0.93 mm. (c) 2,890. (d) At least 0.23 mm, at most 46,000 times. (e) No.

</details>

**9.** *Who pays the tax?* At a price of p euros customers buy q = a − d·p boxes of eggs a day. The farmers offer q = s·(p − t) boxes, where t is a tax that they must hand over for each box. The letters a, d and s are positive numbers.

- (a) Bring both equations into the form "number · p + number · q = …" and find p with Cramer's rule, with all letters.
- (b) By how much does the price rise if the tax rises by 1 euro? Who pays the tax, the customers or the farmers?
- (c) Put in a = 90, d = 3, s = 2 and t = 0. Then t = 5. What do the customers pay, what is left for the farmers, how many boxes are sold?
- (d) When do the customers pay nearly everything? Think of an example.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) d · p + q = a and s · p − q = s · t. The determinant is −d − s. For p put the right side in place of the first column: −a − s · t. So

$$p = \frac{-a - st}{-d - s} = \frac{a + st}{d + s}$$

(b) By s/(d + s). That is the share of the customers. The rest, d/(d + s), is missing in the pockets of the farmers. *It does not matter who hands over the money to the state.* What matters is who reacts less.

(c) t = 0: p = 90/5 = 18 and q = 36. t = 5: p = 100/5 = 20 and q = 30. The customers pay 2 euros more, the farmers have 15 left, 3 less. Two fifths and three fifths.

(d) When d is small compared with s: the customers buy almost the same amount at any price. With medicine or petrol for the way to work it is nearly so.

**Check.** With t = 5: demand 90 − 60 = 30 and supply 2 · 15 = 30 ✓.

**Answer:** (a) p = (a + st)/(d + s). (b) By s/(d + s). (c) 18 and 36; 20, 15 and 30. (d) If they cannot do without it.

</details>

**10.** *Which way round?* A print shop has several machines. For each one you must know whether the original has to be mirrored.

- (a) A rubber stamp is pressed on paper. What is the sign of the determinant from the stamp to the paper? How must the letters on the stamp stand?
- (b) In offset printing the plate first prints on a rubber roller, and the roller prints on the paper. How must the letters on the plate stand?
- (c) For a T-shirt the picture is printed on foil. The foil is laid on the cloth *with the ink down* and ironed. While this happens, the cloth is stretched by 5 per cent in width and shrinks by 2 per cent in height. Write down the matrix from the foil, as you see it before you turn it over, to the cloth. How does the ink per square centimetre change?
- (d) In an old camera the film shows a picture with the matrix diag(−0.01, −0.01). A visitor says: "Upside down *and* left and right swapped, so it is mirrored twice as badly." What do you say?
- (e) A machine carries (1, 0) to (0, 2) and (0, 1) to (2, 0). Can you get its result with an ordinary enlarger, if you may turn the page on the table but not turn it over?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Negative. What is on the left of the stamp comes to lie on the right. The letters on the stamp must be mirrored.

(b) Two contacts, and minus times minus is plus. The plate has readable letters. This is a real advantage, because a person can check it.

(c) diag(−1.05, 0.98), determinant −1.029. The picture must be mirrored before it is printed on the foil. The same ink is spread over 1.029 times the area, so there is 1/1.029 = 0.972 of it on each square centimetre, almost 3 per cent less.

(d) The determinant is +0.0001. Two mirrors together are a half turn. Nothing is mirrored. *Turn the film round, and everything is right.*

(e) The columns are (0, 2) and (2, 0), and the determinant is −4. An enlarger and a turn have positive determinants. So it is not possible. You would have to print through the back of the page.

**Check.** (d): the matrix for a turn by 180° is diag(−1, −1), times 0.01 ✓.

**Answer:** (a) −, mirrored. (b) Readable. (c) diag(−1.05, 0.98), 3 per cent less. (d) It is only turned. (e) No.

</details>

### Stretch

**11.** *The square that comes from nowhere.* A square of 8 by 8 is cut into four pieces, as in the picture. The same pieces are laid out as a rectangle of 5 by 13. But 8 · 8 = 64 and 5 · 13 = 65.

{% include figure.html name="dt-puzzle" caption="Left: the square with its four pieces. Right: the same four pieces as a rectangle. Try it with squared paper." %}

- (a) Along the long line in the rectangle there are two different arrows: (8, 3) from the triangle and (5, 2) from the other piece. Find the determinant. What does it say about the line?
- (b) How wide is the gap at its widest place? (One square on the paper is 1 wide.)
- (c) Do the same with a square of 13 by 13 and a rectangle of 8 by 21. The arrows are (13, 5) and (8, 3). What happens now?
- (d) The numbers 2, 3, 5, 8, 13, 21 are Fibonacci numbers. In lesson 12.5 the matrix G with the rows (1, 1) and (1, 0) had them in its powers. Show with a determinant that $$F_{n+1}F_{n-1} - F_n^2 = (-1)^n$$ for all n.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 8 · 2 − 5 · 3 = 1. The two arrows do not lie on one line. Between them there is a slanted tile with the area 1, and *that is the missing square*. It is a thin gap, from one corner of the rectangle to the other.

(b) Take the edge (8, 3) as the base of this tile. It is √73 = 8.54 long. Base times height is 1, so the height is 1/8.54 = 0.117. On paper with squares of 5 millimetres that is six tenths of a millimetre. You take it for bad cutting.

(c) 13 · 3 − 8 · 5 = −1. The sign has changed: now the pieces *overlap*, and 8 · 21 = 168 is one less than 169.

(d) $$G^n$$ has the rows $$(F_{n+1}, F_n)$$ and $$(F_n, F_{n-1})$$. Its determinant is the left side. But det G = 0 − 1 = −1, and the determinant of a product is the product of the determinants, so $$\det G^n = (-1)^n$$. *No calculation with Fibonacci numbers was needed.*

**Check.** n = 6: 13 · 5 − 8² = 65 − 64 = 1 ✓.

**Answer:** (a) 1; the line is a gap. (b) 0.117 of a square. (c) −1; they overlap by one square. (d) Both sides are $$\det G^n$$.

</details>

**12.** *One parabola through three points.* You are looking for $$y = c_0 + c_1x + c_2x^2$$ through three points with the places $$x_1, x_2, x_3$$. This gives three equations with the matrix

$$V = \begin{pmatrix} 1 & x_1 & x_1^2 \\ 1 & x_2 & x_2^2 \\ 1 & x_3 & x_3^2 \end{pmatrix}$$

- (a) Find det V for the places 1, 2 and 4.
- (b) Show with row moves that in general

$$\begin{aligned} \det V &= (x_2 - x_1)(x_3 - x_1) \\ &\quad\cdot(x_3 - x_2) \end{aligned}$$

- (c) What follows for the question of how many parabolas go through three points?
- (d) For the years 1000, 1001 and 1002 the determinant is 2. For −1, 0 and 1 it is also 2. Compare both with the largest possible box, as in Example 3. What is the advice for your next calculation with years?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1 · (32 − 16) − 1 · (16 − 4) + 1 · (4 − 2) = 16 − 12 + 2 = 6.

(b) Take row 1 from the two others. The second row becomes $$(0,\; x_2 - x_1,\; x_2^2 - x_1^2)$$, and the last number is $$(x_2 - x_1)(x_2 + x_1)$$. Take the factor $$x_2 - x_1$$ out of row 2 and $$x_3 - x_1$$ out of row 3. What is left is

$$\begin{aligned} &\det\begin{pmatrix} 1 & x_1 & x_1^2 \\ 0 & 1 & x_2 + x_1 \\ 0 & 1 & x_3 + x_1 \end{pmatrix} \\ &= (x_3 + x_1) - (x_2 + x_1) = x_3 - x_2 \end{aligned}$$

(c) If the three places are different, no factor is 0. Then there is exactly one solution for all values y. *Through three points with different places x there is exactly one curve of this form.* (It may be a straight line, if $$c_2 = 0$$ comes out.) If two places are equal, the determinant is 0. Then there are two cases. Either the two points contradict each other, and no curve fits. Or they are one and the same point, and many parabolas pass through the two that are left.

(d) For −1, 0, 1 the columns have the lengths √3, √2, √2, with the product 3.46. The ratio is 2/3.46 = 0.58. For the years the lengths are 1.73, 1,734 and 1,735,520, and the ratio is 0.0000000004. The three columns point in almost the same direction. *Do not count from the birth of Christ but from the middle of your data.* The parabola is the same, and the errors stay small.

**Check.** (a): (2 − 1)(4 − 1)(4 − 2) = 6 ✓.

**Answer:** (a) 6. (b) See above. (c) Exactly one if the places are different. (d) 0.58 against 4 · 10⁻¹⁰; count from the middle.

</details>

**13.** *How many ways to clear the snow?* Four villages A, B, C, D are connected by five paths: A–B, B–C, C–D, D–A and A–C. After a night of snow the few workers want to clear as few paths as possible so that one can get from each village to each other one. For that they need three paths. *How many different choices are there?* In 1847 Gustav Kirchhoff, who was working on electric circuits, found a way with a determinant. Write a table: on the diagonal the number of paths at each village, and −1 wherever two villages have a path. Then cross out the row and the column of *one* village, for example A. For B, C, D this leaves

$$M = \begin{pmatrix} 2 & -1 & 0 \\ -1 & 3 & -1 \\ 0 & -1 & 2 \end{pmatrix}$$

{% include figure.html name="dt-villages" caption="The four villages and their five paths." %}

- (a) Find det M. Check it by counting: which choices of three paths do *not* work?
- (b) A sixth path from B to D is built. How many choices are there now?
- (c) What is the determinant of the full table with all four villages? Give a reason without calculating.
- (d) *Why does it work?* Look at one path, say A–B. In M it only appears in the 2 at the upper left. Write the first column as a sum of two columns, one of them (1, 0, 0). What do the two determinants count?
- (e) What does it mean if det M = 0?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2 · (6 − 1) + 1 · (−2 − 0) = 10 − 2 = 8. Counting: of five paths you can choose three in 10 ways. Two of these are closed triangles (A–B–C and A–C–D), and they leave one village out. 10 − 2 = 8 ✓.

(b) Now B and D have three paths each, and there is a −1 between them:

$$\begin{aligned} &\det\begin{pmatrix} 3 & -1 & -1 \\ -1 & 3 & -1 \\ -1 & -1 & 3 \end{pmatrix} \\ &= 3\cdot 8 + 1\cdot(-4) - 1\cdot 4 = 16 \end{aligned}$$

One more path, and twice as many ways. *The number says how safe a network is.*

(c) 0. In each row the numbers add up to 0, so the four columns add up to the zero column, and one of them is a mixture of the others.

(d) (2, −1, 0) = (1, −1, 0) + (1, 0, 0). The volume is linear in each column, so

$$\begin{aligned} \det M &= \det\begin{pmatrix} 1 & -1 & 0 \\ -1 & 3 & -1 \\ 0 & -1 & 2 \end{pmatrix} \\ &\quad + \det\begin{pmatrix} 3 & -1 \\ -1 & 2 \end{pmatrix} \end{aligned}$$

The first one is the table *without* the path A–B. The second one, in which B has been crossed out too, is the table in which A and B are *one* village. The number of choices splits in the same way: choices without this path, and choices with it. In the second case A and B are already connected and count as one. *Both numbers obey the same rule.* Go on in this way, always with a path at A, until A has none left. If there is no other village by then, both numbers are 1. If there is one, A is cut off. Then no choice works, and in the table the numbers in each row add up to 0, so the determinant is 0 as well. So the two numbers are always equal.

(e) No choice works. Some village has no connection with the others.

**Check.** (d): 1 · (6 − 1) + 1 · (−2) = 3 and 6 − 1 = 5, together 8 ✓.

**Answer:** (a) 8. (b) 16. (c) 0, the columns add up to zero. (d) The choices without and with the path. (e) The network is in pieces.

</details>

## In a paper

Alex Kulesza and Ben Taskar, "Determinantal point processes for machine learning", Foundations and Trends in Machine Learning 5 (2012), pages 123 to 286.

You search for pictures of "jaguar". The ten best results are ten times nearly the same photo of the animal. Each of them is a good answer. Together they are a bad one, because perhaps you meant the car. A search engine that judges each result on its own cannot see that. It needs a number for a whole *group* of results: large if all of them are good *and* different from each other.

The authors use a number that you know. Each result i gets a vector $$\mathbf b_i$$. Its length says how good the result is, and its direction says what it is about. Two results about the same thing point in the same direction. For a group take the box between its vectors. The chance that the group is shown shall be proportional to the *square of the volume*.

> Diverse sets are more probable because their feature vectors are more orthogonal, and hence span larger volumes.

**From volumes to a table.** Write the vectors as columns of a matrix B. Then $$L = B^{\mathsf T}B$$ is the table of all dot products (lesson 12.5). For a group Y keep only the rows and columns of its members. Then

$$\det(L_Y) = (\text{volume of } Y)^2$$

If there are as many vectors as directions, this is just $$\det(B^{\mathsf T}B) = (\det B)^2$$. But the left side can be calculated even if there are two vectors in a space with a thousand directions. *So this is also a rule for the area of a tile that lies slanted in space.* For two vectors it reads

$$\begin{aligned} &\det\begin{pmatrix} \mathbf b_1\cdot\mathbf b_1 & \mathbf b_1\cdot\mathbf b_2 \\ \mathbf b_2\cdot\mathbf b_1 & \mathbf b_2\cdot\mathbf b_2 \end{pmatrix} \\ &= \lvert\mathbf b_1\rvert^2\lvert\mathbf b_2\rvert^2 - (\mathbf b_1\cdot\mathbf b_2)^2 \end{aligned}$$

With the angle θ between them that is $$\lvert\mathbf b_1\rvert^2\lvert\mathbf b_2\rvert^2\sin^2\theta$$, base times height, squared.

**And now the surprise.** To get real chances, you must divide by the sum over *all* groups. For 100 results there are 2¹⁰⁰ groups, and no computer can add them up. But the sum is again a single determinant:

$$\sum_Y \det(L_Y) = \det(L + I)$$

For this the authors use the fact that the determinant is linear in each column. It is the same splitting that you did with the villages in Problem 13.

**Work it.** (a) Three results have the vectors $$\mathbf b_1 = (3, 0)$$, $$\mathbf b_2 = (3, 1)$$ and $$\mathbf b_3 = (0, 2)$$. The first direction stands for "animal", the second for "car". Find L. (b) Find det $$L_Y$$ for all eight groups. (The empty group gets 1.) Which pairs win? Which pair would win if you only looked at how good the results are? (c) Compare the sum with det(L + I), and give the chances. (d) Why does the group of all three have the chance 0? How many different topics can a system show that knows only two directions? (e) Let all vectors have the length 1 and the similarities $$S_{ij} = \mathbf b_i\cdot\mathbf b_j$$. Find the determinant for three results, with all letters. Then put in $$S_{13} = S_{23} = 0.8$$ and $$S_{12} = 0.5$$, and after that $$S_{12} = 0.6$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a)

$$L = \begin{pmatrix} 9 & 9 & 0 \\ 9 & 10 & 2 \\ 0 & 2 & 4 \end{pmatrix}$$

(b) Single results: 9, 10, 4. Pairs: 1 and 2 have 90 − 81 = 9. 1 and 3 have 36 − 0 = 36. 2 and 3 have 40 − 4 = 36. All three: 9 · (40 − 4) − 9 · (36 − 0) + 0 = 0. By goodness alone 1 and 2 would win, with 9 and 10. *But they say nearly the same.* Their tile is long and thin.

(c) 1 + 9 + 10 + 4 + 9 + 36 + 36 + 0 = 105. And

$$\begin{aligned} &\det\begin{pmatrix} 10 & 9 & 0 \\ 9 & 11 & 2 \\ 0 & 2 & 5 \end{pmatrix} \\ &= 10\cdot 51 - 9\cdot 45 = 105 \end{aligned}$$

The good pairs each have the chance 36/105 = 34 per cent, the pair of doubles has 9/105 = 9 per cent.

(d) Three vectors in the plane span no volume. In a space with n directions there is never a group with more than n results. *The machine cannot tell more things apart than it has directions.* (Lesson 12.9 makes a theorem of this.)

(e) Crossing out along the first row:

$$\begin{aligned} 1 &+ 2S_{12}S_{13}S_{23} \\ &- S_{12}^2 - S_{13}^2 - S_{23}^2 \end{aligned}$$

With 0.5: 1 + 0.64 − 0.25 − 0.64 − 0.64 = 0.11. With 0.6: 1 + 0.768 − 0.36 − 0.64 − 0.64 = 0.128. Results 1 and 2 have become *more similar*, and the volume has become *larger*.

</details>

{% include figure.html name="dt-three" caption="The number for a group of three, while the similarity of results 1 and 2 grows. The third result is similar to both, with 0.8. Below 0.28 there are no three such vectors at all." %}

**Read closely.** Under a figure with such boxes the paper says:

> As the similarity between two items increases, the probabilities of sets containing both of them decrease.

For a pair that is true, if the similarity is a positive number. For a group of three you have just seen a counterexample. (Dividing by det(L + I) does not save the sentence. With all lengths 1 the chance goes from 2.0 to 2.3 per cent.) The reason can be seen. If both 1 and 2 are similar to 3, with 0.8, they *must* be similar to one another. The smallest possible value is 0.28, and then the three vectors lie flat in one plane, on both sides of the third. If you move 1 and 2 towards each other, the box first rises out of the plane. The formula shows it too, in Table 1 of the same paper: next to the squares with a minus there is the product $$2S_{12}S_{13}S_{23}$$ with a plus. *A sentence about pairs has slipped into a sentence about sets.* The paper itself remains right, because it calculates with the formula and not with the sentence.

**Four things for a reader.** First, a determinant in a paper about data nearly always means a volume: how much room do these things take up together? Second, $$\det(B^{\mathsf T}B)$$ is a squared volume, even if B is not square. Third, if a sum over all groups turns into one determinant, look for "linear in each column". Fourth, test a sentence about "sets" with three things, not with two. With two there is no room for a surprise.

## In code

Optional. Nothing later depends on it.

The program finds determinants in both ways, with crossing out and with the staircase, and counts the multiplications. The numbers are exact fractions.

```python
from fractions import Fraction
from itertools import combinations

work = 0                                     # multiplications so far


def crossing_out(A):
    global work
    if not A:
        return 1
    total = 0
    for k, x in enumerate(A[0]):
        rest = [row[:k] + row[k + 1:] for row in A[1:]]
        total += (-1) ** k * x * crossing_out(rest)
        work += 1
    return total


def staircase(A):
    global work
    A = [[Fraction(x) for x in row] for row in A]
    n, det = len(A), Fraction(1)
    for j in range(n):
        p = next((i for i in range(j, n) if A[i][j] != 0), None)
        if p is None:
            return Fraction(0)               # no pivot: the box is flat
        if p != j:
            A[j], A[p] = A[p], A[j]
            det = -det                       # a swap turns the sign
        det *= A[j][j]
        for i in range(j + 1, n):
            m = A[i][j] / A[j][j]
            A[i] = [x - m * y for x, y in zip(A[i], A[j])]
            work += n - j
    return det


if __name__ == "__main__":
    print(crossing_out([[0, 2, 1], [1, 3, 2], [2, 4, 7]]),
          staircase([[0, 2, 1], [1, 3, 2], [2, 4, 7]]))
    print("rows  determinant  crossing out  staircase")
    for n in range(2, 10):
        A = [[(i + 2) ** (j + 1) % 11 for j in range(n)] for i in range(n)]
        found, counts = [], []
        for way in (crossing_out, staircase):
            work = 0
            found.append(way(A))
            counts.append(work)
        assert found[0] == found[1]
        print(f"{n:4}  {str(found[1]):>11}  {counts[0]:12,}  {counts[1]:9}")
```

It prints:

```text
-8 -8
rows  determinant  crossing out  staircase
   2            6             4          2
   3          -84            15          8
   4        -1057            64         20
   5        -9439           325         40
   6      -134050         1,956         70
   7      1281868        13,699        112
   8    -21411432       109,600        168
   9   -724136896       986,409        240
```

With 9 rows crossing out already needs four thousand times as much work, and the gap grows with each further row. Both ways always give the same number.

**Your turn.** Rebuild the example of the paper. Go through all groups of the three results, find the determinants, add them up and compare with det(L + I). Then add a fourth result (2, 2), which is about both, and look at which pair is now shown most often.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def groups(vectors):
    """The determinant for each group, as a dictionary, and det(L + I)."""
    n = len(vectors)
    L = [[sum(x * y for x, y in zip(u, v)) for v in vectors] for u in vectors]
    table = {}
    for size in range(n + 1):
        for Y in combinations(range(n), size):
            table[Y] = crossing_out([[L[i][j] for j in Y] for i in Y])
    whole = crossing_out([[L[i][j] + (i == j) for j in range(n)]
                          for i in range(n)])
    return table, whole


for vectors in ([(3, 0), (3, 1), (0, 2)], [(3, 0), (3, 1), (0, 2), (2, 2)]):
    table, whole = groups(vectors)
    print("sum", sum(table.values()), "det(L + I)", whole)
    for Y in combinations(range(len(vectors)), 2):
        print("  results", *[i + 1 for i in Y], f"{table[Y] / whole:.0%}")
```

```text
sum 105 det(L + I) 105
  results 1 2 9%
  results 1 3 34%
  results 2 3 34%
sum 181 det(L + I) 181
  results 1 2 5%
  results 1 3 20%
  results 1 4 20%
  results 2 3 20%
  results 2 4 9%
  results 3 4 9%
```

The six chances do not add up to 100 per cent, because the single results and the empty group have the rest. Result 4 is about both topics. Together with result 1 it is shown as often as the pair 1 and 3: its angle to result 1 is smaller, but it is longer. With 2 and with 3 it is shown less often, because it lies between them.

</details>
