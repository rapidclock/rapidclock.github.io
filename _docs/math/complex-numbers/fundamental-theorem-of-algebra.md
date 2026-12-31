---
title: "The Fundamental Theorem of Algebra"
description: "A drone crashes although both numbers on its safety sheet look good. The graph of its polynomial shows two zeros, and the crash comes from two others that no graph can show. A polynomial of degree n has exactly n zeros in the complex plane, and this lesson shows why: walk once round a circle and count how often the answer walks round zero. With it you find every zero, pair the mirror images, factor any real polynomial completely, count dangerous zeros without solving anything, decide which of three interest rates means something, and build a row of microphones that is deaf in chosen directions."
level: Intermediate
time: 150 min
math: true
prereqs:
  - /math/complex-numbers/powers-and-roots/
  - /math/complex-numbers/rotating-arrows/
  - /math/advanced-algebra/polynomials-in-depth/
next:
  - /math/complex-numbers/functions-of-a-complex-number/
---

## The problem

A small company builds a camera drone that should stand still in the air. A computer on board measures the tilt and corrects it many times a second. Whether the corrections calm the drone or make things worse is decided by a polynomial, as in lesson 7.9. Every part that stores something, a spring, a mass, a motor, a filter, adds one to its degree. For this drone it is

$$P(s) = s^4 + 5s^3 + 2s^2 + 58s + 60$$

Each zero s of P stands for a motion $$e^{st}$$. If s has a negative real part, the motion dies out. If it has a positive real part, the motion grows.

The engineer draws the graph. It crosses the axis at −6 and at −1. "Two zeros, and both are negative," the engineer writes. "Every disturbance dies out. Safe to fly."

On the first flight a light gust touches the drone. It begins to rock, slowly, about once in two seconds. Each time it rocks further. After four seconds it lies in the grass.

{% include figure.html name="fta-drone" caption="Left, the graph of P for real s. It crosses the axis twice, both times at a negative number. Right, what the flight recorder wrote down." %}

The calculation was correct. −6 and −1 are zeros. Nothing was wrong with the list, except that it was not finished.

**How many zeros does a polynomial have, how do you find the ones that no graph shows, and how do you know that your list is complete?**

## Building the idea

### Step 1: Follow the trail

Two zeros are known. So divide them out (lesson 5.9). Together they are the factor $$(s + 1)(s + 6) = s^2 + 7s + 6$$, and the division gives

$$\begin{aligned} &s^4 + 5s^3 + 2s^2 + 58s + 60 \\[4pt] &\quad = (s^2 + 7s + 6)(s^2 - 2s + 10) \end{aligned}$$

A product is zero only when one factor is zero. The second factor has a negative discriminant, $$4 - 40 = -36$$, and in Stage 1 you would have stopped here with "no solution". Now you go on:

$$s = \frac{2 \pm \sqrt{-36}}{2} = 1 \pm 3i$$

There they are. The real part is +1, so this motion grows. It doubles every $$\ln 2 = 0.69$$ seconds. The imaginary part is 3, so it rocks with 3 radians per second, once in 2.1 seconds. That is exactly what the recorder shows.

Now there are four zeros: −6, −1, $$1 + 3i$$ and $$1 - 3i$$. The degree is four. Is that an accident?

It would be easy to think of ways in which it could fail. Perhaps some polynomial has no zero at all, not even a complex one. Then the trail would have no beginning. Or perhaps the complex numbers are not enough for degree 5, just as the real numbers were not enough for degree 2, and somebody must invent a new kind of number again. For about two hundred years nobody could rule that out. Leibniz, one of the inventors of calculus, wrote in 1702 that $$x^4 + a^4$$ cannot be split into real factors. (He was wrong. Lesson 7.6 did it for a = 1.)

### Step 2: A landscape with holes in it

A real function has a graph over a line. For a complex z the value P(z) is a complex number too, and there is no room for a graph. But the **size** $$\lvert P(z) \rvert$$ is an ordinary number. Draw it as a height over the plane, and you get a landscape. It is never below 0, and it touches 0 exactly at the zeros of P.

Far away from the middle the landscape rises on all sides. For large z the first term $$z^n$$ is much bigger than all the others together.

Take $$z^2 + 1$$, and stand at z = 0. The height is 1. If you walk along the real axis, the height is $$x^2 + 1$$, and it goes up in both directions. Somebody who knows only this road will swear that the lowest point is reached. But turn by a right angle and walk along the imaginary axis. With $$z = iy$$ the height is $$\lvert 1 - y^2 \rvert$$, and it goes **down**, to 0 at y = 1 and at y = −1.

{% include figure.html name="fta-valley" caption="The height of the landscape for z² + 1 along two roads through z = 0. On the real road, zero looks like the bottom of a valley. On the imaginary road it is the top of a pass." %}

A place that looks like the bottom from one road is a mountain pass. That suggests a question: is there **always** a road down, as long as the height is not 0? The answer is yes, and it is the proof further below. Before that, here is another way to see the theorem. It also gives you a tool.

### Step 3: Walk round a circle and count

Take a smaller polynomial, so that the pictures stay readable: $$P(z) = z^3 - 2z + 4$$. Its zeros are −2, $$1 + i$$ and $$1 - i$$, but pretend that you do not know them.

Let z walk once round a circle about 0. At every moment look at P(z). It is also a point in the plane, and while z walks round its circle, P(z) runs along a closed loop of its own. Watch only one thing: **how many times does P(z) go round zero?**

- **A tiny circle.** z stays close to 0, so P(z) stays close to P(0) = 4. The loop is a small ring around 4. It goes round zero 0 times.
- **A huge circle.** Now $$z^3$$ is much bigger than the rest. When z turns once, $$z^3$$ turns three times. Think of $$z^3$$ as a person who walks three times round a nail, far away from it. The rest is a short leash, and P(z) is the dog at its end. The dog may run to and fro, but it must go round the nail as often as the person. So the loop goes round zero 3 times.

{% include figure.html name="fta-loops" caption="While z walks once round a circle, P(z) runs along the loop. The cross marks zero. For the radius 0.5 the loop goes round zero 0 times, for 1.7 it goes round 2 times, and for 2.5 it goes round 3 times." %}

Now let the circle grow slowly from tiny to huge. The loop changes its shape without a jump, like a rubber band. How can the number of rounds change from 0 to 3? A rubber band around a nail does not come off by itself. The count can change only at a moment when the band **passes over the nail**. At that moment P(z) = 0 for some z on the circle.

So there must be a zero. This is the whole idea. It used nothing about the number 3 or about these coefficients. A polynomial of degree n goes round zero n times on a huge circle and 0 times on a tiny one (unless P(0) = 0, and then 0 itself is a zero). So:

> **The fundamental theorem of algebra.** Every polynomial of degree 1 or more, with real or complex coefficients, has at least one zero in the complex plane.

The numbers of lesson 7.1 are enough, for ever. Nobody has to invent another kind.

### Step 4: From one zero to n

One zero is the beginning of the trail. If $$z_1$$ is a zero of P, then $$z - z_1$$ is a factor (lesson 5.9; the division works for complex numbers in the same way):

$$P(z) = (z - z_1)\,Q(z)$$

Q has the degree n − 1. If that is still 1 or more, the theorem holds for Q too. So Q has a zero $$z_2$$, and so on. After n steps only a number is left, and that is the leading coefficient c:

$$\boxed{\;P(z) = c\,(z - z_1)(z - z_2)\cdots(z - z_n)\;}$$

**A polynomial of degree n has exactly n zeros,** if each is counted as often as its factor appears. $$(z - 5)^3$$ has the zero 5 three times. There can be no further zero, because for any other z no bracket is 0, and a product without a zero factor is not 0.

That is the end mark on the list. **When you have n zeros, you have them all.**

