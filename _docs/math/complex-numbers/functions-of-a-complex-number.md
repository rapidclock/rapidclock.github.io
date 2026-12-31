---
title: "Functions of a Complex Number"
description: "The camera of a warehouse robot sees the whole hall as one ring. Somebody must unroll the ring into a strip, and every simple way spoils the shapes: round clocks become eggs. One function does it right, the logarithm of a complex number. This lesson treats a function as a map that moves the whole plane. It shows what z², 1/z and e^z do to lines, circles and small shapes, why small shapes stay in shape, and why the logarithm must have many values and a cut. With it you unroll a picture, match an antenna with two parts, bring home a robot on a cable, draw the course of a ship and the outline of a wing."
level: Intermediate
time: 150 min
math: true
prereqs:
  - /math/complex-numbers/eulers-formula/
  - /math/complex-numbers/powers-and-roots/
  - /math/complex-numbers/fundamental-theorem-of-algebra/
next:
  - /math/complex-numbers/mixed-practice/
---

## The problem

A robot drives through a warehouse. It has only one camera, and the camera looks straight up into a curved mirror. In this way it sees everything around it at once. The picture is a ring. In the middle is the robot itself, and around it, as in the reflection of a Christmas ball, lies the whole hall.

People and computers are used to flat pictures, so a programmer wants to unroll the ring into a long strip. The plan seems obvious. Each pixel has an angle and a distance from the centre. Put the angle across and the distance up. The strip is as wide as the ring is long.

Three round clocks hang in the hall. In the ring they are round. In the strip the first is an egg lying down, the second is nearly right, and the third is an egg standing up. The program that should read them finds only one.

{% include figure.html name="fcn-ring" caption="Above, the picture of the camera: a ring with three round clocks. Below, the strip with the angle across and the distance up. The clock near the centre has become wide, and the one near the rim has become narrow." %}

And there is a second trouble. A person walks once round the robot. In the strip this person walks to the left edge, disappears, and comes back at the right edge. For a moment the head is on one side and the back is on the other. The program counts two people.

**Which function unrolls the ring without spoiling any shape, and why must every strip have a cut?**

## Building the idea

### Step 1: A function moves the whole plane

A real function takes a number and gives a number, and you draw its graph. For a complex function that does not work. The input needs a plane, and the output needs a plane as well.

So use **two sheets.** On the first sheet lies z. The function sends each point to a place on the second sheet, and there you call it w. Do not follow single points only. Draw a grid, a circle or a whole picture on the first sheet, and look at what it has become on the second. A function of a complex number is a **map**: it takes the plane and lays it down again, perhaps turned, stretched, bent or rolled up.

You know one kind already. The function $$w = mz + d$$ turns and stretches everything by the same number m, and then it moves everything by d (lesson 7.4). A square grid stays a square grid. The functions of this lesson bend it.

The tool for this lesson is the polar form. Write $$z = r\,e^{i\theta}$$ and ask two questions: **what happens to the size, and what happens to the angle?**

### Step 2: The square doubles angles

$$z^2 = r^2\,e^{i\,2\theta}$$

The size is squared, and the angle is doubled. So a ray at 30° goes to the ray at 60°, and the circle with the radius 3 goes to the circle with the radius 9. Think of a paper fan with 180° that is opened until it goes all the way round. The upper half of the plane alone covers the whole second sheet.

The lower half covers it again. If z walks once round zero, $$z^2$$ walks round twice. So every w (except 0) is reached from two places, z and −z.

What becomes of a straight line? Take the upright line $$z = 1 + iy$$:

$$(1 + iy)^2 = 1 - y^2 + 2iy$$

The new point has the coordinates $$u = 1 - y^2$$ and $$v = 2y$$. Put $$y = \tfrac{v}{2}$$ into the first: $$u = 1 - \tfrac{v^2}{4}$$. The line has become a parabola that lies on its side. Every upright line and every level line becomes such a parabola, except the two axes, which are folded in half.

{% include figure.html name="fcn-square" caption="Left, a square grid in the right half of the plane. Right, where z² puts it. The lines have become parabolas, but they still cross at right angles." %}

### Step 3: One over z turns the plane inside out

$$\frac1z = \frac1r\,e^{-i\theta}$$

The size becomes its reciprocal. Points far away come close to 0, and points close to 0 fly far out. The circle with the radius 1 is the border, and it stays where it is. The angle changes its sign, so everything is also mirrored in the real axis.

Follow a line again, $$z = 1 + iy$$, all the way from far below to far above:

| y | −3 | −1 | 0 | 1 | 3 |
| --- | --- | --- | --- | --- | --- |
| $$\tfrac{1}{1 + iy}$$ | 0.1 + 0.3i | 0.5 + 0.5i | 1 | 0.5 − 0.5i | 0.1 − 0.3i |

Plot them. They look like points of a circle through 0 and 1. Test it: the centre would be ½ and the radius ½.

$$\left\lvert \frac{1}{1 + iy} - \frac12 \right\rvert = \left\lvert \frac{2 - (1 + iy)}{2\,(1 + iy)} \right\rvert = \frac{\lvert 1 - iy \rvert}{2\,\lvert 1 + iy \rvert} = \frac12$$

The last step works because $$1 - iy$$ and $$1 + iy$$ are mirror images and have the same size. So the distance from ½ is always ½. **An endless straight line has become a circle through 0.** Both ends of the line are far away, so both arrive at 0, and that closes the circle. The way back is the same map, because $$\tfrac1z$$ undoes itself. So a circle through 0 becomes a line. And a circle that does not pass through 0 becomes a circle again. Problem 13 proves all of this with one equation. Until then, use it.

{% include figure.html name="fcn-inverse" caption="Left, three upright lines and the circle with the radius 1. Right, what 1/z makes of them: three circles through 0. The further the line is from 0, the smaller its circle." %}

Two resistors side by side, two springs in a row, two workers on one job: whenever reciprocals are added, this map is behind it. Example 2 uses it.

### Step 4: The exponential rolls the plane up

$$e^{x + iy} = e^x \cdot e^{iy}$$

This is lesson 7.5 again, now for the whole plane. **x alone decides the size, and y alone decides the angle.** So

- a level line (y fixed) goes to a ray from 0. Walk to the right, and you move outwards, faster and faster. Walk to the left, and you come closer and closer to 0 without ever reaching it.
- an upright line (x fixed) goes to a circle with the radius $$e^x$$. Walk upwards by 2π, and you are back where you were.

A strip of the height 2π is enough to cover the second sheet completely, except the point 0. The strip above it covers everything again, and so does the next. The exponential rolls the endless plane around the point 0, layer upon layer, like foil around a tube.

{% include figure.html name="fcn-exp" caption="Left, a rectangle with the height 2π. Right, what the exponential makes of it: a ring. Upright lines become circles, level lines become rays, and the lower and the upper edge meet." %}

Look at the figure from right to left. A **ring** becomes a **rectangle.** That is what the programmer needs. We need the exponential backwards.

### Step 5: Small shapes keep their shape

First look at the figures once more. The lines are bent, but each small square is still nearly a square. Why?

Stand at a point z and make a tiny step h. How far does the result move? For the square:

$$(z + h)^2 - z^2 = 2z\,h + h^2$$

If h is tiny, $$h^2$$ is much tinier and can be forgotten. What is left is $$2z \cdot h$$. **The small arrow h is multiplied by the number 2z.** And you know what a multiplication does: it turns and it stretches (lesson 7.4). At this place the number 2z is the same for every small arrow, whatever its direction. So a small figure at z is turned as a whole and enlarged as a whole. Its shape stays.

The same calculation for the other two:

$$\begin{aligned} &\frac{1}{z + h} - \frac1z = \frac{-h}{z\,(z + h)} \approx -\frac{1}{z^2}\,h, \\[4pt] &e^{z + h} - e^z = e^z\,(e^h - 1) \approx e^z\,h \end{aligned}$$

| function | a small arrow at z is multiplied by |
| --- | --- |
| $$z^2$$ | $$2z$$ |
| $$\tfrac1z$$ | $$-\tfrac{1}{z^2}$$ |
| $$e^z$$ | $$e^z$$ |

