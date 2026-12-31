---
title: "Limits from Tables and Graphs"
description: "A formula can be silent at a place and still say exactly what belongs there. This lesson shows how to find a limit with a table and with a graph, how to take it from one side, and how to recognise the three ways in which a limit fails: two numbers, no bound, no rest. You fill the gap in a loan formula, hear the horn of a train jump in pitch, find out why so many houses once changed hands for exactly 250,000 pounds, and see why three convincing rows of a table can point to the wrong number. The paper is a loss function of 2019 whose two most famous members are places where its formula has no value."
level: Intermediate
time: 150 min
math: true
prereqs:
  - /math/limits-and-continuity/two-questions-algebra-cannot-answer/
  - /math/functions/functions-in-pieces/
  - /math/advanced-algebra/recurrences/
next:
  - /math/limits-and-continuity/computing-limits/
---

## The problem

A car dealer sells on credit. The customer borrows L dollars and pays them back in n equal monthly payments. For a monthly interest rate r the dealer's program uses the formula that banks use. Lesson 5.6 worked it out for one loan. With letters it reads:

$$P(r) = \frac{r\,L\,(1 + r)^n}{(1 + r)^n - 1}$$

For 12,000 dollars over 48 months at 0.5% a month it prints 281.82 dollars. Then the marketing department announces a campaign: financing at zero per cent. The program is given r = 0. On top of the fraction stands $$0 \cdot 12{,}000 \cdot 1 = 0$$. Below stands $$1 - 1 = 0$$. The program stops with the message "division by zero".

Everybody in the showroom knows what the payment must be. Without interest the customer pays back what was borrowed, in 48 equal parts: $$\tfrac{12{,}000}{48} = 250$$ dollars. But that number comes from common sense. The formula did not give it.

{% include figure.html name="lim-loan" caption="The payment for 12,000 dollars over 48 months. The formula gives a value for every rate except one." %}

The programmer has to put something into the program for r = 0, and she wants to be sure that it fits the rest. She cannot ask the formula at 0. She can ask it near 0, as lesson 8.1 asked for the speed of a car near one moment. Three things could go wrong. The values near 0 could settle on a number other than 250. They could settle on one number for rates above 0 and on another for rates below. Or they could not settle at all.

**What does a formula say about a place where it has no value, how do you find it out, and how do you recognise the cases in which the answer is "nothing"?**

## Building the idea

### Step 1: Ask the neighbours

Give the program rates that come closer and closer to 0.

| rate a month | 1% | 0.5% | 0.1% | 0.01% | 0.001% |
| --- | --- | --- | --- | --- | --- |
| payment | 316.01 | 281.82 | 256.17 | 250.61 | 250.06 |

The formula also takes rates below 0. No dealer offers them, because the customer would pay back less than the loan, but the formula does not know that.

| rate a month | −1% | −0.5% | −0.1% | −0.01% | −0.001% |
| --- | --- | --- | --- | --- | --- |
| payment | 193.55 | 220.58 | 243.92 | 249.39 | 249.94 |

From above the payments come down to 250, and from below they climb up to it. In the words of lesson 8.1: the payment comes as close to 250 as you like, and stays that close, for every rate that is near enough to 0 and is not 0 itself. So

$$\lim_{r \to 0} P(r) = 250$$

Read it aloud: "the limit of P of r, as r goes to 0, is 250". The formula is silent at 0, and all its neighbours say 250. That is the entry for the program.

Look also at the way in which the payments close in. Their distances from 250 are 6.17, then 0.61, then 0.06. Each time the rate becomes ten times smaller, the distance becomes ten times smaller. An approach as orderly as this is a good sign for a table, and Step 5 comes back to it.

Here is the idea in general, for a function f and a place a.

> $$\lim_{x \to a} f(x) = L$$ says: the values f(x) come as close to L as you like, and stay that close, for all x that are near enough to a, on both sides of a, and are not a itself.

Three parts of this sentence do work in this lesson: "all x", "on both sides", and "not a itself".

### Step 2: The limit never looks at the place itself

The sentence leaves x = a out on purpose. That has a consequence which surprises many people: what the function does at a has no influence on the limit at a.

The dealer's program could treat r = 0 in three ways. It could keep the bare formula, which has no value there. It could be given a special rule with some other number, say a fee of 300 dollars for the campaign. Or it could be given the special rule "250". Those are three different functions.

{% include figure.html name="lim-three" caption="Three functions that differ only at the place a. An open circle means that the curve does not reach this point. All three have the same limit at a." %}

In all three cases the limit at 0 is 250, because the neighbours are the same. The limit tells you about the road to a place. The value tells you about the place. Each can exist without the other, and when both exist they can still disagree.

On a graph there is a simple way to keep the two apart. Cover the place with your thumb. Ask where the curve is heading under your thumb, from the left and from the right. That is the question of the limit. Then lift the thumb and look at what the function does there. That is the question of the value.

### Step 3: One side at a time

A train passes at 25 m/s and sounds its horn, a steady tone of 700 Hz. You know the effect from the street: a horn that comes towards you sounds higher, and it drops when it has passed. Physics gives the pitch that a microphone hears. If the microphone stands d metres beside the track, and t counts the seconds from the moment of passing, then

$$\begin{aligned} &f(t) = \frac{700 \cdot 343}{343 + 25\,s(t)} \\[4pt] &\text{with}\quad s(t) = \frac{25t}{\sqrt{d^2 + (25t)^2}} \end{aligned}$$

Here 343 m/s is the speed of sound, and 25t is the place of the horn along the track. The number s(t) says which share of the train's speed points away from the microphone. It is −1 while the train comes straight at the microphone, 1 when it runs straight away from it, and something in between when it passes at the side. (To keep things simple, t is the time at which the sound leaves the horn.)

Take first a microphone that lies between the rails, so d = 0. Then $$s(t) = \tfrac{25t}{\lvert 25t \rvert}$$, which is −1 for every t before the passing and 1 for every t after it.

| t in seconds | −1 | −0.1 | −0.01 | 0.01 | 0.1 | 1 |
| --- | --- | --- | --- | --- | --- | --- |
| pitch in Hz | 755.0 | 755.0 | 755.0 | 652.4 | 652.4 | 652.4 |

At t = 0 the formula reads $$\tfrac{0}{0}$$ and has no value. Its neighbours do not agree. Before the passing every value is $$\tfrac{700 \cdot 343}{318} = 755.0$$, and after it every value is $$\tfrac{700 \cdot 343}{368} = 652.4$$. No single number is close to all of them. So there is no limit at t = 0.

Still there is something to say, one side at a time. The values for t below 0 settle on 755.0. This is the **limit from the left**. The values for t above 0 settle on 652.4, the **limit from the right**. They are written with a small minus or plus at the place:

$$\lim_{t \to 0^-} f(t) = 755.0 \qquad \lim_{t \to 0^+} f(t) = 652.4$$

Together they are called the **one-sided limits**. The small minus has nothing to do with negative numbers. $$x \to 5^-$$ means that x comes to 5 from below, through 4.9 and 4.99.

Now the words "on both sides" in the sentence of Step 1 turn into a rule.

> The limit at a exists exactly when both one-sided limits exist and are the same number. Then that number is the limit.

Put the microphone 10 metres beside the track, and the same formula behaves differently.

| t in seconds | −1 | −0.1 | −0.01 | −0.001 | 0.001 | 0.01 | 0.1 | 1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| pitch in Hz | 750.8 | 712.6 | 701.3 | 700.1 | 699.9 | 698.7 | 687.8 | 655.6 |

Both one-sided limits are 700, so the limit is 700. Here the formula also has a value at t = 0, and it is 700 as well.

{% include figure.html name="lim-horn" caption="The pitch for two microphones. Between the rails it arrives at one height from the left and at another from the right. Beside the track it slides through 700 Hz." %}

Sometimes only one side exists. The root $$\sqrt{x}$$ has no values to the left of 0, and then the limit from the right is all there is to ask for at 0.

### Step 4: Three ways to have no limit

The horn between the rails showed one way in which a limit can fail. There are two more, and it pays to know all three by sight.

{% include figure.html name="lim-four" caption="What a function can do near a place. Only in the first picture do the values settle on one number." %}

**Two numbers.** The one-sided limits exist and differ. The graph has a jump. A table shows two columns that each settle, on different numbers.

**No bound.** Take $$\tfrac{1}{x^2}$$ near 0. For x = 0.1, 0.01 and 0.001 its values are 100, then 10,000, then 1,000,000. They pass every bound, so they cannot stay close to any number. People write $$\lim_{x \to 0} \tfrac{1}{x^2} = \infty$$ for this. Read it as a description of how the limit fails, and not as a limit that exists: ∞ is not a number, and no value is close to it. Lesson 8.4 is about this case.

**No rest.** Take $$\sin\tfrac{\pi}{x}$$ near 0. The closer x comes to 0, the faster $$\tfrac{\pi}{x}$$ grows, and the sine swings between −1 and 1 without end. However near to 0 you look, there are still places with the value 1 and places with the value −1. No number is close to both.

