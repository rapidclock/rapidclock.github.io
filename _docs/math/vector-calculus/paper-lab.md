---
title: "Paper Lab 16: Vector Calculus. Pérez, Gangnet and Blake 2003, and Maxwell 1865"
description: "Two papers that stand on the same small sign, ∇². In 2003 three researchers ask it to repair photographs: each lost point gets its shade from its four neighbours, and nothing else is said. In 1865 James Clerk Maxwell lets the same sign drive a field, and out of twenty equations about wires and magnets comes the speed of light. You repeat both with pencil and paper. On the way you measure a tint in the first paper's own picture that its text does not mention, and in the second one you find two signs and some numbers that cannot be right."
kind: practice
level: Advanced
time: 12 h
math: true
prereqs:
  - /math/vector-calculus/mixed-practice/
next:
  - /math/fourier-analysis/building-a-function-from-waves/
---

Two papers, 138 years apart. One repairs holiday photographs. The other explains what light is. They do not mention each other, and nobody would put them on the same shelf.

But open them at their central line, and you find the same sign in both: ∇², the Laplacian. In lesson 16.3 you learned to read it as a question to the neighbours. *How far does the mean of the neighbours lie above the middle?* It looks at nothing else. It does not know what is ten steps away.

In the first paper the question gets a fixed answer at each place, and out of that a picture arises. In the second paper the answer drives the place: where the neighbours lie higher, the middle is pulled up, more and more quickly. And out of that comes a wave.

So one question goes through the whole lab: *what does a rule about nearest neighbours settle, and what does it leave open?* In both papers you will find a place where the authors say that everything is settled, and where it is not.

The two papers do not need each other. Pérez, Gangnet and Blake are Parts 1 to 6, Maxwell is Parts 7 to 12. Take two sittings for each. You need a pocket calculator, squared paper and patience with old letters.

## The papers

- Patrick Pérez, Michel Gangnet and Andrew Blake, "Poisson Image Editing", ACM Transactions on Graphics, volume 22, number 3, July 2003, pages 313 to 318.
- J. Clerk Maxwell, "A Dynamical Theory of the Electromagnetic Field", Philosophical Transactions of the Royal Society of London, volume 155, 1865, pages 459 to 512. It was received on 27 October 1864 and read on 8 December.

The first paper has five pages of text and twelve pictures. The second has fifty-four pages in seven parts. We need Part III, where he sets up his equations, and Part VI, where the light comes in. Both are short.

The letters of Pérez, Gangnet and Blake:

- **S** is the whole picture, and **Ω** is the region that is to be changed. The authors draw a loop round something with the mouse, and Ω is what lies inside. **∂Ω** is its rim.
- $$f^*$$ is the picture that is there already, the "destination". **f** is the unknown: the shades inside Ω. **g** is a second picture from which something is taken, the "source".
- **v** is the **guidance field**, an arrow at each place. It says how the shade should change there.
- For points of the picture: $$f_p$$ is the shade of the pixel p, $$N_p$$ are its neighbours, $$\lvert N_p\rvert$$ is how many there are (four, or fewer at the edge of the picture), and $$v_{pq}$$ is the wanted step between the neighbours p and q.

Maxwell's letters get a dictionary of their own in Part 7. There are twenty of them.

## The question

*Copying does not work. Why not?* Cut a bird out of one photograph and put it into the sky of another. Even if you cut very exactly, everybody sees the edge. The bird was taken in the morning, and the sky is one of the evening. How can one say what is wrong? And how does one repair it without painting?

*What has a magnet to do with a lamp?* In 1864 there were two large, separate chapters of physics. One was about charges, currents and magnets. The other was about light. Between them there was only one narrow bridge: in 1845 Faraday had seen that a strong magnet turns the direction in which light swings, when the light goes through a piece of glass. That shows that the two have something to do with each other. It does not show that they are the same. So what made Maxwell write that they were one and the same thing?

## Part 1: A hole and its rim

An old photograph has a scratch. Some pixels are lost. A **pixel** is a point of the picture, and its shade is a number from 0 (black) to 255 (white). A colour picture is three such pictures, one each for red, green and blue, and each is treated by itself. So it is enough to understand one.

What do we put into the hole? The simplest demand: the shade should run as smoothly as it can from rim to rim. The authors write this in their equations (1) and (2). In (1) they ask for the function f whose total of $$\lvert\nabla f\rvert^2$$ over Ω is as small as possible, with the given shades on the rim. In (2) they say what such a function must obey:

$$\nabla^2 f = 0 \;\text{ inside},\qquad f = f^* \;\text{ on the rim}$$

They write Δ for ∇². And they call this f the *membrane*, because a soap film that is stretched over a bent wire takes this form. For pixels it is even simpler. In lesson 16.3 the four neighbours stood in for the Laplacian: their mean minus the middle, up to a factor. If this is 0, then

> **Each lost pixel has the mean of its four neighbours.**

That is one equation for each lost pixel, with a few unknown neighbours in it. In one row of pixels it says that each one lies in the middle between its two neighbours, so the shades run in a straight line. Between 40 and 120, three lost pixels get 60, 80 and 100. In a real picture, with two directions, it is not so simple. But nearly.

**1.** Four pixels in a square are lost. The numbers on the rim are known.

{% include figure.html name="lab16-hole" caption="A hole of four pixels and the eight pixels that touch it. The four corners outside do not touch the hole. They have no say." %}

- (a) Write down the four equations, one for each of a, b, c, d.
- (b) Add all four. What do you get for a + b + c + d?
- (c) Add the equations of a and d, then subtract them. Find a and d without solving a large system. Then b and c.
- (d) Test each of the four numbers.
- (e) The scratch lay over the button of a coat, which was darker than everything on the rim. Will the repair show it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Four times the pixel is the sum of its neighbours:

$$\begin{aligned} 4a &= 40 + 60 + b + c \\[4pt] 4b &= 90 + 110 + a + d \\[4pt] 4c &= 80 + 100 + a + d \\[4pt] 4d &= 130 + 150 + b + c \end{aligned}$$

(b) On the left stands four times the sum s. On the right stand all rim pixels, 760, and each unknown twice. So 4s = 760 + 2s, and s = 380. *The mean of the four is 95, exactly the mean of the eight on the rim.* That holds for this small square because it looks the same from all four of its corners. In a crooked hole some rim pixels count more than others.

(c) The sum of the first and the last equation: 4(a + d) = 380 + 2(b + c). And b + c = 380 − (a + d). With t = a + d that is 4t = 380 + 760 − 2t, so t = 190. The difference: 4(a − d) = 100 − 280, because b and c cancel out. So a − d = −45. Together a = 72.5 and d = 117.5.

In the same way b + c = 190 and 4(b − c) = 200 − 180, so b − c = 5. Then b = 97.5 and c = 92.5.

(d) a: (40 + 60 + 97.5 + 92.5)/4 = 290/4 = 72.5 ✓. b: (90 + 110 + 190)/4 = 97.5 ✓. c: (80 + 100 + 190)/4 = 92.5 ✓. d: (130 + 150 + 190)/4 = 117.5 ✓.

(e) No. A mean never lies below all of its neighbours. So the darkest pixel of the hole has a neighbour that is at least as dark. If this one is lost, too, it has the same shade, and the same holds for it, and so on, until you stand on the rim. (Problem 3 does this walk carefully.) So nothing in the hole is darker than the darkest pixel on the rim, which is 40. *The repair invents nothing.* It is honest and a little boring. The authors say so: for a picture this "produces an unsatisfactory, blurred interpolant".

**Answer:** (a) As above. (b) 380. (c) a = 72.5, b = 97.5, c = 92.5, d = 117.5. (d) All four are right. (e) No. No pixel in the hole can be darker than the rim.

</details>

**2.** The edge of the photograph is torn off. Two pixels u and v are lost, one above the other, and to the left of them there is nothing at all. Above u stands 50, to the right of u 70. To the right of v stands 100, and below v 90. For such places the paper has the number $$\lvert N_p\rvert$$, "a truncated neighborhood".

- (a) Each of the two has only three neighbours. Take the mean of these three, and find u and v.
- (b) Somebody says: "One needs four neighbours. I invent a fourth one on the left, and give it the shade of the pixel itself." What changes?
- (c) What does the rule in (b) say about the slope of the shades across the edge? Where did you meet such a wall with the heat?
- (d) Somebody loses the whole photograph. The hole is the picture, and there is no rim at all. What does the rule say now?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 3u = 50 + 70 + v and 3v = 100 + 90 + u. Put u = 3v − 190 into the first: 9v − 570 = 120 + v, so v = 86.25. And u = 258.75 − 190 = 68.75. Test: (120 + 86.25)/3 = 68.75 ✓.

(b) Then 4u = u + 50 + 70 + v. Take u away on both sides, and it is the equation from (a). Nothing changes.

(c) Between the last pixel and its invented neighbour there is no step. So the slope *across* the edge is 0. For heat that is an insulated wall: nothing flows through it (lesson 16.6). The two rules "I have no neighbour there" and "nothing goes through there" are one and the same.

(d) Each pixel is to have the mean of its neighbours, and no pixel is given. An even grey does it, with 0 or with 100 or with 255. And nothing but an even grey does it, as you will see in Problem 3. *The rule about neighbours makes everything smooth. How bright it is, only the rim can say.*

**Check.** Problem 12 (d) of lesson 16.5 says the same for a block with given flows through its skin: one state, up to a constant.

**Answer:** (a) u = 68.75, v = 86.25. (b) Nothing. (c) It is 0, as at an insulated wall. (d) Any even grey will do, and one cannot know which.

</details>

## Part 2: Why there is only one answer

The introduction of the paper gives two reasons for the whole method. The second is a sentence of mathematics:

> "Secondly, a scalar function on a bounded domain is uniquely defined by its values on the boundary and its Laplacian in the interior. The Poisson equation therefore has a unique solution and this leads to a sound algorithm."

*Poisson's equation* is ∇²f = something given. If the something is 0, it is Laplace's. You have proved the sentence in Problem 12 of lesson 16.5, with a flux through a skin. For pixels there is a proof that needs no integral at all, and one sees better what it rests on.

**3.** Two people repair the same hole. Both obey the same equations with the same rim. Let w be the first result minus the second, pixel by pixel.

- (a) What is w on the rim? What rule does w obey inside the hole?
- (b) Look at the pixel with the largest w in the whole hole. What do you know about its neighbours? And about theirs?
- (c) Finish the proof that w = 0 everywhere.
- (d) Where in this proof did you use the rim? What happens for a hole that is the whole picture?
- (e) The paper says that the equations form a "positive-definite system". Is that true in the case (d)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) On the rim w = 0, because both have the given shades there. Inside, each of the two results obeys the same equation. Subtract, and what is given falls out. So w has at each place exactly the mean of its neighbours.

(b) Its neighbours are not larger, and their mean is just as large. So they must all be *equally* large. (If one of four people is younger than 40 and none is older, their mean age is not 40.) The same holds for the neighbours of the neighbours, as long as we stay in the hole.

(c) Walk on from neighbour to neighbour, towards the rim. (Not towards a torn edge as in Problem 2. There the walk would end without an answer.) At some time you reach the rim, and there is the same value once more. But on the rim it is 0. So the largest w is 0. With the smallest w it goes in the same way. So w = 0, and the two repairs agree everywhere.

(d) At the end of the walk. Without a rim one never gets there. Then all one learns is that w is the same everywhere. *One single known pixel would be enough to settle the rest.*