{% include figure.html name="fcn-small" caption="A small letter F at three places on the left, and what z² makes of it on the right. At each place it is turned and enlarged by the number 2z of that place, but it stays an F." %}

It follows that two lines that cross at 40° still cross at 40° after the map. Such maps are called **conformal**, which means "keeping the form". A big figure is bent all the same, because the number 2z is not the same everywhere.

There is one exception. If the number is **0**, there is nothing to turn and stretch. For $$z^2$$ that happens at z = 0, and there you see it: angles are doubled, and a right angle becomes a straight line.

The naive strip of the programmer is not such a map. Upwards it does not stretch at all, and sideways it stretches near the centre and squeezes near the rim. No single number does that to all directions.

### Step 6: The exponential backwards

Which w satisfies $$e^w = z$$? Write $$w = u + iv$$. The size of $$e^w$$ is $$e^u$$, and the angle is v. So

$$e^u = \lvert z \rvert, \qquad v = \text{the angle of } z$$

The first equation gives $$u = \ln\lvert z \rvert$$, an ordinary logarithm. The second has many answers, because an angle can always have another full turn (lesson 7.5). Together:

$$\boxed{\;\ln z = \ln\lvert z \rvert + i\,(\theta + 2\pi k), \qquad k = 0, \pm1, \pm2, \dots\;}$$

The **size goes into the real part and the angle into the imaginary part.** For example, 2i has the size 2 and the angle $$\tfrac\pi2$$, so $$\ln(2i) = 0.693 + 1.571i$$, or $$0.693 + 7.854i$$, or $$0.693 - 4.712i$$. Each of them is right. Test one: $$e^{0.693} = 2$$ and $$e^{i\,7.854} = i$$.

Often you want only one of them. Take the angle between −π and π. This is called the **principal value**, and it is what a computer returns. Negative numbers have logarithms too: $$\ln(-1) = i\pi$$. Only 0 has none.

Now unroll the ring. Every pixel z goes to $$w = \ln z$$. The angle goes across the strip and the logarithm of the distance goes up. By Step 5 the exponential multiplies small arrows by $$e^w = z$$. Backwards, the logarithm must **divide** them by z:

$$\ln(z + h) - \ln z \approx \frac{h}{z}$$

One number for all directions. So every clock stays round. The ring needed the logarithm of the distance in place of the distance. That was all.

(One detail. On the sheet of w the angle goes up and the logarithm goes to the right. The strip exchanges the two, and that makes a mirror image. Here it is welcome. The camera looked into a mirror, so the ring was mirrored, and the strip puts it right.)

{% include figure.html name="fcn-strip" caption="The same ring, unrolled with the logarithm. All three clocks are round. They differ only in size, because the division by z shrinks the outer parts." %}

### Step 7: Why there must be a cut

Start at z = 1 and choose the logarithm 0. Now walk slowly once round zero, counter-clockwise, and let the logarithm follow without a jump. The angle grows: $$\tfrac\pi2$$, π, $$\tfrac{3\pi}2$$. When you are back at z = 1, the logarithm is not 0. It is $$2\pi i$$.

You are at the same place, but one floor higher. It is like a spiral staircase or the ramp of a car park. Seen from above you walked in a circle. In truth you climbed. Another round brings $$4\pi i$$, and walking backwards brings you down again.

{% include figure.html name="fcn-stairs" caption="The imaginary part of ln z, drawn as a height over the plane. It is a spiral ramp. One round about zero leads one floor up, by 2π." %}

So the logarithm of z depends not only on the place z but also on **how you got there**. More exactly, it depends on how often you went round zero. A walk that does not go round zero ends on the floor on which it began.

A flat strip can show only one floor. Somewhere it must begin and end, and that is **the cut**: a line from 0 outwards. If you step over it, the value jumps by $$2\pi i$$. You may choose where the cut lies. The principal value has it along the negative real axis, behind the robot's back. You may put it where nobody walks. But you cannot get rid of it. Any strip without a cut would have to give z = 1 two values at once.

That answers the second trouble. The person who disappears on the left and comes back on the right has crossed the cut. The program must know that the left edge and the right edge are the same place.

The square root has the same disease in a milder form. Since $$\sqrt z = \sqrt r\,e^{i\theta/2}$$, one round about zero adds only half a turn to the root. So $$\sqrt z$$ comes back as $$-\sqrt z$$. After the second round everything is as before. There are only two floors, and the second leads back to the first. An n-th root has n floors. In lesson 7.6 the n roots stood side by side on a circle. Now you see how they belong together: walk once round zero, and each root moves to the place of the next.

### Step 8: Powers, and rules that need care

A power with any exponent is defined through the logarithm:

$$z^a = e^{a\,\ln z}$$

The logarithm has many values, so the power may have many too. Replace $$\ln z$$ by $$\ln z + 2\pi i\,k$$, and the power is multiplied by $$e^{2\pi i\,k\,a}$$. For a whole number a this factor is 1, and there is one value. For $$a = \tfrac1n$$ there are n values, the n roots. For any exponent that is not a fraction there are infinitely many.

And the rules of Stage 4? The rule $$\ln(z_1z_2) = \ln z_1 + \ln z_2$$ is true **if you allow another full turn.** For the principal values it can fail: with $$z_1 = z_2 = -1$$ the left side is ln 1 = 0, and the right side is $$2\pi i$$. The same warning stood in lesson 7.1 at the root of a product. Whenever a formula with logarithms or roots gives nonsense, look for a lost full turn.

## Where the formula comes from

**The factor for the logarithm, without the exponential.** Step 6 took $$\tfrac hz$$ from the table by turning it round. Here is a direct way. Let h be a small arrow at z. Then

$$\ln(z + h) - \ln z = \ln\frac{z + h}{z} = \ln\left(1 + \frac hz\right)$$

$$\tfrac hz$$ is a small number, say $$a + bi$$. What is the logarithm of $$1 + a + bi$$? The point lies close to 1, a little to the right and a little up. Its size is about $$1 + a$$, because the step up hardly changes the distance from 0. Its angle is about b, because near 1 a step up of b is an arc of length b on a circle of radius 1. So

$$\ln(1 + a + bi) \approx \ln(1 + a) + bi \approx a + bi$$

The part along the arrow z changes the distance, and the part across the arrow changes the angle. **Both are measured in units of z.** That is why the logarithm treats both directions alike, and why the plain distance does not.

**Why each round brings exactly 2πi.** Walk round zero on any closed path, in small steps $$h_1, h_2, \dots$$ from $$z_1$$ to $$z_2$$ and so on. Add up all changes of the logarithm:

$$\frac{h_1}{z_1} + \frac{h_2}{z_2} + \frac{h_3}{z_3} + \dots$$

The real parts say how the distance grows and shrinks. At the end you are as far from 0 as at the beginning, so they add up to 0. The imaginary parts are the small turns, seen from 0. Together they make a whole number of full turns. So the sum is $$2\pi i$$ times the number of rounds. It does not matter whether the path was a circle, a square or a walk with detours. In lesson 7.10 you counted zeros by rounds. In Stage 18 this same sum, with infinitely small steps, becomes one of the most useful tools of mathematics.

**Why there is no better strip.** Could some other clever function, not the logarithm, unroll the ring and keep all shapes? It must send circles to level lines and rays to upright lines, or the strip is not a strip. A step outwards by a small part p of the distance, and a step sideways of the same length, are the two sides of a small square. The sideways step is the angle p. On the strip it has the width $$s \cdot p$$, with the same scale s everywhere, because the full turn must fill the width evenly. So the step outwards must have the height $$s \cdot p$$ as well. In words: **when the distance grows by one per cent, the height must grow by the same amount, wherever you are.** Equal percentages, equal steps: that is the logarithm (Stage 4), and nothing else.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Write $$z = r\,e^{i\theta}$$ and ask what happens to r and θ. Square: r², 2θ. Reciprocal: 1/r, −θ. Exponential: x is the size, y is the angle. Logarithm: the size goes to the right, the angle goes up, and the angle does not know how many full turns it has. For small shapes make a tiny step h, and keep only what is multiplied by h. That number says how much the shape is turned and enlarged.
</div>