The factors also explain the rounds of Step 3. When factors are multiplied, their angles are added. So the angle of P(z) is the sum of the angles of the n arrows from the zeros to z. If z walks round a circle and the zero lies **inside**, its arrow makes a full turn. If the zero lies **outside**, the arrow swings to one side and back again, and adds nothing.

{% include figure.html name="fta-factor" caption="An arrow from a zero to the walking point z. If the zero is inside the circle, the arrow has made a full turn after one walk. If it is outside, the arrow only swings to and fro." %}

> **Counting zeros.** The number of rounds that P(z) makes about 0 equals the number of zeros inside the circle. A double zero counts twice. And no zero may lie exactly on the circle, because then the loop runs through 0 and nobody can count its rounds.

Look at the pictures again. The circle with the radius 1.7 encloses $$1 \pm i$$, at the distance 1.41, but not −2. Two rounds. You can count zeros without finding a single one.

### Step 5: The mirror pairs

For a polynomial with **real** coefficients there is a second rule. Lesson 7.2 proved it: if $$a + bi$$ is a zero, then $$a - bi$$ is one too. The zeros lie symmetrically to the real axis. Zeros on the axis are their own mirror images. The others come in pairs.

Multiply the two factors of a pair:

$$\begin{aligned} &(z - a - bi)(z - a + bi) = (z - a)^2 + b^2 \\[4pt] &\quad = z^2 - 2a\,z + (a^2 + b^2) \end{aligned}$$

The i is gone. A pair of complex zeros is a **real** quadratic without real zeros. In the middle stands minus the sum of the pair, and at the end the square of its size.

So each real polynomial can be written in two ways:

- with complex numbers, as a product of n factors of degree 1,
- with real numbers only, as a product of factors of degree 1 and of quadratics that have no real zero.

This is what lesson 5.9 promised. The drone in both forms:

$$\begin{aligned} P(s) &= (s + 1)(s + 6)(s - 1 - 3i)(s - 1 + 3i) \\[4pt] &= (s + 1)(s + 6)(s^2 - 2s + 10) \end{aligned}$$

{% include figure.html name="fta-pairs" caption="The four zeros of the drone in the plane. The graph of the polynomial shows only the horizontal axis. Two of the zeros do not lie there, and they are on the dangerous side." %}

One more fact falls out. Pairs always make an even number. So a real polynomial of **odd** degree has at least one real zero, and a real polynomial of degree 4 has 4, 2 or 0 real zeros, never 3. This counts each zero as often as its factor appears. The graph of $$(x - 1)^2(x - 2)(x - 3)$$ meets the axis in three places, but at x = 1 it only touches it, and that place counts twice.

### Step 6: How to factor completely

A routine for real polynomials with pencil and paper:

1. **Take out what you see.** A common factor z, a number, a grouping, a special form such as $$z^4 + 5z^2 + 4$$, which is a quadratic in $$z^2$$.
2. **Look for real zeros.** Try the whole-number candidates of lesson 5.9, or look at the graph. Divide each one out.
3. **Use a complex zero twice.** If you know $$a + bi$$ from anywhere, from a measurement, a calculator or a friend, divide by the real quadratic $$z^2 - 2az + a^2 + b^2$$ at once.
4. **Finish with the formula.** As soon as a quadratic is left, solve it.
5. **Check the list.** Count the zeros: n. Their sum is minus the second coefficient, and their product is $$(-1)^n$$ times the last one (lesson 5.9, for the leading coefficient 1).

For the drone: $$-6 - 1 + (1 + 3i) + (1 - 3i) = -5$$, and the second coefficient is 5. The product is $$6 \cdot (1^2 + 3^2) = 60$$. Both fit.

The check with the sum would have saved the drone. With only −6 and −1 on the list, the sum is −7 and not −5. **Something with the sum +2 was missing**, and a sum of +2 cannot come from zeros on the safe side alone.

### Step 7: When no candidate works

The theorem says that the zeros exist. It does not say how to get them. For degree 2 there is a formula, and there are long ones for degree 3 and 4. For degree 5 and higher there can be no general formula made of roots. Niels Henrik Abel proved that in 1824. So computers do something else: they guess all n zeros at once and improve the guesses.

The idea comes straight from Step 4. Suppose the leading coefficient is 1 and you have guesses for all zeros. If all guesses except one were exact, then

$$P(z_1) = (z_1 - r_1)(z_1 - z_2)\cdots(z_1 - z_n)$$

where $$r_1$$ is the true zero. Everything in this line is known except $$r_1$$. Solve for it:

$$r_1 = z_1 - \frac{P(z_1)}{(z_1 - z_2)\cdots(z_1 - z_n)}$$

The other guesses are not exact, so this does not give the true zero. But it gives a better guess. Do it for every zero, and repeat. For $$z^2 - 5z + 6$$ with the poor guesses 1 and 4:

| Round | first | second |
| --- | --- | --- |
| start | 1 | 4 |
| 1 | $$1 - \tfrac{2}{-3} = 1.6667$$ | $$4 - \tfrac{2}{3} = 3.3333$$ |
| 2 | 1.9333 | 3.0667 |
| 3 | 1.9961 | 3.0039 |
| 4 | 1.99998 | 3.00002 |

Near the end the number of correct digits doubles in every round, as long as all zeros are different. (At a double zero the guesses creep, and the last digits stay uncertain.) Start with complex guesses, and the complex zeros come out in the same way. The program at the end of the page does it. Karl Weierstrass used this idea in 1891 to **prove** the theorem.

## Where the formula comes from

**There is always a road down.** This is the second way to see the theorem, and it is a proof with only one gap. Jean-Robert Argand published the idea in 1814. Go back to the landscape $$\lvert P(z) \rvert$$ of Step 2.

*First.* The landscape has a lowest point. Far away it is high, so the lowest point lies somewhere in a big disc. (That a landscape without jumps really reaches its lowest height in a disc is the gap. Stage 8 closes it.) Call the lowest point $$z_0$$ and the value there $$w = P(z_0)$$.

*Second.* Suppose that w is not 0. Take a small step h away from $$z_0$$. Multiply out $$P(z_0 + h)$$ and sort by powers of h. Some of the first powers may be missing. Let k be the first one that is there:

$$P(z_0 + h) = w + c\,h^k + \text{(higher powers of } h)$$

with some c that is not 0. If h is small enough, the higher powers are as good as nothing compared with $$c\,h^k$$.

*Third.* We want the step to make the value smaller. So $$c\,h^k$$ should point **against** w, for example $$c\,h^k = -\tfrac{1}{100}w$$ or an even smaller part. Can h be chosen like that? We need

$$h^k = -\frac{w}{100\,c}$$

That is the equation of lesson 7.6. It asks for a k-th root of a complex number, and **every complex number has k-th roots.** So there is such a step, and it goes down:

$$\lvert P(z_0 + h) \rvert \approx \left\lvert w - \tfrac{1}{100}w \right\rvert = 0.99\,\lvert w \rvert$$

But $$z_0$$ was the lowest point. That is a contradiction. So w was 0 after all, and $$z_0$$ is a zero.

Look at what happens with $$x^2 + 1$$ at 0. Here w = 1, c = 1 and k = 2. The step must satisfy $$h^2 = -\tfrac{1}{100}$$. No real h does that, and so the real world is stuck at the height 1. In the plane, h = 0.1i does it. The new height is 0.99. **All that the real numbers lacked was the square root of a negative number. With it, all polynomials are cured at once.** That is the surprising part. One number, i, was added for one equation, and it was enough for every equation of every degree.

