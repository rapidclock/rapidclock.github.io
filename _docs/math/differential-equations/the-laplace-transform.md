---
title: "The Laplace Transform"
description: "One cloudburst over a valley has been measured. What will a storm of three days do? Adding up thousands of late answers is hard work, until every drop of water gets a weight that fades with time. Then the hard sum becomes one multiplication, and a differential equation becomes algebra. You learn to turn an equation into a fraction and back, to read from the zeros of its bottom how a thing will move, and to see at once when a clever controller will tear itself to pieces. The paper finds a way to know how fast a signal gets through a chain of parts without solving anything."
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/differential-equations/forced-and-damped-oscillators/
  - /math/advanced-algebra/partial-fractions/
  - /math/integral-calculus/integration-by-parts/
next:
  - /math/differential-equations/systems-of-linear-differential-equations/
---

## The problem

A brook runs through a small valley of 10 square kilometres. At the lower end stands an old mill, and somebody has measured the brook there for years. One night there was a cloudburst: 10 millimetres of rain, all of it within an hour. The brook rose, was highest a day later, and then sank slowly. Here are the days after the cloudburst, and the flow in cubic metres a second:

| days | ½ | 1 | 1½ | 2½ | 3½ | 4½ |
| --- | --- | --- | --- | --- | --- | --- |
| m³/s | 0.35 | 0.43 | 0.39 | 0.24 | 0.12 | 0.06 |

(This is what came on top of the usual flow.) The record is close to a curve that you know from lesson 15.3. With t in days, the brook answers like $$t\,e^{-t}$$.

Now the forecast announces something that nobody in this valley has seen: **rain for three days without a pause, 20 millimetres a day.** At the mill the bed of the brook holds 2 cubic metres a second. More than that, and the water stands in the kitchen.

Will the bed hold? There is no record of such a storm. There is only the one cloudburst. *Is one answer enough to know all answers?*

It is. And on the way to it we will find a tool that is worth more than the brook.

## Building the idea

### Step 1: A storm is many cloudbursts

The equation of the brook is linear. (Water in the ground runs off at a rate that is proportional to how much is there.) By lesson 15.2 this means: twice the rain, twice the answer. And two rains together give the sum of their answers. The brook does not care who else is on the way.

So cut the storm into pieces. As a rough picture, let each day's 20 millimetres fall as one cloudburst at noon. Each of them gives twice the answer of the record, and each answer starts at its own noon. Write them below each other and add. These are the numbers at midnight, in cubic metres a second:

| end of day | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| first noon | 0.70 | 0.78 | 0.48 | 0.24 | 0.12 |
| second noon | | 0.70 | 0.78 | 0.48 | 0.24 |
| third noon | | | 0.70 | 0.78 | 0.48 |
| **together** | **0.70** | **1.48** | **1.96** | **1.50** | **0.84** |

The rough answer is 1.96. That is very close to 2, and the rain does not come in three lumps. We need the finer sum. With thinner and thinner slices of rain it becomes an integral. The rain of the time u is r(u) du. At the time t it is t − u old. If h is the answer to one unit of rain, then

$$y(t) = \int_0^t r(u)\,h(t-u)\,du$$

This way of mixing is the **convolution** of lesson 14.7. There it gave the density of a sum. Here it does the same, for *the time at which a drop passes the mill is a sum*: the time when it falls, plus the time it waits in the ground.

{% include figure.html name="lt-copies" caption="Above: three cloudbursts, and the answer to each of them. Below: their sum, and the exact answer to steady rain (dashed)." %}

{% include viz.html type="function-plot" family="storm" caption="Above, the rain, and hanging from the time t the answer of the brook, run backwards. It says how much of each hour's rain is passing the mill just now. Below, the flow. Its value at t is the shaded area above, times the strength of the rain." %}

*Try it:* choose the storm and move t. The flow is highest only after the rain has stopped. Then make the brook quicker with the slider for its clock. The top grows and moves to the left. Now choose the two bursts and make the brook slower and slower. From which clock on does it no longer notice that there were two?

The integral can be done. But look at what it costs. For *every* t there is a new integral, and with a more complicated rain it gets worse. And the question the other way round seems hopeless: if you know the rain and the flow, what is h?

### Step 2: Give each drop a weight

Here is the idea that turns all this around. Forget for a moment *when* the water comes. Ask for one number about the whole flow.

The simplest number is the total. All the rain comes out at last, so

> total flow = total rain · total answer

If a unit of rain brings a total of 1, the totals agree. In this one number the convolution has become a product. But the total is a poor description. It does not know whether the water came in an hour or in a month.

*So weigh the water by its time.* Let a drop that passes on day 0 count fully, on day 1 half, on day 2 a quarter, and so on. The later, the lighter. Try it with small numbers. Rain: 2 on day 0, and 1 on day 1. Answer of the brook to one unit: 3, 4, 1 on the days 0, 1, 2. (Any numbers will do.) Then the flow is

| day | 0 | 1 | 2 | 3 | weighted total |
| --- | --- | --- | --- | --- | --- |
| weight | 1 | ½ | ¼ | ⅛ | |
| rain | 2 | 1 | | | 2.5 |
| answer | 3 | 4 | 1 | | 5.25 |
| flow | 6 | 11 | 6 | 1 | 13.125 |

And 2.5 · 5.25 = 13.125. *The weighted totals multiply too.* Try weights 1, ⅓, ⅑, or any other fixed factor. It always works.

Why? Look at one drop. It falls on day 1 and waits 2 days. It passes on day 3 and gets the weight ⅛. And ⅛ = ½ · ¼: the weight of its falling time, times the weight of its waiting time. **The times add, and the weights multiply.** So the big sum over all drops falls apart into two small sums.

Which weights can do this? We need w(u + v) = w(u) · w(v). In lesson 14.6 the same demand came from a clock without memory, and the only smooth functions that meet it are the exponentials. So the weight is

$$w(t) = e^{-st}$$

where s says how quickly the weight fades. (Half as much with each day means s = ln 2 = 0.693.) We are free to choose s. So let us choose *all* of them. For each s there is one weighted total. Together they make a new function:

$$F(s) = \int_0^\infty f(t)\,e^{-st}\,dt$$

This is the **Laplace transform** of f. A small letter stands for the function of time, and the capital letter for its transform. And the rule that we have found is

> **Late answers multiply.** If y is the convolution of r and h, then
>
> $$Y(s) = R(s)\cdot H(s)$$

{% include figure.html name="lt-weigh" caption="The answer of the brook, the weight for s = ½, and their product. The shaded area is one number, H(½) = 0.44." %}

**A second way to read F(s).** Let f(t) be money that comes in, so and so many euros a year. A euro that comes in t years is worth less than one today. At a yearly interest rate s, paid all the time, it is worth $$e^{-st}$$ (lesson 4.2). So F(s) is *what the whole stream is worth today, if the interest rate is s.* That is its **present value**. This reading makes most of what follows easy to guess, and we will use it often.

**A third way.** Let f be the density of a random time T. Then F(s) is the mean of $$e^{-sT}$$, a relative of the function that proved the bounds in lesson 14.9. Problem 7 lives from it.

What does s do? For s = 0 all weights are 1, and F(0) is the plain total. For a very large s the weight dies at once, and only the first moments count. *A small s sees the end, a large s sees the beginning.* Keep this. Half of the tricks below are this sentence.

### Step 3: A small dictionary

**A stream of 1 for ever.** What is 1 euro a year for ever worth, at 5 per cent? Put 20 euros into the bank. They bring 1 euro a year and stay 20 euros. So it is worth 20, which is 1/0.05:

$$1 \;\longrightarrow\; \frac1s$$

**A stream that fades.** Let the money lose its value by itself, like $$e^{-at}$$. Fading at the rate a and interest at the rate s are the same thing, twice. Together the weight is $$e^{-(s+a)t}$$. So every s becomes s + a:

$$e^{-at} \;\longrightarrow\; \frac{1}{s+a}$$

This holds for any stream: *if f is multiplied by* $$e^{-at}$$, *then in F each s becomes s + a.*

**A stream that grows.** For $$t^n$$ lesson 10.14 has the integral ready. It is $$\frac{n!}{s^{n+1}}$$. In particular t gives 1/s². And with the rule above

$$t\,e^{-at} \;\longrightarrow\; \frac{1}{(s+a)^2}$$

**A stream that swings.** By Euler's formula cos ωt + i sin ωt is $$e^{i\omega t}$$, and that is a fading stream with the rate a = −iω:

$$\frac{1}{s-i\omega} = \frac{s+i\omega}{s^2+\omega^2}$$

The real part belongs to the cosine, the other part to the sine.

**A kick.** One euro at once, at the time 0. Its weight is 1. So a kick has the transform 1.

| f(t) | F(s) |
| --- | --- |
| kick of size 1 | 1 |
| 1 | 1/s |
| $$e^{-at}$$ | 1/(s + a) |
| $$t^n$$ | n!/$$s^{n+1}$$ |
| $$t\,e^{-at}$$ | 1/(s + a)² |
| cos ωt | s/(s² + ω²) |
| sin ωt | ω/(s² + ω²) |

