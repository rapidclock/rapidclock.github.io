---
title: "Dot Product, Length and Projection"
description: "Four satellites shout at the same time and on the same frequency, and your phone hears only the sum. With one line of multiplying and adding it knows who is there, how strong, and what each of them says. You learn why that works: what length and angle mean for a list of numbers, how to find the nearest point on a line, and why right angles make everything easy."
level: Beginner
time: 4 h
math: true
prereqs:
  - /math/linear-algebra/vectors-in-any-number-of-dimensions/
  - /math/trigonometry/vectors-in-the-plane/
next:
  - /math/linear-algebra/lines-planes-and-the-cross-product/
---

## The problem

Your phone finds its place with the help of satellites. At any moment several of them stand above your horizon. All of them send at the same time, and all on the same frequency. The antenna cannot tell them apart. It feels one push at each moment, and that is the sum of everything.

Here is a small model of it. There are four satellites. Each has its own pattern of eight steps, and the pattern is known to everybody:

| satellite | pattern |
| --- | --- |
| A | + + + + − − − − |
| B | + + − − + + − − |
| C | + − + − + − + − |
| D | + − − + − + + − |

A plus is a push of 1, a minus is a push of −1. A strong satellite sends its pattern with a larger factor. And a satellite can send a message, too. For "yes" it sends the pattern as it stands. For "no" it sends the pattern with all signs turned round.

Your phone hears these eight numbers:

$$2 \quad 0 \quad 4 \quad 6 \quad {-6} \quad {-4} \quad 0 \quad {-2}$$

Who is above the horizon? How strong is each one? And does it say yes or no?

You could take the four strengths as unknowns and write down eight equations, as in lesson 12.1. The phone does something much shorter. It writes the pattern of A under the numbers, multiplies what stands above each other, and adds up:

$$2 + 0 + 4 + 6 + 6 + 4 + 0 + 2 = 24$$

The same with B gives −16, with C it gives 0, with D it gives 8. Divide by 8, the number of steps: **3, −2, 0, 1.** And now the phone knows everything. A is there with strength 3 and says yes. B has the strength 2 and says no. C is not there. D is faint, with strength 1, and says yes. Test it: $$3A - 2B + D$$ gives 3 − 2 + 1 = 2 in the first place, 3 − 2 − 1 = 0 in the second, and so on ✓.

{% include figure.html name="dp-codes" caption="Above: what the phone hears. Below: the same numbers, multiplied step by step with the pattern of A and with the pattern of C. With A all bars point upwards, and they add up to 24. With C they cancel to 0." %}

Even noise does little harm. Suppose that the eight numbers come in badly: 2.4, −0.7, 3.8, 6.5, −5.1, −4.6, 0.9, −2.2. Then the four sums, divided by 8, are 2.88, −2.13, 0.38 and 1.18. The picture is the same.

**Why does that work? How can a satellite be *deaf* to what the others say? Where do you find such patterns, and how many of them are there?**

The answer is geometry, although nothing here looks like geometry. A list of eight numbers is an arrow in a space with eight dimensions. Between two arrows there is an angle. And the four patterns stand at right angles to each other.

## Building the idea

### Step 1: Multiply place by place, and add

What the phone did has a name. The **dot product** of two lists of the same length is

$$\mathbf a \cdot \mathbf b = a_1b_1 + a_2b_2 + \dots + a_nb_n$$

You know it from lesson 6.12 for two components. Nothing changes for eight, or for a thousand. The result is *one number*, not a list.

You have used it all your life. You buy 2 loaves, no cake, 3 cheeses and 1 jam, at the prices 1.20, 0.80, 2.50 and 4.00. The bill is a dot product:

$$\begin{aligned} & 2 \cdot 1.20 + 0 \cdot 0.80 + 3 \cdot 2.50 + 1 \cdot 4.00 \\[4pt] &= 2.40 + 0 + 7.50 + 4.00 = 13.90 \end{aligned}$$

So is every average with weights, every score in a test, and the first thing that an artificial neuron does with its inputs. Whenever each entry of a list counts with its own importance, a dot product is at work.

Three rules are enough for everything that follows. You can see each of them in the sum above.

| rule | in words |
| --- | --- |
| $$\mathbf a\cdot\mathbf b = \mathbf b\cdot\mathbf a$$ | the order does not matter |
| $$\mathbf a\cdot(\mathbf b + \mathbf c) = \mathbf a\cdot\mathbf b + \mathbf a\cdot\mathbf c$$ | you may multiply out |
| $$\mathbf a\cdot(t\,\mathbf b) = t\,(\mathbf a\cdot\mathbf b)$$ | a number may be moved to the front |

With these rules the secret of the phone fits in one line. It hears $$\mathbf r = 3\mathbf A - 2\mathbf B + \mathbf D$$. Multiply with $$\mathbf A$$, and multiply out:

$$\mathbf r\cdot\mathbf A = 3\,(\mathbf A\cdot\mathbf A) - 2\,(\mathbf B\cdot\mathbf A) + (\mathbf D\cdot\mathbf A)$$

Now look at the patterns. $$\mathbf A\cdot\mathbf A$$ is 8, because every step gives +1. And $$\mathbf B\cdot\mathbf A = 1 + 1 - 1 - 1 - 1 - 1 + 1 + 1 = 0$$. The same for $$\mathbf D\cdot\mathbf A$$. So 3 · 8 = 24 is left, and nothing else. *That is why A does not hear B: their dot product is 0.*

One warning. The dot product of *three* vectors does not exist. $$\mathbf a\cdot\mathbf b$$ is a number already, and a number has no dot product with a vector. What you may write is $$(\mathbf a\cdot\mathbf b)\,\mathbf c$$: the number times the vector $$\mathbf c$$. And this is something other than $$\mathbf a\,(\mathbf b\cdot\mathbf c)$$, which points along $$\mathbf a$$.

### Step 2: How long is a list?

A box is 3 wide, 4 deep and 12 high. How long is the longest stick that fits in it? Use Pythagoras twice. On the floor, from corner to corner, it is $$\sqrt{3^2 + 4^2} = 5$$. This diagonal and the height make a second right triangle:

$$\sqrt{5^2 + 12^2} = \sqrt{3^2 + 4^2 + 12^2} = 13$$

{% include figure.html name="dp-box" caption="Pythagoras twice. The diagonal of the floor has the length 5. Together with the height 12 it makes a second right triangle, and its long side is 13." %}

Each new dimension adds one more square under the root. So the **length** of a list with n numbers is

$$\lvert\mathbf a\rvert = \sqrt{a_1^2 + a_2^2 + \dots + a_n^2} = \sqrt{\mathbf a\cdot\mathbf a}$$

Papers often write it with double bars, $$\lVert\mathbf a\rVert$$, and call it the **norm**. Each satellite pattern has the length $$\sqrt 8 = 2.83$$.

And the **distance** between two lists is the length of their difference, $$\lvert\mathbf a - \mathbf b\rvert$$. The badger's ration of lesson 12.1 was (48, 20, 50), and the keeper always got (48, 20, 36). The distance is 14. For two patients with 30 blood values each it works in the same way.

*But ask first whether the length means anything.* A list with 180 centimetres and 75 kilograms has the length 195. Of what? Write the height in metres, and the length is 75.02. Now the height has almost disappeared. A sum of squares is honest only if all places have the same unit, or if you have made them comparable first. Many programs that look for "similar customers" fail at this point: income in euros drowns the age in years.

A vector of length 1 is a **unit vector**. You get one if you divide a vector by its length. It keeps the direction and forgets the size.

### Step 3: An angle between two lists

What is the angle between two lists of 30 numbers? Do not try to imagine 30 dimensions. *You need only two of them.* Two arrows from 0 always lie in one plane. In this plane you can draw them, and in this plane there is an ordinary angle θ.

{% include figure.html name="dp-plane" caption="Two arrows in a space of any dimension. They span a plane, and in this plane everything is as on paper: three sides, one triangle, one angle." %}

The tips and 0 make a triangle with the sides $$\lvert\mathbf a\rvert$$, $$\lvert\mathbf b\rvert$$ and $$\lvert\mathbf a - \mathbf b\rvert$$. If all three sides are known, the law of cosines gives the angle (lesson 6.10). And the sides are known, by Step 2. The result is as short as in the plane:

$$\cos\theta = \frac{\mathbf a\cdot\mathbf b}{\lvert\mathbf a\rvert\,\lvert\mathbf b\rvert}$$

The derivation is below. Try it on (1, 2, 2, 4) and (4, 2, 2, 1). The dot product is 4 + 4 + 4 + 4 = 16. Both have the length 5. So cos θ = 16/25 = 0.64, and θ = 50.2°.

*What does this angle tell you?* It compares two lists and ignores how large they are. A small portion and a large portion of the same soup have the angle 0°. Two recipes with the same ingredients in other proportions have a larger one. In programs that compare texts, songs or customers, cos θ is called the **cosine similarity**.

Read the formula from right to left, and you have what a dot product means:

