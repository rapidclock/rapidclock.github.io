---
title: "Vectors in Any Number of Dimensions"
description: "A zoo keeper has three sacks of feed and three numbers to hit, and it never comes out. The carbohydrates stop at 36 grams whatever is tried. You find out why, and how to see it before the first scoop. On the way you learn to treat a whole list of numbers as one thing, to mix such lists, and to say exactly what can be mixed from what."
level: Advanced
time: 4 h
math: true
prereqs:
  - /math/trigonometry/vectors-in-the-plane/
  - /math/algebra-refresher/systems-of-linear-equations/
next:
  - /math/linear-algebra/dot-product-length-and-projection/
---

## The problem

A young badger is getting better in a wildlife station. The vet writes down what it must eat in a day: 48 grams of protein, 20 grams of fat and 50 grams of carbohydrates. In the store stand three sacks. One scoop of each holds, in grams:

| | pellets | grain | "Complete" |
| --- | --- | --- | --- |
| protein | 10 | 4 | 12 |
| fat | 4 | 2 | 5 |
| carbohydrates | 2 | 14 | 9 |

"Three numbers to hit, and three sacks to do it with," says the keeper. "Three equations, three unknowns. That must come out."

The keeper begins with four scoops of pellets and two of grain. Protein: 40 + 8 = 48. Fat: 16 + 4 = 20. Perfect. Carbohydrates: 8 + 28 = 36. That is 14 grams short. So the third sack must help. The keeper takes some of it, and a little less of the others, until protein and fat are right again:

| pellets | grain | third | protein | fat | carbs |
| --- | --- | --- | --- | --- | --- |
| 4 | 2 | 0 | 48 | 20 | 36 |
| 3 | 1.5 | 1 | 48 | 20 | 36 |
| 2 | 1 | 2 | 48 | 20 | 36 |
| 0 | 0 | 4 | 48 | 20 | 36 |

Thirty-six, every time. It is as if the third sack were not there. The keeper tries half scoops and quarter scoops for an hour. As soon as protein and fat are right, there are 36 grams of carbohydrates. Never 35, never 37.

{% include figure.html name="vs-feeds" caption="Each sack is an arrow in a space with three directions: protein, fat and carbohydrates. Everything that pellets and grain can make lies in one flat sheet. The arrow of the third sack lies in the same sheet. The ration floats above it." %}

The keeper has counted correctly. There are three sacks and three numbers. But counting is not enough. **What can a set of ingredients make, and what can it never make? How do you see it before you start? And what would a fourth sack have to look like, so that it helps?**

These questions are not about badgers. A printer mixes three inks. A bank mixes shares. A picture on your screen is a mixture of red, green and blue light, and a learning machine mixes its inputs. The answer is the same every time, and you can draw it.

## Building the idea

### Step 1: A list is one thing

The keeper thinks of nine numbers. Think of three things instead. "Pellets" is one thing, with three numbers in it:

$$\mathbf p = \begin{pmatrix} 10 \\ 4 \\ 2 \end{pmatrix} \qquad \mathbf g = \begin{pmatrix} 4 \\ 2 \\ 14 \end{pmatrix}$$

Such a list is a **vector**. Its numbers are its **components**. You know vectors with two components from lesson 6.12, as arrows in the plane, and there a letter carried a small arrow. From now on vectors are printed in bold, $$\mathbf p$$, because most papers do it like that. (By hand, underline the letter.) In formulas the list stands upright. In running text it lies down, to save space: (10, 4, 2).

What can you do with such a list? Two things, and both are obvious if you think of scoops.

*Take more of it.* Three scoops of pellets hold three times as much of everything:

$$3\,\mathbf p = \begin{pmatrix} 3 \cdot 10 \\ 3 \cdot 4 \\ 3 \cdot 2 \end{pmatrix} = \begin{pmatrix} 30 \\ 12 \\ 6 \end{pmatrix}$$

*Pour two together.* Protein adds to protein, fat to fat:

$$\mathbf p + \mathbf g = \begin{pmatrix} 10 + 4 \\ 4 + 2 \\ 2 + 14 \end{pmatrix} = \begin{pmatrix} 14 \\ 6 \\ 16 \end{pmatrix}$$

That is all. There is no third operation in this lesson, and most of linear algebra needs no other. Each place minds its own business. Protein never turns into fat. So all the rules that you know from numbers hold here too, because they hold in each place: the order does not matter, and brackets may be multiplied out, as in $$3(\mathbf p + \mathbf g) = 3\mathbf p + 3\mathbf g$$.

The number of components is the **dimension** of the space in which the vector lives. With three components it is the space around you, and you can still draw it. With 30 components, a blood test, you cannot. But nothing in the two rules asks how long the list is. So we shall draw pictures with two and three components, and use what we see for thirty. The set of all lists with n real numbers is written $$\mathbb R^n$$.

One warning. *The places must mean the same thing.* If one shop writes (protein, fat, carbohydrates) and the other (fat, protein, carbohydrates), you can add the lists, and the result is nonsense. No rule of mathematics will tell you.

### Step 2: So many of this, and so many of that

Everything that the keeper did has one form. Take an amount of each, and add:

$$a\,\mathbf p + b\,\mathbf g + c\,\mathbf k$$

Here $$\mathbf k$$ stands for the third sack. Such a sum is a **linear combination** of the three vectors, and a, b, c are its **amounts**. (Papers also say *coefficients* or *weights*.) The keeper's first try was $$4\,\mathbf p + 2\,\mathbf g$$. You will meet this form so often that you should have a picture for it. In the plane it looks like this:

{% include figure.html name="vs-grid" caption="Two arrows lay a slanted net over the plane. Each point has an address in this net: so many steps along the first arrow, so many along the second. The marked point has the address 2 and 3." %}

An ordinary map has streets that run east and north. Here the streets run along $$\mathbf u$$ and along $$\mathbf v$$. To reach a point, walk so many blocks along the first, and so many along the second. The amounts are the *address* of the point in this net. It does not matter in which order you walk. And points between the streets have addresses with fractions.

Two arrows are enough for the whole plane, as long as the net is a real net. If both arrows point along the same line, then all streets fall together into one, and you never leave it.

### Step 3: The span is everything that can be reached

Take some vectors, and collect *all* their linear combinations, with every possible amount, large, small, negative, fractions. This set is called the **span** of the vectors. It is the answer to the question: what can be made from these?

{% include figure.html name="vs-span" caption="What can be reached in the plane. One arrow reaches only the points of one line. A second arrow in another direction opens the whole plane. A second arrow on the same line brings nothing." %}

| vectors | span |
| --- | --- |
| one, not zero | a line through 0 |
| two, on different lines | a plane through 0 |
| two, on the same line | still only the line |
| three in space, not in one plane | all of space |
| three in space, in one plane | still only the plane |

Look at the third and the fifth row. **A new vector makes the span larger only if it points out of what you have already.** And that is what happened to the keeper. Look at the third sack:

$$\begin{pmatrix} 12 \\ 5 \\ 9 \end{pmatrix} = 1 \cdot \begin{pmatrix} 10 \\ 4 \\ 2 \end{pmatrix} + \tfrac12 \cdot \begin{pmatrix} 4 \\ 2 \\ 14 \end{pmatrix}$$

"Complete" is one scoop of pellets and half a scoop of grain, already mixed. Somebody has poured the first two sacks together, two parts to one, ground them so fine that a scoop and a half now fits into one scoop, and printed a new name on the bag. Whatever you can do with it, you can do without it. So the three sacks reach exactly what two of them reach, a plane, and the ration does not lie in this plane.

