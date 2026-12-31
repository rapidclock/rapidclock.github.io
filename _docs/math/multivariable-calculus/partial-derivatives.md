---
title: "Partial Derivatives"
description: "A grower has one euro left. More light for the tomatoes, or more carbon dioxide? You learn to change one letter while the others wait, to say what the rate means and what it does not, and to measure whether two causes help or hinder each other. With that you compare a warmer jumper with a thicker wall, find out how two people get different answers to the same question about a tank, and follow the summer down into a cellar where it arrives at Christmas. In the paper two economists make a bet that cannot lose for a moment."
level: Advanced
time: 4 h
math: true
prereqs:
  - /math/multivariable-calculus/functions-of-several-variables/
  - /math/differential-calculus/linear-approximation-and-error-propagation/
  - /math/differential-calculus/the-mean-value-theorem/
next:
  - /math/multivariable-calculus/gradient-and-directional-derivatives/
---

## The problem

Tomatoes in a greenhouse live on light and on carbon dioxide. The grower can buy both: lamps, and gas from a bottle. How fast the plants grow follows a simple rule that fits many plants fairly well. Measure the light L in units of 100 (a dark winter day has about 1, a bright summer day about 12) and the carbon dioxide C in units of 100 parts per million (the air outside has about 4). Then the growth is, in suitable units,

$$P(L, C) = 60 \cdot \frac{L}{L + 4} \cdot \frac{C}{C + 4}$$

It is a grey day in January: L = 1 and C = 4, and so P = 60 · 0.2 · 0.5 = 6.

A neighbour stops by. "Buy carbon dioxide," says the neighbour. "In July I measured it. Nothing helps so much. Light does next to nothing."

A unit of light costs four times as much as a unit of carbon dioxide. There is money for one of the two.

**Is the neighbour right? What does "nothing helps so much" even mean, when the growth depends on two things at once? And what happens if one buys a little of both?**

## Building the idea

### Step 1: Change one, hold the other

The growth depends on two letters. A question about change must say which letter changes. So take a slice, as in the last lesson. Hold C at 4. Then P = 30 · L/(L + 4), an ordinary function of L, and it has an ordinary slope.

This slope is the **partial derivative** of P with respect to L. It is written with a round ∂:

$$\frac{\partial P}{\partial L}(L, C) = \lim_{h \to 0} \frac{P(L + h, C) - P(L, C)}{h}$$

You met it in lessons 9.3 and 9.8. The round ∂ says one thing only: *the other letters are held still.* Papers write the same thing in several ways, and you should be able to read them all:

$$\frac{\partial P}{\partial L}, \qquad P_L, \qquad \partial_L P, \qquad P_1$$

The last one means "with respect to the first input". The paper at the end of this page uses it.

### Step 2: The rule is no new rule

To find a partial derivative, treat every other letter as if it were a number, and differentiate as in Stage 9. Nothing else.

For f(x, y) = x³y² + 5x + sin y:

$$\begin{aligned} \frac{\partial f}{\partial x} &= 3x^2y^2 + 5 \\[4pt] \frac{\partial f}{\partial y} &= 2x^3y + \cos y \end{aligned}$$

In the first line y² is a factor that stays, like the 7 in 7x³, and sin y is a constant, so its derivative is 0. In the second line x³ is the factor, and 5x is the constant.

*If you are unsure, write a 7 in place of the letter that waits*, differentiate, and then put the letter back.

For the greenhouse the quotient rule gives the derivative of L/(L + 4), which is 4/(L + 4)²:

$$\begin{aligned} \frac{\partial P}{\partial L} &= \frac{60 \cdot 4}{(L + 4)^2} \cdot \frac{C}{C + 4} \\[6pt] \frac{\partial P}{\partial C} &= \frac{L}{L + 4} \cdot \frac{60 \cdot 4}{(C + 4)^2} \end{aligned}$$

Both rates still contain *both* letters. That is the heart of the matter: what one more unit of light brings depends on the light that is there, and on the carbon dioxide too.

### Step 3: Answer the grower

Put in January and July. The last two columns say what one more unit brings:

| | L | C | light | carbon dioxide |
| --- | --- | --- | --- | --- |
| January | 1 | 4 | 4.80 | 0.75 |
| July | 12 | 4 | 0.47 | 2.81 |

In July the neighbour was right. The plants had more light than they could use, and carbon dioxide was short. In January it is the other way round.

Now the price. A unit of light costs four times as much, so for the same money you get a quarter of it: 4.80 : 4 = 1.20 against 0.75. In January the grower should buy light. In July 0.47 : 4 = 0.12 against 2.81, and nobody should buy light.

{% include figure.html name="pd-slices" caption="Left: growth against light, for the air outside and for three times as much carbon dioxide. Right: growth against carbon dioxide, for January and July. The short straight pieces are the slopes at the points of the table." %}

*A partial derivative is a statement about one place.* Whoever says "carbon dioxide brings most" without saying where, has said nothing.

Take the units along, too. The first rate is growth per unit of light, the second is growth per unit of carbon dioxide. You cannot say that 4.80 is more than 0.75 before both are put on one scale, here with the price.

### Step 4: Read it from a map

On a contour map you can see both rates without a formula. Stand at a point and go straight to the right, until you meet the next line. On this map the lines are 2 units of growth apart. From January it is 0.45 to the next line on the right, so the rate is about 2 : 0.45 = 4.4. Straight up it is 4 to the next line, and the rate is about 2 : 4 = 0.5. (At the start the true rates are 4.80 and 0.75. They fade on the way.)

{% include figure.html name="pd-map" caption="Lines of equal growth, 2 units apart. From January the next line is close on the right and far away upwards. From July it is the other way round." %}

*Lines that stand upright mean that only the horizontal letter counts, lines that lie flat that only the vertical one does.* On this map the lines are upright on the left, where light is short, and flat at the bottom, where carbon dioxide is short.

### Step 5: Do the two help each other?

What is one more unit of light worth, if there is more carbon dioxide in the air? Measure on the four corners of a small rectangle:

| | C = 4 | C = 5 |
| --- | --- | --- |
| L = 1 | 6.00 | 6.67 |
| L = 2 | 10.00 | 11.11 |

With C = 4 the light brings 4.00. With C = 5 it brings 4.44. *The carbon dioxide makes the light more useful, by 0.44.* Ask the other way round: more carbon dioxide brings 0.67 at L = 1 and 1.11 at L = 2. The light makes the carbon dioxide more useful, by 0.44 as well. The same number.

That is no accident. Both times you have calculated

$$11.11 - 10.00 - 6.67 + 6.00 = 0.44$$

the corner where both letters are large, plus the corner where both are small, minus the two others. (Begin with the wrong pair, and the sign is turned round.) In Problem 13 of the last lesson this combination was the test for whether two influences simply add up. Now make the rectangle smaller and smaller, and divide by its two sides. What you get is a second derivative: differentiate with respect to one letter, and then with respect to the other. It is called the **mixed partial derivative**:

$$\frac{\partial^2 P}{\partial C\,\partial L} = \frac{\partial}{\partial C}\left(\frac{\partial P}{\partial L}\right) = P_{LC}$$

For the greenhouse