$$\mathbf a\cdot\mathbf b = \lvert\mathbf a\rvert\,\lvert\mathbf b\rvert\cos\theta$$

It is large if both are long *and* point the same way. A large dot product alone does not say which of the two is the reason. A very long arrow in a poor direction can beat a short one in the best direction. That is a real trap. You meet it again under "What people get wrong", where a long text fits every question. Its sister is waiting in Example 2: there a *short* list wins, because somebody compares distances.

### Step 4: A right angle is a dot product of 0

If θ = 90°, then cos θ = 0, and the dot product is 0. If the dot product is 0 and neither vector is zero, then cos θ = 0 and θ = 90°. So the test works in both directions, and it costs one line. Vectors with $$\mathbf a\cdot\mathbf b = 0$$ are called **orthogonal**, or perpendicular. (The zero vector counts as orthogonal to everything. It has no direction that could object.)

Look at patterns A and B again. They agree in four steps and disagree in four. So the dot product is 4 − 4 = 0. That is all there is to a right angle between two lists of plus and minus: *as many agreements as disagreements*.

What good is a right angle? Two things, and you will use both all the time.

*Pythagoras holds.* Multiply out:

$$\lvert\mathbf a + \mathbf b\rvert^2 = \lvert\mathbf a\rvert^2 + 2\,\mathbf a\cdot\mathbf b + \lvert\mathbf b\rvert^2$$

The middle term disappears exactly if the two are orthogonal. If it does not, you may not add the squares.

*Nobody disturbs the other.* If $$\mathbf b$$ is orthogonal to $$\mathbf a$$, you can add as much of $$\mathbf b$$ as you like, and the dot product with $$\mathbf a$$ does not move. Walk a hundred metres to the east, and your position to the north is unchanged. This is what makes satellite A deaf to B.

### Step 5: The nearest point on a line

An arrow $$\mathbf b$$ gives a line through 0: all points $$t\,\mathbf b$$. And there is a point $$\mathbf a$$ beside the line. Which point of the line is nearest to $$\mathbf a$$?

Try it. Move along the line with the first slider, and watch the length of the rest.

{% include viz.html type="function-plot" family="foot" caption="The arrow b gives the direction of a line. You walk along it to t · b. The dashed line is what is still missing. When is it shortest? And what does the dot product of the rest with b say at this moment?" %}

The rest is shortest where it stands *at right angles* to the line. Every carpenter knows it. That gives an equation for t. The rest is $$\mathbf a - t\,\mathbf b$$, and its dot product with $$\mathbf b$$ must be 0:

$$(\mathbf a - t\,\mathbf b)\cdot\mathbf b = 0 \qquad\text{so}\qquad t = \frac{\mathbf a\cdot\mathbf b}{\mathbf b\cdot\mathbf b}$$

The point $$t\,\mathbf b$$ is the **projection** of $$\mathbf a$$ onto the line of $$\mathbf b$$. Think of a shadow, with light that falls at right angles to the line.

{% include figure.html name="dp-foot" caption="Every arrow can be split into a part along a line and a rest at right angles to it. The part along the line is the shadow. The rest is the shortest way from the line to the tip." %}

An example: $$\mathbf a = (6, 3, 0)$$ and $$\mathbf b = (2, 2, 1)$$. Then $$\mathbf a\cdot\mathbf b = 18$$ and $$\mathbf b\cdot\mathbf b = 9$$, so t = 2. The projection is (4, 4, 2), and the rest is (2, −1, −2). *Test:* (2, −1, −2) · (2, 2, 1) = 4 − 2 − 2 = 0 ✓. And Pythagoras: 36 + 9 = 45 ✓.

Why do you divide by $$\mathbf b\cdot\mathbf b$$, and not by the length? Because t counts *steps of the size of* $$\mathbf b$$. Make $$\mathbf b$$ twice as long, and you need half as many steps. The dot product doubles, $$\mathbf b\cdot\mathbf b$$ becomes four times as large, and the nearest point stays where it is. If you want the length of the shadow and not the number of steps, then divide by $$\lvert\mathbf b\rvert$$ once.

So the phone did a projection. Its 24/8 is $$\frac{\mathbf r\cdot\mathbf A}{\mathbf A\cdot\mathbf A}$$: *how many steps of pattern A are in what I hear?*

### Step 6: In a net with right angles, the addresses are free

In lesson 12.1 you had to solve equations to find how much of each sack goes into a bowl. The phone finds how much of each satellite is in the air with one dot product per satellite. Why does it have it so easy?

{% include figure.html name="dp-net" caption="The same point in two nets. Left: a net with right angles. The shadows on the two arrows are the two steps of the walk. Right: a slanted net. The shadows are too long, because each arrow also catches a part of what belongs to the other." %}

In a net with right angles, the shadow on each arrow *is* the step along that arrow. In a slanted net it is not. Say it as a rule:

> **If a vector is a combination of vectors that are orthogonal to each other, then each amount is a projection:**
>
> $$\begin{aligned} \mathbf r &= a\,\mathbf A + b\,\mathbf B + \dots \\[4pt] \text{gives}\quad a &= \frac{\mathbf r\cdot\mathbf A}{\mathbf A\cdot\mathbf A} \end{aligned}$$

If the vectors are *not* orthogonal, the formula still gives a number. It is still the shadow. But it is not the amount. In Example 3 this mistake turns a wind of 9 metres per second into one of nearly 13.

That is why people go to such lengths to get right angles. They build machines in x, y and z. They write a sound as a sum of pure tones (Stage 17). And they turn slanted nets into right-angled ones (lesson 12.13).

### Step 7: Almost at right angles, and lots of room

Where do such patterns come from? You double them. From a pattern $$\mathbf a$$ make two that are twice as long: $$\mathbf a$$ followed by $$\mathbf a$$, and $$\mathbf a$$ followed by $$-\mathbf a$$. Their dot product is $$\mathbf a\cdot\mathbf a - \mathbf a\cdot\mathbf a = 0$$. So + gives ++ and +−. These two give ++++, ++−−, +−+− and +−−+, and the next round gives eight patterns with eight steps. (If $$\mathbf a$$ and $$\mathbf b$$ are orthogonal, then everything made from $$\mathbf a$$ is orthogonal to everything made from $$\mathbf b$$, because each half gives 0.) A, B, C and D are four of them.

Eight steps give eight patterns that are orthogonal to each other. A ninth is not possible: in n dimensions there is no room for more than n directions with right angles between all of them (a consequence of lesson 12.9). So with 32 satellites, are 32 steps enough? They would be, if all of them sent in step. But they are at different distances, so their patterns arrive shifted against each other, and a shifted pattern is a new pattern. So every satellite brings not one arrow but as many as there are steps, one for each shift. For so many right angles there is no room.

The way out is to give up perfection. The real patterns have 1,023 steps. The dot product of a pattern with itself is 1,023. The dot product of two different ones, under any shift, is one of three numbers: 63, −1 or −65. That is at most about 6 per cent. *Almost* orthogonal is enough.

And almost orthogonal is easy to have if the lists are long. That is one of the strangest facts about many dimensions. Take two arrows at random. In the plane they can have any angle. In space, angles near 90° are more common. In many dimensions they are nearly the only ones. The table says in which range you find 95 of 100 random pairs:

| length of the lists | range of the angle |
| --- | --- |
| 2 numbers | 4° to 176° |
| 10 numbers | 53° to 127° |
| 100 numbers | 79° to 101° |
| 1,000 numbers | 86° to 94° |

{% include figure.html name="dp-angles" caption="How often each angle occurs between two random lists. With 3 numbers all kinds of angles are common. With 30 most are near 90°. With 1,000 there is hardly anything else." %}

Why? In a sum of a thousand products with random signs, plus and minus cancel almost completely. Problem 12 shows that such a sum typically has a size of about $$\sqrt n$$. The largest possible value is n. So the cosine is about $$1/\sqrt n$$, and for n = 1,000 this is 3 per cent.

The phone lives from the same fact. At its antenna the noise is much louder than the satellites. But over 1,023 steps the signal grows like 1,023, and the noise only like $$\sqrt{1023}$$, which is 32. *What fits adds up. What does not fit cancels.* The program at the end of this lesson finds four satellites under noise that is four times as loud as each of them.

**A warning with it.** "Random" lists have plus and minus in them. Real data often do not. Blood values, prices and points in a test are all positive, so all these arrows point into the same corner of the space, and no angle is above 90°. If the numbers in each list are also of similar size, as with points from 1 to 10, then nearly *every* pair has a high cosine, and it says little. Problem 10 shows two readers with exactly opposite taste and a similarity of 91 per cent. The remedy is to take off the average first.

## Where the formula comes from

**The angle.** Let two arrows make the angle θ. The third side of the triangle is $$\mathbf a - \mathbf b$$. Work out its length in two ways. The law of cosines says

$$\lvert\mathbf a - \mathbf b\rvert^2 = \lvert\mathbf a\rvert^2 + \lvert\mathbf b\rvert^2 - 2\,\lvert\mathbf a\rvert\,\lvert\mathbf b\rvert\cos\theta$$