Play with it. In the picture you choose the direction of the second arrow and the two amounts. Try to reach the marked point. Then turn the second arrow onto the line of the first.

{% include viz.html type="function-plot" family="mixing" caption="Two arrows and their amounts. The dashed walk goes along the first arrow and then along the second. Can you reach the mark? And what happens when both arrows point along one line?" %}

### Step 4: Is this one in the span?

You do not want to try for an hour. You want to know. With two sacks and a target there are three equations for two amounts:

$$\begin{aligned} 10a + 4b &= 48 \\ 4a + 2b &= 20 \\ 2a + 14b &= 50 \end{aligned}$$

*Two equations find the amounts. The others are the test.* The first two give a = 4 and b = 2, and nothing else (lesson 1.7). (If the two equations say the same thing, so that the amounts stay open, take another pair.) Then the third one must hold by itself: 8 + 28 = 36, and not 50. So the ration is not in the span. No more trying.

You can do this once for all targets. Let the target be (P, F, C). The first two equations give

$$a = \tfrac12 P - F \qquad b = \tfrac52 F - P$$

Put this into the third:

$$C = 2a + 14b = 33F - 13P$$

This is the equation of the plane. **A ration can be mixed exactly if its carbohydrates are 33 times its fat minus 13 times its protein.** Test the three sacks: 33 · 4 − 13 · 10 = 2 ✓, 33 · 2 − 13 · 4 = 14 ✓, and for "Complete" 33 · 5 − 13 · 12 = 9 ✓. There it is again. The third sack gives itself away in one line.

And now the keeper has something to say to the vet. With 48 grams of protein and 50 of carbohydrates the plane needs 20.42 grams of fat. "Would 20.4 grams of fat be all right?" Of course it would. *Not reachable* means: not exactly. How to find the *nearest* point that you can reach is the topic of lesson 12.13.

**A word for the third sack.** Vectors are **linearly dependent** if one of them is a linear combination of the others. Then it is superfluous. If none of them is, they are **linearly independent**, and each of them brings a direction of its own. There is a second way to say it, which treats all of them alike. Bring everything to one side:

$$1\cdot\mathbf p + \tfrac12\cdot\mathbf g - 1\cdot\mathbf k = \mathbf 0$$

*Dependent means: you can walk and come back to the start, although not all amounts are 0.* (The bold $$\mathbf 0$$ is the vector with zeros in all places.) It also works backwards. Take a vector whose amount in the round trip is not 0, bring all the others to the other side and divide by its amount. Then it stands there as a combination of the others. For independent vectors the only way to arrive at $$\mathbf 0$$ is not to walk at all.

What would a useful fourth sack look like? If every amount were allowed, nearly every one would do. It must only fail the test C = 33F − 13P. (Step 5 adds a second condition.) Honey, with (0, 0, 10) a spoon, fails it. And in fact four scoops of pellets, two of grain and 1.4 spoons of honey hit the ration: 36 + 14 = 50.

### Step 5: Which amounts are allowed?

The span allows every amount. Life does not. Ask for the ration (14, 8, 82). It passes the test, 33 · 8 − 13 · 14 = 82 ✓. So it is in the plane. But its amounts are a = −1 and b = 6. You would have to take a scoop of pellets *out* of a bowl of grain. The mathematics says yes, and the keeper says no. The same goes for the fourth sack. Pure fat, (0, 10, 0), fails the test of Step 4 just as honey does. But 3.58 scoops of pellets and 3.06 of grain hit protein and carbohydrates, and they bring 20.42 grams of fat already. So you would need *minus* 0.04 scoops of fat. The ration floats above the sheet, and only an arrow that points to the same side of it can help.

So always ask what the amounts mean. There are four common cases, and each has its own picture:

| amounts | what you reach | example |
| --- | --- | --- |
| any numbers | the span: a whole line, a whole plane | walking back and forth, buying and selling |
| 0 or more | a wedge between the arrows | scoops, jets that can only push |
| 0 or more, and together 1 | the segment between two tips, the triangle between three | a mixture of fixed size, an average |
| whole numbers | single points of the net | coins, moves in a game |

{% include figure.html name="vs-mix" caption="Left: with amounts that are not negative you reach only the wedge between the two arrows. Middle: if the amounts also add up to 1, only the segment between the tips is left. With 0.7 of one and 0.3 of the other you stand at three tenths of the way. Right: with three ingredients it is a triangle." %}

The third row deserves a second look, because you use it all the time without noticing. A mixture of 70 per cent coffee A and 30 per cent coffee B is $$0.7\,\mathbf a + 0.3\,\mathbf b$$. You can also write it as

$$\mathbf a + 0.3\,(\mathbf b - \mathbf a)$$

*Start at A, and go three tenths of the way towards B.* So all mixtures of two things lie on the straight segment between them, whatever the number of components. This is useful backwards. If a sample does not lie on the segment, then it is no mixture of these two, and something else is in it.

### Step 6: Vectors that nobody draws as arrows

A grey picture of 28 by 28 points is a list of 784 brightness values. Write them row after row, and you have one vector in $$\mathbb R^{784}$$. What does $$0.7\,\mathbf a + 0.3\,\mathbf b$$ mean for two pictures? It is one picture shining through the other. That is how films fade from one scene to the next: the amounts run from 1 and 0 to 0 and 1.

{% include figure.html name="vs-picture" caption="Two small pictures with 25 points each, and their mixture with the amounts 0.7 and 0.3. Each point minds its own business. The mixture is a point on the segment between two vectors with 25 components." %}

A second of sound is a list of 44,100 values. If two people speak at once, the microphone receives the sum of two vectors. A polynomial 3 + 5x − 2x² is the list (3, 5, −2), and adding polynomials is adding lists. The prices of all goods in a shop are a vector, and so are the weights of a neural network with a billion places.

What do all of these have in common? *You can take more of them, and you can add them.* Nothing else is needed. That is why it is worth learning this subject once and thoroughly. Whatever you prove about scoops holds for sounds.

## Where the formula comes from

Three facts carry this lesson. Each of them has a short reason.

**A span is flat, and it goes through 0.** Take two things from the span of $$\mathbf u$$ and $$\mathbf v$$, and mix *them*. Do you get out? Try it: $$3\,(2\mathbf u - \mathbf v) + 5\,(\mathbf u + 4\mathbf v) = 11\,\mathbf u + 17\,\mathbf v$$. That is again so many of $$\mathbf u$$ and so many of $$\mathbf v$$. *A mixture of mixtures is a mixture.* So the span is closed: nothing that you do with its members leads out of it. And with all amounts 0 you get $$\mathbf 0$$, so it belongs to every span. That is why a span is never a curved surface, and never a plane that floats above the origin.

From this you also see why the third sack was useless. "Complete" is a mixture, and everything with "Complete" in it is a mixture of mixtures.

**The address is unique exactly if the vectors are independent.** Suppose that one point has two different addresses:

$$a\,\mathbf u + b\,\mathbf v + c\,\mathbf w = a'\,\mathbf u + b'\,\mathbf v + c'\,\mathbf w$$

