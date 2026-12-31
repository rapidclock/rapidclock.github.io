---
title: "Euler's Formula, Proved"
description: "A shot-putter's computer is asked for the distance of a throw at an angle of 35 + 0.01i degrees, and in its answer stands exactly what one more degree would bring. To see why, you learn to add endlessly many complex numbers: as a walk on a map, with one ledger for the east and one for the north, and a leash that tells how near the end is. That closes the gap that Euler's formula had left open, without a triangle. The same two ledgers give the angle sums, tell which note booms in a shower, and find slopes with sixteen correct digits. And you see the places where the trick gives a wrong answer without a warning."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/series-and-approximation/the-series-everyone-uses/
  - /math/series-and-approximation/infinite-series/
  - /math/complex-numbers/eulers-formula/
  - /math/advanced-algebra/binomial-theorem/
next:
  - /math/series-and-approximation/how-good-is-the-approximation/
---

## The problem

A shot-putter lets go of the ball 2.10 metres above the ground, at 13.0 metres a second and at an angle of 35°. The club has a small program for this. You type the angle, and it prints how far the ball flies: 18.77439 metres.

The coach wants to know something else. *What would one more degree bring?* The program has no key for that. So you do what lesson 9.1 taught you. You make the angle a little larger, and you divide the gain by the step.

| you type | it prints | gain per degree |
| --- | --- | --- |
| 35 | 18.77439 | |
| 36 | 18.89100 | 0.1166 |
| 35.01 | 18.77565 | 0.126 |
| 35.001 | 18.77452 | 0.13 |
| 35.0001 | 18.77441 | 0.2 |

{% include figure.html name="ep-throw" caption="Three throws with the same speed. From 35 degrees to 36 the ball gains about twelve centimetres. The question is how to get this number out of a program that only knows distances." %}

With a large step, the curve bends on the way. With a small step you subtract two numbers that are almost equal, and all the digits cancel except the last one. You are stuck in the middle.

A student of electrical engineering is waiting for a friend and looks over your shoulder. "Type 35 + 0.01i." Everybody laughs. What should an angle of 35 + 0.01i degrees be? But the program is written in a language that knows complex numbers. It does not laugh. It prints

$$18.774395 + 0.00125218\,i$$

The student divides the second number by 0.01 and says: "0.125218 metres for each degree." That is correct in *every* digit. You try again with 0.0001i. The program prints 0.0000125218i, and you get 0.125218 once more. However small the step, the answer stays good.

Nobody has told the program anything about slopes. It knows a sine, a cosine and a root. **Where does it get the slope from?**

The answer also settles an old debt. Lesson 7.5 put iθ into the layers of $$e^x$$, sorted them into two heaps, and found the cosine in one and the sine in the other. Then it warned you: "This road has a gap." Nobody had shown that you may add endlessly many complex numbers, and nobody had shown that you may sort them. Today you close the gap. And you will see that two heaps are hidden not only in $$e^x$$, but in every function that is made of series. For the program of the coach, the second heap is the slope.

## Building the idea

### Step 1: Put a complex number in

Start with the series that you know best:

$$\frac{1}{1 - x} = 1 + x + x^2 + x^3 + \dots$$

Put in $$x = \tfrac i2$$. Each term is half as long as the one before, and it is turned by a quarter turn:

$$1, \quad \frac i2, \quad -\frac14, \quad -\frac i8, \quad \frac1{16}, \quad \dots$$

Now read the sum as a walk on a map. You start at 0. You go 1 to the east, then ½ to the north, ¼ to the west, ⅛ to the south, and so on.

{% include figure.html name="ep-geo" caption="The terms for x = i/2 as a walk. Every stroke is half as long as the one before and is turned to the left by a quarter turn." %}

Where does it end? Keep two ledgers, as an accountant would. One is for the east, the other for the north.

$$\begin{aligned} \text{east:}\quad & 1 - \tfrac14 + \tfrac1{16} - \dots = \frac{1}{1 + \frac14} = 0.8 \\[4pt] \text{north:}\quad & \tfrac12 - \tfrac18 + \tfrac1{32} - \dots = \frac{\frac12}{1 + \frac14} = 0.4 \end{aligned}$$

So you end at 0.8 + 0.4i. And the formula on the left side? Put $$\tfrac i2$$ in there too, and multiply above and below by $$1 + \tfrac i2$$:

$$\frac{1}{1 - \frac i2} = \frac{1 + \frac i2}{1 + \frac14} = 0.8 + 0.4i$$

It is the same place. There is no more to an endless sum of complex numbers than this. **It is two endless sums of real numbers, kept side by side.** It has a value when both ledgers have one.

Look at what you did *not* do. You did not change the order of the walk. After every stroke, the east ledger says how far east you are and the north ledger how far north. A slanted stroke, such as 3 + 4i, writes a 3 into the one and a 4 into the other. The ledgers are not two heaps into which somebody has sorted the strokes. They are two ways of reading the same walk.

### Step 2: When does a walk arrive?

Two questions for each series are tiresome, above all when the strokes are slanted. There is one question that answers both: **how long is the whole way?**

Suppose its length is finite. After some strokes you stop and ask how much of the way is left. Say 0.06. You do not know in which directions the rest will go. But whatever it does, it cannot take you farther away than 0.06. So every later place, and the end too, lies in a circle with the radius 0.06 around you. The rest of the way is like a leash, and the leash gets shorter with every stroke.

{% include figure.html name="ep-leash" caption="After each stroke, a circle with the length of the remaining way as its radius. The end must lie in every one of the circles, and they shrink to a point." %}

For $$\tfrac i2$$ the lengths are 1, ½, ¼, and so on. The whole way is 2. After five strokes you have walked 1.9375, and 0.0625 is left. You are at 0.8125 + 0.375i. So the end is not farther than 0.0625 from there, and you know that *before* you have found it. (The true distance is 0.028.)

In the words of lesson 11.1: if the *sizes* have a finite sum, the series **converges absolutely**, and then it converges. The sizes are positive real numbers. So all the tests of lesson 11.2 work for them.

The other direction is false. Take strokes with the lengths 1, ½, ⅓, ¼, …, each turned by a quarter turn. The way has no finite length. The ledgers are

$$\begin{aligned} & -\tfrac12 + \tfrac14 - \tfrac16 + \dots = -\tfrac12\ln 2 \\[4pt] & 1 - \tfrac13 + \tfrac15 - \dots = \tfrac\pi4 \end{aligned}$$

Both have a value. This walk arrives, but only because it keeps turning. If you go the same lengths straight to the east, you never arrive. So: a finite length always arrives, whatever the directions. With an endless length, it depends on the directions. (And the strokes must at least shrink to 0. If they do not, no directions can help.)

### Step 3: The walk of the exponential function

Now take any complex number z, and put it into the layers of $$e^x$$:

$$1 + z + \frac{z^2}{2} + \frac{z^3}{6} + \frac{z^4}{24} + \dots$$

Let r be the size of z. When you multiply, sizes multiply and angles add (lesson 7.4). So each new stroke is the last one, turned by the angle of z and multiplied by $$\tfrac rk$$. While k is smaller than r the strokes grow. After that they shrink, faster and faster. And how long is the way?

$$1 + r + \frac{r^2}{2} + \frac{r^3}{6} + \dots = e^r$$

That is finite for every r. **So the walk arrives for every complex number z**, and you may call the place where it arrives $$e^z$$.

Walk it once for z = 2i. The way is $$e^2 = 7.389$$ long.

| stroke | place after it | way left |
| --- | --- | --- |
| 1 east | 1 | 6.3891 |
| 2 north | 1 + 2i | 4.3891 |
| 2 west | −1 + 2i | 2.3891 |
| 1.3333 south | −1 + 0.6667i | 1.0557 |
| 0.6667 east | −0.3333 + 0.6667i | 0.3891 |
| 0.2667 north | −0.3333 + 0.9333i | 0.1224 |
| 0.0889 west | −0.4222 + 0.9333i | 0.0335 |
| 0.0254 south | −0.4222 + 0.9079i | 0.0081 |
| 0.0063 east | −0.4159 + 0.9079i | 0.0018 |

{% include figure.html name="ep-walk" caption="The walk for z = 2i. The way is more than seven units long, and it ends at the distance 1 from the start, at the angle of 2 radians." %}

After more than seven units of way you are only 1 unit from the start. Keep that apart: the *length of the way* is $$e^{\lvert z\rvert}$$, and the *distance from the start* is something else.

Try it with other numbers. The angle of z says how sharply the walk turns. The size of z says how far it swings out before it comes to rest.

{% include viz.html type="function-plot" family="strides" caption="The layers of the exponential function as a walk. Choose the angle and the size of z, and add the strokes one by one. The circle is the leash: the end must lie inside." %}

### Step 4: Read the two ledgers

Take z = iθ with a real number θ. The angle of z is a right angle. So every stroke is level or upright, and the ledgers are

$$\begin{aligned} \text{east:}\quad & 1 - \frac{\theta^2}{2} + \frac{\theta^4}{24} - \frac{\theta^6}{720} + \dots \\[4pt] \text{north:}\quad & \theta - \frac{\theta^3}{6} + \frac{\theta^5}{120} - \dots \end{aligned}$$

In lesson 11.5 you proved what these two sums are. They are not something close to the cosine and the sine. They *are* the cosine and the sine, for every θ. So the walk ends at

$$e^{i\theta} = \cos\theta + i\sin\theta$$

