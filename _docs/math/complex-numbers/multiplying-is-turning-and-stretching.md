---
title: "Multiplying Is Turning and Stretching"
description: "Two fingers on a phone enlarge a photo and turn it at the same time, and the phone stores the whole movement in one number, 1.2 + 0.5i. This lesson shows how one number can do both. You see that i is a quarter turn, build every other multiplication from it, and get the rule that sizes multiply and angles add. Then you divide, turn around any point you like, and find the one spot of the photo that does not move. The examples find a car from a drone, a buried stone from a deed whose well is gone, and the place where a heavy wardrobe ends when it is walked across a room."
level: Intermediate
time: 150 min
math: true
prereqs:
  - /math/complex-numbers/the-complex-plane/
  - /math/trigonometry/angle-sums/
next:
  - /math/complex-numbers/eulers-formula/
---

## The problem

You look at a photo on a phone. Two fingers touch the screen, move apart and turn a little, and the photo follows them. It becomes larger, it turns, and whatever was under each finger stays under that finger.

The phone knows only four points: where the two fingers were at the start, and where they are at the end. In millimetres from the lower left corner of the screen:

| finger | start | end |
| --- | --- | --- |
| thumb | 20 + 30i | 13 + 27i |
| index finger | 50 + 40i | 44 + 54i |

By what factor has the photo grown, and by what angle has it turned?

The first idea is to look at the distances to the right and upwards. At the start the index finger was 30 mm to the right of the thumb and 10 mm above it. At the end it is 31 mm to the right and 27 mm above. So the width has grown by a factor of $$\tfrac{31}{30} = 1.03$$, and the height by a factor of $$\tfrac{27}{10} = 2.7$$. That would be a photo with faces stretched to almost three times their height. The real photo is not stretched at all. The parts mix the growing with the turning, and they say nothing clear about either.

{% include figure.html name="mul-pinch" caption="The photo before and after the movement of the fingers. The arrow from the thumb to the index finger has become longer, and it has turned. The photo has done the same." %}

In lesson 7.2 two marks were enough to fix a rule $$w = mz + c$$. Do the same here. When two points are subtracted, the shift c cancels, so the arrow between the fingers is simply multiplied by m:

$$m = \frac{(44 + 54i) - (13 + 27i)}{(50 + 40i) - (20 + 30i)} = \frac{31 + 27i}{30 + 10i}$$

With the conjugate of the denominator, and $$30^2 + 10^2 = 1000$$:

$$\begin{aligned} m &= \frac{(31 + 27i)(30 - 10i)}{1000} \\[4pt] &= \frac{1200 + 500i}{1000} \\[4pt] &= 1.2 + 0.5i \end{aligned}$$

That is all the phone needs. Every point of the photo is multiplied by $$1.2 + 0.5i$$ and shifted, and the photo is in its new place. But nobody would read "larger by this factor, turned by that angle" from the number $$1.2 + 0.5i$$.

**How can one number contain an enlargement and a turn, and how do you read the two from it?**

## Building the idea

### Step 1: The number i is a quarter turn

Lesson 7.3 ended with a small task: draw $$3 + i$$, and draw $$i\,(3 + i) = -1 + 3i$$. Here is the picture, with two more multiplications by i.

{% include figure.html name="mul-quarter" caption="Multiply by i again and again. Each time the arrow turns by a quarter of a full turn, counter-clockwise. After four times it is back." %}

The arrow keeps its length and turns by 90° counter-clockwise. This happens to every number, because

$$i\,(a + bi) = -b + ai$$

The new arrow goes b to the left and a up. It has the same two sides as the old one, so its length is the same. And the two arrows make a right angle: their dot product is $$a \cdot (-b) + b \cdot a = 0$$.

Now read the most famous line about i once more: $$i^2 = -1$$. Multiplying twice by i is two quarter turns, and that is half a turn. Half a turn sends every arrow to its opposite, and that is what multiplying by −1 does. In lesson 7.1 it was a mystery that a square can be negative. In the plane it is as plain as turning round in two steps.

The other powers follow. Three quarter turns to the left are one quarter turn to the right, so $$i^3 = -i$$ turns clockwise. Dividing by i undoes one quarter turn, and so it is the same as multiplying by $$-i$$. That was a short cut in lesson 7.2, and now you can see it.

### Step 2: Every multiplication is built from i

Take the number of the phone, $$m = 1.2 + 0.5i$$, and multiply an arrow z by it:

$$m\,z = 1.2\,z + 0.5\,(i\,z)$$

Read this as directions for a walk. First go 1.2 times along the arrow z. Then turn a quarter to the left, and go 0.5 times the length of z.

{% include figure.html name="mul-triangle" caption="Left: the number 1.2 + 0.5i itself, as a walk of 1.2 to the right and 0.5 up. Right: the same walk along the arrow z. The two triangles have the same shape. The right one is larger by the length of z and turned by the direction of z." %}

Compare the two triangles in the figure. The left one belongs to the number m: 1.2 to the right, then 0.5 up. The right one belongs to $$m\,z$$. Its sides are 1.2 and 0.5 times the length of z, and they make a right angle as well. So the triangles are similar, and you can read two things:

- **The angle** between z and $$m\,z$$ is the same as the angle between the real axis and m. That is $$\arg m$$.
- **The length** of $$m\,z$$ is the length of m, enlarged by the length of z. That is $$\lvert m \rvert \cdot \lvert z \rvert$$.

Negative parts change nothing in this. A factor −0.6 in front of z means to walk backwards along the arrow, and −0.5 in front of $$i\,z$$ means to turn right instead of left. For the number m itself the walk goes left or down in the same cases, so the two pictures still have the same shape.

Neither of the two depends on where z points. So every arrow in the plane turns by the same angle and grows by the same factor. That is why the photo is not stretched out of shape.

Now the phone's number can be read:

$$\begin{aligned} \lvert 1.2 + 0.5i \rvert &= \sqrt{1.44 + 0.25} = 1.3 \\[4pt] \arg(1.2 + 0.5i) &= \arctan\tfrac{0.5}{1.2} = 22.62° \end{aligned}$$

**The photo has grown by a factor of 1.3 and turned by 22.62° counter-clockwise.** You can check the factor with the fingers. They were $$\sqrt{30^2 + 10^2} = 31.62$$ mm apart, and now they are $$\sqrt{31^2 + 27^2} = 41.11$$ mm apart. The quotient is 1.300.

### Step 3: Sizes multiply, angles add

Turn the last step into a rule. If z has the argument α, and m turns it by β, then the product has the argument α + β.

$$\begin{aligned} &\lvert z\,w \rvert = \lvert z \rvert \cdot \lvert w \rvert \\[4pt] &\text{and}\quad \arg(z\,w) = \arg z + \arg w \end{aligned}$$

{% include figure.html name="mul-product" caption="Two numbers and their product. The angle of the product is the sum of the two angles, and its length is the product of the two lengths." %}

The two parts of a complex number are the wrong tools for this rule. The right ones are the modulus and the argument. A number that is written with these two is in **polar form**:

$$z = r\,(\cos\theta + i\sin\theta)$$

Here r is the modulus and θ is the argument. The formula is the way back from lesson 7.3, $$a = r\cos\theta$$ and $$b = r\sin\theta$$, written in one line. Engineers shorten it to $$r\,\angle\,\theta$$, read "r at the angle θ". We use this short form as well:

$$\begin{aligned} 1.2 + 0.5i &= 1.3\,(\cos 22.62° + i\sin 22.62°) \\[4pt] &= 1.3\,\angle\,22.62° \end{aligned}$$

In this form a product takes no work at all:

$$(2\,\angle\,40°) \cdot (3\,\angle\,25°) = 6\,\angle\,65°$$