(e) No. "Positive definite" (lesson 12.14) means that the form $$\mathbf x^{\mathsf T}A\,\mathbf x$$ is above 0 for every **x** except **0**. Here it is the sum of all squares of steps between neighbours, the steps to the rim included (with 0 on the rim). If there is a rim, it is 0 only for **x** = **0**. Without a rim it is also 0 for an even grey. Then the matrix has the eigenvalue 0, and it has no inverse.

**Check.** In Problem 1 the matrix has 4 on the diagonal and −1 for each pair of neighbours. (1, 1, 1, 1) becomes (2, 2, 2, 2), (1, 0, 0, −1) becomes (4, 0, 0, −4), and (1, −1, −1, 1) becomes (6, −6, −6, 6). The eigenvalues are 2, 4, 4 and 6, all above 0 ✓.

**Answer:** (a) 0 on the rim, and inside the mean of its neighbours. (b) All are equally large. (c) So this value also stands on the rim, and there it is 0. (d) At the end. Without a rim an even grey remains open. (e) No, only if the hole has a rim.

</details>

*Read closely.* In that case the paper itself uses other words. In the section on lighting it describes a method of Fattal, Lischinski and Werman, which solves the equation "over the whole image domain under the Neumann boundary conditions". That is the insulated edge of Problem 2. Then a constant is left open, and one has to settle it by hand, for example by keeping the mean brightness. These three say so in their own paper of 2002: the solution is "defined up to a single additive term", and they shift and scale the picture at the end. Pérez, Gangnet and Blake do not pass the warning on. In a program you notice it by a division by 0, or by a picture that is suddenly much too bright. *Whenever somebody writes "unique", ask what holds it in place.*

**4.** Now the other half: the total of the squares is smallest. For pixels the authors write, as equation (6), the sum over all pairs of neighbours of $$(f_p - f_q - v_{pq})^2$$. In this part all $$v_{pq}$$ are 0.

- (a) Take the hole of Problem 1 with your solution. Add up the squares of all twelve steps: eight to the rim and four inside.
- (b) Somebody fills the hole with 95 everywhere, the mean of the rim. What is the total now?
- (c) Move only a, and keep b, c, d. Show with a derivative that the total is smallest when a is the mean of its four neighbours.
- (d) Let w be the difference between the filling with 95 and yours. Find the total of the squares for w alone, with 0 on the rim. Compare with (a) and (b). What do you see, and why?
- (e) In (6) the sum goes over pairs ⟨p, q⟩, and by the paper's definition ⟨p, q⟩ and ⟨q, p⟩ both occur. Does this change the solution?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Pixel a: 32.5² + 12.5² = 1,212.5. Pixel b: 7.5² + 12.5² = 212.5. Pixel c: 12.5² + 7.5² = 212.5. Pixel d: 12.5² + 32.5² = 1,212.5. Inside: a to b 25² = 625, a to c 20² = 400, b to d 20² = 400, c to d 25² = 625. Together 2,850 + 2,050 = **4,900**.

(b) Inside all steps are 0. At the rim: 55² + 35² = 4,250 for a, 5² + 15² = 250 for b, 15² + 5² = 250 for c, 35² + 55² = 4,250 for d. Together **9,000**.

(c) The part with a is (a − 40)² + (a − 60)² + (a − b)² + (a − c)². Its derivative is 2(4a − 40 − 60 − b − c). It is 0 exactly if a is the mean, and since the parabola opens upwards, this is the lowest point. So in the best filling this must hold for each pixel. That is one direction. The other one, that a filling which obeys the rule is really the best, comes in (d). Together they say: *the rule about the neighbours and the smallest total are two ways to say the same thing.*

(d) w = (22.5, −2.5, 2.5, −22.5). To the rim each pixel has two steps: 2 · 22.5² + 2 · 2.5² + 2 · 2.5² + 2 · 22.5² = 2,050. Inside 25² + 20² + 20² + 25² = 2,050. Together 4,100. And 4,900 + 4,100 = 9,000. It is Pythagoras: the solution and every departure from it stand at right angles to each other. Why every one? A step of the other filling is a step of the solution f plus a step of w. Its square brings a mixed part, 2 · (step of f) · (step of w). Add up the mixed parts, and sort them by the pixels: each $$w_p$$ stands there times 2 · ($$4f_p$$ − the sum of the neighbours of p). By the rule this bracket is 0, and on the rim w is 0. So nothing mixed is left, whatever w is. That is part (e) of Problem 12 in lesson 16.5, counted instead of integrated. So *every* other filling is worse, and you know by how much.

(e) No. Then every square is counted twice, the whole sum doubles, and its lowest point stays where it is.

**Check.** The largest steps in your solution, 32.5, lie at the two opposite corners. The filling with 95 has its steps all at the rim, up to 55. That is a visible seam.

**Answer:** (a) 4,900. (b) 9,000. (c) The derivative is 2(4a − 100 − b − c). (d) 4,100, and 4,900 + 4,100 = 9,000. (e) No.

</details>

## Part 3: Copy the steps, not the shades

Here is the idea that made the paper famous. What do we see in a picture? Hardly the shades themselves. In the introduction the authors refer to experiments with people: slow changes of brightness are hardly noticed, and sharp ones at once. So what you should take from the bird is not how dark each point is. You should take *how the shade changes from point to point*. These steps are the gradient ∇g of the source.

{% include figure.html name="lab16-seam" caption="Pictures made of dots, the larger the darker. Left, a bird has been cut out of a bright morning sky and put into an evening sky that is darker towards the bottom. A piece of its own sky has come with it. Right, only its steps have been copied." %}

But a hole has a rim, and there the evening sky is given. So: *find the f whose steps are as close as possible to those of g, and that fits on the rim.* That is equation (3), with **v** = ∇g. And as in Problem 4 the smallest total gives an equation, (4) and (10):

$$\nabla^2 f = \nabla\cdot\mathbf v = \nabla^2 g$$

For pixels do Problem 4 (c) once more, now with the wanted steps in it. The part of the total that contains $$f_p$$ is the sum of $$(f_p - f_q - v_{pq})^2$$ over the four neighbours q. At the lowest point its derivative is 0, and this says:

> **Four times the pixel minus the sum of its neighbours = the sum of the four wanted steps $$v_{pq}$$.**

This is equation (7). It holds for any wanted steps, wherever they come from, and the program at the end of the page does nothing else. If the steps come from one source, then $$v_{pq} = g_p - g_q$$, equation (11), and the right side is four times the pixel minus the sum of its neighbours *in g*. So this number must be the same in f as in g. The paper has a "helpful alternative way" to say this, its equation (5). The difference f − g has the Laplacian 0. So it is a membrane:

> **New picture = source + a membrane that brings the rim into order.**

**5.** One row of five pixels. In the evening picture the two outer ones have the shades 50 and 80. The source has 200, 210, 230, 215, 220. The middle three are to be copied.

- (a) Just copy them. What are the steps at the two edges?
- (b) How far does the source miss at the left rim and at the right rim? Lay a straight line between the two misses, and add it to the source.
- (c) Test the middle pixel with the paper's rule: twice the pixel minus its two neighbours must be the same number in f and in g.
- (d) The brightest pixel was the third one in the source. Which is it now? By how much does it stand out against its two neighbours, before and after?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From 50 to 210 is a step of 160, and from 215 to 80 a step of 135. In the source the steps are at most 20. *That is the seam.*

(b) Left: 50 − 200 = −150. Right: 80 − 220 = −140. In between a straight line: −150, −147.5, −145, −142.5, −140. Add it: **62.5, 85, 72.5**.

{% include figure.html name="lab16-strip" caption="Above, the source. Below, the new row. Between them lies the membrane, in one direction simply a straight line. The hump in the middle has come along unchanged, only much darker." %}

(c) In g: 2 · 230 − 210 − 215 = 35. In f: 2 · 85 − 62.5 − 72.5 = 35 ✓.

(d) Still the third one. Before it stood 20 and 15 above its neighbours, now 22.5 and 12.5. The *mean* is 17.5 both times. The line is not level, so each step has got 2.5 more or less. The bump in the sense of the Laplacian is exactly the old one.

**Check.** The steps in f are 12.5, 22.5, −12.5, 7.5. Those in g are 10, 20, −15, 5. Each has grown by 2.5, and the misfit of 10 is shared equally between four steps ✓.

**Answer:** (a) 160 and 135. (b) 62.5, 85, 72.5. (c) 35 both times. (d) The third one. 20 and 15 before, 22.5 and 12.5 after.

</details>

**6.** The cloning tool has a virtue that surprises everybody: you need not cut exactly. The authors say that "very loose lasso selections" are enough. Why? And what happens to the numbers?

- (a) A bird flies in front of an even morning sky with the shade 180. You draw a wide loop round it, so that the rim lies in the sky everywhere. The evening sky into which it goes is also even, with the shade 90. What does the membrane look like? What becomes of a feather with the shade 60?
- (b) Would another loop, a tighter one or one with corners, give another bird?
- (c) The bird has a white spot with the shade 250. It is to go into a sky with the shade 200. What comes out? What will a program do with it?
- (d) In which pictures does the exact loop suddenly become important again?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At each place on the rim the source misses by 90 − 180 = −90. A membrane with the same height all round is flat. So everything is lowered by 90, and the feather gets **−30**. That is not a shade. See (c).

(b) No, as long as the loop runs through even sky in both pictures. The membrane is −90 for every loop. *The rim may lie anywhere where nothing happens.* That is why a loose loop is not only allowed, but better than a tight one.

(c) The miss is 200 − 180 = +20, and the white spot gets 270. But 255 is the brightest shade there is. A program must cut it off, and then the white spot has lost its details. In (a) it must cut off at 0, and all feathers darker than 90 become equally black. *The equation knows nothing of the limits 0 and 255.* The paper does not mention it.

(d) When the rim runs through something that is not even, in one of the two pictures. Then the miss changes along the rim, and the membrane carries this change inside. That is the next problem.

**Check.** The steps of the bird are the same in both pictures: the feather is 120 darker than its sky, before and after.

**Answer:** (a) It is flat, −90. The feather gets −30. (b) No. (c) 270, which does not exist. It is cut off at 255. (d) If the rim crosses something uneven in one of the two pictures.

</details>

**7.** Figure 8 of the paper shows an aeroplane that is put into a sky close to a red rock. The selected region touches the rock, and the result has a dark smear between the two. The authors say that the object "bleeds into it".

Take the square hole of Problem 1 as the smallest model. Source and destination agree on the whole rim, except at one pixel: to the left of a the destination is darker by 200, because the rock begins there.

- (a) Put the miss e at this one place and 0 at the seven others. Find the membrane at a, b, c and d, as parts of e.
- (b) How many shades does each of the four pixels lose for e = −200?
- (c) A larger hole, 12 by 12 pixels, whose rim touches the rock with four pixels: the picture in the solution shows the membrane. How far does the blood run?
- (d) Give the user two pieces of advice.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With the shortcut of Problem 1: the sum s = e/2. For t = a + d you get 4t = e + 2(e/2 − t), so t = e/3. And a − d = e/4. So a = 7e/24 and d = e/24. Further b + c = e/2 − e/3 = e/6, and b − c = 0. So **b = c = e/12**.

(b) a loses 58, b and c lose 17, and d loses 8. The pixel next to the rock is dragged most.

(c) See the picture. Next to the rock the membrane has two thirds of its full strength, two pixels further one third, and in the middle of the hole one seventh. It does not end anywhere. It only gets weaker.

{% include figure.html name="lab16-bleed" caption="The membrane in a hole of 12 by 12 pixels. The rim is dark at four places on the left, and right everywhere else. The larger the dot, the more of the darkness has got inside." %}

(d) First: let the rim keep away from other objects, by a few pixels at least. Second: if that is not possible, do not copy all steps. Take at each place the larger one of the two pictures. That is the tool of the next part, and the authors show in the same figure that the smear goes away.