$$P_{LC} = \frac{60 \cdot 4 \cdot 4}{(L + 4)^2\,(C + 4)^2}$$

and at (1, 4) this is 960/(25 · 64) = 0.60. (The rectangle gave 0.44, because it was large, and the effect fades as you go.)

- **Positive:** each makes the other more useful. They help each other.
- **Negative:** each makes the other less useful. They stand in for each other.
- **Zero everywhere:** the two effects simply add, and each can be studied alone.

This is the reading when f is something that you want, and when both letters are turned up. For a cost or a loss it is turned round. The loss 100/(ab) behind two layers a and b has a *positive* mixed derivative, 100/(a²b²), and still the layers stand in for each other: with more b, one more unit of a saves less. So do not trust the sign alone. Say in words what happens to the rate of the one when the other grows.

So the mixed derivative is not a technical matter. It answers the question *does it depend on the other one?*

Move the point, and watch how the slope in one letter reacts to the other.

{% include viz.html type="function-plot" family="helper" %}

In the greenhouse, the curve for more carbon dioxide is the steeper one. In the heated house, which you will meet in Example 1, the line for the thicker wall is the flatter one. For the two stalls the slopes are always equal. Before you go on, find out what happens in the greenhouse when there is a lot of light.

### Step 6: Four second derivatives, and only three to calculate

With two letters there are four ways to differentiate twice:

$$f_{xx}, \qquad f_{xy}, \qquad f_{yx}, \qquad f_{yy}$$

The first and the last say how a slice bends, as in lesson 9.10. The two in the middle are the mixed ones, once in each order. For f = x³y²:

$$\begin{aligned} f_x &= 3x^2y^2, & f_{xy} &= 6x^2y \\[4pt] f_y &= 2x^3y, & f_{yx} &= 6x^2y \end{aligned}$$

They agree, and they always do, as long as they are continuous. The four corners told you why: the combination of four numbers is the same, whichever side you start with. This is the **symmetry of second derivatives**. It saves work, and it is a good check: *calculate the mixed derivative in both orders, and a mistake shows itself.*

### Step 7: The plane that touches

With one letter, a curve looks from close by like its tangent line. With two letters, a surface looks from close by like a plane. Which one? It must have the right slope along x and the right slope along y:

$$\begin{aligned} z = f(a, b) &+ f_x(a, b)\,(x - a) \\[2pt] &+ f_y(a, b)\,(y - b) \end{aligned}$$

This is the **tangent plane** at the point (a, b). It is the tangent line of lesson 9.9 with one more letter.

{% include figure.html name="pd-plane" caption="A surface, and the plane that touches it at one point. The two thick lines are the slopes of the two slices. They already fix the plane." %}

Read it as a rule for small changes. If x changes by dx and y by dy, then f changes by about

$$df = \frac{\partial f}{\partial x}\,dx + \frac{\partial f}{\partial y}\,dy$$

This is called the **total differential**. You have used it since lesson 9.9 for the doubt in a result. *Each change is multiplied by its own rate, and the effects are added.* Half a unit of light and half a unit of carbon dioxide bring about 4.80 · 0.5 + 0.75 · 0.5 = 2.8 to the grower in January. The true value is 2.66, because half a unit is not quite small here. With steps of 0.05 the rule says 0.278 and the truth is 0.276.

But why may the effects be added, if light and carbon dioxide help each other? Because the help is of the second order. It is 0.60 · 0.5 · 0.5 = 0.15, a product of two small changes. (Why is the true value then *lower* than the sum? Because each of the two curves also flattens on the way, and that takes away 0.26. This is of the second order as well: ½ times the bend times the square of the step.) When the changes are ten times smaller, the help is a hundred times smaller.

## Where the formula comes from

Lessons 9.8 and 9.9 used the total differential and owed you the proof. Here it is. It needs one thing: near the point, both partial derivatives exist and are continuous.

**The effects add.** Go from (a, b) to (a + h, b + k) in two steps, first up and then to the right:

$$\begin{aligned} &f(a + h, b + k) - f(a, b) \\[2pt] &\quad= \bigl[f(a, b + k) - f(a, b)\bigr] \\[2pt] &\quad+ \bigl[f(a + h, b + k) - f(a, b + k)\bigr] \end{aligned}$$

In each bracket only one letter moves. So the mean value theorem of lesson 9.14 applies to each: the first bracket is k times the slope $$f_y$$ at some point on the way up, and the second is h times the slope $$f_x$$ at some point on the way to the right. Both points lie in the small rectangle. As h and k go to 0, the rectangle shrinks to (a, b), and since the slopes are continuous, they go to $$f_x(a, b)$$ and $$f_y(a, b)$$. Call the differences ε and δ. Then

$$\begin{aligned} f(a + h, b + k) - f(a, b) &= f_x\,h + f_y\,k \\[2pt] &+ \varepsilon h + \delta k \end{aligned}$$

and ε and δ go to 0. The last two terms are small compared with the step itself. That is what "the surface looks like a plane from close by" means, and a function with this property is called **differentiable** at the point.

*Without a condition it is false.* The function xy/(x² + y²) of the last lesson has both partial derivatives at the origin. They are 0, because it is 0 on both axes. But there is no plane that touches it there. It is not even continuous. Two slopes that exist are not enough. If they are also continuous nearby, the proof above works, and you are on the safe side. (It does not run backwards. A few odd functions have a touching plane although their slopes jump about nearby.)

**The order does not matter.** Let D be the combination of the four corners of a rectangle with the sides h and k:

$$\begin{aligned} D &= f(a + h, b + k) - f(a + h, b) \\[2pt] &- f(a, b + k) + f(a, b) \end{aligned}$$

Let u(x) = f(x, b + k) − f(x, b), the gain from going up, at the place x. Then D = u(a + h) − u(a). By the mean value theorem this is h · u′(ξ) for some ξ in between, and

$$u'(\xi) = f_x(\xi, b + k) - f_x(\xi, b)$$

This is again a difference in which one letter moves, so it is k times a slope: $$f_{xy}(\xi, \eta)$$ for some η. Together, D = hk · $$f_{xy}(\xi, \eta)$$.

Start with the other pair of corners, and the same argument gives D = hk · $$f_{yx}$$ at some other point of the rectangle. Divide by hk, and let the rectangle shrink. If both mixed derivatives are continuous, the two sides become $$f_{xy}(a, b)$$ and $$f_{yx}(a, b)$$. They come from the same D, and so they are equal.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Hold the other letters still, and it is Stage 9. For a small step, add up rate times change, one term for each letter. For the question "do they help each other?", take the four corners of a rectangle: both large plus both small, minus the two others. Divided by the two sides, that is the mixed derivative, and it shows by itself that the order does not matter.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The jumper or the wall

An old house loses its heat mainly through its walls. With T for the temperature inside in degrees, d for the thickness of the insulation in centimetres and 5 degrees outside on average, the loss in watts is

$$H(T, d) = \frac{480\,(T - 5)}{d + 2}$$

(The 2 in the denominator stands for the bare wall. It insulates like 2 centimetres of the good material.) Now it is 21 degrees inside, and the insulation is 6 centimetres thick.

**Asked.** What does one degree less bring, together with a thicker jumper? What does one centimetre more bring? Do the two measures help each other? And what does all this look like in a house that already has 18 centimetres?