If the sum of the angles leaves the range between −180° and 180°, bring it back by a full turn: $$(2\,\angle\,150°)(3\,\angle\,100°) = 6\,\angle\,250° = 6\,\angle\,{-110°}$$. So the rule for the arguments holds up to full turns.

**What a negative factor does.** The number −3 has the modulus 3 and the argument 180°. Multiplying by it makes an arrow three times as long and turns it round. "Minus times minus is plus" is now a sentence about turning: two half turns are a full turn.

### Step 4: Dividing turns back

Division undoes multiplication. So the sizes are divided and the angles are subtracted:

$$\frac{r\,\angle\,\alpha}{s\,\angle\,\beta} = \frac{r}{s}\,\angle\,(\alpha - \beta)$$

This says what a quotient means. **The number $$\tfrac{w}{z}$$ tells how to get from the arrow z to the arrow w: by which factor to stretch, and by which angle to turn.** The phone asked exactly this question for the arrow between the fingers.

{% include figure.html name="mul-quotient" caption="The quotient w/z answers the question: what does it take to get from the arrow z to the arrow w?" %}

The **reciprocal** is the special case that starts from 1. The number $$\tfrac{1}{m}$$ has the modulus $$\tfrac{1}{1.3} = 0.769$$ and the argument −22.62°. It puts the photo back.

The **conjugate** has the same modulus and the opposite argument, because it is the mirror image. That explains two results that lessons 7.2 and 7.3 could only calculate.

- In $$z\,\bar{z}$$ the angles are θ and −θ, and their sum is zero. So the product lies on the positive real axis, and its size is $$\lvert z \rvert^2$$. This is why the conjugate makes a denominator real.
- In $$z_1\,\bar{z}_0$$ the angle is $$\arg z_1 - \arg z_0$$, the angle from the first arrow to the second. This is the number that found the temperature in the scanner, and it needs no division.

### Step 5: Pure turns

A number with the modulus 1 turns and does not stretch. All of them lie on the circle of radius 1, and each has the form

$$u = \cos\beta + i\sin\beta$$

To turn a point by β, multiply it by u. Some turns are worth knowing by heart:

| turn | number |
| --- | --- |
| 90° | i |
| 180° | −1 |
| −90° | −i |
| 60° | ½ + (√3/2)i = 0.5 + 0.866i |
| 45° | (1 + i)/√2 = 0.707 + 0.707i |

You have turned points before. The photo editor of [lesson 6.8](/math/trigonometry/angle-sums/) turned a pixel (x, y) by an angle β, and it needed a rule with four products. Multiply out, and the rule is there:

$$\begin{aligned} (x + yi)(\cos\beta + i\sin\beta) &= (x\cos\beta - y\sin\beta) \\[4pt] &\quad + (x\sin\beta + y\cos\beta)\,i \end{aligned}$$

So the turning rule is one multiplication by a number of size 1. And the two formulas for $$\cos(\alpha + \beta)$$ and $$\sin(\alpha + \beta)$$ are what you get when two such numbers are multiplied. If you ever forget them, multiply $$(\cos\alpha + i\sin\alpha)(\cos\beta + i\sin\beta)$$ and separate the parts.

### Step 6: Turning around another point

A multiplication turns everything around 0. Often that is the wrong point. A door turns around its hinge, and a photo around the middle of your hand. To turn around a point c, take three moves:

1. **Measure from c:** the arrow from c to z is $$z - c$$.
2. **Multiply** this arrow by m.
3. **Put it back at c:** add c.

$$w = c + m\,(z - c)$$

{% include figure.html name="mul-about" caption="Turning the point 5 + 2i by 90° around c = 3 + i. The arrow from c turns, and c stays where it is. Multiplying the point itself by i would turn it around 0 and lead somewhere else." %}

Turn the point $$5 + 2i$$ by 90° around $$c = 3 + i$$. The arrow from c is $$2 + i$$, turned it is $$i\,(2 + i) = -1 + 2i$$, and put back at c it leads to $$2 + 3i$$.

**The point that stays.** Multiply out, and the rule becomes $$w = m\,z + (1 - m)\,c$$. It has the form $$mz + d$$ with the shift $$d = (1 - m)\,c$$. Now read this backwards. Take any rule $$w = m\,z + d$$ with $$m \ne 1$$. Then the point

$$c = \frac{d}{1 - m}$$

does not move, and the whole rule is a turn and a stretch around this one point. For the phone, the shift was $$d = w - m\,z$$ with the thumb's two places:

$$\begin{aligned} d &= (13 + 27i) - (1.2 + 0.5i)(20 + 30i) \\[4pt] &= (13 + 27i) - (9 + 46i) = 4 - 19i \\[4pt] c &= \frac{4 - 19i}{-0.2 - 0.5i} = \frac{(4 - 19i)(-0.2 + 0.5i)}{0.29} \\[4pt] &= \frac{8.7 + 5.8i}{0.29} = 30 + 20i \end{aligned}$$

Although both fingers moved, the spot at $$30 + 20i$$ on the screen did not. The photo has turned and grown around this spot. You can try it on a phone. Move two fingers slowly, look for the spot of the photo that does not wander, and hold a pencil above it without touching the screen.

### Step 7: Which form for which job

A complex number has two addresses, and each is good for something else.

| job | form | what happens |
| --- | --- | --- |
| add, subtract, shift | a + bi | the parts are added |
| multiply, divide, turn, enlarge | r ∠ θ | sizes multiply, angles add |

Do not try to add in polar form. $$3\,\angle\,20° + 4\,\angle\,50°$$ is not $$7\,\angle\,70°$$. The sum of two arrows depends on both parts, so change the form first, add, and change back. For products both forms work, and for a single product of two short numbers the box is often faster. The polar form wins when there are many factors, and it always wins when the question is about a direction.

## Where the formula comes from

The two triangles of Step 2 already prove the rule. Here is a second proof, by calculation, because papers usually give this one.

**Product.** Take $$z = r\,(\cos\alpha + i\sin\alpha)$$ and $$w = s\,(\cos\beta + i\sin\beta)$$. The sizes r and s are real and can be moved to the front. Multiply the two brackets, and collect the real terms and the terms with i:

$$\begin{aligned} z\,w = r\,s\,\big[&(\cos\alpha\cos\beta - \sin\alpha\sin\beta) \\[4pt] {}+{} &i\,(\sin\alpha\cos\beta + \cos\alpha\sin\beta)\big] \end{aligned}$$

The two brackets are the formulas for the sum of two angles from lesson 6.8. So

$$z\,w = r\,s\,\big[\cos(\alpha + \beta) + i\sin(\alpha + \beta)\big]$$

This is a number in polar form, with the size $$r\,s$$ and the angle α + β.

**Quotient.** The quotient $$\tfrac{z}{w}$$ is the number q with $$q\,w = z$$. Try $$q = \tfrac{r}{s}\,\angle\,(\alpha - \beta)$$. By the rule for products, $$q\,w$$ has the size $$\tfrac{r}{s} \cdot s = r$$ and the angle $$(\alpha - \beta) + \beta = \alpha$$. That is z, so the guess is right.

**The picture in symbols.** Step 2 in letters is $$(a + bi)\,z = a\,z + b\,(i\,z)$$. The arrows z and $$i\,z$$ have the same length and make a right angle, so they are a pair of axes that belongs to z. In these axes the product has the coordinates a and b, the same as m has in the usual axes. Everything else follows from that.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Everything on this page comes from one picture. The number i turns an arrow by a quarter turn. So $$a + bi$$ says: go a times along the arrow, turn left, go b times its length. Draw that walk for the arrow 1, and you see the number itself. Draw it for the arrow z, and you see the product.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Where is the car?