## Worked by hand

### Example 1: Unrolling the ring, pixel by pixel

The ring in the robot's picture begins at 100 pixels from the centre and ends at 270. The strip shall be 1200 pixels wide.

**Asked.** How high must the strip be? Where does the pixel $$z = 120 + 90i$$ go? How large do clocks of 20 pixels become if they hang at the distances 110 and 260?

**Plan.** The logarithm gives a rectangle: 2π for the angle, $$\ln 270 - \ln 100$$ for the distance. Both directions need the **same** scale, or the shapes are spoiled again.

**Work.** The full turn 2π must fill 1200 pixels, so the scale is $$s = \tfrac{1200}{2\pi} = 191$$ pixels per unit. The height is

$$191 \cdot \ln\frac{270}{100} = 191 \cdot 0.993 = 190 \text{ pixels}$$

This is no longer a free choice. With another height the clocks would become eggs.

The pixel $$120 + 90i$$ has the size 150 and the angle 36.87°, which is 0.6435 radians. Across: $$191 \cdot 0.6435 = 123$$ pixels. Up from the inner edge: $$191 \cdot \ln 1.5 = 191 \cdot 0.405 = 77$$ pixels.

A clock at the distance 110: every small arrow is divided by 110 and then enlarged 191 times. So 20 pixels become $$\tfrac{191 \cdot 20}{110} = 34.7$$, in **all** directions. At the distance 260 they become 14.7. Compare the plain strip of the programmer. It is as wide as the ring is long in its middle, $$2\pi \cdot 185$$ pixels, because 185 lies halfway between 100 and 270. There the first clock was $$\tfrac{185 \cdot 20}{110} = 33.6$$ wide and 20 high.

**Close.** A program does not send pixels forward. It goes backwards and asks for each pixel of the strip where to look in the ring. That needs the exponential. For the pixel at 300 across and 100 up:

$$\begin{aligned} &w = \frac{100}{191} + i\,\frac{300}{191} = 0.5236 + 1.5708i, \\[4pt] &100\,e^w = 169\,e^{i\,1.5708} = 169i \end{aligned}$$

So look 169 pixels straight above the centre. That fits: 300 is a quarter of 1200, so the angle must be a quarter turn.

### Example 2: Two parts that match any antenna

A radio works well only if it "sees" 50 ohms at its output. A short antenna has $$20 - 10i$$ ohms. If you connect it directly, much of the signal is thrown back. Amateurs solve this with two cheap parts: a coil in line with the antenna and a capacitor across it. Which size must they have?

You know the rules from lesson 7.9. A coil in line adds a number $$+iX$$ to the ohms. For parts side by side the **reciprocals** are added, and a capacitor adds $$+iB$$ to the reciprocal.

**Asked.** X and B, so that the radio sees 50 ohms.

**Plan.** Use both sheets. On the sheet of z the coil moves the point straight up. On the sheet of $$\tfrac1z$$ the capacitor moves the point straight up. The goal is z = 50, which is $$\tfrac1z = 0.02$$.

**Work.** The coil keeps the real part 20. On the sheet of z the antenna can so reach every point of the upright line through 20 that lies above it. On the other sheet this line is a circle through 0 (Step 3), and its other end is $$\tfrac1{20} = 0.05$$. From a point on this circle the capacitor goes straight up, and it must arrive at 0.02. So the point needs the real part 0.02:

$$\begin{aligned} &\text{Re}\,\frac{1}{20 + iX_1} = \frac{20}{400 + X_1^2} = 0.02, \\[4pt] &X_1^2 = 600, \\[4pt] &X_1 = 24.5 \end{aligned}$$

(The other root, −24.5, lies below the antenna, and a coil moves the point only upwards.) The antenna begins at −10, so the coil must add 34.5 ohms. Then

$$\frac{1}{20 + 24.5i} = \frac{20 - 24.5i}{1000} = 0.02 - 0.0245i$$

and the capacitor adds the missing $$B = 0.0245$$.

{% include figure.html name="fcn-match" caption="Left, the sheet of the ohms. The coil moves the antenna straight up along a line. Right, the sheet of the reciprocals. There the same walk runs along a circle, and the capacitor goes straight up to the goal." %}

**Your move.** A second antenna has 80 ohms, without an imaginary part. Show with the picture that a coil in line first cannot work. Then change the order: first the capacitor across the antenna, then the coil in line. Which values? Work it out. Then open.

<details class="check" markdown="1">
<summary>The rest of the example</summary>

The line through 80 becomes the circle from 0 to $$\tfrac1{80} = 0.0125$$. No point on it has the real part 0.02. So no coil helps. For this antenna, a coil in line can only make the real part of the reciprocal **smaller**, and it is too small already.

Now the other way round. The capacitor first moves the reciprocal straight up from 0.0125 to $$0.0125 + iB$$. On the sheet of the ohms this upright line is a circle from 0 to 80. We need the point with the real part 50:

$$\begin{aligned} \text{Re}\,\frac{1}{0.0125 + iB} &= \frac{0.0125}{0.0125^2 + B^2} = 50 \\[4pt] B^2 &= 0.00025 - 0.00015625 \\[4pt] &= 0.00009375 \end{aligned}$$

So B = 0.00968, and

$$\begin{aligned} \frac{1}{0.0125 + 0.00968i} &= \frac{0.0125 - 0.00968i}{0.00025} \\[4pt] &= 50 - 38.7i \end{aligned}$$

The coil adds the missing 38.7 ohms.

**Close.** Each part moves the point along an upright line on one sheet and along a circle on the other. With two parts you go from the start line to the goal circle and then to the goal. For antennas without an imaginary part the rule is simple: below 50 ohms the coil comes first, above 50 ohms the capacitor. For all others, draw the two sheets and look. Engineers have a printed chart with both families of circles on one sheet and do such problems with a pencil.

</details>

### Example 3: Off the usual path. The robot on a cable

An inspection robot drives round a chimney. Its power comes through a cable that is fixed on the far side of the yard, and the cable wraps itself around the chimney. After the work the robot must drive back the same number of turns, or it will tear the cable. With the chimney at 0, it has noted these places, in metres:

| place | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| z | 6 | 2 + 5i | −4 + 4i | −5 − 2i | 1 − 5i | 5 − i | 3 + 5i | −3 + 4i |

Work it before you open the rest.

<details class="check" markdown="1">
<summary>The rest of the example</summary>

**Asked.** By how many turns must the robot unwind?

**Plan.** The imaginary part of $$\ln z$$ is the angle. Take its change from the first place to the last.

**The wrong turn.** "The change of the logarithm is

$$\begin{aligned} \ln(-3 + 4i) - \ln 6 &= \ln\tfrac56 + i\,(2.214 - 0) \\[4pt] &= -0.182 + 2.214i \end{aligned}$$

2.214 radians are 126.9°, about a third of a turn. Drive back a third of a turn."

**How to notice.** Look at the list. The robot has been on the left side, below, on the right side, above, and on the left again. That is more than a third of a turn. A second sign: the straight pieces between the places add up to 43 metres. A third of a turn at this distance takes about 12.

**The way out.** The logarithm of the last place does not know the way. It gives the floor of the principal value. You must follow the ramp in steps so small that no full turn can hide. From one place to the next, take the change as the logarithm of the **quotient**, with its principal value:

| step | 1 → 2 | 2 → 3 | 3 → 4 | 4 → 5 | 5 → 6 | 6 → 7 | 7 → 8 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| turn | 68.2° | 66.8° | 66.8° | 79.5° | 67.4° | 70.3° | 67.8° |

For example, $$\tfrac{2 + 5i}{6}$$ has the angle 68.2°. The sum is 486.9°, and that is $$360° + 126.9°$$. The robot has made 1.35 turns, and it must drive back 1.35 turns.

{% include figure.html name="fcn-cable" caption="The way of the robot round the chimney. The first and the last place alone suggest a third of a turn. The seven small steps show one round more." %}