Bring everything to one side. Then $$(a - a')\,\mathbf u + (b - b')\,\mathbf v + (c - c')\,\mathbf w = \mathbf 0$$, and not all three differences are 0. So the vectors are dependent. Now the other way round. If they are dependent, there is a round trip that ends at $$\mathbf 0$$. You can add this round trip to *any* address, once, twice, or half of it, and you arrive at the same point. So every point that you can reach has endlessly many addresses. The keeper's table shows it. From each row to the next goes the round trip −1, −½, +1, and in the last step it is taken twice.

**When do two arrows open the plane?** Let the target be $$\mathbf w$$. You need a and b with

$$\begin{aligned} a\,u_1 + b\,v_1 &= w_1 \\ a\,u_2 + b\,v_2 &= w_2 \end{aligned}$$

Multiply the first line by $$v_2$$, the second by $$v_1$$, and subtract. Then b is gone. In the same way you get rid of a:

$$\begin{aligned} a &= \frac{w_1 v_2 - w_2 v_1}{u_1 v_2 - u_2 v_1} \\[6pt] b &= \frac{u_1 w_2 - u_2 w_1}{u_1 v_2 - u_2 v_1} \end{aligned}$$

Everything hangs on the number below, $$D = u_1 v_2 - u_2 v_1$$. If it is not 0, *every* target has exactly one address. (The steps show that no other amounts are possible. That these two really fit, you see when you put them in: in the first equation $$u_1 w_2 v_1$$ cancels, and what is left is $$w_1 D/D = w_1$$.) When is it 0? If both arrows lie on one line, then $$\mathbf v = t\,\mathbf u$$ and D is $$u_1 t u_2 - u_2 t u_1 = 0$$. And if D = 0 and $$\mathbf u$$ is not $$\mathbf 0$$, then the arrows do lie on one line. (Say $$u_1 \neq 0$$. Then $$v_2 = u_2 v_1/u_1$$, so $$\mathbf v = (v_1/u_1)\,\mathbf u$$.) You met this number in lesson 1.7, where it decided whether two lines cross. It has a name, the determinant, and lesson 12.8 is about it.

**And with three components?** Two amounts can satisfy two equations. The third component is then no longer free. For pellets and grain it had to be 33F − 13P. So two vectors never fill space. In general *fewer than n vectors never reach all of $$\mathbb R^n$$*, and more than n vectors are always dependent. That sounds obvious. The proof needs a little order in the calculation, and you get it in lesson 12.9.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Think of scoops. A combination is so many of this and so many of that. The span is everything you can mix. A new ingredient helps only if it is not itself a mixture of the old ones. To test a target, let the first equations find the amounts and the remaining ones judge. If two different recipes give the same dish, one ingredient is superfluous.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Old bells, old pipes and copper wire

A foundry makes valves for ships. The alloy must be 88 per cent copper, 10 per cent tin and 2 per cent zinc. In the yard lie three heaps of scrap: broken bells (78 per cent copper, 22 per cent tin), brass pipes (70 per cent copper, 30 per cent zinc), and copper wire. The next casting needs 60 kilograms.

**Asked.** How many kilograms of each heap go into the furnace?

**Plan.** One kilogram of each heap is a vector (copper, tin, zinc). The casting is a vector too. So the question is for the amounts. Before you write down three equations, look for places in which only *one* ingredient has something to give. There you can read off an amount at once.

**Work.** For 60 kilograms:

$$a \begin{pmatrix} 0.78 \\ 0.22 \\ 0 \end{pmatrix} + b \begin{pmatrix} 0.7 \\ 0 \\ 0.3 \end{pmatrix} + c \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix} = \begin{pmatrix} 52.8 \\ 6 \\ 1.2 \end{pmatrix}$$

*Tin* comes only from the bells: 0.22a = 6, so a = 27.27.

*Zinc* comes only from the pipes: 0.30b = 1.2, so b = 4.

*Copper* is what is left to do. The bells bring 0.78 · 27.27 = 21.27 and the pipes 0.70 · 4 = 2.8. So c = 52.8 − 21.27 − 2.8 = 28.73.

**Close.** 27.27 kg of bells, 4 kg of pipes and 28.73 kg of wire. *Check without the components:* the masses must add up to 60, and 27.27 + 4 + 28.73 = 60.00 ✓. Nobody has put this in. It comes out by itself, because the percentages of each heap add up to 100, and so do those of the target.

*Are all amounts allowed?* None is negative ✓. Would it also work without the copper wire? Then tin and zinc would still ask for 27.27 and 4 kilograms. That makes 31 kilograms of metal, with only 77 per cent copper. So no. Bells and pipes alone can never give more than 78 per cent copper, because every mixture lies on the segment between them.

And what if the yard has another kind of wire, with 1 per cent tin in it? Then you no longer find a place with only one ingredient, and you have to solve the three equations together. Lesson 12.6 shows how to do that in an orderly way.

### Example 2: Your move. Three nozzles that can only push

Inside a space station floats a camera drone. In the plane of the picture it has three nozzles. At full power they push it with the forces (4, 0), (−2, 3) and (−2, −3), in units that do not matter here. Each nozzle can be set anywhere between 0 and 1. It can push, but it cannot pull.

{% include figure.html name="vs-jets" caption="The three pushes at full power. Two nozzles would leave most directions out of reach. With three, every direction lies in one of the three wedges." %}

- (a) What happens if all three run at full power?
- (b) The drone should be pushed with (1, 3). How do you set the nozzles? Can you do it in more than one way?
- (c) Now the push (−1, −1).
- (d) Show that *every* direction can be reached, although no amount may be negative.
- (e) The first nozzle fails. Which directions are left?

<details class="check" markdown="1">
<summary>Part (a): all at once</summary>

(4 − 2 − 2, 0 + 3 − 3) = (0, 0). Nothing happens, and the gas is gone. This is a round trip that ends at 0. So the three vectors are dependent. That had to be so, because the plane needs only two.

</details>

<details class="check" markdown="1">
<summary>Part (b): up and to the right</summary>

(1, 3) lies in the wedge between the first and the second nozzle. So try those two: 4a − 2b = 1 and 3b = 3. That gives b = 1 and a = 0.75. The second nozzle runs at full power.

Is there another way? You may add the round trip of (a), the same amount t for all three. (It is the only kind of round trip: 3b − 3c = 0 says b = c, and then 4a − 4b = 0 says a = b.) But the second nozzle stands at 1 already, and more is not possible. Less is not possible either, for then the third would be negative. So within the limits this is the only way.

</details>

<details class="check" markdown="1">
<summary>Part (c): down and to the left</summary>

It lies between the second and the third: −2b − 2c = −1 and 3b − 3c = −1. So b + c = 0.5 and b − c = −0.333. That gives b = 0.083 and c = 0.417.

Here there is room. Add 0.5 to all three, and (0.5, 0.583, 0.917) gives the same push. It costs four times the gas (2.0 instead of 0.5). The thrifty setting always leaves one nozzle at 0.

</details>

<details class="check" markdown="1">
<summary>Part (d): every direction</summary>

Forget the ban for a moment. The first two arrows do not lie on one line (D = 4 · 3 − 0 · (−2) = 12). So every push has amounts a and b, perhaps negative ones, and c = 0. Now add the round trip t · (1, 1, 1) with a t so large that none of the three is negative any more. The push has not changed. For a small push all amounts stay below 1, and so every *direction* is within reach ✓.

The dependence is not a fault here. It is the reason why the drone works. *A superfluous vector gives you a choice.*

</details>

<details class="check" markdown="1">
<summary>Part (e): one nozzle less</summary>

Only the wedge between (−2, 3) and (−2, −3) is left. These are the directions that point more or less to the left. A push to the right is no longer possible, so a drone that drifts to the left cannot even brake. (In practice you would turn the whole drone first.) So a drone with exactly as many nozzles as it needs has no reserve. That is why real ones have more.

</details>

### Example 3: Off the usual path. The radio that drives guests away

