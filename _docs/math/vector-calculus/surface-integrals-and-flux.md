---
title: "Surface Integrals and Flux"
description: "A research boat tows a net through the sea and finds 18,400 tiny animals in the jar at its end. How many live in a cubic metre? For that you must know how much water went through the net, although its ring leaned over and its cloth is bent in every direction. In this lesson you learn to count what passes through any surface: water through a net, sunlight through a plastic roof, warm air through an open door, blood through a leaking heart valve. You find out when the shape of the surface does not matter at all, and how much of the sky a thing covers. The paper is the one that explained to computers how light fills a room."
level: Advanced
time: 5 h
math: true
prereqs:
  - /math/vector-calculus/divergence-curl-and-the-laplacian/
  - /math/multivariable-calculus/changing-variables/
  - /math/linear-algebra/lines-planes-and-the-cross-product/
next:
  - /math/vector-calculus/the-integral-theorems/
---

## The problem

How many copepods live in a bay? They are relatives of the crabs, a millimetre long, and nearly everything in the sea eats them or eats somebody who does. Nobody can count them from above. So a small research boat tows a net: a steel ring with an opening of a quarter of a square metre, and behind it a long bag of very fine cloth that ends in a jar. The water goes through the cloth, and the animals do not.

The boat tows the net for 8 minutes at 1 metre a second. Then the jar is emptied and counted: 18,400 copepods.

{% include figure.html name="bk-net" caption="The net behind the boat. The rope pulls it upwards at a slant, and so the ring does not stand upright in the water. The cloth of the bag is much larger than the opening." %}

The report needs the number *per cubic metre*. So how much water has gone through the net? A first try is quick. In 8 minutes the net has moved 480 metres. A ring of 0.25 square metres that moves 480 metres sweeps out 0.25 · 480 = 120 cubic metres. That would be 153 animals in each.

But a camera on the net shows two things that disturb this.

- The ring leans over by 40 degrees. Does less water go through it now? How much less?
- The water does not leave through the ring. It leaves through the *cloth*. The cloth measures 3 square metres, twelve times as much as the opening, and each spot of it points in another direction. Should we not count there?
- If both ways of counting are right, they must give the same number. Why should they? And is that always so?

Lesson 16.2 added up a field along a path. Now we add up a field over a surface. It is the same kind of thinking, with one new difficulty: a path has a direction, and a piece of cloth has *two sides*.

## Building the idea

### Step 1: A flow counts only across

Hold a flat ring with the area A into a stream of water that has the speed v everywhere. How much goes through in one second?

If the ring faces the stream, the water that passes in one second is a straight column. Its base is A and its length is v. So it is A · v.

Now lean the ring over by the angle θ. The water that passes in one second is a *slanted* column. Its base is still A, and its slanted edge is still v. But you know from the last lesson what happens to a stack of paper that is pushed sideways: it keeps its volume. What counts is the base times the height *at right angles to the base*, and this height is v cos θ.

{% include figure.html name="bk-slant" caption="The water that passes through a ring in one second, seen from the side. If the ring leans over, the column has the same base and the same edge, but it is lower. If the ring lies along the stream, nothing passes." %}

So the amount per second is

$$\text{flow} = A\,v\cos\theta$$

With θ = 90° the ring lies along the stream, and the water slides past. Nothing goes through, however fast it is.

Give the ring an arrow **n** of length 1 that stands at a right angle to it. This is the *unit normal* of lesson 12.3. The velocity is an arrow too, call it **F**. Then v cos θ is the dot product:

$$\text{flow} = (\mathbf F\cdot\mathbf n)\,A$$

In lesson 16.2 a push counted only *along* the way. Here it is the other way round: a flow counts only *across* the surface. What goes along the surface does not go through it.

This amount per second is called the **flux** of **F** through the surface. *Flux* is the Latin word for flow, and nothing more is behind it.

The net is solved for the moment. The flow through the ring is

$$0.25\cdot 1\cdot\cos 40^\circ = 0.1915$$

cubic metres a second. In 480 seconds that is 91.9 cubic metres, and not 120. So there are 18,400/91.9 = 200 animals in a cubic metre, and not 153. The leaning ring would have made the sea look nearly a quarter emptier than it is.

**What the arrows can stand for.** For water **F** is a velocity, and the flux is a volume per second. But anything that flows has such a field. If a cubic metre holds c things and they all move with the velocity **v**, then **F** = c**v** says how many pass per second through one square metre *that faces them*. Rain is grams per second and square metre. Sunlight and heat are watts per square metre. The flux is then in grams per second, or in watts. Read each time what one square metre of **F** means: it is always a square metre that faces the flow.

### Step 2: An area is an arrow

There is a second way to read (**F** · **n**)A. Pull the area to the normal, and make *one* arrow out of the two:

$$\mathbf A = A\,\mathbf n,\qquad \text{flow} = \mathbf F\cdot\mathbf A$$

The length of this arrow says how large the piece is, and its direction says where it looks. We call it the **area arrow**. (Books say *vector area*.) For us an area is now an arrow, just as a step on a path was one.

You already have a machine that makes such arrows. If **a** and **b** are two sides of a parallelogram, then **a** × **b** stands at a right angle to both, and its length is the area (lesson 12.3). Nothing needs to be measured, no angle and no height.

*Example.* A sun sail is stretched over a terrace. It is a triangle, fixed at three hooks. From the first hook to the two others lead the arrows **a** = (4, 0, 1) and **b** = (0, 3, 2), in metres, with z upwards. Then

$$\begin{aligned} \mathbf a&\times\mathbf b \\[4pt] &= (0\cdot2 - 1\cdot3,\ 1\cdot0 - 4\cdot2,\ 4\cdot3 - 0) \\[4pt] &= (-3,\ -8,\ 12) \end{aligned}$$

A triangle is half of a parallelogram, so **A** = (−1.5, −4, 6). The sail measures √(1.5² + 4² + 6²) = 7.37 square metres. Now it rains, straight down, 2 grams a second on each square metre of flat ground: **F** = (0, 0, −2). The sail collects

$$\mathbf F\cdot\mathbf A = -2\cdot 6 = -12$$

So 12 grams a second. The minus sign says that the rain goes through the area *against* our arrow, which points up.

{% include figure.html name="bk-sail" caption="The sail, its area arrow, and its shadow on the terrace when the light comes straight from above. The upper part of the area arrow is the area of the shadow." %}

Look at the 6. It is the upper part of the arrow **A**, and it is also the area of the shadow that the sail throws when the Sun is straight above it: half of 4 times 3. That is no accident. *Each part of an area arrow is the area of a shadow.* The rain does not care how steep the sail is. It cares about the shadow.

**Two sides.** The sail has an upper side and a lower side, and **b** × **a** would have given the opposite arrow. Neither of them is wrong. You must choose which direction counts as "through", and say it. If you choose the other one, the flux changes its sign and nothing else. For a surface that closes round a space, like a balloon or a box, there is a rule that everybody follows: the arrows point **outwards**. Then a positive flux means that more goes out than in.

**All arrows of a closed box cancel.** The front of a box has the arrow A to the front, and the back has the same A to the back. The same holds for the two other pairs. The sum of all six area arrows is 0. So in a stream that is the same everywhere the total flux through the box is **F** · **0** = 0. What comes in goes out. Remember this, we need it in Step 5.

### Step 3: A flow that is not the same everywhere

Now let **F** change from place to place. You know the answer by now, since we have done this for areas, for masses and for paths: cut the surface into pieces so small that on each piece **F** is nearly the same, and add up.

$$\text{flux} = \iint_S \mathbf F\cdot\mathbf n\,dA$$

This is a **surface integral**. The S below it is the name of the surface, and **n** dA is the area arrow of a small piece. Many books write it as d**A** or d**S**.

The first example is in the plane. There a "surface" is a line, and a piece of it has a length in place of an area. A small spring stands in the middle of a shallow pool and lets water out evenly in all directions. One metre to its right a straight wall stands across the view. It is 2 metres long, and the spring faces its middle. Which share of the water reaches the wall?

{% include figure.html name="bk-wall" caption="A spring and a wall, seen from above. The water arrives at a right angle in the middle of the wall and at a slant near its ends." %}

The field is (x, y)/r², times some number that depends on the spring. Take this number to be 1. Then through every ring round the spring there flows (1/r) · 2πr = 2π, all of the water (lesson 16.1). On the wall x = 1, and the arrow **n** points to the right. So **F** · **n** is only the first part of the field:

$$\mathbf F\cdot\mathbf n = \frac{x}{x^2 + y^2} = \frac{1}{1 + y^2}$$

In the middle of the wall this is 1. At the ends it is only ½, for two reasons: the water has come further, and it comes at a slant. Add up over the wall:

$$\int_{-1}^{1}\frac{dy}{1+y^2} = \arctan 1 - \arctan(-1) = \frac\pi2$$

That is a quarter of 2π. **A quarter of the water reaches the wall.**

Is there an easier way to see this? Yes. Stand on the spring and look at the wall. Its ends are at 45° to the left and to the right. The wall fills 90° of your view, and that is a quarter of a full turn. The water leaves evenly in all directions, so it gets a quarter of the water. The integral has done nothing but measure an *angle*. We come back to this in Step 7, in space.

### Step 4: Bent surfaces

For a bent piece of cloth we need to say where each of its points is. That takes two numbers, as on a map. Call them u and v. For each pair the function **r**(u, v) gives a place in space. If u and v run through their range, **r** runs through the whole surface.

{% include figure.html name="bk-patch" caption="A map with the two numbers u and v, and the surface that it describes. A small rectangle of the map becomes a small slanted piece of the surface. Its sides are two arrows, and their cross product is its area arrow." %}