The transform is an integral. So sums and constant factors pass through it, and seven lines go a long way.

You will read the table more often from right to left than from left to right. Is that allowed? Could two different functions have the same transform? No, as long as they are continuous. The section on the formula says why. (Functions with jumps, like a rain that is switched on, can differ only in the single moments of the jumps. That does no harm.)

Which s are allowed? For the stream of 1 the interest must be positive, or the value has no end. For $$e^{3t}$$ it must be more than 3. In general s must be large enough that the integral converges. That is no trouble: we take s as large as we need.

{% include figure.html name="lt-pairs" caption="Three streams, and what they are worth at the interest rate s. Slow streams are worth much at a small s. Streams that start with a jump fall like 1/s, streams that start at 0 fall faster." %}

### Step 4: Why the derivative becomes a multiplication

This is the step for which all the others were made.

You have a job. It pays y(t) euros a year, and y changes all the time. *What is it worth today?* You could weigh each year's money. But you can also look at the **raises**. You start with y(0) a year. When you get a raise of 1 euro a year, you get it for ever. At that moment it is worth 1/s to you, as in Step 3.

So the job is worth: the first salary for ever, plus each raise for ever. A raise at the time t must still be weighed with $$e^{-st}$$. And the rate at which raises come is y′(t). So

$$Y(s) = \frac{y(0)}{s} + \frac1s\int_0^\infty y'(t)\,e^{-st}\,dt$$

The integral on the right is the transform of y′. Solve for it:

> **The derivative rule.** The transform of y′ is
>
> $$s\,Y(s) - y(0)$$

*To differentiate is to multiply by s, and the starting value comes along by itself.* Do it twice, and y″ becomes s(sY − y(0)) − y′(0):

$$y'' \;\longrightarrow\; s^2\,Y - s\,y(0) - y'(0)$$

Now take an equation, say y″ + 3y′ + 2y = 6, from rest at y = 0. Transform every term. There is nothing to think about:

$$s^2Y + 3sY + 2Y = \frac6s$$

$$Y = \frac{6}{s\,(s^2+3s+2)}$$

That is the solution, only in the other language. No guess was made, and no constants had to be found from the start. In the bottom stands the characteristic polynomial of lesson 15.3. There it came from a guess with $$e^{st}$$. Now you see that it had to come: *each derivative is one s.*

### Step 5: And back

Now we must read the dictionary from right to left. The fraction above is not in it. But its parts are. Lesson 5.11 took such fractions apart, and it promised that this would be useful one day. The bottom is s(s + 1)(s + 2). So

$$\frac{6}{s(s+1)(s+2)} = \frac{A}{s} + \frac{B}{s+1} + \frac{C}{s+2}$$

Cover the factor s with a finger and put s = 0 into the rest: A = 6/(1 · 2) = 3. Cover s + 1 and put s = −1: B = 6/((−1) · 1) = −6. Cover s + 2 and put s = −2: C = 6/((−2)(−1)) = 3. Now read the dictionary:

$$y = 3 - 6\,e^{-t} + 3\,e^{-2t}$$

*Check at the start.* 3 − 6 + 3 = 0, and the slope is 6 − 6 = 0. It starts from rest, as it should.

**When a zero is double.** Then the fraction needs one more part. For the brook in steady rain that never stops, for example, we will need

$$\frac{1}{s(s+1)^2} = \frac{A}{s} + \frac{B}{s+1} + \frac{C}{(s+1)^2}$$

The finger gives A = 1 and C = 1/(−1) = −1, but it cannot reach B. Let s be very large, and multiply by s. The left side goes to 0, and on the right A + B is left. So B = −1:

$$1 - e^{-t} - t\,e^{-t}$$

**When the zeros are complex.** Then complete the square and use the lines for sine and cosine, with s + a in place of s. For example

$$\frac{s+7}{s^2+4s+13} = \frac{(s+2)+5}{(s+2)^2+9}$$

gives $$e^{-2t}\left(\cos 3t + \tfrac53\sin 3t\right)$$. The top was written with s + 2, because in the rule *each* s becomes s + 2.

So the whole way is a detour that is shorter than the road:

{% include figure.html name="lt-detour" caption="Three easy steps instead of a hard one." %}

You have met such a detour before. Logarithms turn a product into a sum (lesson 4.4). There one looks up two numbers, adds, and looks back. Here one looks up functions, and does algebra.

### Step 6: A fraction that knows everything

Take any linear equation with constant coefficients, start from rest, and push with f(t). Then p(s)Y = F, where p is the characteristic polynomial. So

$$Y = H(s)\,F(s) \qquad H(s) = \frac{1}{p(s)}$$

H is called the **transfer function**. It does not depend on the push. It is a portrait of the thing itself, and you can read it in four ways.

**1. As the answer to a kick.** For a kick F = 1, and Y = H. So H is the transform of the answer h to one kick. For the brook h = $$t\,e^{-t}$$, and

$$H(s) = \frac{1}{(s+1)^2}$$

This tells us something about the valley that nobody has measured. It is a product of two equal factors 1/(s + 1). Two factors mean *two followers in a row*, each with a clock of one day. So the valley behaves as if there were two stores, perhaps one near the surface and one deeper down. That is a hint and no proof, but one knows now what to look for.

**2. By its poles.** Where the bottom is zero, H is infinite. Such a point is a **pole**. By Step 5 each pole gives one part of the answer. A pole at −2 gives $$e^{-2t}$$. A pair at −0.2 ± 3i gives a swing with 3 radians a second that fades like $$e^{-0.2t}$$. *The poles are the own motions of the thing.* Draw them on the map of complex numbers, and you see how it will behave:

{% include figure.html name="lt-map" caption="Seven places for a pole, and the motion that belongs to each. To the left the motion fades, to the right it grows. The higher up the pole, the quicker the swing." %}

*Left is safe, right is not, and height is the pace of the swing.* One single pole on the right spoils everything, however small its part may be. It grows, and one day it is larger than all the rest.

**3. As a number for each rhythm.** Push with $$e^{i\omega t}$$. In lesson 15.4 the steady answer was 1/p(iω) times the push. That is H(iω). *So the gains for all rhythms stand on the imaginary axis.* A pole close to this axis makes a mountain there. That is a resonance.

**4. As a block.** If the way out of one thing is the way into the next, their H multiply. (This needs one condition: the second thing must not act back on the first. A brook does not act back on the rain. Two rooms with an open door between them do, and for such pairs you need the next lesson.) A chain of ten parts needs no new equations, only a product.

And the numbers on *top* of a fraction? Two blocks side by side add their answers, and then something like (s + 3)/((s + 1)(s + 2)) appears. The top does not change which motions there are. It says how much there is of each. If it is zero at a pole, or if the push F is, then this motion does not appear at all. That is how the chairlift of lesson 15.1 stops in two halves without swinging.

### Step 7: Switches, the start, and the end

**Later.** A stream begins a years from now, but otherwise it is the same stream. Then it is worth less, by the factor $$e^{-as}$$. So

> **Later by a:** multiply the transform by $$e^{-as}$$.

With this you can build switches. Rain that starts now and stops after three days is rain for ever, *minus* rain for ever that begins in three days:

$$\frac1s - \frac{e^{-3s}}{s} = \frac{1-e^{-3s}}{s}$$

When you read back, $$e^{-3s}$$ says: do the rest as if it were not there, then let it begin 3 later. Before that time it is 0.

**The start and the end.** Look once more at the job of Step 4. Multiply its value by s:

$$s\,Y(s) = y(0) + \text{all raises, each times } e^{-st}$$

For a very large s no raise counts. For s near 0 every raise counts fully, and the first salary plus *all* raises is the last salary. So

> **Start and end.** sY(s) goes to y(0) when s grows without limit. It goes to the final value of y when s goes to 0, *if there is a final value*.

For the equation of Step 4, sY = 6/(s² + 3s + 2). At s = 0 this is 3. The end is known, and nothing was solved. The last six words of the rule are not decoration. Example 3 shows what they cost if one skips them.

## Where the formula comes from

**The derivative rule.** The job was a picture. Here is the calculation. It is integration by parts (lesson 10.6):

$$\begin{aligned} &\int_0^\infty y'(t)\,e^{-st}\,dt \\[4pt] &= \Big[y(t)\,e^{-st}\Big]_0^\infty + s\int_0^\infty y(t)\,e^{-st}\,dt \end{aligned}$$

At the upper end the bracket must be 0. That is so if y does not grow faster than some exponential, and s is large enough. At the lower end it is y(0), with a minus sign. So the result is sY − y(0). *The s falls out of the weight, because the exponential is the function whose derivative is itself, times a number.*

Every solution of a linear equation with constant coefficients meets the demand, if the push does. A function like $$e^{t^2}$$ does not. It outruns every weight, and it has no transform.

**Late answers multiply.** Write out the product of the two transforms as a double integral (lesson 13.11), with u for the time of falling and v for the time of waiting:

$$\begin{aligned} &R(s)\,H(s) \\[4pt] &= \int_0^\infty\!\!\int_0^\infty r(u)\,h(v)\,e^{-s(u+v)}\,dv\,du \end{aligned}$$