**Why the leash holds.** In Step 3 the first term $$z^n$$ was the walker, the rest was the leash, and P(z) was the dog. For $$P(z) = z^n + a_{n-1}z^{n-1} + \dots + a_0$$ let M be the largest size among the coefficients of the rest. Problem 12 of lesson 7.3 showed: if $$\lvert z \rvert \geq 1 + M$$, then the rest is smaller than $$\lvert z^n \rvert$$. The leash is shorter than the distance of the walker from the nail. So the dog goes round the nail exactly as often as the walker, n times. It also follows that no zero lies further out than $$1 + M$$.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Tiny circle: 0 rounds. Huge circle: n rounds, because $$z^n$$ leads and the rest is on a leash. The number of rounds can change only when the loop runs over 0. So there is a zero. Divide it out and start again: n zeros. If the coefficients are real, turn the page upside down: the mirror image must fit too, so the zeros pair up.
</div>

## Worked by hand

### Example 1: The swing that the recording does not show

The seat of a lorry driver rests on its own spring and damper, and the lorry rests on others. Two masses and two springs give a polynomial of degree 4. The maker of the seat has worked it out:

$$P(s) = s^4 + 6s^3 + 58s^2 + 120s + 400$$

A test driver drives over a plank. The recording shows a swing with 3 radians per second that dies out like $$e^{-t}$$.

**Asked.** Is that all? How else can the seat swing, and is any of it dangerous?

**Plan.** The recording gives one zero, $$-1 + 3i$$. The coefficients are real, so $$-1 - 3i$$ is a zero as well. Divide by the quadratic of the pair, and solve what is left.

**Work.** The pair has the sum −2 and the product $$1 + 9 = 10$$, so its quadratic is $$Q = s^2 + 2s + 10$$. Divide by taking away multiples of Q, and look at what is left each time:

$$\begin{aligned} P - s^2 Q &= 4s^3 + 48s^2 + 120s + 400 \\[4pt] P - s^2 Q - 4s\,Q &= 40s^2 + 80s + 400 \\[4pt] P - s^2 Q - 4s\,Q - 40\,Q &= 0 \end{aligned}$$

The remainder is 0. That is a first check: the recording and the maker's polynomial belong together. The other factor is $$s^2 + 4s + 40$$:

$$P(s) = (s^2 + 2s + 10)(s^2 + 4s + 40)$$

and the second factor gives

$$s = -2 \pm \sqrt{4 - 40} = -2 \pm 6i$$

The seat has a second swing, twice as fast, with 6 radians per second. It dies out like $$e^{-2t}$$. After one second it has shrunk to 14%, while the slow one is still at 37%. So in the recording the slow swing covers it up.

**Close.** Four zeros for degree 4. The list is complete, and there cannot be a third swing. All real parts are negative, so nothing grows. The sum is $$2 \cdot (-1) + 2 \cdot (-2) = -6$$, and the second coefficient is 6. The product is $$10 \cdot 40 = 400$$.

Notice how the theorem works in practice. A recording can only show what happened to be shaken. The polynomial says how many swings there are, and so it says when you may stop looking.

### Example 2: A row of microphones that will not listen

In a meeting room a fan hums, and it stands to one side of the table. The microphone on the table should hear the speakers in front and ignore the fan. One microphone cannot do that. A row of them can.

Put microphones in a line, 17 centimetres apart. For a tone of 1,000 swings per second that is half a wavelength. Sound from straight ahead reaches all of them at once. Sound from the direction θ to the side reaches each one a little earlier than the one before, and its arrow is ahead by the angle $$\delta = 180° \cdot \sin\theta$$. Write $$z = e^{i\delta}$$. Then the arrows of the microphones are 1, z, $$z^2$$ and so on. Multiply each by a number, a delay and a strength as in lesson 7.9, and add:

$$P(z) = w_0 + w_1 z + w_2 z^2 + \dots$$

**The row of microphones is a polynomial.** A direction from which nothing is heard is a zero on the unit circle.

**Asked.** Which numbers make the row deaf for the fan at θ = 30°, and does it still hear the front?

**Plan.** Find the z of the fan. Build the polynomial with exactly that zero. Put in z = 1 for the front.

**Work.** $$\delta = 180° \cdot \sin 30° = 90°$$, so the fan is z = i. The simplest polynomial with this zero is

$$P(z) = z - i$$

Its degree is 1, so two microphones are enough. The numbers are −i for the first and 1 for the second. The −i is a delay by a quarter of a turn. In words: hold the first microphone back until the hum of the fan arrives there half a turn behind the second, and add. The hum cancels itself. This holds for the one tone for which the numbers were made. For another tone the angle δ is different, and it needs numbers of its own (lesson 7.9: one number for each rate).

From the front, z = 1, and $$\lvert 1 - i \rvert = 1.41$$. The speakers are heard, and even louder than with one microphone.

**Your move.** Now somebody hangs a projector on the other side, at θ = −41.8°, where $$\sin\theta = -\tfrac23$$. The row should ignore the fan **and** the projector. How many microphones do you need, and which numbers? What is left of the front? Then the chairwoman asks: "Can you make the same three microphones deaf in a third direction?" Can you? Work it out. Then open.

<details class="check" markdown="1">
<summary>The rest of the example</summary>

The projector has $$\delta = 180° \cdot \left(-\tfrac23\right) = -120°$$, so it is $$z = e^{-i\,120°} = -0.5 - 0.866i$$. Two zeros need degree 2, and that is three microphones:

$$\begin{aligned} P(z) &= (z - i)(z - e^{-i\,120°}) \\[4pt] &= z^2 - \left(i + e^{-i\,120°}\right)z + i\,e^{-i\,120°} \end{aligned}$$

The sum in the bracket is $$-0.5 + 0.134i$$, and the product at the end is $$0.866 - 0.5i$$. So

$$\begin{aligned} &w_0 = 0.866 - 0.5i, \\[4pt] &w_1 = 0.5 - 0.134i, \\[4pt] &w_2 = 1 \end{aligned}$$

From the front: $$\lvert P(1) \rvert = \lvert 1 - i \rvert \cdot \lvert 1 - e^{-i\,120°} \rvert = 1.414 \cdot 1.732 = 2.45$$.

{% include figure.html name="fta-mics" caption="Left, the unit circle. Each direction is a point on it, and the two crosses are the directions that are switched off. Right, how strongly the row hears each direction, compared with the front." %}

The third direction is impossible. Three microphones make a polynomial of degree 2, and it has two zeros, not three. The only way to be deaf in three directions is to have all numbers equal to 0, and then the row hears nothing at all. The chairwoman needs a fourth microphone. **No clever engineer can get around that. It is a theorem.**

**Close.** Test the numbers with the fan, z = i. Then $$z^2 = -1$$ and $$w_1 z = (0.5 - 0.134i)\,i = 0.134 + 0.5i$$. The sum is $$0.866 - 0.5i + 0.134 + 0.5i - 1 = 0$$.

And if the electronics are cheap and allow only real numbers, no delays? Then the zeros must come in mirror pairs. A row that is deaf at 30° is also deaf at −30°: $$(z - i)(z + i) = z^2 + 1$$, with the numbers 1, 0, 1.

</details>

### Example 3: Off the usual path. The gravel pit with three interest rates

A company may open a gravel pit. It must pay 100 thousand euros now. After one year it earns 220. Then the pit is closed, and cleaning up costs 61 after two years and 66 after three.

The money can be borrowed at 5% a year. Should the company do it? The usual rule says: find the interest rate at which the project is worth exactly nothing. This is called the internal rate of return. If it is higher than 5%, go ahead. Work it before you open the rest.

<details class="check" markdown="1">
<summary>The rest of the example</summary>

**Asked.** The rate at which the project is worth nothing, and whether the project pays at 5%.

**Plan.** At the yearly factor q, a payment after k years is worth the payment divided by $$q^k$$ today. Set the sum to zero and multiply by $$q^3$$:

$$-100q^3 + 220q^2 - 61q - 66 = 0$$

**The wrong turn.** The spreadsheet has a button for this. It answers: 10%. "10% is more than 5%. We borrow the money and open the pit."