Take a small step du on the map. On the surface you move by the arrow $$\mathbf r_u\,du$$, where $$\mathbf r_u$$ is the derivative of **r** for u, with v held fixed. A small step dv moves you by $$\mathbf r_v\,dv$$. The two arrows are the sides of a small parallelogram, and by Step 2 its area arrow is

$$\mathbf n\,dA = (\mathbf r_u\times\mathbf r_v)\,du\,dv$$

That is all. It is a recipe with four moves:

1. **Describe.** Write down **r**(u, v) and the range of u and v. The range must cover the surface once, and not twice.
2. **Cross.** Find $$\mathbf r_u$$, $$\mathbf r_v$$ and their cross product.
3. **Look at the side.** Put in one place. Does the arrow point to the side that you want? If not, turn all signs.
4. **Add up.** Put **r**(u, v) into the field, take the dot product, and integrate over u and v.

There is no square root in it. The length of the arrow is never needed on its own.

*Try it on a dome*, half of a sphere with the radius R that stands on a round floor. Let u be the angle from the top and v the direction of the compass:

$$\mathbf r = (R\sin u\cos v,\ R\sin u\sin v,\ R\cos u)$$

with u from 0 to π/2 and v from 0 to 2π. The two derivatives are

$$\begin{aligned} \mathbf r_u &= R\,(\cos u\cos v,\ \cos u\sin v,\ -\sin u) \\[4pt] \mathbf r_v &= R\,(-\sin u\sin v,\ \sin u\cos v,\ 0) \end{aligned}$$

and their cross product is

$$\begin{aligned} \mathbf r_u&\times\mathbf r_v = R^2\sin u \\[4pt] &\cdot(\sin u\cos v,\ \sin u\sin v,\ \cos u) \end{aligned}$$

Look at it for a moment. In the brackets stands the pure direction "straight out from the middle", as it must be for a sphere. In front of it stands R² sin u, the size of a piece. That is the factor of the sphere from lesson 13.12, and here it has come by itself.

Now blow an even wind of the strength w through the dome from below: **F** = (0, 0, w). Then

$$\begin{aligned} \int_0^{2\pi}\!\!\int_0^{\pi/2} & w R^2\sin u\cos u\,du\,dv \\[4pt] &= 2\pi\,w R^2\cdot\tfrac12 = w\cdot\pi R^2 \end{aligned}$$

The dome is twice as large as its floor, 2πR² against πR². But the wind through it is exactly the wind through the floor.

These area arrows are worth keeping in reach:

| surface | area arrow, per du dv |
| --- | --- |
| height z = f(x, y) | (−$$f_{x}$$, −$$f_{y}$$, 1) |
| cylinder, radius R | R (cos u, sin u, 0) |
| sphere, radius R | R² sin u · (straight out) |

In the first line x and y themselves are the two numbers. The sides are (1, 0, $$f_{x}$$) and (0, 1, $$f_{y}$$), and you can do the cross product in your head. In the second line u is the angle and v is the height.

### Step 5: Why the bag does not matter, and when it does

Take the first line of the table. Let a net hang over a flat opening, in any shape at all, as long as it is a height z = f(x, y) over the opening. In an even stream (0, 0, w) each piece lets through

$$(0, 0, w)\cdot(-f_x, -f_y, 1) = w$$

per area *of the opening*. The slopes have dropped out. A deep bag, a shallow one or a crumpled one: the flux is w times the opening, always.

Why is that? Forget the formulas and think of the space between the opening and the cloth. Water goes in through the opening and out through the cloth. If more came in than goes out, it would have to pile up in between, and water does not do that. So both must be equal. *This argument does not need an even stream.* It needs only that nothing is made, lost or piled up between the two surfaces, and you know the number that says so. It is the divergence.

> If the divergence is 0 everywhere between two surfaces with the same rim, and the field has no gap there, the same amount goes through both. Only the rim counts. (A gap is a place where the field is not defined, such as the spring in the middle of (x, y, z)/r³. Step 7 shows what it does.)

{% include figure.html name="bk-dome" caption="Three surfaces with the same rim, cut through the middle. In an even stream each of them lets through as much as the flat opening." %}

And if the divergence is not 0? Take a stream that gets stronger on its way up, **F** = (0, 0, 0.7 + 0.4z). Its divergence is 0.4. Then each cubic metre between the two surfaces makes 0.4 cubic metres a second. Through the higher surface goes that much more. Let the opening have the radius 1 and lie at the height z = 0, so that 0.7π = 2.199 goes through it. For a bowl above it with the volume π/4 we expect 2.199 + 0.4 · π/4 = 2.513, and for a bag with the volume 3π/2 we expect 2.199 + 0.4 · 3π/2 = 4.084. The program at the end of this page adds up both over 40,000 small pieces, and it finds exactly these numbers. That *flow out of a closed surface* and *what is made inside* are always the same thing is the subject of lesson 16.5.

Back at the sea. Sea water has the divergence 0, so the 0.1915 cubic metres a second that enter through the ring leave through the cloth. It has 3 square metres. So on average the water crosses the cloth with 0.1915/3 = 0.064 metres per second, only 6 centimetres. *That* is what the long bag is for. If the bag were short, the water would have to press through the fine holes much faster. It would push the animals through, or the net would push the water aside, like a bucket.

### Step 6: Area and flux are two different sums

What does the cloth cost? For this you do not need a field. You need the area alone, and for the area of a bent surface you add up the *lengths* of the small arrows:

$$\text{area} = \iint \lvert\mathbf r_u\times\mathbf r_v\rvert\,du\,dv$$

It is the counterpart of the "price per metre" in lesson 16.2. If the price or the thickness or the brightness g changes from place to place, put it in: $$\iint g\,dA$$. Here a square root appears, and it is often an ugly one.

Do it for the dome. The length of $$R^2\sin u\,(\dots)$$ is R² sin u, because the brackets have the length 1. So

$$\int_0^{2\pi}\!\!\int_0^{\pi/2} R^2\sin u\,du\,dv = 2\pi R^2$$

| | flux | area |
| --- | --- | --- |
| adds up | arrows | lengths |
| can be negative | yes | no |
| needs a side | yes | no |
| fold the cloth | stays | grows |

The last line is important. Crumple a cloth over a fixed rim, and its area grows as much as you like. The flux of an even stream through it stays the same, because the arrows of the folds cancel. If there is a root in a calculation of a flux, it must come from the field and not from the surface. And if you have found the area of a slanted surface without ever taking the length of an arrow, stop and look again.

### Step 7: How much of the sky

Now the spring in space. It sends out something evenly in all directions: light, sound, the pull of a planet. The field is "straight out", with the strength 1/r². Through a sphere with the radius r round it goes

$$\frac{1}{r^2}\cdot 4\pi r^2 = 4\pi$$

for every r, as in lesson 16.1. In between nothing is made and nothing is lost (Problem 12 of lesson 16.3). So by Step 5 the sphere may have dents and bumps, and may stand far off the middle: *through every closed surface round the spring goes 4π*.

And through a surface that does not close? Here the trick with the wall helps. Stand on the spring and look at the surface. Each line of your view hits one point of it. Draw a sphere with the radius 1 round yourself, and mark on it the part that the surface covers. The area of this part is called the **solid angle** of the surface.

{% include figure.html name="bk-sky" caption="A tilted window, seen from a point. Its picture on the sphere with the radius 1 is its solid angle. A larger window further away can cover the same part." %}

A small piece with the area dA at the distance r, tilted by θ against the line of view, covers

$$d\omega = \frac{\cos\theta\,dA}{r^2}$$

The cosine takes the tilt into account, and the r² the distance. But this is just the flux of the field through this piece. So

> The flux of "straight out, 1/r²" through any surface is its solid angle: how much of the sky it covers.

The whole sky is the surface of the unit sphere, 4π = 12.566. The half sky above a flat plain is 2π. The tip of your thumb, held out at the end of your arm, covers about 0.001. The unit is called a *steradian*, but it is a pure number, like the radian.

And if the spring is *outside* a closed surface? Then each ray that goes in at the front goes out again at the back. It counts once with minus and once with plus, with the same solid angle.

{% include figure.html name="bk-outside" caption="Left: the spring is inside, and each ray crosses the skin once on balance. Right: the spring is outside, and each ray that enters also leaves." %}

So the total is 0. For a closed surface only one thing counts: is the spring inside or not? The visual below shows this in the plane, where the whole view is 2π.

{% include viz.html type="function-plot" family="netting" caption="A net between two fixed ends, in one of three fields. The arrows on the net show what goes through each piece, and the numbers below compare the straight opening with the net. In field 3 a spring stands to the right of the opening." %}

*Try it:* Take field 1 and move the bulge from one end to the other. The arrows on the cloth look different each time, and the total stays the same. In field 2 the stream grows on its way to the right: the more space there is between the opening and the net, the larger the difference. Then take field 3. For a small bulge both numbers are the same, although the arrows on the net are quite different from those on the opening. Now pull the net over the spring. In one moment the number jumps by 6.28, and then it stays there.

### Step 8: Tubes

One old promise is still open. In lesson 16.1 we said that lines of a field which run close together mean a strong field, *if nothing is lost or made*. Now you can see why, and what happens otherwise.

Take a small ring in the stream and follow all the field lines that go through it. They form a **flow tube**.

{% include figure.html name="bk-tube" caption="A flow tube. Nothing goes through its wall, because the arrows run along it. So the same amount goes through each cross-section, if nothing is made or lost on the way." %}

Through the wall of the tube goes nothing, since the arrows run along it, and a flow counts only across. So a piece of the tube has only two openings, its two ends. If the divergence is 0 inside, then

$$F_1 A_1 = F_2 A_2$$