That is the proof of **Euler's formula**. Look at who has done which part of the work. The *length* says that the walk arrives. The *ledgers* say where. And *lesson 11.5* says what stands in the ledgers. There is no "almost" in it, no small turn, and no new drawing. (The circle itself sits deeper down, in lesson 9.7, where the slope of the sine was found.)

And the sorting, of which lesson 7.5 was afraid? It never happened. No stroke has left its place in the line.

### Step 5: The other road leads to the same place

In lesson 7.5, $$e^{i\theta}$$ was made in another way: you cut the way into n small steps, and you looked where $$\left(1 + \tfrac{i\theta}{n}\right)^n$$ goes. Is that the same number, or do two different things have one name? Multiply out for n = 4, with the binomial theorem of lesson 5.8, and write the layers of $$e^z$$ below:

$$\begin{aligned} \left(1 + \tfrac z4\right)^4 &= 1 + z + 0.375z^2 \\[4pt] &\quad + 0.0625z^3 + 0.0039z^4 \\[8pt] e^z &= 1 + z + 0.5z^2 \\[4pt] &\quad + 0.1667z^3 + 0.0417z^4 + \dots \end{aligned}$$

They are the same strokes with the same directions. Only the later ones are too short. In general, the k-th layer of $$e^z$$ is multiplied by

$$\left(1 - \frac1n\right)\left(1 - \frac2n\right)\cdots\left(1 - \frac{k-1}{n}\right)$$

This factor lies between 0 and 1, and for a fixed k it goes to 1 when n grows. The first strokes are soon as good as right. The far ones are wrong for a long time, but they are tiny anyway. The proof below puts this into one line.

{% include figure.html name="ep-roads" caption="The walk of the exponential function for z = 2i, and the walk of the product with four small steps. The first two strokes are equal. The later ones are too short, so the second walk ends in the wrong place." %}

There is a reward. In the table of lesson 7.5 for $$\left(1 + \tfrac{2i}{n}\right)^n$$ the size came down to 1 slowly, and the angle was right much sooner. Why? Take the logarithm, with the series of lesson 11.5:

$$n\ln\left(1 + \frac zn\right) = z - \frac{z^2}{2n} + \frac{z^3}{3n^2} - \dots$$

For z = 2i the first correction is $$\tfrac 2n$$. It is *real*, so it stretches. The second one is $$-\tfrac{8i}{3n^2}$$. It is imaginary, so it turns, and it is much smaller. For n = 100 this gives the size $$e^{0.02} = 1.0202$$ and the angle 2 − 0.00027. That is the line of the table.

### Step 6: The exponents add

For real numbers, $$e^z \cdot e^w = e^{z + w}$$ is a rule you have used since Stage 4. For complex numbers it must be shown. So multiply the two series. Every layer of the first meets every layer of the second, and you get a table without end:

{% include figure.html name="ep-table" caption="Every layer of the one series times every layer of the other. Row by row, the table adds up to the product of the two sums. Diagonal by diagonal, it adds up to the exponential of z + w." %}

- **Row by row**, the table gives $$e^z \cdot e^w$$.
- **Diagonal by diagonal**, something nice happens. The diagonal with the number 2 is $$\tfrac{z^2}{2} + zw + \tfrac{w^2}{2}$$, and that is $$\tfrac{(z + w)^2}{2}$$. The binomial theorem says that it goes on like this. The diagonal with the number n is $$\tfrac{(z + w)^n}{n!}$$. So all of them together give $$e^{z + w}$$. Papers call this the **Cauchy product** of two series.

*Here* the strokes are really put into a new order. And here you need a permission. Lesson 11.1 gave it: the order is free if the sum of the sizes is finite. The sizes in this table have the sum $$e^{\lvert z\rvert} \cdot e^{\lvert w\rvert}$$. So it is allowed.

Two gifts come out of the rule. First, for z = a + ib,

$$e^{a + ib} = e^a \cdot e^{ib} = e^a(\cos b + i\sin b)$$

The real part sets the size, the imaginary part the angle. Second, multiply $$e^{i\alpha}$$ and $$e^{i\beta}$$, and read the ledgers of the product:

$$\begin{aligned} \cos(\alpha + \beta) &= \cos\alpha\cos\beta - \sin\alpha\sin\beta \\[4pt] \sin(\alpha + \beta) &= \sin\alpha\cos\beta + \cos\alpha\sin\beta \end{aligned}$$

Lesson 6.8 needed a clever drawing for these two. Here they are a fact about counting: how many products lie on a diagonal. (Do not take this for a new proof about angles in a circle. Lesson 9.7 got the slope of the sine from these very sums, and lesson 11.5 used that slope. But for the two *series* the rule needs no drawing at all, and Problem 13 builds everything from there.)

Behind this is a principle that saves much work. **What is true for the lists of coefficients is true for every complex number that you put in, as long as the length of the way is finite.** The lists do not know whether x is real.

### Step 7: A small step to the side

Back to the coach. The distance f depends on the angle x. From lesson 11.4 you know what a small step h does:

$$\begin{aligned} f(x + h) = {} & f(x) + f'(x)h + \tfrac12f''(x)h^2 \\[4pt] & + \tfrac16f'''(x)h^3 + \dots \end{aligned}$$

Now step to the *side*. Put ih in the place of h. The powers of i turn the terms to the east, north, west and south, as before:

$$\begin{aligned} f(x + ih) = {} & f(x) + i\,f'(x)h - \tfrac12f''(x)h^2 \\[4pt] & - \tfrac i6f'''(x)h^3 + \dots \end{aligned}$$

Read the ledgers.

$$\begin{aligned} \text{east:}\quad & f(x) - \tfrac12f''(x)h^2 + \dots \\[4pt] \text{north:}\quad & f'(x)h - \tfrac16f'''(x)h^3 + \dots \end{aligned}$$