A rescue team flies two drones. Positions are in metres from the base, with east to the right and north up, as complex numbers. A drone does not know east and north when it looks through its camera. It reports "so many metres ahead, so many metres to the left".

- Drone 1 is at $$320 + 150i$$ and flies in the direction 126.87°, measured counter-clockwise from east. It sees a car 40 m ahead and 25 m to the left.
- Drone 2 is at $$300 + 100i$$ and flies in the direction 36.87°.

Where is the car? And where will drone 2 see it?

**Asked.** The position of the car on the map, and its place in the view of drone 2.

**Plan.** In the view of a drone, "ahead" is the real axis and "left" is the imaginary axis. So the car is at $$z = 40 + 25i$$ for drone 1. On the map, "ahead" points in the direction of flight. A multiplication by the pure turn u with this direction changes the view into the map. After that, add the position of the drone. For drone 2 go the other way: subtract its position, and divide by its turn.

**Work.** The two turns have friendly parts, because 126.87° and 36.87° belong to the 3-4-5 triangle:

$$\begin{aligned} u_1 &= \cos 126.87° + i\sin 126.87° = -0.6 + 0.8i \\[4pt] u_2 &= \cos 36.87° + i\sin 36.87° = 0.8 + 0.6i \end{aligned}$$

From drone 1 to the map:

$$\begin{aligned} u_1 z &= (-0.6 + 0.8i)(40 + 25i) = -44 + 17i \\[4pt] \text{car} &= (320 + 150i) + (-44 + 17i) = 276 + 167i \end{aligned}$$

{% include figure.html name="mul-drones" caption="The map with both drones and the car. Each drone has its own axes, ahead and left. The same car has a different number in each view." %}

From the map to drone 2:

$$\frac{(276 + 167i) - (300 + 100i)}{0.8 + 0.6i} = \frac{-24 + 67i}{0.8 + 0.6i}$$

The denominator has the size 1, so dividing by it is multiplying by its conjugate:

$$(-24 + 67i)(0.8 - 0.6i) = 21 + 68i$$

**Close.** The car is 276 m east and 167 m north of the base. Drone 2 will see it 21 m ahead and 68 m to the left.

Check the distances, which no turn can change. From drone 1 the car is $$\sqrt{40^2 + 25^2} = 47.2$$ m away, and $$\sqrt{44^2 + 17^2} = 47.2$$ m as well. From drone 2 it is $$\sqrt{24^2 + 67^2} = 71.2$$ m, and $$\sqrt{21^2 + 68^2} = 71.2$$ m.

Every robot, ship and aircraft does this calculation all the time. Multiply to get from your own view to the map, divide to get back.

### Example 2: The stone and the missing well

An old deed describes where the boundary stone of a property lies buried.

> From the well walk to the oak. There turn right by a quarter turn, walk the same distance again, and set a peg. Go back to the well and walk to the birch. There turn left by a quarter turn, walk the same distance again, and set a second peg. The stone lies halfway between the two pegs.

The oak and the birch are still there. On the map they stand at $$8 + 3i$$ and $$20 + 9i$$, in metres. The well was filled in a hundred years ago, and nobody knows where it was. Can the stone be found?

**Asked.** The place of the stone, although the starting point is unknown.

**Plan.** Give the well a letter, w. Follow the deed with arrows. A quarter turn to the left is a factor i, and a quarter turn to the right is a factor $$-i$$. Then see how much of the answer depends on w.

**Work.** Your move: call the oak a and the birch b. Write down the place of the first peg. Then open.

<details class="check" markdown="1">
<summary>The two pegs</summary>

The arrow from the well to the oak is $$a - w$$. After the turn to the right it is $$-i\,(a - w)$$, and the walk starts at the oak:

$$P = a - i\,(a - w)$$

At the birch the turn goes to the left:

$$Q = b + i\,(b - w)$$

</details>

Your move: take the midpoint of the two pegs, and collect the terms with w. Then open.

<details class="check" markdown="1">
<summary>The stone</summary>

$$\begin{aligned} \frac{P + Q}{2} &= \frac{a + b - i\,(a - w) + i\,(b - w)}{2} \\[4pt] &= \frac{a + b + i\,(b - a) + i\,w - i\,w}{2} \\[4pt] &= \frac{a + b}{2} + i\,\frac{b - a}{2} \end{aligned}$$

The well has disappeared from the answer.

</details>

{% include figure.html name="mul-well" caption="The walk of the deed for two different places of the well. The pegs change, and the point halfway between them does not." %}

With $$a = 8 + 3i$$ and $$b = 20 + 9i$$:

$$\begin{aligned} \frac{28 + 12i}{2} + i\,\frac{12 + 6i}{2} &= (14 + 6i) \\[4pt] &\quad {} + (-3 + 6i) \\[4pt] &= 11 + 12i \end{aligned}$$

**Close.** The stone lies at $$11 + 12i$$, 11 m east and 12 m north of the origin of the map. Wherever the well was, the deed leads to this point.

Test it with a well of your choice. For $$w = 0$$ the pegs are $$P = (8 + 3i) - i\,(8 + 3i) = 11 - 5i$$ and $$Q = (20 + 9i) + i\,(20 + 9i) = 11 + 29i$$. Halfway between them is $$11 + 12i$$.

The formula also gives a much shorter deed. Stand halfway between the oak and the birch, look towards the birch, turn left, and walk half the distance between the trees. George Gamow told this puzzle as a hunt for a pirate's treasure in his book "One Two Three... Infinity" of 1947. The lesson in it is larger than the puzzle: an unknown quantity is not a reason to stop. Give it a letter, calculate, and see whether it survives.

### Example 3: Off the usual path. Walking a wardrobe

A wardrobe is 1.20 m wide and too heavy to lift. But one person can tilt it a little and turn it around one of its front feet. So you walk it. Look at it from above, on a plan with the wall at the bottom and the room at the top. "Left" and "right" mean left and right on this plan. (If you stand in the room and face the wardrobe, they are the other way round.) Turn it by 30° counter-clockwise around the left foot. Then turn it by 30° clockwise around the right foot. Now it stands parallel to the wall again. Where is it?

**Asked.** The movement of the wardrobe after the two turns.

**Plan.** Put the left foot A at 0 and the right foot B at 1.2 at the start, in metres, with the room in front of the wardrobe upwards. A turn by 30° is the number $$u = \cos 30° + i\sin 30° = 0.8660 + 0.5i$$. A turn back by 30° is its conjugate $$\bar{u}$$. The total is the product.

**Work.** The product of the two turns is $$\bar{u}\,u = \lvert u \rvert^2 = 1$$.

<details class="check" markdown="1">
<summary>The wrong turn, and the way out</summary>

**The wrong turn.** Multiplying by 1 changes nothing, so the wardrobe is back where it started, and the work was for nothing. Everybody who has moved a wardrobe knows that this is false.

**How to notice.** Follow a single point. The left foot was at 0 at the start. During the first turn it stays there. The right foot goes to $$1.2\,u = 1.039 + 0.6i$$. During the second turn the right foot stays, so at the end it is still at $$1.039 + 0.6i$$. It started at 1.2. So the wardrobe has moved.

**What went wrong.** The factors multiply to 1, and this is right: the wardrobe faces the same way as before. But the turns were made around different points, and a turn around c also has a shift, $$(1 - u)\,c$$. The shifts do not cancel.

**The way out.** Write both turns as in Step 6. The first is $$z \to u\,z$$, because A is at 0. The second one turns around the new place of the right foot, $$b = 1.2\,u$$:

$$\begin{aligned} z \;\to\; b + \bar{u}\,(u\,z - b) &= z + b\,(1 - \bar{u}) \\[4pt] &= z + 1.2\,u\,(1 - \bar{u}) \\[4pt] &= z + 1.2\,(u - 1) \end{aligned}$$