In all three cases the same thing is true, and it is the exact meaning of "there is no limit": for every number L, the sentence "the values come as close to L as you like and stay that close" is false.

| what the values do near a | what a table shows | what you say |
| --- | --- | --- |
| settle on one number L | both sides close in on L | the limit is L |
| settle on two numbers | each side closes in, on different numbers | no limit, two one-sided limits |
| pass every bound | larger and larger sizes | no limit, the values grow without bound |
| swing without end | no pattern, or a new pattern in every table | no limit |

The two sides need not fail in the same way. The values can pass every bound on the left and settle on a number on the right. Then give a verdict for each side. If one side has no limit, the whole has none.

### Step 5: What a table can tell you, and what it cannot

A table shows a handful of inputs. A limit is a statement about all inputs near a place. So a table is evidence, and never proof. Four habits make the evidence strong, and each of them guards against one trap.

**1. Take both sides.** A table on the right of the horn between the rails says 652.4 three times. Without the left side you would never see the jump.

**2. Take crooked inputs.** Here is $$\sin\tfrac{\pi}{x}$$ in three tables.

| x | value | x | value | x | value |
| --- | --- | --- | --- | --- | --- |
| 0.1 | 0 | 0.3 | −0.866 | 0.13 | −0.823 |
| 0.01 | 0 | 0.03 | −0.866 | 0.013 | 0.239 |
| 0.001 | 0 | 0.003 | −0.866 | 0.0013 | −0.663 |

The first table "shows" the limit 0 and the second one "shows" −0.866. Both are artefacts of round inputs: $$\tfrac{\pi}{0.01}$$ is a whole number of half turns, and the sine of that is 0. Only the crooked inputs of the third table tell the truth, that the values never rest.

**3. Watch the steps between the rows, and not only the rows.** In the loan table each step was a tenth of the one before. If the steps shrink in such an orderly way, that is a good sign that the values are settling. If the steps grow as you come nearer, the values are not settling yet: either there is no limit, or your table stops before the interesting part. Example 3 and Problem 8 show how expensive it is to miss this.

**4. Do not go too far.** A calculator keeps about ten digits, and a computer about sixteen. Very close to the place, a formula like the loan formula subtracts two numbers that agree in nearly all of them, and what is left is rounding. The code box of lesson 8.1 showed it for the speed of the car.

A steep slope is the hardest case for a table and for the eye. Try it.

{% include viz.html type="function-plot" family="step" caption="Set w to 0 and you have a true jump: two one-sided limits and no limit. Set w to 0.01, and from far away the picture is the same. Yet now the limit at 0 exists. Zoom in until you can see it." %}

And when a table has done its work, look for a reason: a piece of algebra, an argument about the situation, or the way in which the formula was made. A table tells you what to believe. The reason tells you why it is true. For the loan the reason comes next.

## Where the formula comes from

**The sentence, and its two halves.** Everything in this lesson rests on one sentence. The limit of f at a is L when the values f(x) come as close to L as you like, and stay that close, for all x near enough to a that are not a. This is still a sentence in ordinary words, and lesson 8.1 said what "as close as you like" means: name any tolerance, however small, and the values are within it once x is near enough. Later in this stage the sentence is written with symbols, and then proofs can be built on it. For finding limits, the words are enough.

The inputs "near a, and not a" fall into two groups, those on the left of a and those on the right. If the values of both groups come as close to L as you like, then all of them do. And if all of them do, each group does. That is the whole reason for the rule of Step 3: a limit exists exactly when both one-sided limits exist and agree.

It also shows why the horn between the rails has no limit. A limit L would have to be within 1 Hz of 755.0, because of the left side, and within 1 Hz of 652.4, because of the right side. No number is both.

**Where the hole in the loan formula comes from.** The table of Step 1 said 250. Here is the reason, and it shows where such holes come from.

Follow the debt month by month, with $$q = 1 + r$$ for the monthly factor. Each month the debt is multiplied by q, and then the payment P is taken off.

$$\begin{aligned} &\text{after 1 month:} \quad Lq - P \\[4pt] &\text{after 2 months:} \quad (Lq - P)\,q - P \\[4pt] &\quad = Lq^2 - P\,(1 + q) \\[4pt] &\text{after n months:} \quad Lq^n \\[4pt] &\quad {} - P\,(1 + q + q^2 + \dots + q^{\,n-1}) \end{aligned}$$

The loan is paid when the last line is 0. So

$$P = \frac{L\,q^n}{1 + q + q^2 + \dots + q^{\,n-1}}$$

Call this the long formula. It has no hole. At r = 0 the factor q is 1, every power of it is 1, and the sum below the line is n. The long formula says $$P = \tfrac{L}{n}$$, which is $$\tfrac{12{,}000}{48} = 250$$.

It also explains the table. For a rate near 0, each of the 48 terms below the line is near 1, so their sum is near 48, and the top is near 12,000. The payment must be near 250, from both sides.

The hole came in with the next step. Nobody wants to add up 48 powers, so the sum is replaced by the formula for a geometric sum from lesson 5.2:

$$1 + q + q^2 + \dots + q^{\,n-1} = \frac{q^n - 1}{q - 1} = \frac{(1 + r)^n - 1}{r}$$

Put that below the line, and you have the bank's formula of the opening. But lesson 5.2 found the sum formula by dividing by $$q - 1$$, and so it holds for every q except 1. For every rate except 0 the long formula and the bank's formula are the same number. At the rate 0 only the long one has a value.

Many holes are made in this way. A short formula was bought with a division, and at one place the division fails. The limit gives back what the division took away.

**Why the horn beside the track passes through 700.** At the moment of passing, the train moves across your line of sight, neither towards you nor away. The share s(0) is $$\tfrac{0}{d} = 0$$ for every microphone beside the track, and the pitch is the true one, $$\tfrac{700 \cdot 343}{343} = 700$$. Between the rails there is no "across". The train comes straight at the microphone until it is upon it, and then it leaves straight away from it. That is the jump.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** To find a limit at a place, cover the place. Make a table with inputs on both sides that come closer by a factor of ten, and that are not all round numbers. Watch the steps between the rows: do they shrink? Then give one of four verdicts: one number, two numbers, no bound, no rest. At the end look for a reason, and when a formula reads $$\tfrac{0}{0}$$, look for the division that made the hole. For the difference between a limit and a value, think of the dealer: 250 is what the neighbours say, and the fee of 300 dollars would be what stands at the place.
</div>

## Worked by hand

### Example 1: An error in one cell of a spreadsheet

In a heat exchanger hot oil flows through a pipe, and cooling water flows around the pipe in the other direction. How much heat goes over depends on the gap in temperature between the two streams. The gap is not the same along the pipe. Say it is a degrees at one end and b degrees at the other. Engineers work with one average gap for the whole pipe, the log mean temperature difference:

$$M = \frac{a - b}{\ln\dfrac{a}{b}}$$

An engineer keeps a = 30 and lets a spreadsheet run through b = 20, 21, 22 and so on up to 40. For b = 20 the sheet shows 24.66. For b = 30 it shows an error.

**Asked.** What belongs in the cell for b = 30, and whether the cells near it can be trusted.

**Plan.** At b = 30 the formula reads $$\tfrac{0}{\ln 1} = \tfrac{0}{0}$$. Ask the neighbours on both sides and watch the steps. Then look for a reason in the exchanger itself.

**Work.** One cell by hand, for b = 29: $$\ln\tfrac{30}{29} = 0.033902$$, and $$\tfrac{1}{0.033902} = 29.497$$. The others go the same way.

| b | 29 | 29.9 | 29.99 | 30.01 | 30.1 | 31 |
| --- | --- | --- | --- | --- | --- | --- |
| M | 29.497 | 29.950 | 29.995 | 30.005 | 30.050 | 30.497 |

On the left the distances from 30 are 0.503, 0.050 and 0.005. On the right they are 0.005, 0.050 and 0.497. Each time b comes ten times closer to 30, the value comes ten times closer to 30, on both sides. So

$$\lim_{b \to 30} M = 30$$

The table shows a second thing. Every value is very nearly the ordinary mean of a and b. For b = 29 the mean is 29.5 and M is 29.497. For b = 31 the mean is 30.5 and M is 30.497.

{% include figure.html name="lim-exchanger" caption="The temperatures of the two streams along the pipe. On the left the gap is 30 degrees at one end and 20 at the other. On the right it is 30 at both ends, and then it is 30 all the way." %}

**Close.** Now the reason. Along the pipe the gap changes by a fixed percentage for every metre, as in the exponential decay of lesson 4.1, and that is where the logarithm in the formula comes from. If the gap is 30 degrees at both ends, the percentage is zero, and the gap is 30 degrees all the way. The average of a gap that is 30 everywhere can only be 30. And the neighbours must come close to it: with 30 at one end and b at the other, the gap lies between b and 30 all along the pipe, and so does its average. When b comes to 30, there is no room left for another number. So the limit that the table found is the value that the physics demands, and the cell gets a rule of its own: if a and b agree, show a.