**How to notice.** Two things. The equation has degree 3, so it has **three** solutions, and the button showed one. And the rule can be tested. What is the pit worth at 5%?

$$\begin{aligned} &-100 + \frac{220}{1.05} - \frac{61}{1.05^2} - \frac{66}{1.05^3} \\[4pt] &\quad = -100 + 209.52 - 55.33 - 57.01 \\[4pt] &\quad = -2.82 \end{aligned}$$

A loss of 2,820 euros. The rule has failed.

**The way out.** Get the whole list. q = 1.1 is a zero, as the spreadsheet says. Divide by $$-100$$ first and then by $$q - 1.1$$:

$$\begin{aligned} &q^3 - 2.2q^2 + 0.61q + 0.66 \\[4pt] &\quad = (q - 1.1)(q^2 - 1.1q - 0.6) \end{aligned}$$

The quadratic gives

$$q = \frac{1.1 \pm \sqrt{1.21 + 2.4}}{2} = \frac{1.1 \pm 1.9}{2}$$

so 1.5 and −0.4. The three zeros are 1.1, 1.5 and −0.4. The last one would be an interest rate of −140%. It is a correct solution of the equation and means nothing for the company. But **10% and 50%** both make the project worth nothing.

{% include figure.html name="fta-pit" caption="The value of the pit today, depending on the interest rate. It is a gain only between 10% and 50%." %}

Between the two zeros the value is positive, for example +2.78 at 20%. Below 10% it is negative. So at 5% the company should leave the gravel in the ground.

**Close.** Is that strange? A project that pays only when interest is **high**? Look at the money. The company pays 100 and gets back 220 after a year, but 127 of it must be handed back later. The pit is partly an investment and partly a loan. A loan that you must repay later is worth more when the money can earn a lot in the meantime.

The theorem tells you how many zeros there are. It does not tell you which of them mean something in your problem. That is your job. **First get the complete list. Then judge every entry.** And if a tool returns one answer to a question of degree 3, ask where the other two are.

</details>

## What people get wrong

1. **Stopping when the graph has no more crossings.** The graph shows the real zeros only. *How to notice:* count. If the list is shorter than the degree, it is not finished. The sum of the zeros tells you what is missing.

2. **Using the mirror rule for complex coefficients.** $$z - i$$ has the zero i and not −i. *How to notice:* look at the coefficients first. A single i among them, and the rule is off.

3. **Pairing the wrong partners.** The partner of $$a + bi$$ is $$a - bi$$, the mirror image in the **real** axis. *How to notice:* multiply the two factors. If an i is left over, they were no pair.

4. **Counting a double zero once.** $$(z - 2)^2(z + 1)$$ has three zeros: 2, 2 and −1. *How to notice:* the sum of the zeros does not fit until the 2 is counted twice.

5. **Expecting a formula.** "Every polynomial has n zeros" does not mean that you can write them down with roots. *How to notice:* if the degree is 5 or more and no candidate fits, stop searching for a trick and let a computer approach the zeros. Then check its list with the sum and the product.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find all zeros, and write each polynomial as a product of real factors that cannot be split any further.

- (a) $$z^2 + 4z + 13$$
- (b) $$z^3 + z^2 + 4z + 4$$
- (c) $$z^4 - 81$$
- (d) $$z^4 + 5z^2 + 4$$
- (e) $$z^3 - 3z^2 + 3z - 1$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$z = -2 \pm \sqrt{4 - 13} = -2 \pm 3i$$. The quadratic has no real zero, so it stays as it is.

(b) Group: $$z^2(z + 1) + 4(z + 1) = (z + 1)(z^2 + 4)$$. The zeros are −1 and ±2i.

(c) A difference of squares, twice: $$(z^2 - 9)(z^2 + 9) = (z - 3)(z + 3)(z^2 + 9)$$. The zeros are ±3 and ±3i.

(d) A quadratic in $$z^2$$: $$(z^2 + 1)(z^2 + 4)$$. The zeros are ±i and ±2i. No real zero at all.

(e) The coefficients 1, −3, 3, −1 belong to $$(z - 1)^3$$ (lesson 5.8). The zero 1 counts three times.

**Check.** Count: 2, 3, 4, 4 and 3 zeros for the degrees 2, 3, 4, 4 and 3. For (b) the sum is $$-1 + 2i - 2i = -1$$, and the second coefficient is 1.

**Answer:** (a) $$-2 \pm 3i$$, does not split. (b) −1 and $$\pm 2i$$, $$(z + 1)(z^2 + 4)$$. (c) $$\pm 3$$ and $$\pm 3i$$, $$(z - 3)(z + 3)(z^2 + 9)$$. (d) $$\pm i$$ and $$\pm 2i$$, $$(z^2 + 1)(z^2 + 4)$$. (e) 1, three times, $$(z - 1)^3$$.

</details>

**2.** Answer without calculating a zero.

- (a) A real polynomial has degree 7. How many real zeros can it have, counted with multiplicity?
- (b) A real polynomial has the zeros 3, 2 − i and 4i. What is the smallest possible degree?
- (c) A polynomial of degree 4 takes the value 7 at five different places. What does that say?
- (d) A curve $$y = p(x)$$ of degree 3 and a straight line are drawn on one sheet. In how many points can they meet, if they are not the same?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The other zeros come in pairs, so an even number is missing from 7: 1, 3, 5 or 7.

(b) The mirror images 2 + i and −4i are zeros too. That makes 3, 2 ± i and ±4i, five zeros. The smallest degree is 5.

(c) It cannot happen. $$p(z) - 7$$ would have degree 4 and five zeros. A polynomial that takes one value five times has degree 5 or more, or it is constant.

(d) They meet where p(x) minus the line is 0. That is a polynomial of degree 3, so there are at most 3 points. Its real zeros number 1 or 3, with multiplicity, so there is always at least one meeting point.

**Check.** For (a) an example with one real zero is $$x^7 - 1$$: its other six zeros lie on the unit circle (lesson 7.6).

**Answer:** (a) 1, 3, 5 or 7. (b) 5. (c) It is impossible for degree 4. (d) In 1, 2 or 3 points.

</details>

**3.** A calculator shows that $$2 + 2i$$ is a zero of $$z^4 - 4z^3 + 9z^2 - 4z + 8$$. Find the other three, without the calculator.

<details class="check" markdown="1">
<summary>Solution</summary>

The coefficients are real, so $$2 - 2i$$ is a zero. The pair has the sum 4 and the product $$4 + 4 = 8$$, so its quadratic is $$z^2 - 4z + 8$$.

Divide. The first term is $$z^2$$:

$$\begin{aligned} &z^4 - 4z^3 + 9z^2 - 4z + 8 \\[4pt] &\quad {} - z^2\,(z^2 - 4z + 8) \\[4pt] &\quad = z^2 - 4z + 8 \end{aligned}$$

What is left is the quadratic itself, so the second term is 1:

$$z^4 - 4z^3 + 9z^2 - 4z + 8 = (z^2 - 4z + 8)(z^2 + 1)$$

The last two zeros are i and −i.

**Check.** The sum is $$4 + 0 = 4$$ and the product is $$8 \cdot 1 = 8$$. Both fit.

**Answer:** $$2 - 2i$$, i and −i.

</details>

**4.** Build the polynomial of the smallest degree, with the leading coefficient 1.

- (a) Real coefficients, zeros −3 and 1 − 2i.
- (b) The same two zeros, but complex coefficients are allowed.
- (c) A machine should swing with 5 radians per second and die out like $$e^{-2t}$$. It should also have one creeping motion $$e^{-t/2}$$. Which polynomial must it have?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The zero 1 + 2i must come along. The pair gives $$z^2 - 2z + 5$$.

$$(z + 3)(z^2 - 2z + 5) = z^3 + z^2 - z + 15$$

(b) Now two factors are enough:

$$(z + 3)(z - 1 + 2i) = z^2 + (2 + 2i)z - 3 + 6i$$