A café tries two kinds of advertising for three weeks. It counts the flyers (in hundreds), the radio spots, and the guests who came in addition to the usual ones.

| week | flyers | radio spots | extra guests |
| --- | --- | --- | --- |
| 1 | 10 | 5 | 30 |
| 2 | 20 | 10 | 60 |
| 3 | 31 | 15 | 95 |

The owner wants to know what a hundred flyers bring, and what a radio spot brings.

**The wrong turn.** This looks like a clean task. The guests should be a combination of the two columns:

$$a \begin{pmatrix} 10 \\ 20 \\ 31 \end{pmatrix} + b \begin{pmatrix} 5 \\ 10 \\ 15 \end{pmatrix} = \begin{pmatrix} 30 \\ 60 \\ 95 \end{pmatrix}$$

The two vectors do not lie on one line, so the address is unique. The second equation is only the first one doubled, so it cannot help. The first gives b = 6 − 2a. Put this into the third: 31a + 90 − 30a = 95, so a = 5 and b = −4. Test all three weeks: 50 − 20 = 30 ✓, 100 − 40 = 60 ✓, 155 − 60 = 95 ✓. Everything fits. So a hundred flyers bring five guests, and each radio spot *drives four guests away*. The owner cancels the radio.

**What went wrong.** The calculation is right, and the result is worthless. Look at the two columns. The flyers are twice the radio spots, except for a single hundred in the last week:

$$\begin{pmatrix} 10 \\ 20 \\ 31 \end{pmatrix} - 2 \begin{pmatrix} 5 \\ 10 \\ 15 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \\ 1 \end{pmatrix}$$

The two arrows point almost in the same direction. Mathematically they are independent. But the whole answer to the question "flyers or radio?" hangs on this one tiny difference. Suppose that in the third week 91 guests had come and not 95. Perhaps it rained, or a coach stopped by mistake. Then a = 1 and b = 4, and the radio is a success. With 88 guests, a = −2 and b = 10.

{% include figure.html name="vs-almost" caption="Two arrows that almost agree. The guests of the three weeks lie close to their common line. To hit the tip exactly you must go far along one arrow and back along the other. A small change of the target changes both walks completely." %}

**How to notice.** Three signs. *First,* the amounts do not make sense, or they are much larger than you expected, with opposite signs. *Second,* change one input a little and calculate again. If the answer turns around, it was no answer. *Third,* look at the columns themselves: is one of them nearly a multiple of the other? A test of the equations shows nothing at all, for they hold perfectly.

**The right way.** Ask what the data can tell you. Whatever the guests did, 10a + 5b was about 30, so 2a + b was about 6: *two hundred flyers and one spot together bring about six guests.* This number hardly depends on the bad luck of the third week. How the six are shared out, the data cannot say, because the owner has always used both together. So change the plan, not the mathematics. In the next week run the radio alone, 20 spots. Say that 84 extra guests come. That is a new arrow with a direction of its own, and it says b = 4.2, so a = 0.9. Together with the first weeks this fits quite well: week 3 should have brought 0.9 · 31 + 4.2 · 15 = 91 guests.

You will meet this trap in every science. It has names like *collinearity*, *confounding* or an *ill-conditioned* problem. The cure is always the same: get data in which the two things do *not* go together.

## What people get wrong

**"Three vectors in space, so they fill it."** The keeper's mistake. The number of vectors is an upper limit for what they can do and no promise. *How to notice:* two different recipes give the same dish, or a target always misses by the same amount.

**"No two of them are parallel, so they are independent."** For two vectors that is the right test. For three it is not enough. Pellets, grain and "Complete" point in three different directions, and still they lie in one plane. *How to notice:* you have compared pairs only. Ask whether the third is a mixture of the first two.

**The amounts are taken at face value.** −1 scoops, 2.4 nozzles, 1.7 coins. The span knows nothing about what is possible. *How to notice:* after each solution, say every amount aloud with its unit. "Minus one scoop of pellets" sounds wrong at once.

**Percentages are averaged without the masses.** One kilogram of an alloy with 10 per cent tin and nine kilograms with 20 per cent do not give 15 per cent. The amounts are the masses, and as shares they are 0.1 and 0.9, so it is 19 per cent. *How to notice:* the shares must add up to 1, and each must belong to a real quantity.

**The address is confused with the point.** "The vector (2, 3)" may mean two to the east and three to the north, or two along $$\mathbf u$$ and three along $$\mathbf v$$. *How to notice:* two people have different numbers for the same thing. Ask: (2, 3) in which net? Lesson 12.10 translates between nets.

**The places are mixed up.** Two lists are added, but one is sorted by date and the other by name. Or one is in grams and the other in ounces. The sum has the right length, and no program complains. *How to notice:* read one component aloud, with its label, in both lists.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Let $$\mathbf u = (2, -1, 3)$$, $$\mathbf v = (0, 4, 1)$$ and $$\mathbf w = (1, 2, -2)$$.

- (a) Work out $$3\mathbf u - 2\mathbf v$$.
- (b) Work out $$2\mathbf u + \mathbf v - 3\mathbf w$$.
- (c) Is (6, 5, 11) a combination of $$\mathbf u$$ and $$\mathbf v$$?
- (d) Is (6, 5, 10)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (6, −3, 9) − (0, 8, 2) = (6, −11, 7).

(b) (4, −2, 6) + (0, 4, 1) − (3, 6, −6) = (1, −4, 13).

(c) The first place has only $$\mathbf u$$ in it: 2a = 6, so a = 3. The second: −3 + 4b = 5, so b = 2. Now the test in the third: 9 + 2 = 11 ✓. Yes.

(d) The first two places give the same amounts, and then the third must be 11. So no. If you find amounts from two equations and forget the third, you will say yes here.

**Check.** 3 · (2, −1, 3) + 2 · (0, 4, 1) = (6, 5, 11) ✓.

**Answer:** (a) (6, −11, 7). (b) (1, −4, 13). (c) Yes, 3 and 2. (d) No.

</details>

**2.** In the plane, $$\mathbf u = (3, 1)$$ and $$\mathbf v = (-1, 2)$$.

- (a) Find the address of the point (7, 7).
- (b) Find the address of (1, 0).
- (c) Somebody replaces $$\mathbf v$$ by (−6, −2). Which points can still be reached?
- (d) With this new pair, find two different addresses of (3, 1).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 3a − b = 7 and a + 2b = 7. Here D = 3 · 2 − 1 · (−1) = 7. So a = (7 · 2 − 7 · (−1))/7 = 3 and b = (3 · 7 − 1 · 7)/7 = 2.

(b) a = 2/7 and b = −1/7. A point with whole coordinates may have an ugly address.

(c) (−6, −2) is −2 times (3, 1). So only the points of one line are left: all multiples of (3, 1).

(d) For example 1 and 0. The round trip is 2 and 1, since 2 · (3, 1) + 1 · (−6, −2) = (0, 0). So 3 and 1 is another one, and −1 and −1 too.

**Check.** (a) 3 · (3, 1) + 2 · (−1, 2) = (7, 7) ✓. (b) (6/7 + 1/7, 2/7 − 2/7) = (1, 0) ✓.

**Answer:** (a) 3 and 2. (b) 2/7 and −1/7. (c) The multiples of (3, 1). (d) For example 1 and 0, or 3 and 1.

</details>

**3.** Dependent or independent? If dependent, give a round trip.