The three rules of Step 1 say

$$(\mathbf a - \mathbf b)\cdot(\mathbf a - \mathbf b) = \lvert\mathbf a\rvert^2 - 2\,\mathbf a\cdot\mathbf b + \lvert\mathbf b\rvert^2$$

Both are the same number. Compare them, and only one thing can differ: $$\mathbf a\cdot\mathbf b = \lvert\mathbf a\rvert\,\lvert\mathbf b\rvert\cos\theta$$. In 6.12 you saw this for two components. Here nobody asked how many there are.

**The nearest point.** That the foot at the right angle is nearest should not rest on a carpenter. Let $$\mathbf f = t\,\mathbf b$$ be the foot, and let $$\mathbf q$$ be any other point of the line. The way from $$\mathbf q$$ to $$\mathbf a$$ goes first along the line to $$\mathbf f$$, and then up along the rest. These two stand at right angles. So

$$\lvert\mathbf a - \mathbf q\rvert^2 = \lvert\mathbf f - \mathbf q\rvert^2 + \lvert\mathbf a - \mathbf f\rvert^2$$

The second term is the same for all points $$\mathbf q$$. The first is never negative, and it is 0 only at the foot. So every other point is farther away. You did not need a derivative, and you know that there is no second nearest point. In lesson 12.13 the same three lines will find the nearest point in a plane, and in any span.

**Why the cosine never leaves its limits.** The rest has a length, and its square is not negative. By Pythagoras

$$\begin{aligned} \lvert\mathbf a\rvert^2 - \frac{(\mathbf a\cdot\mathbf b)^2}{\lvert\mathbf b\rvert^2} &\ge 0 \\[4pt] \text{so}\quad (\mathbf a\cdot\mathbf b)^2 &\le \lvert\mathbf a\rvert^2\,\lvert\mathbf b\rvert^2 \end{aligned}$$

That is the Cauchy-Schwarz inequality of lesson 5.10, and now it has a picture: *a shadow is never longer than the stick.* The two sides are equal exactly if there is no rest, so if $$\mathbf a$$ lies on the line of $$\mathbf b$$ (or if $$\mathbf b = \mathbf 0$$, where both sides are 0). For the law of cosines you need a triangle in a plane. This proof needs nothing but the three rules. So the fraction $$\frac{\mathbf a\cdot\mathbf b}{\lvert\mathbf a\rvert\lvert\mathbf b\rvert}$$ lies between −1 and 1 for every two lists that are not zero, and there always is an angle with this cosine.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Keep one picture: an arrow, a line, and a rest at right angles to the line. Write "rest · b = 0" with the rest $$\mathbf a - t\,\mathbf b$$, and t falls out. Pythagoras on the same picture gives the length of the rest, and also the fact that a dot product is never larger than the product of the lengths. The cosine is "shadow divided by stick". And if you forget whether to divide by $$\lvert\mathbf b\rvert$$ or by $$\mathbf b\cdot\mathbf b$$, test with $$\mathbf a = \mathbf b$$: then t must be 1.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: How close does the borehole come to the old gallery?

A company drills a straight hole for a heat pump. It starts at the drill rig, which is the point 0, and runs in the direction (2, 1, −2): two parts east, one part north, two parts down. From old mine maps the engineers know the end of a flooded gallery. It lies at $$\mathbf m = (190, 100, -120)$$, in metres from the rig. The rule says: keep at least 50 metres away from it.

**Asked.** How close does the hole come to this point, and after how many metres of drilling?

**Plan.** The hole is a line through 0 with the direction $$\mathbf d$$. The nearest point is the foot of a right angle. So find t from the dot products, then the foot, then the rest and its length.

**Work.** *The two dot products:*

$$\begin{aligned} \mathbf m\cdot\mathbf d &= 190\cdot 2 + 100\cdot 1 + (-120)\cdot(-2) \\[4pt] &= 380 + 100 + 240 = 720 \end{aligned}$$

$$\mathbf d\cdot\mathbf d = 4 + 1 + 4 = 9$$

*So* t = 720/9 = 80, and the foot is $$80\,\mathbf d = (160, 80, -160)$$.

*The rest:* (190 − 160, 100 − 80, −120 + 160) = (30, 20, 40). Its length is $$\sqrt{900 + 400 + 1600} = \sqrt{2900} = 53.9$$ metres.

*How far down the hole is that?* t = 80 is not a number of metres. It counts steps of the length $$\lvert\mathbf d\rvert = 3$$. So it is 240 metres of drilling.

{% include figure.html name="dp-bore" caption="The hole, seen from the side. After 240 metres it passes the end of the gallery at a distance of 53.9 metres. The rest stands at right angles to the hole." %}

**Close.** *Check the right angle:* (30, 20, 40) · (2, 1, −2) = 60 + 20 − 80 = 0 ✓. *Check with Pythagoras:* the end of the gallery is $$\sqrt{190^2 + 100^2 + 120^2} = 246.0$$ metres from the rig, and $$240^2 + 53.9^2$$ gives the same: $$\sqrt{57600 + 2900} = 246.0$$ ✓.

53.9 is more than 50. *May they drill?* Not yet. A drill never runs exactly straight. If it is off by only 1 degree, then after 240 metres it is off by 240 · tan 1° = 4.2 metres, and the margin above 50 is only 3.9. And the old map has an error as well. The calculation is right, and the answer to the owner is still: turn the hole a little to the other side.

### Example 2: Your move. A nose with four sensors

An electronic nose has four sensors. Each of them reacts to many gases, but not equally strongly. The maker has measured three gases at full strength:

| gas | four sensors |
| --- | --- |
| nail polish remover | (8, 1, 4, 0) |
| alcohol | (4, 7, 4, 0) |
| ammonia | (1, 2, 2, 4) |

Assume that half as much gas gives half the reading in all four places, and that two gases add up. (Real sensors do it only roughly, and only for small amounts.)

- (a) Find the lengths of the three lists, and the angle between each two.
- (b) A sample gives (1.4, 2.4, 1.2, 0.2). A programmer looks for the gas with the smallest *distance* from it. What comes out, and why is it wrong?
- (c) Look for the smallest *angle*. Which gas is it, and how much of it?
- (d) Another sample gives (6, 4, 4, 0). Which gas is this?
- (e) A third gives (−0.1, 0.2, 0.1, −0.2). The program reports: "alcohol, 61 degrees". What do you say?

<details class="check" markdown="1">
<summary>Part (a): lengths and angles</summary>

$$\sqrt{64 + 1 + 16} = 9$$, $$\sqrt{16 + 49 + 16} = 9$$ and $$\sqrt{1 + 4 + 4 + 16} = 5$$.

Remover and alcohol: 32 + 7 + 16 = 55, and 55/81 = 0.679, so 47.2°. Remover and ammonia: 8 + 2 + 8 + 0 = 18, and 18/45 = 0.4, so 66.4°. Alcohol and ammonia: 4 + 14 + 8 + 0 = 26, and 26/45 = 0.578, so 54.7°.

The directions are far apart. So this nose can tell the three gases from each other.

</details>

<details class="check" markdown="1">
<summary>Part (b): the smallest distance</summary>

To remover: the difference is (6.6, −1.4, 2.8, −0.2), with the length 7.3. To alcohol: (2.6, 4.6, 2.8, −0.2), length 6.0. To ammonia: (−0.4, −0.4, 0.8, 3.8), length 3.9.

So the program says "ammonia". But look at the fourth sensor. It is the one that reacts to ammonia, and it is almost silent. Ammonia wins only because its list is *short*, and the sample is short too. *A distance mixes up two questions: which gas, and how much.*

</details>

<details class="check" markdown="1">
<summary>Part (c): the smallest angle</summary>

The sample has the length $$\sqrt{1.96 + 5.76 + 1.44 + 0.04} = 3.033$$. Its dot products are 18.4 with remover, 27.2 with alcohol and 9.4 with ammonia. Divide by both lengths:

- remover: 18.4/(9 · 3.033) = 0.674, so 48°
- alcohol: 27.2/(9 · 3.033) = 0.996, so 5°
- ammonia: 9.4/(5 · 3.033) = 0.620, so 52°

It is alcohol. *How much?* That is the projection: t = 27.2/81 = 0.34. So about a third of full strength. The rest is (0.06, 0.05, −0.14, 0.2), with a length of 0.26. That is small against 3.03 and looks like noise.

The direction says *which*. The length along it says *how much*. The rest says *how well it fits*.

</details>

<details class="check" markdown="1">
<summary>Part (d): between two gases</summary>

The length is $$\sqrt{68} = 8.25$$. The dot product with remover is 48 + 4 + 16 = 68, and with alcohol it is 24 + 28 + 16 = 68. So both angles are the same, with the cosine 68/(9 · 8.25) = 0.916, and that is 23.6°. With ammonia it is 6 + 8 + 8 = 22, and 22/(5 · 8.25) = 0.53, so 58°.