In the last step $$u\,\bar{u} = 1$$ was used. So every point is shifted by the same number:

$$\begin{aligned} 1.2\,(u - 1) &= 1.2\,(-0.1340 + 0.5i) \\[4pt] &= -0.161 + 0.600i \end{aligned}$$

{% include figure.html name="mul-wardrobe" caption="The wardrobe seen from above. After two turns in opposite directions around different feet it faces the same way and stands 60 cm further into the room, and 16 cm to the left." %}

</details>

**Close.** The wardrobe has moved 0.60 m forward and, on the plan, 0.16 m to the left. The right foot confirms it: $$1.2 + (-0.161 + 0.600i) = 1.039 + 0.600i$$.

To cancel the shift to the side, start the next pair of turns with the right foot. The mirrored movement gives $$+0.161 + 0.600i$$. So four turns move the wardrobe 1.20 m straight ahead, and it has never been lifted.

The general rule is worth keeping. Two turns by α and β, around any two points, are together one turn by α + β around a third point. Only if α + β is zero, or a full turn, there is no such point, and the result is a shift.

## What people get wrong

**The angles are multiplied, or the sizes are added.** $$(2\,\angle\,40°)(3\,\angle\,25°)$$ is $$6\,\angle\,65°$$. *How to notice:* test your rule with $$i \cdot i$$. Both have the angle 90° and the size 1, and the result must be −1, with the angle 180° and the size 1.

**Polar forms are added.** $$3\,\angle\,20° + 4\,\angle\,50°$$ is not $$7\,\angle\,70°$$. *How to notice:* a sum of two arrows lies between them, so its angle must be between 20° and 50°.

**A minus sign hides in the polar form.** $$-2\,(\cos 30° + i\sin 30°)$$ does not have the modulus −2. A modulus is never negative. The minus is half a turn, so the number is $$2\,\angle\,{-150°}$$. In the same way $$\cos 40° - i\sin 40°$$ has the argument −40°, and not 40°. *How to notice:* the form must be a positive number times (cos plus i sin) of the same angle. Anything else has to be rewritten first.

**The turn goes around the wrong point.** Multiplying by u turns around 0, and 0 is wherever the map has its corner. *How to notice:* ask which point should stay where it is, and insert it. If it moves, subtract that point first and add it again at the end.

**Turns that cancel are taken for no movement.** *How to notice:* follow one point all the way, as with the wardrobe.

**Left and right are exchanged.** With north up and east to the right, i turns to the left. On most screens the pixels are counted downwards, and there the same multiplication turns to the right as you see it. *How to notice:* send the number 1 through your rule, and look where the result appears.

**The angle leaves the range.** The sum of two arguments can be 250°, and a program will report −110°. Both are right. *How to notice:* if two results differ by exactly 360°, nothing is wrong.

## Your turn

Thirteen problems. Work each one on paper before you open its solution. A sketch with two arrows helps in nearly all of them.

### Warm-up

**1.** Write each number in polar form $$r\,\angle\,\theta$$, with a positive r and an angle between −180° and 180°.

- (a) $$2 + 2i$$
- (b) $$-3i$$
- (c) −5
- (d) $$-1 + \sqrt{3}\,i$$
- (e) $$-2\,(\cos 30° + i\sin 30°)$$
- (f) $$3\,(\cos 40° - i\sin 40°)$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\sqrt{8} = 2.828$$, and both parts are equal and positive: 45°.

(b) Straight down: $$3\,\angle\,{-90°}$$.

(c) To the left: $$5\,\angle\,180°$$.

(d) $$\sqrt{1 + 3} = 2$$. Left and above, with the acute angle $$\arctan\sqrt{3} = 60°$$, so the argument is $$180° - 60° = 120°$$.

(e) The minus sign is half a turn. $$30° - 180° = -150°$$, so the number is $$2\,\angle\,{-150°}$$.

(f) $$\cos 40° = \cos(-40°)$$ and $$-\sin 40° = \sin(-40°)$$, so the number is $$3\,\angle\,{-40°}$$.

**Check.** For (e) calculate the parts: $$-2\cos 30° = -1.732$$ and $$-2\sin 30° = -1$$. The point lies left and below, as −150° says.

**Answer:** (a) $$2.828\,\angle\,45°$$. (b) $$3\,\angle\,{-90°}$$. (c) $$5\,\angle\,180°$$. (d) $$2\,\angle\,120°$$. (e) $$2\,\angle\,{-150°}$$. (f) $$3\,\angle\,{-40°}$$.

</details>

**2.** Calculate in polar form. Give (a), (b) and (c) in the form $$a + bi$$ as well.

- (a) $$(4\,\angle\,50°)(3\,\angle\,{-20°})$$
- (b) $$\dfrac{10\,\angle\,80°}{5\,\angle\,{-55°}}$$
- (c) $$(2\,\angle\,150°)(3\,\angle\,100°)$$
- (d) $$(1\,\angle\,15°)$$ multiplied by itself until there are six factors
- (e) the conjugate of $$5\,\angle\,70°$$
- (f) the reciprocal of $$4\,\angle\,{-120°}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$12\,\angle\,30°$$, which is $$12 \cdot 0.8660 + 12 \cdot 0.5\,i = 10.392 + 6i$$.

(b) $$2\,\angle\,(80° + 55°) = 2\,\angle\,135°$$, which is $$-1.414 + 1.414i$$.

(c) $$6\,\angle\,250° = 6\,\angle\,{-110°}$$, which is $$-2.052 - 5.638i$$.

(d) $$6 \cdot 15° = 90°$$ and the size stays 1. The result is i.

(e) The mirror image: $$5\,\angle\,{-70°}$$.

(f) $$\tfrac{1}{4}\,\angle\,120° = 0.25\,\angle\,120°$$.

**Check.** For (c) both parts are negative, and an angle of −110° lies in the third quarter. The size is $$\sqrt{2.052^2 + 5.638^2} = 6.000$$.

**Answer:** (a) $$12\,\angle\,30° = 10.392 + 6i$$. (b) $$2\,\angle\,135° = -1.414 + 1.414i$$. (c) $$6\,\angle\,{-110°} = -2.052 - 5.638i$$. (d) i. (e) $$5\,\angle\,{-70°}$$. (f) $$0.25\,\angle\,120°$$.

</details>

**3.** Which number m does each job when you multiply by it?

- (a) Turn by 90° clockwise and double the length.
- (b) Turn by 180° and shrink to a third.
- (c) Turn by 45° counter-clockwise and keep the length.
- (d) Turn by 60° clockwise and enlarge by 10%.
- (e) Take the arrow $$4 + 3i$$ to the arrow $$-2 + 11i$$. By what angle and what factor?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$2\,\angle\,{-90°} = -2i$$.

(b) $$\tfrac{1}{3}\,\angle\,180° = -\tfrac{1}{3}$$.

(c) $$1\,\angle\,45° = 0.7071 + 0.7071i$$.

(d) $$1.1\,\angle\,{-60°} = 1.1\,(0.5 - 0.8660i) = 0.55 - 0.953i$$.

(e) A quotient says how to get from one arrow to another:

$$\begin{aligned} m &= \frac{-2 + 11i}{4 + 3i} = \frac{(-2 + 11i)(4 - 3i)}{25} \\[4pt] &= \frac{25 + 50i}{25} = 1 + 2i \end{aligned}$$

Its modulus is $$\sqrt{5} = 2.236$$, and its argument is $$\arctan 2 = 63.43°$$.

**Check.** For (e) use the lengths: $$\lvert -2 + 11i \rvert = \sqrt{125} = 11.18$$ and $$\lvert 4 + 3i \rvert = 5$$, with the quotient 2.236.