**Close.** The logarithm of the last place was not wrong. It was one of the many right values, but on the wrong floor. The difference is exactly 360°, as it must be.

And how dense must the places be? Suppose the robot had noted only every third place: 6, −5 − 2i, 3 + 5i. The true turns are 201.8° and 217.2°. But the principal value gives −158.2° and −142.8°, and the robot seems to have driven in the **other** direction. **Each step must be less than half a turn.** That is the same limit as in the MRI scanner of lesson 7.5.

</details>

## What people get wrong

1. **Sending the centre of a circle along with the circle.** Under $$\tfrac1z$$ a circle that misses 0 goes to a circle, but its centre does not go to the new centre. *How to notice:* take three points of the circle and check that the new centre has the same distance from all three.

2. **Believing that one logarithm is the logarithm.** A calculator returns the principal value. Your problem may need another floor. *How to notice:* ask what the angle means. If it has grown over time, a value between −180° and 180° is suspicious.

3. **Adding principal values without checking the turn.** $$\ln(z_1z_2) = \ln z_1 + \ln z_2$$ can be wrong by $$2\pi i$$. *How to notice:* compare the imaginary parts. If the sum lies outside −π to π, a full turn has to go.

4. **Forgetting the cut in a program.** Two pixels on both sides of the cut are neighbours in the ring and far apart in the strip. *How to notice:* move something across the cut and see what the program does.

5. **Expecting big shapes to stay in shape.** Only small shapes do. A long straight wall becomes a curve. *How to notice:* compare the number that multiplies small arrows at both ends of the shape. If it changes much, the shape is bent.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Where do $$z^2$$, $$\tfrac1z$$ and $$e^z$$ send these points?

- (a) 2 + i (leave out $$e^z$$)
- (b) −i
- (c) −1 + i (leave out $$e^z$$)
- (d) $$\ln 2 + i\,\tfrac\pi3$$ (only $$e^z$$)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$(2 + i)^2 = 4 + 4i - 1 = 3 + 4i$$. And $$\tfrac{1}{2 + i} = \tfrac{2 - i}{5} = 0.4 - 0.2i$$.

(b) $$(-i)^2 = -1$$. The reciprocal is $$\tfrac{1}{-i} = i$$. The exponential has the size $$e^0 = 1$$ and the angle −1 radian: $$\cos 1 - i\sin 1 = 0.540 - 0.841i$$.

(c) In polar form −1 + i is $$\sqrt2$$ at 135°. The square is 2 at 270°, so −2i. The reciprocal is $$\tfrac{1}{\sqrt2}$$ at −135°, so $$-0.5 - 0.5i$$.

(d) The size is $$e^{\ln 2} = 2$$ and the angle is 60°: $$1 + 1.732i$$.

**Check.** A number times its reciprocal must be 1. For (c): $$(-1 + i)(-0.5 - 0.5i) = 0.5 + 0.5i - 0.5i + 0.5 = 1$$.

**Answer:** (a) $$3 + 4i$$ and $$0.4 - 0.2i$$. (b) −1, i and $$0.540 - 0.841i$$. (c) −2i and $$-0.5 - 0.5i$$. (d) $$1 + 1.732i$$.

</details>

**2.** Give all logarithms of each number, and mark the principal value.

- (a) −1
- (b) i
- (c) −5
- (d) 1 + i
- (e) 1

<details class="check" markdown="1">
<summary>Solution</summary>

Each time the real part is ln of the size, and the imaginary part is the angle with any number of full turns.

(a) Size 1, angle π: $$i\,(\pi + 2\pi k)$$. Principal value $$i\pi$$.

(b) Size 1, angle $$\tfrac\pi2$$: $$i\left(\tfrac\pi2 + 2\pi k\right)$$. Principal value $$1.571i$$.

(c) Size 5, angle π: $$1.609 + i\,(\pi + 2\pi k)$$. Principal value $$1.609 + 3.142i$$.

(d) Size $$\sqrt2$$, angle $$\tfrac\pi4$$: $$0.347 + i\left(\tfrac\pi4 + 2\pi k\right)$$. Principal value $$0.347 + 0.785i$$. Note that $$\ln\sqrt2 = \tfrac12\ln 2$$.

(e) Size 1, angle 0: $$2\pi k\,i$$. Principal value 0. Even the number 1 has infinitely many logarithms, and only one of them is real.

**Check.** For (d): $$e^{0.347} = 1.414$$, and at 45° that is $$1 + i$$.

**Answer:** (a) $$i(\pi + 2\pi k)$$, principal $$i\pi$$. (b) $$i(\tfrac\pi2 + 2\pi k)$$, principal $$1.571i$$. (c) $$1.609 + i(\pi + 2\pi k)$$, principal $$1.609 + 3.142i$$. (d) $$0.347 + i(\tfrac\pi4 + 2\pi k)$$, principal $$0.347 + 0.785i$$. (e) $$2\pi k\,i$$, principal 0.

</details>

**3.** A slice of a ring contains all points with $$1 \leq \lvert z \rvert \leq 2$$ and an angle from 0° to 60°.

- (a) Describe and sketch what $$z^2$$, $$\tfrac1z$$ and $$\ln z$$ make of it.
- (b) Find the area of the slice and of all three images.
- (c) The slice has four right angles. What has become of them?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Ask for size and angle.

- $$z^2$$: sizes from 1 to 4, angles from 0° to 120°. A bigger slice, open twice as wide.
- $$\tfrac1z$$: sizes from ½ to 1, angles from −60° to 0°. A small slice below the axis. The outer edge has become the inner one.
- $$\ln z$$: real part from 0 to 0.693, imaginary part from 0 to 1.047. A rectangle.

{% include figure.html name="fcn-slice" caption="The slice and its three images, all in the same scale. The logarithm makes a rectangle of it." %}

(b) A slice with the angle φ has the area $$\tfrac{\varphi}{360°}\,\pi\,(R^2 - r^2)$$.

- the slice: $$\tfrac16\pi\,(4 - 1) = 1.571$$
- $$z^2$$: $$\tfrac13\pi\,(16 - 1) = 15.708$$
- $$\tfrac1z$$: $$\tfrac16\pi\left(1 - \tfrac14\right) = 0.393$$
- $$\ln z$$: $$0.693 \cdot 1.047 = 0.726$$

(c) They are still right angles, all twelve of them. None of the four corners lies at 0, so the number that multiplies small arrows is never 0.

**Check.** For $$z^2$$ the small arrows are enlarged by $$\lvert 2z \rvert$$, which is between 2 and 4 here. So areas grow by a factor between 4 and 16. The slice grew by 10.

**Answer:** (a) A slice with sizes 1 to 4 and angles 0° to 120°, a slice with sizes ½ to 1 and angles −60° to 0°, and a rectangle 0.693 by 1.047. (b) 1.571, then 15.708, 0.393 and 0.726. (c) They stay right angles.

</details>

**4.** What does $$\tfrac1z$$ make of

- (a) the upright line through 4,
- (b) the circle around 3 with the radius 1?

For (b), where does the centre 3 go, and is that the centre of the new circle?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A circle through 0. The point of the line that is closest to 0 is 4, and it becomes the farthest point ¼. So the circle goes from 0 to ¼. Its centre is ⅛ and its radius ⅛.

(b) The circle crosses the real axis at 2 and 4. These points go to ½ and ¼. The circle is symmetrical to the real axis, and so is its image. So ½ and ¼ are the ends of a diameter: the centre is ⅜ and the radius ⅛.

The old centre 3 goes to ⅓. That is not ⅜. The part of the disc near 0 is enlarged more than the far part, so the middle is no longer in the middle.

**Check.** A third point for (b): 3 + i goes to $$\tfrac{3 - i}{10} = 0.3 - 0.1i$$. Its distance from 0.375 is $$\sqrt{0.075^2 + 0.1^2} = 0.125$$. For (a), $$4 + 4i$$ goes to $$0.125 - 0.125i$$, at the distance 0.125 from ⅛.

