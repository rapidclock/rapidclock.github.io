---
title: "Products and Quotients"
description: "When two changing quantities are multiplied or divided, the rate of the result is neither the product nor the quotient of their rates. A rectangle with two strips gives the rule for a product, and the same rectangle read backwards gives the rule for a quotient. A countdown in a cockpit shows what the second rule is worth."
level: Intermediate
time: 3 h
math: true
prereqs:
  - /math/differential-calculus/powers-multiples-and-sums/
  - /math/differential-calculus/the-derivative-as-a-function/
  - /math/functions/rational-functions/
  - /math/algebra-refresher/algebraic-fractions-and-roots/
next:
  - /math/differential-calculus/the-chain-rule/
---

## The problem

An airliner touches down at 60 metres a second, which is 216 kilometres an hour, with 1,500 metres of runway ahead of it. The pilots brake.

The landing is flown in a simulator, and the instructor has put one extra number on a display in front of the trainee. It is the time that is left until the end of the runway if the speed stays as it is:

$$T = \frac{g}{v}$$

Here g is the length of runway still ahead, in metres, and v the speed in metres a second. At touchdown the display shows 1,500 ÷ 60 = 25 seconds.

Both parts of the fraction now fall. The runway ahead gets shorter, because the aircraft still moves. The speed gets lower, because the brakes work. A shorter runway makes T smaller. A lower speed makes T larger. What the display does depends on which of the two wins, and by how much.

The instructor flies the same landing three times, with a steady braking of 1.0, 1.2 and 1.5 metres a second in each second: a wet runway, a damp one and a dry one. The trainee writes down the state one second after touchdown: the speed in metres a second, the runway ahead in metres, the display in seconds, and how much the display has lost.

| braking | speed | runway | T | change |
| --- | --- | --- | --- | --- |
| 1.0 | 59.0 | 1,440.5 | 24.415 | −0.585 |
| 1.2 | 58.8 | 1,440.6 | 24.500 | −0.500 |
| 1.5 | 58.5 | 1,440.75 | 24.628 | −0.372 |

In the three landings the display loses 0.585, 0.500 and 0.372 seconds in the first second. The differences look small. The landings end very differently.

| braking | the aircraft |
| --- | --- |
| 1.0 | leaves the end of the runway at 24.5 m/s, which is 88 km/h |
| 1.2 | stops exactly at the end |
| 1.5 | stops with 300 m to spare |

"You do not need the table of outcomes," says the instructor. "Watch how fast the countdown falls. If it loses more than half a second in each second, you are going off the end. If it loses less, you will stop. That is all."

{% include figure.html name="pq-landing" caption="The three landings. All begin at the same place with the same speed. The countdown T is 25 seconds for all three at touchdown, and one second later the three displays already differ in the first decimal. That first decimal decides the landing." %}

The trainee wants to know where the half second comes from. That is a question about the rate of change of T, and T is a quotient of two quantities that both change. So he tries the obvious thing and divides the two rates. The runway ahead changes at −60 metres a second. The speed changes at −1.2 metres a second in each second. The quotient of the rates is 50.

It cannot be the rate of T. The display fell by half a second, and 50 is nowhere near that. The unit is wrong as well. A rate of change of T is seconds for each second, a pure number. The quotient of −60 metres a second and −1.2 metres a second squared is 50 seconds. It is an honest quantity: 60 ÷ 1.2 is the time until the aircraft stands still. But it is not the rate of the countdown.

Lesson 9.3 ended its worked examples with the same mistake on a product. An analyst multiplied the rate of a bus fare by the rate of the number of rides and got a number that was no rate of the takings at all. There the right answer came from a rectangle that gained one strip and lost another.

So two rules are missing. One gives the rate of a product from the sizes and rates of its factors. The other does the same for a quotient. This lesson builds both, and they turn out to be one rule seen from two sides. With the second one the instructor's half second takes three lines, and it holds for every vehicle that brakes steadily towards a wall.

## Building the idea

### Step 1: A product is a rectangle

Take two quantities u and v that both depend on x, and think of them as the sides of a rectangle. Their product is its area.

Let x move on by a small step h. The side u changes by some amount Δu and the side v by some amount Δv. The new rectangle differs from the old one by three pieces:

- a strip along one side, Δu wide and v long,
- a strip along the other side, u long and Δv wide,
- a small corner, Δu by Δv.

$$\Delta(uv) = \Delta u \cdot v + u \cdot \Delta v + \Delta u \cdot \Delta v$$

Nothing has been neglected. This is plain multiplying out of (u + Δu)(v + Δv), the same picture as the garden in lesson 1.3.

{% include figure.html name="pq-rect" caption="A product as an area. When both sides grow, the area gains two strips and a corner. Each strip is the change of one side times the whole length of the other side. The corner is the change of one side times the change of the other." %}

Now divide by h to get the difference quotient of the product:

$$\frac{\Delta(uv)}{h} = \frac{\Delta u}{h} \cdot v + u \cdot \frac{\Delta v}{h} + \frac{\Delta u}{h} \cdot \Delta v$$

Let h go to 0. The quotient $$\tfrac{\Delta u}{h}$$ goes to the derivative $$u'$$, and $$\tfrac{\Delta v}{h}$$ goes to $$v'$$. So the first two parts go to $$u'v$$ and $$uv'$$. The third part is a quotient that settles on $$u'$$, times Δv, which goes to 0. A number near $$u'$$ times a number near 0 is near 0. The corner drops out.

> **The product rule.** If u and v have derivatives at x, so has their product, and
>
> $$(uv)' = u'v + u\,v'$$

In words: the rate of the first times the size of the second, plus the size of the first times the rate of the second. Each rate is multiplied by the size of the other factor, because a strip is as long as the side it lies along.

**Numbers.** Take $$u = x^2 + 1$$ and $$v = 3x - 2$$ at x = 2. The sides are 5 and 4, the area is 20. The rates are $$u' = 2x = 4$$ and $$v' = 3$$. The rule says that the area grows at the rate

$$4 \cdot 4 + 5 \cdot 3 = 31$$

Here are the three pieces for two small steps h: the two strips, the corner, and their sum divided by the step.

| h | Δu · v | u · Δv | corner | sum ÷ h |
| --- | --- | --- | --- | --- |
| 0.1 | 1.64 | 1.5 | 0.123 | 32.63 |
| 0.01 | 0.1604 | 0.15 | 0.001203 | 31.1603 |

When the step is made ten times smaller, each strip becomes about ten times smaller, and the corner a hundred times smaller. A strip shrinks in one direction, and the corner shrinks in two. After the division by h the strips hold their value and the corner fades: from 1.23 of the 32.63 to 0.12 of the 31.16.

{% include figure.html name="pq-shrink" caption="The gain of the rectangle 5 by 4 for three steps, each half of the one before. Each time the strips are about half as wide as before and the corner has about a quarter of its area. In the limit only the strips count." %}

**A formula for every x.** With the same two factors,

$$\begin{aligned} \bigl((x^2 + 1)(3x - 2)\bigr)' &= 2x\,(3x - 2) \\[4pt] &\quad {} + (x^2 + 1) \cdot 3 \\[4pt] &= 9x^2 - 4x + 3 \end{aligned}$$

Multiplying out first gives $$3x^3 - 2x^2 + 3x - 2$$, and the rules of lesson 9.3 turn that into the same $$9x^2 - 4x + 3$$. ✓ At x = 2 it is 36 − 8 + 3 = 31. ✓

**The test that the wrong rule fails.** x² · x³ is x⁵, with the derivative 5x⁴. The product rule gives $$2x \cdot x^3 + x^2 \cdot 3x^2 = 2x^4 + 3x^4 = 5x^4$$. ✓ The product of the two derivatives is 6x³, as lesson 9.3 noted. Look at what 6x³ would be in the picture: $$u'v'$$ belongs to the corner. Whoever multiplies the rates keeps the one piece that vanishes and throws away the two that stay.

The units say the same. If u is a price and v a number of rides, and x is time in years, then $$u'v$$ is money a year, and so is $$uv'$$. The product $$u'v'$$ is money for each year squared. It cannot be a rate of the takings.

**The rectangle without a limit.** The formula with three pieces is exact for changes of any size, and that makes it useful far from calculus. A publisher sold 20,000 copies of a book at 12 dollars last year and 23,000 copies at 11 dollars this year. The takings went from 240,000 to 253,000. Where do the 13,000 come from?

| piece | sum | dollars |
| --- | --- | --- |
| more copies at the old price | 3,000 · 12 | +36,000 |
| a lower price on the old copies | −1 · 20,000 | −20,000 |
| the lower price on the new copies | −1 · 3,000 | −3,000 |

The three pieces add up to 13,000. Accountants call them the volume effect, the price effect and the joint effect, and they argue about who is to blame for the third. It is the corner. For small changes it is small next to the strips. Here the changes are 15 and 8 per cent, and the corner is already 3,000 dollars.

### Step 2: What the rule says: per cents add

Divide the product rule by the product itself.

$$\frac{(uv)'}{uv} = \frac{u'v}{uv} + \frac{u\,v'}{uv} = \frac{u'}{u} + \frac{v'}{v}$$

A rate divided by the size of the thing is a **relative rate**: the change as a share of the whole, for each unit of x. Times 100 it is a rate in per cent. So the line says:

> The relative rate of a product is the sum of the relative rates of its factors.

A firm has 250 employees and takes on 5 more each year. That is 2 per cent a year. The average pay is 40,000 dollars and rises by 1,200 a year, which is 3 per cent. The wage bill is the product, 10 million dollars. By the product rule it rises at

$$\begin{aligned} &5 \cdot 40{,}000 + 250 \cdot 1{,}200 \\[4pt] &\quad = 200{,}000 + 300{,}000 \\[4pt] &\quad = 500{,}000 \text{ dollars a year} \end{aligned}$$

That is 5 per cent of 10 million: 2 plus 3.

Three things follow at once.

**When a product stands still.** A product does not change when the two relative rates add up to zero, which means that one factor gains the per cent that the other loses. The takings of a shop are steady when the price rises by 2 per cent a year and the number of buyers falls by 2 per cent a year. Neither factor is steady. This is how a product has a level place: not because both factors are level, but because their strips cancel.

**Three factors, and more.** For a product of three, treat the first two as one factor:

$$\begin{aligned} (uvw)' &= (uv)'\,w + (uv)\,w' \\[4pt] &= u'vw + u\,v'w + uv\,w' \end{aligned}$$

Each factor takes its turn at being differentiated while the others stay as they are. A box has three faces that can grow, and each term is one slab on one face. In per cents, three relative rates add.

Steel grows by about 12 millionths of its length for each degree of warming. A steel plate has two sides that do so, and its area grows by 24 millionths for each degree. A steel block has three, and its volume grows by 36 millionths. Tables for engineers list one number for a material and leave the doubling and the tripling to the reader. This is the reason they can.

**The power rule once more.** xⁿ is a product of n equal factors. Each takes its turn, each has the derivative 1, and each leaves the other n − 1 factors standing: n terms, each $$x^{n-1}$$. That is $$n\,x^{n-1}$$. In per cents: n factors that each grow by 1 per cent give n per cent, which is the per cent rule of lesson 9.3. That lesson found the power rule by counting brackets. The product rule contains it.

A warning comes with the per cents, the same as in lesson 9.3. They add for rates, which means for small changes. For large changes the corner is back. Example 3 below is about that.

### Step 3: One over v

Before the quotient comes its simplest case: the top is 1.

Take a quantity v that is not zero, and its reciprocal $$w = \tfrac1v$$. Their product is 1, always. Think of the rectangle again, with the sides v and w. Its area is fixed. If one side grows, the other must shrink by just enough, so that the strip that is gained equals the strip that is lost.

{% include figure.html name="pq-constant" caption="A rectangle whose area must stay the same. When one side grows, the strip that is gained at the end has to be paid for by a strip of equal area along the other side. A long, low rectangle pays with a very thin strip. A short, tall one pays with a wide strip." %}

The product rule says it in symbols. The product vw is the constant 1, so its derivative is 0:

$$v'w + v\,w' = 0$$

Solve for $$w'$$, and put $$\tfrac1v$$ for w:

$$w' = -\frac{v'\,w}{v} = -\frac{v'}{v^2}$$

> **The reciprocal rule.** Where v has a derivative and is not zero,
>
> $$\left(\frac{1}{v}\right)' = -\frac{v'}{v^2}$$

One gap is left in this argument. It took for granted that $$\tfrac1v$$ has a derivative at all, and only then found out what it must be. The next section closes the gap.

Read the rule piece by piece.

**The minus.** When v rises, $$\tfrac1v$$ falls. That is so for negative v as well, as long as v does not pass through zero on the way. A reciprocal turns every climb into a descent.