**The value stands in the one ledger, and the slope in the other.** Divide the north ledger by h, and you have the slope, with a miss of $$\tfrac16f'''(x)h^2$$. Euler's formula is the case $$f = e^x$$, x = 0, h = θ, with the whole series and not only its beginning.

{% include figure.html name="ep-side" caption="The result of a step to the side, drawn as a walk with a very large step. The value lies to the east. The slope times the step points to the north. The two bends that follow are small when the step is small." %}

Now you see why the program gets better and better. With an ordinary step, the value and the gain sit in *one* number. The value uses up the digits, and you must subtract it to see the gain. With a step to the side, they never meet. The number 0.0000125218 in the north ledger has all its digits, however small it is. Nothing is subtracted. (There is an end, but it is far away. Below about 10⁻³⁰⁰ an ordinary computer has no room for so small a number, and at last the ledger shows 0.)

This is called the **complex-step method**. It works if every operation in the program has a power series at the place in question: +, −, ×, ÷, powers, roots of numbers other than 0, exponentials, logarithms, sines. It does *not* work for "without its sign", "the larger of the two", "round to whole numbers", or anything that asks "if x is larger than". Example 3 shows what happens then.

## Where the formula comes from

**A finite length arrives.** Let $$a_k = x_k + iy_k$$, and let the sizes $$\lvert a_k\rvert$$ have a finite sum. The legs of a right triangle are not longer than its longest side, so $$\lvert x_k\rvert \leq \lvert a_k\rvert$$ and $$\lvert y_k\rvert \leq \lvert a_k\rvert$$. By comparison, both ledgers converge absolutely, so both converge (lesson 11.1). Call their sums X and Y. The place after n strokes goes to X + iY.

**The leash.** From the place $$S_n$$ to a later place $$S_m$$ the walk makes the strokes $$a_{n+1}, \dots, a_m$$. By the triangle inequality of lesson 7.3,

$$\lvert S_m - S_n\rvert \leq \lvert a_{n+1}\rvert + \dots + \lvert a_m\rvert$$

Let m grow. On the left you get the distance to the end, on the right the rest of the way.

**The small steps.** Let r = $$\lvert z\rvert$$, and call the shortening factor of the k-th layer $$p_k$$. For k above n take $$p_k = 0$$. Then

$$e^z - \left(1 + \frac zn\right)^n = \sum_k (1 - p_k)\frac{z^k}{k!}$$

The size of the right side is at most the sum of the sizes. Here $$1 - p_k$$ is not negative, so that sum is

$$\sum_k (1 - p_k)\frac{r^k}{k!} = e^r - \left(1 + \frac rn\right)^n$$

That is the same difference for the *real* number r, and it goes to 0 by lesson 4.2. So the complex number never misses by more than the real one. For z = 2i and n = 100 the bound is 0.144, and the true miss is 0.020.

**The table.** Look at the products with row and column up to N, a square. Its sum is the N-th partial sum of $$e^z$$ times that of $$e^w$$, and it goes to $$e^z \cdot e^w$$. In the square lies a triangle, the diagonals up to N. Its sum goes to $$e^{z + w}$$. The products in the square but not in the triangle have a row or a column beyond N/2. So their sizes together are at most

$$A_N B_N - A_{N/2}B_{N/2}$$

where A and B are the partial sums of the lengths. Both products go to $$e^{\lvert z\rvert}e^{\lvert w\rvert}$$, so the difference goes to 0. The square and the triangle have the same limit.

**A chain of functions.** The program first turns degrees into radians, then takes a sine, then a square, then a root. Why does the slope survive? You saw it in lesson 7.11: such a function multiplies a small arrow by a number, *the same number for every direction*. That number is the derivative. An arrow ih comes out of the first function as $$g'(x) \cdot ih$$, and the second multiplies it again. In the end all the derivatives are multiplied, and that is the chain rule. A function like $$\lvert x\rvert$$ does not treat all directions alike. That is why it breaks the chain.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Draw the walk: 1 to the east, θ to the north, θ²/2 to the west, θ³/6 to the south. Its length is $$e^\theta$$, so it arrives. Read off how far east and how far north you are, and you have the cosine and the sine. If you want a slope from a program, remember which way the second stroke points: to the north, and it is the slope times the step.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The note that fills the shower

You hum a tone in the shower and let it rise slowly. Nothing special happens. Then one note fills the whole room. A little higher, and it is gone.

Two tiled walls face each other at a distance of 1.20 metres. The sound runs past your ear to one wall, back to the other, and past your ear again. That is a way of 2.40 metres, and at 343 metres a second it takes T = 0.006997 seconds. On each round trip a fifth of the strength is lost, so 0.8 is left. (We follow only the sound that runs in one direction.)

**Asked.** Which notes become loud, and how loud? How narrow is such a note? How long does it take until it has built up?

**Plan.** In lesson 7.9 a steady tone became an arrow. Let the direct sound be the arrow 1. The sound that has made one round comes later. So its arrow is shorter, by the factor 0.8, and turned back, by the angle through which the wave runs in the time T. That is $$\varphi = 2\pi fT$$. After two rounds the same happens again. What you hear is

$$\begin{aligned} & 1 + z + z^2 + z^3 + \dots = \frac{1}{1 - z} \\[4pt] & z = 0.8\,e^{-i\varphi} \end{aligned}$$

The length of the way is 1 + 0.8 + 0.64 + … = 5. That is finite, so there is a value for every note.

**Work.** *In step.* If φ is a full turn, all strokes point to the east. The sum is $$\tfrac{1}{1 - 0.8} = 5$$. The lowest such note has f = 1/T = 142.9 swings a second, in the range of a low voice. The next ones are 285.8 and 428.8.

*Half a turn.* At 214.4 swings, one and a half waves fit into the way, and z = −0.8. You walk to and fro: 1 − 0.8 + 0.64 − … = $$\tfrac{1}{1.8}$$ = 0.56.

*A quarter turn.* At 178.6 swings z = −0.8i, and the two ledgers are

$$\begin{aligned} \text{east:}\quad & 1 - 0.64 + 0.4096 - \dots \\[4pt] & = \tfrac{1}{1.64} = 0.610 \\[8pt] \text{north:}\quad & -0.8 + 0.512 - \dots \\[4pt] & = -\tfrac{0.8}{1.64} = -0.488 \end{aligned}$$

The end lies at the distance $$\sqrt{0.610^2 + 0.488^2} = 0.78$$.

{% include figure.html name="ep-shower" caption="The echoes of three notes as walks. In step, all strokes point the same way and the sound becomes five times as strong. With a quarter turn or half a turn it stays close to the start." %}

*How narrow?* Take 150 swings, not even a semitone above 142.9. Then φ is a full turn and 0.3114 radians more:

$$\begin{aligned} z &= 0.8(\cos 0.3114 - i\sin 0.3114) \\[4pt] &= 0.7615 - 0.2451i \end{aligned}$$

So 1 − z = 0.2385 + 0.2451i, with the size 0.3420, and the sum has the size 2.92 instead of 5. Each stroke is turned by only 18°. But after ten strokes that is half a turn, and the late strokes undo the early ones.

*How long?* That is the leash. After n rounds, a length of $$5 \cdot 0.8^n$$ is left, the share $$0.8^n$$ of the whole. It falls below 5 per cent for n = 14. That is a tenth of a second.

**Close.** The loudest note is nine times as strong as the weakest: 5 against 0.56. Now hang a thick curtain in front of one wall, so that only 0.3 is left after each round. Then the sum lies between $$\tfrac{1}{1.3} = 0.77$$ and $$\tfrac{1}{0.7} = 1.43$$, and no note stands out. That is why a bathroom sounds so different from a bedroom. And a short click does not wake the boom, because the walk needs its tenth of a second. You must *hold* the note.

### Example 2: Your move. Slopes without a second point

Now you are the student with the strange idea. Calculate by hand what a program would do when somebody types a complex number. In each part, find the value, find the slope from the north ledger, and compare it with the true slope.

- (a) $$F(x) = x^3$$ at x = 2, with the step 0.1i.
- (b) $$F(x) = \tfrac1x$$ at x = 2, with the step 0.1i.
- (c) $$F(x) = \sqrt x$$ at x = 4, with the step 0.2i.
- (d) The stopping distance of a car. The driver needs 0.8 seconds to react, and on this road the brakes need $$\tfrac{v^2}{14}$$ metres: $$s(v) = 0.8v + \tfrac{v^2}{14}$$. What does one more metre per second cost at v = 25? Take the huge step i.
- (e) How small must the step be until a program with sixteen digits makes no error that you can see? Take part (a).

<details class="check" markdown="1">
<summary>Part (a): the cube</summary>

$$\begin{aligned} & (2 + 0.1i)^3 \\[4pt] &\quad = 8 + 3 \cdot 4 \cdot 0.1i - 3 \cdot 2 \cdot 0.01 - 0.001i \\[4pt] &\quad = 7.94 + 1.199i \end{aligned}$$

The slope from the north ledger is 1.199/0.1 = 11.99. The true slope is $$3 \cdot 2^2 = 12$$. The miss is −0.01, and that is $$-\tfrac16F'''h^2 = -\tfrac66 \cdot 0.01$$ ✓. The value in the east ledger is 7.94 instead of 8: it has a miss too, $$-\tfrac12F''h^2 = -0.06$$.

</details>

<details class="check" markdown="1">
<summary>Part (b): one over x</summary>

Multiply above and below by the conjugate:

$$\begin{aligned} \frac{1}{2 + 0.1i} &= \frac{2 - 0.1i}{4.01} \\[4pt] &= 0.498753 - 0.0249377i \end{aligned}$$

The slope is −0.249377. The true one is −¼. With $$F''' = -\tfrac{6}{x^4} = -0.375$$ you expect the miss 0.375 · 0.01/6 = 0.000625, and you find 0.000623 ✓.

</details>

<details class="check" markdown="1">
<summary>Part (c): a root</summary>

A root halves the angle and takes the root of the size (lesson 7.6). The number 4 + 0.2i has the size √16.04 = 4.004997 and the angle arctan 0.05 = 0.0499584. So the root has the size 2.001249 and the angle 0.0249792. Its north part is

$$2.001249 \cdot \sin 0.0249792 = 0.0499844$$

and the slope is 0.0499844/0.2 = 0.249922. The true slope is $$\tfrac{1}{2\sqrt4} = 0.25$$.

</details>

<details class="check" markdown="1">
<summary>Part (d): one metre per second more</summary>

$$\begin{aligned} s(25 + i) &= 20 + 0.8i + \frac{625 + 50i - 1}{14} \\[4pt] &= 64.571 + 4.371i \end{aligned}$$

The slope is 4.371 metres for each metre per second. The true slope is $$0.8 + \tfrac{2 \cdot 25}{14} = 4.371$$. It is exact, although the step was as large as 1. The miss is $$\tfrac16F'''h^2$$, and a square has no third derivative. So for every formula of the second degree, *any* step to the side gives the exact slope.

In words: at 90 km/h, each kilometre per hour more (0.278 m/s) costs 1.2 metres of way.

</details>

<details class="check" markdown="1">
<summary>Part (e): how small?</summary>

The miss in (a) is $$h^2$$, and the slope is 12. A number with sixteen digits does not show a share below $$10^{-16}$$. So $$h^2$$ must be below about $$10^{-15}$$, and $$h = 10^{-8}$$ is enough. A smaller step does no harm. Many programs take $$10^{-20}$$ and never think about it again. With an ordinary step there is no such safe side: there, too small is as bad as too large.

</details>

### Example 3: Off the usual path. The van that rolled to the end of the pier

An ice-cream van looks for its place on a promenade. Let x be its distance from the pier in hundreds of metres. Three car parks lie at 0, 3 and 8, and their guests do not like to walk. Each hundred metres of way costs the van sales: 6, 4 and 5 euros a day. And the fee for the place is $$40e^{-x/4}$$ euros a day. It is highest at the pier. So together the place x costs

$$\begin{aligned} K(x) = {} & 6\lvert x\rvert + 4\lvert x - 3\rvert + 5\lvert x - 8\rvert \\[4pt] & + 40e^{-x/4} \end{aligned}$$

Today the van stands at x = 5. The daughter of the family has read about the step to the side. She types 5 + 0.01i, and the program prints 64.4604 − 0.0286504i.

**The wrong turn.** "The slope is −2.865. The costs fall when we drive on." So they drive on to 6, and ask again: −2.231. Still falling. At 8 the slope is −1.353, and at 10, where the promenade ends, it is −0.821. It is negative *everywhere*. The van ends up at the far end, and there it costs 101 euros a day instead of 64.

**How to notice.** Take one ordinary step. K(5) = 64.4602 and K(5.01) = 64.4816, so the slope is about +2.14. It does not even have the same sign.

Now look at the formula. How does a program find $$\lvert x - 3\rvert$$ when x is complex? It takes the *size* of the arrow: $$\sqrt{(5 - 3)^2 + 0.01^2} = 2.000025$$. That is a real number. It has no north part. So all three walks have vanished from the north ledger, and only the fee is left: $$-10e^{-5/4} = -2.865$$. The program has answered another question, without a warning.