Can the cells nearby be trusted? Their values, yes. But very near b = 30 the sheet divides one tiny rounded number by another, which is habit 4 of Step 5. A careful program switches to the ordinary mean when a and b differ by less than a thousandth of a degree. The table shows how little that costs: at a difference of 1 degree the two means differ by 0.003 degrees, and at 0.1 degrees by 0.00003. Far from 30 the ordinary mean will not do. For b = 20 it gives 25 where the formula gives 24.66, which is 1.4% too much.

### Example 2: Your move. One pound too much

Lesson 3.8 opened with a worker who was afraid that a pay rise would cost him money. He was wrong, because his tax was charged band by band, each rate on its own part of the income. But there has been a tax that worked the way he feared.

Until December 2014 the buyer of a house in the United Kingdom paid a duty on the whole price, at a rate that was set by the price. Nothing was paid for a price up to 125,000 pounds. Above that and up to 250,000 pounds the duty was 1% of the whole price, and above that and up to 500,000 pounds it was 3% of the whole price. People called it the slab system. Write D(p) for the duty on a price of p pounds.

**Asked.** (a) The one-sided limits of D at 125,000 and at 250,000, the values there, and whether D has a limit at these places. (b) A house is on offer for 252,000 pounds. Compare what the buyer pays in all, price and duty, with a sale at 250,000 pounds. What do you expect to find in a list of the prices at which houses were really sold? (c) The repair: each rate is charged only on the part of the price that lies in its band. Write the repaired rule, and show with one-sided limits that it has no jump.

**Plan.** D is a function in pieces (lesson 3.8). It is 0 for prices up to 125,000, it is $$0.01\,p$$ above that and up to 250,000, and it is $$0.03\,p$$ above that. At a joint of two pieces, work out each side with its own piece. Try each part before you open it.

<details class="check" markdown="1">
<summary>(a) The two sides</summary>

At 125,000 the piece on the left is 0, so the limit from the left is 0, and the value is 0 too. On the right the piece is $$0.01\,p$$. For prices of 126,000, then 125,100, then 125,001 pounds the duty is 1,260, then 1,251, then 1,250.01 pounds. The limit from the right is 1,250.

At 250,000 the piece on the left is $$0.01\,p$$, which gives the limit 2,500 and also the value 2,500. On the right the piece is $$0.03\,p$$. A price of 250,001 pounds costs 7,500.03 pounds of duty, and the limit from the right is 7,500.

$$\begin{aligned} &\lim_{p \to 250{,}000^-} D(p) = 2{,}500 \\[4pt] &\lim_{p \to 250{,}000^+} D(p) = 7{,}500 \end{aligned}$$

At both places the one-sided limits differ, so D has no limit there. The duty jumps by 1,250 pounds at the first joint and by 5,000 pounds at the second.

</details>

<details class="check" markdown="1">
<summary>(b) The house for 252,000</summary>

At 250,000 pounds the buyer pays $$250{,}000 + 2{,}500 = 252{,}500$$ in all. At 252,000 pounds the duty is $$0.03 \cdot 252{,}000 = 7{,}560$$, and the buyer pays 259,560 in all.

So the seller gets 2,000 pounds more, and the buyer pays 7,060 pounds more. The 5,060 pounds between them go to the state. A buyer will fight hard to bring this price down to 250,000, and a seller gives up little by agreeing.

In a list of real sales you would expect a pile of prices at exactly 250,000 pounds and very few just above. That is what the lists of those years show.

</details>

<details class="check" markdown="1">
<summary>(c) The repair</summary>

Band by band, the rule reads: 0 for prices up to 125,000, then $$0.01\,(p - 125{,}000)$$ up to 250,000. The second band is full at $$0.01 \cdot 125{,}000 = 1{,}250$$ pounds, so above 250,000 the duty is $$1{,}250 + 0.03\,(p - 250{,}000)$$. Each joint needs both sides.

| joint | from the left | from the right |
| --- | --- | --- |
| 125,000 | 0 | 0.01 · 0 = 0 |
| 250,000 | 0.01 · 125,000 = 1,250 | 1,250 + 0.03 · 0 = 1,250 |

At both joints the one-sided limits agree, and the value there is the same number. There is no jump, and one pound more on the price never costs more than 3 pence of duty.

</details>

{% include figure.html name="lim-cliff" caption="The duty against the price of the house. The dashed line is the repair of part (c)." %}

**Close.** Try the repair on the house of part (b). Its duty is $$1{,}250 + 0.03 \cdot 2{,}000 = 1{,}310$$ pounds, where the slab system took 7,560. The repair costs the state a great deal of money if the rates stay as they are. When the United Kingdom changed to bands in December 2014, it raised the rates of these two bands to 2% and 5%.

People who design taxes and benefits call a step like the one in part (a) a cliff. The test for it is the one that you have just used, and it works for every rule that is written in pieces: at each joint, work out the limit from the left and the limit from the right. If they differ, two people in almost the same position are treated very differently, and both will change what they do because of it.

### Example 3: Off the usual path. The jump that was not there

A sound engineer records the train of Step 3 with a microphone that stands 1 metre beside the track. Her software prints the pitch every tenth of a second.

| t in seconds | −0.25 | −0.15 | −0.05 | 0.05 | 0.15 | 0.25 |
| --- | --- | --- | --- | --- | --- | --- |
| pitch in Hz | 754.3 | 753.0 | 742.2 | 662.3 | 653.9 | 653.0 |

She writes in her report: "At the moment of passing the pitch jumps down by 80 Hz. The limit from the left is about 742 Hz and the limit from the right is about 662 Hz."

**Asked.** Is the report right? What are the one-sided limits of the pitch at t = 0?

**Plan.** Do not trust the table before you have looked at its steps. Then go closer, with the formula of Step 3 and d = 1.

<details class="check" markdown="1">
<summary>Solution</summary>

**Work.** On the left side the readings are 754.3, 753.0 and 742.2. The steps between them are 1.3 Hz and then 10.8 Hz. The pitch is not settling as it comes near t = 0. It is moving faster and faster. That is the opposite of what a one-sided limit looks like, and it says that the table stops before the interesting part.

So she sets the software to a hundredth of a second and records the gap between −0.05 s and 0.05 s.

| t in seconds | pitch in Hz | t in seconds | pitch in Hz |
| --- | --- | --- | --- |
| −0.05 | 742.2 | 0.01 | 687.8 |
| −0.04 | 738.0 | 0.02 | 677.9 |
| −0.03 | 732.0 | 0.03 | 670.7 |
| −0.02 | 723.6 | 0.04 | 665.7 |
| −0.01 | 712.6 | 0.05 | 662.3 |
| 0 | 700.0 | | |

The 80 Hz are not a jump. The pitch slides through them in a tenth of a second. To be sure about the limit, go closer by factors of ten, as in Step 1.

| t in seconds | −0.01 | −0.001 | −0.0001 | 0.0001 | 0.001 | 0.01 |
| --- | --- | --- | --- | --- | --- | --- |
| pitch in Hz | 712.6 | 701.3 | 700.1 | 699.9 | 698.7 | 687.8 |

The distances from 700 are 12.6, then 1.3, then 0.1, on both sides. Now the steps shrink in an orderly way. Both one-sided limits are 700 Hz, and so the limit is 700 Hz.

{% include figure.html name="lim-horn-near" caption="Left: six readings, a tenth of a second apart. Right: the pitch every hundredth of a second, inside the gap of the left picture." %}

**The wrong turn** was to read two one-sided limits off rows that were still moving. Compare with the microphone between the rails, where there is a true jump: its readings were 755.0, 755.0 and 755.0, level right up to the place. Here the last step before the gap was eight times as large as the step before it. That is the sign to look for, and it is habit 3 of Step 5.

Be honest about what the second and third tables prove. They cannot rule out a tiny jump that hides between −0.0001 s and 0.0001 s. Only a reason can do that. Here the reason is the one from the derivation: beside the track the share s(t) passes through 0 without a jump, because $$\sqrt{d^2 + (25t)^2}$$ is never 0 when d is not 0.

**Close.** A check on the scale. The train needs $$\tfrac{2}{25} = 0.08$$ s to run from 1 m before the microphone to 1 m after it. In that time the direction to the horn swings round by a quarter turn, and so most of the change in pitch must happen within about a tenth of a second. That agrees with the second table, and it explains why readings 0.1 s apart could not show it. For the microphone 10 m beside the track the same change takes about a second.

In physics a true jump is nearly always the sign of a simplified model. The microphone between the rails would need a train with no width and a horn with no size. Lesson 8.1 met the same thing in the ball that has no speed at the moment of the bounce (Problem 8 there): the jump belongs to the simple model, and a closer look at the real thing shows a very steep slope. Rules that people write down are another matter. The duty of Example 2 jumped as sharply as the law said.

**Answer:** The report is wrong. There is no jump. Both one-sided limits are 700 Hz.

</details>

## What people get wrong