(c) The zeros are $$-2 \pm 5i$$ and −0.5. The pair has the sum −4 and the product $$4 + 25 = 29$$.

$$(s^2 + 4s + 29)(s + 0.5) = s^3 + 4.5s^2 + 31s + 14.5$$

**Check.** (a) at z = −3: $$-27 + 9 + 3 + 15 = 0$$. (b) at z = −3: $$9 - 6 - 6i - 3 + 6i = 0$$. (c) at s = −0.5: $$-0.125 + 1.125 - 15.5 + 14.5 = 0$$.

**Answer:** (a) $$z^3 + z^2 - z + 15$$. (b) $$z^2 + (2 + 2i)z - 3 + 6i$$. (c) $$s^3 + 4.5s^2 + 31s + 14.5$$.

</details>

**5.** A printer has run out of ink. Of the zeros of $$z^4 - 0.5z^3 - z^2 + 4.25z - 7.5$$ you can read 1.5, 0.5 + 1.5i and 0.5 − 1.5i. The fourth is a smear.

- (a) Find the fourth zero from the sum. Test it with the product.
- (b) Another sheet says that a real polynomial of degree 4 has the zeros 1.2, −0.7, 0.4 + 1.1i and 0.4 + 1.0i. What is wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The sum of all four is 0.5, minus the second coefficient. The three known ones add up to $$1.5 + 0.5 + 0.5 = 2.5$$. So the fourth is $$0.5 - 2.5 = -2$$.

The product must be the last coefficient, −7.5, because the degree is even. The pair gives $$0.5^2 + 1.5^2 = 2.5$$, and $$1.5 \cdot 2.5 \cdot (-2) = -7.5$$. It fits.

(b) The two complex zeros are not mirror images of each other. For a real polynomial they would have to be. Perhaps the last one should read 0.4 − 1.1i. As it stands, the list has a mistake.

**Check.** Insert −2 for (a): $$16 + 4 - 4 - 8.5 - 7.5 = 0$$.

**Answer:** (a) −2. (b) The complex zeros of a real polynomial must be mirror images, and these two are not.

</details>

### In the wild

**6.** The autopilot of a ship compares the heading with the course and turns the rudder. How hard it turns is a number K that the captain can set. The motion of the ship follows from

$$s^3 + 6s^2 + 5s + K = 0$$

with the time in minutes.

- (a) What are the zeros for K = 0? What does each one mean?
- (b) If K is too large, the ship begins to swing about its course. At the limit it swings for ever. Then s = iω is a zero. Find ω and K for that.
- (c) Where is the third zero then? How long does one swing take?
- (d) The captain accepts a swing if it dies out like $$e^{-0.25t}$$. Which K does that?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$s\,(s^2 + 6s + 5) = s\,(s + 1)(s + 5)$$, so 0, −1 and −5. The zero 0 stands for $$e^{0} = 1$$, something that never changes. Without steering, the ship keeps a wrong heading for ever. The zeros −1 and −5 stand for $$e^{-t}$$ and $$e^{-5t}$$, two motions that die out. The slow one has shrunk to 37% after one minute, the quick one after 12 seconds. They are what is left of an earlier turn.

(b) Insert s = iω: $$-i\omega^3 - 6\omega^2 + 5i\omega + K = 0$$. Real part and imaginary part must both be 0:

$$K = 6\omega^2 \quad\text{and}\quad \omega\,(5 - \omega^2) = 0$$

So $$\omega = \sqrt5 = 2.236$$ and K = 30.

(c) With $$\pm i\sqrt5$$ comes the factor $$s^2 + 5$$, and $$s^3 + 6s^2 + 5s + 30 = (s^2 + 5)(s + 6)$$. The third zero is −6. One swing takes $$\tfrac{2\pi}{2.236} = 2.81$$ minutes.

(d) The pair is $$-0.25 \pm bi$$, with the sum −0.5. All three zeros together have the sum −6. So the third zero is −5.5. It must satisfy the equation:

$$\begin{aligned} K &= -(-5.5)^3 - 6 \cdot 5.5^2 + 5 \cdot 5.5 \\[4pt] &= 166.375 - 181.5 + 27.5 \\[4pt] &= 12.375 \end{aligned}$$

**Check.** The product of the zeros is −K. For the pair it is $$\tfrac{12.375}{5.5} = 2.25$$. And the sum of the products of pairs must be 5: $$2.25 + (-5.5)(-0.5) = 2.25 + 2.75 = 5$$.

**Answer:** (a) 0, −1 and −5. The first is an error that stays. (b) $$\omega = 2.236$$ per minute and K = 30. (c) −6, and 2.81 minutes. (d) K = 12.375.

</details>

**7.** Why does an economy go up and down? Paul Samuelson described a very simple model in 1939. Let $$d_t$$ be the difference between the income of a country in year t and its normal value. People spend a share c of last year's income. Companies invest v times as much as the spending has just grown. Together:

$$d_t = c\,d_{t-1} + v\,(c\,d_{t-1} - c\,d_{t-2})$$

- (a) Try $$d_t = z^t$$. Which quadratic must z satisfy?
- (b) Take c = 0.5 and v = 1.5. Find both zeros, their size and their angle. How long is a cycle, and how much of it is left after one cycle?
- (c) For which v do the cycles neither die out nor grow? How long is one then?
- (d) What happens for v = 0.1?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Insert and divide by $$z^{t-2}$$:

$$z^2 - c\,(1 + v)\,z + c\,v = 0$$

(b) $$z^2 - 1.25z + 0.75 = 0$$ has the discriminant $$1.5625 - 3 = -1.4375$$. So $$z = 0.625 \pm 0.599i$$.

The product of the pair is 0.75, so the size is $$\sqrt{0.75} = 0.866$$. The angle is $$\arccos\tfrac{0.625}{0.866} = 43.8°$$. In each year the arrow turns by 43.8° and shrinks to 86.6%. A cycle takes $$\tfrac{360}{43.8} = 8.2$$ years. After one cycle, $$0.866^{8.2} = 0.31$$ is left.

(c) The size must be 1, so the product $$c\,v = 0.5v$$ must be 1. That is v = 2. Then $$z^2 - 1.5z + 1 = 0$$, the real part is 0.75, and the angle is $$\arccos 0.75 = 41.4°$$. A cycle takes 8.7 years.

(d) $$z^2 - 0.55z + 0.05 = 0$$ has the discriminant $$0.3025 - 0.2 = 0.1025$$, which is positive. The zeros are 0.435 and 0.115. There are no cycles. Each disturbance just fades away.

**Check.** Run (b) by hand from $$d_0 = 1$$ and $$d_1 = 1$$: the next values are 0.5, −0.125, −0.531, −0.570, −0.314, 0.035, 0.279. Down, and up again after about eight years.

**Answer:** (a) $$z^2 - c(1 + v)z + cv = 0$$. (b) $$0.625 \pm 0.599i$$, size 0.866, angle 43.8°, a cycle of 8.2 years, 31% left. (c) v = 2, with 8.7 years. (d) No cycles, the disturbance fades.

</details>

**8.** A computer game draws a ring, thick like a lifebelt. For every pixel the program follows a ray and asks where it hits the ring. In the middle plane of the ring, a ray at the distance y from the centre hits the surface at the places x with

$$(x^2 + y^2 - 6.25)(x^2 + y^2 - 2.25) = 0$$

- (a) Explain the two brackets. What are the two radii of the ring?
- (b) Find all four zeros for y = 1, y = 2 and y = 3. How often does the ray meet the surface?
- (c) For which y does the ray just touch the hole? What do the zeros do at this moment?
- (d) The programmer looks for real zeros only. Is that a mistake here?