**The per cents.** Divide by $$\tfrac1v$$, which is the same as multiplying by v: the relative rate of $$\tfrac1v$$ is $$-\tfrac{v'}{v}$$. The reciprocal loses the per cent that v gains. When v goes from 50 to 51, up 2 per cent, $$\tfrac1v$$ goes from 0.02 to 0.0196, down 1.96 per cent.

**The square.** In absolute terms the rate of $$\tfrac1v$$ is the rate of v divided by v². Where v is large, its reciprocal hardly moves. Where v is small, the reciprocal is touchy: the same small change of v throws it a long way. Halve v, and the reciprocal answers four times as strongly.

That third reading is the one to remember in practice. Any quantity with a small number in the bottom of a fraction reacts violently to small changes of that number: the litres that a trip needs, as the kilometres to the litre fall towards zero; the concentration of a solution, as the last of the water boils away; the countdown of the opening, as the aircraft comes to rest. Example 2 is about the second of these.

**An example.** For $$\tfrac{1}{x^2 + 1}$$ the bottom is $$v = x^2 + 1$$ with $$v' = 2x$$. So

$$\left(\frac{1}{x^2 + 1}\right)' = -\frac{2x}{(x^2 + 1)^2}$$

At x = 1 this is $$-\tfrac24 = -0.5$$. A difference quotient with the step 0.001 gives −0.49975. ✓ At x = 0 the derivative is 0, as it must be: the curve has its top there.

The motorist of lesson 9.1 needed half a page for $$T = \tfrac{90}{v}$$. With the reciprocal rule and the constant factor 90 it is one line: $$-\tfrac{90}{v^2}$$.

### Step 4: A quotient

A quotient is a product with a reciprocal: $$\tfrac{u}{v} = u \cdot \tfrac1v$$. So the two rules that are already there give the third.

$$\left(u \cdot \frac1v\right)' = u' \cdot \frac1v + u \cdot \left(-\frac{v'}{v^2}\right) = \frac{u'}{v} - \frac{u\,v'}{v^2}$$

On the common denominator v²:

> **The quotient rule.** Where u and v have derivatives and v is not zero,
>
> $$\left(\frac{u}{v}\right)' = \frac{u'v - u\,v'}{v^2}$$

The top looks like the product rule with a minus in the middle, and the minus is where slips happen: which of the two terms carries it? Do not trust a rhyme. Three cases that you can see through settle it in seconds.

- **Let only the top change.** If v is a constant, the quotient is u times a number, and it must rise when u rises. So $$u'$$ carries the plus.
- **Let only the bottom change.** If u is the constant 1, the rule must turn into the reciprocal rule, $$-\tfrac{v'}{v^2}$$. So $$v'$$ carries the minus.
- **Let top and bottom be the same.** Then the quotient is 1 and its derivative 0. And $$u'u - u\,u'$$ is 0. ✓ A version with a plus in the middle fails this at once.

**An example.** For $$q(x) = \tfrac{3x + 1}{x^2 + 2}$$ the top is u = 3x + 1 with $$u' = 3$$, and the bottom is $$v = x^2 + 2$$ with $$v' = 2x$$.

$$\begin{aligned} q'(x) &= \frac{3\,(x^2 + 2) - (3x + 1) \cdot 2x}{(x^2 + 2)^2} \\[4pt] &= \frac{-3x^2 - 2x + 6}{(x^2 + 2)^2} \end{aligned}$$

At x = 1 this is $$\tfrac{1}{9} = 0.1111$$. The values q(0.999) and q(1.001) differ by 0.00022222, and divided by 0.002 that is 0.1111. ✓

Leave the bottom as a square. Multiplying it out is work that makes the result harder to read, and the square tells you something for nothing: it is positive. So the sign of the derivative is the sign of its top.

**Per cents subtract.** Divide the quotient rule by $$\tfrac{u}{v}$$:

$$\frac{(u/v)'}{u/v} = \frac{u'}{u} - \frac{v'}{v}$$

> The relative rate of a quotient is the relative rate of the top minus the relative rate of the bottom.

A ratio of two positive quantities rises exactly when its top grows faster in per cent than its bottom. Income for each head rises when income grows faster in per cent than the number of heads. An economy that grows by 2 per cent while its population grows by 3 per cent gets poorer for each person by about 1 per cent a year, and no one in it needs to earn less than before.

**A second reading: the newcomers.** Where the bottom changes, the quotient rule can be written in another way. Check it by multiplying out:

$$\left(\frac{u}{v}\right)' = \frac{v'}{v}\left(\frac{u'}{v'} - \frac{u}{v}\right)$$

In the bracket stand two ratios. $$\tfrac{u}{v}$$ is the ratio of what is there: the average. $$\tfrac{u'}{v'}$$ is the ratio of what is being added: so much more top for each bit more bottom. Economists call it the marginal ratio. The rule says that a ratio moves towards the ratio of what is being added, and that it moves as fast as the bottom grows in relative terms. When the bottom shrinks, $$v'$$ is negative, and the ratio moves away from the ratio of what is being taken out: if a pupil above the average leaves, the average falls.

Everyone knows this rule from averages. The average mark of a class rises when the new pupil is above the average and falls when she is below it, and one new pupil moves the average of a small class more than that of a large one. The quotient rule is that piece of common sense, for quantities that change smoothly.

Lesson 9.1 met a case in its last problem: the average cost of a power station fell exactly as long as the cost of the next megawatt was below the average. There it took an argument made for that one cost curve. Put u for the cost C and v for the output P, so that $$v' = 1$$, and the second reading gives it for every cost curve there is:

$$\left(\frac{C}{P}\right)' = \frac{1}{P}\left(C' - \frac{C}{P}\right)$$

**The landing.** Now the countdown. Its top is the runway ahead, g, which shrinks at the speed of the aircraft: $$g' = -v$$. Its bottom is the speed, which shrinks at the rate of the braking, a: $$v' = -a$$. The quotient rule gives

$$T' = \frac{g'v - g\,v'}{v^2} = \frac{-v \cdot v + g \cdot a}{v^2} = -1 + \frac{g\,a}{v^2}$$

The −1 is the clock: with no braking, the countdown loses one second each second. The second part is what the braking gives back. At touchdown, with 1,500 metres and 60 metres a second, it is $$\tfrac{1{,}500\,a}{3{,}600}$$, and

| braking a | rate of T at touchdown |
| --- | --- |
| 1.0 | −1 + 0.417 = −0.583 |
| 1.2 | −1 + 0.500 = −0.500 |
| 1.5 | −1 + 0.625 = −0.375 |

These are the rates that the trainee's table measured over the first second as −0.585, −0.500 and −0.372.

And the half second? A vehicle that brakes steadily at the rate a from the speed v comes to rest after the time $$\tfrac{v}{a}$$. The distance that it covers in a time t is $$v\,t - \tfrac12 a\,t^2$$, the formula from Problem 4 of lesson 9.3 with −a for the acceleration. Put in $$t = \tfrac{v}{a}$$, and the distance to the stop is $$\tfrac{v^2}{a} - \tfrac{v^2}{2a} = \tfrac{v^2}{2a}$$. The vehicle stops in time when that distance is no more than g:

$$\begin{aligned} &\frac{v^2}{2a} \le g \\[4pt] &\text{which is}\quad \frac{g\,a}{v^2} \ge \frac12 \\[4pt] &\text{which is}\quad T' \ge -\frac12 \end{aligned}$$

So the instructor was right, and nothing in the argument is about aircraft. A driver, a cyclist or a ferry closing on a quay, with a braking that stays as it is, stops in time exactly when the time to contact shrinks by no more than half a second in each second. The gap and the speed need not be known separately. Their quotient and its rate are enough. Problem 10 shows that an eye can read both of these from the picture it sees, and Problem 13 follows the three landings to their ends.

The percentages give the same answer faster. On the damp runway the top of T loses $$\tfrac{60}{1{,}500}$$, which is 4 per cent, in each second. The bottom loses $$\tfrac{1.2}{60}$$, 2 per cent. So T loses 4 − 2 = 2 per cent of 25 seconds each second: half a second.

### Step 5: Where a quotient is level

A quotient has a level tangent line where the top of its derivative is zero:

$$u'v = u\,v'$$

Where u is not zero, divide both sides by uv, and the condition reads $$\tfrac{u'}{u} = \tfrac{v'}{v}$$: top and bottom grow by the same per cent. A quotient is level where its top and its bottom keep pace. If both are positive and the top grows faster before that place and the bottom after it, the quotient climbs and then falls, although the top may still be rising: the place is a hill. The other way round, it is a valley.

**The tablet.** Lesson 9.2 modelled the level of a painkiller in the blood by $$C(t) = \tfrac{20t}{t^2 + 4}$$ and found its derivative from the definition, in half a page. The quotient rule, with the top 20t and the bottom t² + 4:

$$C'(t) = \frac{20\,(t^2 + 4) - 20t \cdot 2t}{(t^2 + 4)^2} = \frac{20\,(4 - t^2)}{(t^2 + 4)^2}$$

It is the same result. The level peaks where 4 − t² is zero, at 2 hours, with C(2) = 5. In per cents: at 2 hours the top 20t grows by $$\tfrac1t$$, which is 50 per cent an hour, and the bottom by $$\tfrac{2t}{t^2 + 4} = \tfrac48$$, also 50 per cent an hour. Before that the dose still arriving outpaces the bottom. After it the bottom wins.

**The traffic lane.** In a problem of lesson 8.9 cars of 5 metres drove in one lane and kept a distance that grew with the speed, and the number of cars passing each second was

$$q(v) = \frac{v}{5 + v + 0.08\,v^2}$$

That lesson proved that a best speed exists, and it said that its theorem gives no place: finding places is the business of Stage 9. The quotient rule is the tool:

$$\begin{aligned} &q'(v) \\[4pt] &\quad = \frac{1 \cdot (5 + v + 0.08\,v^2) - v\,(1 + 0.16\,v)}{(5 + v + 0.08\,v^2)^2} \\[4pt] &\quad = \frac{5 - 0.08\,v^2}{(5 + v + 0.08\,v^2)^2} \end{aligned}$$

The middle terms cancel. The flow is largest where 0.08 v² = 5, at v = 7.906 metres a second, which is 28 kilometres an hour. Lesson 8.9 reached the same speed with an inequality that happens to fit this fraction. The derivative does not need the fraction to be of a lucky shape.

This is also what lesson 3.7 owed. It sketched rational functions and said that their hills and valleys would wait for Stage 9. They sit where $$u'v = u\,v'$$, and since the bottom of the derivative is a square, the sign of $$u'v - u\,v'$$ tells a hill from a valley: plus before and minus after is a hill.

**A function divided by its own variable.** Many useful quotients have the plain variable as their bottom: cost for each unit, energy for each metre, distance for each litre. For $$\tfrac{f(x)}{x}$$ the quotient rule gives

$$\left(\frac{f(x)}{x}\right)' = \frac{f'(x) \cdot x - f(x)}{x^2} = \frac1x\left(f'(x) - \frac{f(x)}{x}\right)$$

It is level where $$f'(x) = \tfrac{f(x)}{x}$$. Both sides are slopes that can be seen in a graph of f. $$\tfrac{f(x)}{x}$$ is the slope of the straight line from the origin to the point on the curve. $$f'(x)$$ is the slope of the tangent line there. They are equal where the line from the origin touches the curve.

The godwit of lesson 9.3 shows it. Her power was $$P(v) = \tfrac{81}{v} + 0.0016\,v^3$$, and the energy for each metre was $$\tfrac{P(v)}{v}$$. Lesson 9.3 wrote that quotient out as a sum of powers. Now it is not necessary. Lay a ruler through the origin of the graph of P and turn it down until it only just touches the curve. It touches at 15 metres a second: there P is 10.8 watts, the line from the origin has the slope 10.8 ÷ 15 = 0.72, and $$P'(15) = -0.36 + 1.08 = 0.72$$. ✓ Textbooks of flight find the speed for the longest range of an aircraft in just this way, with a line from the origin that touches the power curve.

{% include figure.html name="pq-origin" caption="The power of the godwit against her speed. The line from the origin to a point of the curve has the slope P ÷ v, the energy for each metre. The lowest such line is the one that touches the curve, at 15 metres a second. The lowest point of the curve itself is somewhere else, at 11.4." %}

{% include viz.html type="function-plot" family="share" caption="A curve f, the line from the origin to one of its points, and the tangent line at that point. The slope of the first line is the average f ÷ x, and the slope of the second is the rate f′. Move the point. Watch the average fall while the tangent line is flatter than the line from the origin, and find the place where the two lines are one." %}

### Step 6: Choose the road before you walk

The two rules work wherever both parts have a derivative and no bottom is zero. They are not always the shortest way, and the longer the way, the more slips. Look at the function first.

| function | cheaper as | derivative |
| --- | --- | --- |
| $$\tfrac{x^2 + 2}{x}$$ | $$x + 2x^{-1}$$ | $$1 - \tfrac{2}{x^2}$$ |
| $$(3x - 2)(x + 4)$$ | $$3x^2 + 10x - 8$$ | $$6x + 10$$ |
| $$\tfrac{7}{x^2 + 1}$$ | 7 times a reciprocal | $$-\tfrac{14x}{(x^2 + 1)^2}$$ |
| $$\tfrac{2x + 1}{x - 3}$$ | $$2 + \tfrac{7}{x - 3}$$ | $$-\tfrac{7}{(x - 3)^2}$$ |
| $$x\sqrt{x}$$ | a product | $$\tfrac32\sqrt{x}$$ |

A single power in the bottom divides out, and lesson 9.3 does the rest. Two short brackets are quicker multiplied out. A constant on top is a constant factor, and the quotient rule with $$u' = 0$$ is wasted effort. When top and bottom have the same degree, divide first, as in lesson 5.9: 2x + 1 is 2(x − 3) + 7.

The last row pays a debt. Lesson 9.3 proved the power rule for whole exponents and for single roots and left an exponent such as $$\tfrac32$$ open. But $$x^{3/2}$$ is x times $$\sqrt{x}$$, and the product rule gives

$$1 \cdot \sqrt{x} + x \cdot \frac{1}{2\sqrt{x}} = \sqrt{x} + \frac{\sqrt{x}}{2} = \frac32\,x^{1/2}$$

That is the power rule with $$n = \tfrac32$$.

Three habits keep the long cases safe.

- **Write u, v, u′ and v′ in a small list before you combine them.** Most slips are made by doing two things in one line.
- **Leave the bottom as a square, and factor the top.** The zeros of the top are the level places, and its sign is the sign of the derivative.
- **Check one value with a difference quotient.** It takes half a minute, and a sign slip in the top hardly ever survives it. Avoid x = 0: there the term with the wrong sign is often zero, and the slip does not show.

### Step 7: Where these rules stop

**A bracket to a power.** $$(x^2 + 1)^2$$ is a product of two equal factors, and the product rule gives

$$\begin{aligned} &(u \cdot u)' = u'u + u\,u' = 2u\,u' \\[4pt] &\text{here}\quad 2\,(x^2 + 1) \cdot 2x \end{aligned}$$

For a cube, take u² as one factor: $$(u^2 \cdot u)' = 2u\,u' \cdot u + u^2 \cdot u' = 3u^2\,u'$$. The pattern goes on: for every whole number n,

$$(u^n)' = n\,u^{n-1} \cdot u'$$

It is the power rule, with one more factor at the end: the rate of the inside. For u = x that factor is 1, and it was never seen. Lesson 9.5 shows that this is one case of a rule for every function of a function. Until then, whole powers of a bracket are within reach, and $$\sqrt{x^2 + 1}$$ is not.

**An exponent that moves.** 2ˣ is still neither a product of a fixed number of factors nor a quotient. Lesson 9.6.

**A factor without a derivative.** The rules promise a derivative of the product where both factors have one. Where a factor has none, the rules say nothing at all, and that is not the same as saying that the product has none. The function $$x \cdot \lvert x \rvert$$ is x² on the right of 0 and −x² on the left. The factor $$\lvert x \rvert$$ has a corner at 0. The product has the difference quotient $$\tfrac{h\,\lvert h \rvert}{h} = \lvert h \rvert$$ there, which goes to 0. So the product has a derivative at 0, and its tangent line there is level. (The corner is not gone. It has moved into the derivative, which is $$2\,\lvert x \rvert$$.) When a rule is silent, go back to the definition.

**A bottom that reaches zero.** The quotient rule holds where v is not zero. Where v is zero the quotient does not exist, and on the two sides of such a place it behaves like two different functions. A statement such as "the derivative is negative, so the quotient keeps falling" holds on each side and not across the gap. Problem 4 has a hill that lies below its valley for this reason.

## Where the formula comes from

Step 1 argued from a picture, and Step 3 left a gap open. Here are the proofs. They use the limit laws of lesson 8.3 and one fact from lesson 9.1: a function that has a derivative at a place is continuous there.

**The product rule.** Let u and v have derivatives at x. The change of the product over a step h can be split into two pieces by adding and subtracting u(x) · v(x + h):

$$\begin{aligned} &u(x+h)\,v(x+h) - u(x)\,v(x) \\[4pt] &\quad = \bigl(u(x+h) - u(x)\bigr)\,v(x+h) \\[4pt] &\quad {} + u(x)\,\bigl(v(x+h) - v(x)\bigr) \end{aligned}$$

In the picture, the first piece is a strip that runs along the whole new side, so it has taken the corner with it. Divide by h:

$$\begin{aligned} &\frac{u(x+h) - u(x)}{h} \cdot v(x+h) \\[4pt] &\quad {} + u(x) \cdot \frac{v(x+h) - v(x)}{h} \end{aligned}$$

Let h go to 0. The first quotient goes to $$u'(x)$$ and the second to $$v'(x)$$, by the definition of the derivative. And v(x + h) goes to v(x), because v is continuous at x. By the laws for sums and products of limits the whole expression goes to

$$u'(x)\,v(x) + u(x)\,v'(x)$$

Look at where continuity was needed: at the factor v(x + h), which is where the corner hides. If v could jump at x, the corner would not fade, and the rule would fail. Having a derivative rules the jump out.

**The reciprocal rule.** Let v have a derivative at x, with v(x) not zero. Since v(x + h) goes to v(x), it stays away from zero once h is small enough: by the definition of the limit in lesson 8.8, with half of $$\lvert v(x) \rvert$$ as the tolerance. So $$\tfrac{1}{v(x+h)}$$ exists for all small h, and on a common denominator

$$\begin{aligned} &\frac{1}{h}\left(\frac{1}{v(x+h)} - \frac{1}{v(x)}\right) \\[4pt] &\quad = -\,\frac{v(x+h) - v(x)}{h} \cdot \frac{1}{v(x)\,v(x+h)} \end{aligned}$$

The quotient goes to $$v'(x)$$. The product v(x) v(x + h) goes to v(x)², which is not zero, so the law for a quotient of limits applies. The limit exists, and it is

$$-\frac{v'(x)}{v(x)^2}$$

That closes the gap of Step 3. The reciprocal has a derivative wherever v has one and is not zero, and Step 3 found the right value for it.

**The quotient rule.** $$\tfrac{u}{v}$$ is the product of u and $$\tfrac1v$$. Both factors have derivatives, so the product rule applies:

$$\left(\frac{u}{v}\right)' = u' \cdot \frac{1}{v} + u \cdot \left(-\frac{v'}{v^2}\right) = \frac{u'v - u\,v'}{v^2}$$

**Any number of factors.** Claim: the derivative of a product of n factors is a sum of n terms, and in each term one factor is differentiated while all the others stand. For two factors that is the product rule. Suppose it holds for n factors, and take n + 1 of them. Treat the first n as a single factor U and the last as v. Then $$(Uv)' = U'v + U\,v'$$. By the supposition $$U'$$ is a sum of n terms in which one of the first n factors is differentiated, and the factor v joins each of them. The last term, $$U\,v'$$, is the one in which v is differentiated. That makes n + 1 terms of the kind claimed. By induction, as in lesson 5.5, the claim holds for every n.

Let all n factors be the same function u. Then all n terms are equal, and

$$(u^n)' = n\,u^{n-1}\,u'$$

For a negative whole exponent, combine this with the reciprocal rule:

$$\left(u^{-n}\right)' = \left(\frac{1}{u^n}\right)' = -\frac{n\,u^{n-1}\,u'}{u^{2n}} = -n\,u^{-n-1}\,u'$$

So the pattern "exponent down, exponent lowered by one, times the rate of the inside" holds for every whole exponent, positive or negative. With u = x it is the power rule of lesson 9.3, proved again by another road.

**The rules before the limit.** For a step of any size, with Δu and Δv for the changes of u and v:

$$\begin{aligned} \Delta(uv) &= \Delta u \cdot v + u \cdot \Delta v + \Delta u \cdot \Delta v \\[4pt] \Delta\!\left(\frac{1}{v}\right) &= -\frac{\Delta v}{v\,(v + \Delta v)} \\[4pt] \Delta\!\left(\frac{u}{v}\right) &= \frac{\Delta u \cdot v - u \cdot \Delta v}{v\,(v + \Delta v)} \end{aligned}$$

All three are exact, and each is one line of algebra. Compare them with the rules. The product has a corner in addition. The two quotients have the same top as their rules, and in the bottom one v is the old value and the other the new one. When the step is small, the old and the new v are nearly equal, and the bottom is nearly v². That is the whole difference between a rate and a change over a year, and Example 3 turns on it.

**Rebuild, do not memorise.** For the product rule, draw the rectangle and its two strips. For the quotient rule, do not try to recall which term carries the minus. Write $$q = \tfrac{u}{v}$$ as u = q · v and use the product rule on that:

$$u' = q'v + q\,v' \qquad\text{so}\qquad q' = \frac{u' - q\,v'}{v}$$

Put $$\tfrac{u}{v}$$ back for q and it is the quotient rule. It is also a good form in its own right: the rate of the top, minus what the growing bottom takes away at the present ratio, shared out over the bottom. And if any doubt is left, take a calculator and one small step.

## Worked by hand

### Example 1: A wire that must get hot

**Asked.** A model maker cuts blocks of foam with a hot wire: a thin wire stretched in a bow and heated by a current. Her wire has a resistance of 6 ohms for each metre. Her supply is a pack of eight small cells in a row. It gives 12 volts, and like every battery it has a resistance of its own, here 3 ohms, in line with whatever is connected to it.

The current is the voltage divided by the whole resistance in the circuit. The heat that a resistance gives off is the current squared times that resistance. So a wire of x metres carries the current $$\tfrac{12}{6x + 3}$$ amperes, and takes up the power

$$P(x) = \left(\frac{12}{6x + 3}\right)^2 \cdot 6x = \frac{96\,x}{(2x + 1)^2} \text{ watts}$$

(a) Which length of wire takes up the most power, and how much is that? (b) What share of the energy of the pack reaches the wire, and how does that share change with the length? (c) Foam is cut by the temperature of the wire, and the temperature goes with the watts on each metre of it. How do they change with the length? (d) She needs 20 watts on each metre and wants the bow as wide as she can have it. Which length is that?

**Plan.** Three quantities are asked for, and each is a quotient in x: the power, the share, and the watts for each metre. Differentiate each. The sign of the derivative says whether a longer wire raises or lowers the quantity, and a change of sign marks a best length. Check one derivative with a difference quotient.

**Work.** (a) The top is u = 96x with $$u' = 96$$. The bottom is $$v = (2x + 1)^2 = 4x^2 + 4x + 1$$ with $$v' = 8x + 4 = 4\,(2x + 1)$$. The quotient rule:

$$P'(x) = \frac{96\,(2x + 1)^2 - 96x \cdot 4\,(2x + 1)}{(2x + 1)^4}$$

Both terms of the top contain 96 (2x + 1). Take it out, and one factor 2x + 1 cancels against the bottom:

$$\begin{aligned} P'(x) &= \frac{96\,(2x + 1)\,\bigl((2x + 1) - 4x\bigr)}{(2x + 1)^4} \\[4pt] &= \frac{96\,(1 - 2x)}{(2x + 1)^3} \end{aligned}$$

For a length x above 0 the bottom is positive. The top is positive below x = 0.5 and negative above. So the power rises up to half a metre and falls after it. At half a metre

$$P(0.5) = \frac{48}{2^2} = 12 \text{ watts}$$

Half a metre of this wire has 3 ohms: the resistance of the pack itself.

Check the derivative at x = 1, where the formula gives $$-\tfrac{96}{27} = -3.556$$. The values are P(0.999) = 10.670222 and P(1.001) = 10.663111. Their difference, divided by 0.002, is −3.556. ✓

(b) The pack gives its energy to 6x + 3 ohms, and 6x of them are the wire. The share that reaches the wire is

$$\begin{aligned} s(x) &= \frac{6x}{6x + 3} = \frac{2x}{2x + 1} \\[4pt] s'(x) &= \frac{2\,(2x + 1) - 2x \cdot 2}{(2x + 1)^2} = \frac{2}{(2x + 1)^2} \end{aligned}$$

This derivative is positive for every length. The share always rises with the length and never has a best value. At half a metre it is $$\tfrac12$$. At the length of most power, half of the energy heats the cells.

(c) The watts on each metre are the power divided by the length:

$$w(x) = \frac{P(x)}{x} = \frac{96}{(2x + 1)^2}$$

The top is a constant, so the reciprocal rule does it, with the same v as in (a):

$$w'(x) = -\frac{96 \cdot 4\,(2x + 1)}{(2x + 1)^4} = -\frac{384}{(2x + 1)^3}$$

That is negative for every length. A longer wire is always a cooler wire.

| length in m | power in W | share | W on each m |
| --- | --- | --- | --- |
| 0.25 | 10.67 | 0.33 | 42.7 |
| 0.5 | 12.00 | 0.50 | 24.0 |
| 1 | 10.67 | 0.67 | 10.7 |
| 2 | 7.68 | 0.80 | 3.8 |

(d) Since w falls with the length, the widest bow is the one that only just reaches 20 watts a metre:

$$\begin{aligned} &\frac{96}{(2x + 1)^2} = 20 \\[4pt] &(2x + 1)^2 = 4.8 \\[4pt] &2x + 1 = 2.1909 \\[4pt] &x = 0.595 \end{aligned}$$

She can use up to 59 centimetres.

{% include figure.html name="pq-wire" caption="Three answers to one change. As the wire gets longer, the power that it takes up passes a top at half a metre, the share of the energy that reaches it climbs all the way, and the watts on each metre fall all the way. The dashed line marks half a metre, where the wire has the resistance of the pack." %}

**Close.** *One change, three verdicts.* A longer wire is better for the share, worse for the temperature, and better and then worse for the power. No length is best as such. A length is best for a purpose, and the derivative of the quantity that the purpose names decides it. The model maker's purpose named the watts on each metre, so the top of the power curve, the one best value on the page, was not her answer. It only happens to lie near it.

*A level top is forgiving.* Between 0.4 and 0.6 metres the power stays between 11.85 and 12 watts. It changes by little more than one part in a hundred, because the derivative is zero in the middle of that stretch. Over the same stretch the watts on each metre go from 29.6 down to 19.8, a drop of a third. A quantity near its best value does not care much about small changes. That leaves the choice free to be made by the quantities that do care.

*The rule behind (a).* Write R for the resistance of whatever is connected and r for that of the source, and the power is $$\tfrac{144\,R}{(R + r)^2}$$, with the derivative $$\tfrac{144\,(r - R)}{(R + r)^3}$$. It is zero at R = r for every source. A source gives the most power to a load of its own resistance, and then it wastes as much as it delivers. A power station never works at that point. A radio aerial often works near it, because the faint signal is all it has.

**Answer:** (a) The most power is 12 watts, at 0.5 metres, where the wire has the 3 ohms of the pack. (b) The share is $$\tfrac{2x}{2x + 1}$$. It rises with every added length and is one half at 0.5 metres. (c) The watts on each metre are $$\tfrac{96}{(2x + 1)^2}$$, and they fall with every added length. (d) At most 0.595 metres.

### Example 2: Your move. The last minutes of a boil

Maple syrup is made by boiling the water out of the sap of the tree. Sap is thin: about 20 grams of sugar in each litre. Syrup is ready at about 870 grams in each litre. A sugar maker fills her pan with 600 litres of sap, and her fire boils off 30 litres of water an hour. The steam takes no sugar with it.

Write V for the litres in the pan and c for the grams of sugar in each litre. The pan then holds c · V grams of sugar.

(a) The sugar in the pan stays the same while c and V both change. Write down what the product rule says about that, and find how fast c rises at the start.

(b) How fast does c rise when 50 litres are left? How fast when the syrup is ready?

(c) Write c as a function of V, and then of the time t in hours. Differentiate the second one with the reciprocal rule, and compare with (b). How many times faster does c rise at the end than at the start, and where does that number come from?

(d) Late one evening 50 litres are left, at 240 grams a litre. The level in the pan still falls by 30 litres an hour, but her instrument shows c rising by only 120 grams a litre in each hour. What is happening to the sugar?

Work each part before you open it.

<details class="check" markdown="1"><summary>Parts (a) and (b): a product that stands still</summary>

(a) The sugar is the product cV, and it is constant, so its derivative with respect to time is 0:

$$c'V + c\,V' = 0 \qquad\text{so}\qquad c' = -\frac{c\,V'}{V}$$

At the start c = 20, V = 600 and $$V' = -30$$:

$$c' = \frac{20 \cdot 30}{600} = 1 \text{ gram a litre in each hour}$$

In per cents: the pan loses 30 of its 600 litres in an hour, which is 5 per cent. A product stands still when one factor gains the per cent that the other loses. So c gains 5 per cent of 20 in an hour.

(b) With 50 litres left the sugar is still 12,000 grams, so c = 240. Then

$$c' = \frac{240 \cdot 30}{50} = 144 \text{ grams a litre in each hour}$$

The syrup is ready at c = 870, which is at $$V = \tfrac{12{,}000}{870} = 13.793$$ litres:

$$c' = \frac{870 \cdot 30}{13.793} = 1{,}892 \text{ grams a litre in each hour}$$

That is 31.5 grams a litre in each minute. The fire has not changed. It still takes 30 litres an hour, half a litre a minute. But half a litre is now 3.6 per cent of what is left in the pan.

</details>

<details class="check" markdown="1"><summary>Parts (c) and (d): the square in the bottom, and a loss</summary>

(c) The sugar is 20 · 600 = 12,000 grams, so $$c = \tfrac{12{,}000}{V}$$. The pan holds V = 600 − 30t litres after t hours, so

$$c(t) = \frac{12{,}000}{600 - 30t}$$

The bottom is v = 600 − 30t with $$v' = -30$$. The reciprocal rule, with the constant factor 12,000:

$$c'(t) = -12{,}000 \cdot \frac{-30}{(600 - 30t)^2} = \frac{360{,}000}{V^2}$$

At V = 600 this is 1. At V = 50 it is 144. At V = 13.793 it is 1,892, as in (b). ✓

The rate at the end is 1,892 times the rate at the start. The volume has shrunk by the factor 600 ÷ 13.793 = 43.5, and the rate goes with one over the square of the volume: 43.5² = 1,892. In terms of the concentration, $$c' = \tfrac{c^2}{400}$$: each doubling of the concentration makes it rise four times as fast.

The syrup is ready after $$\tfrac{600 - 13.793}{30} = 19.54$$ hours. In the first of those hours the concentration rose by about 1 gram a litre. In the last minute it rises by more than 30.

(d) The sugar in the pan changes at the rate

$$\begin{aligned} (cV)' &= c'V + c\,V' = 120 \cdot 50 + 240 \cdot (-30) \\[4pt] &= 6{,}000 - 7{,}200 = -1{,}200 \text{ grams an hour} \end{aligned}$$

If no sugar were lost, the two terms would cancel, and c would rise by 144 as in (b). It rises by 120, so 1.2 kilograms of sugar an hour are leaving the liquid. Steam does not carry sugar. It is burning onto the bottom of the pan, or foam is going over the side. The product rule, used as a balance sheet, has found a loss that neither reading shows by itself.

</details>

{% include figure.html name="pq-syrup" caption="The concentration of the sugar during the boil. For most of a day the curve creeps upward. In the last hour it climbs more than twice as far as in all the hours before. The fire boils off the same half litre in every minute, and that half litre is a larger and larger share of what is left." %}

**Answer:** (a) $$c'V + c\,V' = 0$$, and c rises by 1 gram a litre in each hour at the start. (b) By 144 grams a litre in each hour at 50 litres, and by 1,892 when the syrup is ready. (c) $$c' = \tfrac{360{,}000}{V^2}$$, 1,892 times faster at the end, the square of the factor 43.5 by which the volume has shrunk. (d) Sugar is being lost at 1.2 kilograms an hour.

### Example 3: Off the usual path. Per cents that do not subtract

**Asked.** In a year of very high inflation the wages in a country rise by 80 per cent and the prices by 60 per cent. A union states: "What a wage buys is the wage divided by the price level. The per cents of a quotient subtract. So our members can buy 20 per cent more than a year ago." Is that right?

**The wrong turn.** The rule of Step 4 is about relative rates: about what happens in a moment, or in a step so small that the bottom of the fraction has hardly moved. The union has used it on the changes of a whole year, in which the bottom grew by more than half.

**Plan.** Compute the quotient itself, new and old. Then find the missing part with the exact formula for a change of a quotient from the last section, and judge from it when the rule may be used.

**Work.** Call last year's wage 1 and last year's price level 1. This year they are 1.8 and 1.6.

$$\frac{1.8}{1.6} = 1.125$$

A wage buys 12.5 per cent more than a year ago, not 20.

Where did the other 7.5 go? Write a for the relative change of the top and b for that of the bottom. The exact formula, with u = v = 1, Δu = a and Δv = b:

$$\Delta\!\left(\frac{u}{v}\right) = \frac{a \cdot 1 - 1 \cdot b}{1 \cdot (1 + b)} = \frac{a - b}{1 + b}$$

The rule gives a − b. The truth is a − b divided by 1 + b, the factor by which the bottom has grown in the meantime. Each of the 20 extra units of wage has to be spent at the new prices, which are 1.6 times the old ones: 20 ÷ 1.6 = 12.5. The rule is too high by

$$(a - b) - \frac{a - b}{1 + b} = \frac{(a - b)\,b}{1 + b} = \frac{0.2 \cdot 0.6}{1.6} = 0.075$$

In a calm year the same formula is harmless. With wages up 4 per cent and prices up 3 per cent it gives $$\tfrac{0.01}{1.03} = 0.0097$$. The rule says 1 per cent and the truth is 0.97.

{% include figure.html name="pq-real" caption="What a wage buys when wages rise by 20 points more than prices. The rule of subtracting per cents says 20 per cent more whatever the inflation is. The true gain is 20 divided by the factor by which prices have grown. At low inflation the two agree. At 60 per cent inflation the true gain is 12.5." %}

**Close.** *Is the rule wrong, then?* No. If wages rise at a rate of 80 per cent a year at this moment and prices at 60, then what a wage buys rises at a rate of 20 per cent a year at this moment. That is exact. But a rate of 80 per cent a year is not the same thing as a rise of 80 per cent over the year, just as a speed of 80 kilometres an hour is not a trip of 80 kilometres.

*The product has the same trap.* A shop raises a price by 20 per cent and loses 20 per cent of its buyers. The per cents add up to zero, but the takings are 1.2 · 0.8 = 0.96 of what they were. The missing 4 per cent is the corner of the rectangle, 0.2 times 0.2.

*How to notice:* look at the size of the per cents before you add or subtract them. The miss is about the product of two of them: a · b for a product, (a − b) · b for a quotient. For 3 and 4 per cent that is about a thousandth, and you may add and subtract freely. From about 10 per cent on, multiply and divide the factors instead: 1.8 ÷ 1.6, not 80 − 60. Lesson 9.6 finds a scale on which changes of any size add exactly.

**Answer:** No. A wage buys 12.5 per cent more, since 1.8 ÷ 1.6 = 1.125. Subtracting per cents is exact for rates and close for small changes, and it is too high here by $$\tfrac{(a - b)\,b}{1 + b}$$, which is 7.5 points.

## What people get wrong

- **The derivative of a product is the product of the derivatives, and the same for a quotient.** The product of the rates is the corner of the rectangle, the one piece that fades. The quotient of the rates is not even a rate: for the landing it was 50 seconds, the time until the aircraft stands. *How to notice:* the unit is wrong. And the smallest test fails: x · x has the derivative 2x, and 1 · 1 is 1.
- **The minus in the quotient rule can stand in front of either term.** It belongs to the term with $$v'$$. With the terms swapped, every hill becomes a valley. *How to notice:* let only the top change. A quotient with a growing top and a fixed bottom grows, so $$u'$$ must carry the plus. The test with u = v does not help here: with the terms swapped the result is 0 as well. It catches only a plus in the middle.
- **The bottom of the quotient rule is v.** It is v². *How to notice:* try $$\tfrac1x$$, whose derivative you know to be $$-\tfrac{1}{x^2}$$. Or try one value: a formula with a missing square can agree with the right one at a single lucky place, as in Problem 5, so try a second.
- **A quotient is level where its top is level.** It is level where top and bottom grow by the same per cent. The top of the tablet's curve, 20t, never stops rising, and the level in the blood still peaks at two hours. *How to notice:* set the whole top of the derivative, $$u'v - u\,v'$$, to zero, and not $$u'$$.
- **A fraction calls for the quotient rule.** A single power in the bottom divides out. A constant on top is a constant factor. A top of the same degree as the bottom can be divided first. Each of these is shorter and has fewer places for a slip. *How to notice:* look at the function for five seconds before you write. If the quotient rule gives a top in which nearly everything cancels, there was a shorter road.
- **An average that falls means that the newest value is falling.** It means that the newest value is below the average. The cost of the next megawatt can rise for a long time while the average cost still falls, as long as the first stays below the second. *How to notice:* compare the rate with the average, never with what the rate was before.
- **Per cents add and subtract for changes of any size.** They add and subtract for rates. For changes the corner is back: plus 20 per cent and minus 20 per cent make minus 4, and 80 per cent over 60 per cent is 12.5 and not 20. *How to notice:* multiply two of the per cents. If the result matters to you, multiply and divide the factors instead.
- **Where a rule cannot be used, there is no derivative.** The rules promise a derivative when both parts have one. When a part has none, they promise nothing either way. $$x \cdot \lvert x \rvert$$ has a derivative at 0 although one factor has a corner there. *How to notice:* the rule broke down, so go back to the difference quotient.
- **A derivative of one sign means that the function goes one way.** On an interval, yes. A quotient whose bottom passes through zero lives on two intervals, and it can fall on both and still be higher on the second. *How to notice:* mark the zeros of the bottom before you compare two values, and compare only values on the same side.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Differentiate with the product rule. Then check (b) and (e) by multiplying out first.

- (a) $$(x^2 + 1)(x^3 - 2)$$
- (b) $$(3x - 4)(2x + 5)$$
- (c) $$x^2 \cdot \sqrt{x}$$
- (d) $$\left(x + \tfrac1x\right)\left(x - \tfrac1x\right)$$
- (e) $$(2t - 1)(t^2 + t + 1)$$
- (f) $$x\,(x - 1)(x - 2)$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The factors have the derivatives 2x and 3x²:

$$\begin{aligned} &2x\,(x^3 - 2) + (x^2 + 1) \cdot 3x^2 \\[4pt] &\quad = 2x^4 - 4x + 3x^4 + 3x^2 \\[4pt] &\quad = 5x^4 + 3x^2 - 4x \end{aligned}$$

(b) $$3\,(2x + 5) + (3x - 4) \cdot 2 = 12x + 7$$. Multiplied out, the product is 6x² + 7x − 20, with the derivative 12x + 7. ✓

(c) $$2x \cdot \sqrt{x} + x^2 \cdot \tfrac{1}{2\sqrt{x}} = 2x\sqrt{x} + \tfrac12 x\sqrt{x} = \tfrac52\,x^{3/2}$$. The product is $$x^{5/2}$$, and this is the power rule for the exponent $$\tfrac52$$.

(d) Write the factors as $$x + x^{-1}$$ and $$x - x^{-1}$$. Their derivatives are $$1 - x^{-2}$$ and $$1 + x^{-2}$$.

$$\begin{aligned} &(1 - x^{-2})(x - x^{-1}) + (x + x^{-1})(1 + x^{-2}) \\[4pt] &\quad = \bigl(x - 2x^{-1} + x^{-3}\bigr) \\[4pt] &\quad {} + \bigl(x + 2x^{-1} + x^{-3}\bigr) \\[4pt] &\quad = 2x + \frac{2}{x^3} \end{aligned}$$

The product is $$x^2 - \tfrac{1}{x^2}$$, and lesson 9.3 gives the same at sight. The long way was not the wise one here.

(e) $$2\,(t^2 + t + 1) + (2t - 1)(2t + 1) = 2t^2 + 2t + 2 + 4t^2 - 1 = 6t^2 + 2t + 1$$. Multiplied out, the product is 2t³ + t² + t − 1, with the derivative 6t² + 2t + 1. ✓

(f) Three factors, each differentiated in its turn, and each has the derivative 1:

$$\begin{aligned} &(x - 1)(x - 2) + x\,(x - 2) + x\,(x - 1) \\[4pt] &\quad = 3x^2 - 6x + 2 \end{aligned}$$

**Check.** For (a) at x = 1 the formula gives 5 + 3 − 4 = 4. The product is −2 at 1 and −1.995989 at 1.001, so the quotient is 4.011. ✓ For (f) at x = 1 the first and the third term contain the factor x − 1 and vanish. What is left is x(x − 2) = −1, and the formula gives 3 − 6 + 2 = −1. ✓

**Answer:** (a) $$5x^4 + 3x^2 - 4x$$. (b) 12x + 7. (c) $$\tfrac52\,x^{3/2}$$. (d) $$2x + \tfrac{2}{x^3}$$. (e) 6t² + 2t + 1. (f) 3x² − 6x + 2.

</details>

**2.** Differentiate with the quotient rule, or with the reciprocal rule where the top is a constant. Leave each bottom as a square.

- (a) $$\tfrac{x}{x + 1}$$
- (b) $$\tfrac{2x - 1}{x^2 + 3}$$
- (c) $$\tfrac{5}{4 - x}$$
- (d) $$\tfrac{x^2}{x - 2}$$
- (e) $$\tfrac{t^2 - 1}{t^2 + 1}$$
- (f) $$\tfrac{\sqrt{x}}{x + 1}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\frac{1 \cdot (x + 1) - x \cdot 1}{(x + 1)^2} = \frac{1}{(x + 1)^2}$$

(b) $$\frac{2\,(x^2 + 3) - (2x - 1) \cdot 2x}{(x^2 + 3)^2} = \frac{-2x^2 + 2x + 6}{(x^2 + 3)^2}$$

(c) The bottom is v = 4 − x with $$v' = -1$$. The reciprocal rule with the factor 5: $$-5 \cdot \tfrac{-1}{(4 - x)^2} = \tfrac{5}{(4 - x)^2}$$. Two minus signs make a plus, and that is right: as x rises towards 4, the bottom shrinks and the fraction grows.

(d) $$\frac{2x\,(x - 2) - x^2 \cdot 1}{(x - 2)^2} = \frac{x^2 - 4x}{(x - 2)^2} = \frac{x\,(x - 4)}{(x - 2)^2}$$

(e) $$\frac{2t\,(t^2 + 1) - (t^2 - 1) \cdot 2t}{(t^2 + 1)^2} = \frac{4t}{(t^2 + 1)^2}$$

(f) The top has the derivative $$\tfrac{1}{2\sqrt{x}}$$, the bottom has 1. The top of the result is

$$\frac{x + 1}{2\sqrt{x}} - \sqrt{x} = \frac{x + 1 - 2x}{2\sqrt{x}} = \frac{1 - x}{2\sqrt{x}}$$

so the derivative is $$\frac{1 - x}{2\sqrt{x}\,(x + 1)^2}$$.

**Check.** For (b) at x = 1 the formula gives $$\tfrac{6}{16} = 0.375$$. The quotient has the values 0.25 at 1 and 0.250375 at 1.001, and the difference quotient is 0.375. ✓ For (e) the derivative is 0 at t = 0, as it should be: the function has the same value at t and −t, and its lowest point, −1, in the middle. For (f) the derivative is zero at x = 1 and negative after it. The top $$\sqrt{x}$$ never stops growing, and the quotient still has a top of its own, at 1.

**Answer:** (a) $$\tfrac{1}{(x + 1)^2}$$. (b) $$\tfrac{-2x^2 + 2x + 6}{(x^2 + 3)^2}$$. (c) $$\tfrac{5}{(4 - x)^2}$$. (d) $$\tfrac{x\,(x - 4)}{(x - 2)^2}$$. (e) $$\tfrac{4t}{(t^2 + 1)^2}$$. (f) $$\tfrac{1 - x}{2\sqrt{x}\,(x + 1)^2}$$.

</details>

**3.** For each function, find the shortest road to its derivative, and take it. One of them should be done both ways as a check.

- (a) $$\tfrac{x^3 - 4x}{x^2}$$
- (b) $$(x + 2)^2$$
- (c) $$\tfrac{4x + 3}{2x - 1}$$
- (d) $$\tfrac{3}{x^4}$$
- (e) $$\tfrac{x^2 - 9}{x - 3}$$
- (f) $$(x - 1)(x + 1)(x^2 + 1)$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Divide through: $$x - 4x^{-1}$$. The derivative is $$1 + \tfrac{4}{x^2}$$.

(b) Multiply out: x² + 4x + 4, with the derivative 2x + 4. Or use $$(u^2)' = 2u\,u'$$ from Step 7 with u = x + 2 and $$u' = 1$$: 2(x + 2).

(c) Top and bottom have the same degree, so divide first: 4x + 3 = 2(2x − 1) + 5, and the function is $$2 + \tfrac{5}{2x - 1}$$. The 2 leaves nothing. The reciprocal rule with $$v' = 2$$ gives $$-\tfrac{10}{(2x - 1)^2}$$.

(d) $$3x^{-4}$$ gives $$-12x^{-5} = -\tfrac{12}{x^5}$$. The quotient rule would give the same by a detour, $$\tfrac{0 \cdot x^4 - 3 \cdot 4x^3}{x^8}$$, which still has to be shortened.

(e) The top is (x − 3)(x + 3). For every x except 3 the function is x + 3, and the derivative is 1. At x = 3 the function does not exist, and neither does a derivative.

(f) The first two factors make x² − 1, and with the third, x⁴ − 1. The derivative is 4x³.

**Check.** (c) once more, with the quotient rule: $$\tfrac{4\,(2x - 1) - (4x + 3) \cdot 2}{(2x - 1)^2} = \tfrac{8x - 4 - 8x - 6}{(2x - 1)^2} = -\tfrac{10}{(2x - 1)^2}$$. ✓ Everything with x in the top cancelled. That is the sign of a shorter road.

**Answer:** (a) $$1 + \tfrac{4}{x^2}$$. (b) 2x + 4. (c) $$-\tfrac{10}{(2x - 1)^2}$$. (d) $$-\tfrac{12}{x^5}$$. (e) 1, for x not 3. (f) 4x³.

</details>

**4.** A hill below a valley. Let

$$f(x) = \frac{x^2 + 3}{x - 1}$$

- (a) Find $$f'$$ and write its top in factors. Where is the tangent line level?
- (b) Decide for each level place whether it is a hilltop or a valley.
- (c) Compute f at both places. Which is higher? How is that possible?
- (d) Someone argues: "$$f'$$ is negative at 0 and still negative at 2, so f has fallen and f(2) is less than f(0)." Compute the two values, and say what is wrong.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The top is x² + 3 with the derivative 2x, the bottom x − 1 with the derivative 1.

$$\begin{aligned} f'(x) &= \frac{2x\,(x - 1) - (x^2 + 3)}{(x - 1)^2} \\[4pt] &= \frac{x^2 - 2x - 3}{(x - 1)^2} \\[4pt] &= \frac{(x - 3)(x + 1)}{(x - 1)^2} \end{aligned}$$

The tangent line is level at x = −1 and at x = 3.

(b) The bottom is a square. The sign of $$f'$$ is the sign of (x − 3)(x + 1).

| stretch | x − 3 | x + 1 | f′ |
| --- | --- | --- | --- |
| below −1 | − | − | + |
| −1 to 1 | − | + | − |
| 1 to 3 | − | + | − |
| above 3 | + | + | + |

At −1 the function rises and then falls: a hilltop. At 3 it falls and then rises: a valley.

(c) $$f(-1) = \tfrac{4}{-2} = -2$$ and $$f(3) = \tfrac{12}{2} = 6$$. The valley lies 8 above the hilltop. The two are on different sides of x = 1, where the bottom is zero and the function does not exist. On the left of 1 the curve comes up to its hilltop at −2 and then falls away without bound. On the right it comes down from above every bound to its valley at 6. Each is the best of its own branch.

{% include figure.html name="pq-valley" caption="The two branches of the function, on the two sides of the place where its bottom is zero. The hilltop of the left branch is at −2 and the valley of the right branch at 6. Between −1 and 3 the function is falling wherever it exists, and still its values on the right are the higher ones." %}

(d) f(0) = −3 and f(2) = 7. The function is 10 higher at 2 than at 0, although $$f'(0) = -3$$ and $$f'(2) = -3$$ are both negative. "A negative derivative means falling" is a statement about an interval on which the function exists. From 0 to 1 the function falls, and from 1 to 2 it falls, and in between it is not there. At the gap it changes from far below to far above.

**Check.** Division gives another form: x² + 3 = (x + 1)(x − 1) + 4, so $$f(x) = x + 1 + \tfrac{4}{x - 1}$$ and $$f'(x) = 1 - \tfrac{4}{(x - 1)^2}$$. That is zero where (x − 1)² = 4, at −1 and at 3. ✓

**Answer:** (a) $$f'(x) = \tfrac{(x - 3)(x + 1)}{(x - 1)^2}$$, level at −1 and 3. (b) A hilltop at −1, a valley at 3. (c) f(−1) = −2 and f(3) = 6: the valley is higher, because the two lie on different branches. (d) f(0) = −3 and f(2) = 7. The sign of the derivative says nothing across a place where the function does not exist.

</details>

**5.** Six derivatives were handed in. Five are wrong. Find the right one. For each of the others, name the slip, give a quick test that exposes it, and correct it.

- (a) $$\bigl(x^2\,(x + 3)\bigr)' = 2x \cdot 1 = 2x$$
- (b) $$\left(\tfrac{x}{x^2 + 1}\right)' = \tfrac{x \cdot 2x - (x^2 + 1)}{(x^2 + 1)^2} = \tfrac{x^2 - 1}{(x^2 + 1)^2}$$
- (c) $$\left(\tfrac{1}{x^2 + 4}\right)' = -\tfrac{1}{(x^2 + 4)^2}$$
- (d) $$\bigl((2x + 1)(x - 5)\bigr)' = 4x - 9$$
- (e) $$\left(\tfrac{x + 1}{x - 1}\right)' = \tfrac{(x - 1) - (x + 1)}{x - 1} = -\tfrac{2}{x - 1}$$
- (f) $$\left(\tfrac{3x^2}{x + 2}\right)' = \tfrac{6x}{1} = 6x$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Wrong: the product of the derivatives. Test at x = 1: the function is 4 there and 4.009006 at 1.001, a slope of 9, and the answer says 2. Correct: $$2x\,(x + 3) + x^2 = 3x^2 + 6x$$.

(b) Wrong: the two terms of the top are swapped, so the sign is wrong everywhere. Test at x = 0: near 0 the function is close to x itself, so it rises with the slope 1, and the answer says −1. Correct: $$\tfrac{(x^2 + 1) - x \cdot 2x}{(x^2 + 1)^2} = \tfrac{1 - x^2}{(x^2 + 1)^2}$$.

(c) Wrong: the rate of the bottom, $$v' = 2x$$, is missing. Test at x = 0: the function has the same value at x and −x and its top in the middle, so the slope there is 0, and the answer says $$-\tfrac{1}{16}$$. Correct: $$-\tfrac{2x}{(x^2 + 4)^2}$$.

(d) Right. $$2\,(x - 5) + (2x + 1) \cdot 1 = 4x - 9$$.

(e) Wrong: the bottom was not squared. Test at x = 3: the function is 2 there and 1.999500 at 3.001, a slope of −0.5, and the answer says −1. Correct: $$-\tfrac{2}{(x - 1)^2}$$. A test at x = 2 would not have caught it: there x − 1 is 1, and 1 is its own square. When a test value makes part of the formula equal to 1 or 0, take another.

(f) Wrong: the quotient of the derivatives. Test at x = 1: the function is 1 there and 1.001667 at 1.001, a slope of 1.667, and the answer says 6. Correct: $$\tfrac{6x\,(x + 2) - 3x^2}{(x + 2)^2} = \tfrac{3x^2 + 12x}{(x + 2)^2}$$, which is $$\tfrac{15}{9} = 1.667$$ at 1. ✓

**Check.** Each corrected formula agrees with its test: 3 + 6 = 9 for (a), 1 for (b), 0 for (c), $$-\tfrac24 = -0.5$$ for (e) and 1.667 for (f).

**Answer:** Only (d) is right. (a) $$3x^2 + 6x$$. (b) $$\tfrac{1 - x^2}{(x^2 + 1)^2}$$. (c) $$-\tfrac{2x}{(x^2 + 4)^2}$$. (e) $$-\tfrac{2}{(x - 1)^2}$$. (f) $$\tfrac{3x^2 + 12x}{(x + 2)^2}$$.

</details>

### In the wild

**6.** A steel tank for diesel is a box: 2.0 metres long, 1.5 metres wide and 1.0 metre high on the inside. It holds 3,000 litres. Steel grows by 12 millionths of its length for each degree of warming.

- (a) All three sides depend on the temperature. Write down the product rule for the volume V = L · W · H, and show that the relative rate of the volume is three times that of one side.
- (b) How many litres more does the tank hold at 35 °C than at 5 °C?
- (c) The rule is for small changes. Compute the exact factor by which the volume grows, and say how large the miss of the rule is.
- (d) Diesel grows by about 0.0008 of its volume for each degree. The tank is filled to the brim on a morning of 5 °C and then stands in the sun until tank and fuel have 35 °C. What happens?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With a dash for the rate with respect to the temperature:

$$V' = L'\,W H + L\,W'\,H + L\,W H'$$

Divide by V = LWH:

$$\frac{V'}{V} = \frac{L'}{L} + \frac{W'}{W} + \frac{H'}{H}$$

Each of the three relative rates is 12 millionths for each degree. The volume grows by 36 millionths of itself for each degree.

(b) Over 30 degrees that is 30 · 0.000036 = 0.00108 of the volume: 0.00108 · 3,000 = 3.24 litres.

(c) Each side grows by the factor 1 + 30 · 0.000012 = 1.00036. The volume grows by 1.00036³ = 1.00108039. That is 3.2412 litres. The rule misses by 0.0012 litres, about a millilitre. The miss comes from the three places where two slabs overlap, each 0.00036² of the volume, and from a corner that is smaller still.

(d) The fuel grows by 30 · 0.0008 = 0.024 of its volume: 72 litres. The tank has made room for 3.24 of them. About 69 litres of diesel come out at the top, or the tank is put under pressure. The fuel grows 22 times as strongly as the steel around it, which is why no tank is filled to the brim.

**Check.** The three slabs can be worked out one by one. The slab on the end face is the growth of the length, 2.0 m · 0.00036 = 0.00072 m, times the face of 1.5 m², which is 0.00108 m³ or 1.08 litres. The other two also come to 1.08 litres each, since each is the same share, 0.00036, of the same volume. Together 3.24 litres. ✓

**Answer:** (a) $$\tfrac{V'}{V} = \tfrac{L'}{L} + \tfrac{W'}{W} + \tfrac{H'}{H}$$, which is 36 millionths for each degree. (b) 3.24 litres. (c) The exact factor is 1.00108039, and the rule misses by about a millilitre. (d) The diesel grows by 72 litres and the tank by 3.24, so about 69 litres overflow.

</details>

**7.** A ladybird on a rose bush eats aphids. The more aphids there are, the more it finds, but each one takes time to eat, so there is a limit. On a bush with N aphids one ladybird eats

$$f(N) = \frac{60\,N}{N + 200} \text{ aphids a day}$$

- (a) Find $$f'(N)$$ and its values at N = 100, 200 and 800. Say in words what $$f'(100)$$ means.
- (b) The risk for a single aphid is the share of the colony that is eaten in a day, $$r(N) = \tfrac{f(N)}{N}$$. Find r and $$r'$$. What do the aphids gain from being many?
- (c) Show with the second reading of Step 4, and without the formula for r, that r must fall as long as $$f'(N)$$ is below $$\tfrac{f(N)}{N}$$. Then check that it is.
- (d) Left alone, a colony grows by 10 per cent of its size each day. With one ladybird on the bush it changes at the rate 0.1 N − f(N). For which sizes does the colony shrink? What does a gardener learn from that?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The top 60N has the derivative 60, the bottom N + 200 has 1.

$$f'(N) = \frac{60\,(N + 200) - 60N}{(N + 200)^2} = \frac{12{,}000}{(N + 200)^2}$$

| N | f(N) | f′(N) |
| --- | --- | --- |
| 100 | 20 | 0.133 |
| 200 | 30 | 0.075 |
| 800 | 48 | 0.012 |

$$f'(100) = 0.133$$ means: on a bush with about 100 aphids, each further aphid adds about 0.13 to what the ladybird eats in a day. Ten more aphids, a little more than one more eaten. On a bush with 800 it takes about eighty more aphids for one more meal. The ladybird is nearly full.

(b) $$r(N) = \tfrac{60}{N + 200}$$, and by the reciprocal rule $$r'(N) = -\tfrac{60}{(N + 200)^2}$$, which is negative for every N. In a colony of 100 each aphid has a risk of 0.20 a day. In a colony of 800 it is 0.06. The ladybird eats more aphids in the large colony, 48 against 20, and still each single aphid is more than three times as safe.

(c) With u = f and v = N, so that $$v' = 1$$:

$$r' = \left(\frac{f}{N}\right)' = \frac{1}{N}\left(f' - \frac{f}{N}\right)$$

The average falls while the rate is below it. And it is:

$$\begin{aligned} f' - \frac{f}{N} &= \frac{12{,}000}{(N + 200)^2} - \frac{60}{N + 200} \\[4pt] &= \frac{12{,}000 - 60\,(N + 200)}{(N + 200)^2} = -\frac{60\,N}{(N + 200)^2} \end{aligned}$$

That is negative for every N above 0. Divided by N it gives the $$r'$$ of (b). ✓

(d) The rate is $$N\,\bigl(0.1 - \tfrac{60}{N + 200}\bigr)$$. It is negative when $$\tfrac{60}{N + 200}$$ is above 0.1, which means N + 200 below 600. A colony of fewer than 400 aphids shrinks. A colony of more than 400 grows, and the larger it is, the less the ladybird matters: at 800 the colony gains 80 a day and loses 48.

The gardener learns that the same ladybird that clears a small colony cannot hold a large one. Help that comes when the colony is below 400 wins. The same help a week later loses. The threshold exists because r falls with N: the ladybird's bite, as a share of the colony, shrinks as the colony grows, and the colony's own growth, as a share, does not.

**Check.** At N = 100 the rate is 10 − 20 = −10 a day. At 400 it is 40 − 40 = 0. At 800 it is 80 − 48 = +32. ✓

**Answer:** (a) $$f'(N) = \tfrac{12{,}000}{(N + 200)^2}$$: 0.133, 0.075 and 0.012. (b) $$r = \tfrac{60}{N + 200}$$ and $$r' = -\tfrac{60}{(N + 200)^2}$$: the risk of each aphid falls as the colony grows. (c) $$f' - \tfrac{f}{N} = -\tfrac{60N}{(N + 200)^2}$$, negative. (d) The colony shrinks below 400 aphids and grows above.

</details>

**8.** A transformer passes electric power on and loses a little of it as heat. One part of the loss is always there while the transformer is switched on: 0.18 kilowatts, in its iron core. The other part is in its copper windings and grows with the square of the load: 0.000288 x² kilowatts when x kilowatts are delivered. The efficiency is the power delivered, divided by the power taken in:

$$\eta(x) = \frac{x}{x + 0.18 + 0.000288\,x^2}$$

- (a) Find $$\eta'(x)$$.
- (b) At which load is the efficiency highest, and how high? Compare the two losses there.
- (c) Do (a) again with letters, for $$\tfrac{x}{x + a + b\,x^2}$$. State the result as a rule in words. Then look at the traffic lane of Step 5, and say what the rule means there.
- (d) The transformer is built for 50 kilowatts and feeds a village that draws about 5 kilowatts for most of the day. What is its efficiency at 5 kilowatts, and which loss is to blame?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The top x has the derivative 1. The bottom has the derivative 1 + 0.000576 x.

$$\begin{aligned} \eta'(x) &= \frac{(x + 0.18 + 0.000288\,x^2) - x\,(1 + 0.000576\,x)}{(x + 0.18 + 0.000288\,x^2)^2} \\[4pt] &= \frac{0.18 - 0.000288\,x^2}{(x + 0.18 + 0.000288\,x^2)^2} \end{aligned}$$

(b) The top is zero where 0.000288 x² = 0.18, so x² = 625 and x = 25 kilowatts. Below that the derivative is positive, above it negative: a highest value.

$$\eta(25) = \frac{25}{25 + 0.18 + 0.18} = \frac{25}{25.36} = 0.9858$$

At that load the copper loss is 0.000288 · 625 = 0.18 kilowatts, the same as the iron loss.

(c) With letters the top of the derivative is

$$(x + a + b\,x^2) - x\,(1 + 2b\,x) = a - b\,x^2$$

The x and the bx² of the bottom meet their partners from $$x \cdot v'$$, and what is left is the fixed part minus the square part. In words: a quantity that is divided by itself plus a fixed loss plus a loss that grows with its square is used best where the two losses are equal. The plain x in the bottom has no say in where that is.

The flow of the traffic lane is the same function, with a = 5 and b = 0.08. The fixed part is the length of a car, 5 metres. The square part is the braking distance, 0.08 v². So the lane carries the most cars at the speed at which the braking distance equals the length of a car: 0.08 · 62.5 = 5. A transformer and a motorway are run best by the same line of algebra.

(d) $$\eta(5) = \tfrac{5}{5 + 0.18 + 0.0072} = \tfrac{5}{5.1872} = 0.9639$$. The loss is 3.6 per cent of what is taken in, against 1.4 per cent at the best load. Of the 0.1872 kilowatts lost, 0.18 are the iron loss, 25 times the copper loss. At a low load the fixed loss is all that counts, and a smaller transformer, with less iron, would serve this village better.

{% include figure.html name="pq-twins" caption="The same function twice. Left, the efficiency of the transformer against its load, highest at 25 kilowatts. Right, the flow of the traffic lane against the speed, highest at 7.9 metres a second. Each has its top where the fixed part of the bottom equals the part that grows with the square." %}

**Check.** $$\eta(12.5) = \tfrac{12.5}{12.5 + 0.18 + 0.045} = 0.9823$$ and $$\eta(50) = \tfrac{50}{50 + 0.18 + 0.72} = 0.9823$$. Both are below 0.9858, one on each side of 25. ✓ They are equal, and that is no accident. The losses are 0.225 kilowatts at 12.5 and 0.9 kilowatts at 50, in both cases 1.8 per cent of the load. Half the best load and twice the best load always fare alike: from one to the other, the fixed loss and the square loss change places as shares of the load.

**Answer:** (a) $$\eta'(x) = \tfrac{0.18 - 0.000288\,x^2}{(x + 0.18 + 0.000288\,x^2)^2}$$. (b) At 25 kilowatts, with η = 0.9858, where both losses are 0.18 kilowatts. (c) The top of the derivative is a − bx²: the best place is where the fixed loss equals the square loss, and for the lane that is where the braking distance equals the length of a car. (d) 0.9639, and the iron loss is to blame.

</details>

**9.** A school has 480 pupils and 24 teachers. The number of pupils grows by 30 a year. The school hires one more teacher each year.

- (a) Find the rate at which the number of pupils for each teacher changes, with the quotient rule.
- (b) Find the same rate twice more: with the second reading of Step 4, and with per cents.
- (c) How many teachers a year would the school have to hire to keep the ratio where it is?
- (d) Work out the ratio a year from now directly. Compare its change with (a), and explain the difference with a formula from the lesson.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The top is u = 480 with $$u' = 30$$, the bottom v = 24 with $$v' = 1$$, both for each year.

$$\left(\frac{u}{v}\right)' = \frac{30 \cdot 24 - 480 \cdot 1}{24^2} = \frac{240}{576} = 0.4167$$

The ratio is 20 pupils for each teacher, and it rises at 0.42 pupils for each teacher in a year.

(b) The second reading: the newcomers arrive in the ratio $$\tfrac{u'}{v'} = 30$$ pupils for each new teacher, against 20 in the school. The bottom grows at $$\tfrac{v'}{v} = \tfrac{1}{24}$$ of itself in a year. So

$$\frac{1}{24}\,(30 - 20) = 0.4167$$

Per cents: the pupils grow by 30 in 480, which is 6.25 per cent a year, the teachers by 1 in 24, which is 4.1667 per cent. The ratio grows by the difference, 2.0833 per cent of 20, which is 0.4167. ✓

(c) The ratio stands still when the newcomers arrive in the ratio that is already there: 30 pupils for each 1.5 teachers. Three teachers every two years.

(d) Next year: $$\tfrac{510}{25} = 20.4$$. The change over the year is 0.4, a little less than the rate 0.4167. The exact formula for a change of a quotient has the old and the new bottom in its denominator:

$$\frac{30 \cdot 24 - 480 \cdot 1}{24 \cdot 25} = \frac{240}{600} = 0.4$$

The rate divides by 24 · 24. Over a whole year the bottom itself has grown, and the last part of the year's change is shared among 25 teachers.

**Check.** In (c): with $$v' = 1.5$$ the top of the quotient rule is 30 · 24 − 480 · 1.5 = 720 − 720 = 0. ✓

**Answer:** (a) and (b) 0.4167 pupils for each teacher in a year, three times. (c) 1.5 teachers a year. (d) The ratio next year is 20.4, a change of 0.4, because the exact change has 24 · 25 in the bottom where the rate has 24².

</details>

**10.** How an eye can read the countdown. A thing of width w, seen from a distance g that is much larger than w, fills an angle of about $$\theta = \tfrac{w}{g}$$ radians in the field of view (lesson 6.1). The observer moves towards it at the speed v, so $$g' = -v$$.

- (a) Find the rate $$\theta'$$ at which the thing grows in the field of view.
- (b) Show that $$\tfrac{\theta}{\theta'}$$ is the countdown T of the opening. What does the observer need to know about the thing to find T?
- (c) The board at the end of the runway is 30 metres wide. Find θ, $$\theta'$$ and their quotient at touchdown, 1,500 metres away at 60 metres a second.
- (d) A ball 7.2 centimetres wide comes towards a player at a steady 30 metres a second. Find $$\theta'$$ when it is 10 metres away and when it is 5 metres away. By what factor has the growth of its picture increased, and why?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) θ is the constant w times the reciprocal of g. The reciprocal rule:

$$\theta' = -w \cdot \frac{g'}{g^2} = \frac{w\,v}{g^2}$$

(b) $$\frac{\theta}{\theta'} = \frac{w}{g} \cdot \frac{g^2}{w\,v} = \frac{g}{v} = T$$

The width w has cancelled. The observer needs to know nothing about the thing: not its size, not its distance and not the speed. The size of its picture, divided by the rate at which the picture grows, is the time to contact. Both of these can be read off the picture itself. And by Step 4 the rate of T then says whether the braking is enough.

(c) $$\theta = \tfrac{30}{1{,}500} = 0.02$$ radians, a little more than one degree. $$\theta' = \tfrac{30 \cdot 60}{1{,}500^2} = 0.0008$$ radians a second. The quotient is 25 seconds. ✓

(d) At 10 metres: $$\theta' = \tfrac{0.072 \cdot 30}{10^2} = 0.0216$$ radians a second. At 5 metres: $$\tfrac{0.072 \cdot 30}{5^2} = 0.0864$$. Four times as fast, at half the distance. The picture itself has only doubled, from 0.0072 to 0.0144 radians. The rate goes with one over the square of the distance, the square of Step 3: a reciprocal is touchy where its bottom is small. This is why a ball seems to hang in the air and then to burst towards the player.

**Check.** For the ball at 10 metres the quotient is $$\tfrac{0.0072}{0.0216} = 0.333$$ seconds, and 10 metres at 30 metres a second take 0.333 seconds. ✓

**Answer:** (a) $$\theta' = \tfrac{w\,v}{g^2}$$. (b) $$\tfrac{\theta}{\theta'} = \tfrac{g}{v} = T$$, and nothing about the thing needs to be known. (c) 0.02 radians, 0.0008 radians a second, 25 seconds. (d) 0.0216 and 0.0864 radians a second: four times as fast at half the distance, because the rate goes with $$\tfrac{1}{g^2}$$.

</details>

### Stretch

**11.** The corner comes back. Write $$(uv)''$$ for the derivative of the derivative of a product, as lesson 9.3 wrote $$p''$$.

- (a) Differentiate $$(uv)' = u'v + u\,v'$$ once more and collect the terms.
- (b) Check your result on x² · x³.
- (c) In Example 3 of lesson 9.3 a bus fare p = 2 + 0.2t was multiplied by a number of rides n = 16 − 0.8t, and the takings were R = 32 + 1.6t − 0.16t². Use (a) to find $$R''$$ from the factors. Where is the analyst's product of the two rates?
- (d) Differentiate once more, for $$(uv)'''$$. Where have you seen the numbers in front of the terms?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each of the two terms is itself a product:

$$\begin{aligned} (u'v)' + (u\,v')' &= \bigl(u''v + u'v'\bigr) \\[4pt] &\quad {} + \bigl(u'v' + u\,v''\bigr) \\[4pt] &= u''v + 2\,u'v' + u\,v'' \end{aligned}$$

(b) With u = x² and v = x³: $$u' = 2x$$, $$u'' = 2$$, $$v' = 3x^2$$, $$v'' = 6x$$.

$$\begin{aligned} &2 \cdot x^3 + 2 \cdot 2x \cdot 3x^2 + x^2 \cdot 6x \\[4pt] &\quad = 2x^3 + 12x^3 + 6x^3 = 20x^3 \end{aligned}$$

And x⁵ gives 5x⁴ and then 20x³. ✓

(c) Both factors are straight lines, so $$p'' = 0$$ and $$n'' = 0$$. Only the middle term is left:

$$R'' = 2\,p'\,n' = 2 \cdot 0.2 \cdot (-0.8) = -0.32$$

From the formula for R: $$R' = 1.6 - 0.32\,t$$ and $$R'' = -0.32$$. ✓ The analyst's product of the rates, −0.16, is half of it. The corner of the rectangle has no place in the rate of the takings. It is the whole of the rate at which that rate changes. Lesson 9.3 said that the corner "matters only for the way the rate itself changes", and this is the formula for it.

(d) Differentiate the three terms of (a), each by the product rule:

$$(uv)''' = u'''v + 3\,u''v' + 3\,u'v'' + u\,v'''$$

The numbers 1, 2, 1 and 1, 3, 3, 1 are rows of Pascal's triangle from lesson 5.8. Each differentiation sends every term to its two neighbours, one with one more dash on u and one with one more dash on v. That is the rule by which each row of the triangle is made from the row above it.

**Check.** For (d), again with x² · x³: $$u''' = 0$$ and $$v''' = 6$$, so the sum is 0 + 3 · 2 · 3x² + 3 · 2x · 6x + x² · 6 = 18x² + 36x² + 6x² = 60x², and 20x³ gives 60x². ✓

**Answer:** (a) $$(uv)'' = u''v + 2\,u'v' + u\,v''$$. (b) 20x³ both ways. (c) $$R'' = 2\,p'n' = -0.32$$: twice the product of the rates. (d) $$(uv)''' = u'''v + 3\,u''v' + 3\,u'v'' + u\,v'''$$, with the binomial coefficients.

</details>

**12.** A polynomial from its zeros. Let p(x) = (x − 1)(x − 2)(x − 4).

- (a) Differentiate p with the rule for three factors, and find $$p'(1)$$, $$p'(2)$$ and $$p'(4)$$ without multiplying anything out.
- (b) State what you have seen as a rule for a polynomial with zeros r₁, r₂, r₃. What do the signs of the three values say about the graph?
- (c) Divide the result of (a) by p. What does the formula say in the language of Step 2?
- (d) By the method of lesson 5.11, split $$\tfrac{1}{p(x)}$$ into $$\tfrac{A}{x - 1} + \tfrac{B}{x - 2} + \tfrac{C}{x - 4}$$ with the cover-up rule. Find A, B and C, and compare them with (a).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each factor has the derivative 1 and takes its turn:

$$\begin{aligned} p'(x) &= (x - 2)(x - 4) + (x - 1)(x - 4) \\[4pt] &\quad {} + (x - 1)(x - 2) \end{aligned}$$

At x = 1 the second and third terms contain the factor x − 1 and vanish. Only the first is left: (−1)(−3) = 3. In the same way $$p'(2) = (1)(-2) = -2$$ and $$p'(4) = (3)(2) = 6$$.

(b) At a zero, the derivative is the product of the distances to the other zeros, each with its sign:

$$p'(r_1) = (r_1 - r_2)(r_1 - r_3)$$

and the same for the others. At the largest zero all the differences are positive. At the next, one of them is negative. At the one after that, two. So the signs alternate: +, −, + here. The graph crosses the axis upwards at 1, downwards at 2 and upwards at 4. Between two crossings in opposite directions it has to turn round. Lesson 9.14 makes a theorem of that.

(c) $$\frac{p'(x)}{p(x)} = \frac{1}{x - 1} + \frac{1}{x - 2} + \frac{1}{x - 4}$$

The left side is the relative rate of p. Each term on the right is the relative rate of one factor, since x − r has the rate 1. Relative rates of factors add.

(d) Cover x − 1 and put in 1: $$A = \tfrac{1}{(1 - 2)(1 - 4)} = \tfrac13$$. Cover x − 2 and put in 2: $$B = \tfrac{1}{(2 - 1)(2 - 4)} = -\tfrac12$$. Cover x − 4 and put in 4: $$C = \tfrac{1}{(4 - 1)(4 - 2)} = \tfrac16$$.

They are one over the values of (a): $$A = \tfrac{1}{p'(1)}$$, $$B = \tfrac{1}{p'(2)}$$, $$C = \tfrac{1}{p'(4)}$$. The cover-up rule and the derivative at a zero are the same product of differences. Lesson 5.11 called the number over x − r the strength of the pole. It is one over the slope with which the bottom passes through zero: a bottom that crosses zero steeply makes a weak pole.

**Check.** Multiplied out, p(x) = x³ − 7x² + 14x − 8 and $$p'(x) = 3x^2 - 14x + 14$$. That gives 3 − 14 + 14 = 3, 12 − 28 + 14 = −2 and 48 − 56 + 14 = 6. ✓ And at x = 0: $$\tfrac{1}{p(0)} = -\tfrac18$$, while $$\tfrac{A}{-1} + \tfrac{B}{-2} + \tfrac{C}{-4} = -\tfrac13 + \tfrac14 - \tfrac{1}{24} = -\tfrac{3}{24}$$. ✓

**Answer:** (a) 3, −2 and 6. (b) $$p'(r_1) = (r_1 - r_2)(r_1 - r_3)$$ and so on, with alternating signs: the graph crosses the axis up, down, up. (c) $$\tfrac{p'}{p} = \tfrac{1}{x - 1} + \tfrac{1}{x - 2} + \tfrac{1}{x - 4}$$. (d) $$A = \tfrac13$$, $$B = -\tfrac12$$, $$C = \tfrac16$$, which are one over the three derivatives.

</details>

**13.** The opening, finished. With a steady braking a, the airliner of the opening has the speed v = 60 − at after t seconds, and the runway ahead of it is $$g = 1{,}500 - 60t + \tfrac12 a\,t^2$$.

- (a) Check that $$g' = -v$$. Then the formula $$T' = -1 + \tfrac{a\,g}{v^2}$$ of Step 4 holds at every moment of the landing.
- (b) Take a = 1.2. Write g and v in factors, and find T as a function of t. How long does the landing take, and what did the display promise at touchdown?
- (c) Take a = 1.5. When and where does the aircraft stop? At what moment is the display lowest, what does it show then, and what does it do afterwards?
- (d) Take a = 1.0. When does the aircraft reach the end of the runway, and what is $$T'$$ at that moment?
- (e) Write $$k = \tfrac{a\,g}{v^2}$$, so that $$T' = -1 + k$$. Show that $$k' = \tfrac{a}{v}\,(2k - 1)$$. What does this say about the instructor's rule?
- (f) The display of (c) ends badly. Propose a display that does not.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Term by term, $$g' = -60 + a\,t = -(60 - a\,t) = -v$$. ✓ Step 4 used only $$g' = -v$$ and $$v' = -a$$, so its formula holds for every t.

(b) $$g = 0.6\,t^2 - 60t + 1{,}500 = 0.6\,(t - 50)^2$$ and $$v = 1.2\,(50 - t)$$. So

$$T = \frac{0.6\,(50 - t)^2}{1.2\,(50 - t)} = \frac{50 - t}{2}$$

The display runs down from 25 to 0 as a straight line with the slope $$-\tfrac12$$, the whole way. The landing takes 50 seconds. The display promised 25. When the braking is just enough, the true time to the stop is twice what the countdown shows.

(c) v = 60 − 1.5t is zero at t = 40 seconds. Then g = 1,500 − 2,400 + 1,200 = 300 metres are left.

The display is lowest where $$T' = 0$$, which is where a g = v²:

$$1.5\,\bigl(1{,}500 - 60t + 0.75\,t^2\bigr) = (60 - 1.5\,t)^2$$

$$2{,}250 - 90t + 1.125\,t^2 = 3{,}600 - 180t + 2.25\,t^2$$

$$t^2 - 80t + 1{,}200 = 0 \qquad\text{so}\qquad t = 20 \text{ or } t = 60$$

Only t = 20 lies before the stop. There v = 30 and g = 600, and the display shows 20 seconds. So it falls from 25 to 20 in the first 20 seconds, more and more slowly. Then it rises: 25 seconds at t = 30, 42.5 at t = 35, and beyond every bound as the aircraft comes to rest. That is correct. An aircraft standing 300 metres from the end never reaches it.

(d) $$g = 0.5\,t^2 - 60t + 1{,}500$$ is zero at $$t = 60 - \sqrt{600} = 35.5$$ seconds, the smaller solution. The speed is then 60 − 35.5 = 24.5 metres a second. With g = 0 the formula gives $$T' = -1$$. At the end of the runway the display falls like a true clock: with no runway left, the braking gives nothing back.

(e) k is a constant times a quotient. Its bottom is v² = v · v, with the derivative $$2v\,v' = -2a\,v$$ by the product rule. Its top g has the derivative −v.

$$\begin{aligned} k' &= a \cdot \frac{(-v)\,v^2 - g\,(-2a\,v)}{v^4} = a \cdot \frac{-v^2 + 2a\,g}{v^3} \\[4pt] &= \frac{a}{v}\left(-1 + \frac{2a\,g}{v^2}\right) = \frac{a}{v}\,(2k - 1) \end{aligned}$$

While the aircraft moves, $$\tfrac{a}{v}$$ is positive. So k grows when it is above $$\tfrac12$$, shrinks when it is below, and stays when it is exactly $$\tfrac12$$. For the display: a rate of T above $$-\tfrac12$$ moves further up, a rate below $$-\tfrac12$$ moves further down, and only the rate $$-\tfrac12$$ itself stays where it is. It is a balance that nothing returns to, like the unstable fixed points of lesson 5.6.

For the instructor's rule that is good news twice. The verdict can be read at any moment of a steady braking, not only at touchdown, because it never flips. And it becomes clearer with every second.

(f) The trouble is a bottom that reaches zero. Turn the fraction over and show $$\tfrac{v}{g}$$: the share of the remaining runway that is used up in each second. At touchdown it is 0.04. When the aircraft stops short it goes to 0, and nothing blows up. It grows without bound only when g goes to zero, at the end of the runway, which is the one place where a display ought to scream. (That includes the landing of (b), which stops exactly there: its display is $$\tfrac{2}{50 - t}$$.) When a ratio has a part that can reach zero in ordinary use, put that part on top.

{% include figure.html name="pq-count" caption="The countdown during the three landings. With the braking that is just enough, it is a straight line that falls half a second in each second. With weaker braking it bends down and reaches zero at the end of the runway. With stronger braking it bends up, has its lowest value after 20 seconds and then grows without bound as the aircraft comes to rest." %}

**Check.** The table of the opening, once more from the formula of (b): after 1 second with a = 1.2 the display shows $$\tfrac{50 - 1}{2} = 24.5$$. ✓ And in (c) at t = 10: v = 45, g = 975, T = 21.67 and $$T' = -1 + \tfrac{1.5 \cdot 975}{45^2} = -0.278$$, which is above the −0.375 of touchdown, as (e) demands.

**Answer:** (a) $$g' = -v$$. (b) $$T = \tfrac{50 - t}{2}$$: the landing takes 50 seconds, twice the 25 that the display showed. (c) It stops after 40 seconds with 300 metres left. The display is lowest at t = 20, showing 20 seconds, and then grows without bound. (d) After 35.5 seconds, at 24.5 metres a second, with $$T' = -1$$. (e) $$k' = \tfrac{a}{v}(2k - 1)$$: the rate of T moves away from $$-\tfrac12$$ on both sides, so the verdict never flips. (f) Show $$\tfrac{v}{g}$$.

</details>

## In a paper

Nearly every paper about a classifier or a search system reports a number called F₁, and many report its relatives F₂ or F₀.₅. The small number at the foot is a weight called β. Few readers could say what β weighs, and the textbook answer, "recall counts β times as much as precision", is a slogan and not a definition. The definition is a statement about two derivatives. It stands in a book, C. J. van Rijsbergen's *Information Retrieval* of 1979, in the chapter on evaluation, and it is a quotient rule exercise that every later paper relies on.

**The two numbers.** A search system is asked a question. Let A be the set of documents that are relevant to it and B the set that the system returns. The book measures the search by

$$P = \frac{\lvert A \cap B \rvert}{\lvert B \rvert} \qquad\text{and}\qquad R = \frac{\lvert A \cap B \rvert}{\lvert A \rvert}$$

P is the precision: of what was returned, the share that is relevant. R is the recall: of what is relevant, the share that was returned. Say the system returns 40 documents, 30 of them relevant, and the collection holds 120 relevant ones. Then P = 0.75 and R = 0.25.

Two numbers cannot be ranked, and a system can always buy one of them with the other: return everything, and the recall is 1. So the book looks for a single measure E of the two. It wants a knob on it for the taste of the user, and says how the knob is to be read:

> "What we want is therefore a parameter (β) to characterise the measurement function in such a way that we can say: it measures the effectiveness of retrieval with respect to a user who attaches β times as much importance to recall as precision. The simplest way I know of quantifying this is to specify the P/R ratio at which the user is willing to trade an increment in precision for an equal loss in recall."

Then comes the definition that makes this exact:

> "The relative importance a user attaches to precision and recall is the P/R ratio at which ∂E/∂R = ∂E/∂P, where E = E(P, R) is the measure of effectiveness based on precision and recall."

The round ∂ is the "which letter is the variable" of lesson 9.3. $$\tfrac{\partial E}{\partial P}$$ is the derivative of E with respect to P while R is held fixed, and $$\tfrac{\partial E}{\partial R}$$ the other way round. Where the two are equal, a small gain in precision and an equally small loss in recall leave E where it was. That is the trade of the first quotation.

**The measure.** The book arrives at

$$E = 1 - \frac{1}{\alpha\,\dfrac{1}{P} + (1 - \alpha)\,\dfrac{1}{R}} \qquad 0 \le \alpha \le 1$$

For a perfect search, P = R = 1, the bottom is 1 and E = 0. E measures what is lacking, and small is good. It then says how α is tied to β:

> "To facilitate interpretation of the function, we transform according to α = 1/(β² + 1), and find that ∂E/∂R = ∂E/∂P when P/R = β."

"And find" stands for a calculation that the book does not print. Here it is.

**The two derivatives.** Call the bottom of the fraction D. With respect to P, the term $$\alpha\,P^{-1}$$ has the derivative $$-\alpha\,P^{-2}$$ by lesson 9.3, and the other term is a constant. E is 1 minus the reciprocal of D, so by the reciprocal rule

$$\frac{\partial E}{\partial P} = -\left(-\frac{1}{D^2}\right) \cdot \left(-\frac{\alpha}{P^2}\right) = -\frac{\alpha}{P^2\,D^2}$$

With respect to R, the same steps with the other term:

$$\frac{\partial E}{\partial R} = -\frac{1 - \alpha}{R^2\,D^2}$$

Both are negative, as they must be: more precision or more recall leaves less lacking. They are equal where

$$\frac{\alpha}{P^2} = \frac{1 - \alpha}{R^2} \qquad\text{which is}\qquad \frac{R^2}{P^2} = \frac{1 - \alpha}{\alpha}$$

Now put in the α of the book. With $$\alpha = \tfrac{1}{\beta^2 + 1}$$ the other weight is $$1 - \alpha = \tfrac{\beta^2}{\beta^2 + 1}$$, and their quotient is β². So

$$\frac{R^2}{P^2} = \beta^2 \qquad\text{and}\qquad \frac{R}{P} = \beta$$

**What the calculation found.** The two derivatives are equal where R ÷ P = β. The sentence in the book says P/R = β. In the edition that the author has put online, the ratio in that sentence is upside down. (The definition quoted above also speaks of "the P/R ratio". It can stand, because it names no value: at the balance, P/R is $$\tfrac{1}{\beta}$$. Only the later sentence names one.)

A calculation that contradicts a printed sentence may be the one that is wrong, so test it with numbers. Take β = 2, which gives α = 0.2.

| P | R | ∂E/∂P | ∂E/∂R |
| --- | --- | --- | --- |
| 0.3 | 0.6 | −0.556 | −0.556 |
| 0.6 | 0.3 | −0.062 | −0.988 |

In the first row R ÷ P = 2, and the two derivatives are equal. In the second row P ÷ R = 2, and they differ by a factor of 16. The book's own next lines decide the same way. It lists what E turns into at the ends of the scale, and one of the lines reads "E → 1 − R when α → 0 (β → ∞)", for a user who gives no weight to precision. A user for whom β is huge cares only about recall. For such a user the trade becomes even only when the recall is already far above the precision, and that is R ÷ P = β.

As with the misprint in the paper of lesson 9.3, the slip was found by rebuilding the result, and it could not have been found by reading. Nothing else in the passage depends on it. The measure, the α and the three cases are as every later paper uses them.

**The form in today's papers.** Papers report F = 1 − E, so that large is good. Put $$\alpha = \tfrac{1}{\beta^2 + 1}$$ into E and multiply top and bottom by (β² + 1) P R:

$$F_\beta = \frac{1}{\dfrac{1}{\beta^2 + 1}\left(\dfrac{1}{P} + \dfrac{\beta^2}{R}\right)} = \frac{(\beta^2 + 1)\,P R}{\beta^2 P + R}$$

For β = 1 this is $$F_1 = \tfrac{2PR}{P + R}$$. The search above, with P = 0.75 and R = 0.25, has $$F_1 = \tfrac{0.375}{1} = 0.375$$ and $$F_2 = \tfrac{5 \cdot 0.1875}{3 + 0.25} = 0.288$$.

In this form the quotient rule gives the two derivatives directly. With respect to P the top has the derivative (β² + 1) R and the bottom has β². With respect to R the top has (β² + 1) P and the bottom has 1.

$$\begin{aligned} \frac{\partial F}{\partial P} &= \frac{(\beta^2 + 1)\,R^2}{(\beta^2 P + R)^2} \\[4pt] \frac{\partial F}{\partial R} &= \frac{(\beta^2 + 1)\,\beta^2\,P^2}{(\beta^2 P + R)^2} \end{aligned}$$

In each, the terms with PR in the top cancelled. Their quotient is $$\beta^2\,\tfrac{P^2}{R^2}$$, which is 1 where R = βP. ✓

**What a reader of papers takes from this.** Three things.

First, F listens to the weaker of its two numbers. For the search above, with β = 1:

$$\begin{aligned} \frac{\partial F_1}{\partial P} &= \frac{2 \cdot 0.25^2}{1^2} = 0.125 \\[4pt] \frac{\partial F_1}{\partial R} &= \frac{2 \cdot 0.75^2}{1^2} = 1.125 \end{aligned}$$

A point of recall is worth nine points of precision to this system, and nine is the square of P ÷ R. When a paper reports that F₁ went up, ask which of the two numbers moved. Raising the lower one is rewarded, and polishing the higher one hardly shows.

{% include figure.html name="pq-f1" caption="F₁ against the precision, for three values of the recall. With a low recall the curve is nearly flat on the right: more precision buys almost nothing. Each curve is steep only while the precision is the smaller of the two numbers." %}

Second, the function is an old acquaintance. $$\tfrac{PR}{P + R}$$ is the resistance of two resistors P and R side by side, from a problem in lesson 1.9, and F₁ is twice that. Every electrician knows that a small resistor beside a large one decides the result. F₁ is called the harmonic mean of P and R, and all of its behaviour is in the derivatives above.

Third, β has an exact meaning, and it is about a ratio. β = 2 does not say that recall is worth twice as much everywhere. It says that the user trades a point of precision for a point of recall evenly at the moment when the recall is twice the precision. Below that ratio recall is worth more to him than precision, by the factor $$\beta^2\,\tfrac{P^2}{R^2}$$, and above it less.

## In code

Optional. Nothing later depends on it.

The rules of this lesson and of lesson 9.3 are mechanical enough to hand to a machine. The program below does not approximate a derivative with a small step, and it does not push formulas around either. It computes with pairs: a value, and the rate of that value with respect to one chosen variable. Each sign of arithmetic knows its rule.

```python
"""Numbers that carry their own rate of change."""


class Dual:
    """A value, and its derivative with respect to one chosen variable."""

    def __init__(self, val, der=0.0):
        self.val, self.der = val, der

    @staticmethod
    def lift(x):
        """A plain number is a constant: its rate is 0."""
        return x if isinstance(x, Dual) else Dual(x)

    def __add__(self, other):                    # the sum rule
        o = Dual.lift(other)
        return Dual(self.val + o.val, self.der + o.der)

    def __sub__(self, other):
        o = Dual.lift(other)
        return Dual(self.val - o.val, self.der - o.der)

    def __mul__(self, other):                    # the product rule
        o = Dual.lift(other)
        return Dual(self.val * o.val, self.der * o.val + self.val * o.der)

    def __truediv__(self, other):                # the quotient rule
        o = Dual.lift(other)
        top = self.der * o.val - self.val * o.der
        return Dual(self.val / o.val, top / (o.val * o.val))

    def __radd__(self, other):
        return Dual.lift(other) + self

    def __rsub__(self, other):
        return Dual.lift(other) - self

    def __rmul__(self, other):
        return Dual.lift(other) * self

    def __rtruediv__(self, other):
        return Dual.lift(other) / self


def slope(f, x):
    """The derivative of f at x: start x off with the rate 1."""
    return f(Dual(x, 1.0)).der


def wire(x):
    """Watts taken up by x metres of the hot wire of Example 1."""
    return 96 * x / ((2 * x + 1) * (2 * x + 1))


def rounds(x):
    """Three rounds of v -> 4v(1 - v), the function of lesson 9.1's paper."""
    v = x
    for _ in range(3):
        v = 4 * v * (1 - v)
    return v


if __name__ == "__main__":
    print("length  by the rules      by the formula    by a quotient")
    for x in (0.25, 0.5, 1.0, 2.0):
        formula = 96 * (1 - 2 * x) / (2 * x + 1) ** 3
        h = 0.001
        quotient = (wire(x + h) - wire(x - h)) / (2 * h)
        print(f"{x:6.2f} {slope(wire, x):15.10f} {formula:17.10f}"
              f" {quotient:16.10f}")
    print()
    print(f"three rounds at 0.2: value {rounds(0.2):.8f},"
          f" slope {slope(rounds, 0.2):.7f}")
```

```text
length  by the rules      by the formula    by a quotient
  0.25   14.2222222222     14.2222222222    14.2223486424
  0.50    0.0000000000      0.0000000000     0.0000240001
  1.00   -3.5555555556     -3.5555555556    -3.5555539753
  2.00   -2.3040000000     -2.3040000000    -2.3040001229

three rounds at 0.2: value 0.28901376, slope 9.0660864
```

The first two columns agree to every digit shown, and to all the digits the machine has. The third column, a difference quotient with the step 0.001, is right to five or six digits and no further. The class never took a step and never saw the formula. It was given the plain recipe for the watts, and wherever that recipe multiplies or divides, the pair on the left and the pair on the right were combined by the product rule or the quotient rule.

The last line is a debt from lesson 9.1. The paper of that lesson carried a derivative through three rounds of v → 4v(1 − v) by the rule (v, dv) → (4v(1 − v), 4dv − 8v·dv) and got 9.0660864. The class gets the same number without being told that rule. One round is a product, 4v times (1 − v), and the product rule gives its rate: 4 dv · (1 − v) + 4v · (−dv), which is 4dv − 8v·dv. Why the rate may be handed on from one round to the next is the business of lesson 9.5.

The method is called automatic differentiation in forward mode. The systems that train neural networks use a relative of it that runs backwards, and every one of them contains, somewhere, these few lines for a product and a quotient.

**Your turn.** Print the countdown T of the opening and its rate at 0, 10, 20 and 30 seconds after touchdown, for the three landings. Use the class, and differentiate nothing by hand. Compare with Problem 13.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def countdown(a, seconds):
    """T = g / v for the landing with the braking a, as a Dual in t."""
    t = Dual(seconds, 1.0)
    v = 60 - a * t
    g = 1500 - 60 * t + 0.5 * a * t * t
    return g / v


print("   t      a = 1.0          a = 1.2          a = 1.5")
for seconds in (0, 10, 20, 30):
    cells = []
    for a in (1.0, 1.2, 1.5):
        T = countdown(a, seconds)
        cells.append(f"{T.val:6.2f} {T.der:7.3f}")
    print(f"{seconds:4d}   " + "   ".join(cells))
```

```text
   t      a = 1.0          a = 1.2          a = 1.5
   0    25.00  -0.583    25.00  -0.500    25.00  -0.375
  10    19.00  -0.620    20.00  -0.500    21.67  -0.278
  20    12.50  -0.688    15.00  -0.500    20.00   0.000
  30     5.00  -0.833    10.00  -0.500    25.00   1.500
```

Each cell shows T and its rate. With the braking 1.2 the rate is −0.500 at every moment, as Problem 13 proved. With 1.0 it starts below that and falls towards −1. With 1.5 it starts above, passes 0 after 20 seconds, where T has its lowest value of 20 seconds, and climbs.

The function `countdown` contains the speed and the runway as they would be written for any other purpose. Giving t the rate 1 turned every quantity that depends on t into a pair, and the division at the end applied the quotient rule.

</details>