Half the cross-section means twice the strength. This holds for water in a hose, for the magnetic field, and for light in clear air. In the plane "half as wide" is enough. In space the tube has two directions across, so lines that run half as far apart mean *four* times the strength.

If something is lost on the way, it is no longer true. A beam of light in fog has parallel lines and gets weaker all the same. The heat in a badly wrapped pipe, the people in a street with many front doors, the air of map B in the last lesson: in all of them the lines say one thing, and the strength does another. So ask first whether the divergence is 0. Then trust the picture.

## Where the formula comes from

**The numbers u and v are only names.** You may describe the same surface in many ways. A dome can be described by angles, or by x and y on the floor. Does the flux depend on this choice? It must not, and you can check it. Let s and t be two other numbers for the same surface. By the chain rule

$$\begin{aligned} \mathbf r_s &= u_s\,\mathbf r_u + v_s\,\mathbf r_v \\[4pt] \mathbf r_t &= u_t\,\mathbf r_u + v_t\,\mathbf r_v \end{aligned}$$

Multiply out the cross product. An arrow times itself gives **0**, and turning two arrows round changes the sign. What is left is

$$\mathbf r_s\times\mathbf r_t = (u_s v_t - v_s u_t)\;\mathbf r_u\times\mathbf r_v$$

The number in the brackets is the determinant of the change from (s, t) to (u, v). By lesson 13.12 its size is just the factor between du dv and ds dt. So both descriptions add up the same small arrows. Only the *sign* can be different: if the determinant is negative, the new description looks at the other side of the cloth. That is why the third move of the recipe is there, and it can never be left out.

**What a tilted piece covers.** Take a small flat piece dA at the distance r. Its normal makes the angle θ with the line of view. Now turn the piece so that it faces you. By Step 1 the same rays pass through it if it has the area cos θ dA. This is a small part of the sphere with the radius r. Shrink this sphere to the radius 1: all lengths are divided by r, and all areas by r². So the picture on the unit sphere has the area cos θ dA/r². And the flux of the field with the strength 1/r² through the piece is (1/r²) cos θ dA. The two are equal for each piece, and so for the whole surface.

If the surface has folds, a ray can meet it three times. The flux then counts +1, −1 and +1, which is once. So for a folded surface the solid angle must be counted with signs too.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Hold a flat ring in a stream and lean it over. Base times height gives A v cos θ. *A flow counts only across.* Put area and normal together, and you have an arrow that you add up, piece by piece. The arrow of a small piece is the cross product of its two sides. If you are not sure of a formula for a dome or a bag, test it in an even stream: it must give the stream times the flat opening. And for a spring in the middle, it must give the part of the sky.
</div>

And the copepods? The ring counts, and the cloth would have given the same, if one had been able to measure at each spot of it. In practice there is one more trap. The holes of the cloth get clogged with slime and small algae. Then the water goes round the net, and less than 1 metre a second enters. Nobody can see that from the boat. So a small propeller hangs in the opening of a good net and counts the water that really goes in. *Measure at the opening*: there the flow is even, the surface is flat, and one single number will do.

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Light in a plastic tunnel

A vegetable grower has a tunnel of clear plastic film. It is half of a cylinder, with the radius 4 metres, and it is 30 metres long. In the morning the Sun stands at a right angle to the tunnel, 30° above the horizon, and brings 800 watts to each square metre that faces it.

{% include figure.html name="bk-tunnel" caption="The tunnel from its end. The light comes from the right, 30° above the ground. The angle u goes from the right side over the top to the left side." %}

**Asked.** How much light comes in through the film? How much of it reaches the ground inside? (Take the film as perfectly clear, and forget the two ends.)

**Plan.** The film is a bent surface, so use the recipe. The field is the same everywhere. "In" is the direction that we count. Then look at the sign of what we add up: it may be different on the two sides of the tunnel.

**Work.** *Describe.* Let x point to the Sun's side, y along the tunnel and z upwards:

$$\mathbf r(u, y) = (4\cos u,\ y,\ 4\sin u)$$

with u from 0 to π and y from 0 to 30.

*Cross.* $$\mathbf r_u = (-4\sin u,\ 0,\ 4\cos u)$$ and $$\mathbf r_y = (0, 1, 0)$$, so

$$\mathbf r_u\times\mathbf r_y = (-4\cos u,\ 0,\ -4\sin u)$$

*Look at the side.* At the top, u = π/2, this is (0, 0, −4). It points down, into the tunnel. That is the side we want.

*The field.* The light comes from the Sun, so its arrow points away from it, to the left and down:

$$\begin{aligned} \mathbf F &= -800\,(\cos 30^\circ,\ 0,\ \sin 30^\circ) \\[4pt] &= (-692.8,\ 0,\ -400) \end{aligned}$$

*Add up.* The dot product is

$$\begin{aligned} 4\,(692.8&\cos u + 400\sin u) \\[4pt] &= 3200\cos(u - 30^\circ) \end{aligned}$$

by the addition formula of lesson 6.8. Now look at the sign. The cosine is positive up to u = 120°. There the light goes *in*. From 120° to 180° it is negative: that part of the film is in the back, and the light goes *out* through it. Do the two parts separately. The integral of cos(u − 30°) is sin(u − 30°), and the length gives a factor of 30.

$$\begin{aligned} \text{in:}\quad & 30\cdot3200\,(\sin 90^\circ - \sin(-30^\circ)) \\[4pt] &= 96\,000\cdot 1.5 = 144\,000 \\[8pt] \text{out:}\quad & 30\cdot3200\,(\sin 150^\circ - \sin 90^\circ) \\[4pt] &= 96\,000\cdot(-0.5) = -48\,000 \end{aligned}$$

So **144 kilowatts come in** through the sunny side. 48 of them leave again through the back, before they have touched anything. **96 kilowatts reach the ground.**

**Close.** *Check the 96.* The film and the ground have the same rim, and light is neither made nor lost in the clear air between them. So the total must be the flux through the flat ground: 8 · 30 = 240 square metres times 400 (the part of the light that goes down) = 96,000 ✓. No integral was needed for that. *Check the 144.* That is what the tunnel takes away from the sunlight, so it must be the light that is missing in its shadow, if the film were black. The shadow begins under the right edge. The last ray that touches the film comes down at 4/sin 30° = 8 metres to the left of the middle. So the shadow is 4 + 8 = 12 metres long, and 12 · 30 · 400 = 144,000 ✓.

*Which of the two do you need?* For the plants the 96, with signs. For a black roof the 144, because it has nothing to give back: there you must stop at the edge of the shadow. The integral does not know which question you have asked.

### Example 2: Your move. The open door

It is winter, 0 °C outside and 20 °C in a small shop. Its door is 2 metres high and 1 metre wide, and it stands wide open. Everything else is shut tight. Warm air is light and cold air is heavy. So warm air leaves at the top of the door, and cold air comes in at the bottom. At some height in between the air stands still. At s metres above or below this height it moves with the speed

$$v = 1.18\,\sqrt s\ \text{metres per second}$$

outwards above, inwards below. (The number comes from the weight of the air, √(2 · 9.81 · 20/283).) To warm a cubic metre of air by one degree takes 1.2 kilojoules.

{% include figure.html name="bk-door" caption="The door from the side. Above the height where the air stands still it goes out, and below it comes in. The arrows grow with the root of the distance." %}

- (a) How large must the flux of air through the whole door be? At which height does the air stand still?
- (b) How much air leaves through the upper part each second?
- (c) How much heat does the shop lose each second?
- (d) Which saves more: to close half of the width, or to make the opening half as high?

Work each part before you open it.

<details class="check" markdown="1">
<summary>Part (a): the still height</summary>

The shop is tight. Air is not made in it and not lost, and it does not pile up. So the flux through the door must be 0: as much goes out as comes in. Above and below the still height the same law holds, so both parts must be equally high. **The air stands still at 1 metre.**

If somebody opens a window high up on the other side, the total through the door is no longer 0. Then the still height moves up, and cold air comes in through nearly the whole door.

</details>

<details class="check" markdown="1">
<summary>Part (b): the air</summary>

Cut the upper half into strips, 1 metre wide and ds high. The air crosses each at a right angle. So

$$\begin{aligned} \int_0^1 1.18\sqrt s\cdot 1\,ds &= 1.18\cdot\tfrac23 \\[4pt] &= 0.787 \end{aligned}$$

**0.79 cubic metres a second** go out, and as much comes in. Measurements at real doors find about 0.6 of this, because each stream gets narrower as it squeezes round the frame. That is 0.47.

</details>

<details class="check" markdown="1">
<summary>Part (c): the heat</summary>

The flux of *air* is 0. The flux of *heat* is not. Each cubic metre that goes out is 20 degrees warmer than the one that takes its place. That is 1.2 · 20 = 24 kilojoules. With 0.47 cubic metres a second the shop loses 24 · 0.47 = **11 kilowatts**, as much as five or six electric heaters give.

The arrow of the heat is the arrow of the air times the warmth that it carries. Above, much warmth goes out. Below, none comes in. So the two halves do not cancel.

</details>

<details class="check" markdown="1">
<summary>Part (d): width or height</summary>

Half the width: half of everything, so ½.

Half the height: now each half is only ½ metre high. The integral of √s from 0 to h is ⅔ $$h^{3/2}$$. With h = ½ it is $$0.5^{1.5} = 0.354$$ of the old one.

**The lower opening saves more**: 65 per cent against 50. It takes away the highest and the lowest places, and there the air is fastest. The two halves of a stable door do that, and so does the low entrance of a snow house.

</details>

**Answer:** (a) 0, and at 1 metre. (b) 0.79 cubic metres a second by the formula, 0.47 in reality. (c) About 11 kilowatts. (d) Half the height: 35 per cent of the loss remains, against 50.