**The right way.** Replace $$\lvert u\rvert$$ by "u if the real part is positive, −u if it is negative". That treats the small arrow as it should. Then the program prints −0.0286504 + 0.05 = 0.0213496 in the north ledger, because 6 + 4 − 5 = 5. The slope is 2.135. The van should drive *back*. Between 3 and 8 the slope is $$5 - 10e^{-x/4}$$, which is positive there. Before 3 it is $$-3 - 10e^{-x/4}$$, which is negative. So the best place is the car park at 3, with 61.89 euros a day.

**Close.** A trick that never fails in the examples can fail in your program, and it need not show it. So make it a habit: *before you trust a new way to get a slope, compare it once with an ordinary step.* Two or three equal digits are enough. And search the program for $$\lvert\ \rvert$$, "larger of two", "round" and "if". At the car park itself no method helps, because there the cost has a corner and no slope at all.

## What people get wrong

**"The strokes get shorter and shorter, so the walk arrives."** That is not enough. The lengths 1, ½, ⅓, … get shorter too, and straight to the east they lead beyond every place. Ask for the length of the *whole* way. If it is finite, you are done. If not, look at the directions.

**"The size of $$e^z$$ is $$e^{\lvert z\rvert}$$."** That is the length of the way. The size of $$e^z$$ is $$e$$ to the *real part*. For z = 10i the way is 22,026 long, and it ends at the distance 1.

**"In a series I may sort the terms as I like."** Into ledgers, always, because nothing changes its place. Into a new *order*, only if the way has a finite length. Whenever you turn a table of products by 45°, this permission is what you use.

**Degrees in the layers.** $$1 + i\theta - \tfrac{\theta^2}{2} - \dots$$ is right for radians only. With θ = 60 for 60° the terms grow up to a number with 25 digits before they shrink, and the end of the walk has the angle of 60 radians.

**"$$(e^z)^t = e^{zt}$$, as always."** True for whole numbers t. For t = ½ or t = 0.3 it can be false, because $$e^z$$ has forgotten how many turns were in z. Problem 10 shows a "proof" that lives on this mistake.