It is neither of them. The angle of 23.6° is much too large for noise, if a single gas came as close as 5° in part (c). The direction lies in the middle between two gases. So try a mixture: a · (8, 1, 4, 0) + b · (4, 7, 4, 0). From the first two places 8a + 4b = 6 and a + 7b = 4. That gives a = b = 0.5, and the third place agrees: 2 + 2 = 4 ✓.

Note that the shadow on each of the two is 68/81 = 0.84, and not 0.5. The two gases do not stand at right angles. More about this in Example 3.

</details>

<details class="check" markdown="1">
<summary>Part (e): almost nothing</summary>

The length is $$\sqrt{0.01 + 0.04 + 0.01 + 0.04} = 0.32$$. That is about as long as the rest in part (c), so as long as the noise. *A list that consists of noise has a direction too, but it means nothing.* Formulas do not warn you. You always get an angle. So ask for the length first, and give an answer only if it is well above the noise.

</details>

### Example 3: Off the usual path. Two shadows do not make an arrow

A wind meter without moving parts sends sound along two arms and measures how much of the wind blows along each. The first arm points east, $$\mathbf u = (1, 0)$$. The second arm does not point north, because there it would stand in the way of the mast. It points along $$\mathbf v = (0.6, 0.8)$$. Both are unit vectors. The meter shows 5 metres per second along $$\mathbf u$$ and 9 along $$\mathbf v$$.

**Asked.** What is the wind?

**The wrong turn.** "5 along $$\mathbf u$$ and 9 along $$\mathbf v$$. So the wind is

$$5\,\mathbf u + 9\,\mathbf v = (5 + 5.4,\; 7.2) = (10.4,\; 7.2)$$

That is $$\sqrt{10.4^2 + 7.2^2} = 12.6$$ metres per second. Take down the tent."

**What went wrong.** Read what the meter shows. It shows *shadows*: $$\mathbf w\cdot\mathbf u = 5$$ and $$\mathbf w\cdot\mathbf v = 9$$. The formula with the plus wants *amounts*, steps in a net. With arms at right angles the two are the same. Here the angle between the arms has the cosine 0.6, so each arm also feels a part of the wind that belongs to the other. If you add both shadows, this common part is counted twice.

**How to notice.** Take your result back to the meter. A wind of (10.4, 7.2) would show 10.4 on the first arm, and not 5. That test costs one line. Better still, look at the arms before you calculate: $$\mathbf u\cdot\mathbf v = 0.6$$, and not 0. *Before you add projections, check that the directions are orthogonal.*

{% include figure.html name="dp-wind" caption="Left: the true wind and its two shadows on the arms. Right: the two shadows, added as if they were steps. The result is too long, and its own shadow on the first arm is 10.4 instead of 5." %}

**The right way.** Write the wind as (x, y) and let it say what it does to each arm:

$$\begin{aligned} x &= 5 \\ 0.6x + 0.8y &= 9 \end{aligned}$$

So 0.8y = 6 and y = 7.5. The wind is (5, 7.5), with $$\sqrt{25 + 56.25} = 9.0$$ metres per second, and it blows towards the north-east, 56° from east towards north. *Check:* 0.6 · 5 + 0.8 · 7.5 = 3 + 6 = 9 ✓.

And the amounts, if you want them: from a + 0.6b = 5 and 0.6a + b = 9 you get b = 9.375 and a = −0.625. The first amount is *negative*, although the shadow on this arm is 5. So shadows and amounts need not even have the same sign.

## What people get wrong

**Adding the projections on directions that are not orthogonal.** That was Example 3. *How to notice:* calculate the dot product of the directions first. If it is not 0, you have to solve equations. And project your result back: it must give the numbers with which you started.

**Dividing by the length instead of its square.** The number of steps is $$\frac{\mathbf a\cdot\mathbf b}{\mathbf b\cdot\mathbf b}$$. The length of the shadow is $$\frac{\mathbf a\cdot\mathbf b}{\lvert\mathbf b\rvert}$$. For unit vectors both are the same, and that is why people mix them up. *How to notice:* put $$\mathbf a = \mathbf b$$. The number of steps must be 1. Or test that the rest is orthogonal to $$\mathbf b$$.

**Taking a large dot product for a good match.** A dot product grows with the length. In a search engine a long text has larger word counts than a short one, so it gets a larger dot product with *every* question. *How to notice:* double one of the lists. If your score doubles too, it does not measure the match alone.

**Taking a length seriously that mixes units.** Metres and kilograms under one root. *How to notice:* change one unit, say from metres to centimetres. If the order of your results changes, then it was the unit that decided.

**Being impressed by a cosine of 0.9.** If all numbers are positive, two lists that have nothing to do with each other may have such a value. *How to notice:* work out the cosine for some pairs that surely do not belong together. That is your zero line. Often you must take off the average first (Problem 10).

**Finding a small angle from its cosine.** Near 0° the cosine hardly moves. A cosine of 0.9999 with an error of 0.0001 in it can mean anything between 0° and 1.1°. *How to notice:* your cosine starts with several nines, and the last digit decides. Use the rest instead: the sine is the length of the rest divided by the length of $$\mathbf a$$, and near 0° the sine moves at full speed.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Let $$\mathbf a = (1, 2, -2, 4)$$, $$\mathbf b = (3, 0, 4, 0)$$ and $$\mathbf c = (0, 2, 0, -1)$$.

- (a) Find the three lengths.
- (b) Find $$\mathbf a\cdot\mathbf b$$ and the angle between $$\mathbf a$$ and $$\mathbf b$$.
- (c) Which pairs are orthogonal?
- (d) Find the distance between $$\mathbf a$$ and $$\mathbf b$$ in two ways: from the difference, and from the lengths and the dot product.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\sqrt{1 + 4 + 4 + 16} = 5$$, $$\sqrt{9 + 16} = 5$$ and $$\sqrt{4 + 1} = \sqrt 5 = 2.236$$.

(b) 3 + 0 − 8 + 0 = −5. So cos θ = −5/25 = −0.2 and θ = 101.5°.

(c) $$\mathbf a\cdot\mathbf c$$ = 0 + 4 + 0 − 4 = 0, and $$\mathbf b\cdot\mathbf c$$ = 0. In the second pair every product is 0, because one list is empty wherever the other is not. In the first pair the products cancel. Both are right angles.

(d) The difference is (−2, 2, −6, 4), with 4 + 4 + 36 + 16 = 60. From the rule: 25 + 25 − 2 · (−5) = 60. So $$\sqrt{60} = 7.75$$.

**Check.** An angle above 90° must give a third side that is longer than $$\sqrt{25 + 25} = 7.07$$ ✓.

**Answer:** (a) 5, 5, 2.236. (b) −5 and 101.5°. (c) a and c, b and c. (d) 7.75.

</details>

**2.** Which of these mean something? Say what comes out, a number or a vector, or why it is nonsense.

- (a) $$(\mathbf a\cdot\mathbf b)\,\mathbf c$$
- (b) $$\mathbf a\cdot(\mathbf b\cdot\mathbf c)$$
- (c) $$\mathbf a\cdot\mathbf b + \mathbf c$$
- (d) $$\dfrac{\mathbf a\cdot\mathbf b}{\mathbf a\cdot\mathbf c}$$
- (e) $$\dfrac{\mathbf a}{\mathbf b}$$
- (f) $$\sqrt{\mathbf a\cdot\mathbf a} + \lvert\mathbf b\rvert$$

A friend shortens the fraction in (d) to $$\frac{\mathbf b}{\mathbf c}$$. What do you say?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A number times a vector: a vector along $$\mathbf c$$.

(b) Nonsense. The bracket is a number, and a dot product needs two vectors.

(c) Nonsense. A number cannot be added to a vector.

(d) A number divided by a number: a number, if $$\mathbf a\cdot\mathbf c \ne 0$$.

(e) Nonsense. A vector cannot be divided by a vector. If there were such a thing, call it q, then q · b = a would have to have one solution. But if q is a number, there is a solution only when both lie on one line.

(f) Two numbers: a number, the sum of two lengths.

The friend has cancelled a factor that is not a factor. $$\mathbf a\cdot\mathbf b$$ is not "a times b" but a sum of products. Take $$\mathbf a = (1, 0)$$, $$\mathbf b = (2, 5)$$, $$\mathbf c = (1, 9)$$: the fraction is 2. The friend's result does not even exist.

**Check.** Count: a dot product takes two vectors and gives a number. After that, only the rules for numbers hold.

**Answer:** (a) vector, (d) and (f) number, the others are nonsense. You cannot cancel a vector.

</details>

**3.** Project $$\mathbf a = (7, 3, 8, 2)$$ onto $$\mathbf 1 = (1, 1, 1, 1)$$.