**Close.** The total of a flux can be 0 while a great deal goes through. *Zero says only that both directions are equally strong.* And two fluxes through the same door can be quite different: air has a flux of 0, and heat has not. So always say what it is that you count.

### Example 3: Off the usual path. Rain that comes in slanted

Sanna measures the rain in the garden with a can that has straight walls. After a stormy night 9 millimetres of water stand in it. The rain fell at 6 metres a second, and the wind drove it sideways at 8 metres a second.

{% include figure.html name="bk-rain" caption="The can in the rain, without wind and with wind. The slanted arrow has two parts. How much more or less water falls into the can?" %}

**Asked.** How much rain has really fallen?

**The wrong turn.** "The can has caught too little," says Sanna. "The drops did not come from above. They came at a slant, with 8 to the side for each 6 down. That is 53° away from the vertical. And a flow counts only across the opening. So the opening has caught only the share cos 53° = 0.6. The true amount is 9/0.6 = 15 millimetres."

**What went wrong.** The cosine is right. But Sanna has forgotten that the slanted rain is *faster*. The drops now move with √(6² + 8²) = 10 metres a second, and not with 6. If a cubic metre of air holds c grams of water, then through a square metre go

$$\begin{aligned} \text{without wind:}\quad & c\cdot 6\cdot 1 = 6c \\[4pt] \text{with wind:}\quad & c\cdot 10\cdot 0.6 = 6c \end{aligned}$$

The two changes cancel exactly, and they must.

**How to notice.** Two questions help. *First: which square metre does the number speak of?* "800 watts per square metre" in Example 1 meant a square metre that faces the Sun. Then you need the cosine. But "9 millimetres of rain" means litres per square metre of *flat ground*, and the can is flat as well. The cosine is already in it. *Second: go to the extreme.* If the wind blew ten times as hard, the correction would make 120 millimetres out of the 9. But the cloud has not got more water because of the wind.

**The right way.** Take the arrow apart. **F** = c(8, 0, −6), and the area arrow of the opening, counted downwards, is A(0, 0, −1). So the flux is 6cA. The sideways part does not appear in it. It carries drops in over one edge of the can and drops away over the other. *The can shows 9 millimetres because 9 millimetres have fallen.*

The cosine is needed for another reason. Suppose that the can leans over by 20° *towards* the wind. Then its area arrow is A(sin 20°, 0, −cos 20°), and the flux is

$$\begin{aligned} c A\,(8&\cdot0.342 + 6\cdot0.940) \\[4pt] &= cA\,(2.74 + 5.64) \\[4pt] &= 8.38\,cA \end{aligned}$$

That is 40 per cent too much. If it leans away from the wind, only 5.64 − 2.74 = 2.90 is left, less than half. *Keep the can level.* Then the wind does not matter.

**Close.** At least not in this way. Real rain gauges do catch too little in the wind. In a study from 2018 a common gauge at a windy place in the hills caught 23 per cent less than one that was sunk into the ground, and at a calmer place in the lowlands 9 per cent less. The reason is not the slant. The gauge itself stands in the way of the wind. The air has to go over it, becomes faster there, and carries small drops across the opening. So the formula is right, but the **F** in it must be the flow that is really there *at the opening*, and not the flow far away. The same was true for the clogged net.

## What people get wrong

**The cosine once too often.** It belongs to a number that is given per square metre *facing* the flow. *How to notice:* turn the surface in your mind until it faces the flow. Should your number grow? If it already is the number for the surface as it lies, there is nothing to correct.

**The wrong angle.** The angle of Step 1 is between the flow and the *normal*. If a text gives the height of the Sun above the horizon and asks about flat ground, that is the angle to the *surface*, and the cosine becomes a sine. *How to notice:* test the two extremes. If the light comes straight on, the factor must be 1, and if it slides past, 0.

**Forgetting the size of a piece.** One writes du dv for the area, as if the map had the same scale everywhere. On a sphere with the radius R a piece is R² sin u du dv. *How to notice:* leave the field out and calculate the area. If a sphere does not come out as 4πR², a factor is missing.

**Mixing the length into the arrow.** One takes the unit normal times du dv, or the cross product times its own length. *How to notice:* a flux contains the cross product exactly once. If you want **n** and dA separately, the length appears once below and once above, and it cancels.

**Pieces that look to different sides.** A surface is put together from several parts, and in one of them the arrow points inwards. *How to notice:* put an even stream through the closed surface, once along x, once along y and once along z. The total must be 0 each time. If it is not, one part has the wrong sign. (One stream is not enough: a level one says nothing about the lid and the floor of a can.)

**Covering the surface twice.** On a sphere, u from 0 to 2π *and* v from 0 to 2π goes round twice, once with each sign, and the flux of anything comes out as 0. *How to notice:* calculate the area without the sign. It is twice as large as it should be.

**"The total is 0, so nothing flows."** The open door lost 11 kilowatts. *How to notice:* ask for the inward and the outward part separately.

**"The same rim, so the same flux."** Only if the divergence is 0 between the two surfaces. *How to notice:* look for a spring, a heater or a drain in the space between. A lamp between the opening and the net changes everything.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** A parallelogram has the sides **a** = (2, 0, 0) and **b** = (0, 3, 4), in metres. Water flows everywhere with **F** = (1, 2, 5) metres per second.

- (a) Find the area arrow **a** × **b** and the area.
- (b) How much water goes through per second? In which direction, seen from the arrow of (a)?
- (c) What does **b** × **a** change?
- (d) The water keeps its speed and may choose its direction. How much can go through at most?
- (e) Find a direction in which nothing goes through, although the water flows.
- (f) How large is the shadow of the parallelogram on the ground, when the Sun is straight above?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (0 · 4 − 0 · 3, 0 · 0 − 2 · 4, 2 · 3 − 0 · 0) = (0, −8, 6). Its length is √(64 + 36) = 10. So 10 square metres.

(b) (1, 2, 5) · (0, −8, 6) = −16 + 30 = 14 cubic metres per second. It is positive, so the water goes in the direction of the arrow.

(c) The arrow turns round, and the flux becomes −14. The water has not changed. You are now counting the other direction as "through".

(d) The speed is √(1 + 4 + 25) = 5.48. If the water flows along the area arrow, 5.48 · 10 = 54.8 go through.

(e) Any direction in the surface: along **a**, for example (1, 0, 0), or along **b**, (0, 3, 4). Test: (0, 3, 4) · (0, −8, 6) = −24 + 24 = 0.

(f) The third part of the arrow: 6 square metres. On the ground the shadow has the sides (2, 0) and (0, 3), and 2 · 3 = 6 ✓.

**Check.** 14 of at most 54.8 is a share of 0.256, so the stream makes an angle of 75° with the normal. It nearly slides past. That fits: the largest part of **F** is upwards, but the surface is steep. ✓

**Answer:** (a) (0, −8, 6), 10 square metres. (b) 14 cubic metres per second, along the arrow. (c) Only the sign. (d) 54.8. (e) For example (1, 0, 0). (f) 6 square metres.

</details>

**2.** Find the area arrow $$\mathbf r_u\times\mathbf r_v$$ of each surface, and say which side it looks to.

- (a) The plane z = 6 − 2x − 3y, with u = x and v = y
- (b) A cylinder with the radius 3 round the z-axis: **r** = (3 cos u, 3 sin u, v)
- (c) A cone that stands on its tip: **r** = (u cos v, u sin v, u)
- (d) The saddle z = xy, with u = x and v = y
- (e) What happens in (b), if you call the height u and the angle v?
- (f) In which point of (c) does the recipe give no direction, and why?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (−$$f_{x}$$, −$$f_{y}$$, 1) = (2, 3, 1). It looks up.

(b) $$\mathbf r_u = (-3\sin u,\ 3\cos u,\ 0)$$ and $$\mathbf r_v = (0, 0, 1)$$. The cross product is (3 cos u, 3 sin u, 0). It looks outwards.

(c) $$\mathbf r_u = (\cos v,\ \sin v,\ 1)$$ and $$\mathbf r_v = (-u\sin v,\ u\cos v,\ 0)$$. The cross product is (−u cos v, −u sin v, u). It looks up and towards the axis, so to the inside of the cone.

(d) (−y, −x, 1). It looks up.

(e) The two sides change places, and the arrow turns round. It is (−3 cos v, −3 sin v, 0), since the angle is now called v. It looks inwards.

(f) At the tip, u = 0. There the arrow is **0**. A tip has no tangent plane, so it has no normal. For the integral this does not matter, since one point has no area.

**Check.** Each arrow must be at a right angle to the surface. (a): the direction (1, 0, −2) lies in the plane, and 2 · 1 + 1 · (−2) = 0 ✓. (c): the line from the tip has the direction (cos v, sin v, 1), and the dot product is −u + u = 0 ✓.

**Answer:** (a) (2, 3, 1), up. (b) (3 cos u, 3 sin u, 0), out. (c) (−u cos v, −u sin v, u), up and in. (d) (−y, −x, 1), up. (e) It looks inwards. (f) At the tip.

</details>

**3.** Areas. Here the length of the arrow is needed.

- (a) The part of the plane of Problem 2(a) that lies over the triangle with x ≥ 0, y ≥ 0 and z ≥ 0
- (b) A party hat: a cone with the radius 9 centimetres and the height 12. Do it by the recipe, and then with scissors.
- (c) The bowl z = x² + y² up to the height 1. How many times larger than its shadow is it?
- (d) Many surfaces z = f(x, y) hang over the same piece of floor. Which one has the smallest area?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) z ≥ 0 means 2x + 3y ≤ 6. On the floor this is a triangle with the sides 3 and 2, so 3 square units. The length of the arrow (2, 3, 1) is √14, everywhere the same. Area = 3√14 = 11.22.