**Check.** The four parts are 7/24, 2/24, 2/24 and 1/24. Together 12/24, one half, as the sum demands ✓. Pixel a: (e + 2e/12)/4 = 7e/24 ✓.

**Answer:** (a) 7e/24, e/12, e/12, e/24. (b) 58, 17, 17 and 8. (c) Over the whole hole, ever weaker. (d) Keep the rim away from other things, or mix the steps.

</details>

## Part 4: Whose step is stronger?

So far the source has won everywhere inside the loop. Nothing of the old picture is left there. The paper names cases in which one wants both: writing on a wall whose bricks should shine through, or a rainbow over a landscape. Its Figure 6 puts something handwritten on a brick wall in four ways, and three of them look bad. (What is written there is "∇f". Look it up. The authors had fun.)

**8.** The authors first try the obvious way: take the mean of both guidance fields, **v** = ½∇f\* + ½∇g. They report that this has "the effect of washing out the textures".

- (a) With **v** = ∇f\* alone, what does the method give? With **v** = ∇g alone it gives the clone; call it h.
- (b) Show without any calculation with pixels that the mean of the fields gives the picture ½f\* + ½h.
- (c) A wall has the shades 100, 120, 100, 120, 100, 120, 100 in one row. The source is a white sheet with 250 everywhere, and a pen stroke of 170 in the middle pixel. The two outer pixels are the rim. Find h, and then the mean.
- (d) By how much do the grain of the wall and the pen stroke stand out now, compared with before? What is the general rule?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The old picture itself. It has exactly the wanted steps and fits on the rim, so the total of the squares is 0, and it cannot be smaller.

(b) The equation ∇²f = ∇ · **v** is linear. If f\* belongs to the first field and h to the second, then ½f\* + ½h belongs to the mean of the fields. On the rim both are equal to f\*, so their mean is too. And there is only one solution (Problem 3). *One need not solve anything. Laying two photographs on top of each other half and half does the same.*

(c) The miss is 100 − 250 = −150 on both sides, so h = 100, 100, 100, 20, 100, 100, 100. The mean with the wall: **100, 110, 100, 70, 100, 110, 100**.

(d) The grain was 20 and is 10. The step into the stroke was −80 in the sheet and +20 in the wall, and is now −30. Every step is the mean of the two steps at this place. So where one of the pictures is even, the other one loses half of its contrast.

**Check.** At the fourth pixel: (120 + 20)/2 = 70 ✓.

**Answer:** (a) f\*. (b) The equation is linear, and the rim is the same. (c) h = 100, 100, 100, 20, 100, 100, 100. The mean is 100, 110, 100, 70, 100, 110, 100. (d) Both have half of their steps.

</details>

**9.** So the authors give up being fair. At each place they take the *stronger* of the two steps, whole, and forget the other one. That is their equation (12), and for pixels (13).

- (a) Do it with the row of Problem 8. Write down the six steps of the wall and of the sheet, pick, and build the new row.
- (b) Another row. The wall is 100, 100, 130, 130, 130, 100, 100, with a bright board. The sheet is 50, 50, 50, 50, 50, 110, 50, with a bright dot. Pick the stronger steps. If you start at 100 and follow them, where do you arrive?
- (c) The rim demands 100. Which row has the smallest total of $$(f_p - f_q - v_{pq})^2$$?
- (d) The wall ends as high as it began, and so does the sheet. Why does the mixture not? And in Problem 5 all steps came from *one* picture, and still there was a misfit. Where did that one come from?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Wall: +20, −20, +20, −20, +20, −20. Sheet: 0, 0, −80, +80, 0, 0. Picked: +20, −20, −80, +80, +20, −20. The new row is **100, 120, 100, 20, 100, 120, 100**. The grain is there in full, and the stroke too.

{% include figure.html name="lab16-mixed" caption="The mean of the two fields (above) halves everything. If the stronger step wins (below), the grain and the stroke are both there in full." %}

(b) Wall: 0, +30, 0, 0, −30, 0. Sheet: 0, 0, 0, 0, +60, −60. Picked: 0, +30, 0, 0, +60, −60. The sum is +30. So one arrives at 130 and not at 100. *The way down from the board has been thrown away, because at the same place the dot was stronger.*

(c) The six steps must add up to 0, and they want 30. Each one has to give way a little. If the changes are e₁ to e₆ with the sum −30, the sum of their squares is smallest when all are equal (lesson 13.8: with a fixed sum all slopes $$2e_i$$ must be the same). So each step gets −5: −5, +25, −5, −5, +55, −65. The row is **100, 95, 120, 115, 110, 165, 100**.

(d) All steps of *one* picture add up to the difference between its own two ends. Here this is 0 for the wall and 0 for the sheet. But the picked steps come partly from the one and partly from the other, and then nothing holds their sum at 0. In Problem 5 the steps of the source added up to its own +20, but the rim demanded +30. That misfit came from the rim. In one row both are mended in the same way: the misfit is shared equally. The trouble that *only* a mixture can make needs two directions. It is the next problem.

**Check.** 100 − 5 + 25 − 5 − 5 + 55 − 65 = 100 ✓. The dot stands 55 and 65 above its neighbours, the board 25 on the left. All a little wrong, nothing very wrong.

**Answer:** (a) 100, 120, 100, 20, 100, 120, 100. (b) At 130. (c) 100, 95, 120, 115, 110, 165, 100. (d) Steps from one picture add up to the difference of its own ends, here 0. Nothing does this for a mixture. In Problem 5 the rim demanded another difference than the source had.

</details>

**10.** In a real picture there are not only rows. The authors write that their method "allows non-conservative guidance fields to be used". *Conservative* means: a field that is the gradient of something (lesson 16.2). Look at a single small square of four pixels.

| place | wall | sheet |
| --- | --- | --- |
| top left | 0 | 0 |
| top right | 30 | 0 |
| bottom left | 0 | 0 |
| bottom right | 0 | 40 |

- (a) Pick the stronger step for each of the four sides of the square. Go round once: right, down, left, up. What is the sum?
- (b) What would it be for the steps of any real picture? So what cannot exist?
- (c) What does the method do then? Which words of the introduction say it?
- (d) At another place the wall changes by 30 to the right and by 5 downwards, and the sheet by 10 to the right and by 20 downwards. Which arrow does (12) take? Which steps does (13) take? The paper calls (13) "the discrete counterpart" of (12). Is it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Top, to the right: 30 against 0, take +30. Right side, downwards: the wall falls by 30, the sheet rises by 40, take +40. Bottom, to the left: the wall 0, the sheet falls by 40, take −40. Left side: 0. The sum is **+30**.

{% include figure.html name="lab16-loop" caption="The four picked steps. After one round you are 30 higher than at the start." %}

(b) It would be 0, because after one round you are back at the same pixel with the same shade. So there is **no** picture that has these four steps. It is the staircase of the hiker who only goes up and comes back to the same place. In the language of 16.3: the field has a curl.

(c) It takes the picture whose steps come as close as possible. In the introduction: the result follows the guidance field "as closely as possible". In ∇²f = ∇ · **v** only the divergence of **v** counts. The curl of **v** is lost without a word.

(d) The arrow of the wall is √(30² + 5²) = 30.4 long, that of the sheet √(10² + 20²) = 22.4. So (12) takes the whole arrow of the wall, (30, 5). But (13) asks for each pair of neighbours separately. To the right it takes 30 from the wall, downwards 20 from the sheet: (30, 20). *That is an arrow that neither of the two pictures has.* So (13) is not (12) on a grid, but another rule. It works well. But who programs (12) will not get exactly the pictures of the paper.

**Check.** The length of (30, 20) is 36.1, more than both. In each direction (13) takes the longer step, so its arrow is never shorter than that of (12).

**Answer:** (a) +30. (b) 0. There is no such picture. (c) It takes the one with the nearest steps. (d) (12) takes (30, 5), (13) takes (30, 20). They are two different rules.

</details>

*Read closely.* In section 2 the picture f\* is defined "over S minus the interior of Ω", that is, everywhere except in the hole. In (12) and (13) the authors take the gradient of f\* *inside* the hole. The definition has quietly become wider. Here this does no harm, because with a photograph in one's hand one has the shades inside, too. With a real scratch one has not, and then this tool is not available. *If a letter does something in section 3 that it could not do in section 2, look for the place where it changed.*

## Part 5: One picture alone

One does not need a second picture. One can take the steps of the picture itself, change them, and put it together again. The paper shows four such tools. Three of them follow.

**11.** *Flattening*, equation (15): keep a step only where an edge lies, and set all others to 0. *Lighting*, equation (16): change the length of every arrow,

$$\mathbf v = \alpha^{\beta}\,\lvert\nabla f^*\rvert^{-\beta}\;\nabla f^*$$

with β = 0.2 and α = one fifth of the mean length of the arrows. Here f\* is the *logarithm* of the brightness.

- (a) One row of a skin with small pores and the edge of a sleeve: 100, 104, 99, 102, 160, 163, 158, 161. The two ends are the rim. Keep only steps of more than 20 and put the row together again.
- (b) What has become of the pores, the edge, and the slow drift?
- (c) By which factor does (16) change an arrow that has the mean length? One of five times the mean, one of a fifth, one of a hundredth?
- (d) What does (16) do to an even place, with the arrow **0**? And what does a program do with it?
- (e) Why the logarithm? Compare the steps from 20 to 30 and from 100 to 150.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The steps are +4, −5, +3, +58, +3, −5, +3. Kept: 0, 0, 0, +58, 0, 0, 0. The rim demands 161 − 100 = 61. The missing 3 are shared among seven steps, 0.43 each. The row: 100, 100.4, 100.9, 101.3, 159.7, 160.1, 160.6, 161.

(b) The pores are gone. The edge has 58.4 and not 58. And the slow drift has come back, shared evenly, although nobody asked for it. *What the rim demands comes back in any case.*

(c) The factor is $$(\alpha/\lvert\nabla f^*\rvert)^{0.2}$$. With r for the length in units of the mean it is $$(0.2/r)^{0.2}$$. For r = 1: $$0.2^{0.2}$$ = **0.72**. For r = 5: $$0.04^{0.2}$$ = **0.53**. For r = 0.2: **1**. For r = 0.01: $$20^{0.2}$$ = **1.82**. So α is the length that stays as it is. Longer arrows become shorter, shorter ones longer. Large contrasts shrink, and small ones that were lost in the dark come out.

(d) The new length is $$\alpha^{0.2}\,\lvert\nabla f^*\rvert^{0.8}$$, and this goes to 0 when the arrow does. So an even place stays even. But a program that calculates the factor first has 1 divided by 0 there, and then infinity times 0. The result is "not a number", and with the next round of means it eats its way through the whole picture. *Write the formula with the exponent 0.8, or treat this case separately.*

(e) From 20 to 30 and from 100 to 150 is the factor 1.5 both times. If you light the same thing five times as strongly, all shades grow by the same factor, and the steps of the logarithm stay the same: ln 1.5 = 0.405. So with the logarithm one treats *the thing*, and not the light that falls on it.

**Check.** In (a) the seven steps add up to 6 · 0.43 + 58.43 = 61.0 ✓.

**Answer:** (a) 100, 100.4, 100.9, 101.3, 159.7, 160.1, 160.6, 161. (b) Gone, kept, back again. (c) 0.72, 0.53, 1, 1.82. (d) It stays even. A naive program divides by 0. (e) Equal ratios get equal steps.

</details>