**"A step to the side has no error."** It has one, $$\tfrac16f'''h^2$$, like the ordinary step to both sides. What it does not have is the loss of digits when h is small. So make h tiny, and the error is gone.

**"The method works with every program."** Only if each operation treats the arrow in all directions alike. The size, the conjugate, rounding and "the larger of two" do not.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Put the number into 1 + x + x² + x³ + … Say first whether the walk arrives. If it does, find the end with the formula $$\tfrac{1}{1-x}$$, and write down the first terms of both ledgers.

- (a) $$x = \tfrac i3$$
- (b) $$x = \tfrac{1+i}{2}$$
- (c) x = 1 + i
- (d) x = 0.6 + 0.8i

<details class="check" markdown="1">
<summary>Solution</summary>

The sizes are the powers of $$\lvert x\rvert$$. So the way has a finite length exactly when $$\lvert x\rvert$$ is below 1.

(a) The size is ⅓, so it arrives. The end is

$$\frac{1}{1 - \frac i3} = \frac{1 + \frac i3}{1 + \frac19} = 0.9 + 0.3i$$

East: 1 − 1/9 + 1/81 − … = 0.9. North: ⅓ − 1/27 + … = 0.3.

(b) The size is $$\tfrac{\sqrt2}{2} = 0.707$$, so it arrives. The end is

$$\frac{1}{1 - \frac{1+i}{2}} = \frac{2}{1 - i} = 1 + i$$

Each power turns by 45° more: 1, ½ + ½i, ½i, −¼ + ¼i, −¼, … So the ledgers are

$$\begin{aligned} \text{east:}\quad & 1 + \tfrac12 + 0 - \tfrac14 - \tfrac14 - \tfrac18 + \dots = 1 \\[4pt] \text{north:}\quad & 0 + \tfrac12 + \tfrac12 + \tfrac14 + 0 - \tfrac18 - \dots = 1 \end{aligned}$$

(c) The size is $$\sqrt2$$. The strokes grow. The walk never arrives. The formula gives $$\tfrac{1}{-i} = i$$ all the same, but that is not the end of this walk.

(d) The size is √(0.36 + 0.64) = 1. All strokes are 1 long and do not go to 0. So the walk goes round and round and never comes to rest.

**Check.** For (b), add the first nine terms: east 1 + ½ − ¼ − ¼ − ⅛ + 1/16 + 1/16 = 1, north ½ + ½ + ¼ − ⅛ − ⅛ − 1/16 = 0.9375. You are at 1 + 0.9375i, and 0.15 of the way is left ✓.

**Answer:** (a) 0.9 + 0.3i. (b) 1 + i. (c) No end. (d) No end.

</details>

**2.** You want $$e^{0.8i}$$ without a key for the sine.

- (a) Add the first five layers, and write down the place.
- (b) How long is the way that is left? ($$e^{0.8} = 2.225541$$.)
- (c) Compare with cos 0.8 = 0.696707 and sin 0.8 = 0.717356. How far are you really from the end? Does the leash hold?
- (d) Why is the true distance so close to the length of the leash here?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The strokes are 1 east, 0.8 north, 0.32 west, 0.085333 south, 0.017067 east. So the place is

$$\begin{aligned} \text{east:}\quad & 1 - 0.32 + 0.017067 = 0.697067 \\[4pt] \text{north:}\quad & 0.8 - 0.085333 = 0.714667 \end{aligned}$$

(b) The way so far is 1 + 0.8 + 0.32 + 0.085333 + 0.017067 = 2.222400. So 2.225541 − 2.222400 = 0.003141 is left.

(c) The differences are 0.000360 to the west and 0.002689 to the north. Together √(0.000360² + 0.002689²) = 0.002713. That is less than 0.003141 ✓.

(d) The next stroke is $$\tfrac{0.8^5}{120} = 0.002731$$, and it makes up most of the rest. When the strokes shrink fast, the rest is nearly one single straight stroke.

**Check.** The next stroke goes north, and the end lies to the north ✓.

**Answer:** (a) 0.697067 + 0.714667i. (b) 0.003141. (c) 0.002713, the leash holds. (d) The next stroke alone has the length 0.002731.

</details>

**3.** Does the walk arrive? If so, is the length of the way finite? Find the end where you can. The sums begin with k = 1, except in (c) and (d), where they begin with k = 0.

- (a) $$\sum \tfrac{i^k}{k^2}$$
- (b) $$\sum \tfrac{i^k}{\sqrt k}$$
- (c) $$\sum \left(\tfrac{3+4i}{6}\right)^k$$
- (d) $$\sum \tfrac{(3+4i)^k}{k!}$$
- (e) $$\sum \tfrac{1 + i^k}{k}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The sizes are $$\tfrac{1}{k^2}$$. Their sum is finite. It arrives, with a finite way.

(b) The sizes are $$\tfrac{1}{\sqrt k}$$, and their sum is not finite. So look at the ledgers. East: −1/√2 + 1/√4 − 1/√6 + … North: 1 − 1/√3 + 1/√5 − … In both, the signs change and the terms shrink to 0. So both have a value (lesson 11.2). It arrives, but the way has no finite length.

(c) The size of (3 + 4i)/6 is 5/6, below 1. The end is

$$\frac{6}{3 - 4i} = \frac{6(3 + 4i)}{25} = 0.72 + 0.96i$$

(d) This is $$e^{3+4i}$$. It arrives, and the way has the length $$e^5 = 148.4$$. The end is

$$e^3(\cos 4 + i\sin 4) = -13.13 - 15.20i$$

(e) The north ledger is 1 − ⅓ + ⅕ − … = π/4. But the east ledger is 1 + 0 + ⅓ + 2/4 + ⅕ + 0 + 1/7 + 2/8 + …, and it contains 1 + ⅓ + ⅕ + 1/7 + …, which has no end. So the walk does not arrive. It drifts to the east for ever.

**Check.** For (d): the distance from the start is $$\sqrt{13.13^2 + 15.20^2} = 20.09 = e^3$$ ✓. The way was seven times as long.

**Answer:** (a) Arrives, finite way. (b) Arrives, but the way is endless. (c) 0.72 + 0.96i, finite way. (d) −13.13 − 15.20i, finite way. (e) Does not arrive, because of the east ledger.

</details>

**4.** A third proof, in four lines. Lesson 11.5 had an idea that works again and again: build a quantity that should not change. Take

$$g(\theta) = (\cos\theta + i\sin\theta) \cdot e^{-i\theta}$$

- (a) A function with complex values is differentiated ledger by ledger. Show that the slope of cos θ + i sin θ is i(cos θ + i sin θ).
- (b) The slope of $$e^{-i\theta}$$ is $$-i\,e^{-i\theta}$$. Find the slope of g with the product rule.
- (c) What is g(0)? What follows?
- (d) From which of the facts in this lesson does the proof live, without saying so?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The slope is −sin θ + i cos θ. And i(cos θ + i sin θ) = i cos θ − sin θ. They are the same.

(b) Write u = cos θ + i sin θ. Then

$$g' = iu \cdot e^{-i\theta} + u \cdot \left(-i\,e^{-i\theta}\right) = 0$$

(c) Both ledgers of g have the slope 0, so g does not change. g(0) = 1 · 1 = 1. So g = 1 for every θ. Multiply by $$e^{i\theta}$$ on both sides:

$$\cos\theta + i\sin\theta = e^{i\theta}$$

(d) First, that $$e^{-i\theta}$$ has a value at all, so that its walk arrives. Second, that its layers may be differentiated one by one, which gives the slope in (b). Third, that $$e^{i\theta} \cdot e^{-i\theta} = 1$$, which is the rule of Step 6. So the four lines are short because the work has been done before.

**Check.** Test the slope in (a) at θ = 0: it is i. At the start, the arrow 1 moves to the north ✓.

**Answer:** (a) Both are −sin θ + i cos θ. (b) 0. (c) g is 1 everywhere, and that is Euler's formula. (d) The walk arrives, the layers may be differentiated, and the exponents add.

</details>

**5.** The figure shows the first strokes of four walks of $$e^z$$. The numbers to choose from are 3i, −2, 1 + 2i, −1 + 2i and 2. One of them is left over.

{% include figure.html name="ep-four" caption="Four walks of the exponential function, each drawn in its own scale. The first stroke always goes to the east and has the length 1." %}

- (a) Which number belongs to A, B, C and D? Say what you looked at.
- (b) For each of the four, where does the walk end? Give the distance from the start and the angle.
- (c) B and C have ways of the same length. Why? And why do they end at such different distances?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *The second stroke is z itself*, and from stroke to stroke the walk turns by the angle of z. In A every corner is a right angle, so z is 3i. In B the walk turns by less than a right angle, so the angle of z is acute, and z = 1 + 2i. In C it turns by more than a right angle: z = −1 + 2i. In D it goes to and fro on one line, so the angle is 180°, and z = −2. The number 2 is left over: its walk would go straight to the east.

(b) The distance is $$e^a$$, and the angle is b in radians.

| walk | z | distance | angle |
| --- | --- | --- | --- |
| A | 3i | 1 | 3, or 171.9° |
| B | 1 + 2i | 2.718 | 2, or 114.6° |
| C | −1 + 2i | 0.368 | 2, or 114.6° |
| D | −2 | 0.135 | 0 |

(c) The length of the way depends only on the size of z, and both have the size √5. So both ways are $$e^{\sqrt5} = 9.36$$ long. But B turns gently, so its strokes work together for a while. C turns sharply, and each stroke takes back a part of the one before.

**Check.** In B and C the strokes with the same number have the same length. Compare them in the figure ✓.

**Answer:** (a) A: 3i, B: 1 + 2i, C: −1 + 2i, D: −2. (b) See the table. (c) Same size of z, so the same length of way; the real part decides about the distance.

</details>

### In the wild

**6.** Why do shot-putters not throw at 42°? With the numbers of the opening, the best angle of the formula is about 42°. Good athletes throw at 35° or so. A reason is that nobody can push as hard upwards as forwards. Suppose that this athlete loses 0.05 metres a second for each degree more. So the program now uses the speed 13.0 − 0.05(x − 35) at the angle x. It prints for two inputs:

| you type | it prints |
| --- | --- |
| 35 + 0.01i, speed fixed | 18.774394851 + 0.001252182i |
| 35 + 0.01i, speed falls | 18.774394971 − 0.000017162i |

- (a) What does one more degree bring with a fixed speed? And with a falling speed?
- (b) By how much does the distance grow with each metre a second of speed? Get it from the two results.
- (c) The program without a step prints 18.774393996 for a fixed speed. Use the east ledger to find the second derivative.
- (d) From (a) and (c), estimate the best angle for a fixed speed. Why is it not exactly 41.9°, the true best angle?
- (e) How many digits of (c) can you trust, if the program prints nine decimals? Why is the slope so much better?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Divide by 0.01. Fixed: 0.1252 metres, twelve and a half centimetres for each degree. Falling: −0.0017 metres. For this athlete 35° is already the best angle, within a fraction of a degree.

(b) The falling speed takes away 0.1252 + 0.0017 = 0.1269 metres for each degree. That comes from 0.05 metres a second. So the distance grows by 0.1269/0.05 = 2.54 metres for each metre a second. The best angle of all, 42°, would bring only 0.44 metres more than 35°. *Train the speed.*

(c) The east ledger is $$f - \tfrac12f''h^2$$. The difference is 18.774394851 − 18.774393996 = 0.000000855. So

$$f'' = -\frac{2 \cdot 0.000000855}{0.01^2} = -0.0171$$

in metres for each degree squared.

(d) A parabola with the slope 0.1252 and the bend −0.0171 has its top 0.1252/0.0171 = 7.3 degrees further on, at 42.3°. The true curve is no parabola. So the estimate is a first step of Newton's method for f′ = 0 (lesson 9.16), and it is good to half a degree.

(e) The difference is 855 units of the last decimal, and each of the two numbers may be wrong by half a unit. So about three digits. Here you *did* subtract two numbers that are almost equal. The slope stands alone in its ledger, and nothing had to be subtracted.

**Check.** For (b): at a fixed angle, twice the speed gives about four times the distance. So the growth is about 2 · 18.77/13 = 2.9 for each metre a second, a little less because of the 2.10 metres at the start ✓.

**Answer:** (a) 0.1252 m and −0.0017 m for each degree. (b) About 2.54 m for each m/s. (c) −0.0171 m per degree squared. (d) About 42.3°; the curve is not a parabola. (e) About three; the east ledger needs a subtraction.

</details>

**7.** A wok as an antenna. People have caught Wi-Fi signals with a wok behind the receiver. But a wok is dented. At a dent of the depth ε the wave makes a detour of 2ε, so its arrow is turned by $$\varphi = \tfrac{4\pi\varepsilon}{\lambda}$$, where λ is the wavelength. The receiver adds up the arrows from all parts of the wok. So the signal is multiplied by the *average* of $$e^{i\varphi}$$.

- (a) Put φ into the layers and take the average of each. The dents go to both sides equally, so the average of φ, of φ³ and of every odd power is 0. The average of φ² is σ². What is the average of $$e^{i\varphi}$$, up to the second order? By what share does the *power* fall, which goes with the square of the signal? (Up to the second order too.)
- (b) The dents are 2 mm deep (this is the root of the average of ε²). Wi-Fi has a wavelength of 125 mm, television from a satellite 25 mm. Find σ for both, and the share of the power that is left according to (a).
- (c) For satellite television the result of (a) makes no sense. Why?
- (d) For dents whose depths follow a bell curve, the average of $$\varphi^{2m}$$ is $$\tfrac{(2m)!}{2^m\,m!}\sigma^{2m}$$. Add up all layers. Correct (b).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The average of $$1 + i\varphi - \tfrac{\varphi^2}{2} - \dots$$ is $$1 - \tfrac{\sigma^2}{2}$$. The north ledger is empty, because to each arrow that is turned to the left there is one turned to the right. The square is $$1 - \sigma^2$$, up to the second order. So the power falls by the share σ².

(b) For Wi-Fi σ = 4π · 2/125 = 0.201, and σ² = 0.040. So 96 per cent is left. For television σ = 4π · 2/25 = 1.005, and σ² = 1.011. So "−1 per cent" is left.

(c) A power cannot be negative. The formula of (a) is a first correction for *small* angles. An angle of 1 radian is not small, and the layers that were left out are as large as the ones that were kept.

(d) The layer with the number 2m is

$$\frac{(-1)^m}{(2m)!} \cdot \frac{(2m)!}{2^m\,m!}\sigma^{2m} = \frac{1}{m!}\left(-\frac{\sigma^2}{2}\right)^m$$

These are the layers of the exponential function. So the average is $$e^{-\sigma^2/2}$$, and the power is multiplied by $$e^{-\sigma^2}$$. For Wi-Fi that is $$e^{-0.0404} = 0.960$$, the same as before. For television it is $$e^{-1.011} = 0.364$$.

**Check.** The new formula begins with $$1 - \sigma^2$$, as it must, and it is never negative ✓.

**Answer:** (a) $$1 - \tfrac{\sigma^2}{2}$$, and the power falls by σ². (b) 0.201 and 96 %; 1.005 and −1 %. (c) An angle of one radian is not small. (d) $$e^{-\sigma^2}$$: 96 % and 36 %. A dented wok is fine for Wi-Fi and poor for satellite television.

</details>

**8.** The angle that does not exist. A fingerprint scanner in an office lock is a block of glass. Light with the wavelength 0.65 µm (measured in air) hits the upper side from inside, at 60° from the upright. In glass it is 1.5 times slower than in air. So the law of refraction asks for an angle β in the air with

$$\sin\beta = 1.5 \cdot \sin 60°$$

- (a) How large is the right side? Why is there no real angle β?
- (b) Show with $$\sin\beta = \tfrac{e^{i\beta} - e^{-i\beta}}{2i}$$ that $$\sin\left(\tfrac\pi2 + iy\right) = \cosh y$$. Find y.
- (c) In the air above the glass, the wave has the factor $$e^{ikx\cos\beta}$$ at the height x, with $$k = \tfrac{2\pi}{\lambda}$$. Show that $$\cos\left(\tfrac\pi2 + iy\right) = -i\sinh y$$. For +y the factor grows without end, which makes no sense. Take −y. What does the wave do now?
- (d) How strong is the wave at the heights 0.1 µm, 0.5 µm and 1 µm? The ridges of a finger touch the glass, and the grooves are some 50 µm away. What does the camera under the block see?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1.5 · 0.86603 = 1.2990. A sine of a real angle is never larger than 1.

(b) First, $$e^{i\pi/2} = i$$ and $$e^{-i\pi/2} = -i$$. The exponents add, so

$$\begin{aligned} \sin\left(\tfrac\pi2 + iy\right) &= \frac{i\,e^{-y} - (-i)\,e^{y}}{2i} \\[4pt] &= \frac{e^{-y} + e^{y}}{2} = \cosh y \end{aligned}$$

cosh y = 1.2990 gives $$y = \ln(1.2990 + \sqrt{1.2990^2 - 1}) = 0.7553$$, or −0.7553.

(c) In the same way,

$$\begin{aligned} \cos\left(\tfrac\pi2 + iy\right) &= \frac{i\,e^{-y} + (-i)\,e^{y}}{2} \\[4pt] &= -i\sinh y \end{aligned}$$

For −y it is +i sinh 0.7553 = 0.8292i. Then the factor is $$e^{ikx \cdot 0.8292i} = e^{-0.8292kx}$$. It does not turn. It only fades. An imaginary part of an angle turns a wave into a decay.

(d) k = 2π/0.65 = 9.666 per µm, so the rate is 0.8292 · 9.666 = 8.015 per µm. At 0.1 µm: $$e^{-0.80} = 0.449$$. At 0.5 µm: 0.018. At 1 µm: 0.0003. The wave holds on to the glass like a film, thinner than a thousandth of a millimetre. Over a groove it meets nothing, and all the light is thrown back. That place looks bright. Where a ridge touches, the skin takes light out of the film. That place looks dark. So the camera sees the ridges as dark lines.

**Check.** The two results must obey sin² + cos² = 1, also here: $$1.2990^2 + (0.8292i)^2 = 1.6875 - 0.6875 = 1$$ ✓.

**Answer:** (a) 1.299, larger than 1. (b) y = ±0.7553. (c) It fades as $$e^{-0.8292kx}$$. (d) 0.449, 0.018 and 0.0003; ridges are dark, grooves are bright.

</details>

**9.** A buzz for the price of two cosines. The buzz of an insect, or of a cheap synthesizer, is a tone with *all* its overtones: with θ for the place in the swing,

$$\begin{aligned} b(\theta) = {} & 1 + r\cos\theta + r^2\cos 2\theta \\[4pt] & + r^3\cos 3\theta + \dots \end{aligned}$$

Each overtone has the share r of the one before. With r = 0.9 you would need about a hundred cosines for each of the 44,100 values in a second.

- (a) Read b as the east ledger of a walk, and show that

$$b(\theta) = \frac{1 - r\cos\theta}{1 - 2r\cos\theta + r^2}$$

- (b) For r = 0.9, find b at θ = 0, at 90° and at 180°.
- (c) At which small θ has b fallen to half its height? Try θ = 0.10, 0.11 and 0.12. What does the wave look like?
- (d) Your boss wants a softer tone. What do you do with r? What happens at r = 1?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Put $$z = r\,e^{i\theta}$$. Then $$z^k = r^k(\cos k\theta + i\sin k\theta)$$, so b is the east ledger of 1 + z + z² + … = $$\tfrac{1}{1 - z}$$. Multiply above and below by the conjugate of the lower part:

$$\frac{1}{1 - z} = \frac{1 - r\cos\theta + ir\sin\theta}{(1 - r\cos\theta)^2 + r^2\sin^2\theta}$$

Below stands $$1 - 2r\cos\theta + r^2$$, because cos² + sin² = 1. The east part above is $$1 - r\cos\theta$$.

(b) At 0: $$\tfrac{0.1}{0.01} = 10$$. At 90°: $$\tfrac{1}{1.81} = 0.552$$. At 180°: $$\tfrac{1.9}{3.61} = 0.526$$.

(c) θ = 0.10 gives 5.50, θ = 0.11 gives 5.05 and θ = 0.12 gives 4.64. So the half height is at about 0.11 radians, or 6.4°. The wave is flat for nearly the whole swing, and then comes a sharp peak, once in every swing. That is the buzz.

(d) Make r smaller. Then the overtones fade sooner, and the peak becomes low and broad. For r = 1 the strokes do not shrink. The sum has no value, for no θ. The formula shows it only at θ = 0, where it becomes $$\tfrac00$$. Everywhere else it gives a harmless ½. That is not the sum. The formula goes on beyond its border, as in Problem 1 (c).

**Check.** At θ = 0 the sum is 1 + r + r² + … = $$\tfrac{1}{1 - 0.9}$$ = 10 ✓.

**Answer:** (a) See above. (b) 10, 0.552, 0.526. (c) About 0.11; a sharp peak in every swing. (d) A smaller r; at r = 1 there is no sum.

</details>

**10.** Find the mistake. A trainee writes the program for a turntable in a shop window. It turns once per minute, so at the time t, in minutes, it should stand at $$e^{2\pi it}$$. The trainee writes a comment above the line:

> $$e^{2\pi i} = 1$$, so $$e^{2\pi it} = (e^{2\pi i})^t = 1^t = 1$$. The table never moves. No motor needed.

- (a) Test the claim at t = ½.
- (b) Which of the equals signs is false, and why?
- (c) For which t is $$(e^z)^t = e^{zt}$$ always true?
- (d) The same mistake in earnest. A photo has been turned by 300°. A program stores the turn as the number $$w = e^{i \cdot 300°}$$. To show half of the turn in a film, it computes $$\sqrt w$$. What does the program show, and what should it show? What would you store?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$e^{\pi i} = -1$$, not 1. After half a minute the table has made half a turn.

(b) The first one is right. The second one, $$e^{2\pi it} = (e^{2\pi i})^t$$, is false. The number $$e^{2\pi i}$$ is 1, and the number 1 does not remember that a full turn has been made. It is also $$e^0$$ and $$e^{4\pi i}$$. Whoever takes the number 1 and raises it to the power t starts from an exponent that is lost.

(c) For whole numbers t. Then the power is a product of equal factors, and by Step 6 the exponents add: $$e^z \cdot e^z = e^{2z}$$. For z real it is also true for every t, because then $$e^z$$ belongs to only one real exponent.

(d) The program sees w = 0.5 − 0.866i. The angle of this number is −60°, as far as the program knows. So $$\sqrt w$$ has the angle −30°. The film shows a small turn to the right. It should show 150° to the left. Store the *angle*, 300°, and not the number. An angle can be halved. The number has forgotten the full turn.

**Check.** Both answers are roots: 2 · 150° = 300°, and 2 · (−30°) = −60°, which is the same direction ✓. A root has two values, and the program took the wrong one.

**Answer:** (a) −1. (b) The second; 1 has forgotten the turn. (c) For whole numbers t. (d) It shows −30° and should show 150°. Store the angle.

</details>

### Stretch

**11.** A number whose square is nothing. The step to the side works because $$i^2 = -1$$ sends the second-order term into the other ledger. It would be even better if the second-order term did not exist. So invent a symbol ε with ε ≠ 0 and **ε² = 0**, and calculate with a + bε as with ordinary numbers.

- (a) Multiply (a + bε)(c + dε). What do you see in the second ledger, if b and d are slopes?
- (b) Show that $$f(x + \varepsilon) = f(x) + f'(x)\varepsilon$$ for every function with a power series. How large is the miss?
- (c) Find $$\tfrac{1}{c + d\varepsilon}$$. When does it fail?
- (d) Find the slope of $$x^2e^x$$ at x = 1. Put in 1 + ε and work from the inside to the outside, as a program would.
- (e) The pairs a + bε are called **dual numbers**. A program that needs a slope may use them, or the step to the side. Which has an error, and which needs less work?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ac + (ad + bc)ε + bdε² = ac + (ad + bc)ε. The second ledger holds the product rule: slope of the first times the second, plus the first times the slope of the second.

(b) Put ε into the Taylor series in the place of h:

$$\begin{aligned} f(x + \varepsilon) = {} & f(x) + f'(x)\varepsilon \\[4pt] & + \tfrac12f''(x)\varepsilon^2 + \dots \end{aligned}$$

From ε² on, everything is 0. So the series *stops*, and there is no miss at all.

(c) Multiply above and below by c − dε. Below you get c² − d²ε² = c². So

$$\frac{1}{c + d\varepsilon} = \frac1c - \frac{d}{c^2}\varepsilon$$

That is the rule for the slope of 1/v. It fails for c = 0. So ε itself has no reciprocal, although it is not 0.

(d) First (1 + ε)² = 1 + 2ε. Then $$e^{1+\varepsilon} = e \cdot e^\varepsilon = e(1 + \varepsilon)$$. The product:

$$(1 + 2\varepsilon) \cdot e(1 + \varepsilon) = e(1 + 3\varepsilon)$$

So the value is e and the slope is 3e = 8.155.

(e) Dual numbers have no error of the method, for any step. The step to the side has $$\tfrac16f'''h^2$$, which you can make as small as you like. In both, each number becomes a pair. A product needs three real products for dual numbers and four for complex ones. On the other side, many languages have complex numbers built in, and nobody has to write anything new. Both share one limit: a run gives the slope for *one* input. A neural network with a million weights would need a million runs. That is why it is trained by going backwards instead (Paper Lab 9, Problem 17).