- (a) (1, 2) and (3, 7)
- (b) (1, 2, 3), (4, 5, 6) and (7, 8, 9)
- (c) (1, 0, 0), (1, 1, 0) and (1, 1, 1)
- (d) (2, 5, 1), (0, 0, 0) and (1, 1, 1)
- (e) (4, 1), (2, 3) and (0, 5)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) D = 1 · 7 − 2 · 3 = 1. Independent.

(b) The steps from one to the next are equal, (3, 3, 3). So the middle one is the average of the outer two: $$\mathbf u - 2\mathbf v + \mathbf w = \mathbf 0$$. Dependent.

(c) Let a, b, c be a round trip. The third place says c = 0. Then the second says b = 0, and the first a = 0. Independent.

(d) Take 0 of the first, 7 of the second and 0 of the third. That is a round trip, and not all amounts are 0. *A list that contains the zero vector is always dependent.*

(e) Three vectors in the plane. The first two reach everything, also (0, 5): 4a + 2b = 0 and a + 3b = 5 give b = 2 and a = −1. So −1, 2, −1 is a round trip.

**Check.** (e) (−4 + 4 − 0, −1 + 6 − 5) = (0, 0) ✓.

**Answer:** (a) Independent. (b) Dependent, 1, −2, 1. (c) Independent. (d) Dependent, 0, 1, 0. (e) Dependent, −1, 2, −1.

</details>

**4.** Describe the span in words, and give an equation where there is one.

- (a) (1, −2)
- (b) (1, 0, 2) and (0, 1, −1)
- (c) (1, 1, 1) and (2, 2, 2)
- (d) (1, 0, 2), (0, 1, −1) and (1, 1, 1)
- (e) (0, 0)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A line in the plane through 0: y = −2x.

(b) A plane in space. A combination is (a, b, 2a − b). So z = 2x − y.

(c) They lie on one line. It is the line x = y = z.

(d) Test the third vector in the equation of (b): 1 = 2 · 1 − 1 ✓. It lies in the plane already. So the span is the same plane.

(e) Only the point 0. Any multiple of nothing is nothing. This is the smallest span that there is.

**Check.** (b) Both vectors satisfy z = 2x − y: 2 = 2 − 0 ✓ and −1 = 0 − 1 ✓.

**Answer:** (a) The line y = −2x. (b) The plane z = 2x − y. (c) The line x = y = z. (d) The plane of (b). (e) The point 0.

</details>

**5.** True or false? Give a reason or an example against it.

- (a) If $$\mathbf w$$ is not in the span of $$\mathbf u$$ and $$\mathbf v$$, then the three are independent.
- (b) The middle between two points of a span lies in the span.
- (c) If $$a\mathbf u + b\mathbf v = c\mathbf u + d\mathbf v$$, then a = c and b = d.
- (d) If three vectors are dependent, then each of them is a combination of the other two.
- (e) If you take one vector away from an independent list, the rest is independent.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. Perhaps $$\mathbf u$$ and $$\mathbf v$$ are dependent already: (1, 0), (2, 0) and (0, 1). The new one is not guilty, but the list is dependent all the same.

(b) True. The middle is $$\tfrac12\mathbf p + \tfrac12\mathbf q$$, a mixture of two members.

(c) False in general. It holds exactly if $$\mathbf u$$ and $$\mathbf v$$ are independent.

(d) False. (1, 0), (2, 0), (0, 1) again: the last one is no combination of the first two. Dependent means that *at least one* is superfluous, and it does not say which. In the round trip 2, −1, 0 the last vector does not take part.

(e) True. A round trip of the rest would be a round trip of the whole list, with the amount 0 for the vector that was taken away.

**Check.** One example, (1, 0), (2, 0), (0, 1), was enough for (a) and (d). Keep it. It refutes many hasty sentences ✓.

**Answer:** (a) False. (b) True. (c) False. (d) False. (e) True.

</details>

### In the wild

**6.** You take a photo through a shop window. Each point of your photo is 0.8 of the scene behind the glass, plus 0.2 of the street that is reflected in it. A second photo with a black cloth behind the glass gives you the street alone. Four points, as brightness from 0 to 255:

| | point 1 | point 2 | point 3 | point 4 |
| --- | --- | --- | --- | --- |
| photo | 150 | 90 | 210 | 60 |
| street | 200 | 50 | 250 | 100 |

- (a) Remove the reflection.
- (b) The camera rounds to whole numbers. How far off can your scene be because of the photo?
- (c) At night the glass is nearly a mirror: 0.05 of the scene and 0.95 of the street. What does the rounding do now?
- (d) Point 5 shows 255 in the photo, and 255 is the most that the camera can say. What do you know about the scene there?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\mathbf p = 0.8\,\mathbf s + 0.2\,\mathbf r$$, so $$\mathbf s = (\mathbf p - 0.2\,\mathbf r)/0.8$$. Point 1: (150 − 40)/0.8 = 137.5. Point 2: (90 − 10)/0.8 = 100. Point 3: (210 − 50)/0.8 = 200. Point 4: (60 − 20)/0.8 = 50.

(b) Rounding makes a miss of up to 0.5 in the photo. You divide it by 0.8, so up to 0.63. Nobody sees that.

(c) Now you divide by 0.05. The miss grows to 10, and with the rounding of the street, 0.5 · 0.95/0.05, by 9.5 more. The scene comes out grainy. The amounts are 20 and −19: two large walks in opposite directions, as with the radio of Example 3.

(d) Hardly anything. The true sum was 255 *or more*, and the camera has cut it off. At this point the photo is no linear combination any more. You only know a lower limit for the scene. Before you calculate, mark all points with 255 and leave them out. (If you try this at home: the numbers in an ordinary photo file are bent by a curve and are not proportional to the light. Use the raw file, or undo the curve first.)

**Check.** 0.8 · 137.5 + 0.2 · 200 = 110 + 40 = 150 ✓.

**Answer:** (a) 137.5, 100, 200, 50. (b) At most 0.63. (c) Up to about 20. (d) Only that it was at least (255 − 0.2 · street)/0.8.

</details>

**7.** When propane burns, atoms are neither made nor destroyed. Write each kind of molecule as a vector (carbon, hydrogen, oxygen): propane (3, 8, 0), oxygen (0, 0, 2), carbon dioxide (1, 0, 2), water (0, 2, 1).

- (a) How many molecules of oxygen does one molecule of propane need, and what comes out?
- (b) What has "to balance a reaction" to do with dependence?
- (c) In a bad stove carbon monoxide (1, 0, 1) is also formed. Show that the atoms no longer decide what comes out.
- (d) "Then a bad stove leaves more oxygen for the people in the room." Is that true, and is it good news?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$(3, 8, 0) + x\,(0, 0, 2) = y\,(1, 0, 2) + z\,(0, 2, 1)$$. Carbon: y = 3. Hydrogen: 2z = 8, so z = 4. Oxygen: 2x = 6 + 4, so x = 5. One propane and five oxygen give three carbon dioxide and four water.

(b) Bring everything to one side: 1, 5, −3, −4 is a round trip of the four vectors. A reaction can be balanced exactly if the vectors of its substances have a round trip with positive amounts for everything on the left side and negative ones for everything on the right. (Whether it really happens is a question for chemistry.) And because you may double a round trip, only the *ratio* of the amounts is fixed.

(c) Now there are five vectors with three components. There are two round trips that are not multiples of each other. The second is the reaction with nothing but carbon monoxide: 2x = 3 + 4, so one propane and 3.5 oxygen give three carbon monoxide and four water. Every mixture of the two is balanced as well. How much of each there is depends on the air and the flame, not on the counting of atoms.

(d) It uses *less* oxygen per propane, 3.5 instead of 5. But what comes out is a poison. The balance of atoms is a condition. It says nothing about whether a reaction is good for you.