**Answer:** (a) $$-2i$$. (b) $$-\tfrac{1}{3}$$. (c) $$0.7071 + 0.7071i$$. (d) $$0.55 - 0.953i$$. (e) $$1 + 2i$$: turn by 63.43° and stretch by 2.236.

</details>

**4.** Two neighbouring corners of a figure are $$A = 1 + i$$ and $$B = 4 + 2i$$. Find the missing corners.

- (a) A square A, B, C, D that lies to the left when you walk from A to B.
- (b) The square on the other side.
- (c) A triangle with three equal sides. There are two possible third corners.

<details class="check" markdown="1">
<summary>Solution</summary>

The arrow from A to B is $$B - A = 3 + i$$.

(a) Turn it to the left: $$i\,(3 + i) = -1 + 3i$$. This is the side from A to D, and also the side from B to C. So $$D = A + (-1 + 3i) = 4i$$ and $$C = B + (-1 + 3i) = 3 + 5i$$.

(b) Turn it to the right: $$-i\,(3 + i) = 1 - 3i$$. So the corners are $$A + (1 - 3i) = 2 - 2i$$ and $$B + (1 - 3i) = 5 - i$$.

(c) In a triangle with equal sides every angle is 60°. Turn the arrow by 60° and by −60° around A:

$$\begin{aligned} (3 + i)(0.5 + 0.8660i) &= 0.634 + 3.098i \\[4pt] (3 + i)(0.5 - 0.8660i) &= 2.366 - 2.098i \end{aligned}$$

Add A, and the corners are $$1.634 + 4.098i$$ and $$3.366 - 1.098i$$.

**Check.** The side from B to the first corner of (c) must have the length $$\lvert 3 + i \rvert = 3.162$$: $$\lvert (1.634 - 4) + (4.098 - 2)\,i \rvert = \sqrt{2.366^2 + 2.098^2} = 3.162$$.

**Answer:** (a) $$C = 3 + 5i$$, $$D = 4i$$. (b) $$2 - 2i$$ and $$5 - i$$. (c) $$1.634 + 4.098i$$ or $$3.366 - 1.098i$$.

</details>

**5.** Multiply in two ways and compare. That gives exact values without any formula for angles.

- (a) Multiply $$(\sqrt{3} + i)(1 + i)$$ by parts and in polar form. What is $$\cos 75°$$ exactly?
- (b) Multiply $$(2 + i)(3 + i)$$. What does the result say about $$\arctan\tfrac{1}{2} + \arctan\tfrac{1}{3}$$?
- (c) Find $$\arctan\tfrac{1}{4} + \arctan\tfrac{3}{5}$$ in the same way.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) By parts: $$(\sqrt{3} - 1) + (\sqrt{3} + 1)\,i$$. In polar form: $$(2\,\angle\,30°)(\sqrt{2}\,\angle\,45°) = 2\sqrt{2}\,\angle\,75°$$. The real parts must agree, so $$2\sqrt{2}\cos 75° = \sqrt{3} - 1$$, and

$$\cos 75° = \frac{\sqrt{3} - 1}{2\sqrt{2}} = 0.2588$$

(b) $$(2 + i)(3 + i) = 6 - 1 + (2 + 3)\,i = 5 + 5i$$, with the argument 45°. The two factors have the arguments $$\arctan\tfrac{1}{2}$$ and $$\arctan\tfrac{1}{3}$$. Both are between 0° and 90°, so no full turn can hide in their sum. It is exactly 45°.

(c) $$(4 + i)(5 + 3i) = 20 - 3 + (12 + 5)\,i = 17 + 17i$$. Again the sum is exactly 45°.

**Check.** With a calculator, $$26.565° + 18.435° = 45.000°$$ and $$14.036° + 30.964° = 45.000°$$.

**Answer:** (a) $$\tfrac{\sqrt{3} - 1}{2\sqrt{2}}$$, about 0.2588. (b) The sum is 45°. (c) 45° as well.

</details>

### In the wild

**6.** The satellite dish of lesson 7.3 has a new trouble. Its clock is not in step with the clock of the sender, and the signal is weaker than it should be. Both faults multiply every number by the same unknown number h. To measure h, the sender sends a number that the receiver knows in advance, $$2.02 + 2.02i$$. It arrives as $$0.20 + 2.22i$$.

- (a) Find h. How strong is the signal, and by what angle is it turned?
- (b) The next number arrives as $$-1.70 + 1.35i$$. Which of the sixteen agreed numbers is closest, if nobody corrects anything? Compare $$-2.02 + 2.02i$$, $$-2.75 + 0.74i$$ and $$-0.71 + 0.71i$$.
- (c) Correct the number with h rounded to $$0.6 + 0.5i$$, and decide again.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Received is h times sent, so $$h = \tfrac{0.20 + 2.22i}{2.02 + 2.02i}$$. Multiply top and bottom by $$1 - i$$:

$$\begin{aligned} h &= \frac{(0.20 + 2.22i)(1 - i)}{2.02 \cdot 2} \\[4pt] &= \frac{2.42 + 2.02i}{4.04} \\[4pt] &= 0.599 + 0.500i \end{aligned}$$

The modulus is $$\sqrt{0.599^2 + 0.500^2} = 0.780$$ and the argument is $$\arctan\tfrac{0.500}{0.599} = 39.85°$$. The signal has 78% of its strength and is turned by about 40°.

(b) The distances are $$\lvert 0.32 - 0.67i \rvert = 0.742$$, $$\lvert 1.05 + 0.61i \rvert = 1.214$$ and $$\lvert -0.99 + 0.64i \rvert = 1.179$$. Without a correction the receiver would choose $$-2.02 + 2.02i$$.

(c) Undo the factor by dividing:

$$\begin{aligned} &\frac{-1.70 + 1.35i}{0.6 + 0.5i} \\[4pt] &\quad = \frac{(-1.70 + 1.35i)(0.6 - 0.5i)}{0.61} \\[4pt] &\quad = \frac{-0.345 + 1.66i}{0.61} = -0.566 + 2.721i \end{aligned}$$

The closest agreed number is $$-0.74 + 2.75i$$, at the distance 0.18. The decision of (b) was wrong.

**Check.** In polar form: the number arrives with the argument $$180° - \arctan\tfrac{1.35}{1.70} = 141.55°$$. Turn it back by 39.81°, the argument of $$0.6 + 0.5i$$, and it points in the direction 101.74°. The agreed number $$-0.74 + 2.75i$$ points in the direction 105°.

**Answer:** (a) $$h = 0.599 + 0.500i$$: 78% strength, turned by 39.85°. (b) $$-2.02 + 2.02i$$. (c) $$-0.74 + 2.75i$$.

</details>

**7.** The shell of a nautilus grows by adding chambers. In a simple model the arrow from the centre of the shell to the outer wall is multiplied by the same number m from each chamber to the next. On a photo with the centre at 0, two neighbouring walls meet the outside at $$7.5 + 3.0i$$ and $$6.4 + 5.8i$$, in millimetres.

- (a) Find m. By what angle does each chamber turn, and by how much does it grow?
- (b) Use the rounded values 20° and 1.07 from here on. By what factor does the shell grow in one full turn?
- (c) How many chambers does it take until the arrow is ten times as long?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The quotient tells how to get from one arrow to the next:

$$\begin{aligned} m &= \frac{6.4 + 5.8i}{7.5 + 3.0i} = \frac{(6.4 + 5.8i)(7.5 - 3.0i)}{65.25} \\[4pt] &= \frac{65.4 + 24.3i}{65.25} = 1.0023 + 0.3724i \end{aligned}$$

The modulus is 1.069 and the argument is 20.38°.