(b) **r** = (u cos v, u sin v, 12u/9) with u from 0 to 9. As in Problem 2(c), with the slope 4/3 in place of 1, the arrow has the length $$u\sqrt{1 + 16/9} = \tfrac53u$$. So

$$2\pi\cdot\tfrac53\cdot\tfrac{9^2}{2} = 135\pi = 424$$

square centimetres. *With scissors:* cut the hat open and lay it flat. It becomes a part of a circle with the radius √(9² + 12²) = 15. Its rim has the length 2π · 9, and a full circle would have 2π · 15. So it is 9/15 of the area π · 15², and that is 135π ✓.

(c) The arrow is (−2x, −2y, 1) with the length √(1 + 4r²). On the floor the radius goes from 0 to 1:

$$\begin{aligned} 2\pi\int_0^1\sqrt{1+4r^2}\;r\,dr &= \tfrac{\pi}{6}\left(5\sqrt5 - 1\right) \\[4pt] &= 5.33 \end{aligned}$$

(Substitute w = 1 + 4r².) The shadow is π, so the bowl is 1.70 times as large.

(d) The factor is √(1 + $$f_{x}^2$$ + $$f_{y}^2$$). It is at least 1, and it is 1 everywhere only if both slopes are 0 everywhere. So the flat, level one is the smallest.

**Check.** (c): at the rim the slope is 2, and the factor is √5 = 2.24. In the middle it is 1. A mean of 1.70 lies between, nearer to the rim, where most of the area is ✓.

**Answer:** (a) 3√14 = 11.22. (b) 135π = 424 square centimetres. (c) 5.33, which is 1.70 times the shadow. (d) The level one.

</details>

**4.** A cube has the corners (0, 0, 0) and (1, 1, 1). Find the flux of each field out of the cube, face by face.

- (a) (x, y, z)
- (b) (−y, x, 0)
- (c) (x², 0, 0)
- (d) (xy, 0, 0)
- (e) Now add up the *divergence* of each field over the whole cube. What do you notice?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) On the face x = 1 the arrow points in the direction of x, and only the first part of the field counts. It is 1. So 1. On the face x = 0 it is 0. The same holds for y and z. Total: 3.

(b) On the face x = 1: the first part is −y, and its mean is −½. So −½. On x = 0 the arrow points to −x, so we count +y: +½. On y = 1: x, so ½. On y = 0: −x, so −½. Above and below: 0. Total: 0.

(c) On x = 1: 1. On x = 0: 0. On the other faces the field runs along. Total: 1.

(d) On x = 1: y, with the mean ½. On x = 0: 0. Total: ½.

(e) The divergences are 3, 0, 2x and y. Added up over the cube they give 3, 0, 1 and ½. They are the same four numbers.

**Check.** In lesson 16.3, Step 3, a very small box had "out minus in = divergence times volume". A large cube can be packed with small ones. That makes the result of (e) at least plausible. In lesson 16.5 it becomes a theorem ✓.

**Answer:** (a) 3. (b) 0. (c) 1. (d) ½. (e) The divergence, added up over the cube, gives the same.

</details>

**5.** True or false? Give a reason or a counterexample.

- (a) Through a larger surface goes more.
- (b) In an even stream the flux through every closed surface is 0.
- (c) If the flux through a closed surface is 0, there is no spring inside.
- (d) If the flux through *every* closed surface is 0, even through the smallest, the divergence is 0 everywhere.
- (e) A spring is inside a sphere. If you move it, but not out of the sphere, the flux stays the same.
- (f) To get the area of a surface, add up all its area arrows and take the length of the sum.
- (g) A field stands at a right angle to a surface everywhere and has the same strength g there. Then the flux is g times the area, or minus that.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. The dome is twice as large as its floor and lets through the same. And through a huge sheet that lies along the stream goes nothing.

(b) True. The area arrows of a closed surface add up to **0**, so the dot product with a fixed arrow **F** is 0. In other words: nothing is made in an even stream.

(c) False. There may be a spring and a drain of the same strength in it.

(d) True, for smooth fields. If the divergence were positive in one place, it would be positive in a small ball round it, and more would flow out of that ball than in.

(e) True. By Step 7 each closed surface round a spring gets all of it. The flux moves to other parts of the sphere, but the total stays.

(f) False. That gives only the shadow of the surface, seen from the direction of the sum. For the dome the arrows add up to πR², and the area is 2πR². It is true only for flat surfaces.

(g) True. **F** · **n** is g or −g everywhere, and it can be taken out of the sum. This is the reason why spheres and cylinders are so popular.

**Check.** (c) against (d): one surface can be fooled, all of them together cannot. That is the difference between "through this one" and "through every one" ✓.

**Answer:** True are (b), (d), (e) and (g).

</details>

### In the wild

**6.** *How much water does the river carry?* A river is 15 metres wide. Two people stretch a rope across it, divide it into five parts of 3 metres each, and measure in the middle of each part the depth and the speed.

| part | depth, m | speed, m/s |
| --- | --- | --- |
| 1 | 0.5 | 0.3 |
| 2 | 1.2 | 0.7 |
| 3 | 1.6 | 0.9 |
| 4 | 1.4 | 0.8 |
| 5 | 0.6 | 0.4 |

- (a) How many cubic metres flow past per second?
- (b) Later they see that the rope was not stretched at a right angle to the river. It was 20° askew. The meter had always pointed into the stream. What is the right amount?
- (c) In each part they have measured at one depth only, 0.6 of the way down from the surface. That is a rule of the trade. Near the ground the water is slow, and higher up it is faster, about like the seventh root of the height s above the ground: $$v = c\,s^{1/7}$$. Find the mean speed over the depth h. At which height does the water have just this speed?
- (d) There is no meter. Somebody throws an orange into the middle of the river and finds 1.0 metres a second. They multiply this by the whole cross-section. By how much is that wrong here, and why?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A flux through an upright surface, the cross-section. It is cut into five strips, and on each the speed is treated as the same.

(a) The products of depth and speed: 0.15, 0.84, 1.44, 1.12, 0.24. Together 3.79. Times 3 metres: 11.4 cubic metres per second.

(b) The surface under the rope is longer than the true cross-section, and the flow meets it at a slant. The angle between the stream and the normal is 20°. So 11.37 · cos 20° = 10.7.

(c) The mean is

$$\frac1h\int_0^h c\,s^{1/7}\,ds = \tfrac78\,c\,h^{1/7}$$

It is ⅞ of the speed at the surface. Now $$s^{1/7} = \tfrac78h^{1/7}$$ gives $$s = (\tfrac78)^7h = 0.393h$$. So the water has its mean speed at 0.39 of the depth above the ground, and that is 0.61 below the surface. The rule of the trade is right for this law.

(d) The cross-section measures 3 · (0.5 + 1.2 + 1.6 + 1.4 + 0.6) = 15.9 square metres. So they get 15.9 cubic metres a second, 40 per cent more than 11.4. The orange swims where the water is fastest, in the middle and at the surface. At the banks and at the ground it is slower.

**Check.** (d): by (c), in the middle part the mean is ⅞ of the surface speed, 0.875, which fits the 0.9 in the table. That explains one eighth. The rest comes from the slow parts near the banks ✓.

**Answer:** (a) 11.4 cubic metres per second. (b) 10.7. (c) ⅞ of the surface speed, at 0.39 of the depth above the ground. (d) It gives 15.9, about 40 per cent too much.

</details>

**7.** *Walk or run?* It rains 10 millimetres an hour, straight down, and the drops fall at 6 metres a second. You have 120 metres to go and no umbrella. From above you measure 0.15 square metres, from the front 0.7.

- (a) How many grams of rain are in a cubic metre of air? (10 millimetres are 10 kilograms on each square metre.)
- (b) You walk at 1.5 metres a second. How much rain meets you from above, and how much from the front?
- (c) And if you run at 6 metres a second?
- (d) However fast you run, some rain will meet you. How much? Explain the number without any speed.
- (e) Now the wind blows from behind and carries the drops forwards at 3 metres a second. What is the best speed?

{% include figure.html name="bk-run" caption="Seen by the walker, the rain does not come from above. It has the speed of falling, and against it the walker's own speed." %}

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A flux through two flat surfaces that *move*. What counts is the velocity of the rain as the walker sees it: the velocity of the drops minus their own.

(a) 10,000 grams in 3,600 seconds on a square metre are 2.78 grams a second. They fall 6 metres in this second. So 2.78/6 = 0.463 grams per cubic metre.

(b) From above: 0.463 · 6 · 0.15 = 0.417 grams a second. From the front: 0.463 · 1.5 · 0.7 = 0.486 grams a second. The way takes 80 seconds. So 33.3 + 38.9 = **72 grams**.

(c) From above again 0.417 grams a second, but only for 20 seconds: 8.3 grams. From the front 0.463 · 6 · 0.7 · 20 = 38.9 grams. Together **47 grams**.

(d) The 38.9 grams from the front. They are the same in (b) and in (c). Your front sweeps through 120 · 0.7 = 84 cubic metres of air, and in these are 84 · 0.463 = 38.9 grams of rain. All of it lands on you, whether you take a minute for it or a second. Only the rain from above can be saved by running.

(e) At 3 metres a second the drops do not come from the front at all. They fall straight down beside you, as you see it. From above 0.417 grams a second for 40 seconds: **16.7 grams**. If you go faster, you run into the drops in front of you. At 6 metres a second you get 8.3 + 0.463 · 3 · 0.7 · 20 = 27.8. If you go slower, they hit you in the back. *With the wind behind you, go as fast as the wind.*

**Check.** (e): a little faster than 3, with v = 3 + ε, saves 16.7 · ε/3 = 5.6ε from above and costs 0.463 · 0.7 · 40 · ε = 13.0ε in front. It is not worth it ✓. (For somebody who is very flat and wide it could be.)