{% include figure.html name="fta-ring" caption="The ring from above, cut in its middle plane, with the three rays of part (b)." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$x^2 + y^2 = 6.25$$ is the outer circle with the radius 2.5, and $$x^2 + y^2 = 2.25$$ is the edge of the hole with the radius 1.5.

(b) The zeros are $$x = \pm\sqrt{6.25 - y^2}$$ and $$x = \pm\sqrt{2.25 - y^2}$$.

| y | outer circle | hole | hits |
| --- | --- | --- | --- |
| 1 | ±2.291 | ±1.118 | 4 |
| 2 | ±1.5 | ±1.323i | 2 |
| 3 | ±1.658i | ±2.598i | 0 |

(c) For y = 1.5 the two zeros of the hole are both 0. A real pair runs together, becomes a double zero, and leaves as a mirror pair on the imaginary axis. Zeros of a real polynomial can leave the real axis only in this way, two at a time.

(d) No. Here x is a place in space, and only a real place can be hit. The complex zeros are correct, and they mean "missed". But the programmer should know that they exist. A program that expects four hits for every ray will crash.

**Check.** Four zeros for each y, as the degree demands. For y = 1 the ray enters the ring at −2.291, leaves it at −1.118, enters again at 1.118 and leaves at 2.291.

**Answer:** (a) The outer radius 2.5 and the radius 1.5 of the hole. (b) 4, 2 and 0 hits. (c) At y = 1.5, where two zeros meet at 0 and leave the real axis. (d) No, but the program must be able to deal with fewer than four.

</details>

**9.** A digital filter computes each output from earlier outputs. It is safe if all zeros of a certain polynomial D lie **inside** the unit circle. Then every echo in it dies out. Nobody knows the zeros, but D can be measured on the circle. For $$z = e^{i\alpha}$$ the first filter gives

| α | 0° | 30° | 60° | 90° | 120° | 150° | 180° |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D | 3.5 | 2.05 + 2.18i | 1.73i | 0.5i | 0.5 + 0.87i | −0.55 + 1.32i | −1.5 |

- (a) Work out the direction of D for each α. By how much does it turn in all from 0° to 180°?
- (b) D is real of degree 3, so the way back from 180° to 360° is the mirror image. How many zeros lie inside the circle? Is the filter safe?
- (c) A second filter, also of degree 3, has the directions 0°, 79°, 150°, 18°, 75°, 128°, 180° at the same seven places. The jump from 150° to 18° can be a turn back by 132° or a turn forward by 228°. Further measurements show −170° at 70°, −86° at 73° and −35° at 75°. How many zeros lie inside?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The directions are 0°, 46.8°, 90°, 90°, 60°, 112.6° and 180°. The direction goes up, a little back, and up again. In all it turns by 180°. This trusts that no round hides between two neighbouring places. Here no step is larger than 70°, so that is reasonable. In (c) it is not.

(b) The other half adds 180° too. In all 360°, one round. So **one** zero lies inside, and the other two lie outside. Their echoes grow. The filter is not safe.

(c) At 70° the direction is −170°, which is the same as 190°. At 73° it is −86°, the same as 274°, and at 75° it is −35°, the same as 325°. So on the way from 150° the direction goes forward: 150°, 190°, 274°, 325°, and then 18°, which is 378°. No step is larger than 90° now. That is the reason for measuring more closely: a small step can be read in one way only. After that come 435°, 488° and 540°. Half the circle gives 540°, the whole circle 1080°. That is three rounds: all three zeros lie inside, and the filter is safe.

{% include figure.html name="fta-filter" caption="The second filter: the path of D from 0° to 180°, with a dot every 30°. Near 70° the path runs past zero at a very small distance, and there the direction turns fast. The seven dots alone do not show on which side it passes." %}

**Check.** The two filters are $$z^3 + 0.5z^2 + 1.5z + 0.5$$ and $$z^3 - z^2 + 1.2z - 0.4$$. The sizes of their zeros are 0.35, 1.20, 1.20 and 0.42, 0.98, 0.98. The second one is only just safe. That is why D came so close to 0 near 70° and turned so fast there.

**Answer:** (a) 0°, 46.8°, 90°, 90°, 60°, 112.6°, 180°, in all 180°. (b) One zero inside, so not safe. (c) Three zeros inside, safe.

</details>

**10.** Find the mistake. A student wants to split $$x^6 + 1$$ into real quadratics:

"The zeros are the six points on the unit circle at 30°, 90°, 150°, 210°, 270° and 330°. They come in mirror pairs. 30° and 150° are a pair, 90° and 270° are a pair, and 210° and 330° are a pair. The first pair gives $$x^2 - ix - 1$$, the second $$x^2 + 1$$, the third $$x^2 + ix - 1$$. I have multiplied them, and the product is $$x^6 + 1$$. So it is correct."

- (a) Is the product really $$x^6 + 1$$?
- (b) What is wrong then?
- (c) Do it right.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Yes. $$(x^2 - 1 - ix)(x^2 - 1 + ix) = (x^2 - 1)^2 + x^2 = x^4 - x^2 + 1$$, and $$(x^4 - x^2 + 1)(x^2 + 1) = x^6 + 1$$.

(b) The task was to find **real** quadratics, and two of these three contain an i. The points at 30° and 150° are mirror images in the vertical axis. The rule of Step 5 speaks of the horizontal one. Any two of the six factors may be multiplied, and the product of all is always $$x^6 + 1$$. So the test in (a) cannot show the mistake.

(c) The mirror image of 30° is −30°, which is 330°. The mirror image of 150° is 210°. A pair at ±α on the unit circle gives $$x^2 - 2\cos\alpha\,x + 1$$:

$$x^6 + 1 = (x^2 - \sqrt3\,x + 1)(x^2 + 1)(x^2 + \sqrt3\,x + 1)$$

**Check.** $$(x^2 + 1 - \sqrt3x)(x^2 + 1 + \sqrt3x) = (x^2 + 1)^2 - 3x^2 = x^4 - x^2 + 1$$, the same as in (a). For x = 1: $$(2 - 1.732)(2)(2 + 1.732) = 2$$.

**Answer:** (a) Yes. (b) The pairs are mirrored in the wrong axis, so the factors are not real. (c) $$(x^2 - \sqrt3x + 1)(x^2 + 1)(x^2 + \sqrt3x + 1)$$.

</details>

### Stretch

**11.** A safety rule that needs no zeros. Let $$P(z) = a_0 + a_1z + \dots + a_nz^n$$ have positive coefficients that become smaller and smaller: $$a_0 > a_1 > \dots > a_n > 0$$.

- (a) Multiply out $$(1 - z)\,P(z)$$ and sort by powers.
- (b) Show that P has no zero with $$\lvert z \rvert \leq 1$$.
- (c) A hall sends back echoes of a clap with the strengths 1, 0.7, 0.5, 0.3 and 0.2, one each tenth of a second. To remove the hall from a recording, a program divides by $$P(z) = 1 + 0.7z + 0.5z^2 + 0.3z^3 + 0.2z^4$$. This works without blowing up if no zero has a size of 1 or less. Is it safe?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) In the product, $$z^k$$ comes once from $$a_k$$ and once, with a minus, from $$a_{k-1}$$:

$$\begin{aligned} &(1 - z)\,P(z) \\[4pt] &\quad = a_0 - \big((a_0 - a_1)z + (a_1 - a_2)z^2 + \dots \\[4pt] &\quad {} + (a_{n-1} - a_n)z^n + a_nz^{n+1}\big) \end{aligned}$$

(b) All numbers in the big bracket are positive, and their sum is $$a_0$$: every other term cancels. If $$\lvert z \rvert \leq 1$$, no power of z is larger than 1. By the triangle inequality the bracket has at most the size $$a_0$$.

The left side can be 0 only if the bracket is exactly $$a_0$$. For that, every power of z would have to be 1, in particular z itself. So only z = 1 is left. But $$P(1)$$ is a sum of positive numbers and not 0. The zero at z = 1 comes from the factor 1 − z that we added. So P has no zero with $$\lvert z \rvert \leq 1$$.