**Answer:** (a) The circle with the centre ⅛ and the radius ⅛. (b) The circle with the centre ⅜ and the radius ⅛. The point 3 goes to ⅓, which is not the new centre.

</details>

**5.** Powers through the logarithm.

- (a) Find all values of $$(-8)^{1/3}$$. A computer answers $$1 + 1.732i$$. Is that wrong?
- (b) Find the principal value of $$2^i$$. What are its size and its angle in degrees?
- (c) Does $$2^i$$ have further values?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\ln(-8) = 2.079 + i\,(\pi + 2\pi k)$$. A third of it is $$0.693 + i\left(\tfrac\pi3 + \tfrac{2\pi k}{3}\right)$$. So the size is 2, and the angles are 60°, 180° and 300°:

$$1 + 1.732i, \qquad -2, \qquad 1 - 1.732i$$

The computer uses the principal value of the logarithm, k = 0, and gets the first one. It is not wrong. It is a cube root of −8. But if you expected −2, you need k = 1. That is why programs have a separate command for the real cube root.

(b) $$2^i = e^{i\ln 2} = e^{0.693i}$$. The size is 1 and the angle 0.693 radians, which is 39.7°. So $$2^i = 0.769 + 0.639i$$.

(c) Yes. The other logarithms of 2 are $$0.693 + 2\pi k\,i$$. Multiply by i: $$0.693i - 2\pi k$$. So the other values are $$e^{-2\pi k}\,(0.769 + 0.639i)$$. They all lie on one ray, with sizes like 0.0019, 1 and 535.

**Check.** For (a): $$(1 + 1.732i)^3$$ has the size 8 and the angle 180°.

**Answer:** (a) $$1 + 1.732i$$, −2 and $$1 - 1.732i$$. The computer returns the first and is right. (b) $$0.769 + 0.639i$$, size 1, angle 39.7°. (c) Infinitely many, $$e^{-2\pi k}$$ times this one.

</details>

### In the wild

**6.** For a hundred years engineers wanted a set of rods that turns a circular motion into an exactly straight one, without a rail. In 1864 the French officer Peaucellier found it. Two long rods of 50 centimetres start at a fixed point O. Their ends are A and B. Four short rods of 30 centimetres form a diamond A, P, B, Q. All joints can turn.

{% include figure.html name="fcn-linkage" caption="The rods of Peaucellier. O is fixed, and P is led round a circle through O. O, P and Q always lie on one line." %}

- (a) Why do O, P and Q lie on one line? Let M be the middle of the diamond. Show that $$OP \cdot OQ = 50^2 - 30^2 = 1600$$, however the rods stand.
- (b) Put O at 0 and call the two points p and q. Show that $$q = \tfrac{1600}{\overline{p}}$$.
- (c) P is led round a circle that passes through O, with a diameter of 32 centimetres along the real axis. Along which line does Q move?
- (d) Where is Q when P stands at the angle 20°, and at −30°?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The figure is symmetrical: O, P and Q have the same distance from A as from B, so all three lie on the line in the middle between A and B. On this line lies M as well, and AB is perpendicular to it. Call the distance AM = m, and PM = MQ = t. Then

$$OP \cdot OQ = (OM - t)(OM + t) = OM^2 - t^2$$

By Pythagoras, $$OM^2 = 50^2 - m^2$$ and $$t^2 = 30^2 - m^2$$. In the difference m disappears: $$2500 - 900 = 1600$$.

(b) q has the same angle as p, and its size is 1600 divided by the size of p. The number $$\tfrac1p$$ has the right size but the opposite angle. The mirror image puts that right: $$\tfrac{1}{\overline p}$$ has the size $$\tfrac{1}{\lvert p \rvert}$$ and the angle of p. **The rods calculate a reciprocal.**

(c) $$\tfrac1z$$ turns a line into a circle through 0, and it is its own reverse. So it turns a circle through 0 into a line. The circle meets the real axis at 32, and $$\tfrac{1600}{32} = 50$$. By symmetry the line is upright. Q moves on the upright line through 50.

(d) For P at the angle θ the circle gives $$\lvert p \rvert = 32\cos\theta$$ (lesson 6.13). At 20° that is 30.1, so $$\lvert q \rvert = 53.2$$ and $$q = 50 + 18.2i$$. At −30°, $$\lvert p \rvert = 27.7$$, $$\lvert q \rvert = 57.7$$ and $$q = 50 - 28.9i$$.

**Check.** The real part is 50 both times. In general it is $$\tfrac{1600}{32\cos\theta} \cdot \cos\theta = 50$$.

**Answer:** (a) The difference of two squares, $$OM^2 - t^2 = 2500 - 900$$. (b) Same angle, reciprocal size times 1600. (c) Along the upright line through 50. (d) At $$50 + 18.2i$$ and at $$50 - 28.9i$$.

</details>

**7.** A ship sails for days with a fixed course, always north-east, 45° from north. On a globe this path winds towards the pole. A map of the northern half of the Earth, seen from above the pole, places the point with the latitude φ and the longitude λ at

$$z = \tan\left(45° - \tfrac{\varphi}{2}\right)e^{i\lambda}$$

This map keeps angles. The equator is the circle with the radius 1, the pole is 0, and the meridians are rays.

- (a) Unroll this map with $$w = -\ln z$$. What do the meridians and the circles of latitude become? At which height do you find 60° north and 89° north, if the equator has the height 0?
- (b) Why must the path of the ship be a **straight line** on the unrolled map?
- (c) The ship starts on the equator at the longitude 0. At which longitude does it reach 60° north?
- (d) How often does it go round the pole until 89° north? And until the pole?
- (e) How long is the way to the pole, if the Earth has a radius of 6371 kilometres? Is there a contradiction to (d)?