**12.** *The flower in Figure 11.* A yellow flower stands in front of dark green leaves. The whole picture is to become grey, except the flower. The recipe: f\* is the grey version of the picture, and g is the coloured one. Draw a loose loop round the flower and solve ∇²f = ∇²g, for red, green and blue separately. No exact cutting is necessary.

For the grey version one takes the **luminance** 0.299 R + 0.587 G + 0.114 B. (The paper does not say which weights it uses. These are the usual ones.) The loop in the figure runs through leaves with the mean colour (42, 63, 24).

- (a) How bright is the grey at such a place on the rim?
- (b) By how much does the source miss there, in red, in green and in blue?
- (c) Assume that the rim is like this everywhere. What does the membrane look like, and what becomes of a petal with the colour (215, 191, 23)?
- (d) We have measured this petal in the two pictures of the PDF file. Left it has (215, 191, 23), in the middle (225, 179, 49). Compare.
- (e) The authors write that the result "seems to offer also a precise segmentation of the object for free", and that this is not so, because "there is some residual contamination of the destination image outside the object". What do they not say?
- (f) How would you save the colour of the flower?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 0.299 · 42 + 0.587 · 63 + 0.114 · 24 = 12.6 + 37.0 + 2.7 = 52.3.

(b) In red 52.3 − 42 = **+10**, in green 52.3 − 63 = **−11**, in blue 52.3 − 24 = **+28**.

(c) Three flat membranes with these heights. The petal becomes (225, 180, 51).

(d) Measured: +10 in red, −12 in green, +26 in blue. *The membrane is there, in the printed picture, with the predicted sign in all three colours and nearly the right size.* (The rim is not the same everywhere, so more cannot be expected.) If you know it, you also see it. On the left the flower is lemon yellow, in the middle it is golden.

(e) That the flower itself has changed. It should be the one thing in the picture that keeps its colour. What was taken from the leaves to make them grey has been put into the flower.

(f) Let the loop run through places that are already grey, if there are any. Or put the miss right differently: first make the leaves near the loop grey by hand. Or cut out exactly after all, and copy the flower as it is, *without* a membrane. (An exact loop *with* the membrane does not help. Just outside the petals the rim lies in the leaves again, with the same miss. And where it touches a petal, it is much worse. The grey of a petal is 179, so there the misses are 179 − 215 = −36, 179 − 191 = −12 and 179 − 23 = +156, and the yellow is gone.) With a flower in front of a *grey* wall the miss is 0, and the recipe is perfect.

**Check.** The luminance of the change is 0.299 · 10.3 − 0.587 · 10.7 + 0.114 · 28.3 = 0.0. The membrane changes the tint and not the brightness, so one does not notice it at once.

**Answer:** (a) 52.3. (b) +10, −11, +28. (c) Flat. (225, 180, 51). (d) +10, −12, +26. It fits. (e) The flower has changed its colour, too. (f) Lead the loop through grey places, or cut out exactly.

</details>

*Read closely.* The last tool makes tiles: a picture that can be laid side by side without a seam. For this the authors set the rim itself. The upper and the lower border both get their mean, "and similarly for the east and west borders". But what about the pixel in the corner? It belongs to two borders. The first rule gives it the mean with the corner below, the second the mean with the corner to the right. In general these are two different numbers, and the paper is silent. (With the four neighbours, no lost pixel ever asks the corner. So the equations do not notice it. But in the finished wall there is a dot wherever four tiles meet. Take the mean of all four corners.) *Two rules for the same thing: always look at the place where both apply.*

## Part 6: How long does it take?

The system for a small hole is quickly solved. A region of 60,000 pixels is a system of 60,000 equations. The authors report: "0.4 s. per system on a Pentium 4 for a disk-shaped region of 60,000 pixels". Full elimination as in lesson 12.6 would need n³/3, about 7 · 10¹³ multiplications, and that takes hours. (If one uses the many zeros cleverly, it becomes some 10⁹.) The authors take another way, which needs no table at all. One lets the pixels talk to each other.

**Gauss-Seidel iteration** is the name for the simplest way. Start with anything. Go through the hole, pixel by pixel, and give each one the mean of its four neighbours, as they are at this moment. Then begin again.

**13.** Take the hole of Problem 1, and start with 0 everywhere.

- (a) Make one round, in the order a, b, c, d.
- (b) Make a second round.
- (c) The true values are 72.5, 97.5, 92.5 and 117.5. How large are the errors after the first round, and after the second? What factor do you find?
- (d) After how many rounds is every error below 0.1?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) a = (100 + 0 + 0)/4 = 25. b = (200 + 25 + 0)/4 = 56.25. c = (180 + 25 + 0)/4 = 51.25. d = (280 + 56.25 + 51.25)/4 = 96.88.

(b) a = (100 + 107.5)/4 = 51.88. b = (200 + 51.88 + 96.88)/4 = 87.19. c = (180 + 148.76)/4 = 82.19. d = (280 + 169.38)/4 = 112.34.

(c) After the first: 47.5, 41.25, 41.25, 20.6. After the second: 20.6, 10.3, 10.3, 5.2. From there on each round makes every error four times smaller. Why every time? After the first round b and c are wrong by twice as much as d, say by 2x, 2x and x. In the next round a is wrong by (2x + 2x)/4 = x, then b and c by (x + x)/4 = x/2, then d by (x/2 + x/2)/4 = x/4. It is the old pattern, four times smaller.

(d) After the third 5.2, 2.6, 2.6, 1.3. After the fourth 1.3, after the fifth 0.32, after the sixth 0.08. So **six** rounds.

**Check.** a after round 2 is 72.5 − 20.6 = 51.9 ✓.

**Answer:** (a) 25, 56.25, 51.25, 96.88. (b) 51.88, 87.19, 82.19, 112.34. (c) A factor of 4 per round. (d) Six.

</details>

That sounds wonderful. But news travels only from neighbour to neighbour, and in a large hole the middle is far away from the rim.

**14.** Take a square hole with n pixels on each side. The error obeys the rule of the neighbours with 0 on the rim. The most stubborn error is one large hump: at the place (i, j) it has the height

$$\sin\frac{\pi i}{n+1}\cdot\sin\frac{\pi j}{n+1}$$

- (a) Let all pixels take the mean of their neighbours at the same moment. Show that the hump keeps its form and shrinks by the factor cos(π/(n + 1)). Test it for n = 2.
- (b) In a round of Gauss-Seidel the later pixels already use the new values. It counts as two of the rounds in (a). Check this with the factor 4 of Problem 13.
- (c) 60,000 pixels are about a square with n = 244. How many rounds of Gauss-Seidel does it take until the hump is a thousand times smaller?
- (d) A computer of 2003 made about 3 thousand million ticks in a second. Can it do this in 0.4 seconds?
- (e) The authors write "Gauss-Seidel iteration *with successive overrelaxation*". This **overrelaxation** means: do not only go to the mean, but beyond it, by a factor ω between 1 and 2. For the best ω = 2/(1 + sin(π/(n + 1))) each round shrinks the error, in the long run, to about ω − 1 of what it was. How many rounds now? And how many ticks are there for one pixel?
- (f) The side of the hole is doubled. How much longer do both methods take?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The neighbours to the left and to the right: sin(x + δ) + sin(x − δ) = 2 sin x cos δ, with δ = π/(n + 1) (lesson 6.8). The factor in j is the same for both. So the sum of the two is 2 cos δ times the middle. The two above and below give the same. The mean of the four is cos δ times the middle ✓. For n = 2 it is cos 60° = ½.

(b) ½ · ½ = ¼ ✓.

(c) δ = π/245 = 0.012823, and cos²δ = 1 − 0.0001644. ln 1,000 = 6.908. So 6.908/0.0001644 = **42,000 rounds**.

(d) 42,000 rounds with 60,000 pixels are 2.5 · 10⁹ means. In 0.4 s the computer has 1.2 · 10⁹ ticks. That would be half a tick for each mean of four numbers. Impossible.

(e) ω = 2/1.012823 = 1.9747. The factor is 0.9747, its logarithm −0.02565, and 6.908/0.02565 = **270 rounds**. That makes 1.6 · 10⁷ means, and 1.2 · 10⁹/1.6 · 10⁷ = 75 ticks for each. That is plausible. (In practice one needs about twice as many rounds, because the beginning goes more slowly. The program at the end of the page shows it. Then there are 37 ticks, and that is enough, too.)

{% include figure.html name="lab16-rounds" caption="Rounds that are necessary until the error is a thousand times smaller, against the side of the hole. Both axes are logarithmic. The slopes are 2 and 1." %}

(f) The number of pixels grows four times. Plain Gauss-Seidel needs four times as many rounds, together **16 times**. With overrelaxation the rounds only double, together **8 times**. (The second method of the paper, multigrid, repairs a coarse picture first and then a finer one. Then the number of rounds hardly grows, and it takes 4 times.)

**Check.** The formula for ω also works for n = 2: ω = 2/(1 + 0.866) = 1.072, and the factor is 0.07 and not 0.25.

**Answer:** (a) cos δ. For n = 2 it is ½. (b) ¼. (c) About 42,000. (d) No. It would have half a tick per mean. (e) About 270, with 75 ticks each. (f) 16 times and 8 times.

</details>

*Read closely.* The three words "with successive overrelaxation" stand in a half-sentence. With plain Gauss-Seidel the paper's promise of a tool for the hand would be worthless: the user would wait for about a minute after each stroke. (The sentence names multigrid as a second method, and gives the 0.4 seconds for both. That one is fast, too.) *When a paper reports a time, calculate roughly whether it is possible. If it is not, you have overlooked a word.*

## Part 7: Twenty letters

Now the second paper. Put the first one away, but keep the sign ∇² in your mind.

Maxwell had no arrows in bold type. He writes each arrow as three letters, one for each direction, and each law as three lines. And his signs for the derivatives are all the same: where he writes d/dx, we write ∂/∂x. With this dictionary you can read him:

| his letters | his name | today |
| --- | --- | --- |
| F, G, H | momentum | **A** |
| α, β, γ | magnetic force | **H** |
| P, Q, R | electromotive force | **E** |
| p, q, r | conduction | **J** |
| f, g, h | displacement | **D** |
| p′, q′, r′ | total current | **C** |
| e | free electricity | ρ |
| Ψ | potential | Ψ |

Six times three and two single ones, that is twenty. Three further letters belong to the material: **μ** for the magnetism, **k** for the "electric elasticity", and **ϱ** for the electrical resistance.

Two of the names need a word. The *displacement* is his own idea. In lesson 16.7 it was the second term in the fourth sentence. He imagines that in every insulator, and also in empty space, electricity is held by springs. If a force pulls, it gives way a little. The *momentum* is new for you. In 16.7 there were only **E** and **B**. Maxwell has a third field behind them, from which both are made. Today it is called the **vector potential**. Think of a bank: **B** and **E** are what you can see on your statement. **A** and Ψ are how the bank keeps its books.

His equations, with the letters in brackets that he gave them, and for bodies that do not move:

$$\begin{aligned} \mathbf C &= \mathbf J + \frac{\partial\mathbf D}{\partial t} &&\text{(A)} \\[8pt] \mu\mathbf H &= \nabla\times\mathbf A &&\text{(B)} \\[8pt] \nabla\times\mathbf H &= 4\pi\,\mathbf C &&\text{(C)} \\[8pt] \mathbf E &= -\frac{\partial\mathbf A}{\partial t} - \nabla\Psi &&\text{(D)} \end{aligned}$$

$$\begin{aligned} \mathbf E &= k\,\mathbf D &&\text{(E)} \\[8pt] \mathbf E &= -\varrho\,\mathbf J &&\text{(F)} \\[8pt] \rho + \nabla\cdot\mathbf D &= 0 &&\text{(G)} \\[8pt] \frac{\partial\rho}{\partial t} + \nabla\cdot\mathbf J &= 0 &&\text{(H)} \end{aligned}$$