**Plan.** Two partial derivatives at (21, 6) answer the first two questions. The mixed one answers the third. Then the same at (21, 18). At the end, test the sum of the effects against the formula.

**Work.** The loss now is 480 · 16 : 8 = 960 watts. For T, the denominator is a constant:

$$\frac{\partial H}{\partial T} = \frac{480}{d + 2} = 60 \text{ watts per degree}$$

For d, the numerator is a constant, and 1/(d + 2) has the derivative −1/(d + 2)²:

$$\begin{aligned} \frac{\partial H}{\partial d} &= -\frac{480\,(T - 5)}{(d + 2)^2} \\[4pt] &= -120 \text{ watts per centimetre} \end{aligned}$$

So one centimetre saves as much as two degrees. The mixed derivative is quickest from the first line, by d:

$$\frac{\partial^2 H}{\partial d\,\partial T} = -\frac{480}{(d + 2)^2} = -7.5$$

*Negative.* With each centimetre of insulation, a degree costs 7.5 watts less. The two measures stand in for each other: whoever insulates may take off the jumper.

With 18 centimetres the loss is 480 · 16 : 20 = 384 watts. A degree is worth 24 watts, and one more centimetre only 480 · 16 : 400 = 19.2. The first centimetres did nearly all of the work.

**Close.** Test the sum. One degree less *and* one centimetre more should save about 60 + 120 = 180 watts. The formula gives H(20, 7) = 480 · 15 : 9 = 800, a saving of 160. The sum is too high, for two reasons. The curve for d flattens, and the two measures get in each other's way. A step of one centimetre on eight is not a small step.

### Example 2: Your move. Three letters in a circle

Air in a closed bottle with a piston follows the law

$$p\,V = n R\,T$$

with the pressure p in kilopascals, the volume V in litres, and the temperature T in kelvin (degrees Celsius plus 273). For a certain amount of air nR = 8.3. Each of the three letters can be seen as a function of the two others. Do each part before you open it.

- (a) Write p as a function of V and T, and find ∂p/∂V. Then write V as a function of p and T, and find ∂V/∂T. Then T as a function of p and V, and find ∂T/∂p.
- (b) A friend multiplies the three: "∂p/∂V · ∂V/∂T · ∂T/∂p. The ∂V cancels, the ∂T cancels, the ∂p cancels. The product is 1." Calculate it.
- (c) What does each of the three say in words? Why can the product not be positive?
- (d) A bottle at 300 kelvin and 100 kilopascals is warmed by one degree, and the piston is held. How much does the pressure rise? What do ∂p/∂T and ∂T/∂p have to do with each other?

<details class="check" markdown="1">
<summary>Part (a): each letter in turn</summary>

With p = nRT/V:

$$\frac{\partial p}{\partial V} = -\frac{nRT}{V^2} = -\frac pV$$

With V = nRT/p:

$$\frac{\partial V}{\partial T} = \frac{nR}{p} = \frac VT$$

With T = pV/(nR):

$$\frac{\partial T}{\partial p} = \frac{V}{nR} = \frac Tp$$

</details>

<details class="check" markdown="1">
<summary>Part (b): the product</summary>

$$\left(-\frac pV\right) \cdot \frac VT \cdot \frac Tp = -1$$

Minus one. *A partial derivative is not a fraction.* In the first factor T is held still, in the second p, and in the third V. The ∂V above and the ∂V below belong to two different experiments, and so they cannot cancel.

</details>

<details class="check" markdown="1">
<summary>Part (c): in words</summary>

∂p/∂V: at a constant temperature, more room means less pressure. Negative.

∂V/∂T: at a constant pressure, warmer air takes more room. Positive.

∂T/∂p: with the piston fixed, more pressure means that it is warmer. Positive.

One of the three is negative and two are positive. So the product is negative, whatever the numbers are. If you ever get +1 in such a circle, you have cancelled what cannot be cancelled.

</details>

<details class="check" markdown="1">
<summary>Part (d): a pair that is a pair</summary>

p = nRT/V gives ∂p/∂T = nR/V = p/T = 100/300 = 0.33 kilopascals per degree.

∂T/∂p is T/p = 3. The two are reciprocals of each other, and this time that is right: *in both, the same letter V is held still*. Then T and p depend on each other along one curve, and lesson 9.7's rule for inverse functions applies.

**Check.** The volume is 8.3 · 300 : 100 = 24.9 litres. At 301 kelvin the pressure is 8.3 · 301 : 24.9 = 100.33.

</details>

### Example 3: Off the usual path. Two answers for one tank

A workshop makes round steel tanks with a lid, 1 metre in radius and 2 metres high. The volume is πr²h = 6.28 cubic metres. A customer wants to know what it brings to make the tank a little wider. The owner asks two people.

**Asked.** How fast does the volume grow with the radius?

**The wrong turn.** The first one calculates

$$\frac{\partial V}{\partial r} = 2\pi rh = 12.57$$

cubic metres per metre. "Ten centimetres more of radius bring about 1.26 cubic metres. That is a fifth more." The second one has looked at the store, and says: "Nothing. I have checked it twice. The derivative is 0." The owner thinks that one of them can't differentiate, and chooses the answer that sounds better.

**What went wrong.** Neither has made a mistake in the calculation. They have held different things still. The first one kept the *height*. The second one kept the *steel*. There are 2πr² for the bottom and the lid and 2πrh for the wall, together

$$S = 2\pi r^2 + 2\pi rh = 6\pi = 18.85$$

square metres, and that is what is in the store. Now a wider tank has to be lower. The second person has solved this for h and put it into the volume:

$$\begin{aligned} V(r, S) &= \frac{r\,(S - 2\pi r^2)}{2} = \frac{rS}{2} - \pi r^3 \\[4pt] \frac{\partial V}{\partial r} &= \frac S2 - 3\pi r^2 = 3\pi - 3\pi = 0 \end{aligned}$$

**How to notice.** Read the question aloud and ask: *and what stays the same?* If the sentence has no answer, the derivative has no meaning yet. The sign ∂V/∂r does not help, because it hides the letter that is held. In heat theory, where this happens all the time, people write it down as a small letter below:

$$\left(\frac{\partial V}{\partial r}\right)_h = 12.57 \qquad \left(\frac{\partial V}{\partial r}\right)_S = 0$$

**The right way.** Ask the customer. If the tank stands in a cellar with a low ceiling, and steel can be bought, the height is what stays, and the first answer is right. If the price is given, the steel is what stays, and the second answer is right. It even says more: 0 means that the tank already has the best shape for its steel. By lesson 9.12, a closed can holds most when it is as high as it is wide, and this one is, 2 metres and 2 metres.

{% include figure.html name="pd-tank" caption="The volume against the radius, twice. With the height held at 2 metres it rises steeply. With the amount of steel held it is at its highest point just here. Both curves pass through the same tank." %}

**Close.** Try r = 1.1. With h = 2 the volume is π · 1.21 · 2 = 7.60, which is 1.32 more. With the same steel it may be only 1.63 high, and the second formula gives 1.1 · 18.85 : 2 − π · 1.331 = 10.37 − 4.18 = 6.19. That is 0.10 *less*. The two people are describing two different tanks.

## What people get wrong