- (a) Find t, the projection and the rest.
- (b) What is t, in everyday words? Does that hold for every list?
- (c) What does the rest say about the list? How long is it?
- (d) Which single number c makes the sum of squares $$(7 - c)^2 + (3 - c)^2 + (8 - c)^2 + (2 - c)^2$$ smallest? Answer without a derivative.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\mathbf a\cdot\mathbf 1 = 20$$ and $$\mathbf 1\cdot\mathbf 1 = 4$$, so t = 5. The projection is (5, 5, 5, 5) and the rest is (2, −2, 3, −3).

(b) It is the *average*. For a list of n numbers t is the sum divided by n, always.

(c) It says how far each number lies above or below the average. Its length is $$\sqrt{4 + 4 + 9 + 9} = \sqrt{26} = 5.10$$. A list of equal numbers has no rest. The more the numbers scatter, the longer it is. (Stage 14 divides by the root of the number of entries and calls it the standard deviation.)

(d) The sum is $$\lvert\mathbf a - c\,\mathbf 1\rvert^2$$, a squared distance from a point on the line of $$\mathbf 1$$. It is smallest at the foot, so for c = 5. *The average is the nearest constant list.*

**Check.** The rest must be orthogonal to $$\mathbf 1$$: 2 − 2 + 3 − 3 = 0 ✓. In words: the differences from an average always cancel.

**Answer:** (a) 5, (5, 5, 5, 5) and (2, −2, 3, −3). (b) The average. (c) The scatter, 5.10. (d) 5.

</details>

**4.** Right angles to order.

- (a) For which k are (k, 3, −1) and (2, k, 10) orthogonal?
- (b) Find a vector that is orthogonal to (1, 2, 2) *and* to (2, 1, −2).
- (c) Write (3, 6, −3) as a combination of (1, 2, 2), (2, 1, −2) and your vector from (b). Do not solve any equations.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2k + 3k − 10 = 0, so k = 2.

(b) For (x, y, z) you need x + 2y + 2z = 0 and 2x + y − 2z = 0. Add them: 3x + 3y = 0, so y = −x. Then x − 2x + 2z = 0, so z = x/2. With x = 2 it is (2, −2, 1). Every multiple is right, too.

(c) All three have the squared length 9, and each two are orthogonal: (1, 2, 2) · (2, 1, −2) = 2 + 2 − 4 = 0. So the amounts are projections:

- (3 + 12 − 6)/9 = 1
- (6 + 6 + 6)/9 = 2
- (6 − 12 − 3)/9 = −1

**Check.** (1, 2, 2) + (4, 2, −4) − (2, −2, 1) = (3, 6, −3) ✓.

**Answer:** (a) 2. (b) (2, −2, 1) or a multiple of it. (c) The amounts are 1, 2 and −1.

</details>

**5.** True or false? Give a reason or a counterexample.

- (a) If $$\mathbf a\cdot\mathbf b = \mathbf a\cdot\mathbf c$$ and $$\mathbf a \ne \mathbf 0$$, then $$\mathbf b = \mathbf c$$.
- (b) If $$\mathbf a$$ is orthogonal to $$\mathbf b$$, and $$\mathbf b$$ to $$\mathbf c$$, then $$\mathbf a$$ is orthogonal to $$\mathbf c$$.
- (c) The projections of $$\mathbf a$$ onto $$\mathbf b$$ and onto $$-3\mathbf b$$ are the same.
- (d) The projection of $$\mathbf a$$ onto $$\mathbf b$$ is never longer than $$\mathbf a$$.
- (e) The projection of $$\mathbf a$$ onto $$\mathbf b$$ is never longer than $$\mathbf b$$.
- (f) If $$\mathbf a$$ is orthogonal to $$\mathbf b$$ and to $$\mathbf c$$, then also to $$5\mathbf b - 2\mathbf c$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. It only says $$\mathbf a\cdot(\mathbf b - \mathbf c) = 0$$, so the difference is orthogonal to $$\mathbf a$$. Example: (1, 0), (2, 5) and (2, 9).

(b) False. In the plane (1, 0), (0, 1), (1, 0): the first and the third are the same.

(c) True. Both have the same line. The number t is different: with $$-3\mathbf b$$ it is −1/3 of the old one, and the point is the same.

(d) True. The stick is the long side of a right triangle, and the shadow is one of the others.

(e) False. A long stick can throw a shadow far beyond a short arrow. For (10, 0) and (1, 0) the shadow is ten times as long as $$\mathbf b$$.

(f) True. Multiply out: 5 · 0 − 2 · 0 = 0. So a vector that is orthogonal to two arrows is orthogonal to everything in their span.

**Check.** For the false ones a single example is enough. For the true ones you need a reason that holds for all vectors, also for 0.

**Answer:** (c), (d) and (f) are true.

</details>

### In the wild

**6.** *An echo in the noise.* A fishing boat measures the depth of the water. It sends a short pattern of seven beats, (+, +, +, −, −, +, −), and then listens. The first number is heard 20 milliseconds after the start of the pattern, then comes one more every 2 milliseconds, which is also the length of a beat:

0.3, −0.6, 0.2, 0.9, 1.4, 0.6, −0.7, −1.3, 0.5, −0.8, 0.4, −0.2

- (a) The echo may begin at the first number, or at the second, and so on up to the sixth. Work out the dot product of the pattern with the seven numbers from there on, in all six cases.
- (b) When did the echo begin to arrive? How deep is the water? Sound runs 1,500 metres per second in it.
- (c) Look at the loudest single number. Would you have found the echo from it?
- (d) Shift the pattern against itself by 1, 2, … 6 places, and take the dot product of the parts that overlap. Why is this pattern a good one?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From the first number: 0.3 − 0.6 + 0.2 − 0.9 − 1.4 + 0.6 + 0.7 = −1.1. From the second: −0.6 + 0.2 + 0.9 − 1.4 − 0.6 − 0.7 + 1.3 = −0.9. From the third: 0.2 + 0.9 + 1.4 − 0.6 + 0.7 − 1.3 − 0.5 = 0.8. From the fourth: 0.9 + 1.4 + 0.6 + 0.7 + 1.3 + 0.5 + 0.8 = 6.2. From the fifth: 1.4 + 0.6 − 0.7 + 1.3 − 0.5 − 0.8 − 0.4 = 0.9. From the sixth: 0.6 − 0.7 − 1.3 − 0.5 + 0.8 + 0.4 + 0.2 = −0.5.

(b) At the fourth number, so after 20 + 3 · 2 = 26 milliseconds. The sound has gone down and up again: 1500 · 0.026/2 = 19.5 metres.

(c) The loudest is 1.4, the fifth one, and −1.3 is nearly as loud. You would have been wrong by one beat, and with a little more noise by much more. The dot product 6.2 stands far above all the others.

(d) The overlaps give 0, −1, 0, −1, 0, −1. Without a shift it is 7. So the pattern hardly resembles its own shifted copies. A pattern of seven plus signs would give 6, 5, 4 … and the peak would be a blunt hill.

**Check.** At the right place all seven products are positive. The echo has a strength of about 6.2/7 = 0.89.

**Answer:** (a) −1.1, −0.9, 0.8, 6.2, 0.9, −0.5. (b) After 26 ms, 19.5 m. (c) No. (d) Its shifted copies are almost orthogonal to it.

</details>

**7.** *The shape of methane.* In a molecule of natural gas a carbon atom sits in the middle. Four hydrogen atoms sit around it, as far from each other as they can. Put the carbon at 0. Then the four directions are (1, 1, 1), (1, −1, −1), (−1, 1, −1) and (−1, −1, 1), four corners of a cube.

- (a) Find the angle between two bonds. Is it the same for every pair?
- (b) Add up the four vectors. What does the result say?
- (c) Each bond is 0.109 nanometres long. How far apart are two hydrogen atoms?
- (d) In water the angle between the two bonds is only 104.5°. What is the cosine, and where would you put the two bonds in the plane?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (1, 1, 1) · (1, −1, −1) = −1, and both have the length $$\sqrt 3$$. So cos θ = −1/3 and θ = 109.5°. In every pair two signs differ and one agrees, so it is always −1.

(b) (0, 0, 0). The four directions balance each other. If each carries the same charge, the molecule pulls to no side.

(c) By the law of cosines the squared distance is $$2 \cdot 0.109^2\left(1 + \tfrac13\right) = 0.03168$$. So it is 0.178 nm.

(d) cos 104.5° = −0.250. Put the one bond along (1, 0) and the other along (−0.250, 0.968). (Or put both at 52.25° to the left and to the right of an axis.)

**Check.** (b) gives a proof of (a), without a cube. Let the four unit vectors add up to 0, and let each two of them make the same angle θ. Take the dot product with the first one: 1 + 3 cos θ = 0.

**Answer:** (a) 109.5°, for each pair. (b) 0, they balance. (c) 0.178 nm. (d) −0.250, along (1, 0) and (−0.250, 0.968).

</details>

{% include figure.html name="dp-methane" caption="Four corners of a cube that do not share an edge. Each two of the four directions make the same angle." %}

**8.** *Which roof?* A solar panel gets the share $$\mathbf s\cdot\mathbf n$$ of full sunlight, where $$\mathbf s$$ is the unit vector towards the Sun and $$\mathbf n$$ is the unit vector that stands at right angles on the panel. Use the axes (east, north, up). Now the Sun stands 35° above the horizon, in the direction 140°, counted from north towards east.