(c) $$1 > 0.7 > 0.5 > 0.3 > 0.2 > 0$$. The rule applies, and the program is safe. Nobody had to compute a zero.

**Check.** The product of the four zeros of (c) is $$\tfrac{1}{0.2} = 5$$. So their sizes are 1.5 on average (the fourth root of 5), which fits "all larger than 1".

**Answer:** (a) $$a_0 - \left((a_0 - a_1)z + \dots + a_nz^{n+1}\right)$$. (b) The bracket reaches the size $$a_0$$ only at z = 1, and $$P(1) > 0$$. (c) Yes, it is safe.

</details>

**12.** The engineer of the drone could have found the danger **without** any zero. Let s walk up the imaginary axis, from 0 to iω with a very large ω, and watch the direction of $$P(s) = s^4 + 5s^3 + 2s^2 + 58s + 60$$.

- (a) Show: a zero on the negative real axis adds 90° to the direction of P. A mirror pair on the left side adds 180° in all. On the right side the same amounts are subtracted.
- (b) Calculate P(iω). Show that the real part is never 0. By how much does the direction turn in all?
- (c) How many zeros lie on the right side?
- (d) The company changes one setting, and $$2s^2$$ becomes $$22s^2$$. Repeat the test.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Take a zero r < 0. The arrow from r to iω points to the right at the start (0°) and nearly straight up at the end (90°). So it turns by +90°. For a pair $$a \pm bi$$ on the left, the two arrows start with opposite angles, whose sum is 0, and both end at 90°. In all +180°. For a real zero on the right, the arrow starts at 180°, pointing left, and turns back to 90°: −90°. For a pair on the right the two turns are not equal, but together they are −180°.

(b) $$P(i\omega) = \omega^4 - 5i\omega^3 - 2\omega^2 + 58i\omega + 60$$, so

$$P(i\omega) = (\omega^4 - 2\omega^2 + 60) + i\,\omega\,(58 - 5\omega^2)$$

The real part is $$(\omega^2 - 1)^2 + 59$$, always at least 59. So P(iω) stays in the right half of the plane. It starts at 60, in the direction 0°. For very large ω, $$\omega^4$$ is much larger than $$5\omega^3$$, and the direction returns to 0°. It can never have made a round. In all it turns by 0°.

(c) If L zeros are on the left and R on the right, then $$90°\,(L - R) = 0$$ and L + R = 4. So L = R = 2. Two zeros are on the dangerous side.

(d) Now the real part is $$\omega^4 - 22\omega^2 + 60$$, with zeros at $$\omega^2 = 11 \pm \sqrt{61}$$, so 3.19 and 18.81. The imaginary part is 0 at $$\omega^2 = 11.6$$. Follow the path: it starts at 60 (0°). At $$\omega^2 = 3.19$$ it is purely imaginary, upwards (90°). At 11.6 it is real, and the real part is $$134.6 - 255.2 + 60 = -60.6$$ (180°). At 18.81 it points straight down (270°). In the end it returns to the direction of the positive real axis (360°). So $$90°\,(L - R) = 360°$$, which means L = 4 and R = 0. The new drone is safe.

{% include figure.html name="fta-axis" caption="The path of P(iω) while ω grows from 0. Sizes are drawn much smaller for large values, and the directions are true. The first drone never leaves the right half. The repaired one makes a full round." %}

**Check.** A computer gives the zeros of the new polynomial: $$-1.99 \pm 0.72i$$ and $$-0.51 \pm 3.63i$$. All on the left. Their sum is −5.0.

**Answer:** (a) See above. (b) $$(\omega^4 - 2\omega^2 + 60) + i\omega(58 - 5\omega^2)$$, and it turns by 0°. (c) Two. (d) It turns by 360°, so all four zeros lie on the left, and the drone is safe.

</details>

**13.** Prove: a real polynomial that is positive for every real x is a sum of two squares of real polynomials.

- (a) What do you know about its zeros?
- (b) Take one zero from each mirror pair and multiply their factors. Call the product $$A(x) + i\,B(x)$$. Show that the polynomial is c times $$A^2 + B^2$$.
- (c) Do it for $$x^4 - 2x^3 + 6x^2 - 2x + 5$$. One zero is i.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) It has no real zero. So all zeros come in mirror pairs, and the degree is even. The leading coefficient c is positive, because the polynomial is positive for large x.

(b) Let $$z_1, \dots, z_m$$ be one zero from each pair, and $$Q(x) = (x - z_1)\cdots(x - z_m) = A(x) + i\,B(x)$$. The other factors are the conjugates. For real x, their product is the conjugate of Q(x) (lesson 7.2). So the polynomial is

$$c\,Q(x)\,\overline{Q(x)} = c\,\lvert Q(x) \rvert^2 = c\left(A(x)^2 + B(x)^2\right)$$

The positive number c can be taken into the squares as $$\sqrt c$$.

(c) With i comes −i, and the factor $$x^2 + 1$$. The division gives $$x^2 - 2x + 5$$, with the zeros $$1 \pm 2i$$. Take i and $$1 + 2i$$:

$$\begin{aligned} (x - i)(x - 1 - 2i) &= x^2 - (1 + 3i)x + (i - 2) \\[4pt] &= (x^2 - x - 2) + i\,(1 - 3x) \end{aligned}$$

So

$$\begin{aligned} &x^4 - 2x^3 + 6x^2 - 2x + 5 \\[4pt] &\quad = (x^2 - x - 2)^2 + (1 - 3x)^2 \end{aligned}$$

**Check.** At x = 0: $$4 + 1 = 5$$. At x = 1: $$4 + 4 = 8$$, and $$1 - 2 + 6 - 2 + 5 = 8$$.

If you take i and $$1 - 2i$$ in place of the other partner, you get a different pair of squares. There is more than one way.

**Answer:** (a) All zeros are mirror pairs, and the leading coefficient is positive. (b) The product of one factor from each pair, times its conjugate. (c) $$(x^2 - x - 2)^2 + (1 - 3x)^2$$.

</details>

## In a paper

S. A. Schelkunoff, "A Mathematical Theory of Linear Arrays", *Bell System Technical Journal*, volume 22, 1943.

Schelkunoff worked on antennas for the telephone company. A single rod radiates in all directions. A row of rods can throw most of its power into one direction, if each rod gets the right strength and the right delay. But which strength, and which delay? Schelkunoff saw what you saw in Example 2, and he made it his first theorem:

> Every linear array with commensurable separations between the elements can be represented by a polynomial and every polynomial can be interpreted as a linear array.

("Commensurable separations" means that all distances are whole multiples of one length. A gap in the row is then a coefficient 0.) And a few pages later:

> By the fundamental theorem of algebra a polynomial of degree (n − 1) has (n − 1) zeros (some of which may be multiple zeros) and can be factored into (n − 1) binomials

A binomial $$z - z_1$$ is a polynomial with two terms, so it is an array of two rods. **Every row of n rods works like n − 1 pairs, and each pair can silence one direction.** To design an antenna you no longer turn knobs for n rods. You place n − 1 crosses on a circle.

**Do it by hand.** The paper takes three rods, a quarter of a wavelength apart. Each rod is fed a quarter of a turn later than the one before. For a listener in the direction θ, measured from the line of the rods, the arrows of two neighbours then differ by

$$\psi = 90°\,(\cos\theta - 1), \qquad z = e^{i\psi}$$

Go through the directions. Straight along the row, θ = 0, gives ψ = 0 and z = 1: all three rods help each other. To the side, θ = 90°, gives ψ = −90° and z = −i. Straight back, θ = 180°, gives ψ = −180° and z = −1. So while θ runs from 0° to 180°, **z runs only over the lower half of the unit circle.** A zero on the upper half silences nobody.