The 4π in (C) comes from his units. If one measures currents in amperes, a constant stands there, as in lesson 16.7.

**15.** Compare with the four sentences of lesson 16.7.

- (a) Write the first line of (B) as Maxwell does, with α, G, H, y and z. Then the first line of (C).
- (b) Which of our four sentences is (C)? Which one is (G)?
- (c) *B begins nowhere*, ∇ · **B** = 0, is not on his list. Show that it follows from (B), with **B** = μ**H**.
- (d) The law of induction, ∇ × **E** = −∂**B**/∂t, is not there either. Show that it follows from (B) and (D).
- (e) How many of his twenty quantities can one measure with instruments that stand at one place?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The first line of a curl is "third by y minus second by z":

$$\begin{aligned} \mu\alpha &= \frac{dH}{dy} - \frac{dG}{dz} \\[8pt] \frac{d\gamma}{dy} - \frac{d\beta}{dz} &= 4\pi p' \end{aligned}$$

(b) (C) together with (A) is our fourth sentence: the curl of the magnetic field is the current plus the growth of the electric field. (G) is our first one: charge is where the field begins. But it has a sign that surprises. We come to it in Part 8.

(c) ∇ · **B** = ∇ · (∇ × **A**) = 0, because the divergence of a curl is always 0 (lesson 16.3). *Who writes B as a curl has already said that it begins nowhere.*

(d) Take the curl of (D). ∇ × ∇Ψ = **0**, because a gradient has no curl. What is left is −∂(∇ × **A**)/∂t = −∂**B**/∂t ✓.

(e) All but four. **H** with a needle, **E** with a small charge, currents, charges and displacements through their effects. But **A** and Ψ occur only behind a derivative. Nobody has an instrument that shows them. (A voltmeter shows only *differences* of Ψ, and only as long as nothing changes.) The next problem says why.

**Check.** Two of our four sentences are on his list, and the two others are hidden in the way in which he makes **B** and **E** from **A** and Ψ.

**Answer:** (a) As above. (b) The fourth and the first. (c) A curl has no divergence. (d) A gradient has no curl. (e) All except F, G, H and Ψ.

</details>

**16.** On page 486 Maxwell counts. There are twenty quantities and twenty equations. "These equations are therefore sufficient to determine all the quantities which occur in them, provided we know the conditions of the problem."

- (a) Take any function χ of place and time. Put **A** + ∇χ in the place of **A**, and Ψ − ∂χ/∂t in the place of Ψ. What becomes of **B**? What of **E**?
- (b) Test it with **A** = **0**, Ψ = 0 and χ = xyt. Which fields **A** and Ψ do you get? What are **E** and **B**?
- (c) What does this mean for "sufficient to determine all the quantities"?
- (d) x + y = 5 and 2x + 2y = 10 are two equations for two unknowns. What does the count say, and what is true?
- (e) Compare with the photograph in Part 2. What was left open there, and what settled it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) **B** gets the additional part ∇ × ∇χ = **0**. **E** gets −∂(∇χ)/∂t + ∇(∂χ/∂t) = **0**. Nothing changes.

(b) ∇χ = (yt, xt, 0), so **A** = (yt, xt, 0). And Ψ = −xy. **B** = (0 − 0, 0 − 0, t − t) = **0**. **E** = −(y, x, 0) + (y, x, 0) = **0** ✓. *A landscape full of numbers, and behind it empty space.*

(c) It is not true for **A** and Ψ. For each solution there are endlessly many others, one for each χ. For everything that one can measure it does no harm, because there they all agree. Maxwell knows it in part. On page 483 he writes of Ψ that it is "indeterminate as far as regards the solution of the above equations". But the next sentence takes it back: Ψ "can always, however, be determined in any particular case when we know the actual conditions of the question". By (a) that is not so. Whoever knows **E** and **B** at every place and at every time still has the choice of χ.

(d) The count says "enough". But the second equation is only the first one again. Each x is possible. *Counting equations and unknowns proves nothing.* It is a first test, no more. One must know that no equation follows from the others (lesson 12.6).

(e) There the evenness was fixed and the brightness was open. The rim settled it. Here the fields are fixed, and χ is open. Nothing in nature settles it. One may choose χ as is convenient, and people say: one chooses a **gauge**.

**Check.** The bank again. In its internal books it may count every account from another zero. As long as it does so in the same way everywhere, no customer notices.

**Answer:** (a) Both stay the same. (b) **A** = (yt, xt, 0), Ψ = −xy, and both fields are **0**. (c) Not for F, G, H and Ψ. (d) The count says enough, but every x is possible. (e) The brightness. The rim settled it.

</details>

## Part 8: A sign that cannot be right

One must read an old and famous paper just as carefully as a new one. Take his equations one after the other, and let them talk to each other. You need only one fact: *the divergence of a curl is 0*.

**17.** Do it with (A), (C), (G) and (H), exactly as they are printed.

- (a) Take the divergence of (C). What follows for the total current **C**?
- (b) Put (A) in. What do you get for ∇ · **J**?
- (c) Now replace ∇ · **D** with (G) and ∇ · **J** with (H). What is left? What would it mean for a comb that you rub on your sleeve?
- (d) Which sign do you have to change? Which sentence of lesson 16.7 do you get then?
- (e) There is a second witness. Two bodies with positive charge push each other away. Which way must **E** point around a positive charge? Which way does it point by (G) and (E) as printed?
- (f) After the repair: does (H) still say something new?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 0 = 4π ∇ · **C**. The total current has no beginning and no end anywhere. *With the displacement every circuit is closed, even at the plates of a camera flash.*

(b) ∇ · **J** + ∂(∇ · **D**)/∂t = 0.

(c) (H) says ∇ · **J** = −∂ρ/∂t. (G) says ∇ · **D** = −ρ. So −∂ρ/∂t − ∂ρ/∂t = 0. That is −2 ∂ρ/∂t = 0. **The charge could never change, at any place in the world.** The comb would have to be charged for ever, or never.

(d) The test in (c) only says that (G) and (H) do not go together. A changed sign in (H) would mend it just as well. But (H) is the budget of lesson 16.6: where more current flows out than in, the charge becomes less. That is counting, and it is right as printed. So it is the sign in (G). With ρ = ∇ · **D** the two parts cancel out: −∂ρ/∂t + ∂ρ/∂t = 0, for every ρ. This is sentence (1′), charge is where the field begins.

(e) Away from it, since it pushes another positive charge away. As printed, ∇ · **E** = k ∇ · **D** = −kρ. That is negative at a positive charge, so the arrows run *into* it, and equal charges would attract each other. So this witness, too, speaks against (G) and not against (H).

(f) No. (A) and (C) say ∇ · **J** = −∂(∇ · **D**)/∂t, and with ∇ · **D** = ρ this is (H) already. *So among the twenty equations one is not needed.* That is the second hole in the count of Problem 16.

**Check.** Others have found it before you. In his book of 1873 Maxwell has the sign right.

**Answer:** (a) It has no divergence. (b) ∇ · **J** = −∂(∇ · **D**)/∂t. (c) ∂ρ/∂t = 0 everywhere. (d) That of (G): ρ = ∇ · **D**. (e) Away; as printed towards it. (f) No, it follows from the others.

</details>

**18.** Now (F), the law of resistance: **E** = −ϱ**J**. A condenser is charged. Its insulator is not perfect: it lets through a little current. Outside no wire is connected, so the total current between the plates is 0.

- (a) Use (A), (E) and (F) as they are printed, in one direction. Which differential equation do you get for f?
- (b) What does the charge of the condenser do in the course of time?
- (c) What does it do if (F) has a plus?
- (d) Work per second and per volume is P · p. What does the printed (F) say about a wire in which a current flows? What do you know from every toaster?
- (e) In Part V Maxwell himself calculates such a condenser and finds that the displacements die away as $$e^{-(k/\varrho)t}$$. So does the paper stand or fall with this sign?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (A) with total current 0: df/dt = −p. (F): p = −P/ϱ. (E): P = kf. Together df/dt = +(k/ϱ) f.

(b) It grows, as $$e^{(k/\varrho)t}$$. A leaking condenser would charge itself, faster and faster.

(c) Then df/dt = −(k/ϱ) f, and it dies away with the time constant ϱ/k. That is what every condenser does.

(d) P · p = −ϱp², which is negative. The wire would give off work and get cold. A toaster takes in work and gets hot, +ϱp².

(e) No. In Part V he calculates with the right sign, against his own (F). So he had the right picture, and wrote down the wrong sign in the list. *It is a slip and not an error of thought.* But one must check wherever the list is used later. In Part 12 you will find such a place.

**Check.** The units: k/ϱ must be one over time, since f and df/dt stand on the two sides ✓.

**Answer:** (a) df/dt = (k/ϱ) f. (b) It grows by itself. (c) It dies away as $$e^{-(k/\varrho)t}$$. (d) That it cools and gives off work. Toasters get hot. (e) No, he calculates with the right sign.

</details>

*A habit for reading.* Three small tests have found two wrong signs. Put two equations together that speak of the same thing. Ask for a case whose result everybody knows. And follow the energy. Each of them takes two minutes, and none of them needs an expert.

## Part 9: One equation out of four

Now comes the heart of the paper, on pages 497 and 498. Maxwell takes an insulator without charges and currents of its own, for example air or empty space. Four of his laws are left. Each of them leads from one quantity to the next, and the last one leads back to the first:

{% include figure.html name="lab16-ring" caption="Four laws make a ring. Start with A, take a curl, and you have B = μH. A second curl gives the total current. In an insulator this is the change of D. D and E differ only by the factor k. And E is the change of A." %}

Go round the ring once, and you have an equation for **A** alone. Twice you have to take a curl, and twice a derivative by the time. So the first thing we need is the *curl of a curl*. For this Maxwell uses, without a proof, his equation (64). In our signs:

$$\nabla\times(\nabla\times\mathbf A) = \nabla(\nabla\cdot\mathbf A) - \nabla^2\mathbf A$$

There it is, the ∇² from the first paper. (∇²**A** means: the Laplacian of each of the three parts.) For the divergence of **A** he writes J. It is *his* J, a number at each place, and has nothing to do with our current **J**.

**19.** Understand this identity before you use it.

- (a) Prove it for the x-part. The curl of **A** has the y-part $$F_z - H_x$$ and the z-part $$G_x - F_y$$.
- (b) Test it with **A** = (x²y, y²z, z²x). Work out both sides.
- (c) What does the identity say for **A** = ∇V?
- (d) Say in words what each of the three pieces looks at.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The x-part of the second curl is "third by y minus second by z":

$$\begin{aligned} &\partial_y(G_x - F_y) - \partial_z(F_z - H_x) \\[4pt] &= G_{xy} + H_{xz} - F_{yy} - F_{zz} \end{aligned}$$

Now add $$F_{xx}$$ and take it away again. Then the first three pieces are $$\partial_x(F_x + G_y + H_z)$$, and the last three are −∇²F. *The whole trick is to add one term that is missing.* (The order of two derivatives may be changed, by lesson 13.2.)

(b) The curl of **A** is (0 − y², 0 − z², 0 − x²) = (−y², −z², −x²). The curl of that:

$$\begin{aligned} x\text{-part:}\quad &\partial_y(-x^2) - \partial_z(-z^2) = 2z \\[4pt] y\text{-part:}\quad &\partial_z(-y^2) - \partial_x(-x^2) = 2x \\[4pt] z\text{-part:}\quad &\partial_x(-z^2) - \partial_y(-y^2) = 2y \end{aligned}$$