**Answer:** (a) 0.463 grams. (b) 33 from above and 39 from the front, 72 grams. (c) 47 grams. (d) 38.9 grams, the rain in the air that your front sweeps. (e) 3 metres a second, with 16.7 grams.

</details>

**8.** *The leaking valve.* A valve of the heart does not close tightly, and at each beat some blood is pressed back through a small hole. The hole is too small to measure. But an ultrasound device shows how fast the blood runs in front of it. Blood comes from all sides towards the hole, faster and faster. At all places where it has just 40 centimetres a second the device changes the colour. These places form a half-sphere round the hole, with a radius of 0.9 centimetres.

{% include figure.html name="bk-valve" caption="Blood streams from all sides to a small hole in a wall. The half-circles join the places with the same speed. Through each of these shells flows the same amount." %}

- (a) How much blood goes through the half-sphere each second? Why does the same amount go through the hole?
- (b) In the hole the blood has 500 centimetres a second. How large is the hole?
- (c) A common rule calls a leak severe if the hole has 0.4 square centimetres or more. The edge of the coloured half-sphere can be read to about 0.1 centimetres. What follows from a radius of 0.8?
- (d) In another patient the wall round the hole is not flat. It is a funnel: its side makes an angle of 60° with the axis on which the blood flows in. What part of the half-sphere is left? What does the leak become, with the same 0.9 and 40?
- (e) In a third patient the two halves of the valve stand like a tent, with a long ridge, and the hole lies in the ridge. The blood comes from the inside of the tent, and there the angle between the two halves is 120°. What part of the half-sphere is left now?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The field "straight in" with one strength on a half-sphere. The flux is speed times area, and the area is a solid angle times r².

(a) 2π · 0.9² · 40 = 204 cubic centimetres a second. Blood cannot be squeezed, so between the shell and the hole nothing is made or lost.

(b) 204/500 = **0.41 square centimetres**.

(c) 2π · 0.8² · 40 = 161, and 161/500 = 0.32. That is no longer severe by the rule. The radius goes in with its square: 11 per cent less in the radius are 21 per cent less in the result. One millimetre on the screen decides about the word "severe". So a careful doctor will not decide by this one number.

(d) A cone with the half-angle 60° covers the solid angle 2π(1 − cos 60°) = π. (This is the integral of sin u du dv from 0 to 60°.) A half-sphere has 2π. So **half** is left, and the leak is 102 cubic centimetres a second. The hole has 0.20 square centimetres.

(e) Here the blood comes in between two planes that meet in the ridge, like a slice of an orange. A slice with 120° is 120/180 = **⅔** of the half-sphere.

**Check.** (d) and (e) for a flat wall: in (d) the half-angle is 90°, and 1 − cos 90° = 1. In (e) the angle is 180°, and 180/180 = 1. Both give the full half-sphere ✓. The word "120°" fits both patients, and still the results differ by a third. The shape decides, and not the angle on one picture.

**Answer:** (a) 204 cubic centimetres a second. (b) 0.41 square centimetres. (c) 0.32: the rule would no longer call it severe. (d) One half, 0.20 square centimetres. (e) Two thirds.

</details>

**9.** *The snow house.* Two people sit in a house of snow blocks, a half-sphere with an inner radius of 1.5 metres and an outer one of 1.8. Each gives off 100 watts. Outside it is −20 °C. Heat flows through packed snow with the strength 0.27 times the slope of the temperature, in watts per square metre. (Forget the floor and the entrance.)

- (a) After some hours nothing changes any more. How many watts go through a half-sphere with the radius r inside the wall? How strong is the flow there?
- (b) So how does the temperature change with r? By how much is it warmer inside than outside, and what does the thermometer show?
- (c) Somebody calculates as for a flat wall: watts times thickness, divided by 0.27 and by the area. What comes out with the inner area, and what with the outer one? Which area would be right?
- (d) They think of making the wall two or three times as thick. How warm could it get at most, with a wall as thick as you like? What would a *flat* wall do?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Nothing is made or lost inside the wall. So the same total goes through each shell, and the strength falls as the area grows.

(a) All 200 watts, at every r. The half-sphere has 2πr², so the strength is 200/(2πr²) = 31.8/r² watts per square metre.

(b) The slope is this divided by 0.27, downwards: T′(r) = −117.9/r². Add up from 1.5 to 1.8:

$$\begin{aligned} 117.9\left(\frac1{1.5} - \frac1{1.8}\right) &= 117.9\cdot0.1111 \\[4pt] &= 13.1 \end{aligned}$$

Inside it is **−7 °C**. That does not sound cosy. But it is 13 degrees warmer than outside and there is no wind.

(c) With the inner area 2π · 1.5² = 14.14: 200 · 0.3/(0.27 · 14.14) = 15.7 degrees. With the outer area, 20.36: 10.9 degrees. The truth lies between them. Write (b) as

$$\frac{200}{0.27\cdot2\pi}\cdot\frac{1.8 - 1.5}{1.5\cdot1.8}$$

So the right area is 2π · 1.5 · 1.8. For the square of the radius one puts the *product* of the two radii.

(d) With an outer radius without end, 1/1.8 becomes 0. The difference is then 117.9/1.5 = 78.6 degrees, and not more. On paper that is 59 °C inside. But snow melts at 0 °C, and the inner side of the wall is there as soon as the difference is 20 degrees. By the formula in (b) this happens at an outer radius of 2.0 metres, with a wall of only half a metre. So already twice the thickness is too much: the wall would drip and get thinner. Behind a flat wall the difference doubles when the wall is made twice as thick, and there is no limit. A round one gets larger on the outside as it gets thicker, and gives the heat ever more room to leave.

**Check.** (c): the three results 10.9 < 13.1 < 15.7 are in the right order, and 13.1² = 171.6 is the product of the two others, 10.9 · 15.7 = 171 ✓.

**Answer:** (a) 200 watts, 31.8/r² watts per square metre. (b) 13.1 degrees, so −7 °C. (c) 15.7 and 10.9; the right area is 2π times the product of both radii. (d) At most 78.6 degrees more than outside, if the snow did not melt long before; a flat wall has no limit.

</details>

**10.** *How hot is the Sun?* You need two measurements that can be made from the Earth. Above the air the sunlight brings 1,361 watts to a square metre that faces the Sun. And the Sun is a round disc in the sky, with an *angular radius* of 0.2666°. That is the angle between the line to its middle and the line to its edge.

- (a) What solid angle does the Sun cover? How many Suns side by side would fill the half sky?
- (b) Let R be the radius of the Sun and D its distance. How many watts leave each square metre of the Sun's surface? Show that you need neither R nor D.
- (c) A glowing body sends out 5.67 · 10⁻⁸ · T⁴ watts per square metre, with T in kelvins. How hot is the surface of the Sun?
- (d) Suppose that the whole half sky were as bright as the Sun. How many watts would a square metre of flat ground get? (A piece of the sky at the angle θ from the top sends its light at a slant, so it counts with cos θ.)

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** (b) is the total flux through two spheres round the Sun, one at its surface and one at the Earth. Both must be the same.

(a) 2π(1 − cos 0.2666°) = 6.80 · 10⁻⁵. The half sky has 2π = 6.283. So 92,400 Suns.

(b) 4πR² · S = 4πD² · 1361, so S = 1361 · (D/R)². The line to the edge touches the Sun, so there is a right angle at the edge, and R/D = sin 0.2666° = 0.0046530. So

$$S = \frac{1361}{0.0046530^2} = 6.29\cdot10^7$$

watts per square metre. Only the angle was needed. The Sun could be twice as far away and twice as large, and we would see and feel the same.

(c) T⁴ = 6.29 · 10⁷/(5.67 · 10⁻⁸) = 1.109 · 10¹⁵. The fourth root is **5,770 kelvins**.

(d) Per steradian the Sun gives 1361/(6.80 · 10⁻⁵) = 2.00 · 10⁷ watts per square metre. Now add up the half sky, with cos θ in it:

$$\begin{aligned} \int_0^{2\pi}\!\!\int_0^{\pi/2}\cos\theta\sin\theta\,d\theta\,d\varphi &= 2\pi\cdot\tfrac12 \\[4pt] &= \pi \end{aligned}$$

So 2.00 · 10⁷ · π = 6.29 · 10⁷ watts. That is exactly what leaves the Sun's own surface. The ground would be as hot as the Sun, and it must be: it would lie as if on the Sun itself.

**Check.** The integral in (d) is the one of the dome in Step 4 with R = 1 and w = 1: an even stream through a half-sphere goes through its floor, π ✓. And (c) agrees with 5,772 kelvins, the value that lesson 9.6 used.

**Answer:** (a) 6.80 · 10⁻⁵, 92,400 Suns. (b) 6.29 · 10⁷ watts. (c) 5,770 kelvins. (d) 6.29 · 10⁷ watts, as much as leaves the Sun's surface.

</details>

### Stretch

**11.** *Shares without integrals.* A small lamp sends its light evenly in all directions.

- (a) It hangs in the middle of a room that is a cube. What share does each wall get?
- (b) It hangs in an upper corner of this room. What share does the floor get? (Eight such rooms can be put round the lamp.)
- (c) It hangs 12 metres above the middle of a round dance floor with a radius of 5 metres. What share does the floor get?
- (d) It hangs above a floor without end. What share does the floor get, if the lamp is at 1 metre, and what if it is at 1,000 metres?
- (e) In (d) the strength goes down with 1/r². Why does the share not go down with the height?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Six equal walls, by symmetry: ⅙ each. The solid angle is 4π/6 = 2.09. The integral over a square would be hard work.