**Check.** Oxygen atoms in (c): 7 on the left, 3 + 4 = 7 on the right ✓.

**Answer:** (a) 5 oxygen; 3 carbon dioxide and 4 water. (b) The amounts are a round trip. (c) Two different round trips exist. (d) It does use less oxygen, but it makes a poison.

</details>

**8.** In a game a token stands on the field (0, 0) of an endless board. In each move it may jump by (3, 1) or by (1, 2), forwards or backwards.

- (a) Can it reach (10, 5)? How?
- (b) Can it reach (7, 7)?
- (c) Give a test for any field (x, y).
- (d) What share of all fields can it reach?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Here D = 3 · 2 − 1 · 1 = 5. So a = (2x − y)/5 and b = (3y − x)/5. For (10, 5): a = 3 and b = 1. Three long jumps and one short one.

(b) a = 7/5. It has an address, but not one with whole numbers. The token can never stand there.

(c) 2x − y must be divisible by 5. Then b is whole as well: put y = 2x − 5a, and 3y − x = 5x − 15a, which is divisible by 5.

(d) For each x, exactly every fifth y passes the test. So one field in five. That is 1/D.

{% include figure.html name="vs-lattice" caption="The fields that the token can reach. The two jumps span a slanted tile, and its area is five fields. Each tile owns exactly one of the points." %}

Look at the picture. The two arrows span a slanted tile, and the tiles cover the board without gaps. Each tile has the area 5 and owns one field. So D is an *area*. Remember this for lesson 12.8.

**Check.** 3 · (3, 1) + (1, 2) = (10, 5) ✓. And 2 · 7 − 7 = 7 is not divisible by 5 ✓.

**Answer:** (a) Yes, 3 and 1. (b) No. (c) 2x − y is a multiple of 5. (d) One fifth.

</details>

**9.** Along a metal rod, four thermometers sit at equal distances. One end is hot and the other cold, and everything has settled. Then the temperature falls evenly along the rod. The four readings are 82, 71, 62 and 49 degrees.

- (a) Even falling means: the four readings are a combination of two fixed vectors. Which?
- (b) Find a test for such lists that does not need the amounts.
- (c) One thermometer is broken. Which one, and by how much is it off?
- (d) How many thermometers do you need at least, to find a single broken one?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The start value and the step: $$a\,(1, 1, 1, 1) + b\,(0, 1, 2, 3)$$.

(b) In such a list each inner value is the average of its two neighbours. So $$t_1 - 2t_2 + t_3 = 0$$ and $$t_2 - 2t_3 + t_4 = 0$$.

(c) The tests give 82 − 142 + 62 = 2 and 71 − 124 + 49 = −4. What does a broken thermometer do to them? If the first is off by e, the tests show (e, 0). The second gives (−2e, e), the third (e, −2e), the fourth (0, e). The pair (2, −4) belongs to the third, with e = 2. So the third one reads 2 degrees too much. It should say 60.

(d) With three there is only one test. It says that something is wrong and not where. With four there are two tests, and each of the four has its own pattern. So four. (If two are broken, four are not enough.)

**Check.** 82, 71, 60, 49 falls by 11 each time ✓.

**Answer:** (a) (1, 1, 1, 1) and (0, 1, 2, 3). (b) Both second differences are 0. (c) The third, 2 degrees too high. (d) Four.

</details>

**10.** Where does the dirt in the air come from? Every source has a fingerprint. For one unit of dirt from each, a laboratory finds:

| | soot | zinc | potassium |
| --- | --- | --- | --- |
| cars | 8 | 2 | 0.5 |
| wood stoves | 5 | 0.2 | 4 |

- (a) A filter from Tuesday holds (31, 4.6, 13). How much came from cars, and how much from stoves?
- (b) A filter from the night of New Year holds (30, 4.5, 20). Do the same with soot and zinc. What does the potassium say?
- (c) What could it be?
- (d) A new factory has the fingerprint (13, 2.2, 4.5). Can this method find it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 8c + 5w = 31 and 2c + 0.2w = 4.6. Take four times the second from the first: 4.2w = 12.6, so w = 3 and c = 2. The test: 0.5 · 2 + 4 · 3 = 13 ✓. The two sources explain everything.

(b) 8c + 5w = 30 and 2c + 0.2w = 4.5. Again: 4.2w = 12, so w = 2.86 and c = 1.96. The potassium should be 0.98 + 11.43 = 12.4. But there are 20. So 7.6 are left over, and there must be a third source.

(c) Something with much potassium and hardly any soot or zinc, on the night of New Year: fireworks. Their powder is made with potassium nitrate. The vector does not lie in the plane of the first two, and that gave it away.

(d) (13, 2.2, 4.5) = (8, 2, 0.5) + (5, 0.2, 4). It is exactly one unit of cars and one of stoves. Its dirt would be booked as cars and stoves, half and half, and no test would warn you. You must measure a fourth substance, one that sets the factory apart.

**Check.** (a) Soot 16 + 15 = 31 ✓, zinc 4 + 0.6 = 4.6 ✓.

**Answer:** (a) 2 from cars, 3 from stoves. (b) 1.96 and 2.86; there are 7.6 too many. (c) Fireworks. (d) No, it lies in the span of the others.

</details>

### Stretch

**11.** Five people sit around a table. Everybody is too polite to tell their age. But each pair of neighbours tells you the *sum* of their ages: 51, 76, 57, 40 and 48, once around the table. The last sum belongs to the fifth and the first person.

- (a) Find all five ages.
- (b) At another table sit four people, with the sums 51, 76, 57 and 32. Try the same.
- (c) Say in the language of this lesson what is different.
- (d) For which numbers of people does it work?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Call the ages x₁ to x₅. Take the sums with alternating signs: 51 − 76 + 57 − 40 + 48 = 40. In it x₂, x₃, x₄ and x₅ cancel, and x₁ stands there twice. So x₁ = 20. Then go around: 31, 45, 12, 28.

(b) With alternating signs *everything* cancels: 51 − 76 + 57 − 32 = 0. You learn nothing about x₁. If one solution is 20, 31, 45, 12, then 21, 30, 46, 11 is another. You can add 1 to every second person and take it away from the others.

(c) Each sum is a vector that says who takes part: (1, 1, 0, 0), (0, 1, 1, 0), (0, 0, 1, 1), (1, 0, 0, 1). They are dependent, since 1, −1, 1, −1 is a round trip. So the fourth sum is superfluous. It follows from the other three. With five people the same signs do not close the circle, because 5 is odd, and the five vectors are independent.

(d) For every odd number, from 3 on. For an even number you never find the ages. But you get a test for nothing: the alternating sum must be 0. If it is not, somebody has miscounted.

**Check.** 20 + 31 = 51, 31 + 45 = 76, 45 + 12 = 57, 12 + 28 = 40, 28 + 20 = 48 ✓.

**Answer:** (a) 20, 31, 45, 12, 28. (b) Many solutions. (c) Four dependent vectors, five independent ones. (d) For odd numbers.

</details>

**12.** A polynomial of degree 2 or less is a list of three numbers, and so it is a vector. Take these three:

$$\begin{aligned} L_0 &= (x - 1)(x - 2) \\ L_1 &= x(x - 2) \\ L_2 &= x(x - 1) \end{aligned}$$