On the other side ∇ · **A** = 2xy + 2yz + 2zx, with the gradient (2y + 2z, 2x + 2z, 2x + 2y). And ∇²**A** = (2y, 2z, 2x). The difference is (2z, 2x, 2y) ✓.

(c) On the left stands **0**, since a gradient has no curl. So ∇²(∇V) = ∇(∇²V). The order does not matter.

(d) The curl of the curl looks at how the turning changes from place to place. The gradient of the divergence looks at how the swelling changes. The Laplacian compares with the mean of the neighbours. *So "different from the neighbours" can have two reasons: they turn differently, or they swell differently.*

**Check.** For a field without divergence only −∇² is left. That is the case we shall need.

**Answer:** (a) Add and subtract $$F_{xx}$$. (b) (2z, 2x, 2y) on both sides. (c) Gradient and Laplacian may be exchanged. (d) Turning, swelling, neighbours.

</details>

**20.** Now go round the ring.

- (a) Take the curl of (B) and use (C). In an insulator (A) says **C** = ∂**D**/∂t. Then (E), then (D). What do you get? It is Maxwell's equation (68), if you multiply by k.
- (b) In it there are still J and Ψ, which nobody can measure. Maxwell gets rid of both with one step: "If we differentiate the third of these equations with respect to *y*, and the second with respect to *z*, and subtract, J and Ψ disappear". What step is this in our language? Why do both disappear?
- (c) Write down the result for **B**. It is his (69).
- (d) Read it with the eyes of Part 1. What does it say about the field at a place whose neighbours have a higher mean? Compare with the membrane.
- (e) Where in the ring does the displacement come in? What would be left if Maxwell had not added it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Curl of (B): ∇ × ∇ × **A** = μ ∇ × **H** = 4πμ ∂**D**/∂t = (4πμ/k) ∂**E**/∂t. With (D) on the right and the identity on the left:

$$\begin{aligned} \nabla J - \nabla^2\mathbf A &= -\frac{4\pi\mu}{k}\left(\frac{\partial^2\mathbf A}{\partial t^2} + \nabla\frac{\partial\Psi}{\partial t}\right) \end{aligned}$$

Multiply by k and bring all to one side: k(∇J − ∇²**A**) + 4πμ(…) = 0 ✓.

(b) "Third by y minus second by z" is the first line of a *curl*. J and Ψ stand in the equation only as gradients, and a gradient has no curl. *What cannot be measured goes away by itself, if one asks for something that can be measured.*

(c) The curl of **A** is **B**. So

$$k\,\nabla^2\mathbf B = 4\pi\mu\,\frac{\partial^2\mathbf B}{\partial t^2}$$

(d) Where the neighbours' mean lies above the middle, the field at this place is *accelerated* upwards. It does not come to rest when it reaches the mean. It has speed by then, and shoots beyond. With the membrane the mean was a demand. Here it is a spring. That is the wave equation of lesson 15.10, for each of the three parts of **B**.

(e) In the third step, **C** = ∂**D**/∂t. Without it the total current in an insulator would be 0. Then ∇ × **B** = **0**, the ring is broken, and ∇²**B** = **0** is all that is left: a membrane. *The displacement makes the difference between a field that lies still and one that runs.*

**Check.** Maxwell writes μα, μβ, μγ where we write the three parts of **B**. So his (69) is the same equation. Divide both sides by μ, and you see that **H** obeys it, too.

**Answer:** (a) k(∇J − ∇²**A**) + 4πμ(∂²**A**/∂t² + ∇ ∂Ψ/∂t) = **0**. (b) The curl. Gradients have none. (c) k∇²**B** = 4πμ ∂²**B**/∂t². (d) It is accelerated towards the neighbours' mean, and beyond. (e) In **C** = ∂**D**/∂t. Without it only ∇²**B** = **0** is left.

</details>

## Part 10: What runs through empty space

Equation (69) says how the field at each place is driven. What does it do as a whole? Maxwell looks for waves of the simplest kind: at any moment the field is the same on each plane of a stack of parallel planes, and the whole pattern moves on, across these planes, with the speed V. This is called a **plane wave**. The direction in which it moves is given by an arrow of length 1, (l, m, n). Then everything depends on one single number,

$$w = lx + my + nz - Vt$$

{% include figure.html name="lab16-planes" caption="A plane wave seen from above, for n = 0. On each of the parallel lines w has one value. The pattern moves across them, in the direction (l, m)." %}

**21.** Let the x-part of **B** be some function f(w), and the other parts similar.

- (a) Work out ∇²f(w) and ∂²f(w)/∂t². Which speed V does (69) demand? This is his (71).
- (b) What has this to do with sines? Which forms may the function f have?
- (c) **B** also has the divergence 0. What follows for the part of **B** *along* the direction of the wave? His sentence: "No magnetic disturbance whose direction of magnetization is not in the plane of the wave can be propagated as a plane wave at all."
- (d) Here V = 3 · 10⁸, and all letters are metres and seconds. Which of the five fields below can exist in empty space?

The five fields. In each case only the named part of **B** is not 0.

1. The z-part is cos(2x − 6 · 10⁸ t).
2. The z-part is cos(2x) · cos(6 · 10⁸ t).
3. The x-part is cos(2x − 6 · 10⁸ t).
4. The z-part is cos(3x + 4y − 15 · 10⁸ t).
5. The z-part is cos(3x − 6 · 10⁸ t).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each derivative by x brings a factor l, by the chain rule. So ∇²f = (l² + m² + n²) f″ = f″, because the arrow has the length 1. And ∂²f/∂t² = V² f″. Then (69) says k f″ = 4πμ V² f″, so

$$V = \sqrt{\frac{k}{4\pi\mu}}$$

(or the same with a minus: the wave may run in both directions).

(b) Nothing. f cancelled out. A hump, a crack, a front as in lesson 16.7, a melody: each form runs with the same speed and keeps its form. *Because of this all colours of a distant flash arrive at the same moment. If each ran with its own speed, a moon of Jupiter that enters the planet's shadow would change its colour before it disappears: its last light is on the way to us for more than half an hour, and the slowest colour would arrive last.* (To put f into the equation, it must have two derivatives. Think of a sharp edge as a very steep smooth one.)

(c) If a, b, c are the three parts as functions of w, the divergence is la′ + mb′ + nc′ = 0. So the part along the direction, la + mb + nc, does not change with w. It may be a constant field that lies everywhere, but it takes no part in the wave. Maxwell gets the same in one line from (B), as his equation (62).

(d) 1: yes. l = 1, V = 6 · 10⁸/2 = 3 · 10⁸, and z lies across x. 2: yes. It is half of cos(2x − 6 · 10⁸ t) plus half of cos(2x + 6 · 10⁸ t), two waves that run towards each other. It is not of the form f(w), but the equation is linear. 3: **no**. It obeys (69), but it swings along its way, and its divergence is not 0. 4: yes. (3, 4) has the length 5, so (l, m) = (0.6, 0.8), and V = 15 · 10⁸/5 = 3 · 10⁸. The z-part lies across both. 5: no. Its speed would be 2 · 10⁸.

**Check.** Number 3 shows that (69) alone is not enough. When one takes a curl, something is lost (here ∇ · **B** = 0), and one must remember it.

**Answer:** (a) V = √(k/(4πμ)). (b) Every form is allowed. (c) It does not take part. (d) 1, 2 and 4.

</details>

**22.** *And along the way?* Sound swings along its way. In articles (98) and (99) Maxwell asks whether such a wave could be hidden in J and Ψ. For this he writes J = ∇²χ. He finds Ψ = −∂χ/∂t + φ, where φ does not depend on the time. Then he prints, as (79),

$$k\rho = \frac{\partial J}{\partial t} - k\nabla^2\varphi$$

and concludes: ρ does not move in an insulator, so ∂J/∂t cannot change, and therefore "no disturbance depending on J can be propagated as a wave".

- (a) Repeat it. Take the divergence of (D), put in Ψ, then use (E) and (G) as he prints them. What do you get instead of (79)?
- (b) So does J have to be constant, or grow steadily? What did Problem 16 say about it?
- (c) Take F = cos(x − Vt), G = H = 0 and Ψ = V cos(x − Vt). This is a wave of **A** along its way. Find **B** and **E**.
- (d) Is his conclusion right all the same?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ∇ · **E** = −∂J/∂t − ∇²Ψ. Now ∇²Ψ = −∂(∇²χ)/∂t + ∇²φ = −∂J/∂t + ∇²φ. So ∇ · **E** = −∂J/∂t + ∂J/∂t − ∇²φ = **−∇²φ**. With (E) and (G) the left side is −kρ. So **kρ = ∇²φ**. *J has cancelled out.* His (79) is not what follows from his own equations. (With the right sign in (G) it would be kρ = −∇²φ. In both cases there is no J in it.)

(b) No. The equation says nothing about J. That is what one must expect: by Problem 16 one may add any ∇χ to **A**, and with it J changes by any amount, without anything happening in the world. *An equation for something that can be measured must not contain J.*

(c) Only F is there, and it depends only on x and t. All parts of the curl are 0, so **B** = **0**. The x-part of **E** is −∂F/∂t − ∂Ψ/∂x = −V sin(x − Vt) + V sin(x − Vt) = **0**. The letters make a wave, and the world is empty.

(d) Yes. No wave runs along its way, and it cannot be seen better than in (c): what runs there are only letters. His conclusion is right, and his reason is not. *Those are the errors that are found last, because nobody misses the result.*

**Check.** Another way to the same end: in an insulator without charges ∇ · **E** = 0, and then **E**, like **B**, has no part in the wave along the way. And the units would have shown the slip in one minute. By (D), ∂J/∂t and ∇²φ both have the unit of ∇ · **E**. But k is no pure number, it goes with the square of a speed. So ∂J/∂t and k∇²φ cannot stand in one sum, and (79) must be wrong.

**Answer:** (a) kρ = ∇²φ. (b) No, J is free. (c) Both are **0**. (d) Yes, for another reason.

</details>

## Part 11: The number

Up to here everything was algebra. V = √(k/(4πμ)) could be the speed of a snail. Now k must be measured, and this is the most beautiful place in the paper. For k can be found without anything that moves, with a charged jar, a balance and a coil of wire.

At that time there were two systems of units for electricity. In one of them the unit is chosen so that two charges q at the distance r push each other with the force q²/r². In the other one starts with currents: two parallel wires with the current i attract each other, on a piece of length l at the distance d, with the force 2i²l/d. And a charge is a current times a time. At first sight the two have nothing to do with each other. Maxwell shows in article (80) that k = 4πv², where v says how many units of the first kind go into one of the second. For air μ = 1.

**23.** Do what Wilhelm Weber and Rudolf Kohlrausch did in 1855 and 1856.

- (a) What are the units of q in the first system? What are those of a charge in the second one? Use only force, metre and second. What kind of quantity is v?
- (b) Two balls, each with the same charge, hang one metre apart and push each other with 0.506 newtons. How large is the charge of one ball in the first system?
- (c) The charge of one ball is sent through a coil and shows itself there to be 7.5 millionths of an ampere-second. One ampere in two wires at a distance of 1 metre gives a force of 2 · 10⁻⁷ newtons on each metre. How many units of the second system are 7.5 · 10⁻⁶ ampere-seconds?
- (d) Find v.
- (e) What is V, if k = 4πv² and μ = 1?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) First: q² = force · metre², so q has the unit metre · √force. Second: i² has the unit of a force, so i has √force, and a charge √force · second. The number v says how many of the first go into one of the second. Its unit is metre · √force divided by second · √force. That is **metres per second**. *The ratio of two units for the same thing is a speed.* This is a strong hint, before anything has been measured.