Now sort the drops in another way. Take all that pass at the same time t = u + v together. In the plane of u and v these are the slanted lines of lesson 14.7. For a fixed t, u runs from 0 to t, and v is t − u. The weight $$e^{-st}$$ is the same for all of them, so it comes out:

$$\int_0^\infty e^{-st}\left(\int_0^t r(u)\,h(t-u)\,du\right)dt$$

In the bracket stands the convolution. The whole is its transform. Nothing was used but $$e^{-su}e^{-sv} = e^{-s(u+v)}$$.

**Why one may read backwards.** Suppose that two continuous functions have the same transform. Then their difference g has the transform 0 for all large s. Look only at the values s = n + c with n = 1, 2, 3, …, where c is large enough. Put x = $$e^{-t}$$. This turns the time from 0 to infinity into the stretch from 1 down to 0, and it turns the weights into powers:

$$\int_0^1 G(x)\,x^{n-1}\,dx = 0 \qquad n = 1, 2, 3, \dots$$

Here G(x) is $$g(t)\,e^{-ct}$$. So G has the total 0 against 1, x, x², and against every polynomial. But every continuous curve on a stretch can be followed by a polynomial as closely as one likes. (Weierstrass proved this in 1885.) So take a polynomial that follows G. Then the total of G · G is as small as one likes, so it is 0. A square is never negative. So G is 0 everywhere, and g too. *Different functions have different transforms.*

They may still be *nearly* the same. A short quick wiggle in f hardly changes F(s) for any real s, because the weight is smooth and averages over it. So reading back from a table is safe, but reading back from measured numbers is not. Problem 6 and the program show it.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Remember a stream of money and an interest rate s. For ever is worth 1/s. Fading by itself is more interest. A raise is for ever, and this gives the rule for y′. Later is worth less. Times add, so weights multiply. All the rest is partial fractions.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The storm of three days

**Asked.** It rains 20 millimetres a day on 10 square kilometres, for three days. The brook answers a kick with $$t\,e^{-t}$$, t in days. How high does the flow go, and when? Does the bed hold 2 cubic metres a second? And what if the same water fell in one hour?

**Plan.** Rain, then transfer function, then product (Steps 6 and 7). Take the fraction apart without the $$e^{-3s}$$, and let that factor do its delay at the end.

**Work.** *The rain in the right units.* 20 millimetres on 10 square kilometres are 200,000 cubic metres a day. A day has 86,400 seconds. So the rain is R = 2.315 cubic metres a second.

*The product.*

$$Y(s) = R\cdot\frac{1-e^{-3s}}{s}\cdot\frac{1}{(s+1)^2}$$

*Without the switch.* Step 5 has already done 1/(s(s + 1)²). Call its function g:

$$g(t) = 1-(1+t)\,e^{-t}$$

This is the brook in rain that never ends. It climbs to 1, that is, to R. In the end as much runs off as falls.

*With the switch.* The factor $$1 - e^{-3s}$$ says: once now, and once with a minus sign three days later.

$$\begin{aligned} \text{up to day 3:}\quad y &= R\,g(t) \\[4pt] \text{after that:}\quad y &= R\,\big(g(t) - g(t-3)\big) \end{aligned}$$

| day | g(t) | g(t − 3) | difference | m³/s |
| --- | --- | --- | --- | --- |
| 1 | 0.264 | | 0.264 | 0.61 |
| 2 | 0.594 | | 0.594 | 1.37 |
| 3 | 0.801 | | 0.801 | 1.85 |
| 4 | 0.908 | 0.264 | 0.644 | 1.49 |
| 5 | 0.960 | 0.594 | 0.366 | 0.85 |
| 6 | 0.983 | 0.801 | 0.182 | 0.42 |

*The top.* It must lie shortly after the third day. By the product rule the slope of g is $$t\,e^{-t}$$. (It has to be. Rain that starts and stays is the sum of all kicks so far.) So the slope of the difference is zero when

$$t\,e^{-t} = (t-3)\,e^{-(t-3)}$$

Divide by $$e^{-t}$$: t = (t − 3)e³. With e³ = 20.09 this gives t = 60.26/19.09 = 3.157. There

$$\begin{aligned} g(3.157) &= 0.8231 \\[4pt] g(0.157) &= 0.0111 \end{aligned}$$

and y = 2.315 · 0.812 = 1.88.

**Close.** The bed holds, with 6 per cent to spare. The rough sum with three cloudbursts said 1.96, and that was not bad at all. The highest water comes 3.8 hours *after the rain has stopped*. Whoever puts the umbrella away and says "it is over" should wait until the next morning.

*And in one hour?* Then the 60 millimetres are nearly a kick. It brings 600,000 cubic metres, and the top of $$t\,e^{-t}$$ is 1/e after one day. So 600,000 · 0.3679/86,400 = 2.55 cubic metres a second. The kitchen is under water. *Spread over three days, the same rain has a top that is a quarter lower. A follower forgives what comes slowly.*

What was left out? Everything that is not linear. After two days of rain the ground may be full. Then more of the water runs off at once, and the answer is higher and quicker than the record says. So 6 per cent is no safety. The next thing to look for is a record of a rain on wet ground.

{% include figure.html name="lt-storm" caption="The brook in rain that never ends, the same three days later, and the difference. The dashed line is what the bed holds." %}

### Example 2: Your move. The loan with a pause

A bank lends 100,000 euros for a course of study. The interest is 5 per cent a year. The borrower pays nothing for two years, and then a fixed amount a year for twenty years, spread evenly over the year. The bank is content if the present value of all payments is 100,000. So this example is about nothing but F(0.05).

- (a) What is 1 euro a year worth, for ever? And if it only starts in 20 years?
- (b) What is 1 euro a year worth, for 20 years? What would be the payment without the pause?
- (c) Now with the pause of two years.
- (d) The payments may grow with the wage, by 2 per cent a year. Where do they start? What is the last one?
- (e) How much is paid in all, in the three plans? Which plan is the cheapest?

<details class="check" markdown="1">
<summary>Part (a): for ever</summary>

1/s = 1/0.05 = 20. Twenty years later: times $$e^{-0.05\cdot 20} = e^{-1}$$ = 0.368, so 7.358.

</details>

<details class="check" markdown="1">
<summary>Part (b): a switch</summary>

For ever, minus for ever from year 20 on: 20 − 7.358 = 12.642. So a payment of 1 is worth 12.642, and

$$\frac{100{,}000}{12.642} = 7{,}910$$

euros a year. *A stream of 20 years is worth less than 13 years of it.*

</details>

<details class="check" markdown="1">
<summary>Part (c): later</summary>

The whole stream comes two years later. So its worth is multiplied by $$e^{-0.1}$$ = 0.90484, and 12.642 · 0.90484 = 11.439. The payment is 100,000/11.439 = 8,742 euros a year.

Another way to see it: in two years without payment the debt grows to 100,000 · $$e^{0.1}$$ = 110,517. And 110,517/12.642 = 8,742.

</details>

<details class="check" markdown="1">
<summary>Part (d): payments that grow</summary>

A stream that grows at 2 per cent, weighed at 5 per cent, is weighed at 3 per cent. This is the rule of Step 3 with a = −0.02. Its worth is

$$\frac{1-e^{-0.03\cdot20}}{0.03} = \frac{0.4512}{0.03} = 15.04$$

With the pause it is 15.04 · 0.9048 = 13.61. The payments start at the rate of 100,000/13.61 = 7,350 euros a year. The last ones are $$e^{0.4}$$ = 1.492 times as high, about 10,970.

</details>

<details class="check" markdown="1">
<summary>Part (e): which is cheapest?</summary>

Without the pause: 20 · 7,910 = 158,200. With the pause: 20 · 8,742 = 174,840. With growing payments: 7,350 · (1.4918 − 1)/0.02 = 180,700.

It is tempting to say that the first plan is the cheapest. But all three are worth *exactly* the same, 100,000 euros today at 5 per cent. In the second and third plan one keeps the money longer, and pays for keeping it. Which plan is best for a person depends on what else they could do with the money. The sum of the payments does not decide it.

</details>

**Close.** Nobody would call this a differential equation. But it is one. The debt b obeys b′ = 0.05b − p(t), and it must be 0 at the end. Solve it with the factor of lesson 15.2, and what you get is: b(0) is the present value of p. *A bank is a Laplace transform with a front door.*

### Example 3: Off the usual path. The controller that gets everything right in the end

**Asked.** A greenhouse is heated by a thick water pipe. The pipe follows the valve with a clock of one hour, and the air follows the pipe with a clock of one hour. The air shall be 20 degrees warmer than outside. A small controller compares the wish w with the temperature y all the time, and it opens the valve further as long as it is too cold:

$$v' = K\,(w - y)$$

How large should K be? A technician finds that K does not matter for the result, and takes K = 3, "so that it goes quickly".

**The wrong turn.** Look at the calculation of the technician. The valve is V = K(W − Y)/s, and the temperature is

$$Y = \frac{1}{(s+1)^2}\cdot\frac{K\,(W-Y)}{s}$$