(b) Put eight equal rooms round the lamp, so that it hangs in the middle of a large cube. The large cube has 6 · 4 = 24 squares on its outside, and all of them lie in the same way to the lamp. Each gets $$\tfrac1{24}$$. The floor is one of them.

(c) The edge of the floor is at √(12² + 5²) = 13 metres. The solid angle is 2π(1 − cos α) with cos α = 12/13. The share of 4π is ½(1 − 12/13) = $$\tfrac1{26}$$, not quite 4 per cent.

(d) ½, in both cases. The floor covers the lower half of the sky.

(e) At a greater height each square metre gets less. But more square metres get something. The bright spot under the lamp grows with the square of the height, and its brightness falls with the square. In the flux only the angle is left, and a plane without end fills half the view from every height.

**Check.** (c) for a floor without end: cos α goes to 0, and ½(1 − 0) = ½. That is (d) ✓. (b): the three far walls get 3/24 = ⅛ together. The other ⅞ of the light hits the ceiling and the two walls right at the corner ✓.

**Answer:** (a) ⅙. (b) 1/24. (c) 1/26. (d) ½ and ½. (e) The lit area grows as fast as the brightness falls.

</details>

**12.** *The crumpled cylinder.* For a curve it is safe to put points on it, to join them by straight lines, and to add up the lengths. For a surface this can go wrong. Take a cylinder with the radius 1 and the height 1. Divide the height into m rings. Put n points on each circle, so that each circle is turned by half a step against the one below. Join the points to flat triangles.

{% include figure.html name="bk-lantern" caption="Two crumpled cylinders with the same six points on each circle. On the left there are 3 rings, on the right 12. All corners lie on the true cylinder." %}

- (a) Each triangle has the base 2 sin(π/n), and its height is $$\sqrt{1/m^2 + (1 - \cos(\pi/n))^2}$$. Why? How many triangles are there, and what is their total area?
- (b) Calculate the area for n = 6, 12 and 24, first with m = n, then with m = n². The true cylinder has 2π = 6.28.
- (c) All corners lie on the cylinder, and all triangles come as near to it as you like. Why is the area still too large?
- (d) Now the *flux* of the field (x, y, 0) through the crumpled surface. On each triangle the outward part of the area arrow is sin(π/n)/m, and the mean of the field in this direction is ⅓(1 + 2 cos(π/n)). What is the total? What does it do for large n?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The base is a chord of the circle for the angle 2π/n, so 2 sin(π/n). The tip lies one ring higher or lower, in the middle between the two ends. Seen from above, the middle of the chord is at the distance cos(π/n) from the axis and the tip at the distance 1. So from the middle of the base to the tip one goes 1/m up or down and 1 − cos(π/n) outwards. Pythagoras gives the height. In each ring there are 2n triangles, n that stand on their base and n on their tip. In all 2mn. The area is

$$\begin{aligned} A = 2mn\,\sin\tfrac\pi n\;\sqrt{\tfrac{1}{m^2} + \left(1 - \cos\tfrac\pi n\right)^2} \end{aligned}$$

(b) A calculator gives

| n | m = n | m = n² |
| --- | --- | --- |
| 6 | 7.70 | 29.6 |
| 12 | 6.71 | 31.1 |
| 24 | 6.40 | 31.5 |

The first goes to 6.28. The second goes to 31.6, about five times too much. With m = n³ it would grow without end.

(c) The triangles come near to the cylinder with their *place*, but not with their *direction*. If the rings are very low, each triangle has hardly any height but still has to go outwards by 1 − cos(π/n). So it lies nearly flat, like the folds of a paper lantern. For the length of a curve this cannot happen, because the line between two points of a smooth curve always has nearly the direction of the curve there.

(d) 2mn · sin(π/n)/m · ⅓(1 + 2 cos(π/n)) = ⅔ n sin(π/n)(1 + 2 cos(π/n)). *The m has dropped out.* For n = 6 it is 5.46, for n = 24 it is 6.23, and for large n it goes to ⅔ · π · 3 = 2π. That is the true flux through the cylinder, however badly the surface is crumpled.

**Check.** (d) by Step 5: between the crumpled and the true surface there is very little space, and so very little can be made in it. The flux must come out right. The area has no such protection ✓. In 1880 Hermann Amandus Schwarz wrote about this example in letters to a colleague in Italy, because a well-known textbook of the time defined the area of a surface by such triangles.

**Answer:** (a) 2mn triangles, area as above. (b) 7.70, 6.71, 6.40 and 29.6, 31.1, 31.5. (c) The triangles have the wrong direction. (d) ⅔ n sin(π/n)(1 + 2 cos(π/n)), which goes to 2π for every m.

</details>

**13.** *Inside a hollow ball.* Think of a hollow ball with a thin wall that is equally heavy everywhere. You float somewhere inside it, and not in the middle. The near wall pulls strongly, but there is little of it. The far wall is larger, but further away.

- (a) Send a very narrow double cone with the solid angle dω through your place. It cuts a small piece out of the wall on each side, at the distances $$r_1$$ and $$r_2$$. How large are the two pieces? (The double cone meets the wall at both ends at the same angle θ to the normal. Why?)
- (b) Compare the two pulls. What is the total pull on you?
- (c) Now stand outside, at the distance r from the middle. Every grain of the ball is a small sink of the field of gravity: it contributes 4π times G times its mass if it lies inside a closed surface, and 0 if it lies outside. Find the pull at the distance r.
- (d) The Earth is solid. You are in a deep shaft, at the distance r from the middle. Suppose that all its rock is equally dense. Which part of the Earth pulls you, and how does the pull depend on r?
- (e) Would (b) also hold in a hollow *cube* with an even wall?