- (a) Find $$\mathbf s$$.
- (b) A roof slopes down at 30°, once towards the south, once towards the east, once towards the north. Find $$\mathbf n$$ and the share for each.
- (c) What does the formula say for a wall that faces north? What is true?
- (d) A leaflet says: "Turn the panel 10° away from the Sun, and you lose only 1.5 per cent. Turn it by 60°, and you lose half." Check both.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The shadow on the ground has the length cos 35° = 0.819, the height is sin 35° = 0.574. The ground part points at 140°: east 0.819 · sin 140° = 0.527, north 0.819 · cos 140° = −0.628. So $$\mathbf s = (0.527, -0.628, 0.574)$$.

(b) A flat roof has $$\mathbf n = (0, 0, 1)$$. If it slopes down towards the south by 30°, then $$\mathbf n$$ leans to the south by 30°: (0, −0.5, 0.866). The share is 0.3138 + 0.4967 = 0.8105. East: (0.5, 0, 0.866) gives 0.2633 + 0.4967 = 0.7600. North: (0, 0.5, 0.866) gives −0.3138 + 0.4967 = 0.1829. (Here four digits were kept.)

(c) $$\mathbf n = (0, 1, 0)$$ gives −0.628. A negative share of light does not exist. The Sun stands behind the wall, and the direct light is 0. The formula holds only while the Sun is in front, so use the larger of 0 and $$\mathbf s\cdot\mathbf n$$.

(d) cos 10° = 0.985, a loss of 1.5 per cent ✓. cos 60° = 0.5 ✓. At first you lose almost nothing, because a cosine is flat at its top. Then it goes quickly.

**Check.** $$\mathbf s$$ must have the length 1: 0.278 + 0.394 + 0.329 = 1.001 ✓. (Clouds and the light from the blue sky are not in this model. So a north roof gets more in reality than 18 per cent.)

**Answer:** (a) (0.527, −0.628, 0.574). (b) 81, 76 and 18 per cent. (c) The formula says −0.63, and the truth is 0. (d) Both are right.

</details>

**9.** *Weighing fish on a rolling ship.* The scale goes up and down with the waves. So the crew hangs a second scale beside it, with a known weight on it. That one shows only the movement: $$\mathbf p = (3, -1, -4, 1, 2, -1)$$, at six moments. At the same six moments the box of fish shows, in kilograms:

21.6, 19.4, 18.1, 20.4, 21.1, 19.4

- (a) How much of the pattern $$\mathbf p$$ is in the readings? Take it out. How much do the readings still scatter?
- (b) The average of the six readings does not change when you take out the pattern. Why? What is the correction good for, then?
- (c) Suppose that you had only the first three moments, and used the same t. What does the average give without the correction, and what with it?
- (d) The crew is so pleased that they take out the pattern of the waves from everything, also from the readings of the pressure on the hull. Which true effect might get lost?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The dot product with $$\mathbf p$$ is 64.8 − 19.4 − 72.4 + 20.4 + 42.2 − 19.4 = 16.2, and $$\mathbf p\cdot\mathbf p = 9 + 1 + 16 + 1 + 4 + 1 = 32$$. So t = 0.506. The rest is

20.08, 19.91, 20.13, 19.89, 20.09, 19.91

Before, the readings were up to 1.9 kg away from 20. Now it is at most 0.13 kg.

(b) The numbers in $$\mathbf p$$ add up to 0, so $$\mathbf p$$ is orthogonal to (1, 1, 1, 1, 1, 1). And the average is the projection onto this list (Problem 3). Taking out $$\mathbf p$$ does not disturb it. The gain is that every *single* reading is now good. You need not wait for six moments that happen to cancel.

(c) Without the correction: 59.1/3 = 19.7. With it: (20.08 + 19.91 + 20.13)/3 = 20.04. Three moments do not cover the waves evenly, 3 − 1 − 4 = −2, so the average is off. The correction repairs that.

(d) The pressure on the hull really changes in time with the waves. A projection does not ask where something comes from. *It takes out everything that runs parallel to the pattern, the disturbance and the truth.* If you want to know something that moves in time with the waves, this method throws it away.

**Check.** The rest must be orthogonal to $$\mathbf p$$: 60.24 − 19.91 − 80.52 + 19.89 + 40.18 − 19.91 = −0.03, and that is 0 within the rounding ✓.

**Answer:** (a) t = 0.506, and at most 0.13 kg is left. (b) p is orthogonal to the list of ones; each single reading becomes usable. (c) 19.7 against 20.04 kg. (d) Every true effect that swings with the waves.

</details>

**10.** *Find the mistake.* A reading club gives points from 1 to 10 to five books. The website wants to recommend books to Kim, and looks for people with similar taste:

| reader | five books |
| --- | --- |
| Kim | (9, 6, 9, 5, 6) |
| Lou | (5, 8, 6, 9, 7) |
| Max | (4, 3, 4, 2, 2) |

"Cosine similarity of Kim and Lou: 91 per cent. A very good match. The distance between Kim and Lou is 6.8, and between Kim and Max it is 9.2. So we recommend to Kim what Lou likes."

- (a) Are the numbers right?
- (b) What does Kim like that Lou does not? What is wrong with the conclusion?
- (c) Take off each reader's own average, and work out the cosines again.
- (d) When would it be a mistake to take off the average?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Yes. Kim and Lou: 45 + 48 + 54 + 45 + 42 = 234, and 234/$$\sqrt{259 \cdot 255}$$ = 0.911. The distances are $$\sqrt{46} = 6.8$$ and $$\sqrt{84} = 9.2$$.

(b) Kim's favourites are books 1 and 3, and Lou puts these last. Lou's favourite is book 4, and Kim puts it last. Their taste is nearly opposite. All points are positive, so all three arrows point into the same corner, and every cosine is high. And the distance sees that Max is a harsh judge, not that Max puts the books in nearly the same order as Kim. (The website has not looked at the plain cosine of Kim and Max. It is 0.994. So the order would have been right. But on a scale where 0.91 means "opposite" and 0.99 means "the same", nobody can read anything.)

(c) The averages are 7, 7 and 3. What is left:

- Kim (2, −1, 2, −2, −1), length $$\sqrt{14}$$
- Lou (−2, 1, −1, 2, 0), length $$\sqrt{10}$$
- Max (1, 0, 1, −1, −1), length 2

Kim and Lou: (−4 − 1 − 2 − 4 + 0)/$$\sqrt{140}$$ = −11/11.83 = −0.93. Kim and Max: (2 + 0 + 2 + 2 + 1)/$$(2\sqrt{14})$$ = 7/7.48 = 0.94. So recommend to Kim what *Max* likes.

(d) When the level itself is the message. If you want to know who is content with the whole choice of the club, the averages 7, 7 and 3 are the answer, and you have just thrown them away. And with readers who gave the same points to all books nothing is left at all: the rest is the zero vector, and it has no direction.

**Check.** After taking off the average each list must add up to 0 ✓. (What you did is a projection: the part along (1, 1, 1, 1, 1) is removed. Stage 14 calls the cosine of the rests the *correlation*.)

**Answer:** (a) Yes. (b) Their taste is opposite; lists of positive numbers of similar size look alike even then. (c) −0.93 and 0.94. (d) If the level is what you want to know, or if there is nothing left.

</details>

### Stretch

**11.** *Three honest answers.* A car's computer is broken. From four trips you have the kilometres $$\mathbf x = (120, 310, 80, 240)$$ and the litres $$\mathbf y = (7.6, 18.9, 5.6, 14.9)$$. If the car always used the same amount m per kilometre, then $$\mathbf y = m\,\mathbf x$$. It does not come out exactly.

- (a) Three friends calculate m. One divides the sum of the litres by the sum of the kilometres. One works out litres per kilometre for each trip and takes the average. One takes the projection $$\frac{\mathbf x\cdot\mathbf y}{\mathbf x\cdot\mathbf x}$$. What do they get, in litres per 100 kilometres?
- (b) In which sense is the third number the best one?
- (c) The first friend says: "With mine, the errors of the four trips add up to 0." Show it. Which list is the rest orthogonal to in this case, and which one with the projection?
- (d) Which number would you use for the question how much fuel the car has burned so far? And why does the second number come out so high?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) First: 47.0/750 = 0.06267, so 6.27. Second: the four trips give 6.33, 6.10, 7.00 and 6.21, on average 6.41. Third: $$\mathbf x\cdot\mathbf y = 912 + 5859 + 448 + 3576 = 10795$$ and $$\mathbf x\cdot\mathbf x = 174500$$, so 6.19.

(b) $$m\,\mathbf x$$ is the point on the line of $$\mathbf x$$ that is nearest to $$\mathbf y$$. So the sum of the *squares* of the four errors is as small as it can be.