Solve for Y. With a constant wish, W = w/s:

$$Y = \frac{K}{s\,(s+1)^2+K}\cdot\frac ws$$

Now the end: sY at s = 0 is w · K/K = w. "The temperature will be *exactly* right, whatever K is. That is what the adding up is good for." It is a beautiful argument.

In the greenhouse it gets warm quickly. After 1.7 hours the 20 degrees are reached, and it goes on. It gets much too hot, then much too cold, then hotter than before. By the evening the valve bangs from one end to the other.

{% include figure.html name="lt-control" caption="The temperature in parts of the wish, for three values of K. The formula for the end gives 1 for each of them." %}

**What went wrong.** The rule says: *if there is a final value*, it is this one. The formula cannot say whether there is one. For K = 3 the bottom is s³ + 2s² + s + 3. Its zeros are −2.17 and 0.087 ± 1.17i. Two poles stand on the right. They belong to a swing with a period of 2π/1.17 = 5.4 hours that grows by the factor $$e^{0.087\cdot5.4}$$ = 1.6 each time.

And why does it swing? The controller looks at the air, but the air is late. When it is warm enough at last, the pipe is still far too hot. *Whoever acts quickly on late news will overshoot.*

**How to notice.** A formula for the end that contains no condition on K is suspicious. Before you use it, ask where the poles are. All of them must be on the left. There is a quick test with extreme values too: take K = 1,000 and ask whether you believe it.

**The right way.** Where is the border? There a pair of poles is just crossing the middle line, at ±iω. Put s = iω into s³ + 2s² + s + K = 0:

$$\begin{aligned} \text{imaginary part:}\quad & -\omega^3 + \omega = 0 \\[4pt] \text{real part:}\quad & -2\omega^2 + K = 0 \end{aligned}$$

So ω = 1 and K = 2. (The other solution, ω = 0, needs K = 0.) A pole can change sides only by crossing the line, and for a positive K this happens only here. So one test on each side is enough. For K = 3 two poles are on the right. For the small K below they are all on the left. So below 2 it settles, and above 2 it does not.

But K = 1.9 is no good either. It swings for days. The gentlest quick answer comes when two poles meet on the real line, as with the door of lesson 15.3. Try K = 4/27:

$$\Big(s+\tfrac13\Big)^2\Big(s+\tfrac43\Big) = s^3+2s^2+s+\tfrac{4}{27}$$

With this K, about 0.15, the air comes up without a swing. It has 90 per cent after 12.5 hours. If you allow that it gets 9 per cent too warm once, then K = 0.3 brings it there in 6 hours. That is the choice one has.

**Close.** *The end formula tells where, the poles tell whether.* With the transform both are cheap: one zero test and one look at a polynomial, and nothing was solved. That is why people who build controllers hardly ever solve their equations.

## What people get wrong

1. **The starting value is forgotten.** The transform of y′ is written as sY. *How to notice:* at the end put t = 0 into your solution. If you always get 0, you have dropped it.
2. **The transform of a product is taken as the product of the transforms.** It is the *late sum* that becomes a product, not f(t) · g(t). *How to notice:* try f = g = 1. The product is 1 with the transform 1/s, not 1/s².
3. **The sign of a pole.** From 1/(s + 2) somebody reads a pole at 2 and a growing motion. The pole is where the bottom is zero, at −2. *How to notice:* say the motion aloud, "e to the minus 2t". A brook does not explode.
4. **The final value of something that has none.** The rule gives a neat number for a growing swing too (Example 3). *How to notice:* the poles of sY must all lie on the left. Look at them first.
5. **A switch without a shift.** Rain that begins on day 3 with the strength t is not $$e^{-3s}$$/s². That one begins with the strength 0. *How to notice:* write the function in terms of t − 3 before you use the rule: t = (t − 3) + 3 gives $$e^{-3s}\left(\tfrac1{s^2}+\tfrac3s\right)$$.
6. **A kick is taken as a force of size 1.** A kick of size 1 has the *total* 1, in no time. *How to notice:* look at the units. A rate has "per day" in it, a kick has not. And s itself is always "per time". Change days to hours, and every pole must be divided by 24.
7. **Half of the numerator is shifted.** In (s + 7)/((s + 2)² + 9) the cosine is read off with s in the top. *How to notice:* every s in the line of the dictionary must be the same s + a.
8. **It is used where the law is not linear.** With y² in the equation there is no rule, for y² is a product (number 2). *How to notice:* double the push in your head. If the answer would not double, close the dictionary.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find the transform.

- (a) 5 + 2t
- (b) $$3e^{-2t} - e^{-5t}$$
- (c) $$e^{-t}\sin 4t$$
- (d) $$t^2e^{-3t}$$
- (e) 4 from t = 1 to t = 2, and 0 at all other times
- (f) cos² t

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 5/s + 2/s².

(b) 3/(s + 2) − 1/(s + 5).

(c) sin 4t gives 4/(s² + 16). Each s becomes s + 1: 4/((s + 1)² + 16).

(d) t² gives 2/s³. Each s becomes s + 3: 2/(s + 3)³.

(e) Switched on at 1 and off at 2:

$$\frac{4\,(e^{-s}-e^{-2s})}{s}$$

(f) This is a product, so do not multiply transforms. Use cos² t = ½ + ½ cos 2t (lesson 6.8):

$$\frac{1}{2s} + \frac{s}{2\,(s^2+4)}$$

**Check.** (e) at s = 0 must be the total, 4. For small s the bracket is nearly −s + 2s = s. So it is 4.

**Answer:** (a) 5/s + 2/s². (b) 3/(s + 2) − 1/(s + 5). (c) 4/((s + 1)² + 16). (d) 2/(s + 3)³. (e) and (f) as above.

</details>

**2.** Go back.

- (a) 5/(s + 3)
- (b) 6/(s² + 9)
- (c) (s + 1)/(s² + s − 6)
- (d) (2s + 3)/(s² + 2s + 5)
- (e) $$\dfrac{e^{-2s}}{s+1}$$
- (f) $$\dfrac{8}{s^2(s+2)}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$5e^{-3t}$$.

(b) 6 = 2 · 3, so 2 sin 3t.

(c) The bottom is (s + 3)(s − 2). The finger gives (−3 + 1)/(−5) = 0.4 at −3 and 3/5 = 0.6 at 2. So $$0.4e^{-3t} + 0.6e^{2t}$$.

(d) The bottom is (s + 1)² + 4. Write the top with s + 1: 2(s + 1) + 1. So $$e^{-t}\left(2\cos 2t + \tfrac12\sin 2t\right)$$.

(e) $$e^{-t}$$, two later: 0 up to t = 2, then $$e^{-(t-2)}$$.

(f) A/s² + B/s + C/(s + 2). The finger gives A = 8/2 = 4 and C = 8/4 = 2. For large s, s times the left side goes to 0, so B + C = 0 and B = −2. This is $$4t - 2 + 2e^{-2t}$$.

**Check.** (f) at t = 0: 0 − 2 + 2 = 0. The fraction falls like 1/s³, so it must start at 0, with the slope 0. And 4 − 4 = 0.

**Answer:** (a) $$5e^{-3t}$$. (b) 2 sin 3t. (c) $$0.4e^{-3t} + 0.6e^{2t}$$. (d) $$e^{-t}\left(2\cos 2t + \tfrac12\sin 2t\right)$$. (e) 0, then $$e^{-(t-2)}$$ from t = 2 on. (f) $$4t - 2 + 2e^{-2t}$$.

</details>

**3.** Solve with the transform.

- (a) y′ + 2y = 10, y(0) = 1
- (b) y″ + 4y′ + 3y = 0, y(0) = 2, y′(0) = 0
- (c) y″ + y = t, from rest at 0
- (d) y″ + 2y′ + 2y = a kick of size 1, from rest at 0

<details class="check" markdown="1">
<summary>Solution</summary>

(a) sY − 1 + 2Y = 10/s, so

$$Y = \frac{s+10}{s\,(s+2)} = \frac5s - \frac4{s+2}$$

and y = $$5 - 4e^{-2t}$$.

(b) s²Y − 2s + 4(sY − 2) + 3Y = 0, so

$$Y = \frac{2s+8}{(s+1)(s+3)} = \frac{3}{s+1} - \frac{1}{s+3}$$

and y = $$3e^{-t} - e^{-3t}$$.

(c) (s² + 1)Y = 1/s². The two factors s² and s² + 1 differ by 1, so the parts are easy: 1/s² − 1/(s² + 1). So y = t − sin t.

(d) Y = 1/((s + 1)² + 1), so y = $$e^{-t}\sin t$$.

**Check.** (c): y″ = sin t, and sin t + t − sin t = t. (b): the slope at 0 is −3 + 3 = 0. (d): the slope at 0 is 1, although the thing was at rest. That is what a kick of size 1 does here. It gives the speed 1 at once, and the place has had no time to change.

**Answer:** (a) $$5 - 4e^{-2t}$$. (b) $$3e^{-t} - e^{-3t}$$. (c) t − sin t. (d) $$e^{-t}\sin t$$.

</details>

**4.** Four things got a kick. The upper row shows their poles, the lower row what they did.