- **"The limit at a is f(a)."** Very often the two are equal, and later in this stage the functions for which this always holds get a name. But it is not what a limit means, and the loan formula has a limit of 250 at a place where it has no value at all. *How to notice:* you put a into the formula and never looked at a neighbour. Ask whether your answer would change if someone changed the function at this one place. For a limit it must not.
- **"0 divided by 0 means that there is no limit." Or: "it is 0." Or: "it is 1."** The fraction $$\tfrac{0}{0}$$ says only that the formula is silent. The loan gave 250, the exchanger gave 30, and the horn between the rails gave nothing. *How to notice:* an answer that was found without a single neighbour.
- **A table from one side.** To the right of the passing, the horn between the rails reads 652.4 three times, and that looks like a limit. *How to notice:* every input in your table is larger than a, or every one is smaller.
- **Round inputs.** The inputs 0.1, 0.01 and 0.001 "show" that $$\sin\tfrac{\pi}{x}$$ has the limit 0. *How to notice:* a function that swings, and inputs that all have the same form. Try 0.13 and 0.013.
- **Treating ∞ as a limit that exists.** "The limit is ∞" is a short way to say that the values pass every bound. *How to notice:* somebody calculates with it, as in "∞ − ∞ = 0". Lesson 8.4 shows how wrong that can go.
- **Reading a jump off a steep slope.** A coarse table or a small picture cannot tell the two apart. *How to notice:* the last step before the place is larger than the step before it. Rows that settle have steps that die down.
- **Reading $$x \to 5^-$$ as "x goes to −5".** The small minus sits above the line and says "from below". *How to notice:* a table with inputs near −5 for a question about the place 5.
- **Going too near.** With a rate of 0.0000000000001% a computer finds a payment of about 225 dollars for the loan of the opening, and with a still smaller rate it divides by zero. *How to notice:* values that had settled begin to wander when you go closer. Believe the rows before the wandering.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** The picture shows the whole graph of a function f. A filled dot is a value of f. An open circle is a point that the graph does not reach.

{% include figure.html name="lim-read" caption="The function f of Problem 1, for x from 0 to 8." %}

For each of the places 1, 3, 5, 6 and 7, read off the limit from the left, the limit from the right, the limit, and the value. Write "none" where there is none.

<details class="check" markdown="1">
<summary>Solution</summary>

Cover the place, follow the curve to it from each side, and only then look at the dot.

| place | from the left | from the right | limit | value |
| --- | --- | --- | --- | --- |
| 1 | 1 | 1 | 1 | none |
| 3 | 2 | 2 | 2 | 3.5 |
| 5 | 3 | 1 | none | 1 |
| 6 | 1.5 | 1.5 | 1.5 | 1.5 |
| 7 | none | 2 | none | none |

At 1 the graph has a hole and no dot: a limit without a value. At 3 the dot lies off the road, and the limit does not care. At 5 the two sides arrive at different heights. At 6 nothing happens at all, and that is the ordinary case: limit and value agree. At 7 the values on the left pass every height on the page, so there is no limit from the left. The right side has one.

**Check.** Count the places where the limit exists and equals the value. Only the place 6 passes. A place where you found a limit must have equal entries in the first two columns, and the table has that in rows 1, 3 and 6.

**Answer:** Limits: 1 at the place 1, 2 at the place 3, none at 5, 1.5 at 6, none at 7. Values: none, 3.5, 1, 1.5, none.

</details>

**2.** Make a table for each function and say what its values do near the place. Use at least three inputs on each side that the function allows.

- (a) $$\dfrac{x^3 - 8}{x - 2}$$ near x = 2
- (b) $$\dfrac{2^h - 1}{h}$$ near h = 0
- (c) $$x^x$$ near x = 0, for positive x only
- (d) $$\dfrac{\lvert x - 4 \rvert}{x - 4}$$ near x = 4

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For x = 2.1, 2.01 and 2.001 the values are 12.61, then 12.0601, then 12.006001. For x = 1.9, 1.99 and 1.999 they are 11.41, then 11.9401, then 11.994001. Both sides close in on 12, and the distance shrinks ten times with each row. The limit is 12. The reason: $$x^3 - 8 = (x - 2)(x^2 + 2x + 4)$$, so for every x except 2 the fraction is $$x^2 + 2x + 4$$, and near 2 that is near $$4 + 4 + 4 = 12$$.

(b) For h = 0.1, 0.01 and 0.001 the values are 0.71773, then 0.69556, then 0.69339. For h = −0.1, −0.01 and −0.001 they are 0.66967, then 0.69075, then 0.69291. The two sides close in on a number between 0.69291 and 0.69339. The limit is 0.693, to three places. Problem 9 says which number this is.

(c) For x = 0.1, 0.01, 0.001 and 0.0001 the values are 0.79433, then 0.95499, then 0.99312, then 0.99908. The distances from 1 are 0.206, 0.045, 0.0069 and 0.0009. They shrink, though by less than ten times a row, so this limit is reached slowly. The limit from the right is 1. There is no left side to ask, because $$x^x$$ is not defined for negative numbers such as −0.01.

(d) For x above 4 the top is the same as the bottom, and the value is 1. For x below 4 the top is the bottom with the sign changed, and the value is −1. The limit from the right is 1, the limit from the left is −1, and there is no limit.

**Check.** (a) Put x = 2.01 into $$x^2 + 2x + 4$$: $$4.0401 + 4.02 + 4 = 12.0601$$, the same as the table. (c) One more row: for x = 0.00001 the value is 0.99988.

**Answer:** (a) 12. (b) About 0.693. (c) 1, from the right. (d) No limit: −1 from the left and 1 from the right.

</details>

**3.** Can it happen? For each statement about a function f, give an example, or say why there is none.

- (a) The limit of f at 2 is 5, and f(2) = 7.
- (b) f(2) = 5, and f has no limit at 2.
- (c) The limit from the left at 2 is 3, the limit from the right at 2 is 3, and f has no limit at 2.
- (d) The limit of f at 2 is 5, and no input at all has the value 5.
- (e) The limit of f at 2 is 5, and f(1.999) = −100.
- (f) The limit of f at 2 is 5, and however close to 2 you look, there is always an input other than 2 with a negative value.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Yes. Take $$f(x) = x + 3$$ for every x except 2, and f(2) = 7. This is the dealer with the fee.

(b) Yes. Take f(x) = 0 for x below 2 and f(x) = 5 from 2 on. The value at 2 is 5, and the one-sided limits are 0 and 5.

(c) No. When both one-sided limits exist and agree, their common number is the limit. That is the rule of Step 3.

(d) Yes. Take $$f(x) = x + 3$$ and leave the place 2 out. The only input that could give 5 is 2, and it is not allowed. A limit is a number that the values approach. They need not reach it.

(e) Yes. Take f(x) = 5 everywhere except at 1.999, where f is −100. For all inputs nearer to 2 than 0.001 the value is 5. The limit speaks about inputs that are near enough, and 1.999 is not.

(f) No. If the limit is 5, then all inputs near enough to 2, other than 2, have values within 1 of 5. Those values lie between 4 and 6, and none is negative.

**Check.** Compare (e) and (f). One stray value at a fixed place does no harm. Stray values at places as near as you like break the words "stay that close".

**Answer:** (a) possible, (b) possible, (c) impossible, (d) possible, (e) possible, (f) impossible.

</details>

**4.** Draw the graph of one function f for x from 0 to 8 that has all five properties.

- (a) The limit from the left at 1 is 2.
- (b) The limit from the right at 1 is −1.
- (c) f(1) = 2.
- (d) The limit at 4 is 0, and f(4) = 3.
- (e) Near 6 the values pass every bound in size, on both sides.

Then say which parts of your drawing were forced and which were free.

<details class="check" markdown="1">
<summary>Solution</summary>

Many graphs will do. Here is one.

{% include figure.html name="lim-sketch" caption="One graph with the five properties. Yours can look different between the marked places." %}

Forced: at the place 1 the curve arrives at the height 2 from the left, and the dot of f(1) lies at the height 2. On the right of 1 the curve starts from the height −1, and it cannot have a dot there, because f(1) is already 2. At the place 4 both sides arrive at the height 0, the point (4, 0) is left open, and a single dot lies at (4, 3). Near 6 both sides leave the page.

Free: everything between the marked places. The pieces may be straight or bent, and they may rise or fall, as long as they arrive at the right heights. Whether f has a value at 6 is free as well. And near 6 both sides may go down in place of up, or one up and one down, because (e) speaks only of the size of the values.

**Check.** Read your own drawing as in Problem 1 and fill in the table for the places 1, 4 and 6. It must show: 2 and −1 and the value 2; 0 and 0 and the value 3; none and none.

**Answer:** A graph such as the one shown. Forced are the heights at which the pieces arrive at 1 and at 4, the two dots, and the way out of the page at 6.

</details>

### In the wild

**5.** A projector lens has the focal length 50 mm. If the slide is g millimetres in front of the lens, its sharp picture lies b millimetres behind the lens, where