- **Letting the other letter move along.** In x³y² someone differentiates by x and writes 3x² · 2y. *How to notice:* count the ∂. One ∂/∂x changes one letter. The factor y² must still stand there, untouched.
- **Forgetting to say what is held.** Two people get two answers, and both are right. *How to notice:* write the letters of the function next to its name, V(r, h) or V(r, S). If you can't, you don't know yet what you are differentiating.
- **Cancelling the round ∂.** The three partial derivatives of Example 2 have the product −1. *How to notice:* before you treat ∂p/∂V like a fraction, check that the same letters are held in every factor.
- **Comparing rates with different units.** "60 per degree is less than 120 per centimetre, so the wall is better." It depends on what a degree and a centimetre cost. *How to notice:* put the units next to the numbers. If they differ, you need a price or a percentage before you may compare.
- **Taking the rate for the whole way.** The first centimetre saved 120 watts, so ten save 1,200? The house loses only 960. *How to notice:* multiply the rate by the whole step, and ask whether the result is possible.
- **"Both slopes are 0, so it is flat here."** xy has both slopes 0 at the origin and goes up to the north-east. The touching plane is level there, but the land leaves it on both sides, like t² to the north-east and like −t² to the south-east. *How to notice:* walk a little way along a diagonal and put in the numbers. Slopes tell how the land begins, and not how it goes on. For the shape one needs the second derivatives too (lesson 13.7).

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find both partial derivatives.

- (a) f = 4x²y − 3y² + 7
- (b) $$f = e^{xy}$$
- (c) $$f = \tfrac{x}{x + y}$$
- (d) f = √(x² + y²)
- (e) f = xʸ, for x > 0

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$f_{x}$$ = 8xy. $$f_{y}$$ = 4x² − 6y.

(b) $$f_x = y\,e^{xy}$$ and $$f_y = x\,e^{xy}$$, by the chain rule. The inner derivative is the other letter.

(c) By the quotient rule, for x: (1 · (x + y) − x · 1)/(x + y)² = y/(x + y)². For y, x is a constant factor: −x/(x + y)².

(d) $$f_{x}$$ = x/√(x² + y²), and $$f_{y}$$ = y/√(x² + y²). These are the cosine and the sine of the direction from the origin to the point.

(e) For x it is a power, for y an exponential function: $$f_x = y\,x^{y-1}$$ and $$f_y = x^y \ln x$$. The two rules that people like to mix up stand side by side here. In lesson 9.6 the derivative of xˣ turned out to be the sum of the two, and in lesson 13.4 you will see why.

**Check.** (c) at (3, 1): $$f_{x}$$ = 1/16 = 0.0625. The slice gives 3.01/4.01 − 3/4 = 0.000623, for a step of 0.01.

**Answer:** (a) 8xy and 4x² − 6y. (b) y $$e^{xy}$$ and x $$e^{xy}$$. (c) y/(x + y)² and −x/(x + y)². (d) x/√(x² + y²) and y/√(x² + y²). (e) y $$x^{y-1}$$ and xʸ ln x.

</details>

**2.** The air temperature in degrees was measured at the same moment in a wide valley, at places given in kilometres:

| | x = 0 | x = 2 | x = 4 |
| --- | --- | --- | --- |
| y = 2 | 11.0 | 12.2 | 13.0 |
| y = 1 | 12.0 | 13.4 | 14.6 |
| y = 0 | 12.6 | 14.2 | 15.8 |

- (a) Estimate ∂T/∂x and ∂T/∂y at (2, 1), each from the two neighbours.
- (b) Estimate the temperature at (2.5, 1.2).
- (c) Estimate the mixed derivative at (2, 1) from the four corners of the table.
- (d) Say in words what the sign in (c) means.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Along x: (14.6 − 12.0) : 4 = 0.65 degrees per kilometre. Along y: (12.2 − 14.2) : 2 = −1.0 degrees per kilometre.

(b) 13.4 + 0.65 · 0.5 − 1.0 · 0.2 = 13.4 + 0.325 − 0.2 = 13.5.

(c) The plus goes to the corner where x and y are both large (13.0) and to the one where both are small (12.6). In this table y grows *upwards*, so they stand at the upper right and at the lower left, and not where they stood in the table of Step 5. Then divide by the two sides:

$$\begin{aligned} \frac{13.0 - 11.0 - 15.8 + 12.6}{4 \cdot 2} &= \frac{-1.2}{8} \\[4pt] &= -0.15 \end{aligned}$$

(d) Going east makes it warmer, but less so the further north one is. In the lowest row it is 3.2 degrees over the 4 kilometres, in the highest one 2.0.

**Check.** The rates along x in the three rows are 0.8, 0.65 and 0.5. From row to row they fall by 0.15 per kilometre.

**Answer:** (a) 0.65 and −1.0 degrees per kilometre. (b) 13.5 degrees. (c) −0.15. (d) The further north, the weaker the warming to the east.

</details>

**3.** The figure shows a contour map with the points A, B and C. Say for each point whether ∂f/∂x and ∂f/∂y are positive, negative or about 0. At which of the three is ∂f/∂x largest?

{% include figure.html name="pd-read" caption="A map with the heights on the lines. Three points are marked." %}

<details class="check" markdown="1">
<summary>Solution</summary>

*A:* to the right the numbers rise, so ∂f/∂x is positive. The line at A stands upright, so a small step up stays at the same height: ∂f/∂y is about 0.

*B:* to the right the numbers fall: ∂f/∂x is negative. Upwards they fall as well: ∂f/∂y is negative.

*C:* the line at C lies flat, so ∂f/∂x is about 0. Upwards the numbers rise: ∂f/∂y is positive.

∂f/∂x is largest at A, as the only positive one.

**Check.** The top lies in the middle of the rings. A is to the left of it, C is below it, and B is to the upper right. From A it goes up to the right, from C upwards, and from B up to the left and down.

**Answer:** A: positive and 0. B: negative and negative. C: 0 and positive. Largest at A.

</details>

**4.** Find all second derivatives, and the mixed one in both orders.

- (a) f = x³y + 2xy²
- (b) f = ln(x + 2y)
- (c) f = x sin y

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$f_{x}$$ = 3x²y + 2y² and $$f_{y}$$ = x³ + 4xy. So $$f_{xx}$$ = 6xy, $$f_{yy}$$ = 4x. Mixed: from $$f_{x}$$ by y: 3x² + 4y. From $$f_{y}$$ by x: 3x² + 4y.

(b) $$f_{x}$$ = 1/(x + 2y) and $$f_{y}$$ = 2/(x + 2y). So $$f_{xx}$$ = −1/(x + 2y)², $$f_{yy}$$ = −4/(x + 2y)². Mixed: −2/(x + 2y)² both times.

(c) $$f_{x}$$ = sin y and $$f_{y}$$ = x cos y. So $$f_{xx}$$ = 0, $$f_{yy}$$ = −x sin y. Mixed: cos y both times.

**Check.** The mixed derivatives agree in all three, as they must.

**Answer:** (a) 6xy, 4x, mixed 3x² + 4y. (b) −1/(x + 2y)², −4/(x + 2y)², mixed −2/(x + 2y)². (c) 0, −x sin y, mixed cos y.

</details>