(b) A full turn has $$\tfrac{360}{20} = 18$$ chambers. Sizes multiply, so the factor is $$1.07^{18} = 3.38$$.

(c) Solve $$1.07^n = 10$$ with logarithms: $$n = \tfrac{\ln 10}{\ln 1.07} = \tfrac{2.3026}{0.06766} = 34.03$$. So it takes 35 chambers, a little less than two full turns.

{% include figure.html name="mul-shell" caption="The model shell with 36 chambers. From one wall to the next the arrow turns by 20° and grows by 7%. After one full turn it is 3.38 times as long." %}

**Check.** Two full turns give the factor $$3.38^2 = 11.4$$, which is more than 10. So fewer than 36 chambers are enough.

**Answer:** (a) $$m = 1.0023 + 0.3724i$$: 20.38° and 6.9% per chamber. (b) 3.38. (c) 35 chambers.

</details>

**8.** A plan of a garden is printed at a scale of 1:500, and somebody drops it on the lawn of that garden. Use metres, with the origin at the garden gate. The printed gate lies at the point $$12 + 7i$$ of the garden, and the plan is turned by 90° counter-clockwise.

- (a) Write down the rule that gives the place w of a printed point from its true place z in the garden.
- (b) Show that exactly one printed point lies exactly on the spot that it shows. Find it.
- (c) How far is it from the printed gate?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The plan is 500 times smaller and turned by 90°, so the factor is $$\tfrac{1}{500}\,i = 0.002i$$. The gate $$z = 0$$ is printed at $$12 + 7i$$:

$$w = 0.002i\,z + (12 + 7i)$$

(b) The printed point lies on its own spot when $$w = z$$. So $$z\,(1 - 0.002i) = 12 + 7i$$. The bracket is not zero, so there is exactly one solution:

$$\begin{aligned} z &= \frac{12 + 7i}{1 - 0.002i} \\[4pt] &= \frac{(12 + 7i)(1 + 0.002i)}{1.000004} \\[4pt] &= 11.986 + 7.024i \end{aligned}$$

(c) The distance is the printed distance between the gate and this point, $$0.002 \cdot \lvert z \rvert = 0.002 \cdot 13.89 = 0.0278$$ m. That is 2.8 cm.

**Check.** Insert: $$0.002i \cdot (11.986 + 7.024i) = -0.0140 + 0.0240i$$, and added to $$12 + 7i$$ this gives $$11.986 + 7.024i$$.

**Answer:** (a) $$w = 0.002i\,z + 12 + 7i$$. (b) $$11.986 + 7.024i$$. (c) 2.8 cm.

</details>

**9.** On a phone you make three gestures one after the other. The first enlarges a photo by 1.5 and turns it by 40° counter-clockwise. The second shrinks it to 0.8 and turns it by 15° clockwise. The third enlarges it by 1.25 and turns it by 170° counter-clockwise.

- (a) What have the three gestures done together to the size and the direction of the photo?
- (b) Which single gesture undoes all three?
- (c) Somebody makes the same gestures in the opposite order, around the same spots of the screen. Which part of the result is surely the same? Is the photo in the same place? Decide with this example: first gesture "turn by 90° around 0", second gesture "shift by 1 to the right".

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The factors multiply. Sizes: $$1.5 \cdot 0.8 \cdot 1.25 = 1.5$$. Angles: $$40° - 15° + 170° = 195°$$, which is the same as −165°. The photo is larger by 1.5 and turned by 165° clockwise.

(b) The reciprocal: shrink to $$\tfrac{1}{1.5} = 0.667$$ and turn by 165° counter-clockwise. That repairs the size and the direction. For the place to be right as well, the gesture has to be made around the one point that the three gestures together leave where it is (Step 6).

(c) For the factors the order does not matter, because $$m_1 m_2 = m_2 m_1$$. So the size and the direction are the same. The place need not be. Turn first and shift then: $$z \to i\,z \to i\,z + 1$$. Shift first and turn then: $$z \to z + 1 \to i\,(z + 1) = i\,z + i$$. The point 0 ends at 1 in the first case and at i in the second.

**Check.** In (a) and (b) the product must be 1: $$1.5 \cdot 0.667 = 1.0005$$, and $$-165° + 165° = 0°$$. The small error comes from the rounding.

**Answer:** (a) Larger by 1.5, turned by −165°. (b) Factor 0.667, turned by +165°. (c) Size and direction are the same, the place is not.

</details>

**10.** Find the mistake. A robot arm holds a part at $$30 + 10i$$, in centimetres. Its wrist is at $$20 + 5i$$. The part has to be turned by 90° counter-clockwise around the wrist. After that the arm moves by $$10\,\angle\,30° + 10\,\angle\,90°$$. A technician writes:

> New place of the part: i(30 + 10i) = −10 + 30i. The movement is 10∠30° + 10∠90° = 20∠120° = −10 + 17.3i. So the part ends at −20 + 47.3i.

Find both mistakes, say how each could have been noticed, and give the correct place.

<details class="check" markdown="1">
<summary>Solution</summary>

**The turn.** Multiplying by i turns around 0, and the part has to turn around the wrist. *How to notice:* a turn does not change the distance from the wrist. Before, it was $$\lvert 10 + 5i \rvert = 11.2$$ cm. The technician's place is $$\lvert (-10 + 30i) - (20 + 5i) \rvert = \lvert -30 + 25i \rvert = 39.1$$ cm away. Corrected:

$$\begin{aligned} &(20 + 5i) + i\,(10 + 5i) \\[4pt] &\quad = (20 + 5i) + (-5 + 10i) = 15 + 15i \end{aligned}$$

**The sum.** Polar forms cannot be added like this. *How to notice:* the sum of two arrows lies between them, so its direction must be between 30° and 90°, and 120° is not. Corrected, with the parts:

$$\begin{aligned} 10\,\angle\,30° + 10\,\angle\,90° &= (8.660 + 5i) + 10i \\[4pt] &= 8.660 + 15i \end{aligned}$$

So the part ends at $$(15 + 15i) + (8.660 + 15i) = 23.660 + 30i$$.

**Check.** The two arrows of the movement have the same length, so their sum points exactly between them, at 60°. $$\arctan\tfrac{15}{8.660} = 60.0°$$.

**Answer:** The part ends at $$23.66 + 30i$$. The turn has to be made around the wrist, and the two movements have to be added by parts.

</details>

### Stretch

**11.** Draw any four-sided figure with the corners A, B, C, D, named counter-clockwise. Put a square on the outside of each side, and mark the centres of the four squares, P on AB, Q on BC, R on CD and S on DA.

- (a) Show that the centre of the square on AB is $$P = \tfrac{A + B}{2} - i\,\tfrac{B - A}{2}$$.
- (b) Calculate the four centres for $$A = 0$$, $$B = 6$$, $$C = 7 + 4i$$ and $$D = 2 + 5i$$. Compare the arrows $$R - P$$ and $$S - Q$$.
- (c) Prove what you found, for every figure with four sides.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Walk from A to the middle of the side, $$\tfrac{A + B}{2}$$. The centre of the square is half a side away from there, at a right angle. The inside is on the left when the corners are named counter-clockwise, so the outside is on the right. That is a turn by $$-i$$ of the half side $$\tfrac{B - A}{2}$$.

(b) With the formula: $$P = 3 - 3i$$, $$Q = 8.5 + 1.5i$$, $$R = 5 + 7i$$ and $$S = -1.5 + 3.5i$$. Then

$$R - P = 2 + 10i \qquad\text{and}\qquad S - Q = -10 + 2i$$

The second is i times the first. So the two arrows have the same length, $$\sqrt{104} = 10.198$$, and they make a right angle.

{% include figure.html name="mul-aubel" caption="Four squares on the sides of a four-sided figure. The two lines that join the centres of opposite squares have the same length and make a right angle." %}