- (a) Write x² + x + 1 as a combination of them. Do not multiply out. Put in x = 0, x = 1 and x = 2.
- (b) Show that the three are independent.
- (c) So every polynomial of degree 2 or less has exactly one address here. What do the amounts mean?
- (d) A plant is 3 cm high on day 0, 4 cm on day 1 and 9 cm on day 2. Find the parabola through these points without solving any system.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At x = 0 only $$L_0$$ is not 0, and it is 2. The polynomial is 1 there. So the first amount is ½. At x = 1 only $$L_1$$ is left, −1, and the polynomial is 3. So −3. At x = 2 $$L_2$$ is 2 and the polynomial 7. So 3.5.

(b) Let $$a L_0 + b L_1 + c L_2$$ be the zero polynomial, which is 0 for *every* x. At x = 0 this says 2a = 0, at 1 it says −b = 0, at 2 it says 2c = 0. So only the trivial round trip is left.

(c) They are the values at 0, 1 and 2, up to the fixed factors 2, −1 and 2. In this net a polynomial is not described by its coefficients. It is described by three of its values. The same thing has two different lists.

(d) $$\tfrac32 L_0 - 4L_1 + \tfrac92 L_2$$. Multiplied out: 1.5x² − 4.5x + 3 − 4x² + 8x + 4.5x² − 4.5x = 2x² − x + 3.

**Check.** 2x² − x + 3 is 3 at 0, 4 at 1 and 9 at 2 ✓. In (a): x² has ½ − 3 + 3.5 = 1, x has −1.5 + 6 − 3.5 = 1, and the constant is ½ · 2 = 1 ✓.

**Answer:** (a) ½, −3, 3.5. (b) Put in 0, 1 and 2. (c) Values at 0, 1, 2 with fixed factors. (d) 2x² − x + 3.

</details>

**13.** For two vectors in the plane write $$[\mathbf u, \mathbf v] = u_1 v_2 - u_2 v_1$$. That is the number D of this lesson.

- (a) Take $$\mathbf u = (2, 1)$$, $$\mathbf v = (-1, 3)$$ and $$\mathbf w = (-2, -3)$$. Work out $$[\mathbf v, \mathbf w]$$, $$[\mathbf w, \mathbf u]$$ and $$[\mathbf u, \mathbf v]$$, and then the combination $$[\mathbf v, \mathbf w]\,\mathbf u + [\mathbf w, \mathbf u]\,\mathbf v + [\mathbf u, \mathbf v]\,\mathbf w$$.
- (b) Show that this combination is always $$\mathbf 0$$.
- (c) Conclude that any three vectors in the plane are dependent. Do not forget the case where all three brackets are 0.
- (d) Three nozzles as in Example 2 can push in every direction exactly if the three brackets all have the same sign and none is 0. Explain why.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$[\mathbf v, \mathbf w]$$ = 3 + 6 = 9, $$[\mathbf w, \mathbf u]$$ = −2 + 6 = 4, $$[\mathbf u, \mathbf v]$$ = 6 + 1 = 7. And 9 · (2, 1) + 4 · (−1, 3) + 7 · (−2, −3) = (18 − 4 − 14, 9 + 12 − 21) = (0, 0).

(b) First place: $$(v_1 w_2 - v_2 w_1)u_1 + (w_1 u_2 - w_2 u_1)v_1 + (u_1 v_2 - u_2 v_1)w_1$$. Each product turns up twice with opposite signs, for example $$v_1 w_2 u_1$$ in the first and in the second bracket. So the sum is 0. The second place goes in the same way.

(c) If one of the brackets is not 0, that is a round trip, and we are done. If all three are 0, then each pair lies on one line. So two of the vectors are dependent already, and with them the three.

(d) If the brackets have one sign, then (after a common change of sign) the round trip has only positive amounts. You can add it until no amount is negative, as in Example 2. Now the other way. If you can push in every direction, then also in the direction $$-\mathbf u$$, with amounts that are not negative. Bring $$\mathbf u$$ to the other side, and you have a round trip with a positive amount for $$\mathbf u$$ and none negative. Do this for all three, and add the round trips. The result has three positive amounts. And because the three vectors reach the whole plane, two of them, say $$\mathbf u$$ and $$\mathbf v$$, do not lie on one line. Then the amount c of the third decides everything: $$a\mathbf u + b\mathbf v = -c\,\mathbf w$$ has only one address. So there is only one round trip up to a factor, and that is the one of (b). So the brackets have one sign, and none is 0.

**Check.** The nozzles of Example 2: [(−2, 3), (−2, −3)] = 6 + 6 = 12, [(−2, −3), (4, 0)] = 0 + 12 = 12, [(4, 0), (−2, 3)] = 12. Three times 12 ✓, and the round trip 1, 1, 1.

**Answer:** (a) 9, 4, 7, and the combination is (0, 0). (b) All products cancel. (c) Any three are dependent. (d) A round trip with positive amounts makes every direction possible.

</details>

## In a paper

Gabriel Ilharco, Marco Tulio Ribeiro, Mitchell Wortsman, Suchin Gururangan, Ludwig Schmidt, Hannaneh Hajishirzi and Ali Farhadi, "Editing Models with Task Arithmetic", International Conference on Learning Representations (2023).

A neural network is a very long list of numbers, its weights. Train it further on one task, for example on recognising traffic signs, and you get another list of the same length. This paper asks a question that sounds almost too simple: what happens if you *subtract* the two lists, and then add the difference somewhere else?

The authors call the difference a **task vector**, $$\tau = \theta_{\text{ft}} - \theta_{\text{pre}}$$, and they say what they hope for:

> A task vector specifies a direction in the weight space of a pre-trained model, such that movement in that direction improves performance on the task.

The new model is $$\theta + \lambda\tau$$ with a number λ that is tried out. That is a linear combination in a space with hundreds of millions of dimensions. And the whole paper needs nothing more than this lesson. Minus τ makes a model forget a task. A sum of several τ gives a model that can do several tasks. The most surprising part is the third one, an analogy. Suppose you want a model for sketches of lions, but you have no such sketches. You have sketches of dogs, photos of dogs and photos of lions. Then take

$$\hat\tau_{\text{sketch lion}} = \tau_{\text{sketch dog}} + (\tau_{\text{real lion}} - \tau_{\text{real dog}})$$

{% include figure.html name="vs-task" caption="The analogy as a parallelogram. From dog to lion is the same step in both rows, if the idea is right. Then the fourth corner can be reached from the other three, without any data for it." %}

**What is claimed here.** A formula like this can always be calculated. That is no discovery. The claim is about the world: this one combination does the work of the *true* fourth vector, the one that you would get with data. That could easily be false. In a space with so many dimensions three vectors span next to nothing, and there is no reason why a good model should lie just there. So it must be tested, and Table 4 tests it with product reviews. (It compares how well the models work. Whether the two vectors themselves lie close together, it does not say.) The numbers are accuracies in per cent, here for the target "Yelp":

| model | size small | size base | size large |
| --- | --- | --- | --- |
| trained on another shop's reviews | 88.6 | 92.3 | 95.0 |
| analogy, no labels from Yelp | 89.9 | 93.0 | 95.1 |
| trained on Yelp itself | 91.1 | 93.4 | 95.5 |

**Work it.** Take models with four weights:

- pre-trained: (1.0, 0.5, −0.2, 0.8)
- sketch dog: (1.4, 0.6, −0.5, 0.8)
- real lion: (1.1, 1.1, −0.2, 1.0)
- real dog: (1.0, 0.6, −0.3, 0.9)