{% include figure.html name="lt-match" caption="Above: the poles of four transfer functions, 1 to 4. The marks are 1 apart. Below: four answers to a kick, A to D, for 8 seconds." %}

- (a) Which answer belongs to which map?
- (b) One of them does not come back to where it was. How do you see this in its map?
- (c) The poles of map 1 are at −0.3 ± 3i. After what time is its swing down to a tenth?
- (d) For which of the four would you say "the kick is forgotten first"?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Map 1 has a pair high up and close to the middle line. It swings quickly and fades slowly: C. Map 2 has a pair at −1 ± i. In half a swing, π seconds, it fades by the factor 23. So one sees hardly more than one arch: A. Map 3 has the poles −0.4 and −3. There is no swing, a quick rise and a slow way down: D. Map 4 has the poles 0 and −1. It rises and stays: B.

(b) By the pole at 0. Its part is $$e^{0\cdot t}$$ = 1, and that never fades. (Such a thing has no spring. A boat that gets a push drifts a little and stops somewhere else.)

(c) $$e^{-0.3t}$$ = 0.1 gives t = 2.303/0.3 = 7.7 seconds.

(d) The one whose slowest pole lies farthest to the left. That is map 2, with −1. Maps 1 and 3 have −0.3 and −0.4, and map 4 never forgets.

**Check.** Map 4 with nothing on top is 1/(s(s + 1)) = 1/s − 1/(s + 1). That is $$1 - e^{-t}$$. It rises and stays at 1.

**Answer:** (a) 1 C, 2 A, 3 D, 4 B. (b) It has a pole at 0. (c) 7.7 s. (d) Map 2.

</details>

**5.** True or false?

- (a) If all poles of H lie on the left, every kick is forgotten in the end.
- (b) F(0) is the final value of f.
- (c) Two equal followers in a row have H = 2/(s + 1).
- (d) After a long time a pole at −1 matters more than one at −100.
- (e) If F contains the factor $$e^{-2s}$$ and the rest is one of the lines of the dictionary, then f is 0 until t = 2.
- (f) Two things with the same poles answer a kick in the same way.
- (g) If y starts at 5, then sY(s) is near 5 for large s.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. Each part of the answer has a factor that fades.

(b) False. It is the *total* of f. The final value is sF(s) at s = 0, if there is one.

(c) False. In a row they multiply: 1/(s + 1)². Side by side they would give 2/(s + 1).

(d) True. $$e^{-100t}$$ is gone after a moment.

(e) True. It is a stream that begins 2 later.

(f) False. The top may be different. Then they have the same motions, but not the same amount of each.

(g) True. For large s no raise counts, only the start.

**Check.** (f): 1/((s + 1)(s + 2)) gives $$e^{-t} - e^{-2t}$$ and starts at 0. (s + 3)/((s + 1)(s + 2)) gives $$2e^{-t} - e^{-2t}$$ and starts at 1.

**Answer:** (a), (d), (e), (g) true. (b), (c), (f) false.

</details>

### In the wild

**6.** A gauge stands in a mountain stream. In three hours, one after the other, 1, 2 and 1 millimetres of rain fell. The gauge then showed, hour by hour, 2, 7, 9, 5, 1 and 0. (The usual flow is taken off, and the unit is a tenth of a cubic metre a second.) You want the answer of the stream to *one* millimetre in one hour.

- (a) Let x stand for "one hour later". Then the rain is 1 + 2x + x², and the flow is a polynomial too. Why is flow = rain · answer? Find the answer by long division.
- (b) Is the total right?
- (c) Tomorrow the forecast says 3, 0 and 2 millimetres. What will the gauge show?
- (d) The first reading was wrong. The gauge showed 2.2 instead of 2. Do the division again, for six hours. What happens?
- (e) On another day only two hours of rain are known, first 2 and then 1 millimetre. How does a wrong first reading go on there? Which kind of rain should one look for in the archive?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** This is the convolution in steps, and x is $$e^{-s}$$ for one hour. Lesson 11.3 would call it a generating function.

(a) A drop that falls in hour i and waits j hours passes in hour i + j, and $$x^i x^j = x^{i+j}$$. Now divide 2 + 7x + 9x² + 5x³ + x⁴ by 1 + 2x + x², beginning with the lowest power. The first number is 2. Take away 2 + 4x + 2x². Then 3x + 7x² + … is left, so the next number is 3. Take away 3x + 6x² + 3x³, and x² + 2x³ + x⁴ is left. That is exactly x² times the rain. The answer is 2, 3, 1.

(b) Rain 4, answer 6, flow 24. And 2 + 7 + 9 + 5 + 1 = 24.

(c) (3 + 2x²)(2 + 3x + x²) = 6 + 9x + 7x² + 6x³ + 2x⁴. So 6, 9, 7, 6, 2.

(d) Each new number is the flow, minus twice the last one, minus the one before:

$$2.2,\;\; 2.6,\;\; 1.6,\;\; -0.8,\;\; 1.0,\;\; -1.2$$

The right numbers are 2, 3, 1, 0, 0, 0. The errors are 0.2, −0.4, 0.6, −0.8, 1.0, −1.2. *They grow with every hour.* A gauge that is wrong by a tenth of its value makes the answer nonsense.

(e) With the rain 2 + x each new number is (flow − last number)/2. An error of 0.2 in the first reading gives 0.1, then −0.05, 0.025, −0.0125. It dies out. So one should look for a rain *that begins with its heaviest hour and only gets weaker after that*. (A heavy first hour alone is not enough. With 10, 9, 0 and 9 millimetres the errors grow again.) In the record of part (a) the heaviest hour came second.

**Check.** 1/(1 + x)² = 1 − 2x + 3x² − 4x³ + …. Times 0.2 these are the errors of (d). The zero of 1 + x is at −1, and the series does not converge there. The zero of 2 + x lies at −2, farther out.

**Answer:** (a) 2, 3, 1. (b) Yes, 4 · 6 = 24. (c) 6, 9, 7, 6, 2. (d) 2.2, 2.6, 1.6, −0.8, 1.0, −1.2: the errors grow. (e) It dies out. The heaviest hour should come first, and then the rain should only get weaker.

</details>

**7.** An application goes through three offices, one after the other. It lies there for 2, 3 and 5 days on the average. The times are independent of each other. Each of them is a clock without memory (lesson 14.6): however long the application has already waited in an office, the rest of the wait there is on the average as long as for a new one.

- (a) A clock without memory with the mean a has the transform 1/(1 + as). Show it. What is the transform of the whole time T?
- (b) Read off the mean of T. (Multiply out only up to the first power of s.)
- (c) Take the fraction apart, and find the chance that T is longer than t.
- (d) You have a flight in 20 days. How large is the risk?
- (e) There is money for one more person, who makes one of the offices twice as quick. Compare the three choices for the 20 days.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The time of the whole is a sum of times. Times add, so transforms multiply.

(a) The density is $$\tfrac1a e^{-t/a}$$. Its transform is

$$\frac1a\cdot\frac{1}{s+1/a} = \frac{1}{1+as}$$

So F(s) = 1/((1 + 2s)(1 + 3s)(1 + 5s)).

(b) $$e^{-sT}$$ is nearly 1 − sT for small s. So F(s) begins with 1 − s · (mean of T). The bottom begins with 1 + (2 + 3 + 5)s. The mean is 10 days.

(c) A part C/(1 + as) belongs to the density $$\tfrac Ca e^{-t/a}$$, and beyond t it has the area $$C\,e^{-t/a}$$. The finger gives

$$\begin{aligned} s=-\tfrac15:&\quad C = \frac{1}{0.6\cdot0.4} = 4.167 \\[4pt] s=-\tfrac13:&\quad C = \frac{1}{\tfrac13\cdot\left(-\tfrac23\right)} = -4.5 \\[4pt] s=-\tfrac12:&\quad C = \frac{1}{(-0.5)(-1.5)} = 1.333 \end{aligned}$$

So the chance of more than t days is

$$4.167\,e^{-t/5} - 4.5\,e^{-t/3} + 1.333\,e^{-t/2}$$

(d) 0.0763 − 0.0057 + 0.0001 = 0.071. About 7 per cent.

(e) The same calculation with one mean halved:

| means | mean of T | beyond 20 days |
| --- | --- | --- |
| 2, 3, 5 | 10 | 7.1 % |
| **1**, 3, 5 | 9 | 5.4 % |
| 2, **1.5**, 5 | 8.5 | 4.3 % |
| 2, 3, **2.5** | 7.5 | 1.5 % |

*The slowest office makes the long waits.* In (d) nearly everything comes from its term.

**Check.** At t = 0 the chance must be 1: 4.167 − 4.5 + 1.333 = 1.

**Answer:** (a) 1/((1 + 2s)(1 + 3s)(1 + 5s)). (b) 10 days. (c) See above. (d) 7 per cent. (e) 5.4, 4.3 and 1.5 per cent. Help the slowest office.

</details>

**8.** A choir was recorded in a stone hall. The walls repeat every sound after T = 0.3 seconds with 0.6 of its strength, then again after 0.6 seconds with 0.36, and so on. The recording is