{% include figure.html name="fcn-rhumb" caption="Left, the map from above the pole with the path of the ship. Right, the same path on the unrolled map. All angles are the same on both." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$-\ln z = -\ln\tan\left(45° - \tfrac\varphi2\right) - i\lambda$$. A meridian (λ fixed) becomes a straight line, and all meridians are parallel. A circle of latitude becomes a line at a right angle to them. As in the robot's strip, the real part is the height. The heights are $$-\ln\tan 15° = 1.317$$ for 60° and $$-\ln\tan 0.5° = 4.741$$ for 89°. The pole is infinitely high.

(b) The map from above keeps angles, and the logarithm keeps angles too. So on the unrolled map the ship crosses each meridian at 45°, as at sea. But there all meridians are parallel. A path that crosses parallel lines at always the same angle is straight.

(c) At 45° the ship goes as far to the east as to the north on this map. The height is 1.317, so the longitude is 1.317 radians, which is 75.5° east.

(d) Until 89° the longitude is 4.741 radians, and that is $$\tfrac{4.741}{2\pi} = 0.75$$ of a turn. Until the pole the height is infinite, so the ship goes round **infinitely often**.

(e) With the course 45°, each kilometre of the way brings $$\cos 45° = \tfrac{1}{\sqrt2}$$ kilometres to the north. From the equator to the pole it is a quarter of the circumference, $$\tfrac\pi2 \cdot 6371 = 10{,}008$$ kilometres. So the way has $$10{,}008 \cdot \sqrt2 = 14{,}153$$ kilometres. It is finite. There is no contradiction. After one full round only 34 kilometres are left, and after the second only 63 metres. On the map from above each round brings the ship $$e^{2\pi} = 535$$ times closer to the pole, and near the pole the globe is as good as flat. So the rounds shrink like a geometric series, and such a series can have a finite sum with infinitely many terms (lesson 5.4).

**Check.** To 60° the way is $$\tfrac{\pi}{3} \cdot 6371 \cdot \sqrt2 = 9435$$ kilometres, two thirds of the whole. That fits, because 60 is two thirds of 90.

The unrolled map is the one that Gerardus Mercator published in 1569. Sailors loved it for exactly the property in (b): draw a straight line, read the angle, and keep it.

**Answer:** (a) Parallel lines at right angles to each other, with the heights 1.317 and 4.741. (b) It crosses parallel lines at a fixed angle. (c) 75.5° east. (d) 0.75 of a turn until 89°, and infinitely often until the pole. (e) 14,153 kilometres. No, the rounds become shorter and shorter.

</details>

**8.** A wing from a circle. Long before computers, engineers calculated wings with the function

$$w = z + \frac1z$$

They knew how air flows round a circle, and this function carries the circle, together with the flow, to the outline of a wing.

- (a) What becomes of the circle with the radius 1 around 0?
- (b) What becomes of the circle with the radius 1.25 around 0?
- (c) By which number is a small arrow at z multiplied? At which two places is it 0?
- (d) Take a circle that passes through 1 and has its centre at $$-0.1 + 0.1i$$. Its image is a wing with a rounded nose and a **sharp** tail. Show that $$w - 2 = \tfrac{(z - 1)^2}{z}$$, and explain the sharp tail with it.

{% include figure.html name="fcn-wing" caption="Left, three circles. Right, what z + 1/z makes of them: a flat plate, an ellipse, and a wing with a sharp tail at 2." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With $$z = e^{i\theta}$$ the reciprocal is $$e^{-i\theta}$$, and the sum is $$2\cos\theta$$ (lesson 7.7). So the circle is pressed flat onto the real axis, from −2 to 2.

(b) $$1.25\,e^{i\theta} + 0.8\,e^{-i\theta} = 2.05\cos\theta + 0.45\,i\sin\theta$$. That is an ellipse with the half axes 2.05 and 0.45.

(c) Add the numbers of the two parts: z itself gives 1, and $$\tfrac1z$$ gives $$-\tfrac{1}{z^2}$$. Together $$1 - \tfrac{1}{z^2}$$. It is 0 for z = 1 and z = −1.

(d) $$z + \tfrac1z - 2 = \tfrac{z^2 - 2z + 1}{z} = \tfrac{(z - 1)^2}{z}$$.

Near z = 1 the denominator is about 1, so $$w - 2 \approx (z - 1)^2$$. A square doubles angles. The circle passes smoothly through 1. So its two ends leave the point 1 in opposite directions, 180° apart. In the image they are 360° apart, and that is the same direction. Both edges of the wing leave the tail side by side. That is a sharp edge.

At −1 nothing sharp appears, because this circle does not pass through −1. It lies a little inside. That is why the nose is round.

**Check.** The circle in (d) has the radius $$\lvert 1.1 - 0.1i \rvert = 1.105$$. Its lowest and highest points lead to different heights above and below, so the wing is curved. For example, $$z = -0.1 + 1.205i$$ goes to $$-0.168 + 0.380i$$, and $$z = -0.1 - 1.005i$$ goes to $$-0.198 - 0.019i$$.

**Answer:** (a) The line from −2 to 2, covered twice. (b) An ellipse with the half axes 2.05 and 0.45. (c) $$1 - \tfrac{1}{z^2}$$, which is 0 at 1 and −1. (d) At the tail the map is nearly a square, it doubles the 180° to 360°, and both edges point the same way.

</details>

**9.** Why can you not read out of the corner of your eye? What you see is laid out on the back of your brain like a map. For one half of the field of view, a common model of this map is

$$w = 17.3\,\ln\frac{z + 0.75}{0.75} \text{ millimetres}$$

Here z is the place in the field of view, in degrees from the point you are looking at. (The numbers come from Horton and Hoyt, 1991.)

- (a) By which number is a small arrow at z multiplied? How many millimetres of brain does one degree get at the centre, at 10° and at 20° to the side?
- (b) You can just read a letter of 0.1° at the centre. How large must a letter at 10° be to cover as many millimetres on the brain?
- (c) The field of view reaches about 90° to the side. How many millimetres of the map belong to the first 3 degrees, and how many to all 90?
- (d) A logarithm has a cut. Why is that no problem here?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac{17.3}{z + 0.75}$$ millimetres per degree, for this reason: a small arrow h at z becomes $$\tfrac{h}{0.75}$$ inside the logarithm. The logarithm divides it by the number that stands there, $$\tfrac{z + 0.75}{0.75}$$. The 0.75 cancels, and the factor 17.3 comes on top. At the centre $$\tfrac{17.3}{0.75} = 23.1$$, at 10° $$\tfrac{17.3}{10.75} = 1.61$$, at 20° $$\tfrac{17.3}{20.75} = 0.83$$.

(b) The letter at the centre covers $$0.1 \cdot 23.1 = 2.31$$ millimetres. At 10° that needs $$\tfrac{2.31}{1.61} = 1.43$$ degrees. The letter must be 14 times as large.

(c) $$17.3\ln\tfrac{3.75}{0.75} = 17.3\ln 5 = 27.8$$ millimetres for the first 3 degrees, and $$17.3\ln 121 = 83.0$$ for all 90. The first thirtieth of the way gets a third of the map.

(d) Each half of the brain sees only one half of the field of view. So the angle of z lies between −90° and 90°, and nothing can walk round zero. The cut lies in the other half, and that is the business of the other side of the brain.

**Check.** For (b) in one step: $$\tfrac{10.75}{0.75} = 14.3$$, and $$14.3 \cdot 0.1 = 1.43$$.

**Answer:** (a) $$\tfrac{17.3}{z + 0.75}$$, so 23.1, 1.61 and 0.83 mm. (b) 1.43 degrees. (c) 27.8 mm and 83.0 mm. (d) Only angles from −90° to 90° occur, so nothing crosses the cut.

</details>

**10.** Find the mistake. In 1712 Leibniz and Johann Bernoulli began to argue about the logarithms of negative numbers. Bernoulli reasoned like this:

"$$(-x)^2 = x^2$$. So $$\ln\left((-x)^2\right) = \ln\left(x^2\right)$$. So $$2\ln(-x) = 2\ln x$$. So $$\ln(-x) = \ln x$$."

- (a) Test the last line with x = 1.
- (b) Which step is wrong?
- (c) Write all values of $$2\ln(-1)$$ and all values of $$\ln\left((-1)^2\right)$$. How do the two lists fit together?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) It would say $$\ln(-1) = \ln 1 = 0$$. But $$e^0 = 1$$ and not −1. So the last line is false.

(b) The step from $$\ln\left((-x)^2\right)$$ to $$2\ln(-x)$$. The equation $$\ln(z^2) = 2\ln z$$ is only true up to a full turn. $$z^2$$ has forgotten whether it came from x or from −x. No later step can bring that back.

(c) $$\ln(-1) = i\,(\pi + 2\pi k)$$, so $$2\ln(-1) = i\,(2\pi + 4\pi k)$$: the values $$\dots, -2\pi i, 2\pi i, 6\pi i, \dots$$

$$\ln\left((-1)^2\right) = \ln 1 = 2\pi k\,i$$: the values $$\dots, -2\pi i, 0, 2\pi i, 4\pi i, \dots$$

Each value of the first list stands in the second, but the second has more. In the same way $$2\ln 1$$ has the values $$4\pi k\,i$$, and these are exactly the others. So $$\ln 1$$ is shared: one half of its values comes from −1 and the other half from 1. Bernoulli's two sides were two different halves.

**Check.** In principal values: $$2\ln(-1) = 2\pi i$$ and $$\ln 1 = 0$$. They differ by one full turn.

Leonhard Euler settled the argument in the 1740s with the discovery that every number has infinitely many logarithms.

**Answer:** (a) It gives $$\ln(-1) = 0$$, which is false because $$e^0 = 1$$. (b) $$\ln(z^2) = 2\ln z$$ holds only up to a full turn. (c) $$2\ln(-1)$$ has the values $$2\pi i + 4\pi k\,i$$, and $$\ln 1$$ has all $$2\pi k\,i$$. The first list is half of the second.

</details>

### Stretch

**11.** Look at $$f(z) = \sqrt{z^2 - 1}$$. Start at z = 2 with the value $$\sqrt3$$, and let the root follow without a jump.

- (a) Write $$z^2 - 1 = (z - 1)(z + 1)$$. How does the angle of f(z) depend on the two arrows from 1 and from −1 to z?
- (b) What is f when you return to 2 after one round about 1 alone? After one round about both places?
- (c) Where can the cut lie, so that f has one clear value everywhere else? Must it reach to infinity?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The angle of a product is the sum of the angles, and the root halves it. If α is the angle of the arrow $$z - 1$$ and β that of $$z + 1$$, then f has the angle $$\tfrac{\alpha + \beta}{2}$$.

(b) One round about 1 alone: α grows by 360°, and β goes to and fro and comes back to its start. So the angle of f grows by 180°, and f arrives with $$-\sqrt3$$.

One round about both: α and β both grow by 360°. The angle of f grows by 360°, and f comes back with $$\sqrt3$$.

(c) Only walks that go round **one** of the two places make trouble. So it is enough to forbid those. A cut from −1 to 1 does it. Outside of this line, every closed walk goes round both or round none. The cut need not reach to infinity. For the logarithm it had to, because there was only one place to walk round.

**Check.** On the cut itself, say at z = 0, $$z^2 - 1 = -1$$. Coming from above, f is i, and coming from below, it is −i. The two sides of the cut do not fit together, as it must be.

**Answer:** (a) It is half the sum of the two angles. (b) $$-\sqrt3$$ after a round about 1 alone, $$\sqrt3$$ after a round about both. (c) From −1 to 1. It need not reach to infinity.

</details>

**12.** A picture inside itself. In 1956 M. C. Escher drew a man in a gallery who looks at a picture of a town, and in the town stands the gallery with the man in it. The drawing twists around a white spot in the middle. In 2003 the mathematicians Bart de Smit and Hendrik Lenstra found out what belongs there.

Begin with an ordinary, straight picture that contains itself, 256 times smaller. So it looks the same after an enlargement by 256 about 0.

- (a) Take the logarithm of the straight picture. By which two shifts can you move the new sheet without changing it?
- (b) Escher wanted that one walk round the centre **also** leads into the smaller picture. The trick: multiply the sheet by a number α that turns and stretches it so that the arrow $$\ln 256 + 2\pi i$$ becomes $$2\pi i$$. Find α.
- (c) Then take the exponential. In total that is $$z^\alpha$$. Where does the shift $$\ln 256$$ go now? Use it to find by how much Escher's picture is turned and enlarged when it repeats itself.

{% include figure.html name="fcn-escher" caption="Left, a straight picture that contains itself. Each thick frame is 16 times smaller than the one before. (With 256 only one would fit in.) Right, what z to the power α makes of it. Follow the thick line once round, and you arrive in the next smaller thick frame." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) An enlargement by 256 adds $$\ln 256 = 5.545$$ to the logarithm. A full turn adds $$2\pi i$$. Both leave the picture as it is. So the new sheet repeats like a wallpaper, to the right after 5.545 and upwards after 6.283.

(b) $$\alpha = \dfrac{2\pi i}{\ln 256 + 2\pi i} = \dfrac{6.283i}{5.545 + 6.283i}$$. Multiply by the mirror image of the denominator:

$$\begin{aligned} \alpha &= \frac{6.283i\,(5.545 - 6.283i)}{5.545^2 + 6.283^2} \\[4pt] &= \frac{39.48 + 34.84i}{70.23} \\[4pt] &= 0.562 + 0.496i \end{aligned}$$

(c) The shift $$\ln 256$$ becomes $$\alpha \cdot 5.545 = 3.117 + 2.751i$$. The new sheet repeats after this shift. The exponential turns a shift into a multiplication:

$$e^{3.117 + 2.751i} = 22.58\,e^{i\,157.6°}$$

So Escher's picture contains itself, 22.58 times smaller and turned by 157.6°. These are the numbers that de Smit and Lenstra published. In the white spot belongs the whole picture once more, small and turned.

**Check.** The other shift: $$\alpha\,(5.545 + 6.283i)$$ must be $$2\pi i$$. With the rounded α: $$0.562 \cdot 5.545 - 0.496 \cdot 6.283 = 0.00$$ and $$0.562 \cdot 6.283 + 0.496 \cdot 5.545 = 6.28$$. So a full turn on the new picture is a full turn **and** one step of 256 on the old one. That is what Escher wanted.

Why does it look so natural? Because the logarithm, the multiplication and the exponential all keep small shapes. The windows and the ships in the harbour stay in shape, although the whole gallery is twisted.

**Answer:** (a) By $$\ln 256 = 5.545$$ and by $$2\pi i$$. (b) $$\alpha = 0.562 + 0.496i$$. (c) To $$3.117 + 2.751i$$, so the picture repeats itself 22.58 times smaller and turned by 157.6°.

</details>

**13.** Prove that $$\tfrac1z$$ turns every circle and every line into a circle or a line.

- (a) Show that every circle and every line has an equation of the form $$A\,\lvert z \rvert^2 + 2\,\text{Re}(\overline{B}\,z) + C = 0$$ with real numbers A and C and a complex number B.
- (b) Put $$z = \tfrac1w$$ into it, and bring it into the same form.
- (c) When does a circle become a line, and when does a line stay a line?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A circle with the centre m and the radius r is $$\lvert z - m \rvert^2 = r^2$$. Multiply out as in lesson 7.3:

$$\lvert z \rvert^2 - 2\,\text{Re}(\overline{m}\,z) + \lvert m \rvert^2 - r^2 = 0$$

That is the form with A = 1, B = −m and $$C = \lvert m \rvert^2 - r^2$$. For a line, write $$z = x + iy$$ and $$B = b_1 + b_2i$$. Then $$\text{Re}(\overline{B}\,z) = b_1x + b_2y$$. So with A = 0 the equation is $$2b_1x + 2b_2y + C = 0$$, and every line has such an equation.

(b) With $$z = \tfrac1w$$ the size is $$\lvert z \rvert^2 = \tfrac{1}{\lvert w \rvert^2}$$. Multiply the whole equation by $$\lvert w \rvert^2 = w\,\overline{w}$$:

$$A + 2\,\text{Re}(\overline{B}\,\overline{w}) + C\,\lvert w \rvert^2 = 0$$

$$\overline{B}\,\overline{w}$$ is the mirror image of $$B\,w$$ and has the same real part. So

$$C\,\lvert w \rvert^2 + 2\,\text{Re}(B\,w) + A = 0$$

It is the same form. A and C have changed places, and B has become its mirror image.

Is every equation of this form a circle or a line? Not quite: $$\lvert z \rvert^2 + 1 = 0$$ has no solution. If A is not 0, divide by it and complete the square:

$$\left\lvert z + \frac BA \right\rvert^2 = \frac{\lvert B \rvert^2 - AC}{A^2}$$

That is a circle if $$\lvert B \rvert^2 - AC$$ is positive. For the circle in (a) this number is $$r^2$$, and for a line it is $$\lvert B \rvert^2$$, so it is positive at the start. In (b) it does not change, because A and C only change places. So the new equation is a circle or a line as well.

(c) The new equation is a line if its first number is 0, so if C = 0. Then z = 0 satisfies the old equation: the old figure goes through 0. So a circle through 0 becomes a line. A line stays a line if A = 0 and C = 0, so if it goes through 0. All others become circles.

**Check.** The upright line through 1 is $$2x - 2 = 0$$, so A = 0, B = 1, C = −2. The result is $$-2\lvert w \rvert^2 + 2\,\text{Re}\,w = 0$$, or $$\lvert w \rvert^2 = \text{Re}\,w$$. The point ½ + ½i satisfies it: ½ = ½. That is the circle of Step 3.

**Answer:** (a) Circles have A = 1, B = −m, $$C = \lvert m \rvert^2 - r^2$$. Lines have A = 0. (b) $$C\,\lvert w \rvert^2 + 2\,\text{Re}(Bw) + A = 0$$. (c) A circle becomes a line if it goes through 0, and a line stays a line if it goes through 0.

</details>

## In a paper

C. Esteves, C. Allen-Blanchette, X. Zhou and K. Daniilidis, "Polar Transformer Networks", *International Conference on Learning Representations*, 2018.

A network that reads handwritten digits slides small windows over the picture. If the digit moves to the right, everything the windows report moves to the right too, and the network copes easily. But if the digit is **turned** or **enlarged**, the windows see something new. For them, a 4 lying on its side is a different sign.

The authors ask: is there a way to lay out the picture so that turning and enlarging also become mere shifts? You have the answer. With $$w = \ln z$$, a multiplication by $$m = s\,e^{i\varphi}$$ becomes an addition:

$$\ln(m\,z) = \ln z + \ln s + i\varphi$$

An enlargement by s shifts the sheet by $$\ln s$$ in one direction, and a turn by φ shifts it by φ in the other. In the words of the paper:

> In the log-polar representation, rotations around the origin become vertical shifts, and dilations around the origin become horizontal shifts.

("Log-polar" is the engineers' name for our sheet of $$\ln z$$. A dilation is an enlargement.) So the network first looks for the centre of the digit, then takes the logarithm around it, and then lets the ordinary windows slide.

**Do it by hand: read the formula.** In equations (9) and (10) the paper says where to look in the picture for the point in column x and row y of the new sheet. In our notation, with W columns, H rows and the greatest distance r:

$$\text{distance} = r^{\,x/W}, \qquad \text{angle} = \frac{2\pi y}{H}$$

A power with x in the exponent: this is the exponential, backwards as in Example 1. In one of the tests the pictures have 96 by 96 pixels. Let the new sheet have the same size. The paper takes r as half of the diagonal, so $$r = 48\sqrt2 = 67.9$$ and $$\ln r = 4.218$$.

| column x | 0 | 24 | 48 | 72 | 96 |
| --- | --- | --- | --- | --- | --- |
| distance in pixels | 1 | 2.87 | 8.24 | 23.6 | 67.9 |

Look at column 48. **Half of the new sheet shows what lies within 8 pixels of the centre.** That is about 2% of the picture. If the network misses the centre of the digit, half of the sheet is filled with something unimportant. So it is no surprise that the authors take so much trouble to find the centre.

**Do it by hand: test two sentences.** Below Figure 4 the authors write that a turn by 180° "results in a half-height vertical shift" and that an enlargement by 2.4 gives a shift to the right. How far?

- The turn: $$96 \cdot \tfrac{180}{360} = 48$$ rows. That is half the height, as they say.
- The enlargement: $$x = \tfrac{W\,\ln(\text{distance})}{\ln r}$$, so the shift is $$\tfrac{96 \cdot \ln 2.4}{4.218} = 19.9$$ columns.

What is pushed out on the right by these 20 columns is lost. What is pushed out at the top is **not** lost. It belongs at the bottom, because the top row and the bottom row lie on both sides of the cut. The authors know this, and they let the windows look round the edge ("wrap-around padding"). In their Table 5 they switch this off as a test. The error rises from 1.12% to 1.31%. The cut of Step 7 has a price, and here you can read it in per cent.

{% include figure.html name="fcn-paper" caption="Left, an arrow, and the same arrow turned by 90 degrees and enlarged 2.4 times. Right, both on the sheet of the logarithm: the angle goes up, the logarithm to the right. The turn and the enlargement have become a shift." %}

**Read closely: do small shapes keep their form here?** One unit of the logarithm covers $$\tfrac{96}{4.218} = 22.8$$ columns, but one radian covers only $$\tfrac{96}{2\pi} = 15.3$$ rows. The two scales are not the same. So a small round spot becomes an egg, 1.49 times as wide as high. The programmer of our robot would be unhappy. The network does not mind: every spot becomes the same kind of egg, wherever it is, and a shift remains a shift. **Which property you need depends on what you want to do.** Whoever wants round things to stay round must choose H and W so that $$\tfrac{W}{\ln r} = \tfrac{H}{2\pi}$$.

**And a footnote.** In mathematics, a collection of moves is called a **group** if two moves one after the other are again a move of the collection, and if every move can be undone by one. A footnote on page 5 says that turning together with enlarging "is not a group because the dilation ξ is not compact". Test it with this stage. A turn with an enlargement is the multiplication by a number that is not 0. Two of them, one after the other, are again such a multiplication. Each is undone by the reciprocal. So they **are** a group. "Not compact" means something else: an enlargement can go on for ever and never comes back to its start, as a turn does. That is the reason why the sheet closes from top to bottom but not from left to right.

## In code

Optional. Nothing later depends on it.

The program unrolls the robot's ring in both ways. The picture is not a file but a function: `ring(z)` says which of three round clocks covers the place z. The clocks have a diameter of 30 pixels. For each pixel of the strip the program goes backwards into the ring, as in Example 1. Then it measures the clocks.

```python
import cmath
import math

INNER, OUTER, WIDTH = 100, 270, 1200
CLOCKS = {"A": cmath.rect(120, 0.8), "B": cmath.rect(185, 2.5),
          "C": cmath.rect(250, 5.0)}


def ring(z):
    """The clock at this place of the camera picture, or a dot."""
    for name, centre in CLOCKS.items():
        if abs(z - centre) < 15:
            return name
    return "."


def plain(across, up, height):
    """Distance straight up, angle across."""
    r = INNER + (OUTER - INNER) * up / height
    return cmath.rect(r, 2 * math.pi * across / WIDTH)


def by_log(across, up, height):
    """The logarithm of the distance up, angle across."""
    w = complex(up, across) * 2 * math.pi / WIDTH
    return INNER * cmath.exp(w)


def unroll(where, height):
    """For each pixel of the strip, look up the ring. Backwards!"""
    return [[ring(where(a, u, height)) for a in range(WIDTH)]
            for u in range(height)]


def measure(strip, name):
    rows = [row for row in strip if name in row]
    wide = max(row.count(name) for row in rows)
    return wide, len(rows)


if __name__ == "__main__":
    good = round(WIDTH / (2 * math.pi) * math.log(OUTER / INNER))
    for title, where, height in (("plain strip", plain, OUTER - INNER),
                                 ("logarithm", by_log, good)):
        strip = unroll(where, height)
        print(f"{title}, {WIDTH} by {height} pixels")
        for name in CLOCKS:
            wide, high = measure(strip, name)
            print(f"   clock {name}: {wide:3} wide {high:3} high,"
                  f" ratio {wide / high:.2f}")
```

```text
plain strip, 1200 by 170 pixels
   clock A:  48 wide  29 high, ratio 1.66
   clock B:  31 wide  29 high, ratio 1.07
   clock C:  23 wide  29 high, ratio 0.79
logarithm, 1200 by 190 pixels
   clock A:  48 wide  48 high, ratio 1.00
   clock B:  31 wide  31 high, ratio 1.00
   clock C:  23 wide  23 high, ratio 1.00
```

In the function `by_log` one line does the whole work: `cmath.exp`. The plain strip needs a height of its own choice. The logarithm dictates it, 190 pixels.

**Your turn.** Bring the robot of Example 3 home. Write a function `follow(places)` that adds up the logarithms of the quotients of neighbouring places. Print the number of turns. Then use only every second place, and only every third (always with the last one), and compare. Which result is wrong, and why?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def follow(places):
    """The logarithm, followed along the way in small steps."""
    total = 0
    for old, new in zip(places, places[1:]):
        total += cmath.log(new / old)
    return total


way = [6, 2 + 5j, -4 + 4j, -5 - 2j, 1 - 5j, 5 - 1j, 3 + 5j, -3 + 4j]
print(f"ends only: {cmath.log(way[-1] / way[0]).imag / 2 / math.pi:.3f}")
for every in (1, 2, 3):
    used = way[::every]
    if used[-1] != way[-1]:
        used.append(way[-1])
    turns = follow(used).imag / (2 * math.pi)
    print(f"every {every}: {turns:7.3f} turns")
```

```text
ends only: 0.352
every 1:   1.352 turns
every 2:   1.352 turns
every 3:  -0.648 turns
```

The first line uses only the two ends and misses a full turn. With all places the answer is 1.352 turns. With every second place the steps are between 135° and 147°, and with the last one 67.8°. All are below 180°, so the count is still right. With every third place two steps are longer than half a turn. The principal value takes the short way round, and the robot seems to drive backwards.

</details>