(c) The errors are $$y_k - m x_k$$, and their sum is $$\sum y_k - m\sum x_k$$. That is 0 exactly for $$m = \frac{\sum y_k}{\sum x_k}$$. So here the rest is orthogonal to (1, 1, 1, 1). With the projection it is orthogonal to $$\mathbf x$$.

(d) The first. It is exact for this question, for it gives back the total of 47.0 litres by construction. The second gives the same weight to each trip, also to the short one of 80 km with its cold engine and 7.0 litres. It answers another question: "What is a typical trip like?" The projection gives most weight to the longest trips, because a square of 310 is large.

**Check.** All three lie between the smallest (6.10) and the largest (7.00) single value ✓. If the four trips had the same consumption, all three would agree.

**Answer:** (a) 6.27, 6.41 and 6.19. (b) Smallest sum of squared errors. (c) Orthogonal to the list of ones, and to x. (d) The first. The second counts the short trip as much as the long ones.

</details>

**12.** *Corners of a cube with many dimensions.* The lists of n numbers that are all +1 or −1 are the corners of a cube with the centre 0.

- (a) What is the angle between the diagonal (1, 1, …, 1) and the edge direction (1, 0, …, 0), for n = 2, 3, 4 and 100?
- (b) n = 8. How many of the 256 corners are orthogonal to a given one?
- (c) Can two corners be orthogonal if n is odd? What does that say about the real satellite patterns, with n = 1023?
- (d) Fix one corner $$\mathbf a$$. Let $$\mathbf b$$ run through *all* $$2^n$$ corners, and take the average of $$(\mathbf a\cdot\mathbf b)^2$$. Show that it is exactly n.
- (e) What does this say about the typical cosine for n = 1023?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The dot product is 1 and the lengths are $$\sqrt n$$ and 1. So $$\cos\theta = \tfrac{1}{\sqrt n}$$: 45°, 54.7°, 60° and 84.3°. The longer the list, the less has the diagonal to do with any single direction.

(b) Exactly four of the eight signs must differ. There are $$\binom 84 = 70$$ ways to choose them (lesson 5.7). That is 27 per cent of all corners.

(c) No. Each product is +1 or −1, and a sum of an odd number of odd numbers is odd. So it is never 0. The best that patterns with 1,023 steps can do is −1 or 1. The real ones reach −1 for most shifts.

(d) Multiply out the square: $$(\mathbf a\cdot\mathbf b)^2 = \sum_i a_i^2b_i^2 + \sum_{i \ne j} a_ib_ia_jb_j$$. The first sum has n terms, and each is 1. In the second sum look at one pair i, j. For half of all corners $$b_ib_j = 1$$, for the other half −1. So on average this term is 0. That leaves n.

(e) The dot product has the typical size $$\sqrt{1023} = 32$$, against 1,023 for a pattern with itself. So the typical cosine is 3 per cent, and the typical angle is within 2° of a right angle. Codes that somebody has carefully constructed are at most 65, but that holds *for every shift*, and not only typically.

**Check.** (d) for n = 2 and a = (1, 1): the four corners give 2, 0, 0, −2, with the squares 4, 0, 0, 4. The average is 2 ✓. And (b): 70/256 = 0.27.

**Answer:** (a) 45°, 54.7°, 60°, 84.3°. (b) 70. (c) No, the sum is odd. (d) Only the n squares are left. (e) About 3 per cent.

</details>

**13.** *Shadows on many arms.*

- (a) Let $$\mathbf e_1, \dots, \mathbf e_k$$ be unit vectors, each two of them orthogonal. Show that they are linearly independent.
- (b) Let $$\mathbf a = c_1\mathbf e_1 + \dots + c_k\mathbf e_k$$. Show that $$\lvert\mathbf a\rvert^2 = c_1^2 + \dots + c_k^2$$. What does this say for a vector that is *not* in their span?
- (c) A wind meter has three arms in the plane, 120° apart: $$\mathbf u_1 = (1, 0)$$, $$\mathbf u_2 = \left(-\tfrac12, \tfrac{\sqrt3}2\right)$$, $$\mathbf u_3 = \left(-\tfrac12, -\tfrac{\sqrt3}2\right)$$. Show that here the sum of the three shadow arrows is always one and a half times the wind.
- (d) It shows 5.0, 1.2 and −6.2. What is the wind? What are the three readings good for, if two would be enough?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let $$c_1\mathbf e_1 + \dots + c_k\mathbf e_k = \mathbf 0$$. Take the dot product with $$\mathbf e_1$$. All terms but the first disappear, and $$c_1 = 0$$ is left. In the same way every other amount is 0. So the only way to reach 0 is not to walk.

(b) Take the dot product of $$\mathbf a$$ with itself and multiply out. All mixed terms contain $$\mathbf e_i\cdot\mathbf e_j = 0$$. The squares are left. For a vector outside the span take the shadows $$c_i = \mathbf a\cdot\mathbf e_i$$. Then there is also a rest, $$\mathbf a - c_1\mathbf e_1 - \dots - c_k\mathbf e_k$$. Its dot product with $$\mathbf e_1$$ is $$c_1 - c_1 = 0$$, because all other terms disappear, and so on. So it is orthogonal to all $$\mathbf e_i$$, and its square is added. So then $$c_1^2 + \dots + c_k^2$$ is *smaller* than $$\lvert\mathbf a\rvert^2$$: shadows on a few axes can lose length, but never invent it.

(c) Let the wind be (x, y). The readings are $$r_1 = x$$, $$r_2 = -\tfrac12x + \tfrac{\sqrt3}2y$$ and $$r_3 = -\tfrac12x - \tfrac{\sqrt3}2y$$. The first component of $$r_1\mathbf u_1 + r_2\mathbf u_2 + r_3\mathbf u_3$$ is

$$x - \tfrac12(r_2 + r_3) = x + \tfrac12x = \tfrac32x$$

The second is $$\tfrac{\sqrt3}2(r_2 - r_3) = \tfrac{\sqrt3}2\cdot\sqrt3\,y = \tfrac32y$$ ✓. The arms are not orthogonal, so the shadows count too much. But they stand so evenly that they count too much *by the same factor in every direction*. Then you can repair it with one number.

(d) Two thirds of the sum: x = 5.0 and $$y = \tfrac23\cdot\tfrac{\sqrt3}2\cdot(1.2 + 6.2) = 4.27$$. So the wind is (5.0, 4.27), 6.6 metres per second. And the third arm is a guard: $$\mathbf u_1 + \mathbf u_2 + \mathbf u_3 = \mathbf 0$$, so the three readings must add up to 0. Here 5.0 + 1.2 − 6.2 = 0 ✓. If a bird sits on one arm, the sum is not 0, and you know that something is wrong. (Which arm it is, the sum does not tell.)

**Check.** The second reading from the wind: −2.5 + 0.866 · 4.27 = 1.2 ✓.

**Answer:** (a) and (b) by multiplying out; outside the span the sum of squares is smaller. (d) (5.0, 4.27), 6.6 m/s. The sum of the readings must be 0, and that is a test.

</details>

## In a paper

Tim Salimans and Diederik P. Kingma, "Weight Normalization: A Simple Reparameterization to Accelerate Training of Deep Neural Networks", Advances in Neural Information Processing Systems 29 (2016).

An artificial neuron does very little. It has a list of weights $$\mathbf w$$, it gets a list of inputs $$\mathbf x$$, and it works out

$$y = \phi(\mathbf w\cdot\mathbf x + b)$$

A dot product, plus a number b, and then a simple bent function φ. To *train* it means: move the weights in small steps so that the errors get smaller. In which direction? For each weight work out the derivative of the error L (the other weights are held still), and put these derivatives into a list. This list is called the *gradient*, $$\nabla_{\mathbf w} L$$. (Stage 13 is about it.) The step goes against it.

The idea of the paper fits in one line. Write the weights as a length times a direction:

$$\mathbf w = \frac{g}{\lvert\mathbf v\rvert}\,\mathbf v$$

Now train the number g and the list $$\mathbf v$$ instead of $$\mathbf w$$. At first sight nothing is gained. Every $$\mathbf w$$ can be written like this, and the neuron does the same as before. But the *steps* are different. The authors work out the gradient for $$\mathbf v$$ and find

$$\nabla_{\mathbf v}L = \frac{g}{\lvert\mathbf v\rvert}\,\bigl(\text{the rest of } \nabla_{\mathbf w}L\bigr)$$

"The rest" is what remains when you take out the projection onto $$\mathbf w$$. In the paper it is written with a matrix, $$M_{\mathbf w}\nabla_{\mathbf w}L$$. (With lesson 12.4 you will be able to read it.) In words:

> it scales the weight gradient by $$g/\lVert\mathbf v\rVert$$, and it projects the gradient away from the current weight vector.

"Projects away" is exactly the rest of Step 5. And then comes a sentence that you can prove yourself:

> Due to projecting away from w, the norm of v grows monotonically with the number of weight updates

{% include figure.html name="dp-weight" caption="Each step stands at right angles to v. So by Pythagoras v gets longer with every step, and the same step turns it by less and less." %}