**Check.** The product rule for (d): $$(x^2e^x)' = (2x + x^2)e^x$$, at 1 that is 3e ✓.

**Answer:** (a) The product rule. (b) No miss. (c) $$\tfrac1c - \tfrac{d}{c^2}\varepsilon$$, not for c = 0. (d) 3e = 8.155. (e) Dual numbers have no error and need slightly less work.

</details>

**12.** An endless sum of waves that is a straight line. In lesson 11.3 you found $$-\ln(1 - z) = z + \tfrac{z^2}{2} + \tfrac{z^3}{3} + \dots$$ for real z. By the principle of Step 6 it holds for complex z inside the circle, and by the theorem of Abel in Problem 13 of that lesson it holds on the edge too, wherever the walk arrives. Put in $$z = e^{i\theta}$$ with θ between 0 and 2π.

- (a) Write down both ledgers of the series.
- (b) Take out the middle: show that $$1 - e^{i\theta} = 2\sin\tfrac\theta2 \cdot e^{i(\theta - \pi)/2}$$.
- (c) So what are the two sums?
- (d) Test the north ledger at θ = 90°. Which old friend is that?
- (e) What does the sum give for θ = 0? And what does the line give? Look at the figure in the solution and say what the sum does near 0.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) East: cos θ + ½ cos 2θ + ⅓ cos 3θ + … North: sin θ + ½ sin 2θ + ⅓ sin 3θ + …