Array A is the ordinary one, with three equal rods: $$1 + z + z^2$$. Its zeros are the two third roots of 1 besides 1 itself, at ψ = 120° and ψ = −120° (lesson 7.6). The first one is on the upper half. It is wasted. The second one lies at $$\cos\theta = 1 - \tfrac{120}{90} = -\tfrac13$$, so the direction θ = 109.5° is silent. Straight back, the field is $$\lvert 1 - 1 + 1 \rvert = 1$$, and forward it is 3. A third of the field goes the wrong way.

Schelkunoff moves the wasted zero to z = −1. That is array B:

$$\begin{aligned} (z - e^{-i\,120°})(z + 1) &= z^2 + (1 - e^{-i\,120°})z \\[4pt] &\quad {} - e^{-i\,120°} \end{aligned}$$

The sizes of the coefficients are 1, $$\lvert 1.5 + 0.866i \rvert = \sqrt3$$ and 1. The middle rod must be fed more strongly than the others.

How much still goes backward? Between the two silent directions z lies on the arc from −120° to −180°. The size of P is the product of the distances to the two zeros. It is largest in the middle of the arc, 30° away from each. The distance between two points on the unit circle that are 30° apart is $$2\sin 15° = 0.518$$, because half of it is the opposite side of a right triangle with the angle 15° and the hypotenuse 1. So

$$\frac{0.518 \cdot 0.518}{\lvert 1 - e^{-i\,120°} \rvert \cdot \lvert 1 + 1 \rvert} = \frac{0.268}{1.732 \cdot 2} = 0.077$$

From 33% to 8%, with the same three rods. One zero was moved, and nothing was built.

Array C has its zeros at −i and at −1. The first silence comes earlier, at 90°, so the beam is narrower. But the arc between the zeros is now 90° long, and the product in its middle is $$(2\sin 22.5°)^2 = 0.586$$. Divide by the forward value $$1.414 \cdot 2$$: 0.207.

| Array | zeros at ψ = | strengths | first silent direction | strongest field behind it |
| --- | --- | --- | --- | --- |
| A | 120°, −120° | 1, 1, 1 | 109.5° | 33% |
| B | −120°, −180° | 1, 1.73, 1 | 109.5° | 8% |
| C | −90°, −180° | 1, 1.41, 1 | 90° | 21% |

{% include figure.html name="fta-array" caption="Left, the places of the zeros on the unit circle. Only the thick lower half belongs to real directions. Right, the field of the three arrays in each direction, compared with straight ahead." %}

In the words of the paper, "The minor lobe of the second array is substantially smaller than that of the first array." Now you know by how much. The minor lobe is the hump behind the silent direction. You also see the price: zeros close together make a quiet region between them, and zeros far apart leave room for a hump. With only two zeros you cannot have a narrow beam and a quiet back at once. With more rods you can, because you get more zeros.

**Read with the pencil.** In the equation for array B the paper prints

> z = π/2 (cos θ − 1)

Test it for θ = 0. It gives z = 0. But z should be a point on the unit circle, and here it should be 1. The right side is the **angle**, ψ, and not z. A few pages earlier the paper defines it correctly, so this is only a slip of the pen. Your reader's test was one direction for which you know the answer.

This idea is still alive. A digital filter is a polynomial in $$z = e^{i\omega}$$, where ω is the frequency and not a direction. Engineers who want to remove the hum of the mains from a recording put a zero at 50 Hz on the unit circle.

## In code

Optional. Nothing later depends on it.

The program finds all zeros of a polynomial at once, with the idea of Step 7. The starting guesses are spread over a circle that is large enough to contain all zeros (Problem 12 of lesson 7.3 explains why). They must be complex. If all guesses are real and the coefficients are real too, every improved guess is real again, and a zero like $$1 + 3i$$ will never be found.

```python
import cmath
import math


def value(coefs, z):
    """The polynomial at z, by the scheme of lesson 5.9."""
    total = 0
    for a in coefs:
        total = total * z + a
    return total


def zeros(coefs, rounds=200):
    """All zeros at once: guess, and improve every guess."""
    n = len(coefs) - 1
    size = 1 + max(abs(a / coefs[0]) for a in coefs[1:])
    guess = [size * cmath.exp(1j * (0.4 + 2 * math.pi * k / n))
             for k in range(n)]
    for _ in range(rounds):
        for k in range(n):
            others = coefs[0]
            for j in range(n):
                if j != k:
                    others *= guess[k] - guess[j]
            guess[k] -= value(coefs, guess[k]) / others
    return sorted(guess, key=lambda z: (round(z.real, 6), z.imag))


def report(name, coefs):
    found = zeros(coefs)
    print(name)
    for z in found:
        word = "grows" if z.real > 1e-9 else "dies out"
        print(f"   {z.real:9.4f} {z.imag:+9.4f}i   {word}")
    print(f"   sum {sum(found).real:.4f}, second coefficient"
          f" {coefs[1] / coefs[0]:.4f}")


if __name__ == "__main__":
    report("drone", [1, 5, 2, 58, 60])
    report("repaired drone", [1, 5, 22, 58, 60])
    report("degree 7", [1, 0, 0, 0, 0, 0, -1, -1])
```

```text
drone
     -6.0000   +0.0000i   dies out
     -1.0000   +0.0000i   dies out
      1.0000   -3.0000i   grows
      1.0000   +3.0000i   grows
   sum -5.0000, second coefficient 5.0000
repaired drone
     -1.9852   -0.7208i   dies out
     -1.9852   +0.7208i   dies out
     -0.5148   -3.6313i   dies out
     -0.5148   +3.6313i   dies out
   sum -5.0000, second coefficient 5.0000
degree 7
     -0.8099   -0.2629i   dies out
     -0.8099   +0.2629i   dies out
     -0.3636   -0.9526i   dies out
     -0.3636   +0.9526i   dies out
      0.6171   -0.9009i   grows
      0.6171   +0.9009i   grows
      1.1128   -0.0000i   grows
   sum -0.0000, second coefficient 0.0000
```

The first two polynomials are the drone and the repaired drone of Problem 12. The third is $$z^7 - z - 1$$. No formula with roots gives its zeros. The program does not notice any difference.

**Your turn.** Count zeros without finding them. Write a function `rounds(coefs, radius)` that lets z walk once round the circle with this radius in 5,000 small steps. After each step, find out by what angle P(z) has turned since the last step, and add these angles up. (`cmath.phase(now / before)` gives the small turn, with its sign.) Test it on the drone with the radii 0.5, 2, 4 and 7, and compare it with the sizes of the zeros.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def rounds(coefs, radius, steps=5000):
    """How often P(z) goes round zero while z walks round a circle."""
    turned = 0
    before = value(coefs, radius)
    for k in range(1, steps + 1):
        z = radius * cmath.exp(2j * math.pi * k / steps)
        now = value(coefs, z)
        turned += cmath.phase(now / before)
        before = now
    return turned / (2 * math.pi)


drone = [1, 5, 2, 58, 60]
sizes = [abs(z) for z in zeros(drone)]
print("radius   rounds   zeros inside")
for radius in (0.5, 2, 4, 7):
    inside = sum(1 for s in sizes if s < radius)
    print(f"{radius:6}   {rounds(drone, radius):6.3f}   {inside}")
```

```text
radius   rounds   zeros inside
   0.5    0.000   0
     2    1.000   1
     4    3.000   3
     7    4.000   4
```

The zeros of the drone have the sizes 1, $$\sqrt{10} = 3.16$$ (twice) and 6. Between the radii 2 and 4 the count jumps by two, because a mirror pair has one size and enters the circle at the same moment.

Do not use `cmath.phase(now) - cmath.phase(before)`. The phase jumps from 180° to −180° (lesson 7.3), and each jump would cost you a round. The quotient `now / before` has no such problem as long as the steps are small.

</details>