$$b = \frac{50\,g}{g - 50}$$

- (a) Work out b for g = 60, 55, 51 and 50.1. Then for g = 40, 45, 49 and 49.9.
- (b) What happens to b near g = 50? Say it for each side. Is there a limit?
- (c) A negative b means that no picture forms on a screen. You see the picture when you look into the lens, as with a magnifying glass. For which g is that so?
- (d) The slide sits at g = 50.5 mm. How far away must the screen be? Someone bumps the projector, and the slide moves to 50.4 mm. Where is the sharp picture now?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each value is one division, such as $$\tfrac{50 \cdot 60}{60 - 50} = \tfrac{3000}{10} = 300$$.

| g in mm | 60 | 55 | 51 | 50.1 | 49.9 | 49 | 45 | 40 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| b in mm | 300 | 550 | 2,550 | 25,050 | −24,950 | −2,450 | −450 | −200 |

{% include figure.html name="lim-lens" caption="The place of the picture against the place of the slide. The dashed line marks the focal length." %}

(b) From the right the values grow past every bound. From the left they fall below every bound. There is no limit, and there is no one-sided limit either. Even the short description "b goes to ∞" is true only for the right side. For the left side it is "b goes to −∞".

(c) For g below 50: the slide is nearer to the lens than the focal length.

(d) $$b = \tfrac{50 \cdot 50.5}{0.5} = 5050$$ mm, so the screen stands 5.05 m away. After the bump, $$b = \tfrac{50 \cdot 50.4}{0.4} = 6300$$ mm. A tenth of a millimetre at the slide has moved the sharp picture by 1.25 m.

**Check.** The lens law behind the formula is $$\tfrac1g + \tfrac1b = \tfrac1{50}$$. For g = 60 and b = 300: $$\tfrac{5}{300} + \tfrac{1}{300} = \tfrac{6}{300} = \tfrac{1}{50}$$.

**Answer:** (a) 300, 550, 2,550, 25,050 and −200, −450, −2,450, −24,950 mm. (b) No limit: without bound upwards from the right and downwards from the left. (c) For g below 50 mm. (d) 5.05 m, and 6.30 m after the bump.

Part (d) is the practical meaning of a place where the values run away. Near it the output answers violently to the smallest change of the input. This is why a projector is focused with a fine screw.

</details>

**6.** A robot drives for T = 2 seconds at v = 0.5 m/s and turns steadily at ω radians per second while it drives. It starts at the origin and heads along the x-axis. Its path is a piece of a circle, and it ends at

$$x = \frac{v}{\omega}\,\sin(\omega T) \qquad y = \frac{v}{\omega}\,\bigl(1 - \cos(\omega T)\bigr)$$

For ω = 0 the robot drives straight ahead, and the program stops with a division by zero.

- (a) Work out the end point for ω = 1, 0.5, 0.1 and 0.01. What does a negative ω change?
- (b) What are the limits of x and of y for ω going to 0? Give a reason that does not need the table.
- (c) The programmer adds a rule: "if ω is between −0.001 and 0.001, use the limit". By how much can the end point be wrong then?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With v = 0.5 and T = 2, and the calculator set to radians:

| ω | 1 | 0.5 | 0.1 | 0.01 |
| --- | --- | --- | --- | --- |
| x in m | 0.4546 | 0.8415 | 0.99335 | 0.999933 |
| y in m | 0.7081 | 0.4597 | 0.09967 | 0.010000 |

For −ω the sine changes its sign and so does the factor $$\tfrac{v}{\omega}$$, so x stays the same. The cosine stays and the factor changes its sign, so y changes its sign. The robot turns to the other side, and its path is the mirror image.

(b) The values of x close in on 1, and the values of y close in on 0, from both sides. The limits are 1 and 0. The reason: write u for the angle ωT. Then $$x = vT \cdot \tfrac{\sin u}{u}$$ and $$y = vT \cdot \tfrac{1 - \cos u}{u}$$, and $$vT = 1$$ metre. For small u, lesson 6.14 has $$\tfrac{\sin u}{u}$$ close to 1 and $$1 - \cos u$$ close to $$\tfrac{u^2}{2}$$, so the second quotient is close to $$\tfrac u2$$ and goes to 0.

A robot that does not turn drives 1 m straight ahead and ends at (1, 0). That agrees, and it is a good check. It is not the reason, because it speaks of the place ω = 0, and a limit asks the neighbours.

(c) Look at the y-row once more: 0.09967 for ω = 0.1 and 0.010000 for ω = 0.01. For small ω, y is very nearly ω itself. At ω = 0.001 the true end point is (0.999999, 0.001), and the rule puts the robot at (1, 0). That is wrong by 1 mm to the side and by a thousandth of a millimetre along the path.

**Check.** A second view of (c). For small angles $$1 - \cos u$$ is close to $$\tfrac{u^2}{2}$$ (lesson 6.14). With u = 2ω this gives $$y \approx \tfrac{0.5}{\omega} \cdot \tfrac{4\omega^2}{2} = \omega$$, as the table said.

**Answer:** (a) (0.4546, 0.7081), (0.8415, 0.4597), (0.99335, 0.09967), (0.999933, 0.010000). A negative ω mirrors the path. (b) x goes to 1 and y goes to 0. (c) By up to 1 mm to the side.

</details>

**7.** Aircraft instruments use a standard atmosphere. In it, the temperature in degrees Celsius at the height h kilometres is

$$T(h) = \begin{cases} 15 - 6.5\,h & \text{for } h \text{ below } 11 \\ -56.5 & \text{for } h \text{ from 11 to 20} \\ -56.5 + (h - 20) & \text{for } h \text{ above 20, up to 32} \end{cases}$$

- (a) Find the one-sided limits at 11 and at 20. Does T jump?
- (b) A programmer types −65.5 for the middle piece. Find the one-sided limits again. What would a pilot see while climbing through 11 km?
- (c) Describe a test that finds such a slip in any rule that is written in pieces, without a person looking at it.
- (d) In the correct rule, something does change suddenly at 11 km. What?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At 11 the left piece gives $$15 - 6.5 \cdot 11 = 15 - 71.5 = -56.5$$, and the right piece is −56.5. At 20 the left piece is −56.5, and the right piece gives $$-56.5 + 0 = -56.5$$. At both joints the one-sided limits agree. T does not jump.

(b) At 11: −56.5 from the left and −65.5 from the right. At 20: −65.5 from the left and −56.5 from the right. The pilot would see the temperature drop by 9 degrees in an instant at 11 km, and rise by 9 degrees in an instant at 20 km.

(c) For each joint a, work out the rule at $$a - 0.001$$ and at $$a + 0.001$$ and compare. In the correct rule the readings at 10.999 km and 11.001 km are −56.4935 and −56.5, which differ by 0.0065. With the slip they are −56.4935 and −65.5. A difference that does not shrink when 0.001 is made smaller is a jump.

(d) The rate of change. Below 11 km the temperature falls by 6.5 degrees per kilometre, and above it does not fall at all. The graph has no jump, but it has a corner. A function can be free of jumps while its rate of change jumps. Stage 9 looks at corners closely.

**Check.** One reading inside the first piece: at 10.9 km the rule gives $$15 - 70.85 = -55.85$$ degrees, a little above −56.5, as it must be just below the joint.

**Answer:** (a) −56.5 from both sides at both joints, no jump. (b) −56.5 and −65.5 at 11, −65.5 and −56.5 at 20: two jumps of 9 degrees. (c) Compare the rule just left and just right of every joint. (d) The rate of change, from −6.5 degrees per kilometre to 0.

</details>

**8.** Find the mistake. A program needs a function that is 0 at x = 0 and practically 1 everywhere else, without a jump. The programmer writes

$$s(x) = \frac{x^2}{x^2 + 10^{-8}}$$

A colleague tests it with x = 0.1, 0.01 and 0.001, gets 0.999999, then 0.9999, then 0.990099, and writes in the review: "The limit of s at 0 is 1, and s(0) = 0. So s does jump at 0, like the dealer's fee."

<details class="check" markdown="1">
<summary>Solution</summary>

Look at the steps and not only at the values. The distances from 1 are 0.000001, then 0.0001, then 0.009901. They grow, a hundred times with each row. Values that settle on 1 do the opposite. The table stops before the interesting part, as the first table of Example 3 did.

Go on:

| x | 0.001 | 0.0001 | 0.00001 | 0.000001 |
| --- | --- | --- | --- | --- |
| s(x) | 0.990099 | 0.5 | 0.009901 | 0.0001 |

The values fall to 0. The reason is in the formula: for x far below 0.0001, $$x^2$$ is far below $$10^{-8}$$, so the bottom is nearly $$10^{-8}$$ and $$s(x) \approx 10^8\,x^2$$, which goes to 0. The limit at 0 is 0, the same as the value. There is no jump.

{% include figure.html name="lim-switch" caption="The same function in two windows. The second one is 200 times narrower." %}

The colleague could have known where to look. The formula contains a scale: $$10^{-8}$$ is the square of 0.0001. Everything happens around x = 0.0001, and a table must go well below the smallest scale in the formula.