**5.** True or false? Give a reason or an example.

- (a) If ∂f/∂x = 0 everywhere, then f is constant.
- (b) If ∂f/∂x = 0 and ∂f/∂y = 0 everywhere, then f is constant.
- (c) If both partial derivatives exist at a point, f is continuous there.
- (d) If the mixed derivative is 0 everywhere, then f = g(x) + h(y).
- (e) ∂f/∂x at (2, 5) can be found if one knows f only on the line y = 5.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. f = y² has it. It does not depend on x, that is all.

(b) True, on a domain in which one can go from any point to any other in steps parallel to the axes. On each step the height stays the same, by lesson 9.14.

(c) False. xy/(x² + y²), with 0 at the origin, has both slopes 0 there and is not continuous.

(d) True on a rectangle. D = hk · $$f_{xy}$$ is then 0 for every smaller rectangle, and by Problem 13 of the last lesson f has this form.

(e) True. The definition uses only f(2 + h, 5) and f(2, 5). All other values of f do not matter.

**Check.** For (d), take g + h and differentiate by x: g′(x). By y: 0.

**Answer:** (a) False. (b) True. (c) False. (d) True. (e) True.

</details>

### In the wild

**6.** Take the feeling of cold from the last lesson, at −10 degrees and a wind of 20 kilometres per hour:

$$\begin{aligned} W ={}& 13.12 + 0.6215\,T \\[2pt] &- 11.37\,V^{0.16} + 0.3965\,T\,V^{0.16} \end{aligned}$$

Use $$20^{0.16} = 1.615$$ and $$20^{-0.84} = 0.0807$$.

- (a) Find ∂W/∂T and ∂W/∂V, with their units.
- (b) How much more wind feels like one degree less?
- (c) Find the mixed derivative. Do wind and cold help each other or stand in for each other?
- (d) Find ∂W/∂V once more, now at a wind of 60, with $$60^{-0.84} = 0.0321$$. What does a cyclist learn from the comparison with (a)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac{\partial W}{\partial T} = 0.6215 + 0.3965\,V^{0.16}$$ = 1.26. That is felt degrees per degree.

$$\tfrac{\partial W}{\partial V} = 0.16\,(-11.37 + 0.3965\,T)\,V^{-0.84}$$. The bracket is −15.335, so the rate is 0.16 · (−15.335) · 0.0807 = −0.198 felt degrees for each kilometre per hour.

(b) 1.26 : 0.198 = 6.4 kilometres per hour.

(c) Differentiate the first line by V: 0.3965 · 0.16 · 0.0807 = 0.0051. Positive. But read it with care. When T rises, ∂W/∂V becomes *less negative*. So in warmer air the wind does less harm, and in colder air it does more. In the sense of "how cold does it feel", wind and cold help each other.

(d) $$60^{-0.84}$$ = 0.0321, so the rate is −0.079. At a wind of 60, one more kilometre per hour does less than half as much as at 20. Whoever is already riding fast in the cold hardly feels the last bit of speed. The first 20 are the ones that hurt.

**Check.** The formula itself gives W(−10, 21) − W(−10, 20) = −0.194.

**Answer:** (a) 1.26 per degree and −0.198 per km/h. (b) 6.4 km/h. (c) 0.0051; they strengthen each other. (d) −0.079; more wind on top of much wind hardly counts.

</details>

**7.** A café sells tea at p euros and coffee at q euros a cup. From its own trials it knows how many cups go over the counter in a day, near today's prices of 3 and 3.50:

$$\begin{aligned} \text{tea} &= 150 - 40p + 12q \\[4pt] \text{coffee} &= 260 - 45q + 12p \end{aligned}$$

- (a) What do the four partial derivatives say? Are tea and coffee rivals or friends for the guests?
- (b) A cake shop finds ∂(cakes)/∂q < 0, where q is again the price of coffee. What does that say?
- (c) The price of coffee goes up by 20 cents. What happens to the takings from tea, and what to those from coffee?
- (d) The owner looks only at the coffee. Does that make the owner raise the price of coffee too much or too little?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ∂(tea)/∂p = −40: dearer tea, fewer cups of tea. ∂(tea)/∂q = +12: dearer coffee, *more* tea. ∂(coffee)/∂q = −45, ∂(coffee)/∂p = +12. The cross terms are positive, so the guests move from one to the other. The two are rivals. Economists say *substitutes*.

(b) Dearer coffee, fewer cakes. People take them together. They are friends, or *complements*.

(c) Today: tea 150 − 120 + 42 = 72 cups, coffee 260 − 157.5 + 36 = 138.5 cups. With q = 3.70: tea 74.4, coffee 129.5. Takings from tea: 3 · 2.4 = 7.20 euros more. From coffee: 129.5 · 3.70 − 138.5 · 3.50 = 479.15 − 484.75 = −5.60. Together a small gain of 1.60 euros, and fewer cups to make.

(d) Too little. The owner sees a loss of 5.60 with the coffee and does not raise the price. The gain with the tea is overlooked, because it comes through the other product.

**Check.** ∂(takings from coffee)/∂q = 260 − 90q + 12p = 260 − 315 + 36 = −19 per euro, so −3.80 for 20 cents, and the curve bends down by another 45 · 0.04 = 1.80. That makes −5.60.

**Answer:** (a) Rivals, because both cross terms are positive. (b) They are bought together. (c) Tea +7.20, coffee −5.60 euros. (d) Too little.

</details>

**8.** Deep in the ground, summer comes late. If the temperature at the surface goes up and down like a wave through the year, then at the depth z (in metres) and at the time t (in days) it is

$$T = 10 + 9\,e^{-az}\sin(\omega t - az)$$

with ω = 2π/365 = 0.0172 per day. In this soil 1/a is 2.4 metres.

- (a) By how much does the temperature swing at a depth of 2.4 metres, and at 6 metres?
- (b) At which depth is it warmest when it is coldest outside?
- (c) Find ∂T/∂t and ∂²T/∂z².
- (d) Show that ∂T/∂t = k · ∂²T/∂z², and find k. What does the equation say in words?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At 2.4 metres the factor is $$e^{-1}$$ = 0.368, so ±3.3 degrees. At 6 metres $$e^{-2.5}$$ = 0.082, so ±0.74 degrees. A cellar has 10 degrees all year.

(b) The wave must be half a turn behind: az = π, z = 2.4π = 7.5 metres. There it is warmest in the middle of winter. But the swing is only $$9\,e^{-\pi}$$ = 0.39 degrees.

(c) Write E for $$9\,e^{-az}$$ and s for ωt − az.

$$\begin{aligned} \frac{\partial T}{\partial t} &= \omega E\cos s \\[4pt] \frac{\partial T}{\partial z} &= -aE\,(\sin s + \cos s) \\[4pt] \frac{\partial^2 T}{\partial z^2} &= a^2E\,(\sin s + \cos s) \\[2pt] &+ a^2E\,(\cos s - \sin s) = 2a^2E\cos s \end{aligned}$$

In the last step the outer minus and the minus from the inner derivative −a give a plus.

(d) Both are a multiple of E cos s. So ∂T/∂t = k ∂²T/∂z² with k = ω/(2a²) = 0.0172 · 5.76 : 2 = 0.050 square metres per day.