Does this walk arrive? The way has no finite length, and the signs do not simply take turns. But without the weights 1/k the strokes are a geometric sum, $$e^{i\theta} + \dots + e^{in\theta}$$, and its size is never above $$2/\lvert 1 - e^{i\theta}\rvert$$. So the running totals of the cosines and of the sines stay between two bounds, and the weights 1/k fall to 0. By Dirichlet's test (lesson 11.2) both ledgers have a value, for every θ between 0 and 2π.

(b) As in lesson 7.7, take out half of the angle:

$$\begin{aligned} 1 - e^{i\theta} &= e^{i\theta/2}\left(e^{-i\theta/2} - e^{i\theta/2}\right) \\[4pt] &= -2i\sin\tfrac\theta2 \cdot e^{i\theta/2} \end{aligned}$$

And −i is $$e^{-i\pi/2}$$, so together it is $$2\sin\tfrac\theta2 \cdot e^{i(\theta - \pi)/2}$$.

(c) The logarithm of a number is the logarithm of its size plus i times its angle. The angle (θ − π)/2 lies between −90° and 90°, so no full turn is lost. With the minus sign in front:

$$\begin{aligned} & \sum \frac{\cos k\theta}{k} = -\ln\left(2\sin\tfrac\theta2\right) \\[4pt] & \sum \frac{\sin k\theta}{k} = \frac{\pi - \theta}{2} \end{aligned}$$

The second sum is a **straight line** between 0 and 2π.

{% include figure.html name="ep-saw" caption="The sum of sin θ, half of sin 2θ, a third of sin 3θ and so on, with 3 terms and with 20 terms, and the straight line that they approach." %}

(d) At 90° the sines are 1, 0, −1, 0, 1, … So the sum is 1 − ⅓ + ⅕ − … And the line gives (π − π/2)/2 = π/4 ✓.

(e) At θ = 0 every sine is 0, so the sum is 0. The line would give π/2. Just to the left of 0 stands the end of the last tooth, at −π/2. So the sum has a jump there, and at the jump it takes the middle. In the figure you see that the sum climbs very steeply near 0, and with more terms more steeply. No finite number of waves can jump. And look at the tip beside the jump. It shoots over the line by about 0.28. More terms do not make it lower. They only push it closer to 0. So at every fixed θ the sum goes to the line, but there is always a θ, nearer and nearer to 0, where it is still off by 0.28.

**Check.** At θ = 1 the line gives 1.0708. Three terms give 0.8415 + 0.4546 + 0.0470 = 1.3431, twenty terms give 1.0726. It comes slowly, because the way has no finite length.

**Answer:** (a) See above. (b) See above. (c) $$-\ln\left(2\sin\tfrac\theta2\right)$$ and $$\tfrac{\pi - \theta}{2}$$. (d) 1 − ⅓ + ⅕ − … = π/4. (e) 0 against π/2; the sum takes the middle of the jump.

</details>

**13.** Pi without a circle. Suppose you have never seen a circle. You only have the two series C(x) = 1 − x²/2 + x⁴/24 − … and S(x) = x − x³/6 + x⁵/120 − …, and you call C(x) + iS(x) = $$e^{ix}$$.

- (a) Show with $$e^{ix} \cdot e^{-ix} = 1$$ that C² + S² = 1.
- (b) C(0) = 1. Show that C(1.6) is negative. (Use C ≤ 1 − x²/2 + x⁴/24 for these x.) So C has a zero between 0 and 1.6. Call the first one q.
- (c) Between 0 and q the sum C is positive, and the slope of S is C. What is S(q)?
- (d) So what is $$e^{iq}$$? And $$e^{4iq}$$? What follows for C and S?
- (e) Find q to three decimals. What have you found?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) C has only even powers and S only odd ones. So C(−x) = C(x) and S(−x) = −S(x), and $$e^{-ix} = C - iS$$. The product is

$$(C + iS)(C - iS) = C^2 + S^2$$

By Step 6 it is $$e^0 = 1$$.

(b) 1 − 1.28 + 6.5536/24 = 1 − 1.28 + 0.27307 = −0.00693. So C(1.6) is below 0. The next term is negative, and after that the terms shrink with alternating signs, so the bound holds. C is continuous, so by lesson 8.7 it has a zero between 0 and 1.6.

(c) By (a), S(q)² = 1 − 0 = 1. So S(q) is 1 or −1. S starts at 0 and rises as long as its slope C is positive. So S(q) = 1.

(d) $$e^{iq} = 0 + i \cdot 1 = i$$. The exponents add, so $$e^{4iq} = i^4 = 1$$. So

$$e^{i(x + 4q)} = e^{ix} \cdot e^{4iq} = e^{ix}$$

Both C and S repeat after 4q. The series, which look like polynomials without an end, are *periodic*.

(e) Newton's method for C(x) = 0 has the rule x + C/S. From 1.6 the true value C(1.6) = −0.02920 and S(1.6) = 0.99957 lead to 1.6 − 0.02921 = 1.57079. So q = 1.571, and 4q = 6.283. This is 2π. In this world π is *defined* as twice the first zero of C. That the same number measures circles is then a theorem.

**Check.** At x = 1.57079 the first five terms of C give 1 − 1.233691 + 0.253665 − 0.020863 + 0.000919 = 0.000030. The next term is −0.000025. So the sum is 0.000005, and 1.57079 lies just below the zero ✓.

**Answer:** (a) See above. (b) C(1.6) ≤ −0.0069. (c) 1. (d) i and 1; both repeat after 4q. (e) q = 1.571, half of π.

</details>

## In a paper

W. Squire and G. Trapp, "Using Complex Variables to Estimate Derivatives of Real Functions", SIAM Review 40(1), 1998, pp. 110–112.

This paper of three pages has made the step to the side known. Engineers now use it to find out how the lift of a wing changes when its shape changes a little. The authors begin with the ordinary step to both sides, their equation (1):

$$F'(x_0) \sim \frac{F(x_0 + h) - F(x_0 - h)}{2h}$$

and with the trouble you know from the coach. One is

> faced with the dilemma of using a small h to minimize the truncation error vs. avoiding a small h because of the subtractive cancellation error.

*Truncation error* is the part of the series that was cut off. *Subtractive cancellation* is the loss of digits when two almost equal numbers are subtracted. Then they put ih in the place of h, and write that "the approximation in (1) can be rewritten" as

$$F'(x_0) \sim \frac{\operatorname{Im} F(x_0 + ih)}{h}$$

**What stands between the lines.** The step from the first formula to the second is left to you. With ih in the place of h, (1) becomes

$$\frac{F(x_0 + ih) - F(x_0 - ih)}{2ih}$$

F has real coefficients. So the conjugate of the input gives the conjugate of the output: F(x₀ − ih) is the mirror image of F(x₀ + ih). A number minus its mirror image is 2i times its imaginary part. The 2i cancels, and h is left below ✓. The paper names the condition a few lines later: "also assume that F is real on the real axis". Without it, the second formula is not the first one.

**The table.** Their example is $$F(x) = x^{9/2}$$ at 1.5. This is a part of Table 1. The paper prints 17 digits, and it writes 0.1D−01 for 0.01.

| h | equation (1) | to the side |
| --- | --- | --- |
| 10⁻² | 18.602018345 | 18.599607128 |
| 10⁻⁴ | 18.600812855 | 18.600812614 |
| 10⁻⁶ | 18.600812734 | 18.600812734 |
| 10⁻¹⁰ | 18.600814222 | 18.600812734 |
| 10⁻¹³ | 18.601231666 | 18.600812734 |
| 10⁻¹⁶ | 20.539125956 | 18.600812734 |
| 10⁻¹⁷ | 0 | 18.600812734 |

{% include figure.html name="ep-paper" caption="The misses in the paper's Table 1, on two log scales. Down to a step of about a millionth, both columns run side by side. Then the ordinary step gets worse again, and the step to the side goes down to the last digit." %}

**Work it.** (a) Find the true slope and F‴ at 1.5. What miss do you expect in each column for h = 0.01? (b) Take the average of the two columns in the first row. What do you notice, and why does it happen? (c) The computer kept 56 binary digits. So numbers between 4 and 8, such as F(1.5) = 6.2, lie $$2^{-53} = 1.1102 \cdot 10^{-16}$$ apart. How many of these grains are in the 20.539 of the last row but one? Which values could have stood there instead? (d) Near 1.5 the numbers lie $$2^{-55}$$ apart. Why is the last row 0?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The slope is $$4.5 \cdot 1.5^{3.5} = 18.600813$$. The third derivative is