**Check.** At x = 0.0001 the top is $$10^{-8}$$ and the bottom is $$2 \cdot 10^{-8}$$: exactly one half, as the table says.

**Answer:** The limit at 0 is 0, not 1. The three tested inputs were all far above 0.0001, where the function does its turn, and the growing steps should have been a warning.

</details>

**9.** Statisticians reshape positive data with a dial λ. A value x becomes

$$B(\lambda) = \frac{x^{\lambda} - 1}{\lambda}$$

For λ = 1 this is x − 1, and for λ = 0.5 it is $$2\left(\sqrt{x} - 1\right)$$. For λ = 0 the formula has no value.

- (a) Take x = 5. Work out B for λ = 1, 0.5, 0.1, 0.01 and 0.001, and for λ = −0.1, −0.01 and −0.001.
- (b) Between which two numbers does the limit for λ going to 0 lie? Which well-known function of 5 is that?
- (c) Test your guess with x = 0.2, using λ = 0.001 and λ = −0.001.
- (d) Problem 2 (b) is a case of this. Which one? Why should the guess be true? Use $$e^u \approx 1 + u$$ for small u (lesson 4.2).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For example $$\tfrac{5^{0.1} - 1}{0.1} = \tfrac{1.17462 - 1}{0.1} = 1.7462$$.

| λ | 1 | 0.5 | 0.1 | 0.01 | 0.001 | −0.001 | −0.01 | −0.1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B | 4 | 2.4721 | 1.7462 | 1.6225 | 1.6107 | 1.6081 | 1.5966 | 1.4866 |

(b) Between 1.6081 and 1.6107. Half-way lies 1.6094, and $$\ln 5 = 1.6094$$.

(c) For x = 0.2 the two values are −1.6081 and −1.6107, and $$\ln 0.2 = -\ln 5 = -1.6094$$ lies between them. The guess holds.

(d) Problem 2 (b) is the case x = 2 with h in place of λ, and $$\ln 2 = 0.693$$. The reason: $$x^{\lambda} = e^{\lambda \ln x}$$ (lesson 4.4). For a small λ the exponent $$u = \lambda \ln x$$ is small, so $$x^{\lambda} \approx 1 + \lambda \ln x$$. Take away 1, divide by λ, and $$\ln x$$ is left.

**Check.** The rule of thumb also explains the table of (a). The values for λ and for −λ lie at nearly equal distances on the two sides of 1.6094: 1.6107 and 1.6081, 1.6225 and 1.5966.

**Answer:** (a) 4, 2.4721, 1.7462, 1.6225, 1.6107 and 1.4866, 1.5966, 1.6081. (b) Between 1.6081 and 1.6107, which is ln 5. (c) −1.6081 and −1.6107 enclose ln 0.2 = −1.6094. (d) The case x = 2. The limit is ln x.

So the logarithm fills the hole at λ = 0. Statisticians define the reshaping at λ = 0 as ln x for this reason, and the whole family then changes without a jump as the dial is turned. It is called the Box-Cox transformation.

</details>

**10.** Three notebooks give three formulas for the speed of a small body that has been falling for t seconds through air. The air resists in proportion to the speed, with a strength k per second, and g = 9.81 m/s².

$$\begin{aligned} &\text{A:}\;\; \frac{g}{k}\left(1 - e^{-kt}\right) \\[4pt] &\text{B:}\;\; \frac{g}{k}\left(1 - e^{-t/k}\right) \\[4pt] &\text{C:}\;\; g\left(1 - e^{-kt}\right) \end{aligned}$$

Without air the speed after t seconds is gt. So a correct formula must come close to gt when k goes to 0.

- (a) Test all three at t = 3 s with k = 1, 0.1, 0.01 and 0.001.
- (b) Which formulas are certainly wrong? Is the remaining one certainly right?
- (c) Check the units of all three (lesson 1.10).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The target is $$9.81 \cdot 3 = 29.43$$ m/s.

| k | 1 | 0.1 | 0.01 | 0.001 |
| --- | --- | --- | --- | --- |
| A | 9.322 | 25.426 | 28.993 | 29.386 |
| B | 9.322 | 98.1 | 981 | 9,810 |
| C | 9.322 | 2.543 | 0.290 | 0.029 |

A closes in on 29.43. B grows without bound. C goes to 0.

(b) B and C are certainly wrong. A has passed one test, and that does not make it right. The formula A with "+ k" added at the end would pass the same test and is wrong for every k except 0. A check of a limiting case can convict a formula. It cannot acquit one.

(c) The exponent must be a pure number. With k in "per second", kt is one, and $$\tfrac{t}{k}$$ has the unit s², so B fails. In front, $$\tfrac{g}{k}$$ has the unit m/s² times s, which is m/s, a speed. C has g alone in front and gives m/s², so C fails too. A passes.

**Check.** Why A has the limit gt: for small kt, $$e^{-kt} \approx 1 - kt$$ (lesson 4.2), so $$\tfrac{g}{k}(1 - e^{-kt}) \approx \tfrac{g}{k} \cdot kt = gt$$. And all three formulas agree at k = 1, which is why one test value would have told nothing.

**Answer:** (a) A: 9.322, 25.426, 28.993, 29.386. B: 9.322, 98.1, 981, 9,810. C: 9.322, 2.543, 0.290, 0.029. (b) B and C are wrong. A has passed and is not proved. (c) A has the right units, B and C have not.

Engineers call this "checking the limiting case", and they do it with every new formula: set the new effect to zero and see whether the old, trusted formula comes back.

</details>

### Stretch

**11.** The function $$\sin\tfrac{\pi}{x}$$ of Step 4, for positive x.

- (a) Find all x at which it is 0, all x at which it is 1, and all x at which it is −1.
- (b) Use (a) to show that no number L is its limit at 0 from the right.
- (c) Now multiply by x. Make a table for $$g(x) = x\,\sin\tfrac{\pi}{x}$$ with crooked inputs such as 0.3, 0.07, 0.013 and 0.0029. What do the values do? Give a reason that covers every input and not only those in the table.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The sine is 0 at whole multiples of π. So $$\tfrac{\pi}{x} = m\pi$$, which gives $$x = \tfrac1m$$ for m = 1, 2, 3 and so on. The sine is 1 at $$\tfrac{\pi}{2}$$ plus whole turns: $$\tfrac{\pi}{x} = \tfrac{\pi}{2} + 2\pi k$$, so $$x = \tfrac{2}{4k + 1}$$, which is 2, then $$\tfrac25$$, $$\tfrac29$$, $$\tfrac2{13}$$ and so on. It is −1 at $$x = \tfrac{2}{4k + 3}$$, which is $$\tfrac23$$, $$\tfrac27$$, $$\tfrac2{11}$$ and so on.

{% include figure.html name="lim-wiggle" caption="The function between 0 and 1. Near 0 the swings are too close together to draw." %}

(b) All three lists reach as near to 0 as you like. Suppose that L were the limit. Then for all x near enough to 0 the values would lie within 0.5 of L. Among those x there is one with the value 1 and one with the value −1. So L would be within 0.5 of 1, which means at least 0.5, and within 0.5 of −1, which means at most −0.5. No number is both.

(c) The values are −0.2598, then 0.0547, then 0.0031, then 0.0015. They change their sign without a rule, and they shrink. The reason: a sine lies between −1 and 1, so g(x) lies between −x and x for every positive x. Both walls go to 0, and g is shut in between them. The limit from the right is 0.

**Check.** Three members of the lists: $$x = \tfrac25$$ gives $$\sin\tfrac{5\pi}{2} = 1$$, $$x = \tfrac27$$ gives $$\sin\tfrac{7\pi}{2} = -1$$, and $$x = \tfrac13$$ gives $$\sin 3\pi = 0$$. And every value of the table in (c) is smaller in size than its input.

**Answer:** (a) 0 at $$\tfrac1m$$, 1 at $$\tfrac{2}{4k+1}$$, −1 at $$\tfrac{2}{4k+3}$$. (b) A limit would have to be at least 0.5 and at most −0.5. (c) The limit is 0, because g(x) lies between −x and x.

Swinging faster and faster does not destroy a limit. Swinging with a height that does not shrink does. Part (c) used the idea of lesson 8.1 again: shut the unknown thing in between two walls that meet. The next lesson makes a rule of it.

</details>

**12.** Two rows can be worth more than ten. If the error of a row is proportional to the step h, then halving the step halves the error. Write a for the value with the step $$\tfrac{h}{2}$$ and b for the value with the step h. Then $$b - L$$ is twice $$a - L$$, and that gives

$$L = 2a - b$$