In words: *a place gets warmer where the temperature curve bends upwards along the depth*, that is, where the place is colder than the average of its two neighbours. This is the equation of heat. It comes back in Stage 15.

{% include figure.html name="pd-cellar" caption="The temperature through a year at three depths. The deeper, the smaller the wave and the later it comes." %}

**Check.** Units: k is square metres per day, and metres² per day times degrees per metre² is degrees per day. That fits the left side.

**Answer:** (a) ±3.3 and ±0.74 degrees. (b) 7.5 metres. (c) ωE cos s and 2a²E cos s. (d) k = ω/(2a²) = 0.050 m² per day.

</details>

**9.** In a stadium a wave runs through the rows: people stand up and sit down, and the hump travels. Let u(x, t) be the height of the hands at the seat x at the time t. If the hump has the shape F and moves to the right with the speed c, then u(x, t) = F(x − ct).

- (a) Why does the minus sign mean "to the right"?
- (b) Show that ∂u/∂t = −c · ∂u/∂x.
- (c) Show that ∂²u/∂t² = c² · ∂²u/∂x². Does a wave that runs to the left satisfy this too?
- (d) At one moment the hump looks like this: at your seat, the hands of the person on your left are 40 centimetres higher than those on your right, one metre away from each other. The wave runs at 12 metres per second to the right. What do your hands do?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The top of the hump is where x − ct has a certain value. When t grows, x must grow as well to keep it. So the top moves to the right.

(b) By the chain rule, with s = x − ct: ∂u/∂x = F′(s) and ∂u/∂t = F′(s) · (−c).

(c) Once more: ∂²u/∂x² = F″(s) and ∂²u/∂t² = F″(s) · c². For G(x + ct) the inner derivative is +c, and its square is c² as well. So yes, both directions and also every sum F(x − ct) + G(x + ct). This is the *wave equation*. The first equation, in (b), knows the direction. The second does not.

(d) To the right it goes down: ∂u/∂x = −0.4 metres per metre. So ∂u/∂t = −12 · (−0.4) = 4.8 metres per second, upwards. Your hands fly up.

**Check.** The high hands are on the left, and the wave comes from the left. So the hump has still to come to you, and your hands must rise.

**Answer:** (a) The same value of x − ct is found further right later. (b), (c) Chain rule; yes, waves to the left as well. (d) They rise at 4.8 metres per second.

</details>

**10.** Two fertilisers are tested on four equal fields. Without either, a field brings 100 sacks. With A alone it brings 150, with B alone 200, and with both 300.

- (a) Take the four corners. Do A and B help each other?
- (b) A second person says: "A gives half as much again, with or without B. B doubles it, with or without A. They have nothing to do with each other." Is that right? Which four-corner test is this?
- (c) Show in general: if f = g(x) · h(y), then the mixed derivative of ln f is 0.
- (d) So is the question "do they help each other?" without meaning? What must be said along with it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 300 − 150 − 200 + 100 = 50. Positive. Together they bring 50 sacks more than the two gains added up (50 + 100). In sacks, they help each other.

(b) Also right. 150 : 100 = 1.5 and 300 : 200 = 1.5. This is the four-corner test for the logarithms: ln 300 − ln 150 − ln 200 + ln 100 = ln(300 · 100/(150 · 200)) = ln 1 = 0.

(c) ln f = ln g(x) + ln h(y), a sum of a part with x alone and a part with y alone. Its mixed derivative is 0.

(d) It has a meaning, but only together with a scale. In sacks the two help each other. In percentages they are independent. *When you read in a study that there is, or is not, an "interaction" between two causes, ask on which scale.* The same data can show one on one scale and none on the other. A farmer sells sacks and not logarithms, so for the farmer (a) is the answer that counts.

**Check.** The greenhouse is of this kind: P = 60 · g(L) · h(C). So its ln P has the mixed derivative 0, although P itself has a positive one.

**Answer:** (a) Yes, by 50 sacks. (b) Right as well, on the scale of percentages. (c) ln f is a sum. (d) One has to name the scale.

</details>

### Stretch

**11.** The two orders agree if the mixed derivatives are continuous. This is a function where they do not agree. Let f(0, 0) = 0 and otherwise

$$f(x, y) = xy \cdot \frac{x^2 - y^2}{x^2 + y^2}$$

- (a) Find $$f_x(0, y)$$ for y ≠ 0. (Use the definition: f(h, y) and f(0, y).)
- (b) Find $$f_y(x, 0)$$ in the same way.
- (c) Find $$f_{xy}(0, 0)$$ and $$f_{yx}(0, 0)$$.
- (d) Which condition of the proof fails?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) f(0, y) = 0. And f(h, y)/h = y · (h² − y²)/(h² + y²), which goes to y · (−1) = −y as h goes to 0. So $$f_{x}$$(0, y) = −y. This holds for y = 0, too, because f(h, 0) = 0.

(b) f(x, k)/k = x · (x² − k²)/(x² + k²), which goes to x. So $$f_{y}$$(x, 0) = x.

(c) $$f_{xy}$$(0, 0) is the slope of $$f_{x}$$(0, y) = −y along y: −1. $$f_{yx}$$(0, 0) is the slope of $$f_{y}$$(x, 0) = x along x: +1. *Two different numbers.*

(d) The mixed derivative exists at the origin, but it is not continuous there. Its values near the origin depend on the direction from which one comes, and so shrinking rectangles have no common limit: long flat ones give another number than tall narrow ones. In a formula from practice, without such a seam, you will not meet this.

**Check.** The four corners with the sides h and k: D/(hk) = f(h, k)/(hk) = (h² − k²)/(h² + k²). For k much smaller than h it is near 1, for h much smaller than k near −1.

**Answer:** (a) −y. (b) x. (c) −1 and 1. (d) The mixed derivative is not continuous at the origin.

</details>

**12.** Somebody gives you the two partial derivatives and wants the function back.

- (a) $$f_{x}$$ = 2xy + 1 and $$f_{y}$$ = x² + 3y². Find f.
- (b) $$f_{x}$$ = y and $$f_{y}$$ = −x. Try the same. Where does it break?
- (c) Give a quick test that tells before any work whether there can be such an f.
- (d) For which number c is there an f with $$f_{x}$$ = cxy + y² and $$f_{y}$$ = 3x² + 2xy? Find it.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Undo ∂/∂x, with y as a constant: f = x²y + x + g(y). The "constant" of integration may contain y. Now $$f_{y}$$ = x² + g′(y) must be x² + 3y². So g′ = 3y², g = y³ + c, and f = x²y + x + y³ + c.

(b) $$f_{x}$$ = y gives f = xy + g(y). Then $$f_{y}$$ = x + g′(y), which must be −x. So g′(y) = −2x. But g′ may not contain x. There is no such function.

(c) If there is an f, then its mixed derivatives must agree: ∂(first)/∂y = ∂(second)/∂x. In (a): 2x and 2x. In (b): 1 and −1.

(d) ∂/∂y of the first is cx + 2y, ∂/∂x of the second is 6x + 2y. So c = 6. Then f = 3x²y + xy² + const.

**Check.** (d): $$f_{x}$$ = 6xy + y², $$f_{y}$$ = 3x² + 2xy.