(b) q² = 0.506 · 1², so q = 0.7113.

(c) 2i² = 2 · 10⁻⁷, so one ampere is i = √(10⁻⁷) = 3.162 · 10⁻⁴ units. Then the charge is 7.5 · 10⁻⁶ · 3.162 · 10⁻⁴ = 2.372 · 10⁻⁹.

(d) 0.7113/(2.372 · 10⁻⁹) = **3.0 · 10⁸ metres per second**.

(e) V = √(4πv²/(4π · 1)) = v.

**Check.** The ball with 15 centimetres in lesson 16.7 held 7.5 microcoulombs. And today's constants say the same: v² is 1/(4πε₀) divided by μ₀/(4π), which is 8.988 · 10⁹/10⁻⁷ = 8.988 · 10¹⁶.

**Answer:** (a) Metre · √force and second · √force. v is a speed. (b) 0.711. (c) 2.37 · 10⁻⁹. (d) 3.0 · 10⁸ m/s. (e) V = v.

</details>

**24.** On page 499 there are four numbers, in metres per second:

| from | value |
| --- | --- |
| Weber, Kohlrausch: jar and coil | 310,740,000 |
| Fizeau: light, cogwheel | 314,858,000 |
| Foucault: light, turning mirror | 298,000,000 |
| light of the stars, orbit of the Earth | 308,000,000 |

Maxwell writes about the first one: "The only use made of light in the experiment was to see the instruments." And about Foucault's: "No use whatever was made of electricity or magnetism."

- (a) The true value is 299,792,458. By how many per cent is each of the four off?
- (b) By how many per cent does the first differ from each of the others? Does it lie among them?
- (c) Maxwell writes that they agree "sufficiently well". Could it be chance? Assume that v was a number without any connection to light, and that it might be of any size between 1 and 10¹², with each factor of ten equally likely. What is the chance that it lies within 5 per cent of the speed of light?
- (d) Weber himself had defined his number a little differently. It is larger by the factor √2, 439,450,000. What do you see when you compare *it* with the measurements of light?
- (e) In 1907 Edward Rosa and Noah Dorsey repeated the experiment with the two units: 299,710,000. They wrote: "We believe this result is correct to within 1 part in 10,000, barring any uncertainty in the value of the international ohm." By how much is it off? Compare with 1 part in 10,000. Later this ohm, the standard for the electrical resistance, turned out to be wrong by 5 parts in 10,000, and v goes with the *root* of the resistance. What does that change?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) +3.7, +5.0, −0.6 and +2.7 per cent.

(b) 310.74/314.858 = 0.987, so 1.3 per cent below Fizeau. 310.74/298 = 1.043, 4.3 per cent above Foucault. 310.74/308 = 1.009, 0.9 per cent above the stars. Yes, it lies among them. *The measurements of light differ more from each other than from the jar.*

{% include figure.html name="lab16-speeds" caption="The numbers of page 499, in thousands of kilometres per second. Above the line, light. Below it, the jar with the coil, in 1856 and in 1907. The upright line is today's value." %}

(c) 5 per cent on both sides are log(1.05/0.95) = 0.0435 of a power of ten. Out of twelve powers this is 0.0036. So about **4 in 1,000**. The number depends on what one takes for possible. But under any reasonable choice it is small. And there is something else that no calculation shows: the number was not found by searching. It came out where a theory had said that a speed must stand.

(d) 439.45/298 = 1.47. One sees nothing. *A factor of √2 in a definition hid the light.* (Not from everybody. In 1857 Gustav Kirchhoff calculated how fast a wave of current runs along a wire without resistance. He got Weber's number divided by √2, and he noted that this is very nearly the speed of light. But he drew no conclusion from it.) If you compare a number from your calculation with one from the world, ask first whether both have been defined in the same way.

(e) 299,710/299,792.5 = 0.99972, so 0.03 per cent too small, a hundred times better than Weber. The miss is 82,000, and 1 part in 10,000 is 30,000. So it is nearly three times as large as they allow. But read the end of their sentence: the ohm is left out. For small x, √(1 + x) is nearly 1 + x/2. So 5 parts in 10,000 in the ohm make 2.5 in v, and that is 75,000. This is nearly the whole miss, and the rest of about 7,000 lies well inside what they promised. They were careful people, and they said exactly what their number does not contain. *When somebody states an uncertainty, look for the words "apart from". What stands behind them is not in the number.*

**Check.** The mean of the three light values is 307.0 million, 1.2 per cent below Weber.

**Answer:** (a) +3.7, +5.0, −0.6, +2.7 per cent. (b) −1.3, +4.3, +0.9 per cent. Yes. (c) About 0.4 per cent. (d) It is 47 per cent above Foucault. (e) 0.03 per cent, nearly three times 1 part in 10,000. The ohm explains almost all of it.

</details>

After this Maxwell writes the sentence for which the paper is famous: "The agreement of the results seems to show that light and magnetism are affections of the same substance, and that light is an electromagnetic disturbance propagated through the field according to electromagnetic laws." Note the words "seems to show". A few lines earlier he has listed values for the speed of light that differ by more than 5 per cent among themselves. He knew what he had, and what he had not.

## Part 12: Where the paper is put to the test

A bad paper stops at its best result. This one asks three more questions: What about glass? What about metals? And how strong are the fields in sunlight? With the first two Maxwell comes into difficulties, and he says so. With the third he makes a mistake that was noted only 27 years later.

**25.** *Glass and water.* In a substance k is smaller than in air by the factor D, the "specific inductive capacity", which one measures with two plates and a battery. Light is slower there by the index of refraction i. So V² = k/(4πμ) gives his equation (80), which for μ = 1 says **D = i²**.

- (a) Derive it.
- (b) Here are values from today's tables. Work out i². Where does the law hold?

| substance | D | i |
| --- | --- | --- |
| air | 1.00059 | 1.00029 |
| paraffin | 2.2 | 1.43 |
| window glass | 7 | 1.52 |
| diamond | 5.7 | 2.42 |
| water | 80 | 1.33 |

- (c) D is measured with a battery, or at most with currents that change a thousand times a second. How often does the field in green light change its direction in one second? The wavelength is 550 nanometres.
- (d) A molecule of water has a positive end and a negative end. In a field it turns. Explain the last line of the table.
- (e) Is the law refuted?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) V = √(k/(4π)) in the substance and V₀ = √(k₀/(4π)) in air. V = V₀/i, so k = k₀/i². And k = k₀/D. So D = i².

(b) 1.00058, 2.04, 2.31, 5.86 and 1.77. It holds very well for air, well for paraffin and diamond, badly for glass (7 against 2.3), and not at all for water (80 against 1.8).

(c) 3 · 10⁸/(5.5 · 10⁻⁷) = 5.45 · 10¹⁴ vibrations, and two changes of direction in each. So about 1.1 · 10¹⁵ times. Maxwell says it, too: "more than a thousand million million times in a second".

(d) In the slow field all molecules turn with it, and that adds up to a large displacement. In light they would have to turn back and forth 10¹⁵ times a second. They are much too heavy for this. Only the light electrons follow. *So water has two different values of D, a large one for slow fields and a small one for fast ones.* In glass it is similar, with parts that can shift a little.

(e) No. The law compares D and i at the *same* frequency. The table compares a battery with light. Maxwell saw this. In article (102) he speaks of "the present imperfect state of the theory as extended to disturbances of short period".

**Check.** For air there is hardly anything that could turn, and there the law holds even for the tiny part above 1: 0.00059 against 0.00058. In the 1870s Ludwig Boltzmann measured several gases and found it confirmed.

**Answer:** (a) k = k₀/D = k₀/i². (b) 1.00058, 2.04, 2.31, 5.86, 1.77. For air, paraffin and diamond. (c) About 10¹⁵ times. (d) The molecules are too heavy to turn so quickly. (e) No, D and i must be measured at the same frequency.

</details>

**26.** *Gold leaf.* In a conductor the wave also drives a real current, and this makes heat. So light must become weaker. Maxwell writes, for a part G that depends on x and t, his equations (95) and (96):

$$\begin{aligned} \frac{\partial^2 G}{\partial x^2} &= 4\pi\mu\left(\frac1k\,\frac{\partial^2 G}{\partial t^2} - \frac1\varrho\,\frac{\partial G}{\partial t}\right) \\[8pt] G &= e^{-px}\cos(qx + nt) \end{aligned}$$

- (a) Put the second into the first. Compare the parts with the sine. What is p?
- (b) In which direction do the crests of this wave run? And in which direction does it become weaker? What is odd?
- (c) Where does the mistake come from? Write both lines as they should be. Does p change?
- (d) The share of the light that gets through a leaf with the thickness x is $$e^{-2px}$$. In today's units 2px = 377 ohms/(iR), where R is the resistance of a square piece of the leaf, measured from one side to the other. For one gold leaf Maxwell finds that only 10⁻⁵⁰ of the light should come through. Which R had been measured, if one takes i = 1?
- (e) He looks through it. Between 1/500 and 1/1,000 of green light gets through. How many times larger would R have to be?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Two derivatives by x: the part with the sine is +2pq $$e^{-px}$$ sin(qx + nt). On the right ∂G/∂t = −n $$e^{-px}$$ sin(qx + nt), so the part with the sine is +4πμ n/ϱ. Together

$$p = \frac{2\pi\mu}{\varrho}\cdot\frac nq$$

as in his (97).

(b) A crest lies where qx + nt is 0. When t grows, x must fall. So the crests run to the **left**. But $$e^{-px}$$ becomes smaller to the *right*. So the wave grows on its way. *A piece of metal that makes light stronger.* That would be a pleasant invention.

{% include figure.html name="lab16-swell" caption="Above, the formula as it is printed. The crests run to the left, and the wave swells on its way. Below, what must happen in metal: it runs to the right and dies away." %}

(c) From the minus in (F), the one you found in Problem 18. In (95) it stands before 1/ϱ. With the right sign it is a plus, and the solution becomes $$e^{-px}\cos(qx - nt)$$: it runs to the right and becomes weaker to the right. Both signs together change, and p stays the same. So his result is right. But he had to choose "+ nt" to get a positive p, and at this moment he might have noticed it.

(d) $$e^{-2px} = 10^{-50}$$, so 2px = 50 · ln 10 = 115. R = 377/115 = **3.3 ohms**.

(e) 2px = ln 500 = 6.2 and ln 1,000 = 6.9. So R would have to be 17 to 19 times larger. (Maxwell adds that much of this light goes through holes and cracks, but that enough goes through the gold itself to look green. Suppose that it is only a tenth. Then 2px = ln 5,000 = 8.5 to ln 10,000 = 9.2, and R is still about 13 times too small. The contradiction stays.) The share is off by a factor of 10⁴⁷, but the exponent only by 18. *In an exponential law a modest error in the exponent makes an absurd one in the result.*

**Check.** (a) also has a part with the cosine: p² − q² = −4πμ n²/k. If p is small against q, this is again the speed of Part 10 ✓.

**Answer:** (a) p = 2πμn/(ϱq). (b) To the left. It becomes weaker to the right, so it grows on its way. (c) From (F). With + before 1/ϱ and qx − nt. p stays. (d) About 3.3 ohms. (e) 17 to 19 times.

</details>

*Read closely.* What does he do with this contradiction? He could have left out the gold. Instead he writes: "This result cannot be reconciled with the electromagnetic theory of light, unless we suppose that there is less loss of energy when the electromotive forces are reversed with the rapidity of the vibrations of light than when they act for sensible times, as in our experiments." He names the contradiction, says how large it is, and names the assumption that would remove it. He was right. The current in a metal is made by electrons, and they have a mass. If the field turns round 10¹⁵ times in a second, they hardly get going. But the electron was only found in 1897.