- (a) The average speeds of the braking car in lesson 8.1 were 17.7 m/s for h = 0.1 and 17.85 m/s for h = 0.05. Apply the formula. Why is the result exact?
- (b) The loan of this lesson: the payment is 262.4417 at 0.2% and 256.1730 at 0.1%. Apply the formula. How much closer to 250 is the result than the better of the two rows?
- (c) For $$\tfrac{\sin x}{x}$$ the rows are 0.993347 at x = 0.2 and 0.998334 at x = 0.1. Apply the formula. The limit is 1. What went wrong?
- (d) A third row helps: the value at x = 0.4 is 0.973546. Look at the two steps between the three rows. By what factor does the error fall when x is halved? Build the right formula for this case and apply it.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$2 \cdot 17.85 - 17.7 = 18$$. It is exact because the average speed was $$18 - 3h$$: the error is exactly 3h, in proportion to the step.

(b) $$2 \cdot 256.1730 - 262.4417 = 249.9043$$. This is 0.0957 away from 250. The better row was 6.1730 away. The result is about 64 times closer. It is not exact, because the error of the loan is only nearly in proportion to the rate.

(c) $$2 \cdot 0.998334 - 0.993347 = 1.003321$$. That is 0.0033 away from 1, and the plain row 0.998334 was only 0.0017 away. The formula has made things worse. Its condition does not hold here: the errors of the two rows are 0.006653 and 0.001666, and their ratio is 4, not 2.

(d) The steps are $$0.993347 - 0.973546 = 0.019801$$ and $$0.998334 - 0.993347 = 0.004987$$. Their ratio is 3.97. So halving x divides the error by 4, which means that the error goes with x². Then $$b - L$$ is 4 times $$a - L$$, and

$$L = \frac{4a - b}{3} = \frac{3.993336 - 0.993347}{3} = 0.999996$$

Two rows with errors of 0.007 and 0.002 have given the limit to within 0.000004.

**Check.** In (d) the ratio of the steps was found without knowing the limit. That matters, because in real work the limit is the unknown. For the loan the same test, with the payment 275.2657 at 0.4%, gives the steps 12.8240 and 6.2687. Their ratio is 2.05, which fits the formula of (b).

**Answer:** (a) 18 m/s, exact. (b) 249.9043, about 64 times closer than 256.1730. (c) 1.003321, which is worse than the row itself, because the error falls by 4 and not by 2 when x is halved. (d) The error goes with x², and $$\tfrac{4a - b}{3} = 0.999996$$.

The method is called Richardson extrapolation. It rests on habit 3 of Step 5: the way in which a table closes in is information, and here it is turned into digits.

</details>

**13.** Two things that no table can settle.

- (a) Show that a function cannot have two different limits at the same place. Suppose that L and M are both limits of f at a, and that they differ by $$d = \lvert L - M \rvert$$. Use the triangle inequality of lesson 5.10.
- (b) Let D(x) be 1 if x is a fraction of two whole numbers, and 0 if it is not. Lesson 2.7 proved that $$\sqrt2$$ is not such a fraction. Show that D has no limit at 0.
- (c) What does every table show that a calculator or a computer can make for D near 0?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The values come as close to L as you like. So for all x near enough to a, other than a, f(x) is nearer to L than $$\tfrac{d}{2}$$. The same holds for M, perhaps with a smaller "near enough". Take an x that is near enough for both. Then, by the triangle inequality,

$$\lvert L - M \rvert \le \lvert L - f(x) \rvert + \lvert f(x) - M \rvert < \frac{d}{2} + \frac{d}{2} = d$$

This says that d is smaller than d, which is impossible. So L and M cannot differ.

(b) The numbers $$\tfrac1n$$ are fractions, they come as near to 0 as you like, and D is 1 at each of them. The numbers $$\tfrac{\sqrt2}{n}$$ also come as near to 0 as you like. None of them is a fraction: if $$\tfrac{\sqrt2}{n}$$ were the fraction $$\tfrac{p}{q}$$, then $$\sqrt2$$ would be the fraction $$\tfrac{np}{q}$$. So D is 0 at each of them. A limit would have to be within 0.5 of 1 and within 0.5 of 0, and no number is both. This is the argument of Problem 11 (b).

(c) Every input that a machine can hold has finitely many digits, and such a number is a fraction: 0.013 is $$\tfrac{13}{1000}$$. So every row of every table reads 1, and the table "shows" the limit 1. The zeros are at places that no table can visit.

**Check.** In (a), try the proof on the horn between the rails, with L = 755.0 and M = 652.4. It does not prove that the two are equal, because there no x is near enough for both: the left side is close to L and the right side to M. The proof needs both statements to hold for the same x, and that is what "limit" demands and "one-sided limit" does not.

**Answer:** (a) Two limits L and M would give $$\lvert L - M \rvert < \lvert L - M \rvert$$. (b) D is 1 at $$\tfrac1n$$ and 0 at $$\tfrac{\sqrt2}{n}$$, as near to 0 as you like. (c) The value 1 in every row.

So the words "the limit", with "the", are justified: when there is one, there is only one. And part (c) sets the boundary of this lesson. A table is evidence as long as its inputs behave like their neighbours. Whether they do is a question for an argument, and the rest of this stage builds the tools for such arguments.

</details>

## In a paper

Jonathan T. Barron, *A General and Adaptive Robust Loss Function*, Conference on Computer Vision and Pattern Recognition, 2019.

A program that fits a model to data needs a way to count its errors. The classic choice is the squared error: an error x costs $$\tfrac12 x^2$$. It punishes a large error very hard, and so one wrong measurement can pull the whole fit towards itself. For that reason people have invented other losses, which grow more slowly for large errors. Each has a name, and for decades a programmer picked one of them from a list. Barron's paper puts the whole list into one formula with a dial α. It is formula (1) of the paper:

$$f(x, \alpha, c) = \frac{\lvert \alpha - 2 \rvert}{\alpha}\left(\left(\frac{(x/c)^2}{\lvert \alpha - 2 \rvert} + 1\right)^{\alpha/2} - 1\right)$$

The number c is a scale: errors far below c count as small. Now read what the paper says about the two best-known members of the family. The first is the squared error:

> Though our loss is undefined when α = 2, it approaches L2 loss (squared error) in the limit

The second is a loss that is named after Cauchy:

> Though f (x, 0, c) is undefined, we can take the limit of f (x, α, c) as α approaches zero

So the two most famous losses sit exactly at the two places where the formula has no value. At α = 0 it divides by 0. At α = 2 it divides by 0 inside the bracket and multiplies by 0 in front. The paper gives the two limits as $$\tfrac12 (x/c)^2$$ and $$\ln\!\left(\tfrac12 (x/c)^2 + 1\right)$$, without a table.

**Do it by hand.** Take an error twice as large as the scale, x = 2c. Then $$(x/c)^2 = 4$$, and the two limits should be $$\tfrac12 \cdot 4 = 2$$ and $$\ln 3 = 1.0986$$.

First two places where the formula does have a value. For α = 1 it gives $$\tfrac11\left(5^{1/2} - 1\right) = 1.2361$$. For α = −2 it gives $$\tfrac{4}{-2}\left(2^{-1} - 1\right) = 1$$.

Now the neighbours of 2. One cell by hand, for α = 1.9: the bracket holds $$\tfrac{4}{0.1} + 1 = 41$$, and $$41^{0.95} = 34.052$$. So the loss is $$\tfrac{0.1}{1.9} \cdot 33.052 = 1.7396$$.

| α | 1.9 | 1.99 | 1.999 | 2.001 | 2.01 | 2.1 |
| --- | --- | --- | --- | --- | --- | --- |
| loss | 1.7396 | 1.9506 | 1.9927 | 2.0073 | 2.0507 | 2.3031 |

And the neighbours of 0:

| α | −0.1 | −0.01 | −0.001 | 0.001 | 0.01 | 0.1 |
| --- | --- | --- | --- | --- | --- | --- |
| loss | 1.0903 | 1.0978 | 1.0985 | 1.0987 | 1.0995 | 1.1075 |

Both tables close in from both sides, the first on 2 and the second on a number between 1.0985 and 1.0987. The paper's limits pass the test. Near 2 the distances on the left are 0.2604, then 0.0494, then 0.0073. They shrink by less than ten times a row, as $$x^x$$ did in Problem 2, so do not expect many digits from this table.

{% include figure.html name="lim-loss" caption="The loss for an error of twice the scale, against the dial. The curve passes through both holes without a jump, and through the upper one very steeply." %}

The limit at 0 is one that you know. Near α = 0 the number $$\lvert \alpha - 2 \rvert$$ is close to 2, so the bracket holds a number close to 3, and the formula is close to $$\tfrac{2}{\alpha}\left(3^{\alpha/2} - 1\right)$$. With $$\lambda = \tfrac{\alpha}{2}$$ this is $$\tfrac{3^{\lambda} - 1}{\lambda}$$, the reshaping of Problem 9 for the value 3. Its limit is ln 3.

**Read the claims closely.** The paper builds its final loss like this:

> which is simply f (·) with special cases for its removable singularities at α = 0 and α = 2 and its limit at α = −∞.

A "removable singularity" is the paper's name for what this lesson called a hole that the limit fills: a place without a value, with a limit. The special cases are the dealer's special rule for the rate 0. Then the paper makes a claim about the result:

> The loss is smooth (i.e., in C∞) with respect to x, α, and c > 0, and is therefore well-suited to gradient-based optimization over its input and its parameters.

"In C∞" means that there is a rate of change at every place, that this rate has a rate of change again, and so on without end. The paper needs the claim. In its experiments a program turns the dial by itself, a little at a time. In one of them the dial is moved from 2 down to 0, and in another it may go anywhere between 0 and 3. To decide which way to turn, such a program uses the rate of change of the loss with respect to α. So "smooth with respect to α" promises at least two things that you can test: the loss does not jump when the dial passes 0 or 2, and it has a rate of change there.

The first promise is what your two tables tested, and it holds. Test the second one with the tool of lesson 8.1: the average rate of change between the place and a neighbour at the distance h. At α = 0 the value is ln 3 = 1.0986123, and with seven decimal places of the loss you get:

| h | 0.1 | 0.01 | 0.001 |
| --- | --- | --- | --- |
| average rate from 0 to h | 0.0891 | 0.0861 | 0.0858 |
| average rate from −h to 0 | 0.0827 | 0.0854 | 0.0857 |

The average rates settle on about 0.0858 from both sides. At α = 0 the loss has a rate of change. Now the same at α = 2, where the value is 2. The first three columns come from your table, for example $$\tfrac{2 - 1.7396}{0.1} = 2.60$$. The last two need more digits: the loss is 1.99904054 at α = 1.9999 and 1.99988101 at α = 1.99999, and on the other side it is 2.00095993 and 2.00011900.

| h | 0.1 | 0.01 | 0.001 | 0.0001 | 0.00001 |
| --- | --- | --- | --- | --- | --- |
| average rate from 2 − h to 2 | 2.60 | 4.94 | 7.28 | 9.59 | 11.90 |
| average rate from 2 to 2 + h | 3.03 | 5.07 | 7.31 | 9.60 | 11.90 |

These do not settle. Every row is about 2.3 larger than the one before, and it goes on like that for as long as you care to go. (The number 2.3 is ln 10. The rates grow like the logarithm of $$\tfrac1h$$, slowly and without end.) Lesson 8.1 defined the rate of change at a place as the limit of the average rates. Here that limit does not exist, and the way in which it fails is the "no bound" of Step 4. You saw the first sign of it above: distances that shrink by less than ten times a row.

So at α = 2 the loss has no jump, and it has no rate of change with respect to α either. In the figure the curve goes through the upper hole in one piece, and it stands upright as it does so. The same happens for every error x other than 0. For this one place the sentence about smoothness claims more than formula (1) gives. At α = 0 both tests were passed. What was not tested here: the smoothness in x and in c, and the rates of the rates.

Does it hurt the programs that use the loss? Hardly, and the reason is in the appendix, which admits another difficulty:

> f (·) is numerically unstable near these singularities, due to divisions by small values.

That is habit 4 of Step 5. The paper's cure is to change the formula a little. It replaces $$\lvert \alpha - 2 \rvert$$ by $$b = \lvert \alpha - 2 \rvert + \epsilon$$, and it replaces α by d, where d is $$\alpha + \epsilon$$ if α is at least 0 and $$\alpha - \epsilon$$ if α is negative. For ε it suggests "some small value, such as 10⁻⁵".

Look at the cure with the eyes of this lesson. Near α = 2 the number b never falls below ε. That keeps the rate of change within bounds: for x = 2c the average rates of the guarded formula stay below 13. Near α = 0 the limit of d from the left is −ε, and its limit from the right is ε. So d jumps over 0, and nothing is ever divided by a number smaller in size than ε. But a jump in d makes a jump in the loss. For x = 2c the guarded formula gives 1.0986175 at α = 0 and 1.0986114 just to the left of it, where the true limit is 1.0986123. The cure has traded a hole for a jump of 0.000006. For training a network that is nothing, and the paper is open about the price: it warns that "even very small values of ε can cause significant inaccuracy" in a quantity that it computes from the loss near α = 0.

So there are two functions. The formula in the paper has no jump, and at α = 2 it has no rate of change. The program that people run has a tiny jump at α = 0, and a steep but bounded rate at α = 2. What to take from it: when a paper says "undefined at this value, but in the limit", make the two-sided table before you believe it. When it says "smooth", make the table of the average rates as well. And then look at what the code does at that value, because the code and the formula are often two different functions there.

## In code

Optional. Nothing later depends on it.

The function `show` prints the values of a function on both sides of a place, for steps that shrink. Its steps are crooked on purpose.

```python
import math


def two_sided(f, a, steps):
    """Rows (step, f(a - step), f(a + step)) for steps that shrink."""
    return [(h, f(a - h), f(a + h)) for h in steps]


def show(name, f, a, steps=(0.13, 0.013, 0.0013, 0.00013)):
    print(name)
    print("     step         left        right")
    for h, left, right in two_sided(f, a, steps):
        print(f"{h:9} {left:12.5f} {right:12.5f}")


def loan(r, debt=12000, months=48):
    grown = (1 + r) ** months
    return r * debt * grown / (grown - 1)


def horn(t, d=0.0):
    """Pitch for a microphone d metres beside the track."""
    s = 25 * t
    return 700 * 343 / (343 + 25 * s / math.hypot(d, s))


def wiggle(x):
    return math.sin(math.pi / x)


if __name__ == "__main__":
    show("payment near the rate 0", loan, 0, (0.01, 0.0013, 0.0001, 0.000013))
    show("horn between the rails near t = 0", horn, 0)
    show("horn 1 m beside the track near t = 0", lambda t: horn(t, 1.0), 0)
    show("sin(pi / x) near x = 0", wiggle, 0)
```

```text
payment near the rate 0
     step         left        right
     0.01    193.55346    316.00603
   0.0013    242.11863    258.04353
   0.0001    249.38798    250.61298
  1.3e-05    249.92038    250.07963
horn between the rails near t = 0
     step         left        right
     0.13    755.03145    652.44565
    0.013    755.03145    652.44565
   0.0013    755.03145    652.44565
  0.00013    755.03145    652.44565
horn 1 m beside the track near t = 0
     step         left        right
     0.13    752.41568    654.41160
    0.013    716.13315    684.57774
   0.0013    701.66122    698.34663
  0.00013    700.16585    699.83422
sin(pi / x) near x = 0
     step         left        right
     0.13      0.82298     -0.82298
    0.013     -0.23932      0.23932
   0.0013      0.66312     -0.66312
  0.00013     -0.82298      0.82298
```

Read the four tables as in Step 4. The payments close in on 250 from both sides. The horn between the rails has two numbers. One metre beside the track both columns close in on 700, though the first row alone would never tell you. The last table has no rest.

**Your turn.** The paper calls its formula "numerically unstable" near α = 0. Write formula (1) as a function for x = 2c, and print it for α = 10⁻², 10⁻⁴ and so on down to 10⁻¹⁶. Write the guarded version next to it, with ε = 10⁻⁵. Which column do you trust where? What does the guarded version give at 0 and just to the left of 0?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def loss(alpha, z=4.0):
    """Formula (1) of the paper, with z for the square of x / c."""
    b = abs(alpha - 2)
    return b / alpha * ((z / b + 1) ** (alpha / 2) - 1)


def guarded(alpha, z=4.0, eps=1e-5):
    """The version of the paper's Appendix B."""
    b = abs(alpha - 2) + eps
    d = alpha + eps if alpha >= 0 else alpha - eps
    return b / d * ((z / b + 1) ** (d / 2) - 1)


print("  alpha      formula      guarded")
for power in range(2, 17, 2):
    alpha = 10.0**-power
    print(f"{alpha:.0e} {loss(alpha):12.7f} {guarded(alpha):12.7f}")
print(f"ln 3 = {math.log(3):.7f}")
print(f"guarded just left of 0: {guarded(-1e-12):.7f}")
print(f"guarded at 0:           {guarded(0.0):.7f}")
```

```text
  alpha      formula      guarded
1e-02    1.0994731    1.0994783
1e-04    1.0986209    1.0986260
1e-06    1.0986124    1.0986176
1e-08    1.0986123    1.0986175
1e-10    1.0986101    1.0986175
1e-12    1.0986767    1.0986175
1e-14    1.1102230    1.0986175
1e-16    0.0000000    1.0986175
ln 3 = 1.0986123
guarded just left of 0: 1.0986114
guarded at 0:           1.0986175
```

The plain formula comes within 0.0000001 of ln 3 at α = 10⁻⁸. Then it wanders: the sixth decimal place is wrong at 10⁻¹⁰, the fifth at 10⁻¹², the first at 10⁻¹⁴, and at 10⁻¹⁶ the bracket is rounded to 0. The guarded column is steady all the way. But it settles on 1.0986175 and not on ln 3, and just left of 0 it gives 1.0986114. So the best value in the whole table is the plain formula at 10⁻⁸, a step that is neither large nor very small. That was the lesson of the crash sled in lesson 8.1, and it holds for most limits that a computer takes.

</details>