**Work it.** (a) Let $$\mathbf v = (3, 4)$$ and g = 2, and let the gradient for $$\mathbf w$$ be (5, −2). Find $$\mathbf w$$. Split the gradient into its part along $$\mathbf v$$ and the rest. (b) Find $$\nabla_{\mathbf v}L$$. Take a step of 0.5 times this list, against it. How long is $$\mathbf v$$ now? By which angle has it turned? (c) Show that the length of $$\mathbf v$$ can *never* get smaller, whatever the gradient is. What happens with the step size $$g/\lvert\mathbf v\rvert$$ in the long run? (d) Suppose that the rest of the gradient always has the same length G, and let η be the learning rate, the factor in front of the step. Write N for $$\lvert\mathbf v\rvert^2$$ and K for ηgG. Show that a step makes N into $$N + \frac{K^2}{N}$$. Then show that after many steps N is about $$K\sqrt{2t}$$. By which angle does step number t turn the weights? Where is η?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\lvert\mathbf v\rvert = 5$$, so $$\mathbf w = \tfrac25(3, 4) = (1.2, 1.6)$$, and its length is 2 = g ✓. The unit vector is (0.6, 0.8). The shadow of the gradient on it is 3 − 1.6 = 1.4. (This is the derivative for g.) The part along is (0.84, 1.12), and the rest is (4.16, −3.12), with the length 5.2. Test: 1.96 + 27.04 = 29 = 25 + 4 ✓.

(b) $$\nabla_{\mathbf v}L = \tfrac25(4.16, -3.12) = (1.664, -1.248)$$. The step is (−0.832, 0.624), with the length 1.04. The new $$\mathbf v$$ is (2.168, 4.624), and its length is $$\sqrt{25 + 1.04^2} = 5.107$$. The step stands at right angles to $$\mathbf v$$, so the angle has the tangent 1.04/5 = 0.208, and that is 11.7°.

(c) The step s is orthogonal to $$\mathbf v$$. So the new squared length is $$\lvert\mathbf v\rvert^2 + \lvert\mathbf s\rvert^2$$, and this is never smaller. It stays the same only if the step is zero. So the factor $$g/\lvert\mathbf v\rvert$$ falls, as long as g does not grow. The brake pulls itself tighter.

(d) The step has the length $$\eta\cdot\frac{g}{\lvert\mathbf v\rvert}\cdot G = \frac{K}{\sqrt N}$$. Its square is $$\frac{K^2}N$$, and by Pythagoras it is added to N. Now square the new N: $$\left(N + \frac{K^2}N\right)^2 = N^2 + 2K^2 + \frac{K^4}{N^2}$$. So N² grows by $$2K^2$$ in each step, and by a little more that soon becomes unimportant. After t steps N² is about $$2K^2t$$. The turn in step t has the tangent $$\frac{K}{\sqrt N}\Big/\sqrt N = \frac KN$$, and that is about $$\frac{1}{\sqrt{2t}}$$. *The learning rate has cancelled.*

</details>

**What (d) says.** The authors write that networks with weight normalization "work well with a much wider range of learning rates than when using the normal parameterization". Part (d) gives you a reason that you can check with a pocket calculator. Start with length 1 and gG = 1. Then the weights turn in one step by

| learning rate | step 1 | step 100 | step 10,000 |
| --- | --- | --- | --- |
| 0.01 | 0.57° | 0.57° | 0.33° |
| 0.1 | 5.7° | 3.3° | 0.40° |
| 1 | 45° | 4.0° | 0.41° |
| 10 | 84° | 3.3° | 0.40° |

A rate that is a hundred times too large ruins the first steps, and then the length of $$\mathbf v$$ repairs it. But look at the first row. *A rate that is too small is not repaired.* At step 100 it still turns the weights only a sixth as much as the others. At step 10,000 the difference is nearly gone, but only because the others have become slower. The length can only grow. So it can make the steps smaller, and never larger. The paper says "too large" at this place, and it means it.

**Four things for a reader.** *First,* a formula that changes nothing in *what* can be calculated may change a lot in *how* you get there. Ask what the new way of writing does to a step. *Second,* find the right angle. As soon as somebody projects away, Pythagoras holds, and something grows. *Third,* check for which method a statement holds. The authors say themselves that it is strictly true only for plain steps against the gradient. Their own experiments use another method, and for that they find the same effect only roughly. *Fourth,* look at the table for what was *not* gained. On the pictures of CIFAR-10 the plain network ended with 8.43 per cent errors and the one with weight normalization with 8.46. It got there faster. On its own it did not get further. (Together with a second trick, which takes off averages during the training, the authors reach 7.31.)

## In code

Optional. Nothing later depends on it.

The program builds the real patterns of the navigation satellites. Two chains of ten bits produce them, each 1,023 steps long, and then they repeat. Four satellites send at the same time, each with its own delay and its own "yes" or "no". On top of it comes noise that is four times as loud as each of them. The program knows none of this. It takes the dot product with every pattern under every shift, 10,230 dot products in all, and reports only those that stand out.

```python
"""Four satellites at once: find them with dot products."""
import random
from operator import mul

TAPS = {1: (2, 6), 2: (3, 7), 3: (4, 8), 4: (5, 9), 5: (1, 9),
        6: (2, 10), 7: (1, 8), 8: (2, 9), 9: (3, 10), 10: (2, 3)}


def dot(a, b):
    return sum(map(mul, a, b))


def pattern(number):
    """The 1,023 signs of one satellite, from two chains of ten bits."""
    p, q = TAPS[number]
    g, h = [1] * 10, [1] * 10
    out = []
    for _ in range(1023):
        out.append(1 - 2 * (g[9] ^ h[p - 1] ^ h[q - 1]))
        g = [g[2] ^ g[9]] + g[:9]
        h = [h[1] ^ h[2] ^ h[5] ^ h[7] ^ h[8] ^ h[9]] + h[:9]
    return out


def delayed(a, k):
    """The pattern when it arrives k steps late (it repeats for ever)."""
    return a[-k:] + a[:-k] if k else a


def search(heard, limit):
    """All (satellite, delay, dot product) that stand out."""
    twice = heard + heard
    for number in TAPS:
        a = pattern(number)
        for k in range(1023):
            s = dot(twice[k:k + 1023], a)
            if abs(s) > limit:
                yield number, k, s


if __name__ == "__main__":
    rng = random.Random(7)
    truth = {2: (311, 1), 5: (870, -1), 6: (42, -1), 9: (603, 1)}
    heard = [rng.gauss(0, 4) for _ in range(1023)]
    for number, (k, sign) in truth.items():
        a = delayed(pattern(number), k)
        heard = [h + sign * x for h, x in zip(heard, a)]
    print("the first numbers heard:", *(f"{h:.1f}" for h in heard[:6]))
    print("satellite  delay  dot product  says")
    for number, k, s in search(heard, 600):
        word = "yes" if s > 0 else "no"
        print(f"{number:9d} {k:6d} {s:12.0f}  {word}")
```

```text
the first numbers heard: -1.0 2.0 -0.9 -3.3 -1.7 1.1
satellite  delay  dot product  says
        2    311         1022  yes
        5    870         -934  no
        6     42        -1029  no
        9    603         1159  yes
```

All four are found, with the right delay and the right sign. A dot product of the pattern with itself would be 1,023. The noise adds something like 4 · 32 = 128 to it, up or down. That is why the third column is not exact. The limit of 600 lies far above that noise and far below 1,023.

The delays are what a receiver is really after. One step lasts about a millionth of a second, and in this time a radio signal runs 293 metres. The delay tells how far away the satellite is. With four such distances the phone knows where it is and what time it is.

**Your turn.** Find out how orthogonal the patterns are. Take two of them, and count how often each value of the dot product occurs among all 1,023 shifts. Then do the same with two lists of random signs, and compare the largest values.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
from collections import Counter


def values(a, b):
    """How often does each dot product occur among all shifts of b?"""
    twice = b + b
    return Counter(dot(a, twice[k:k + 1023]) for k in range(1023))


rng = random.Random(3)
u, v = ([rng.choice((1, -1)) for _ in range(1023)] for _ in range(2))
for name, a, b in (("built", pattern(1), pattern(2)), ("random", u, v)):
    c = values(a, b)
    size = (sum(n * s * s for s, n in c.items()) / 1023) ** 0.5
    print(f"{name}: {len(c)} different values, typical size {size:.0f},")
    print(f"  largest {max(map(abs, c))}, most common {c.most_common(3)}")
```

```text
built: 3 different values, typical size 33,
  largest 65, most common [(-1, 751), (63, 144), (-65, 128)]
random: 48 different values, typical size 32,
  largest 111, most common [(-11, 62), (1, 56), (17, 54)]
```

The built patterns take only three values. The random lists have the same typical size, about 32, but among 1,023 shifts there are some with bad luck. The construction does not beat chance on average. It beats the *worst case*. And the worst case is what a receiver must fear: a strong satellite that looks like a faint one.

</details>