{% include figure.html name="bk-shell" caption="A narrow double cone through a place inside the hollow ball. It cuts a small piece out of the near wall and a larger one out of the far wall." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From dω = cos θ dA/r² we get $$dA_1 = r_1^2\,d\omega/\cos\theta$$ and $$dA_2 = r_2^2\,d\omega/\cos\theta$$. The angles are equal, because the line through both pieces is a chord of the ball. The chord and the two radii to its ends form a triangle with two equal sides, so it has two equal angles.

(b) The pull of a piece goes with its mass, so with dA, and with 1/r². For both pieces dA/r² is dω/cos θ. The pulls are equal, and they have opposite directions. They cancel. The whole wall can be cut into such pairs. **Nothing pulls you, wherever you are in the ball.**

(c) By symmetry the pull points to the middle and has the same strength g everywhere on the sphere with the radius r. So g · 4πr² = 4πGM, and g = GM/r². From outside the ball pulls as if its whole mass were in the middle.

(d) By (b) all the shells above you do nothing. By (c) the inner ball with the radius r pulls as if it were in the middle. Its mass is M(r/R)³. So g = GM(r/R)³/r² = GM r/R³. It grows evenly with r. This is what Problem 22 in the mixed practice of Stage 15 used for the tunnel through the Earth.

(e) No. The double cone may meet a side wall at one end and the front wall at the other, and then the two angles differ. The cancelling needs the round wall. (In the middle of the cube the pull is 0, but only by symmetry.)

**Check.** (d) at r = R: GM/R², as in (c) ✓. And at r = 0 it is 0, as it must be in the middle ✓. Newton proves (b) in 1687, in the first book of the *Principia*, with just such small double cones.

**Answer:** (a) r²dω/cos θ each, with the same θ. (b) They cancel, so the pull is 0. (c) GM/r². (d) Only the inner ball, and the pull is GMr/R³. (e) No.

</details>

## In a paper

James T. Kajiya, "The Rendering Equation", *Computer Graphics* (Proceedings of SIGGRAPH '86), volume 20, number 4, 1986, pages 143 to 150.

**The task.** You have the description of a room: where the walls, the table and the lamps are, and what colour everything has. A computer is to draw what a camera would see. For each point of the picture it must know how much light comes from there. That is easy for a lamp. But the underside of the table gets no light from any lamp, and still it is not black. The floor lights it, and the floor is lit by the walls, and the walls by the floor and the table. Everything sends light to everything. Each program of that time had its own set of tricks for this. Kajiya wrote down one equation and showed that the known tricks were different ways to solve it approximately, each with something left out.

**The idea.** In his words:

> The equation states that the transport intensity of light from one surface point to another is simply the sum of the emitted light and the total light intensity which is scattered toward x from all other surface points.

It is a budget, as in lesson 15.11, and it is written with a surface integral.

**Count along.** The equation is

$$\begin{aligned} &I(x, x') = g(x, x')\;\Big[\epsilon(x, x') \\[4pt] &\quad + \int_S \rho(x, x', x'')\,I(x', x'')\,dx''\Big] \end{aligned} \tag{1}$$

Here x, x′ and x″ are points on the surfaces of the room, and S is all of these surfaces together. Read the letters from right to left: I(x, x′) is the light that goes *from* x′ *to* x. Three things stand on the right.

- **g(x, x′)** is about space. It is 0 if something stands between the two points. Otherwise it is 1/r².
- **ε(x, x′)** is what x′ sends towards x because it glows by itself.
- **The integral** collects what comes to x′ from every other point x″, and ρ says which part of it x′ throws on towards x.

So the unknown I stands on both sides. To know what one point sends, you must know what all others send.

Next the paper connects its I with what physicists measure: the *intensity* i, the watts per steradian that leave a square metre of surface, where the square metre is measured as it looks from the receiving side. This is Step 7 of this lesson. A piece dx of the receiving surface covers for x′ the solid angle

$$d\omega = \frac{1}{r^2}\cos\theta\,dx \tag{7}$$

and with it the paper gets

$$\begin{aligned} dE = i(\theta', \varphi')\,\frac{1}{r^2}&\cos\theta\cos\theta' \\[4pt] &\cdot dt\,dx\,dx' \end{aligned} \tag{8}$$

There are *two* cosines. A surface that sends at a slant looks smaller, that is cos θ′. A surface that receives at a slant catches less, that is cos θ. A flow counts only across, once at the start and once at the end.

{% include figure.html name="bk-room" caption="Left: a lamp panel and two places on the floor. Right: a ray of light goes straight from the lamp to the floor, or by way of one wall, or of two." %}

**Work it.** Four questions, with paper and pencil:

- (a) A lamp panel, 10 by 10 centimetres, hangs 2 metres above the floor and shines downwards with the intensity i = 1,000 in all directions (watts per square metre and steradian). How many watts per square metre arrive on the floor right below it? How many at a place 1.5 metres to the side? By which factor does it get darker?
- (b) A surface sends the same intensity i in all directions of the half sky above it. How many watts leave a square metre of it, all together?
- (c) A wall throws the light evenly in all directions, whatever comes in. The paper calls the number in front ρ₀: if H watts arrive on a square metre, the wall sends back the intensity ρ₀H. How large can ρ₀ be at most?
- (d) A closed room. All walls glow evenly with the intensity ε₀, and all throw back the share a = πρ₀ of what arrives. The paper solves (1) by a series: the light that comes straight, plus the light that was thrown once, plus the light that was thrown twice, and so on. What is the intensity in this room? Many older programs stopped after the second term. (The paper names this shortcut after the University of Utah, where many of the early researchers worked.) What part of the light did they find, if a = 0.8?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Below the lamp both cosines are 1, and r² = 4. The lamp has 0.01 square metres. So 1000 · 0.01/4 = **2.5** watts per square metre. To the side r² = 4 + 2.25 = 6.25, so r = 2.5. Both angles are equal, with the cosine 2/2.5 = 0.8. So 1000 · 0.01 · 0.64/6.25 = **1.02**. The factor is 0.41. It is 0.8⁴: two of the four come from the two slants, and two from the distance, since r = 2/0.8.

(b) Add up i cos θ′ over the half sky. By the dome of Step 4 (or Problem 10) the integral of the cosine is π. So **πi**. It is not 2πi, although the half sky has the solid angle 2π: at a slant the surface looks smaller. This is formula (17) of the paper.

(c) By (b) the wall sends out πρ₀H in all. It cannot send more than it gets, so πρ₀ ≤ 1 and **ρ₀ ≤ 1/π = 0.318**. A wall that is "perfectly white" has the number 0.318, and not 1.

(d) Every point sees glowing walls in all directions, so everything is the same everywhere. The light that has been thrown k times has the intensity $$a^k\epsilon_0$$. The sum is

$$\epsilon_0\,(1 + a + a^2 + \dots) = \frac{\epsilon_0}{1 - a}$$

With a = 0.8 that is 5ε₀. The first two terms give 1.8ε₀, so **36 per cent**. The room of these programs was much too dark. (The radiosity method of 1984 was the exception: for dull walls like these it finds the whole sum.) To get 99 per cent one needs 21 terms.

</details>

**What came out.** The paper also says how to solve (1): send single rays from the camera into the room, and at each surface throw dice to decide where the ray goes on. The mean over many such paths is the integral. The author calls this *path tracing*. In 1986 a picture of 512 by 512 points with 40 paths per point took 1,221 minutes on a large computer. In return one single method showed things together for which one had needed separate tricks before: light that a glass ball gathers on the floor, and a grey body that is tinted by the reddish ground below it. (For the tint alone there had been a method since 1984, called *radiosity*. But it could deal only with dull surfaces, which throw light evenly in all directions.) Today films are computed in this way, with far more paths.

**Read closely.** Three things.

First, the condition for the series. The paper writes the solution as gε + gMgε + gMgMgε + …, where M stands for the integral in (1), and says: "A condition for the convergence of the infinite series is that the spectral radius of the operator M be less than one." But what is repeated from term to term is not M. It is gM, first collect and then send on, and g holds the walls in the way and the distance. The condition must speak of gM. In our room this is the number a = πρ₀, and it is below 1 as soon as the walls swallow anything at all. *If a text gives a condition for a series, look which factor takes you from one term to the next.*

Second, a prime in formula (18). There it says ρ₀ ∫ cos θ dω, but one of the two cosines has already gone into dω, by (7), and that was cos θ. What is left is cos θ′, as the paper itself writes in (17). The result, π, is right all the same, because an integral does not mind what its angle is called. *You find such things if you follow each factor from line to line.*

Third, a remark that is easily skipped. S includes "a global background surface S₀, which is a hemisphere large enough to act as an enclosure for the entire scene". Why does one need a shell round the world? Because of (b). The step from "all surfaces" to "all directions" needs a surface in each direction. If you look out of the window and there is none, a part of the half sky is missing, and the π does not come out. So the sky must be a surface as well.

**Four things for a reader.**

- Find out first which point sends and which one receives. Here the *first* letter receives.
- Look for the cosines. There must be two between two surfaces. If you do not see them, somebody has hidden them in another letter: here they are inside ε and ρ, by (10) and (13).
- The same integral can run over surfaces or over directions. The rate of exchange is dω = cos θ dx/r².
- Test a formula for light in a closed room where everything glows evenly. There you know the answer.

## In code

Optional. Nothing later depends on it.

The function `pieces` is the recipe of Step 4. It cuts the map of a surface into 40,000 small rectangles and gives for each its middle and its area arrow, as the cross product of the two sides. `area` adds up the lengths, and `flow` adds up the dot products with a field. The three nets have the same round rim with the radius 1.

```python
"""Area and flow of bent surfaces, added up piece by piece."""

import math


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def pieces(surface, us, vs, n=200):
    """The middle and the area arrow of each small piece."""
    (u0, u1), (v0, v1) = us, vs
    du, dv = (u1 - u0) / n, (v1 - v0) / n
    for i in range(n):
        for j in range(n):
            u, v = u0 + (i + 0.5) * du, v0 + (j + 0.5) * dv
            p, q = surface(u + du / 2, v), surface(u - du / 2, v)
            r, s = surface(u, v + dv / 2), surface(u, v - dv / 2)
            along_u = [a - b for a, b in zip(p, q)]
            along_v = [a - b for a, b in zip(r, s)]
            yield surface(u, v), cross(along_u, along_v)


def area(*surface):
    return sum(math.hypot(*arrow) for _, arrow in pieces(*surface))


def flow(field, *surface):
    total = 0.0
    for place, arrow in pieces(*surface):
        total += sum(f * a for f, a in zip(field(*place), arrow))
    return total


def net(height):
    """A surface over the round rim with radius 1, given by its height."""
    return (
        lambda u, v: (u * math.cos(v), u * math.sin(v), height(u)),
        (0.0, 1.0),
        (0.0, 2 * math.pi),
    )


NETS = {
    "flat mouth": net(lambda u: 0.0),
    "shallow bowl": net(lambda u: 0.5 * (1 - u * u)),
    "long bag": net(lambda u: 3 * (1 - u * u)),
}
FIELDS = {
    "even": lambda x, y, z: (0.5, 0.2, 0.7),
    "wheel": lambda x, y, z: (-y, x, 0.0),
    "growing": lambda x, y, z: (0.0, 0.0, 0.7 + 0.4 * z),
}

if __name__ == "__main__":
    print("surface          area     even    wheel  growing")
    for name, surface in NETS.items():
        row = [area(*surface)]
        row += [flow(field, *surface) for field in FIELDS.values()]
        print(f"{name:12s}", *(f"{abs(v):8.3f}" for v in row))
```

It prints:

```text
surface          area     even    wheel  growing
flat mouth      3.141    2.199    0.000    2.199
shallow bowl    3.829    2.199    0.000    2.513
long bag       13.035    2.199    0.000    4.084
```

The area grows from net to net. In the even stream the flux stays the same, and through the wheel goes nothing. In the growing stream, with the divergence 0.4, the difference is 0.4 times the volume below the net, as in Step 5: 0.314 for the bowl and 1.885 for the bag. (The area of the flat mouth is π = 3.142. The program says 3.141, because it replaces the round rim by 200 straight pieces.)

**Your turn.** Put a small lamp on the axis of the nets, with the field "straight out, 1/r²". Find the flux through each net, for a lamp below the mouth, for one between the mouth and the bowl, for one between the bowl and the end of the bag, and for one behind the bag. Compare each net with the mouth.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.


def lamp(height):
    """The field r / |r|^3 of a small lamp on the axis."""

    def field(x, y, z):
        far = math.hypot(x, y, z - height) ** 3
        return x / far, y / far, (z - height) / far

    return field


print("lamp at    mouth     bowl      bag   bowl - mouth   bag - mouth")
for height in (-1.0, 0.25, 2.0, 4.0):
    mouth, bowl, bag = (flow(lamp(height), *s) for s in NETS.values())
    row = [mouth, bowl, bag]
    print(f"{height:7.2f}", *(f"{v:8.3f}" for v in row), end="")
    print(f"{abs(bowl - mouth):13.3f} {abs(bag - mouth):13.3f}")
```

```text
lamp at    mouth     bowl      bag   bowl - mouth   bag - mouth
  -1.00    1.840    1.840    1.840        0.000         0.000
   0.25   -4.759    7.807    7.807       12.566        12.566
   2.00   -0.663   -0.663   11.903        0.000        12.566
   4.00   -0.188   -0.188   -0.188        0.000         0.000
```

If the lamp is not between the net and the mouth, both get the same. If it is, the difference is 12.566 = 4π, the whole sky: the light that goes *down* through the mouth counts as negative, and the light that goes up through the net as positive. The first column is a solid angle. For the lamp at −1 it is 2π(1 − cos 45°) = 1.840, as in Problem 11.

</details>