In Stage 16 this test decides whether a field of forces has an energy, as long as the region has no hole in it.

**Answer:** (a) x²y + x + y³ + c. (b) There is none, because g′(y) would have to contain x. (c) Compare the mixed derivatives. (d) c = 6, f = 3x²y + xy² + const.

</details>

**13.** A recipe is doubled in every ingredient, and there are twice as many rolls. Say that f(tx, ty) = t · f(x, y) for all t > 0.

- (a) Check that Q = 12√(xy), the bakery of the last lesson, has this property.
- (b) Differentiate f(tx, ty) = t f(x, y) by t, at t = 1. (On the left side, use the total differential: x changes at the rate x, y at the rate y.) Which equation do you get?
- (c) At 4 hours of help and 9 hours of the oven, find both partial derivatives of Q. The owner pays each hour what the last hour brings. What is left over?
- (d) What changes if f(tx, ty) = t² f(x, y)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 12√(tx · ty) = 12t√(xy).

(b) x · $$f_{x}$$ + y · $$f_{y}$$ = f. This is *Euler's equation*. Rate times amount, added up over all ingredients, gives back the whole.

(c) $$Q_{x}$$ = 6√(y/x) = 6 · 1.5 = 9 cakes per hour of help. $$Q_{y}$$ = 6√(x/y) = 6 · 0.667 = 4 cakes per hour of the oven. Then 4 · 9 + 9 · 4 = 36 + 36 = 72 = Q. Nothing is left over. When everything is paid by what its last hour brings, exactly everything is given away.

(d) The derivative of t² at t = 1 is 2, so x $$f_{x}$$ + y $$f_{y}$$ = 2f. Paid by the last hour, one would have to give away twice as much as there is. With growing returns this rule for pay cannot work.

**Check.** For (d) try f = xy: x · y + y · x = 2xy.

**Answer:** (a) Yes. (b) x $$f_{x}$$ + y $$f_{y}$$ = f. (c) 9 and 4 cakes per hour, and nothing is left. (d) x $$f_{x}$$ + y $$f_{y}$$ = 2f.

</details>

## In a paper

Fischer Black and Myron Scholes, "The Pricing of Options and Corporate Liabilities", Journal of Political Economy 81 (1973), pages 637 to 654.

An *option* is a ticket. It gives you the right to buy a share on a certain day for a price that is fixed today. If the share is worth more on that day, you use the ticket. If it is worth less, you throw it away. What is a fair price for such a ticket? Before this paper the answers contained a guess about how fast the share would rise. The authors found an answer without that guess, and it rests on one partial derivative.

They write w(x, t) for the value of the option, where x is the price of the share and t is the time.

**The idea.** When the share rises, the option rises too, but by less. So buy one share and *sell* some options. If the numbers are right, the gain on one side pays for the loss on the other:

> the number of options that must be sold short against one share of stock long is:

$$1/w_1(x, t)$$

> In expression (1), the subscript refers to the partial derivative of w(x,t) with respect to its first argument.

There is the notation from Step 1, with a number in place of a letter. Why 1/w₁? They give the reason in the words of Step 7:

> To a first approximation, if the stock price changes by an amount Δx, the option price will change by an amount w₁(x,t) Δx

If an option moves by w₁ Δx, then 1/w₁ options move by Δx, exactly as much as the share.

**Count along.** Their example has a share at 15 dollars and an option at 5 dollars, and the slope w₁ is 1/2. So one share is bought and two options are sold. The buyer has 15 − 2 · 5 = 5 dollars in the bet. Then the share makes a jump of 5 dollars, and nobody changes anything in between:

| share | two options | left in the bet |
| --- | --- | --- |
| 10 | 5.75 | 4.25 |
| 15 | 10.00 | 5.00 |
| 20 | 15.75 | 4.25 |

{% include figure.html name="pd-option" caption="Left: the value of the option against the price of the share, with its slope at 15. Right: what is left in the bet. The bet is level at 15, because the slopes cancel, and it bends down on both sides, because the curve of the option bends up." %}

At 15 the bet has the slope 0. That was the plan. Still, 75 cents are missing on *both* sides. Where are they? In the second derivative. From the three values, w₁₁ is about (7.875 − 2 · 5 + 2.875) : 5² = 0.03. The second-order term for the two options is

$$2 \cdot \tfrac12\,w_{11}\,(\Delta x)^2 = 0.03 \cdot 25 = 0.75$$

That is the missing money. (It has to fit to the cent, because the bend was read from the same three values. What you learn is the *form* of the loss: it goes with the square of the step.) If the share moves by only 1 dollar, 3 cents are missing. Whoever adjusts the number of options after every dollar loses about 13 cents on the way to 20, and not 75. "If the hedge is maintained continuously, then the approximations mentioned above become exact," the authors write.

**And now the time.** One would think that with smaller and smaller steps the second-order term goes away. It does so for smooth motion. A share price trembles. Its many small pushes are separate from each other, and separate pushes add up like the separate doubts of lesson 9.9: four times as many of them bring only *twice* the way. So in a time Δt the price moves by about vx√Δt, where v measures the unrest, so (Δx)² is about v²x²Δt, and that is as large as the other terms with Δt. This is why the change of the option has three terms in the paper, two slopes and one bend:

$$\Delta w = w_1\,\Delta x + \tfrac12\,w_{11}v^2x^2\,\Delta t + w_2\,\Delta t$$

In the bet, the first term falls out. What remains contains no Δx any more, so it is *certain*. And money that grows with certainty must grow at the interest rate r, or somebody would get rich without risk. From this comes their equation (7):

$$w_2 = rw - rxw_1 - \tfrac12\,v^2x^2w_{11}$$

An equation between partial derivatives. With a change of letters it becomes "the heat-transfer equation of physics", as the authors remark, the one of the cellar in Problem 8. The rate at which the share is expected to grow does not appear in it.

**Work it.** (a) Take the example with r = 0.06 and v² = 0.16 for a year. How much does the option lose per year by the passing of time alone, that is, what is w₂? (b) How much does the whole bet earn per year, from the bend and from the time together? Compare it with the interest on the 5 dollars. (c) The solution of (7) is

$$w(x,t) = x\,N(d_1) - c\,e^{-r\tau}N(d_2)$$

with the fixed price c, the remaining time τ, the area N under the bell curve, and

$$\begin{aligned} d_1 &= \frac{\ln(x/c) + (r + \frac12 v^2)\,\tau}{v\sqrt\tau} \\[4pt] d_2 &= d_1 - v\sqrt\tau \end{aligned}$$

The paper says: "Taking the partial derivative of equation (13), and simplifying, we find that" w₁ = N(d₁). A student says: "Of course. N(d₁) is the factor in front of x. What is there to simplify?" What has the student overlooked, and why is the result right anyway?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) w₂ = 0.06 · 5 − 0.06 · 15 · 0.5 − ½ · 0.16 · 225 · 0.03 = 0.30 − 0.45 − 0.54 = −0.69 dollars per year. A ticket gets less valuable while one waits.

(b) The two options have been sold, so their losses are gains. Bend: −2 · 0.54 = −1.08. Time: +2 · 0.69 = +1.38. Together +0.30 dollars per year, and 6 per cent of 5 dollars is 0.30. That is what (7) says.