$$F''' = 4.5 \cdot 3.5 \cdot 2.5 \cdot 1.5^{1.5} = 72.34$$

So $$\tfrac16F'''h^2 = 0.001206$$. The ordinary step has the miss +0.001206, and the table shows 18.602018 − 18.600813 = 0.001205 ✓. The step to the side has −0.001206, and the table shows 18.599607 − 18.600813 = −0.001206 ✓. *At h = 0.01 the new formula is exactly as bad as the old one.*

(b) (18.602018345 + 18.599607128)/2 = 18.600812737. The slope with nine decimals is 18.600812734. So the miss is only 0.000000003, or 0.000000002 if you take all the digits of the paper. The second-order terms have opposite signs, because $$(ih)^2 = -h^2$$, and in the average they cancel. What is left is of the fourth order, $$\tfrac{1}{120}F^{(5)}h^4 = 2.0 \cdot 10^{-9}$$. This gift stands in the table, and the paper does not mention it.

(c) 20.539126 · 2 · 10⁻¹⁶ = 4.1078 · 10⁻¹⁵. Divided by one grain, that is 37.0. So the difference of the two values was 37 grains. With 36 grains the table would say 19.98, with 38 it would say 21.09. A slope of 18.6 could not even be written down with this step.

(d) $$2^{-55} = 2.8 \cdot 10^{-17}$$. The step 10⁻¹⁷ is less than half of that. So 1.5 + h is rounded back to 1.5, and so is 1.5 − h. The computer subtracts a number from itself.

</details>

**Read the claim closely.** Formula (2) "eliminates the subtractive cancellation error". Which one? The subtraction that *you* bring in when you compare two values. It does not touch a subtraction *inside* F. Try

$$F(x) = \frac{1 - \cos x}{x^2}$$

at $$x = 10^{-4}$$, on a computer with 16 digits. By the series of the cosine, the slope is about $$-\tfrac{x}{12} = -0.0000083$$. The step to the side gives +0.000044, with h = 10⁻¹⁰ and with h = 10⁻²⁰. It has the wrong sign, and it does not change when you change h, so it looks trustworthy. The digits were lost in 1 − cos x. Write $$2\sin^2\tfrac x2$$ in its place, and the same method gives −0.0000083333.

Two small slips are easy to find with a pencil. In the paper's formula (2) a bracket is opened and never closed. And the text says that h goes down to 10⁻¹⁹, but the last line of Table 1 is 0.1D−19, and that is 10⁻²⁰.

**Four things for a reader.**

- When a paper says "can be rewritten", rewrite it. Here it takes two lines, and they show you the condition that you need.
- Learn how a table writes its numbers before you read them. 0.1D−01 is 0.01, not 0.1.
- Garbage has a pattern. 20.539 looks like a bad measurement, but it is 37 grains of the computer divided by twice the step, and you can calculate it.
- The examples in a paper are friendly to the method. Look for one that is not, and try it before you use the method.

## In code

Optional. Nothing later depends on it.

The program walks to $$e^{2i}$$ with two ledgers and a leash. Then it asks the coach's question in both ways.

```python
"""Walk to e to the power z with two ledgers, then step to the side."""
import cmath
import math


def walk(z, strokes):
    """Yield the number of the stroke, the two ledgers and the way left."""
    east = north = 0.0
    stroke = complex(1)
    left = math.exp(abs(z))
    for k in range(strokes):
        east += stroke.real
        north += stroke.imag
        left -= abs(stroke)
        yield k, east, north, max(left, 0.0)
        stroke *= z / (k + 1)


def throw(degrees, speed=13.0, height=2.1, g=9.81):
    """Return how far the ball flies. The angle may be complex."""
    angle = degrees * math.pi / 180
    up, ahead = speed * cmath.sin(angle), speed * cmath.cos(angle)
    return ahead / g * (up + cmath.sqrt(up * up + 2 * g * height))


def ordinary(f, x, h):
    """Return the slope from two values, one on each side of x."""
    return (f(x + h) - f(x - h)).real / (2 * h)


def sideways(f, x, h):
    """Return the slope from one value, a step to the side of x."""
    return f(complex(x, h)).imag / h


if __name__ == "__main__":
    print("The walk of e^(2i)")
    print(" k     east    north   way left")
    for k, east, north, left in walk(2j, 13):
        print(f"{k:2} {east:8.5f} {north:8.5f}   {left:.6f}")
    print(f"   {math.cos(2):8.5f} {math.sin(2):8.5f}   cos 2 and sin 2")
    print()
    print("Metres for one more degree, at 35 degrees")
    print(" step      ordinary            to the side")
    for power in (0, 2, 4, 6, 8, 10, 12, 14, 16, 20):
        h = 10.0 ** -power
        print(f"1e-{power:02}  {ordinary(throw, 35, h):.15f}"
              f"   {sideways(throw, 35, h):.15f}")
```

```text
The walk of e^(2i)
 k     east    north   way left
 0  1.00000  0.00000   6.389056
 1  1.00000  2.00000   4.389056
 2 -1.00000  2.00000   2.389056
 3 -1.00000  0.66667   1.055723
 4 -0.33333  0.66667   0.389056
 5 -0.33333  0.93333   0.122389
 6 -0.42222  0.93333   0.033501
 7 -0.42222  0.90794   0.008104
 8 -0.41587  0.90794   0.001755
 9 -0.41587  0.90935   0.000344
10 -0.41616  0.90935   0.000061
11 -0.41616  0.90930   0.000010
12 -0.41615  0.90930   0.000002
   -0.41615  0.90930   cos 2 and sin 2

Metres for one more degree, at 35 degrees
 step      ordinary            to the side
1e-00  0.125152839840565   0.125283495059355
1e-02  0.125218161707430   0.125218174772869
1e-04  0.125218168243180   0.125218168240761
1e-06  0.125218170055064   0.125218168240108
1e-08  0.125218058144583   0.125218168240108
1e-10  0.125233157177718   0.125218168240108
1e-12  0.126121335597418   0.125218168240108
1e-14  0.177635683940025   0.125218168240108
1e-16  0.000000000000000   0.125218168240108
1e-20  0.000000000000000   0.125218168240108
```

In the upper table, the way that is left always covers the true distance to the last line. In the lower one, the ordinary step has its best result at about 10⁻⁴, and at 10⁻¹⁶ it says that one more degree brings nothing at all.

**Your turn.** Rebuild the first column of the paper's Table 1, to the last digit. The machine was a VAX, and it kept 56 binary digits. Your computer keeps 53. So work with exact fractions, and write a function that rounds a fraction to 56 binary digits. Round x + h, x − h and each value of F. Then do the same with 53 digits, and compare. Which lines are different? At the end, take the average of both columns for h = 0.01.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.


from fractions import Fraction

TRUE = Fraction("18.600812734259759")


def grain(x, digits):
    """Return x rounded to so many binary digits, as a machine keeps it."""
    unit = Fraction(1)
    while abs(x) >= 2 ** digits * unit:
        unit *= 2
    while abs(x) < 2 ** (digits - 1) * unit:
        unit /= 2
    return round(x / unit) * unit


def power(x, digits):
    """Return x to the power 9/2, the root of x to the 9, rounded."""
    fine = 10 ** 60
    ninth = x ** 9 * fine ** 2
    root = math.isqrt(ninth.numerator // ninth.denominator)
    return grain(Fraction(root, fine), digits)


def equation_1(h, digits):
    """Return the paper's first column for one h."""
    x = Fraction(3, 2)
    above = power(grain(x + h, digits), digits)
    below = power(grain(x - h, digits), digits)
    return (above - below) / (2 * h)


print("   h     56 binary digits        53 binary digits")
for k in (2, 4, 6, 8, 10, 12, 14, 15, 16, 17):
    h = Fraction(1, 10 ** k)
    old, new = (float(equation_1(h, d)) for d in (56, 53))
    print(f"1e-{k:02}  {old:20.15f}  {new:20.15f}")

side = sideways(lambda x: x ** 4.5, 1.5, 0.01)
both = (float(equation_1(Fraction(1, 100), 56)) + side) / 2
print()
print(f"average of both columns for h = 0.01: {both:.12f}")
print(f"it misses the slope by {both - float(TRUE):.2e}")
```

```text
   h     56 binary digits        53 binary digits
1e-02    18.602018344501897    18.602018344501879
1e-04    18.600812854818738    18.600812854816517
1e-06    18.600812734248517    18.600812732749716
1e-08    18.600812723423843    18.600812623503771
1e-10    18.600814222224926    18.600814222224926
1e-12    18.600898599174798    18.602452911409273
1e-14    18.585133432225120    18.562928971732617
1e-15    18.596235662471372    20.428103653102880
1e-16    20.539125955565396     0.000000000000000
1e-17     0.000000000000000     0.000000000000000

average of both columns for h = 0.01: 18.600812736269
it misses the slope by 2.01e-09
```

The left column is the paper's, digit for digit, from the friendly 18.602 down to the strange 20.539 and the 0. So the odd numbers in an old table were no accidents. They are what a machine with 56 binary digits must print. On a machine with 53 digits, other odd numbers appear, and the 0 comes one line earlier. For the step to the side, both machines are good enough.

</details>