(c) Write twice each arrow with the formula of (a):

$$\begin{aligned} 2\,(R - P) &= (C + D - A - B) \\[4pt] &\quad {} - i\,(D - C - B + A) \\[4pt] 2\,(S - Q) &= (D + A - B - C) \\[4pt] &\quad {} - i\,(A - D - C + B) \end{aligned}$$

Multiply the first line by i. Since $$-i \cdot i = 1$$, this gives

$$\begin{aligned} 2i\,(R - P) &= i\,(C + D - A - B) \\[4pt] &\quad {} + (D - C - B + A) \end{aligned}$$

The bracket without i is $$D + A - B - C$$, the same as in the second line. The bracket with i is $$C + D - A - B$$, and in the second line it is $$-(A - D - C + B) = C + D - A - B$$, the same again. So $$S - Q = i\,(R - P)$$ for every choice of the four corners.

**Check.** In (b): $$i\,(2 + 10i) = -10 + 2i$$.

**Answer:** (a) Half a side to the right of the middle. (b) $$R - P = 2 + 10i$$ and $$S - Q = -10 + 2i$$. (c) $$S - Q = i\,(R - P)$$ always: equal length, right angle. This is known as van Aubel's theorem.

</details>

**12.** How many digits of π can you find with a pencil? In 1706 John Machin found a formula that made a hundred digits possible. It comes from a product.

- (a) Calculate $$(5 + i)^2$$ and $$(5 + i)^4$$.
- (b) Multiply the result by $$239 - i$$. What is remarkable about it?
- (c) Read off a formula for $$\tfrac{\pi}{4}$$ with $$\arctan\tfrac{1}{5}$$ and $$\arctan\tfrac{1}{239}$$.
- (d) For small x, in radians, $$\arctan x \approx x - \tfrac{x^3}{3} + \tfrac{x^5}{5}$$. (Stage 11 shows why.) What does the formula give for π with these three terms for the first angle and one term for the second?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$(5 + i)^2 = 24 + 10i$$ and $$(24 + 10i)^2 = 576 - 100 + 480i = 476 + 480i$$.

(b) The two parts of the last number are almost equal, so its angle is a little more than 45°. Multiply:

$$\begin{aligned} &(476 + 480i)(239 - i) \\[4pt] &\quad = (113{,}764 + 480) + (114{,}720 - 476)\,i \\[4pt] &\quad = 114{,}244 + 114{,}244\,i \end{aligned}$$

Both parts are the same, so the argument is exactly 45°.

(c) The arguments add. Four factors $$5 + i$$ give $$4\arctan\tfrac{1}{5}$$, and $$239 - i$$ gives $$-\arctan\tfrac{1}{239}$$. In radians:

$$\frac{\pi}{4} = 4\arctan\frac{1}{5} - \arctan\frac{1}{239}$$

(d) $$\arctan\tfrac{1}{5} \approx 0.2 - \tfrac{0.008}{3} + \tfrac{0.00032}{5} = 0.2 - 0.0026667 + 0.0000640 = 0.1973973$$. And $$\tfrac{1}{239} = 0.0041841$$. So

$$\begin{aligned} \pi &\approx 16 \cdot 0.1973973 - 4 \cdot 0.0041841 \\[4pt] &= 3.1583568 - 0.0167364 = 3.1416204 \end{aligned}$$

The true value is 3.1415927. Three terms give four correct decimals after rounding.

**Check.** Angles in degrees: $$4 \cdot 11.3099° - 0.2397° = 45.2397° - 0.2397° = 45.0000°$$.

**Answer:** (a) $$24 + 10i$$ and $$476 + 480i$$. (b) $$114{,}244 + 114{,}244\,i$$, at exactly 45°. (c) $$\tfrac{\pi}{4} = 4\arctan\tfrac{1}{5} - \arctan\tfrac{1}{239}$$. (d) 3.14162.

</details>

**13.** Two marks fix a rule $$w = mz + c$$. With three or more marks and small errors in the readings, no rule fits all of them. Which m is the best? Three marks have been measured from their common centre, so there is no shift.

| mark | true place z | measured place w |
| --- | --- | --- |
| 1 | −3 − i | −3.0 − 2.8i |
| 2 | 2 − 2i | 3.3 − 1.2i |
| 3 | 1 + 3i | −0.3 + 4.0i |

"Best" shall mean that the sum of the squared distances $$\lvert w - m\,z \rvert^2$$ is as small as possible.

- (a) Show that the sum is $$C\,\lvert m \rvert^2 - 2\operatorname{Re}(m\,\bar{B}) + W$$, where B is the sum of all $$w\,\bar{z}$$, C is the sum of all $$\lvert z \rvert^2$$ and W is the sum of all $$\lvert w \rvert^2$$.
- (b) Complete the square, and find the best m in terms of B and C.
- (c) Calculate it for the three marks. By what factor and what angle was the plan enlarged and turned?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For one mark, by the formula for the size of a sum from lesson 7.3:

$$\lvert w - m\,z \rvert^2 = \lvert w \rvert^2 + \lvert m \rvert^2\,\lvert z \rvert^2 - 2\operatorname{Re}(m\,z\,\bar{w})$$

The number $$z\,\bar{w}$$ is the conjugate of $$w\,\bar{z}$$. Add over all marks, and the last term becomes $$-2\operatorname{Re}(m\,\bar{B})$$.

(b) Compare with the size of a difference: $$\left\lvert m - \tfrac{B}{C} \right\rvert^2 = \lvert m \rvert^2 - \tfrac{2}{C}\operatorname{Re}(m\,\bar{B}) + \tfrac{\lvert B \rvert^2}{C^2}$$. So the sum is

$$C\,\left\lvert m - \frac{B}{C} \right\rvert^2 + W - \frac{\lvert B \rvert^2}{C}$$

Only the first term contains m, and it is never negative. It is zero for $$m = \tfrac{B}{C}$$, and that is the best choice.

(c) The three products $$w\,\bar{z}$$ are

$$\begin{aligned} (-3.0 - 2.8i)(-3 + i) &= 11.8 + 5.4i \\[4pt] (3.3 - 1.2i)(2 + 2i) &= 9.0 + 4.2i \\[4pt] (-0.3 + 4.0i)(1 - 3i) &= 11.7 + 4.9i \end{aligned}$$

Their sum is $$B = 32.5 + 14.5i$$, and $$C = 10 + 8 + 10 = 28$$. So $$m = \tfrac{32.5 + 14.5i}{28} = 1.161 + 0.518i$$, with the modulus 1.271 and the argument 24.04°.

**Check.** The three products have nearly the same direction, 24.59°, 25.02° and 22.72°. Each of them is one opinion about the angle, and adding them lets marks that lie far out count more. The result 24.04° lies among them.

**Answer:** (a) Expand and add. (b) $$m = \tfrac{B}{C}$$. (c) $$m = 1.161 + 0.518i$$: larger by 1.271 and turned by 24.04°.

</details>

## In a paper

Z. Sun, Z.-H. Deng, J.-Y. Nie and J. Tang, "RotatE: Knowledge Graph Embedding by Relational Rotation in Complex Space", International Conference on Learning Representations, 2019.

A knowledge graph is a large collection of facts of one form: (Oslo, capital of, Norway) or (Ada, sister of, Ben). Such collections always have gaps. The paper asks a machine to guess the missing facts from the known ones. For that, every person, place and relation gets numbers, and a formula says how well a fact fits. The question is which formula.

The authors choose the subject of this lesson. A fact consists of a head h, a relation r and a tail t. In their words, for each number in the lists,