**27.** *How strong is sunlight?* In article (108) Maxwell calculates the largest force in a ray of the Sun. In today's letters: a wave with the largest field E carries through each square metre the power W = E²/(2 · 377 ohms).

- (a) He takes for direct sunlight "83·4 foot-pounds per second per square foot". A foot-pound is 1.356 joules, and a square foot 0.0929 square metres. How many watts per square metre are these?
- (b) Find E in volts per metre.
- (c) He prints "about 600 Daniell's cells per metre". A Daniell cell is a battery with 1.08 volts. Compare.
- (d) At the surface of the Sun the light is stronger. The Sun has a radius of 696,000 kilometres, and it is 149.6 million kilometres away. By which factor is W larger there, and by which is E?
- (e) He prints 13,000 cells per metre for the surface of the Sun. For the magnetic force he prints 0.193 here and 4.13 there. Is this possible?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 83.4 · 1.356/0.0929 = **1,217 watts per square metre**. (Today one measures 1,361 outside the air.)

(b) E = √(2 · 377 · 1,217) = √917,600 = **958 volts per metre**.

(c) 600 · 1.08 = 648 volts per metre. That is only two thirds of it. *His number does not follow from his data.* It stands again in his book of 1873. (The two numbers for the Sun, which come in (e), are left out there.) In the third edition, of 1892, J. J. Thomson added a note: "I have not been able to verify these numbers". Thomson gets 9.42 volts per centimetre, nearly the same as you.

(d) All the light goes through each ball round the Sun. So W falls with 1/r², and it is (149.6/0.696)² = 215² = 46,200 times larger there. E goes with the root: **215 times**.

(e) No. 13,000/600 = 21.7 and 4.13/0.193 = 21.4. It should be 215 both times. So both values for the Sun are ten times too small. We do not know how it happened. But √462 is 21.5, and √46,200 is 215. Who takes roots with a table of logarithms has to put the decimal point by hand.

**Check.** You need no units at all for (e). The ratio of the distances is enough. *Tests with ratios are the cheapest there are.*

**Answer:** (a) 1,217 W/m². (b) 958 V/m. (c) 648 V/m, one third too small. (d) 46,200 and 215. (e) No, both are ten times too small.

</details>

Here the two halves of the lab meet. One of the most important papers of physics has two wrong signs in its list, a wrong equation in one of its last steps and a handful of numbers that do not fit. And still what it says about light is true. It does not hang on these places. *To find out what a result hangs on, and what not, is a large part of reading.*

## What became of the two papers

**Pérez, Gangnet and Blake.** In their section on earlier work they mention a new tool in a well-known program for photographs, the "Healing Brush". They write: "we don't know whether or not it uses a Poisson solver". It did something very similar. At the firm that made it, Todor Georgiev had come to the same equation by another way, a year before. This happens often when an idea is ripe. Since then "Poisson" has become the name for every method that takes a picture apart into its steps and puts it together again. With it programs join several photographs to a wide one without a seam. And the function `repair` in the program at the end of this page does in less than twenty lines what was a novelty in 2003.

**Maxwell.** He never saw his waves. When he died in 1879, only few people believed in them. You know from lesson 16.7 how Heaviside made four lines out of the twenty, and how Hertz made the waves in 1887 and 1888. The number v and the number V can no longer disagree today. Since 1983 the metre is *defined* as the way of light in a certain part of a second, so the speed of light is 299,792,458 metres per second for ever, by agreement. The springs in empty space in which Maxwell believed do not exist. He had needed them to find the term ∂**D**/∂t. When it stood there, one could take them away, and the equation stayed.

## What to take from this lab

- **The mean of the neighbours is the simplest rule there is.** As a demand it gives a membrane. As a spring it gives a wave.
- **A rule about neighbours makes smooth. Only the rim can say how high.** Whenever something is called unique, ask what holds it in place.
- **Copy the differences and not the values,** if two things were measured under different light.
- **Steps from two pictures need not fit together.** Then the method takes the nearest, and says nothing.
- **A misfit that is spread goes somewhere.** The flower had to pay for the grey leaves.
- **Counting equations and unknowns proves nothing.** One equation may follow from the others, and one unknown may be free.
- **Two equations about one thing: put them together.** That is how you find a wrong sign, in five minutes.
- **What cannot be measured drops out,** if you ask for something that can.
- **The unit comes before the number.** The ratio of two units for a charge was a speed.
- **When a paper gives a time or a strength, calculate it roughly.** Compare ratios first. They need no units.
- **A right result with a wrong reason is found last.** Look there on purpose.

## Read the original

Pérez, Gangnet and Blake: the whole paper takes an hour. Look at the pictures first, and at each one ask which **v** was used. Then read section 2, with a pencil. In (13) remember that it is not the same as (12). Look at Figure 11 once more, and compare the two flowers in the left and in the middle picture.

Maxwell: begin with articles (1) to (6) and (15) to (20). They have hardly a formula, and they are among the clearest pages that were ever written on what a theory is. Then read Part III with the dictionary of Part 7 beside it. Correct the sign in (F) and in (G). Then Part VI. Leave out the crystals, articles (102) to (105). Article (82) is a surprise: half a page on whether gravity, too, sits in the space between the bodies. It ends with the words "I cannot go any further in this direction in searching for the cause of gravitation".

## In code

Optional. Nothing later depends on it.

The program makes an old picture, a wall that becomes lighter to the right and has a grain, and a source, a white sheet with two pen strokes. It puts the strokes on the wall in three ways and prints the pictures with letters, dark ones for dark shades.

```python
import math

ROWS, COLS = 12, 32
INK = "@%#*+=-:. "


def wall(i, j):
    """The old picture: light from the right, and a grain."""
    return 90 + 3 * j + (20 if (i + j) % 4 == 0 else 0)


def sheet(i, j):
    """The source: white paper with a pen stroke."""
    return 130 if abs(j - 8 - i) < 1 or abs(j - 26 + i) < 1 else 240


def repair(height, width, rim, step, omega, small=0.05):
    """Solve (7): step(p, q) is the wanted f(p) - f(q)."""
    f = {(i, j): 0.0 for i in range(1, height + 1)
         for j in range(1, width + 1)}
    rounds, change = 0, 1.0
    while change > small and rounds < 20000:
        rounds, change = rounds + 1, 0.0
        for i, j in f:
            around = ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1))
            total = sum(f[q] if q in f else rim(*q) for q in around)
            total += sum(step((i, j), q) for q in around)
            move = omega * (total / 4 - f[i, j])
            f[i, j] += move
            change = max(change, abs(move))
    return f, rounds


def best(n):
    return 2 / (1 + math.sin(math.pi / (n + 1)))


def from_sheet(p, q):
    return sheet(*p) - sheet(*q)


def stronger(p, q):
    old, new = wall(*p) - wall(*q), sheet(*p) - sheet(*q)
    return old if abs(old) > abs(new) else new


def show(title, inside):
    print(title)
    for i in range(ROWS + 2):
        line = ""
        for j in range(COLS + 2):
            shade = inside.get((i, j), wall(i, j))
            shade = min(255, max(0, shade))
            line += INK[min(9, int(shade / 25.6))]
        print("  " + line)


if __name__ == "__main__":
    cells = [(i, j) for i in range(1, ROWS + 1)
             for j in range(1, COLS + 1)]
    show("copied", {c: sheet(*c) for c in cells})
    for name, step in (("cloned", from_sheet), ("mixed", stronger)):
        f, rounds = repair(ROWS, COLS, wall, step, best(20))
        show(f"{name}, after {rounds} rounds", f)
```

It prints:

```text
copied
  +***++++=+++====-===-=--:---:-::.:
  *        =               =       :
  *         =             =        :
  *          =           =         .
  +           =         =          :
  *            =       =           :
  *             =     =            :
  *              =   =             .
  +               = =              :
  *                =               :
  *               = =              :
  *              =   =             .
  +             =     =            :
  ***+*++=+++=+==-===-==-----:--::::
cloned, after 44 rounds
  +***++++=+++====-===-=--:---:-::.:
  ***++++=-%==========-----#.:::::::
  ***++++===@========-----#:::::::::
  ***+++++===@=======----#-::::::::.
  +*++++++====%=====----#--:::::::::
  ***++++++====%====---#----::::::::
  ***++++++=====%===--#-----::::::::
  ***++++++======%=--%------:::::::.
  +*+++++++=======%-%--------:::::::
  ***++++++========%---------:::::::
  ***+++++++======%-%--------:::::::
  ***+++++++===-=%==-#-------::::::.
  +**+++++++===-%====-#:-----:::::::
  ***+*++=+++=+==-===-==-----:--::::
mixed, after 44 rounds
  +***++++=+++====-===-=--:---:-::.:
  ***++++=-%+====-===-=--:-#..::::::
  **+*++=+==@===-===-==-:-#-.:::::::
  *+**+=++===@=-===-==---#-::::::::.
  +***++++====@===-===--#-:---::::.:
  ***++++=++===%=-===--%-:---::::.::
  **+*++=+++====%===--%-:---:--:::::
  *+**+=+++====-=%=-=%-:---:---::::.
  +***++++=+==-===%=%-----:---::::.:
  ***++++=++=====-=%=----:---:-:::::
  **+*++=+++====-=%=%---:---:---::::
  *+**+++++=+==-=%=-=%-:---:---::::.
  +***++++=++=--%=-==-#:--:---:-::.:
  ***+*++=+++=+==-===-==-----:--::::
```

Above, the seam is plain to see, and the strokes hardly stand out in the white sheet. In the middle the seam has gone, but with it the grain of the wall. Below, the grain is there again, between and beside the strokes. In the program the three differ only in one small function, the wanted step.

**Your turn.** Test Part 6. Start with an error of 1 in every pixel, and count the rounds until it is below 1/1,000 everywhere, once with ω = 1 and once with the best ω. Compare with the two formulas of Problem 14.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def rounds_needed(n, omega):
    """Rounds until an error of 1 everywhere is below 1/1000."""
    e = [[0.0] * (n + 2) for _ in range(n + 2)]
    for i in range(1, n + 1):
        e[i][1:n + 1] = [1.0] * n
    rounds = 0
    while max(map(max, e)) > 0.001 or min(map(min, e)) < -0.001:
        rounds += 1
        for i in range(1, n + 1):
            for j in range(1, n + 1):
                mean = (e[i - 1][j] + e[i + 1][j]
                        + e[i][j - 1] + e[i][j + 1]) / 4
                e[i][j] += omega * (mean - e[i][j])
    return rounds


print("side   plain   formula   beyond   formula")
for n in (5, 10, 20, 40):
    d = math.pi / (n + 1)
    a = math.log(1000) / -math.log(math.cos(d) ** 2)
    b = math.log(1000) / -math.log(best(n) - 1)
    print(f"{n:4d} {rounds_needed(n, 1.0):7d} {a:9.0f}"
          f" {rounds_needed(n, best(n)):8d} {b:9.0f}")
```

It prints:

```text
side   plain   formula   beyond   formula
   5      26        24       11         6
  10      90        84       21        12
  20     330       308       41        23
  40    1259      1175       82        45
```

For the plain rounds the formula is very good. If the side doubles, the number becomes nearly four times as large. With the larger steps it only doubles. But there the formula promises about half of what is really necessary. The factor ω − 1 holds only in the long run, and at the beginning some errors grow before they shrink. For the hole of 60,000 pixels this means about 500 rounds and not 270. That changes nothing in the verdict: 500 rounds fit into 0.4 seconds, and 42,000 do not.

</details>