(a) Work out the three task vectors, the vector for the sketched lion, and the new model with λ = 1. (b) Write the new model as a combination of the four *models*. What happens to the pre-trained one? (c) Eight task vectors are added with the same λ. With which amount does the pre-trained model take part? What is special about λ = 0.5 with *two* vectors? (d) For λ the authors report values between 0.3 and 0.5 as good ones, also with many vectors. Are the results still mixtures? (e) Which share of the gap between the first and the last row of the table does the analogy close? (f) For the reviews two numbers λ were tried, each from 0 to 1 in steps of 0.1. How many models is that, and why do they not give each weight its own number?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Sketch dog (0.4, 0.1, −0.3, 0), real lion (0.1, 0.6, 0, 0.2), real dog (0, 0.1, −0.1, 0.1). So the sketched lion is (0.5, 0.6, −0.2, 0.1), and the model is (1.5, 1.1, −0.4, 0.9).

(b) Put in the differences. The pre-trained model appears once with +1 at the start, then with −1, −1 and +1. That is 0. So the new model is simply sketch dog + real lion − real dog: (1.4 + 1.1 − 1.0, 0.6 + 1.1 − 0.6, −0.5 − 0.2 + 0.3, 0.8 + 1.0 − 0.9) ✓. For λ = 1 it does not matter from which common model you count.

(c) $$\theta_{\text{pre}} + \lambda\sum_i(\theta_i - \theta_{\text{pre}}) = (1 - 8\lambda)\,\theta_{\text{pre}} + \lambda\sum_i\theta_i$$. The amounts always add up to 1. With two vectors and λ = 0.5 the pre-trained model has the amount 0, and the result is the plain average of the two. The authors say the same in their appendix.

(d) With eight vectors and λ = 0.3 the pre-trained model has the amount 1 − 2.4 = −1.4. So this is no mixture in the sense of Step 5. It lies outside of everything that was ever trained. It is remarkable that such a model works at all.

(e) Small: (89.9 − 88.6)/(91.1 − 88.6) = 52 per cent. Base: 0.7/1.1 = 64 per cent. Large: 0.1/0.5 = 20 per cent. The gain is real, and for the largest model it is only a tenth of a per cent.

(f) 11 · 11 = 121 models. Each has to be tested once. With a number for each weight there would be 11 to the power of some hundred million. The whole search takes place in a plane. *Few directions, chosen well*: that is the reason why it is cheap.

</details>

**What is linear here, and what is not?** The *weights* are combined linearly. What the network *does* is not linear in its weights at all. Look at another table of the paper. The largest picture model gets 64.8 per cent of the tasks right before training, 94.0 with the task vector and 19.0 with the negative one. If it were linear, minus would lose as much as plus gains (at most 29.2, for λ was at most 1). It loses 45.8. So you may not calculate with accuracies as with vectors. The authors do not claim it. They tried each case.

**Four things for a reader.** *First,* a formula with vectors can always be calculated. Ask what must be true in the world so that it means something. *Second,* write a combination of differences as a combination of the original things. You see at once what cancels, and whether it is a mixture or lies outside. *Third,* ask how a number like λ was found. Here it was chosen on separate data, and the appendix says how: the largest value that keeps 95 per cent of the accuracy on a control task. *Fourth,* look for the condition in small print. All models here come from the *same* pre-trained one. Two networks that were trained separately from the start have no common net, and then place 7 of one list and place 7 of the other do not mean the same thing.

## In code

Optional. Nothing later depends on it.

The program does for any two vectors what you did by hand for pellets and grain. It looks for two places in which the number D is not small, finds the amounts from them, and lets all the other places judge. The *miss* is the largest distance in any place.

```python
from itertools import combinations


def mix(amounts, vectors):
    """So many of each vector, added up place by place."""
    n = len(vectors[0])
    return [sum(c * v[i] for c, v in zip(amounts, vectors)) for i in range(n)]


def two_amounts(u, v, target):
    """a and b for a*u + b*v = target, and the largest miss in any place."""
    def det(i, j):
        return u[i] * v[j] - u[j] * v[i]

    i, j = max(combinations(range(len(u)), 2), key=lambda p: abs(det(*p)))
    d = det(i, j)
    if d == 0:
        raise ValueError("the two vectors lie on one line")
    a = (target[i] * v[j] - target[j] * v[i]) / d
    b = (u[i] * target[j] - u[j] * target[i]) / d
    miss = max(abs(x - t) for x, t in zip(mix((a, b), (u, v)), target))
    return a, b, miss


def shaky(u, v, target):
    """How far a moves if one place of the target changes by 1."""
    a = two_amounts(u, v, target)[0]
    moved = []
    for i in range(len(target)):
        other = list(target)
        other[i] += 1
        moved.append(abs(two_amounts(u, v, other)[0] - a))
    return max(moved)


if __name__ == "__main__":
    pellets, grain, complete = (10, 4, 2), (4, 2, 14), (12, 5, 9)
    ration = (48, 20, 50)
    pairs = [("pellets, grain", pellets, grain, ration),
             ("pellets, Complete", pellets, complete, ration),
             ("grain, Complete", grain, complete, ration),
             ("pellets, grain", pellets, grain, (48, 20, 36)),
             ("flyers, radio", (10, 20, 31), (5, 10, 15), (30, 60, 95))]
    print("vectors            target           a       b    miss  shaky")
    for name, u, v, t in pairs:
        a, b, miss = two_amounts(u, v, t)
        move = shaky(u, v, t)
        print(f"{name:18} {str(t):13} {a:6.2f}  {b:6.2f}  {miss:5.2f}  {move:5.2f}")
```

```text
vectors            target           a       b    miss  shaky
pellets, grain     (48, 20, 50)    3.58    3.06   0.42   0.11
pellets, Complete  (48, 20, 50)   -2.55    6.12   0.42   0.18
grain, Complete    (48, 20, 50)    1.27    3.58   0.42   0.09
pellets, grain     (48, 20, 36)    4.00    2.00   0.00   0.11
flyers, radio      (30, 60, 95)    5.00   -4.00   0.00   1.50
```

Did you expect a miss of 14 for the ration? The program has taken protein and carbohydrates for its two equations, and so the fat must judge. The mixture brings 0.42 grams too much. These are the 20.42 grams of Step 4. The size of a miss depends on the place in which you look for it. Whether there *is* one does not. And each pair of sacks gives the same miss, with different amounts, because each pair spans the same plane.

The café has a miss of 0 and amounts that nobody should believe. So the program reports one more number: how far the first amount moves if a single place of the target changes by 1. For the scoops that is a tenth. For the flyers it is one and a half, and a guest more or less is nothing in a café.

**Your turn.** Write a function that finds the ages around a table from the sums of neighbours (Problem 11), for any odd number of people. Let it refuse an even number, and say in that case whether the sums can be right. Test it with 101 people.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.


def ages(sums):
    """Everybody's age from the sums of neighbours, for an odd number."""
    around = sum(s if k % 2 == 0 else -s for k, s in enumerate(sums))
    if len(sums) % 2 == 0:
        return None, around
    people = [around / 2]
    for s in sums[:-1]:
        people.append(s - people[-1])
    return people, None


print(ages([51, 76, 57, 40, 48])[0])
print(ages([51, 76, 57, 32]))
print(ages([51, 76, 57, 33]))

table = [20 + (7 * k) % 50 for k in range(101)]
sums = [table[k] + table[(k + 1) % 101] for k in range(101)]
print("101 people right:", ages(sums)[0] == table)
```

```text
[20.0, 31.0, 45.0, 12.0, 28.0]
(None, 0)
(None, -1)
101 people right: True
```

For an even number the function returns the alternating sum. If it is 0, there are endlessly many solutions. If it is not, there is none.

</details>