$$\begin{aligned} y(t) = x(t) &+ 0.6\,x(t-T) \\[4pt] &+ 0.36\,x(t-2T) + \dots \end{aligned}$$

You want x, the choir without the hall.

- (a) Find H(s). It is a series that you can sum.
- (b) Find 1/H, and read it as an instruction. How many echoes must be taken away?
- (c) Try the instruction on a single clap.
- (d) The strength was measured badly, and somebody uses 0.5. What is left of the hall?
- (e) Another recording has only *one* echo, of strength 0.6. What does 1/H say now? And what if this echo is stronger than the sound itself, 1.25, because the microphone stood close to the wall?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "The same, later" is a factor $$e^{-sT}$$. Echoes of echoes are its powers. It is a geometric series (lesson 5.4).

(a) With q = $$0.6\,e^{-sT}$$ the sum 1 + q + q² + … is

$$H(s) = \frac{1}{1-0.6\,e^{-sT}}$$

(b) 1/H = 1 − $$0.6\,e^{-sT}$$. As an instruction: x(t) = y(t) − 0.6 y(t − T). *One* subtraction takes away *all* the echoes. (Take the recording, delay it by 0.3 seconds, make it quieter, and subtract.)

(c) The clap is recorded as 1, 0.6, 0.36, 0.216, …. The delayed copy times 0.6 is 0, 0.6, 0.36, 0.216, …. The difference is 1, 0, 0, 0, ….

(d) 1, 0.6 − 0.5 = 0.1, 0.36 − 0.3 = 0.06, 0.216 − 0.18 = 0.036. The hall is still there, six times as quiet.

(e) Now H = 1 + $$0.6\,e^{-sT}$$, and 1/H is an infinite series, 1 − 0.6 later + 0.36 twice later − …. It is easier as a rule that uses its own result: x(t) = y(t) − 0.6 x(t − T). With 1.25 the same rule is still right on paper. But each error in x is handed on 1.25 times as large, with the other sign. After 3 seconds a click is 9 times as loud as it was. The poles of 1/H are where $$e^{-sT}$$ = −0.8, and that is on the right side of the map.

**Check.** $$1.25^{10}$$ = 9.3, and in 3 seconds there are ten steps.

**Answer:** (a) 1/(1 − 0.6$$e^{-sT}$$). (b) x(t) = y(t) − 0.6 y(t − T), one subtraction. (c) 1, 0, 0, …. (d) 1, 0.1, 0.06, 0.036, …. (e) An infinite series, or x(t) = y(t) − 0.6 x(t − T). With 1.25 every error grows.

</details>

**9.** In the steam boiler of a small power station the water must neither get too high nor too low. Somebody watches the glass and sets the pump. One day the pump is set one notch higher, and the level is written down. It follows

$$y = 5\left(1-e^{-t/10}\right) - 3\left(1-e^{-t/2}\right)$$

with y in centimetres and t in minutes. The first part is the water that comes in. The second part comes from the steam bubbles in the boiling water: cold water makes them shrink.

- (a) What does the level do at the start? When is it lowest, and how low? When is it back at 0, and where does it end?
- (b) Find H(s) for one notch as the push. Where are its poles, and where is its top zero?
- (c) The person at the glass is keen. For each centimetre that is missing the pump goes up by K notches at once. Then the poles of the whole are where 1 + K · H(s) = 0. For which K does the level settle?
- (d) What does the person see with K = 1? What would you say to them?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A quick part in the wrong direction and a slow part in the right one.

(a) The slope at 0 is 5/10 − 3/2 = −1. *More water, and the level sinks,* at first at the rate of a centimetre a minute. It is lowest where the two slopes cancel:

$$0.5\,e^{-t/10} = 1.5\,e^{-t/2}$$

So $$e^{0.4t}$$ = 3 and t = 2.75 minutes. There y = 5 · 0.2402 − 3 · 0.7468 = −1.04 centimetres. At t = 9 it is 2.967 − 2.967 = 0. It ends at 5 − 3 = 2.

{% include figure.html name="lt-boiler" caption="The level after the pump was set higher." %}

(b) A push that stays has the transform 1/s, so H = sY:

$$\begin{aligned} H &= \frac{5}{1+10s} - \frac{3}{1+2s} \\[4pt] &= \frac{2-20s}{(1+10s)(1+2s)} \end{aligned}$$

The poles are −0.1 and −0.5, both on the left. The top is zero at s = +0.1, *on the right*. That is the mark of a thing that first goes the wrong way.

(c) First, where the condition comes from. As in Example 3, Y = H · K(W − Y). Solve for Y, and 1 + K · H stands in the bottom. Multiply 1 + K · H = 0 by the bottom of H. Then (1 + 10s)(1 + 2s) + K(2 − 20s) = 0, and this is

$$20s^2 + (12-20K)\,s + (1+2K) = 0$$

By lesson 15.3 both zeros are on the left when all three numbers have the same sign. So K must be below 0.6.

(d) For K = 1: 20s² − 8s + 3 = 0, with s = 0.2 ± 0.33i. The level swings with a period of 2π/0.33 = 19 minutes, and from one swing to the next it grows about 45 times. That is, it runs dry or over in the first swing. The person sees the water sink, opens the pump further, and it sinks more. *"Set it once, then look at the clock and not at the glass for ten minutes."*

**Check.** With K = 0.6 the middle term is 0, and 20s² + 2.2 = 0. The poles are on the line itself, at ±0.33i.

**Answer:** (a) It sinks at 1 cm a minute, is lowest at 2.75 min with −1.04 cm, is back at 9 min and ends at +2 cm. (b) (2 − 20s)/((1 + 10s)(1 + 2s)), poles −0.1 and −0.5, top zero at +0.1. (c) K < 0.6. (d) Swings of 19 minutes that grow 45 times. Wait.

</details>

**10.** A hotel chain fits 1,000 doors with electronic locks. Each has a battery. A battery is first *fresh* and then *weak*, and each of the two states lasts 2 years on the average, like a clock without memory. An empty battery is replaced at once. The first 1,000 are not counted. How many new batteries are needed in the first year, in the second, and so on?

- (a) What is the transform of the life of one battery?
- (b) The time of the n-th replacement is the sum of n lives. Let m(t) be the mean number of replacements up to the time t. Show that its transform is

  M(s) = (F + F² + F³ + …)/s, and that this is 1/(4s²(s + 1)).

- (c) Find m(t).
- (d) How many batteries for 1,000 locks in each of the first four years? How many a year in the long run?
- (e) After the first year the purchasing office writes: "We needed 92. Let us order 100 a year." What do you answer? When would the first year be a good guide?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Lives one after the other: times add. "Up to the time t" is a switch that stays on: a factor 1/s.

(a) Two states in a row, each 1/(1 + 2s). So F = 1/(1 + 2s)². The mean is 4 years.

(b) The chance that the n-th replacement has happened by the time t has the transform Fⁿ/s: the density adds up, and adding up is a division by s. The mean number is the sum of these chances. The geometric series gives F/(1 − F), and

$$\frac{F}{1-F} = \frac{1}{(1+2s)^2-1} = \frac{1}{4s\,(s+1)}$$

Divide by s.

(c) 1/(s²(s + 1)) is 1/s² − 1/s + 1/(s + 1). So

$$m(t) = \frac{t-1+e^{-t}}{4}$$

(d) m(1) = 0.0920, m(2) = 0.2838, m(3) = 0.5124, m(4) = 0.7546. The differences for 1,000 locks are 92, 192, 229 and 242. In the long run it is ¼ a year for each lock: 250.

(e) "The batteries are all young. Next year we need twice as many, and in the end 250 a year." In the first year few batteries can have gone through *both* states. The first year would be a good guide if the batteries did not age at all, that is, with one state of 4 years on the average. Then it would be 250 from the first year on.

**Check.** For small t, m is nearly t²/8. In half a year this is 0.031, and the formula gives (−0.5 + 0.6065)/4 = 0.027. The number starts with the slope 0, as it must with new batteries.

**Answer:** (a) 1/(1 + 2s)². (b) See above. (c) (t − 1 + $$e^{-t}$$)/4. (d) 92, 192, 229, 242, then 250 a year. (e) The number will nearly triple. The first year is a guide only if batteries do not age.

</details>

### Stretch

**11.** Lesson 10.10 said that the whole area under (sin t)/t is π/2, but it did not say why.

- (a) Let G be the transform of f(t)/t. Show that G(s) is the area under F from s to infinity. (Write F(u) as an integral and change the order.)
- (b) Find the transform of (sin t)/t.
- (c) Let s go to 0. Why is this allowed here, although the area of $$\lvert\sin t\rvert$$/t has no end?
- (d) With the same rule find the area of $$\dfrac{e^{-t}-e^{-3t}}{t}$$ from 0 to infinity.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Sum the weights $$e^{-ut}$$ over all u from s on:

$$\int_s^\infty e^{-ut}\,du = \frac{e^{-st}}{t}$$

So ∫ F(u) du from s to infinity is