(c) The letter x is hidden in d₁ and d₂ as well. The chain rule gives two more terms. Both d₁ and d₂ have the same derivative by x, call it s, and the derivative of N is the bell curve n:

$$w_1 = N(d_1) + \left[x\,n(d_1) - c\,e^{-r\tau}n(d_2)\right]s$$

The bracket is 0, and that needs a proof. n(d) is a constant times $$e^{-d^2/2}$$, so

$$\frac{n(d_2)}{n(d_1)} = e^{(d_1^2 - d_2^2)/2}$$

With d₂ = d₁ − v√τ the exponent is d₁v√τ − ½v²τ, and by the formula for d₁ this is ln(x/c) + rτ. So the quotient is (x/c) · $$e^{r\tau}$$, and c · $$e^{-r\tau}$$ · n(d₂) = x · n(d₁).

The student held something still that was moving, and was lucky. In another formula the same mistake gives a wrong result.

</details>

**What came out.** The paper appeared in the spring of 1973. In April of the same year an exchange for options opened in Chicago, and before long the traders carried the formula in their pocket calculators. They call the partial derivatives by Greek letters: w₁ is *delta*, w₁₁ is *gamma*, w₂ is *theta*. Scholes and Robert Merton received the Nobel prize in economics for this in 1997. Black had died two years before.

**Read closely.** Between two sentences that are right stands one that is not. After "the option price will change by an amount w₁(x,t) Δx" it goes on: "and the number of options given by expression (1) will change by an amount Δx." The *number* of options does not change by Δx. The *value of* that number of options does. Put in the example and you see it: 2 options stay 2 options, and their value changes from 10 by about 5. It is a slip of the pen in one of the most read papers of its field. When a sentence in a paper does not fit, put in numbers before you doubt yourself.

And see what the certainty rests on. A list of "ideal conditions" stands on the page before. Among them: "There are no transaction costs", and a price without jumps, so that one can adjust at every moment. On 19 October 1987 the prices in New York fell by more than a fifth in one day. Then a bet of this kind has the shape of the right picture above, and no time to adjust.

**Four things for a reader.**

- A small number at a function, like w₁ or w₁₂, most often means a partial derivative with respect to that input. Look for the sentence that says so.
- "To a first approximation" means: the total differential, without the second-order terms. Ask when these are small. In this paper they are not.
- When a paper differentiates a long formula and "simplifies", look for every place where the letter is hidden.
- "The result does not depend on x" is a statement about a slope at one place. Ask how far it reaches.

## In code

Optional. Nothing later depends on it.

A partial derivative by a small step: move one input, leave the others. The same function works for the greenhouse and for the option.

```python
import math


def partial(f, i, at, h=1e-3):
    """Slope of f in input number i at the point, the others held still."""
    up, down = list(at), list(at)
    up[i] += h
    down[i] -= h
    return (f(*up) - f(*down)) / (2 * h)


def second(f, i, j, at, h=1e-2):
    """Differentiate by input j, then by input i."""
    def slope(*point):
        return partial(f, j, point, h)
    return partial(slope, i, at, h)


def growth(light, gas):
    return 60 * light / (light + 4) * gas / (gas + 4)


def normal(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


PRICE, END = 100, 1.0      # the fixed price and the last day, in years
R, V = 0.05, 0.2           # interest and unrest, per year


def option(x, t):
    """Equation (13) of the paper: share price x, time t in years."""
    left = END - t
    d1 = math.log(x / PRICE) + (R + V * V / 2) * left
    d1 = d1 / (V * math.sqrt(left))
    d2 = d1 - V * math.sqrt(left)
    return x * normal(d1) - PRICE * math.exp(-R * left) * normal(d2)


if __name__ == "__main__":
    print("light  gas   by light   by gas   mixed, both orders")
    for at in ((1, 4), (4, 4), (12, 4)):
        both = second(growth, 1, 0, at), second(growth, 0, 1, at)
        print(f"{at[0]:4}{at[1]:6}{partial(growth, 0, at):11.3f}"
              f"{partial(growth, 1, at):9.3f}{both[0]:10.4f}{both[1]:8.4f}")
    print()
    print("share   option      w1     w11      w2   left minus right of (7)")
    for x in (80, 90, 100, 110, 120):
        at = (x, 0.5)
        w, w1, w2 = option(*at), partial(option, 0, at), partial(option, 1, at)
        w11 = second(option, 0, 0, at)
        gap = w2 - (R * w - R * x * w1 - V * V * x * x * w11 / 2)
        print(f"{x:5}{w:9.3f}{w1:8.3f}{w11:8.4f}{w2:8.3f}{round(gap, 5) + 0.0:14.5f}")
```

It prints:

```text
light  gas   by light   by gas   mixed, both orders
   1     4      4.800    0.750    0.6000  0.6000
   4     4      1.875    1.875    0.2344  0.2344
  12     4      0.469    2.813    0.0586  0.0586

share   option      w1     w11      w2   left minus right of (7)
   80    0.456   0.092  0.0146  -2.207       0.00000
   90    2.349   0.309  0.0277  -5.761       0.00000
  100    6.889   0.598  0.0274  -8.116       0.00000
  110   14.075   0.822  0.0168  -7.874       0.00000
  120   22.952   0.938  0.0072  -6.558       0.00000
```

The first table shows that the order does not matter. The second one checks equation (7) without any algebra: the left side minus the right side is 0 at every price.

**Your turn.** Sell one option for its fair price, and hold w₁ shares against it. (This is the bet of the paper, seen from the option.) Let the price of the share take random steps for half a year, and adjust the number of shares once, monthly, weekly or daily. What is left at the end? By the theory it should be nothing.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
import random


def bet(changes, rng):
    """Sell one option, hold w1 shares, adjust this often. What is left?"""
    x, dt = 100.0, 0.5 / changes
    cash, shares = option(x, 0.5), 0.0
    for k in range(changes):
        want = partial(option, 0, (x, 0.5 + k * dt))
        cash -= (want - shares) * x
        shares = want
        cash *= math.exp(R * dt)
        step = rng.gauss(0, 1)
        x *= math.exp((R - V * V / 2) * dt + V * math.sqrt(dt) * step)
    return cash + shares * x - max(x - PRICE, 0)


rng = random.Random(7)
print("adjusted      average   typical size of what is left")
for name, changes in (("once", 1), ("monthly", 6), ("weekly", 26),
                      ("daily", 126)):
    left = [bet(changes, rng) for _ in range(2000)]
    mean = sum(left) / len(left)
    size = math.sqrt(sum(v * v for v in left) / len(left))
    print(f"{name:10}{mean:11.2f}{size:12.2f}")
```

It prints:

```text
adjusted      average   typical size of what is left
once            -0.07        4.29
monthly          0.01        1.85
weekly          -0.02        0.95
daily            0.01        0.43
```

On average nothing is left, however rarely one adjusts. But a single bet can go well wrong. The typical size of what is left is halved when one adjusts about four times as often. That is the bend at work: what the bend costs in one step and what the time gives back agree only on average, and with many small steps the average has more to work with. With an option worth 6.89, daily adjusting still leaves an error of about 6 per cent. "Continuously" is a word that is easier to write than to do.

</details>