> we have tᵢ = hᵢrᵢ. Here, we constrain the modulus of each element of r ∈ ℂᵏ, i.e., rᵢ ∈ ℂ, to be \|rᵢ\| = 1.

The sign ℂ stands for the set of complex numbers, and $$\mathbb{C}^k$$ for lists of k of them. Head and tail are lists of complex numbers, and the relation is a list of **pure turns**. The small i is only a counter: it says which number in the list is meant. (The same letter as our i, in the same paper. The context has to tell them apart, and the paper even writes $$e^{i\theta_{r,i}}$$ with both of them. That way of writing a turn is the subject of lesson 7.5.) The authors describe what the factor does:

> which corresponds to a counterclockwise rotation by θᵣ,ᵢ radians about the origin of the complex plane, and only affects the phases of the entity embeddings in the complex vector space.

"Phase" is the argument, and an "embedding" is the list of numbers that stands for a person or a place.

**Do it by hand with one number per list.** Let the head be $$h = 1.2 + 0.5i$$ and the relation $$r = 0.6 + 0.8i$$. The relation has the size 1, so it is allowed. The expected tail is

$$h\,r = (1.2 + 0.5i)(0.6 + 0.8i) = 0.32 + 1.26i$$

Which of three candidates completes the fact? The paper measures the distance $$\lvert h\,r - t \rvert$$. The smaller it is, the better the fact fits.

| candidate t | distance |
| --- | --- |
| 0.4 + 1.2i | 0.100 |
| −0.5 + 1.1i | 0.835 |
| 1.2 − 0.3i | 1.791 |

The machine would guess the first one. This is the receiver of lesson 7.3, with a turn before it.

**What turns can say.** Relations have patterns, and the paper lists three of them. With this lesson you can prove all three claims in a line each.

{% include figure.html name="mul-relations" caption="Three patterns as turns. Left: married to, a half turn, works in both directions. Middle: parent of and child of are opposite turns. Right: two relations in a row are one turn by the sum of the angles." %}

- **Symmetry.** If Ada is married to Ben, then Ben is married to Ada. So $$b = a\,r$$ and $$a = b\,r$$, and together $$a = a\,r^2$$. For $$a \ne 0$$ this means $$r^2 = 1$$, so r is 1 or −1. With $$r = 1$$ both people would have the same number. A half turn, $$r = -1$$, keeps them apart.
- **Inversion.** If "child of" is the reverse of "parent of", then one turn undoes the other. The number that undoes a pure turn is its conjugate.
- **Composition.** The paper's own example is "my mother's husband is my father". If each relation is a turn, then two in a row are one turn, and the angles add.

An older method, TransE, adds a number instead of multiplying: $$t = h + r$$. It handles the last two patterns. But a symmetric relation needs $$b = a + r$$ and $$a = b + r$$, so $$2r = 0$$, and Ada and Ben would have the same number. That is the reason the authors give for turning.

**Read the claim closely.** Turns can be made in any order: $$r_1 r_2 = r_2 r_1$$. Relations between people cannot. My mother's husband is my father. My husband's mother is my mother-in-law. If both relations are turns, both ways around lead to the same number, so the method cannot keep my father and my mother-in-law apart by these two relations alone. The paper does not discuss this. It follows from the rule that angles add, and later papers left the plane for turns in space, where the order matters.

There is a second limit. A pure turn keeps the size. So if every fact fitted exactly, all things that are connected by a chain of facts would have numbers of the same size. In practice the facts fit only roughly, and the sizes can differ a little.

You could find both limits with one question: what does the operation keep? A multiplication by a pure turn keeps sizes, and it does not care about the order. Whatever is built from it inherits both.

## In code

Optional. Nothing later depends on it.

Python can go from parts to polar form and back: `cmath.polar(z)` gives the modulus and the argument in radians, and `cmath.rect(r, angle)` gives the number. The program does what the phone does. It finds the rule from two fingers, reads off factor and angle, and finds the point that stays.

```python
"""Two fingers on a photo: how far did it turn, and how much did it grow?"""
import cmath
import math


def movement(p, q, p2, q2):
    """The rule w = m z + c that takes p to p2 and q to q2."""
    m = (q2 - p2) / (q - p)
    return m, p2 - m * p


def describe(m, c):
    """Factor, angle in degrees, and the point that stays where it is."""
    factor, angle = cmath.polar(m)
    return factor, math.degrees(angle), c / (1 - m)


if __name__ == "__main__":
    m, c = movement(20 + 30j, 50 + 40j, 13 + 27j, 44 + 54j)
    factor, angle, still = describe(m, c)
    print(f"m = {m:.3f}, c = {c:.3f}")
    print(f"larger by {factor:.3f}, turned by {angle:.2f} degrees")
    print(f"still point: {still:.2f}")
    back = 1 / m
    print(f"to undo it: {abs(back):.4f}, {math.degrees(cmath.phase(back)):.2f}")
    print("three times the same gesture:")
    total = 1
    for k in range(1, 4):
        total *= m
        size, turn = cmath.polar(total)
        print(f"  {k}: factor {size:.3f}, turned by {math.degrees(turn):6.2f}")
```

```text
m = 1.200+0.500j, c = 4.000-19.000j
larger by 1.300, turned by 22.62 degrees
still point: 30.00+20.00j
to undo it: 0.7692, -22.62
three times the same gesture:
  1: factor 1.300, turned by  22.62
  2: factor 1.690, turned by  45.24
  3: factor 2.197, turned by  67.86
```

All of these are the numbers of the lesson. In the last lines the same gesture is made three times. The factors multiply and the angles add.

The program has a hole. Let both fingers move 10 mm to the right, and it stops with a division by zero. Then m is 1, and a pure shift has no point that stays, as the wardrobe showed. A program for a real phone has to ask for this case first. It also has to be careful when m is only close to 1: the still point is then far outside the screen, and a tiny error in the fingers moves it by a long way.

**Your turn.** Write a function `fit(old, new)` that finds the best m and c for any number of marks, with the formula of Problem 13. Measure all places from the mean of the marks first. Test it on the three marks of Problem 13. Then find out how much more reliable twenty marks are than two, when each reading is off by about 1 mm.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
import random


def fit(old, new):
    """The best m and c for many marks (Problem 13)."""
    n = len(old)
    z0, w0 = sum(old) / n, sum(new) / n
    b = sum((w - w0) * (z - z0).conjugate() for z, w in zip(old, new))
    m = b / sum(abs(z - z0) ** 2 for z in old)
    return m, w0 - m * z0


m, c = fit([-3 - 1j, 2 - 2j, 1 + 3j], [-3 - 2.8j, 3.3 - 1.2j, -0.3 + 4j])
print(f"Problem 13: factor {abs(m):.3f}, {math.degrees(cmath.phase(m)):.2f}")

rng = random.Random(4)
true = 1.2 + 0.5j
worst = {2: 0.0, 20: 0.0}
for count in worst:
    for _ in range(1000):
        old = [complex(rng.uniform(0, 70), rng.uniform(0, 70))
               for _ in range(count)]
        new = [true * z + complex(rng.gauss(0, 1), rng.gauss(0, 1))
               for z in old]
        m, _ = fit(old, new)
        error = abs(math.degrees(cmath.phase(m / true)))
        worst[count] += error / 1000
for count, error in worst.items():
    print(f"{count:2} marks: the angle is off by {error:.2f} degrees")
```

```text
Problem 13: factor 1.271, 24.04
 2 marks: the angle is off by 2.00 degrees
20 marks: the angle is off by 0.27 degrees
```

With two marks the angle is off by 2 degrees on average. That is a slant you would see on a wall. With twenty marks it is about a quarter of a degree. The formula is the same for a phone that follows two fingers, for a program that joins photos to a panorama, and for a surveyor who places an old map on a new one.

</details>