$$\begin{aligned} &\int_0^\infty f(t)\left(\int_s^\infty e^{-ut}\,du\right)dt \\[4pt] &= \int_0^\infty \frac{f(t)}{t}\,e^{-st}\,dt \end{aligned}$$

(b) For the sine F(u) = 1/(u² + 1), with the antiderivative arctan u. So G(s) = π/2 − arctan s.

(c) For s = 0 this gives π/2. Is the area at s = 0 the limit of the areas for small s? The arches take turns in sign and get smaller. So by lesson 11.2 what lies behind the first N arches is never more than the next arch, and that is less than 1/N *for every s, also for s = 0*. The first N arches are a finite stretch, and there the weight goes to 1 everywhere. So the difference can be made as small as one likes, first by N and then by s.

(d) The transforms are 1/(u + 1) and 1/(u + 3). From s = 0 on, the area under the difference is

$$\Big[\ln\frac{u+1}{u+3}\Big]_0^\infty = 0-\ln\tfrac13 = \ln 3$$

**Check.** (b) for large s: π/2 − arctan s is nearly 1/s. And (sin t)/t starts at 1, so by the rule for the start it must be so.

**Answer:** (a) See above. (b) π/2 − arctan s. (c) The rest is below 1/N for all s at once. (d) ln 3.

</details>

**12.** A skate park wants a ramp with a strange property: *from wherever you let a ball go, it takes the same time to the bottom.* Niels Henrik Abel asked in 1823 how to find such curves. There is no friction, and we forget that the ball rolls.

- (a) The ball starts at the height y. At the height u it has the speed √(2g(y − u)), as on the slides in the mixed practice of Stage 10. Let f(u) du be the length of the ramp between the heights u and u + du. Write the time T(y) as an integral. Where have you seen its form?
- (b) By lesson 10.14 the transform of $$t^{-1/2}$$ is $$\sqrt{\pi/s}$$. Transform the equation with y in the place of t, for a constant T, and find f.
- (c) Find the length ℓ of the ramp from the bottom to the height y, and write y as a function of ℓ. Which law does the ball obey along the ramp?
- (d) T shall be 1 second. How long is the ramp from a height of 1 metre? How high can the ramp be at all?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Time is length divided by speed:

$$T(y) = \int_0^y \frac{f(u)}{\sqrt{2g\,(y-u)}}\,du$$

It has the form of the brook. The "rain" is f, and the "answer" is $$1/\sqrt{2g\,t}$$ at t = y − u. The unknown stands under the integral, but in the transform it is only a factor.

(b) T is constant, so its transform is T/s. The product rule gives

$$\begin{aligned} \frac Ts &= F(s)\cdot\frac{1}{\sqrt{2g}}\sqrt{\frac{\pi}{s}} \\[4pt] F(s) &= \frac{T\sqrt{2g}}{\pi}\cdot\sqrt{\frac{\pi}{s}} \end{aligned}$$

(In the second line 1/√π was written as √π/π, so that the dictionary fits.) So

$$f(u) = \frac{C}{\sqrt u} \qquad C = \frac{T\sqrt{2g}}{\pi}$$

(c) ℓ = 2C√y, so y = ℓ²/(4C²). *The height grows with the square of the length along the ramp.* The energy of height is then like that of a spring. The pull along the ramp is g times the slope dy/dℓ, so

$$\ell'' = -\frac{g}{2C^2}\,\ell$$

That is the pure swing of lesson 15.3, and there the pace does not depend on the size. That is why it works.

(d) C = √19.62/π = 1.410. From 1 metre the ramp is 2C = 2.82 metres long. The slope dy/dℓ = ℓ/(2C²) is the sine of an angle, so it cannot be more than 1. This gives ℓ = 2C² and y = C² = 1.99 metres. There the ramp is vertical. (It is a curve that you know: the path of a point on a rolling wheel, turned over, with the radius C²/2 = 0.99 metres. The quickest of the three slides in Stage 10 had the same shape.)

{% include figure.html name="lt-ramp" caption="The ramp for one second, and three balls that arrive together. The dots show them every quarter of a second." %}

**Check.** The pace is ω = √(g/(2C²)) = π/(2T), so a quarter of a swing takes exactly T.

**Answer:** (a) $$\int_0^y f(u)/\sqrt{2g(y-u)}\,du$$, a convolution. (b) C/√u with C = T√(2g)/π. (c) y = ℓ²/(4C²), a pure swing. (d) 2.82 m, and at most 1.99 m high.

</details>

**13.** A piece of news goes through n stations. Each is a follower with the clock 1/n, so that all together they are late by 1.

- (a) What is H(s)? What does it become when n grows without limit?
- (b) What does this limit do to a signal? Where are its poles?
- (c) The answer h to a kick is the density of a sum of n waiting times. Find its mean and its spread.
- (d) A signal is switched on at the time 0. How long does the end of the chain need to come from 10 to 90 per cent? Use the bell curve, where this is 2.56 spreads. Compare with the exact values 2.20 for n = 1, 0.80 for n = 10 and 0.256 for n = 100.
- (e) Somebody says: "Every part of the chain smears the signal. So a long chain smears more than a short one." What is right, and what is wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A follower with the clock τ has 1/(1 + τs). So

$$H(s) = \frac{1}{(1+s/n)^n} \;\longrightarrow\; e^{-s}$$

by the limit of lesson 4.2.

(b) It delays by exactly 1 and changes nothing else. For each n all poles sit at −n. They move away to the left, and $$e^{-s}$$ has none left. A pure delay is no longer a differential equation with finitely many terms.

(c) Each waiting time has the mean 1/n and the spread 1/n (lesson 14.6). Means add, squares of spreads add (lesson 14.5). So the mean is 1 and the spread is √(n/n²) = 1/√n.

(d) 2.56/√n gives 2.56, 0.81 and 0.256. For n = 1 it is wrong by a sixth, for n = 10 by one or two per cent. By the central limit theorem (lesson 14.10) the density becomes a bell.

{% include figure.html name="lt-chain" caption="The end of the chain after the signal is switched on at 0, for 1, 4, 20 and 100 stations." %}

(e) With *the same* parts it is right: n parts with the clock τ have the spread τ√n, and that grows. But their delay is nτ, and it grows faster. *In comparison with the delay a long chain is sharper.* And if the total delay is fixed, more and quicker parts make the signal sharper.

**Check.** For n = 1 the time from 10 to 90 per cent is ln 9 = 2.197, as for every follower.

**Answer:** (a) 1/(1 + s/n)ⁿ, and $$e^{-s}$$ in the limit. (b) A pure delay by 1, without poles. (c) 1 and 1/√n. (d) 2.56/√n: 2.56, 0.81, 0.256. (e) The smear grows like √n, but the delay like n.

</details>

## In a paper

W. C. Elmore, "The Transient Response of Damped Linear Networks with Particular Regard to Wideband Amplifiers", Journal of Applied Physics 19, January 1948. The author had worked at Los Alamos. There one counted atomic particles, and each of them gave a tiny electric pulse. To see it, one needed amplifiers with many tubes in a row. But each stage makes a pulse later and blunter.

**The task.** An engineer wants to know two things about an amplifier: how *late* the signal comes out, and how *long* it takes to rise. In the laboratory one switches a voltage on and looks at the curve e(t) that comes out. The delay is the time until it has half its final height. The rise time is the time from 10 to 90 per cent. That is easy to measure. But to *calculate* it, one must find all poles, take the fraction apart, and then search for the times. For every new design one starts again. Elmore calls this "a formidable undertaking".

**The idea.** Ask a slightly different question, one that the transform can answer at once. The slope e′(t) of the curve is the answer to a kick. It is a hump with the area 1. So treat it like a density:

- the **delay** $$T_{D}$$ is the *mean* of the hump,
- the **rise time** $$T_{R}$$ is √(2π) times its *spread*.

(Why √(2π)? A bell with the spread σ has the height 1/(σ√(2π)). If a curve rises with this steepest slope all the way from 0 to 1, it needs the time σ√(2π).)

And mean and spread stand in H(s), right at the beginning. Write the weight as $$e^{-st} = 1 - st + \tfrac12s^2t^2 - \dots$$ and integrate:

$$H(s) = 1 - s\,T_D + \frac{s^2}{2}\left(T_D^2+\frac{T_R^2}{2\pi}\right) - \dots$$

*So expand the fraction for small s, and read off two numbers.* No pole is needed, and nothing is solved. A small s sees the whole of the hump (Step 2).

{% include figure.html name="lt-elmore" caption="Two equal stages. Above: the answer to a switch. Below: its slope, the answer to a kick. The delay is the mean of the hump, the rise time is 2.5 times its spread." %}

**Count along.** The simplest stage is a follower. With its clock as the unit of time

$$\frac{1}{1+s} = 1 - s + s^2 - \dots$$

So $$T_{D}$$ = 1. From ½(1 + spread²) = 1 the spread is 1, and $$T_{R}$$ = 2.51.

Now the trick of the trade. One adds a small coil of the right size to the stage, and

$$H = \frac{1+s/4}{(1+s/2)^2}$$

With 1/(1 + x)² = 1 − 2x + 3x² − … the bottom gives 1 − s + ¾s². Times the top:

$$H = 1 - \tfrac34 s + \tfrac12 s^2 - \dots$$

So $$T_{D}$$ = ¾. The spread² is 1 − 9/16 = 7/16, and $$T_{R}$$ = 2.507 · 0.661 = 1.66. The stage is 1.51 times as quick, for the price of a coil. These are the numbers of the paper.

**Work it.**

- (a) Three stages stand in a row. Multiply three such series up to s², and show: delays add, and *squares* of rise times add. What comes out for followers with the clocks 2, 3 and 6 nanoseconds?
- (b) An amplifier has to amplify 1,000 times. One takes n equal stages. The rise time of a stage is proportional to its amplification. Which n gives the shortest rise time? How large is then the amplification of each stage?
- (c) Compare n = 3, 6 and 14. What would you build?
- (d) Test the new definitions on the single follower: when has it half its height, and how long does it need from 10 to 90 per cent?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) In the product the terms with s add: the delays. For the squares it is quicker to use what we know. The hump of a chain is the convolution of the humps, that is, the density of a sum of independent times. Means add, and squares of spreads add (lesson 14.5). So the delay is 2 + 3 + 6 = 11 nanoseconds. The spread is √(4 + 9 + 36) = 7, and $$T_{R}$$ = 2.507 · 7 = 17.5 nanoseconds. *Nearly all of it is made by the slowest stage.*

(b) Each stage amplifies $$1000^{1/n}$$ times, so T = a√n · $$1000^{1/n}$$. Take the logarithm: ½ ln n + (ln 1000)/n. The slope is 1/(2n) − (ln 1000)/n², and it is zero for

$$n = 2\ln 1000 = 13.8$$

Then each stage amplifies $$e^{1/2}$$ = 1.65 times, *whatever the total is*.

(c) In units of a: n = 3 gives √3 · 10 = 17.3. n = 6 gives √6 · 3.162 = 7.7. n = 14 gives √14 · 1.638 = 6.1. The best amplifier needs more than twice as many tubes as the second one, and is only a fifth quicker. The bottom of the valley is flat. Six or seven stages are a good compromise.

(d) Half: ln 2 = 0.693, and $$T_{D}$$ says 1. From 10 to 90 per cent: ln 9 = 2.197, and $$T_{R}$$ says 2.51.

</details>

**What came out.** For an amplifier with ten stages one now adds ten numbers, and ten squares. Even someone who cannot solve a single differential equation can compare designs. In a footnote the author says that others told him of a relative of his method in statistics. It is the one of lessons 14.5 and 14.9, with a sum of random times. *One tool, with two names, in two buildings.* Since the 1980s his mean has had a second life. A wire on a computer chip is a long chain of small resistances and capacitances, and there are millions of them. Programs that check whether all signals arrive in time estimate the delay with this formula, and there it is called the *Elmore delay*.

**Read closely.** Three things.

*First*, a number that one can test. The paper says: "It is found in most instances that rise times computed from Eq. (5) differ by less than ten percent from the rise times defined earlier". Equation (5) is $$T_{R}$$. In (d) you have the simplest stage of all, and it differs by 14 per cent from the time between 10 and 90 per cent. With the other definition of the paper, the slope at half height, one gets 2, and $$T_{R}$$ is even 25 per cent more. For two equal stages it is 6 per cent, for four 2 per cent. So the sentence is right for *chains*, where the hump looks like a bell. The example with which the paper begins is one of the exceptions. *"In most instances" is a reason to try the first instance yourself.*

*Second*, what is obvious. About the sum of the delays the paper says that it "is intuitively obvious, since it is to be expected that the total delay is the sum of the delays of the individual stages". Is it? Take the old definition, the time to half height. One follower needs 0.693, and two in a row need 1.678. That is not twice 0.693. *The delays add because the delay was defined as a mean.* A good definition is one for which the obvious thing is true.

*Third*, the border. The author warns that the new definition "becomes meaningless" if the curve overshoots. How meaningless? Take a stage that swings a little, 1/(1 + as + s²). Its series is 1 − as + (a² − 1)s² − …, so the spread² is 2(a² − 1) − a² = a² − 2. For a below 1.41 it is *negative*, and the rise time would be the root of a negative number. The hump then goes below zero, and it is no density any more. A formula that gives nonsense so loudly is a friendly one. For a = 1.5 the curve also overshoots, by 3 per cent, and $$T_{R}$$ is 1.25 instead of about 2.3. *That is the dangerous case: it is wrong, and it looks fine.*

**Four things for a reader.**

1. If a quantity is hard to calculate, look for a relative that is easy. Then say how far the two are apart.
2. Two terms of a series near s = 0 know the total, the mean and the spread. For many decisions this is enough.
3. Test every "less than ten per cent" on the simplest example in the paper.
4. When something is called obvious, find out for which definition it is true.

## In code

Optional. Nothing later depends on it.

Can one read a transform backwards with numbers only, without partial fractions? `back` does it with a rule that Harald Stehfest published in 1970. To find f(t) it looks at F in twelve real points and adds the values with fixed weights.

```python
from math import exp, factorial, log


def weights(n):
    """The weights of Stehfest's rule (1970) for reading F(s) backwards."""
    half, out = n // 2, []
    for i in range(1, n + 1):
        total = 0
        for k in range((i + 1) // 2, min(i, half) + 1):
            total += (k**half * factorial(2 * k)
                      / (factorial(half - k) * factorial(k)
                         * factorial(k - 1) * factorial(i - k)
                         * factorial(2 * k - i)))
        out.append((-1) ** (half + i) * total)
    return out


def back(transform, t, n=12):
    """f(t), from the values of its transform at n real numbers s."""
    if t <= 0:
        return 0.0
    a = log(2) / t
    return a * sum(w * transform((i + 1) * a)
                   for i, w in enumerate(weights(n)))


def steady(s):
    """The brook in rain that never ends."""
    return 2.3148 / (s * (s + 1) ** 2)


def storm(s):
    """The brook in three days of rain."""
    return (1 - exp(-3 * s)) * steady(s)


def flow(t):
    """The same storm by the formula of Example 1."""
    def g(u):
        return 1 - (1 + u) * exp(-u) if u > 0 else 0.0
    return 2.3148 * (g(t) - g(t - 3))


if __name__ == "__main__":
    print("day   formula   read back   switch by hand")
    for t in (0.5, 1, 2, 3, 4, 5, 6):
        twice = back(steady, t) - back(steady, t - 3)
        print(f"{t:3}   {flow(t):7.4f}   {back(storm, t):9.4f}"
              f"   {twice:14.4f}")
    largest = max(weights(12), key=abs)
    print(f"largest weight: {largest:,.0f}")
```

It prints:

```text
day   formula   read back   switch by hand
0.5    0.2088      0.2087           0.2088
  1    0.6117      0.6158           0.6117
  2    1.3750      1.3944           1.3753
  3    1.8538      1.8143           1.8532
  4    1.4911      1.4457           1.4899
  5    0.8462      0.8881           0.8453
  6    0.4208      0.4695           0.4220
largest weight: -8,005,336
```

If the whole storm is put in, the result is wrong by up to 12 per cent. The rain stops suddenly, and that makes a corner in the slope. The rule can only make smooth curves. But if we do the switch by hand, as in Example 1, and let the rule read only the smooth part, then the errors stay below half a per cent. *The machine is good at what is smooth. The switch is your part.*

**Your turn.** The weights reach 8 million, with alternating signs. What does that do? Try the rule on the cosine, for t = 1, 2, 3, 6 and 10. Then pretend that F comes from measurements: round its values to 9, 7 and 5 digits before you use them.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
from math import cos


def rounded(transform, digits):
    """The same transform, but known to a few digits only."""
    return lambda s: float(f"{transform(s):.{digits - 1}e}")


def swing(s):
    return s / (s * s + 1)


print("  t    cos t   read back")
for t in (1, 2, 3, 6, 10):
    print(f"{t:3}   {cos(t):6.3f}   {back(swing, t):9.3f}")
print("day   formula   9 digits   7 digits   5 digits")
for t in (1, 2, 3):
    row = [back(rounded(steady, d), t) for d in (9, 7, 5)]
    print(f"{t:3}   {flow(t):7.3f}"
          + "".join(f"   {value:8.3f}" for value in row))
```

It prints:

```text
  t    cos t   read back
  1    0.540       0.540
  2   -0.416      -0.418
  3   -0.990      -1.062
  6    0.960       0.473
 10   -0.839      -0.088
day   formula   9 digits   7 digits   5 digits
  1     0.612      0.612      0.603     -0.189
  2     1.375      1.376      1.369      1.279
  3     1.854      1.852      1.778     -6.779
```

The cosine is good up to t = 2, and at 10 nothing is left of it. For real s the weight $$e^{-st}$$ averages over all swings, and what has been averaged away cannot be brought back. And with 5 digits the brook runs backwards. An error of a hundred-thousandth times 8 million is 80. *Different functions have different transforms, but the difference may stand in the ninth digit.* That is why one reads backwards with a table and with poles, and not from measured values. (There are better rules. They use complex s, and Stage 17 shows why this helps.)

</details>
