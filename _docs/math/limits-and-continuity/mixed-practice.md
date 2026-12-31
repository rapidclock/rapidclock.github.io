---
title: "Stage 8 Mixed Practice"
description: "Twenty-four problems from the whole stage on limits and continuity, in no order and without labels, each with a complete solution. You practise seeing what a question holds: a rate at one moment, a total between two bounds, a formula that breaks at one place, a small chance tried many times, a stopping rule that proves nothing, or a best value that may not exist."
kind: practice
level: Intermediate
time: 3 h
math: true
prereqs:
  - /math/limits-and-continuity/what-the-real-numbers-guarantee/
next:
  - /math/limits-and-continuity/paper-lab/
---

In the lessons of this stage the title told you which tool to take. Outside, nobody says "here is a limit". You get a table that rocks, a puck in a game that will not lie still, a log of speeds, three satellite images of one burn scar, or a colleague's page of calculations with a tick at the end of every line. Seeing the limit in it is a skill of its own, and it is trained only by problems that do not announce their kind.

This page has twenty-four problems from all nine lessons, in no order. Some also need the logarithms of Stage 4, the sums and inequalities of Stage 5 and the trigonometry of Stage 6.

## How to work

The four moves stay the same, in writing:

1. **Asked.** What exactly is wanted: a number, a bound, a yes or no, a count, a proof, a mistake to be found, or the judgement that the data cannot settle it?
2. **Plan.** What kind of question is it? A **rate at one moment** or a **total** from a rate. A **limit** to compute, at a place or far out. A **comparison of sizes** in the long run. A **break**, or a promise that a value is passed. A **tolerance** handed backwards from the result to the input. A question of **existence**: is there a limit, a solution, a best value at all?
3. **Work.** One line per step. Whenever you use a rule, name the condition that lets you use it.
4. **Close.** Test the answer in a second way. For a limit, put in a number near the place, and not too near. For a bound, try the worst case. For "there is one", ask what would change if an end, a ceiling or the continuity were missing.

Every solution opens with a line called **Recognise it**. It says what in the wording gives the kind of problem away. Read it even where you were right.

The problems are not tidy. Some answers are "there is none" or "the data cannot decide". Several ask you to find somebody else's mistake, and in two of them the mistaken reasoning arrives at the right number.

Do them in two sittings of twelve.

## Problems 1 to 12

**1.** A river dike is built for the "hundred-year flood". That is a flood so high that in any one year it comes with the probability $$\tfrac{1}{100}$$, whatever happened in the years before. A town councillor says: "Then we are safe for a hundred years."

- (a) What is the chance that such a flood comes at least once in the next 100 years?
- (b) Planners also speak of the 10-year flood and the 1,000-year flood. What is the chance of at least one n-year flood within n years, for n = 10 and for n = 1,000? What do these chances settle on as n grows?
- (c) After how many years is the chance of at least one hundred-year flood above one half?
- (d) A newspaper writes: "Two hundred-year floods in ten years at our gauge. The statistics must be wrong." What is the chance of two or more in ten years at one gauge? The country has 5,000 gauges. What do you expect?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A small chance, tried many times, and the number of tries is tied to the chance: $$\tfrac1n$$ and n tries. That is the shape $$\left(1 - \tfrac1n\right)^n$$ of lesson 8.5.

(a) A year without the flood has the chance 0.99. The years do not influence each other, so the chances multiply, as for the bits of the Bloom filter in lesson 8.5. A hundred years without the flood have the chance $$0.99^{100} = 0.366$$. At least one flood has the chance 1 − 0.366 = 0.634. The councillor's "safe" is a chance of 63% that the water rises to the height for which the dike was built, or above it.

(b) For n = 10: $$1 - 0.9^{10} = 1 - 0.349 = 0.651$$. For n = 1,000: $$1 - 0.999^{1000} = 1 - 0.368 = 0.632$$. The rule of lesson 8.5 for the shape "nearly 1 to a large power" is: base minus 1, times the exponent. Here that is $$-\tfrac1n \cdot n = -1$$, so

$$\left(1 - \frac1n\right)^n \longrightarrow e^{-1} = 0.368$$

and the chance of at least one settles on $$1 - \tfrac1e = 0.632$$. An event that is expected once in n tries is missed completely in more than a third of all runs of n tries, for every n from 6 on, however large.

(c) The chance of no flood in k years is $$0.99^k$$. It is below one half when $$k > \tfrac{\ln 0.5}{\ln 0.99} = \tfrac{-0.6931}{-0.01005} = 69.0$$. So after 69 years.

(d) No flood in ten years: $$0.99^{10} = 0.90438$$. Exactly one: the flood year can be any of the ten, so $$10 \cdot 0.01 \cdot 0.99^{9} = 0.09135$$. Two or more:

$$1 - 0.90438 - 0.09135 = 0.00427$$

For one gauge that is rare, 1 in 234. Among 5,000 gauges it is expected about $$5{,}000 \cdot 0.00427 = 21$$ times in every decade. (Gauges on one river rise together, so they are not 5,000 independent tries. The count is rough.) The report is no evidence against the statistics. It would be evidence if the same gauge had been named in advance.

**Check.** For (c): $$0.99^{68} = 0.5049$$ and $$0.99^{69} = 0.4998$$. ✓

**Answer:** (a) 0.634. (b) 0.651 and 0.632, settling on $$1 - \tfrac1e = 0.632$$. (c) After 69 years. (d) 0.0043 at one gauge, and about 21 gauges among 5,000.

</details>

**2.** Water leaves a hole near the bottom of a rain barrel with the speed $$v = \sqrt{2 g h}$$, where h is the height of the water above the hole and g = 9.81 m/s². With h in metres that is $$v = 4.429\,\sqrt{h}$$ metres a second.

- (a) The level falls from 0.65 m to 0.64 m. By how much does the speed change, and what is the average rate of change, in m/s per metre of level?
- (b) Find the rate of change of the speed at the level 0.64 m exactly.
- (c) What happens to this rate as the barrel runs empty? Compare the last centimetre with the centimetre from 0.80 m to 0.79 m.
- (d) A classmate says: "At h = 0 the formula for the rate divides by zero. So the speed has no value there." Sort this out.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "The rate at a level exactly" is the first question of lesson 8.1: a limit of average rates. The root calls for its partner (lesson 8.3). "As the barrel runs empty" is a limit from one side, and it will not be a number (lesson 8.4).

(a) $$v(0.65) = 4.429 \cdot 0.80623 = 3.5708$$ and $$v(0.64) = 4.429 \cdot 0.8 = 3.5432$$. The speed falls by 0.0276 m/s over 0.01 m. The average rate is 2.76 m/s per metre.

(b) The average rate between the levels 0.64 and 0.64 + s, with the partner of the root:

$$\begin{aligned} &\frac{4.429\left(\sqrt{0.64 + s} - 0.8\right)}{s} \\[4pt] &\quad = \frac{4.429\,s}{s\left(\sqrt{0.64 + s} + 0.8\right)} \\[4pt] &\quad = \frac{4.429}{\sqrt{0.64 + s} + 0.8} \end{aligned}$$

For every s other than 0 the s cancels. As s goes to 0 the bottom goes to 1.6, because the root is continuous. The rate is $$\tfrac{4.429}{1.6} = 2.768$$ m/s per metre.

(c) The same steps at any level h give the rate $$\tfrac{4.429}{2\sqrt{h}}$$. As h goes to 0 from above, the bottom goes to 0 and stays positive, so the rate grows beyond every bound. At h = 0.01 it is already 22.1.

In the last centimetre the speed falls from $$4.429 \cdot 0.1 = 0.443$$ to 0. From 0.80 to 0.79 it falls from $$4.429 \cdot 0.89443 = 3.9614$$ to $$4.429 \cdot 0.88882 = 3.9366$$, which is 0.0248. The last centimetre takes 18 times as much speed away. That is counted per centimetre of level and not per minute. Near the end the level itself falls more and more slowly, in proportion to the speed of the jet, so to $$\sqrt{h}$$. The rate per metre of level grows like $$\tfrac{1}{\sqrt{h}}$$. The two cancel, and in a barrel with straight walls the jet loses the same amount of speed in every minute.

(d) Two different things are mixed up. The speed at h = 0 is $$4.429 \cdot \sqrt0 = 0$$. It has a value, and the speed is continuous there from the right. What has no value at h = 0 is the rate. The average rates from 0 are $$\tfrac{4.429\sqrt{s}}{s} = \tfrac{4.429}{\sqrt{s}}$$, and they grow without bound. In the graph of v against h the curve leaves the origin straight upwards. A function can have a value at a place, and be continuous there, and still have no rate of change there.

**Check.** The answer of (a) must be a little below that of (b), because the curve gets steeper as h falls and (a) averages over higher levels: 2.76 against 2.768. ✓

**Answer:** (a) By 0.0276 m/s, an average rate of 2.76 m/s per metre. (b) 2.768 m/s per metre. (c) The rate grows without bound, and the last centimetre takes 0.443 m/s against 0.0248. (d) The speed at h = 0 is 0. It is the rate that has no value there.

</details>

**3.** A team keeps a page of notes on the running times of its programs. Six entries are below. Mark each claim as right, wrong, or half right, and give a reason that a colleague could check.

- (1) "The parser takes $$3n^2 + 500n$$ steps. That is $$O(n^2)$$."
- (2) "It is not $$O(n^3)$$, because the exponent is 2."
- (3) "$$2^{n+1} = O(2^n)$$, and in the same way $$2^{2n} = O(2^n)$$."
- (4) "$$\log_2 n$$ and ln n are different orders. Always say which logarithm you mean."
- (5) "$$n \log_2 n = O(n^{1.1})$$. So of two methods with these step counts, the one with $$n^{1.1}$$ is the slower."
- (6) "$$(n + 1)! = O(n!)$$, since n + 1 and n are nearly the same for large n."

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Claims with O are claims that a quotient stays below a ceiling from some index on (lesson 8.6). Each is settled by a witness, a constant C and an index N, or by a quotient that grows without bound.

(1) Right. For n from 500 on, $$500n \le n^2$$, so $$3n^2 + 500n \le 4n^2$$. The witnesses are C = 4 and N = 500.

(2) Wrong. O is a ceiling and nothing more: $$3n^2 + 500n \le 4n^2 \le 4n^3$$, so the count is $$O(n^3)$$ too. True statements of the kind that the writer meant are "it is not $$\Theta(n^3)$$" and "it is $$o(n^3)$$".

(3) Half right. $$2^{n+1} = 2 \cdot 2^n$$, so C = 2 works. But $$\tfrac{2^{2n}}{2^n} = 2^n$$ grows without bound, so no C works. A constant factor in front does not change an order. A constant factor in the exponent does.

(4) Wrong. $$\log_2 n = \tfrac{\ln n}{\ln 2} = 1.4427\,\ln n$$. The two differ by a constant factor, so each is Θ of the other, and inside an O the base need not be named. (Inside an exponent it matters again: $$2^{\log_2 n} = n$$ and $$2^{\ln n} = n^{0.693}$$.)

(5) The first sentence is right: every positive power beats the logarithm, so $$\tfrac{\log_2 n}{n^{0.1}}$$ goes to 0. The conclusion is wrong twice. An O says nothing about constants, and the long run begins late here. At n = 1,000,000 the logarithm is 19.9 and $$n^{0.1}$$ is 3.98, so with equal constants the $$n^{1.1}$$ method is 5 times faster. The two factors are equal at $$n = 2^m$$ with $$2^{m/10} = m$$, which is m = 58.8, that is n near $$5 \cdot 10^{17}$$. Below that size the "slower" order wins.

(6) Wrong. $$\tfrac{(n+1)!}{n!} = n + 1$$, which grows without bound. That n + 1 and n are nearly the same means that their quotient goes to 1. The quotient of the factorials does not.

**Check.** For (5): with m = 58.8, $$2^{5.88} = 58.9$$. ✓

**Answer:** (1) right, with C = 4 and N = 500. (2) wrong. (3) the first half right, the second wrong. (4) wrong. (5) the bound is right and the conclusion wrong below about $$5 \cdot 10^{17}$$. (6) wrong.

</details>

**4.** A game engine slides a puck of 0.2 kg over a table. Friction pushes against the motion with 0.6 newtons. So for the velocity v, in m/s, the engine uses the force

$$\begin{aligned} &F(v) = -0.6 \ \text{ for } v > 0, \\[4pt] &F(v) = 0.6 \ \text{ for } v < 0, \\[4pt] &F(0) = 0 \end{aligned}$$

Every 0.01 seconds it replaces v by $$v + \tfrac{F(v)}{0.2} \cdot 0.01$$.

- (a) Give the limits of F at 0 from the right and from the left, the limit, and the value. Which kind of break is it?
- (b) The puck has slowed to 0.02 m/s. Follow the next six updates. What does the player see?
- (c) A programmer replaces the force near 0 by a ramp: $$F(v) = -0.6 \cdot \tfrac{v}{w}$$ for $$-w \le v \le w$$, and as before outside. Is this force continuous? Follow v = 0.02 for the width w = 0.05.
- (d) A colleague makes the ramp narrower, w = 0.01, "to be closer to real friction". What happens now? For which widths does the puck come to rest?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A formula in pieces with different values on the two sides of one place is a jump (lessons 8.2 and 8.7). An update that is repeated is a sequence built by a rule (lesson 8.5).

(a) From the right the limit is −0.6. From the left it is 0.6. The two differ, so F has no limit at 0. The value F(0) = 0 agrees with neither side. It is a jump, and no choice of F(0) can repair a jump.

(b) Each update changes v by $$\tfrac{0.6}{0.2} \cdot 0.01 = 0.03$$, against the sign of v:

$$\begin{aligned} &0.02 \to -0.01 \to 0.02 \to -0.01 \to 0.02 \to \\[4pt] &\quad -0.01 \to 0.02 \end{aligned}$$

The puck never rests. It trembles between two velocities for ever. In two updates it goes 0.2 mm forwards and 0.1 mm back, so the player sees a puck that should lie still and creeps on by 5 mm in every second. The value 0 would be hit only by a velocity that is an exact multiple of 0.03.

(c) At v = w the ramp gives −0.6, which is the value outside. At v = −w it gives 0.6. So the pieces meet, and F is continuous everywhere. Inside the ramp one update is

$$v \;\to\; v - \frac{0.6\,v}{0.2\,w} \cdot 0.01 = v\left(1 - \frac{0.03}{w}\right)$$

For w = 0.05 the factor is 0.4: $$0.02 \to 0.008 \to 0.0032 \to 0.00128$$ and so on. That is a geometric sequence with a factor below 1, and it goes to 0. The puck comes to rest, in the sense of a limit.

(d) For w = 0.01 the velocity 0.02 lies outside the ramp. One update gives −0.01, the edge of the ramp, where the force is 0.6. The next gives 0.02. The trembling is back. Inside the ramp the factor would be 1 − 3 = −2, so a small velocity doubles and flips at each update until it leaves the ramp.

In general the factor is $$r = 1 - \tfrac{0.03}{w}$$, and the sequence goes to 0 exactly when r lies between −1 and 1. Since r is below 1 for every width, the condition is r > −1, that is $$\tfrac{0.03}{w} < 2$$, that is w > 0.015. A faster puck gets into the ramp as well: outside it moves in steps of 0.03, and the ramp is 2w wide, which is more than 0.03 for the same widths. So no step can jump over it. From w = 0.03 on, the factor is not negative and the velocity no longer changes sign on the way.

A continuous force was not enough. The ramp must not be steeper than the time step can follow. A function that is continuous and very steep behaves like a jump for everybody who looks at it in steps.

{% include figure.html name="mix8-puck" caption="The friction force against the velocity: two level pieces with a jump at 0, and the ramp of the width 0.05 that joins them." %}

**Check.** At the border w = 0.015 the factor is −1: a velocity of 0.01 goes to −0.01 and back, flipping without shrinking. ✓

**Answer:** (a) −0.6 from the right, 0.6 from the left, no limit, value 0: a jump. (b) The velocity alternates between −0.01 and 0.02 for ever. (c) Continuous, and with w = 0.05 the velocity is multiplied by 0.4 at each update and goes to 0. (d) With w = 0.01 the trembling returns. The puck comes to rest exactly for w > 0.015.

</details>

**5.** A technician reads the log of a lift. It holds the speed once a second, in metres a second, from the start to the stop of one ride:

$$0,\ 0.8,\ 1.6,\ 2.4,\ 2.5,\ 2.5,\ 2.5,\ 2.02,\ 1.22,\ 0.42,\ 0$$

The floors of the building are 3.2 m apart.

- (a) Between which bounds does the distance of the ride lie? Say what you assume.
- (b) How many floors did the lift travel?
- (c) In the building next door the floors are 2.6 m apart, and the same log would not settle the question. How often must a log record the speed so that the number of floors is always settled?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A total is wanted from a rate that is known only at separate moments. That is the second question of lesson 8.1, with low and high columns.

(a) Assume that within each second the speed stays between the two readings at its ends. Then the distance in that second is at least the smaller reading times 1 s and at most the larger.

Low: $$0 + 0.8 + 1.6 + 2.4 + 2.5 + 2.5 + 2.02 + 1.22 + 0.42 + 0 = 13.46$$ m.

High: $$0.8 + 1.6 + 2.4 + 2.5 + 2.5 + 2.5 + 2.5 + 2.02 + 1.22 + 0.42 = 18.46$$ m.

The gap is 5.0 m. Lesson 8.1 found the gap (last − first) · width for a rate that only rises. This speed rises by 2.5 and falls by 2.5, and every change is counted once: (2.5 + 2.5) · 1 s.

(b) The lift stops at floors, so the distance is a multiple of 3.2 m. Four floors are 12.8 m, which is too little. Six floors are 19.2 m, which is too much. Only five floors, 16.0 m, lie between the bounds. The bounds are 5 m apart and the answer is certain all the same.

(c) With 2.6 m both 15.6 m and 18.2 m lie between 13.46 and 18.46: six floors or seven. With a reading every w seconds the gap is 5.0 · w metres. A stretch of numbers that is shorter than 2.6 holds at most one multiple of 2.6, and it holds the true distance. So the number of floors is settled as soon as 5.0 · w < 2.6, that is w < 0.52 s. A reading every half second is enough.

{% include figure.html name="mix8-lift" caption="The speed readings of the lift with the low and the high columns for every second. The distance lies between the two totals." %}

**Check.** The middle of the bounds is 15.96 m, next to 16.0. ✓ The assumption of (a) is where such a log can fail: a jolt between two readings would not show.

**Answer:** (a) Between 13.46 m and 18.46 m, if the speed stays between neighbouring readings. (b) Five floors. (c) At least every 0.52 s, for example twice a second.

</details>

**6.** A colleague hands you six limits, each with a reason. Mark every line: is the result right, and is the reason right?

- (1) $$\displaystyle\lim_{n \to \infty}\left(\sqrt{n^2 + 6n} - n\right) = 0$$, "because infinity minus infinity is 0".
- (2) $$\displaystyle\lim_{x \to 0}\frac{\sin 3x}{\sin 5x} = \frac35$$, "because the sines cancel".
- (3) $$\displaystyle\lim_{n \to \infty}\left(1 + \frac{1}{n^2}\right)^{n} = e$$, "because it is 1 plus something small, to a large power".
- (4) $$\displaystyle\lim_{x \to 2}\frac{x^2 - 4}{x - 2}$$ does not exist, "because it is 0 over 0".
- (5) $$\displaystyle\lim_{x \to \infty}\frac{3x + \sin x}{x}$$ does not exist, "because sin x has no limit".
- (6) $$\displaystyle\lim_{x \to 0^+} x \ln x = 0$$, "because 0 times anything is 0".

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Behind five of the six lines stands a form: ∞ − ∞, 0 ⁄ 0, 1 to the power ∞, 0 · ∞. Lessons 8.3 to 8.5 called these indeterminate. (Line (5) makes another mistake. It thinks that a sum has no limit as soon as one part has none.) A form of this kind is a warning that the work has not started yet, and never a result.

(1) Result wrong, reason wrong. With the partner of the root:

$$\begin{aligned} &\sqrt{n^2 + 6n} - n = \frac{6n}{\sqrt{n^2 + 6n} + n} \\[4pt] &\quad = \frac{6}{\sqrt{1 + \tfrac6n} + 1} \\[4pt] &\quad \longrightarrow \frac62 = 3 \end{aligned}$$

(2) Result right, reason wrong. A sine cannot be cancelled. What is true is that $$\tfrac{\sin u}{u}$$ goes to 1 as u goes to 0:

$$\frac{\sin 3x}{\sin 5x} = \frac{\sin 3x}{3x} \cdot \frac{5x}{\sin 5x} \cdot \frac35 \longrightarrow 1 \cdot 1 \cdot \frac35$$

A test convicts the "rule": at $$x = \tfrac\pi2$$ the quotient is $$\tfrac{\sin 1.5\pi}{\sin 2.5\pi} = \tfrac{-1}{1} = -1$$, and cancelling would give $$\tfrac35$$.

(3) Result wrong, reason wrong. The rule of lesson 8.5 is: base minus 1, times the exponent. Here that is $$\tfrac{1}{n^2} \cdot n = \tfrac1n$$, which goes to 0. The limit is $$e^0 = 1$$. "Nearly 1 to a large power" can give any positive number, and also 0 or ∞. The two speeds decide.

(4) Result wrong, reason wrong. For every x other than 2 the quotient is x + 2, and a limit never looks at the place itself. The limit is 4.

(5) Result wrong, reason wrong. $$\tfrac{3x + \sin x}{x} = 3 + \tfrac{\sin x}{x}$$, and $$\tfrac{\sin x}{x}$$ lies between $$-\tfrac1x$$ and $$\tfrac1x$$. By the squeeze it goes to 0. The limit is 3. A part without a limit does not spoil a sum when it stays between two bounds and is divided by something that grows without bound.

(6) Result right, reason wrong. The factor ln x is not "anything". It goes to −∞, and 0 · ∞ is indeterminate: $$x \cdot \tfrac1x$$ goes to 1 and $$x \cdot \tfrac{1}{x^2}$$ to infinity. Here put $$x = \tfrac1t$$. Then $$x \ln x = -\tfrac{\ln t}{t}$$ with t going to infinity, and every power beats the logarithm (lesson 8.6). So the limit is 0, for a reason.

**Check.** With n = 1,000: line (1) gives 2.9955 and line (3) gives 1.0010. With x = 0.001: line (2) gives 0.60000 and line (6) gives −0.0069. ✓

**Answer:** (1) 3. (2) $$\tfrac35$$, by $$\tfrac{\sin u}{u} \to 1$$. (3) 1. (4) 4. (5) 3. (6) 0, because the power beats the logarithm. Lines (2) and (6) have a right result with a wrong reason, and the other four are wrong.

</details>

**7.** A café table with four legs at the corners of a square rocks on the uneven paving of a terrace. The owner turns it a little on the spot, by less than a quarter turn, and it stands firm. A guest says that this was luck.

- (a) Show that it was not: on ground without steps there is always such a position within a quarter turn. Use the quantity g that is described below.
- (b) Where does the argument use "without steps"? What can happen on a terrace with one raised slab?
- (c) The table stands firm now. Is its top level?
- (d) The guest tries the same with a long table whose legs stand at the corners of a rectangle of 2 m by 0.8 m. Does the argument carry over?

For (a): call the legs A, B, C, D in order round the square, so that A and C are opposite. For each angle θ of turning, set the table down so that A and C touch the ground and B and D are equally high above it. Call that height g(θ). It is negative if B and D would have to sink into the ground.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Something changes steadily while the table turns, and a firm position is a place where a certain quantity is 0. That is the intermediate value theorem (lesson 8.7), used as in the lesson's proof about two opposite places on the equator.

(a) Suppose g(θ) is positive: A and C touch, and B and D hang in the air by g. Lower the whole table by g without tilting it. Now B and D touch, and A and C are g below the ground.

Turn the table by a quarter turn. The legs A and C now stand over the places where B and D stood, and B and D over the places of C and A. Set it down by the rule: A and C touch. That is the situation of the last paragraph with the names of the two pairs exchanged. So the other pair is g below the ground:

$$g(\theta + 90°) = -g(\theta)$$

If g(θ) is 0, the table stands. If not, g has opposite signs at θ and at θ + 90°. On ground without steps the heights under the legs change continuously with θ, and so does g. By the intermediate value theorem g is 0 at some angle in between. There all four legs touch.

(b) In the continuity of g. If a leg crosses the edge of a raised slab, the ground under it jumps, and g can jump from a positive value to a negative one without passing 0. Then no firm position is promised. (The argument also takes for granted that the table can always be set down by the rule and that this setting changes without jumps. On very steep ground that is no longer clear.)

(c) Not necessarily. Firm means that four legs touch. The four places need not lie in a level plane, so a glass may still slide. The theorem answers the question that was asked and no other.

(d) No. After a quarter turn the legs of a rectangle do not stand where other legs stood. After a half turn they do: A stands where C was, B where D was. But then the two pairs have not exchanged their roles, and $$g(\theta + 180°) = g(\theta)$$. There is no change of sign, and the argument is silent. Silent means that this proof shows nothing. It does not mean that no firm position exists.

{% include figure.html name="mix8-table" caption="The square table seen from above, before and after a quarter turn. The legs A and C take the places of B and D, and B and D take the places of C and A." %}

**Check.** Take a ground for which g can be computed, a saddle: on the circle of the legs its height at the angle φ is cos 2φ, in centimetres. At the angle θ the legs A and C stand at the height cos 2θ. The ground under B and D, a quarter turn further, is at cos (2θ + 180°) = −cos 2θ. So g(θ) = 2 cos 2θ. That is 2 at 0°, −2 at 90°, and 0 at 45°, where the table stands firm. ✓ On a real terrace the theorem does not name the angle. The owner finds it by trying, once it is known that there is something to find.

**Answer:** (a) g changes sign over a quarter turn and is continuous, so it is 0 at some angle in between. (b) In the continuity of g, which a step can break. (c) No. (d) No: a half turn brings g back to its own value, and the argument shows nothing.

</details>

**8.** Astronomers give the brightness of a star as a magnitude

$$m = -2.5\,\log_{10}\frac{F}{F_0}$$

where F is the amount of light that the camera collects from the star, in counts, and $$F_0$$ is a fixed reference. A school observatory wants its magnitudes to be right to within 0.01.

- (a) To within which percentage must F be right?
- (b) A rule of thumb says: "1% in the light is 0.01 in the magnitude." Where does it come from, and how good is it?
- (c) The camera adds noise of up to 2 counts to every reading. How wrong can the magnitude be for a bright star with F = 2,000, and for a faint one with F = 20?
- (d) Is there a noise level, in counts, that guarantees 0.01 magnitudes for every star?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A tolerance on the result is given, and a tolerance on the input is wanted. That is the ε and the δ of lesson 8.8. Part (d) asks whether one δ serves every place, which is the word "uniformly".

(a) If the true amount is F and the measured one is $$F'$$, the error of the magnitude is $$-2.5 \log_{10}\tfrac{F'}{F}$$. Its size is below 0.01 exactly when $$\log_{10}\tfrac{F'}{F}$$ lies between −0.004 and 0.004, that is when

$$10^{-0.004} = 0.99083 \;<\; \frac{F'}{F} \;<\; 10^{0.004} = 1.00925$$

The window reaches 0.917% down and 0.925% up. A promise for both directions must take the smaller: F has to be right to within 0.917%.

(b) For a small relative error u, $$\log_{10}(1 + u) = \tfrac{\ln(1 + u)}{\ln 10}$$, and $$\tfrac{\ln(1 + u)}{u}$$ goes to 1 (lesson 8.5). So the error of the magnitude is close to $$\tfrac{2.5}{2.3026}\,u = 1.0857\,u$$. For u = 1% that is 0.0109, and the rule of thumb is 9% rough. Turned round, 0.01 magnitudes allow $$u = \tfrac{0.01}{1.0857} = 0.921\%$$, which lies between the two exact sides of (a).

(c) Bright star: $$-2.5 \log_{10}\tfrac{2002}{2000} = -0.0011$$. Faint star: $$-2.5 \log_{10}\tfrac{22}{20} = -0.103$$ and $$-2.5 \log_{10}\tfrac{18}{20} = 0.114$$. The same two counts cost about a hundred times as much.

(d) No. By (a) the allowed error in counts is 0.00917 · F. It shrinks with F. Any fixed noise level δ breaks the promise for all stars with F below $$\tfrac{\delta}{0.00917}$$. In the words of lesson 8.8: m is a continuous function of F at every positive F, and on all positive F together it is not uniformly continuous. The δ depends on the place. Measured in percent, one δ serves every star. Which variable you use decides whether the tolerance is uniform.

**Check.** $$10^{0.004} \cdot 10^{-0.004} = 1.00925 \cdot 0.99083 = 1.0000$$. ✓

**Answer:** (a) To within 0.917%. (b) From $$\ln(1 + u) \approx u$$: the error is about 1.0857 u, so 1% gives 0.011. (c) 0.0011 for the bright star and up to 0.114 for the faint one. (d) No. In counts the tolerance shrinks with F, and only in percent is it the same for all stars.

</details>

**9.** Four programs print their values as they run. Each will stop as soon as two values in a row differ by less than 0.001, and report the last value.

- A: 3.0000, 3.5000, 3.7500, 3.8750, 3.9375
- B: 2.0000, 2.1000, 2.1900, 2.2710, 2.3439
- C: 1.0000, 1.5000, 1.8333, 2.0833, 2.2833, 2.4500
- D: 3.000000, 2.666667, 2.645833, 2.645751

For each program estimate the limit, if there is one, and say how far the reported value will be from it.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A stopping rule on neighbours bounds the last step and nothing else. What it is worth depends on how fast the steps shrink (Step 5 of lesson 8.9). So the first thing to compute from each log is the ratio of steps. All four answers assume that the pattern of the steps goes on. A handful of values cannot prove that (lesson 8.9), and this is why the question says "estimate".

**A.** The steps are 0.5, 0.25, 0.125, 0.0625. Each is half the one before: q = 0.5. The rest of the way is at most $$\tfrac{q}{1-q} = 1$$ times the last step. The limit is 3.9375 + 0.0625 = 4. When the program stops, it is less than 0.001 from the limit. Its report can be trusted to the tolerance.

**B.** The steps are 0.1, 0.09, 0.081, 0.0729: q = 0.9. The rest of the way is 9 times the last step, $$9 \cdot 0.0729 = 0.6561$$, and the limit is 2.3439 + 0.6561 = 3. When the program stops, with a step just below 0.001, it is still about 0.009 from the limit: nine tolerances. Its report 2.991 looks final and is wrong in the second decimal.

**C.** The steps are 0.5, 0.3333, 0.25, 0.2, 0.1667. Their ratios are 0.667, 0.75, 0.8, 0.833. They creep towards 1, so no q below 1 bounds them, and the rule gives nothing. The steps are $$\tfrac12, \tfrac13, \tfrac14$$: these are the sums $$1 + \tfrac12 + \dots + \tfrac1n$$ of lesson 8.5, which grow without bound. There is no limit. The program stops all the same, when $$\tfrac1n$$ falls below 0.001, and reports 7.486. That number describes the tolerance and nothing else.

**D.** The steps are −0.333333, −0.020834, −0.000082. Their ratios are 0.0625 and 0.0039. The ratio itself shrinks fast: this is the quadratic convergence of lesson 8.6, where each step is about the square of the one before, times a constant. The next step would be near $$10^{-9}$$. The rest of the way is far smaller than the last step. The program stops at 2.645751 and is right in every digit shown.

**Check.** For D, the limit should be a number with a simple meaning: $$2.645751^2 = 7.00000$$, so it is $$\sqrt7$$. ✓ For C: a program that stops at n = 1,001 has the sum 7.486, and with the tolerance 0.0001 it would report 9.788. The report follows the tolerance. ✓

**Answer:** A: limit 4, off by less than 0.001. B: limit 3, off by about 0.009. C: no limit, and the reported 7.486 means nothing. D: limit 2.645751, which is $$\sqrt7$$, and the report is right to all digits.

</details>

**10.** Suppose a tree adds the same area of new wood to its cross-section every year: 25 cm². The trunk is a circle of the radius r, in centimetres.

- (a) How wide is the new ring when the radius is 5 cm, 20 cm and 50 cm?
- (b) What happens to the width of the ring as the tree gets thick? What happens to the width times the radius?
- (c) Give a simple rule for the width on thick trunks, and test it at the three radii of (a). Is it too high or too low?
- (d) A forester sees the rings getting thinner from year to year and concludes that the tree is growing worse. Comment.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A difference of two roots that are both large and nearly equal: ∞ − ∞, to be turned into a quotient with the partner (lessons 8.3 and 8.4). "A simple rule on thick trunks" asks for the dominant behaviour, the sign ~ of lesson 8.6.

(a) The new radius R satisfies $$\pi R^2 = \pi r^2 + 25$$, so with $$c = \tfrac{25}{\pi} = 7.958$$ the width is

$$w(r) = \sqrt{r^2 + c} - r$$

$$\begin{aligned} w(5) &= \sqrt{32.958} - 5 = 0.741 \\[4pt] w(20) &= \sqrt{407.958} - 20 = 0.198 \\[4pt] w(50) &= \sqrt{2507.958} - 50 = 0.080 \end{aligned}$$

in centimetres: 7.4 mm, 2.0 mm and 0.8 mm.

(b) With the partner:

$$w(r) = \frac{c}{\sqrt{r^2 + c} + r}$$

The top is fixed and the bottom grows without bound, so the width goes to 0. And

$$r \cdot w(r) = \frac{c}{\sqrt{1 + \tfrac{c}{r^2}} + 1} \longrightarrow \frac{c}{2} = 3.979$$

(c) So $$w(r) \sim \tfrac{3.979}{r}$$: on thick trunks the width is about 3.979 divided by the radius. The rule gives 0.796, 0.199 and 0.0796. Against (a) it is 7% high at 5 cm, 0.5% high at 20 cm and 0.08% high at 50 cm. It is always too high, because $$\sqrt{r^2 + c}$$ is more than r and so the true bottom is more than 2r. The sign ~ is a promise about thick trunks. It says nothing about a sapling.

(d) The conclusion does not follow. In this model the tree lays down exactly the same amount of wood every year, and the rings thin out like $$\tfrac1r$$ only because the same area is spread round a longer circle. The width of a ring is the wrong measure of growth. The area of the ring is the right one.

**Check.** The ring at 5 cm: $$\pi\,(5.741^2 - 5^2) = \pi \cdot 7.959 = 25.0$$ cm². ✓

**Answer:** (a) 7.4 mm, 2.0 mm and 0.8 mm. (b) The width goes to 0, and width times radius goes to 3.979 cm². (c) $$w \approx \tfrac{3.979}{r}$$, always a little too high: by 7%, 0.5% and 0.08%. (d) Thinner rings are what constant growth looks like on a thicker trunk.

</details>

**11.** A cruise control is set to 100 km/h. Let $$v_n$$ be the speed n seconds after it is switched on. Here are five sentences about the speeds.

- (A) For every ε > 0 there is an N such that $$\lvert v_n - 100 \rvert < \varepsilon$$ for all n from N on.
- (B) There is an N such that for every ε > 0, $$\lvert v_n - 100 \rvert < \varepsilon$$ for all n from N on.
- (C) For every ε > 0 and every N there is an n from N on with $$\lvert v_n - 100 \rvert < \varepsilon$$.
- (D) There is an ε > 0 such that for every N there is an n from N on with $$\lvert v_n - 100 \rvert \ge \varepsilon$$.
- (E) For every N there is an ε > 0 such that $$\lvert v_n - 100 \rvert < \varepsilon$$ for all n from N on.

Five controllers behave like this:

- P: $$v_n = 100 + \tfrac{20}{n}$$
- Q: $$v_n = 100$$ for all n from 30 on
- R: $$v_n = 100 + 5 \cdot (-1)^n$$
- S: $$v_n = 100$$ for even n and 105 for odd n
- T: $$v_n = 100 + n$$

- (a) Say each sentence in plain words.
- (b) Which sentences hold for which controller?
- (c) Which sentence is the exact opposite of (A)? Which sentences follow from which?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The same building blocks in a different order. Lesson 8.8 showed that the order of "for every" and "there is" carries the meaning, and lesson 2.4 showed how to turn a sentence into its opposite.

(a) (A) The speed settles on 100: it converges to 100. (B) From some second on, the speed is exactly 100. One N has to serve every ε, and only a distance of 0 is below every ε. (C) The speed keeps coming back as near to 100 as you like, at ever later times. It may leave again. (D) The speed keeps being off by at least some fixed amount, at ever later times. (E) From any second on, the distances from 100 have a ceiling: the speeds are bounded.

(b)

| | P | Q | R | S | T |
| --- | --- | --- | --- | --- | --- |
| (A) settles on 100 | yes | yes | no | no | no |
| (B) exactly 100 in the end | no | yes | no | no | no |
| (C) keeps coming back near 100 | yes | yes | no | yes | no |
| (D) keeps being off | no | no | yes | yes | yes |
| (E) bounded | yes | yes | yes | yes | no |

P is never exactly 100, so (B) fails for it. R is always 5 away, so even (C) fails. S is exactly 100 at every even second, so (C) holds, and it is 5 off at every odd second, so (D) holds too.

(c) (D) is the opposite of (A): every "for every" has become a "there is" and the other way round, and the last inequality is reversed. In the table the rows (A) and (D) never agree. (B) gives (A), and (A) gives (C) and (E). Nothing else follows. P has (A) without (B), S has (C) without (A), and R has (E) without (A) and without (C). For (C) without (E) the table has no example: take a controller with 100 at even n and 100 + n at odd n. It comes back to 100 for ever and has no ceiling.

**Check.** Sentence (C) with (D) together describe a sequence that keeps returning and keeps leaving. S is one. In the words of lesson 8.9, 100 is then the limit of a subsequence and not of the sequence. ✓

**Answer:** (a) Settles on 100, is exactly 100 in the end, keeps coming back near 100, keeps being off, is bounded. (b) As in the table. (c) (D) is the opposite of (A). (B) gives (A), and (A) gives (C) and (E).

</details>

**12.** Six questions ask for a best value. For each one decide whether a best value exists, and say why.

- (a) The highest point of a marked walking loop of 12 km.
- (b) The order size x, any positive amount in litres, that makes the yearly cost $$c(x) = 0.02\,x + \tfrac{450}{x}$$ of a workshop as small as possible.
- (c) The largest of the numbers $$\tfrac12, \tfrac23, \tfrac34, \tfrac45, \dots$$
- (d) The shortest time to heat a tank, if the heating time is $$\tfrac{3600}{P}$$ seconds for a power of P kilowatts and the fuse demands a power **below** 2 kW.
- (e) The cheapest purchase for a buyer who needs at least 90 boxes, when a box costs 5 for orders below 100 boxes and 4 for orders from 100 boxes on.
- (f) The smallest positive number that a given computer can store in its usual number format, and the smallest positive real number.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "The best" is asked for before anybody has asked whether there is one. That is lesson 8.9: a best value is promised for a continuous function on a closed interval, and for a set with finitely many members. Everywhere else it has to be argued, and it can fail.

(a) Exists. The height is a continuous function of the distance walked, on the closed interval from 0 to 12 km. The extreme value theorem promises a highest point. It may be reached at more than one place.

(b) Exists, although "x > 0" is not a closed interval. Box it: c(100) = 2 + 4.5 = 6.5. For x below 60 the second part alone is above 7.5. For x above 400 the first part alone is above 8. So the smallest value on the closed interval from 60 to 400, which exists, is the smallest overall. (It is 6, at x = 150, by $$u + v \ge 2\sqrt{uv}$$ from lesson 5.10 with equality when the two parts are equal.)

(c) Does not exist. The numbers are $$\tfrac{n}{n+1}$$. They rise towards 1 and none of them is 1. The least upper bound is 1, and there is no maximum.

(d) Does not exist. The time falls as P rises, and every permitted P can be raised a little. The times have the greatest lower bound 1,800 s, which belongs to P = 2 and is not permitted. With "at most 2 kW" the answer would be 1,800 s.

(e) Exists. The cost jumps down at 100 boxes, so the extreme value theorem is silent. But the buyer orders whole boxes, and the cost rises with the number on each piece. Only the two starting points compete: 90 boxes for 450, and 100 boxes for 400. The cheapest purchase is 100 boxes. A silent theorem does not mean that there is no answer.

(f) The first exists: a computer stores finitely many numbers, and a set with finitely many members, and at least one, has a smallest. The second does not: half of any positive real number is a smaller one. The positive reals have the greatest lower bound 0, which is not positive.

**Check.** For (b): c(150) = 3 + 3 = 6, c(140) = 2.8 + 3.214 = 6.014 and c(160) = 3.2 + 2.8125 = 6.0125, both above 6. ✓

**Answer:** (a) Yes, by the extreme value theorem. (b) Yes, after boxing: 6 at x = 150. (c) No: the supremum 1 is not reached. (d) No: the infimum 1,800 s is not reached. (e) Yes: 100 boxes for 400, although the cost has a jump. (f) Yes for the computer, no for the real numbers.

</details>

## Problems 13 to 24

**13.** Find the eight limits, or show that there is none. No line says which tool it needs.

- (a) $$\displaystyle\lim_{x \to 3}\frac{x^3 - 27}{x^2 - 9}$$
- (b) $$\displaystyle\lim_{x \to 0}\frac{\sqrt{1 + x} - \sqrt{1 - x}}{x}$$
- (c) $$\displaystyle\lim_{n \to \infty} n \sin\frac{2}{n}$$
- (d) $$\displaystyle\lim_{x \to \infty}\left(\sqrt{4x^2 + x} - 2x\right)$$
- (e) $$\displaystyle\lim_{n \to \infty}\left(1 - \frac{3}{n}\right)^{2n}$$
- (f) $$\displaystyle\lim_{x \to 0} x^2 \cos\frac{1}{x}$$
- (g) $$\displaystyle\lim_{x \to 1}\frac{x^2 - 1}{\lvert x - 1 \rvert}$$
- (h) $$\displaystyle\lim_{n \to \infty}\left(2^n + 3^n\right)^{1/n}$$

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** First name the form that appears when you put the place in. Then look at what the expression is made of: polynomials want a common factor, roots want a partner, a sine of something small wants $$\tfrac{\sin u}{u}$$, "nearly 1 to a large power" wants the rule with e, a bounded factor times a small one wants the squeeze, an absolute value wants two sides, and a sum of powers wants its dominant term.

(a) 0 ⁄ 0 with polynomials. Both have the factor x − 3:

$$\begin{aligned} &\frac{(x - 3)(x^2 + 3x + 9)}{(x - 3)(x + 3)} = \frac{x^2 + 3x + 9}{x + 3} \\[4pt] &\quad \longrightarrow \frac{27}{6} = 4.5 \end{aligned}$$

(b) 0 ⁄ 0 with roots. Multiply top and bottom by the sum of the roots. The top becomes (1 + x) − (1 − x) = 2x:

$$\frac{2x}{x\left(\sqrt{1 + x} + \sqrt{1 - x}\right)} \longrightarrow \frac{2}{2} = 1$$

(c) ∞ · 0. Put $$u = \tfrac2n$$, which goes to 0 and is never 0. Then $$n \sin\tfrac2n = 2 \cdot \tfrac{\sin u}{u}$$, which goes to 2.

(d) ∞ − ∞ with a root:

$$\begin{aligned} &\frac{(4x^2 + x) - 4x^2}{\sqrt{4x^2 + x} + 2x} = \frac{x}{\sqrt{4x^2 + x} + 2x} \\[4pt] &\quad = \frac{1}{\sqrt{4 + \tfrac1x} + 2} \\[4pt] &\quad \longrightarrow \frac14 \end{aligned}$$

(e) 1 to the power ∞. Base minus 1, times the exponent: $$-\tfrac3n \cdot 2n = -6$$. The limit is $$e^{-6} = 0.0025$$.

(f) 0 times something without a limit. The cosine stays between −1 and 1, so the product stays between $$-x^2$$ and $$x^2$$. Both go to 0, and by the squeeze so does the product.

(g) 0 ⁄ 0 with an absolute value. For x above 1 the bottom is x − 1 and the quotient is x + 1, which goes to 2. For x below 1 the bottom is 1 − x and the quotient is −(x + 1), which goes to −2. The two sides disagree. There is no limit.

(h) ∞ to the power 0. Take the dominant term out: $$\left(2^n + 3^n\right)^{1/n} = 3\left(1 + \left(\tfrac23\right)^n\right)^{1/n}$$. The bracket lies between 1 and 2, so its n-th root lies between 1 and $$2^{1/n}$$, and $$2^{1/n}$$ goes to 1. The limit is 3.

**Check.** A number near the place for each line that has a limit: (a) at x = 3.01 gives 4.5075. (b) at x = 0.01 gives 1.0000. (c) at n = 100 gives 1.9999. (d) at x = 1,000 gives 0.24998. (e) at n = 10,000 gives 0.00248. (f) at x = 0.01 gives 0.00009. (h) at n = 100 gives 3.0000. ✓

**Answer:** (a) 4.5. (b) 1. (c) 2. (d) $$\tfrac14$$. (e) $$e^{-6} = 0.0025$$. (f) 0. (g) No limit: 2 from the right and −2 from the left. (h) 3.

</details>

**14.** A canal runs dead straight for 10 km. Because the Earth is round, its water surface is an arc, and the middle of the arc stands above the straight line between the two ends by

$$s = R\left(1 - \cos\frac{d}{2R}\right)$$

Here R = 6,371 km is the radius of the Earth and d the length of the canal.

- (a) Compute s for d = 10 km.
- (b) A surveyor needs s for a stretch of 100 m. A calculator with ten digits answers 0. Why?
- (c) Find a formula that gives the right answer on that calculator, in two ways: from a limit of lesson 8.3, and from an identity of Stage 6. What is s for 100 m?
- (d) How does s change when d is doubled? For which length is s one millimetre?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A cosine of a very small angle, subtracted from 1: two nearly equal numbers. That is the cancellation of lesson 8.3, and the habit "not too near" of lesson 8.2. The cure is to find what $$1 - \cos x$$ behaves like for small x.

(a) The angle is $$x = \tfrac{10}{2 \cdot 6371} = 0.00078481$$ radians. Then cos x = 0.99999969204, so $$1 - \cos x = 3.0796 \cdot 10^{-7}$$ and

$$s = 6{,}371{,}000 \cdot 3.0796 \cdot 10^{-7} = 1.962 \text{ m}$$

The middle of the canal stands nearly two metres above the straight line. Note that eleven digits of the cosine were needed for four digits of s.

(b) For 100 m the angle is $$7.848 \cdot 10^{-6}$$ and the cosine is 0.99999999996920. Rounded to ten digits that is 1.000000000. The calculator subtracts it from 1 and gets 0. Everything that s depends on sat in the digits that were rounded away.

(c) By lesson 8.3, $$\tfrac{1 - \cos x}{x^2}$$ goes to $$\tfrac12$$ as x goes to 0. So for small angles $$1 - \cos x \approx \tfrac{x^2}{2}$$ and

$$s \approx R \cdot \frac12\left(\frac{d}{2R}\right)^2 = \frac{d^2}{8R}$$

For 100 m: $$\tfrac{100^2}{8 \cdot 6{,}371{,}000} = 0.000196$$ m, about 0.2 mm.

The identity of lesson 6.8 that lowers a power is $$1 - \cos x = 2 \sin^2\tfrac{x}{2}$$. It gives

$$s = 2R\,\sin^2\frac{d}{4R}$$

This is exact, and it has no subtraction of nearly equal numbers. For 100 m: $$\sin(3.924 \cdot 10^{-6}) = 3.924 \cdot 10^{-6}$$, and $$2 \cdot 6{,}371{,}000 \cdot (3.924 \cdot 10^{-6})^2 = 0.000196$$ m.

The two repairs differ in kind. The first replaces the formula by its behaviour near 0. It is simple, and it is an approximation: the limit says that the quotient goes to $$\tfrac12$$ and does not say how close it is at a given x. The second rearranges the formula and stays exact for every length.

(d) $$s \approx \tfrac{d^2}{8R}$$ grows with the square of d. Twice the length gives four times the bulge. One millimetre: $$d = \sqrt{8 \cdot 6{,}371{,}000 \cdot 0.001} = \sqrt{50{,}968} = 226$$ m.

**Check.** For 10 km the simple formula gives $$\tfrac{10{,}000^2}{8 \cdot 6{,}371{,}000} = 1.962$$ m, the same four digits as (a). ✓

**Answer:** (a) 1.962 m. (b) The cosine differs from 1 only beyond the tenth digit, so the subtraction gives 0. (c) $$s \approx \tfrac{d^2}{8R}$$, or exactly $$s = 2R \sin^2\tfrac{d}{4R}$$: 0.196 mm for 100 m. (d) It grows fourfold, and it is 1 mm for 226 m.

</details>

**15.** A sound engineer shapes the loudness of a recording with a curve y = f(x). Here x is the level that comes in and y the level that goes out, both between 0 and 1. Three devices:

- The compressor: y = x up to 0.5. Above 0.5 the excess is divided by 4, so $$y = 0.5 + \tfrac{x - 0.5}{4}$$.
- A cheap copy: y = x up to 0.5, and $$y = \tfrac{x}{4}$$ above.
- The noise gate: y = 0 below 0.05, and y = x from 0.05 on.

- (a) Is each curve continuous? Give the limits from both sides at each join.
- (b) The cheap copy can be repaired by adding a constant to its upper piece. Which constant, and what do you get?
- (c) A level hovers around a join: 0.5 ± 0.001 at the copy, 0.05 ± 0.001 at the gate. By how much does the output move? Compare with the compressor.
- (d) Design a gate that is 0 up to 0.04, equal to x from 0.06 on, and continuous, with a straight piece in between. By how much can its output move when the input moves by 0.001?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Functions in pieces, and the question whether the pieces meet (lesson 8.7). "The input moves a little, how much does the output move" is the ε and δ of lesson 8.8, seen from the engineer's side.

(a) Compressor at 0.5: from the left y goes to 0.5, from the right to 0.5 + 0 = 0.5, and the value is 0.5. Continuous. The curve has a kink there and no step.

Copy at 0.5: from the left 0.5, from the right $$\tfrac{0.5}{4} = 0.125$$. A jump of 0.375.

Gate at 0.05: from the left 0, from the right 0.05, which is also the value. A jump of 0.05.

(b) The upper piece must start at 0.5 and it starts at 0.125. Add 0.375: $$y = \tfrac{x}{4} + 0.375 = 0.5 + \tfrac{x - 0.5}{4}$$. That is the compressor. The compressor is the copy with its pieces joined.

(c) At the copy the output hops between about 0.5 and 0.125, by 0.375, while the input moves by 0.002. At the gate it hops between 0 and 0.05. The listener hears crackling and a signal that cuts in and out. At the compressor the output moves by 0.001 below the join and by a quarter of that above, from 0.499 to 0.50025. That is 0.00125 in all. In the words of lesson 8.8: at a jump of the height 0.05, the tolerance ε = 0.01 has no δ.

(d) The straight piece must run from the point (0.04, 0) to the point (0.06, 0.06). Its steepness is $$\tfrac{0.06}{0.02} = 3$$, so

$$y = 3\,(x - 0.04) \quad\text{for } 0.04 \le x \le 0.06$$

At 0.04 it gives 0 and at 0.06 it gives 0.06, so all three pieces meet. The steepest piece has the steepness 3. An input that moves by 0.001 moves the output by at most 0.003. For this gate $$\delta = \tfrac{\varepsilon}{3}$$ works at every level.

{% include figure.html name="mix8-gate" caption="On the left the compressor and its cheap copy. On the right the noise gate, with its jump, and the gate with a ramp." %}

**Check.** In the middle of the ramp, x = 0.05 gives y = 0.03: between the 0 of the closed gate and the 0.05 of the open one. ✓

**Answer:** (a) The compressor is continuous. The copy jumps by 0.375 at 0.5 and the gate by 0.05 at 0.05. (b) Add 0.375, which gives the compressor. (c) By 0.375 at the copy and 0.05 at the gate, against 0.00125 at the compressor. (d) y = 3 (x − 0.04) between 0.04 and 0.06, and the output then moves by at most 0.003.

</details>

**16.** Angles are in radians.

- (a) How many solutions has the equation x = 5 sin x? A classmate plots both sides between −6 and 6, counts three crossings and answers "three". What has to be added before the count is certain?
- (b) Find the positive solution to three decimals.
- (c) For x = 7.8 sin x the classmate makes a table of x − 7.8 sin x at the whole numbers from 0 to 9, finds a change of sign only between 2 and 3, and again answers "three". Look at the values near x = 7.7.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Solutions of an equation are zeros of a difference. A change of sign promises at least one zero (lesson 8.7). "Exactly so many" needs two more things: a box outside which there is none (lesson 8.9), and on each stretch inside a reason why there is at most one.

(a) Put f(x) = x − 5 sin x. Three things turn the picture into a proof.

*A box.* Since 5 sin x lies between −5 and 5, no solution has a size above 5. The plot from −6 to 6 did cover everything, but it did not say so.

*Symmetry.* f(−x) = −f(x). So x = 0 is a solution, and the others come in pairs. It is enough to count between 0 and 5.

*Stretch by stretch.* Between π and 5 the sine is negative, so f is positive: no zero. Between $$\tfrac\pi2$$ and π the sine falls, so −5 sin x rises, and x rises, so f rises: at most one zero. Since $$f\!\left(\tfrac\pi2\right) = 1.571 - 5 < 0$$ and f(π) = 3.142 > 0, there is exactly one. Between 0 and $$\tfrac\pi2$$ the claim is that 5 sin x is above x. From the cage of lesson 6.14, tan x > x, so sin x > x cos x and 5 sin x > 5x cos x. That is at least x as long as cos x is at least 0.2, which holds up to x = 1.369. From 1.369 to $$\tfrac\pi2$$ the sine is at least sin 1.369 = 0.980, so 5 sin x is above 4.8, which is above x. So f is negative on the whole stretch: no zero.

One positive solution, its mirror image, and 0: exactly three.

(b) f(2.5) = −0.492 and f(2.6) = 0.022. Halving: f(2.55) = −0.238, f(2.575) = −0.109, f(2.5875) = −0.043, f(2.59375) = −0.0105, and f(2.596) = 0.0014 while f(2.595) = −0.0039. One more value decides the third decimal: f(2.5955) = −0.0013. So the solution lies between 2.5955 and 2.596, and rounded it is 2.596.

(c) Put g(x) = x − 7.8 sin x.

| x | 7 | 7.6 | 7.7 | 7.8 | 8 |
| --- | --- | --- | --- | --- | --- |
| g(x) | 1.876 | 0.050 | −0.008 | 0.011 | 0.283 |

Between 7.6 and 7.7 and again between 7.7 and 7.8 the sign changes. There are two more positive solutions, near 7.674 and 7.777. With their mirror images there are at least seven: 0, ±2.778, ±7.674 and ±7.777. The table at whole numbers showed 1.876 and 0.283, both positive, and two zeros lay hidden between them.

"No change of sign" never means "no zero". And "at least seven" is all that these tools give for (c) without a stretch-by-stretch argument like the one in (a). Stage 9 brings the tool that makes such arguments short.

{% include figure.html name="mix8-count" caption="On the left the line y = x and the wave y = 5 sin x. On the right the line and the wave y = 7.8 sin x near x = 7.7, where the wave rises just above the line between two whole numbers." %}

**Check.** For (b): $$5 \sin 2.596 = 5 \cdot 0.51892 = 2.5946$$, against x = 2.596. ✓

**Answer:** (a) Exactly three, once a box, the symmetry and a reason on each stretch are added. (b) 2.596. (c) At least seven: the table missed two solutions near 7.674 and 7.777, and their mirror images.

</details>

**17.** A parcel service has 40 diesel vans. From now on it buys 20 electric vans every year.

- (a) Plan A keeps all the diesel vans. Which share of the fleet is electric after n years? What is the limit? In which year does the share first reach 90%, and 99%?
- (b) Is the share ever 100% under plan A?
- (c) Plan B also scraps 5 diesel vans every year. Give the share after n years. Is it ever 100%?
- (d) The yearly report says: "The electric share approaches 100% asymptotically, so it will never quite be 100%." For which plan is that right, and what is wrong with the sentence as a piece of reasoning?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A share in the long run is a limit at infinity (lesson 8.4). "In which year first" asks for the N that belongs to a tolerance (lesson 8.8). "Is it ever reached" is the difference between a supremum and a maximum (lesson 8.9).

(a) After n years there are 20n electric vans among 40 + 20n:

$$e_n = \frac{20n}{40 + 20n} = \frac{n}{n + 2} = 1 - \frac{2}{n + 2}$$

The limit is 1. The share is at least 0.9 when $$\tfrac{2}{n+2} \le 0.1$$, that is from n = 18 on. It is at least 0.99 when $$\tfrac{2}{n+2} \le 0.01$$, that is from n = 198 on.

(b) No. $$\tfrac{2}{n+2}$$ is positive for every n. The shares have the least upper bound 1 and no largest member.

(c) The diesel vans number 40 − 5n until they are gone, which is at n = 8. Up to then

$$e_n = \frac{20n}{(40 - 5n) + 20n} = \frac{20n}{40 + 15n}$$

and $$e_8 = \tfrac{160}{160} = 1$$. From year 8 on the share is exactly 100%. The limit is 1 again, and this time it is reached.

(d) It is right for plan A and wrong for plan B. As reasoning it is wrong for both: "approaches" does not contain "never reaches". A sequence that is equal to its limit from some index on converges to it as well as any other. Whether a limit is reached has to be read from the sequence. The word limit does not say.

**Check.** Plan A: $$e_{18} = \tfrac{18}{20} = 0.9$$ and $$e_{17} = \tfrac{17}{19} = 0.895$$. Plan B: $$e_7 = \tfrac{140}{145} = 0.966$$, still below 1. ✓

**Answer:** (a) $$\tfrac{n}{n+2}$$, with the limit 1, at 90% in year 18 and at 99% in year 198. (b) No. (c) $$\tfrac{20n}{40 + 15n}$$ up to year 8, and exactly 100% from year 8 on. (d) Right for plan A only, and "approaches" never implies "does not reach".

</details>

**18.** A sticker album has 600 different stickers. They are sold one at a time in sealed packets, every sticker is equally likely, and nobody swaps. On the average it then takes

$$n\left(1 + \frac12 + \frac13 + \dots + \frac1n\right)$$

stickers to fill an album of n. (Stage 14 shows why. The idea: while k stickers are missing, k out of n purchases bring a new one, so the next new one takes $$\tfrac{n}{k}$$ purchases on the average.)

- (a) How many stickers is that for n = 600? Use lesson 8.5: the sum in the bracket is close to ln n + 0.5772.
- (b) How many of these are needed for the first half of the album? How many for the last ten stickers?
- (c) The publisher doubles the album to 1,200 stickers. By which factor does the number of stickers that are needed grow? What is the order of growth?
- (d) A collector has 540 of the 600 and says: "90% done." Which share of the buying is still ahead?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The sums $$1 + \tfrac12 + \dots + \tfrac1n$$ of lesson 8.5, which grow like a logarithm. A quantity like n ln n has an order of its own, between n and n² (lesson 8.6).

Write $$H_n$$ for the sum in the bracket. The formula can be read term by term, from the back: when k stickers are still missing, the next new one takes $$\tfrac{n}{k}$$ purchases on the average. The last sticker alone takes n.

(a) $$H_{600} \approx \ln 600 + 0.5772 = 6.3969 + 0.5772 = 6.9741$$. Times 600 that is about 4,184 stickers. (The exact sum gives 4,185.)

(b) The first half are the terms from k = 600 down to k = 301. They add up to $$600\,(H_{600} - H_{300})$$, and the difference of the two sums is close to ln 600 − ln 300 = ln 2 = 0.693. So half the album is full after about 416 stickers, a tenth of the total.

The last ten are the terms from k = 10 down to k = 1: $$600 \cdot H_{10} = 600 \cdot 2.929 = 1{,}757$$ stickers. That is 42% of all the buying, for ten stickers.

(c) $$1{,}200\,(\ln 1{,}200 + 0.5772) = 1{,}200 \cdot 7.6673 = 9{,}201$$. The factor is 2.20 and not 2. The number grows like n ln n: faster than n, and more slowly than any power above the first.

(d) 60 stickers are missing. The remaining terms are k = 60 down to 1: $$600 \cdot H_{60} \approx 600 \cdot (\ln 60 + 0.5772) = 600 \cdot 4.6715 = 2{,}803$$. That is 67% of 4,184. With 90% of the stickers in the album, two thirds of the buying are still ahead.

**Check.** The approximation $$\ln n + 0.5772$$ is a little low, by about $$\tfrac{1}{2n}$$: the exact $$H_{60}$$ is 4.6799, which gives 2,808 in place of 2,803. The conclusion stands. ✓

**Answer:** (a) About 4,184 stickers. (b) About 416 for the first half, and 1,757 for the last ten. (c) By the factor 2.20, the order being n ln n. (d) About 67%.

</details>

**19.** The figure shows two logs over ten days. The first is the water level of a reservoir, as its sensor reported it. The second is the balance of a bank account.

{% include figure.html name="mix8-logs" caption="On the left the reported water level of a reservoir, with a jump at day 6 and one stray reading at day 8. On the right the balance of an account, which changes at day 3 and at day 7." %}

- (a) For the reported level L(t): read the limits at t = 6 from the left and from the right, and the value L(6). Then the limit at t = 8 and the value L(8).
- (b) Water has to flow in or out, so the true level cannot jump. What does that say about the two features of the log?
- (c) The operator must report whether the true level ever stood at exactly 12.00 m. The sensor was reset at day 6 and has been correct since then, apart from the one stray reading at day 8. Before that it read 0.30 m too low. Decide.
- (d) The balance went from 400 to 1,900. Was it ever exactly 1,000? Why does the reasoning of (c) not carry over?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Hollow and filled dots: limits and values read from a graph (lesson 8.2). "Cannot jump" is continuity, used as knowledge about the thing behind the data, and "ever exactly" is the intermediate value theorem (lesson 8.7).

(a) At t = 6: from the left the reported level goes to 11.90, from the right to 12.20, and L(6) = 12.20, the filled dot. There is no limit at 6. At t = 8: from both sides the level goes to 12.30, so the limit is 12.30. The value is L(8) = 12.60. Limit and value both exist and differ.

(b) Neither feature can belong to the water. The jump at day 6 is a property of the instrument: the reset. The stray point at day 8 is one faulty reading: a removable break, repaired by putting the limit 12.30 in place of the value. A model of the thing told us which breaks of the data to believe.

(c) Correct the early part of the log by adding 0.30. The true level was 11.90 at day 0 and rose to 12.20 at day 6, where it joins the later log without a step. So the true level is continuous over the ten days, and it starts below 12.00 and is above 12.00 later. By the intermediate value theorem it stood at exactly 12.00 at some moment. Since it rose steadily by 0.05 a day, that was at day 2, when the log showed 11.70.

(d) No. The balance was 400 until day 3, 1,900 from day 3 to day 7, and 1,100 after that. A booking moves money in one step. The balance is not continuous, and it is not supposed to be, so the intermediate value theorem makes no promise. In (c) the jump was a fault of the measurement. Here the jump is the thing itself.

**Check.** In (c), the corrected level at day 6 from the left is 11.90 + 0.30 = 12.20, equal to the reading after the reset. ✓

**Answer:** (a) At 6: 11.90 from the left, 12.20 from the right, value 12.20, no limit. At 8: limit 12.30, value 12.60. (b) Both breaks belong to the instrument. (c) Yes, at day 2. (d) No. The balance really jumps, and the theorem needs continuity.

</details>

**20.** Set a calculator to radians, enter 1, and press the cosine key again and again.

- (a) The display settles. On which number, to three decimals? Which equation does that number solve?
- (b) Show that the equation has exactly one solution.
- (c) Show that $$\lvert \cos a - \cos b \rvert \le 0.85\,\lvert a - b \rvert$$ for all a and b between 0 and 1, and conclude that the display must settle.
- (d) Four displays in a row are 0.7504, 0.7314, 0.7442 and 0.7356. Between which bounds does the limit lie, without pressing again?
- (e) A friend's calculator shows 0.99985 after one press and does not move any more. What happened?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A sequence built by a rule, $$x_{n+1} = \cos x_n$$ (lesson 8.5). The limit, if there is one, solves L = cos L. That only lists candidates. Existence of a solution is one question (lesson 8.7), and convergence is another (lesson 8.5, the shrinking gap).

(a) The displays are 0.5403, 0.8576, 0.6543, 0.7935, 0.7014, 0.7640, 0.7221, 0.7504, 0.7314, 0.7442, 0.7356, 0.7414 and so on. They settle on 0.739. If they converge to L, then, because the cosine is continuous, L = cos L.

(b) Put g(x) = cos x − x. No solution has a size above 1, since a cosine lies between −1 and 1. Between −1 and 0 the cosine is positive and x is not, so g is positive. Between 0 and 1 the cosine falls and x rises, so g falls: at most one zero. And g(0) = 1 while g(1) = −0.46, so by the intermediate value theorem there is one. Exactly one solution.

(c) With $$u = \tfrac{a + b}{2}$$ and $$w = \tfrac{b - a}{2}$$, a = u − w and b = u + w. The angle-sum formulas of lesson 6.8 give

$$\begin{aligned} \cos a - \cos b &= \cos(u - w) - \cos(u + w) \\[4pt] &= 2 \sin u \sin w \end{aligned}$$

For a and b between 0 and 1, u is between 0 and 1, so sin u is at most sin 1 = 0.8415. And $$\lvert \sin w \rvert \le \lvert w \rvert = \tfrac12 \lvert a - b \rvert$$. Together: $$\lvert \cos a - \cos b \rvert \le 0.8415\,\lvert a - b \rvert$$.

Every display lies between 0 and 1, and so does L. Take a to be a display and b = L. Then the next display, cos a, is at most 0.8415 times as far from cos L = L. The distance to L shrinks at least like $$0.8415^n$$, which goes to 0. The display settles on L.

(d) The cosine falls between 0 and 1. So if a display is above L, the next one is below cos L = L, and the other way round. The displays jump from side to side, and L lies between any two neighbours. The closest pair in the list is 0.7356 and 0.7442: L is between them.

(e) The calculator is set to degrees. cos 1° = 0.99985, and cos 0.99985° is 0.99985 again to five decimals. It is a different function with a different fixed point, and it settles at once because the cosine in degrees is nearly flat there. Before trusting a limit from a machine, check what the machine was computing.

**Check.** cos 0.739 = 0.7391. ✓ The observed steps shrink by the factor 0.67 each time, which is inside the bound 0.8415. ✓

**Answer:** (a) 0.739, the solution of x = cos x. (b) g(x) = cos x − x falls from 1 to −0.46 between 0 and 1 and has no zero elsewhere. (c) By $$\cos a - \cos b = 2 \sin u \sin w$$ the gap to the limit shrinks by a factor of at most 0.8415 at each press. (d) Between 0.7356 and 0.7442. (e) Degrees: the fixed point of the cosine in degrees is 0.99985.

</details>

**21.** Prices rise by 2% a year. Three people give the factor after 30 years.

- Ada: "1 + 30 · 0.02 = 1.6."
- Ben: "$$e^{0.6} = 1.822$$."
- Cem, with a calculator: "$$1.02^{30} = 1.811$$."

- (a) Where do Ada's and Ben's shortcuts come from? Use the cage of lesson 8.5, $$\tfrac{x}{1+x} < \ln(1 + x) < x$$, to say how far Ben can be off.
- (b) Apply the three methods to a rate of 0.01% a day over 30 days, and to cells that gain 2% in every generation over 3,000 generations.
- (c) State a rule: when may each shortcut be used?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two approximations stacked on each other, each with its own condition. Lesson 8.6 asked of every "about": about in which sense, and how small must what be?

(a) Exactly, $$(1 + x)^n = e^{\,n \ln(1 + x)}$$. Ben replaces ln(1 + x) by x. Ada then also replaces $$e^u$$ by 1 + u.

By the cage, the true exponent $$n \ln(1 + x)$$ lies between $$\tfrac{nx}{1 + x}$$ and nx. Here that is between 0.5882 and 0.6. So the true factor lies between $$e^{0.5882} = 1.8007$$ and $$e^{0.6} = 1.8221$$: Ben is always too high, here by at most 1.2%. In fact he is 0.6% high. Ada is 11.7% low.

Ben's error sits in the exponent and is at most $$nx - \tfrac{nx}{1+x} = \tfrac{n x^2}{1 + x}$$. Ada's further error is that of $$e^u \approx 1 + u$$ at u = nx, which is of the order u².

(b) Thirty days at 0.01%: nx = 0.003. Ada: 1.003. Ben: 1.0030045. Exact: 1.0030044. All three agree to six digits.

Three thousand generations at 2%: nx = 60. Ada: 61. Ben: $$e^{60} = 1.14 \cdot 10^{26}$$. Exact: $$1.02^{3000} = 6.3 \cdot 10^{25}$$. Ada is absurd. Ben has the same rate x as in (a), where he was good, and is now wrong by the factor 1.8. The reason is the bound above: $$\tfrac{n x^2}{1+x} = 1.18$$ is not small, and an error of that size in an exponent is a factor in the result.

(c) Ada's shortcut 1 + nx needs nx to be small. Ben's shortcut $$e^{nx}$$ needs n x² to be small, which is a much weaker demand. Neither depends on x alone or on n alone. If neither holds, compute n ln(1 + x) with the true logarithm.

**Check.** For 3,000 generations the cage gives an exponent between 58.82 and 60, and the true one is $$3{,}000 \cdot \ln 1.02 = 59.41$$. ✓

**Answer:** (a) Ben replaces ln(1 + x) by x, and Ada also replaces $$e^u$$ by 1 + u. Ben is high by at most 1.2%, in fact 0.6%. (b) Over 30 days all agree, 1.0030. Over 3,000 generations Ada gives 61, Ben $$1.14 \cdot 10^{26}$$, and the truth is $$6.3 \cdot 10^{25}$$. (c) Ada needs nx small, Ben needs n x² small.

</details>

**22.** After a forest fire three satellites photograph the burn scar. Each image is a grid of square pixels. An analyst counts the pixels that lie entirely inside the scar, and the pixels that hold any part of it.

| satellite | side of a pixel | entirely inside | holding a part |
| --- | --- | --- | --- |
| MODIS | 250 m | 44 | 82 |
| Landsat | 30 m | 4,038 | 4,344 |
| Sentinel-2 | 10 m | 37,210 | 38,124 |

{% include figure.html name="mix8-scar" caption="The scar on the grid of the MODIS image. 44 pixels lie entirely inside it, and the edge passes through 38 more." %}

- (a) Give bounds for the area of the scar from each image.
- (b) How does the gap between the bounds shrink with the pixel? Explain it by counting the pixels on the edge. For which pixel size would the gap be 0.01 km²?
- (c) What is "the area of the scar", as a number, in the words of lesson 8.9?
- (d) Another scar has a frayed edge with many fingers, and the number of its edge pixels grows like $$s^{-1.5}$$ as the side s of the pixel shrinks. What happens to the gap? What if the number grew like $$s^{-2}$$?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A quantity caught between a low count and a high count, with a finer grid bringing them together: the columns of lesson 8.1 in two directions. "As a number" asks what makes the common limit exist (lesson 8.9).

(a) The pixels have the areas 0.0625 km², 0.0009 km² and 0.0001 km².

| pixel | lower bound | upper bound | gap |
| --- | --- | --- | --- |
| 250 m | 2.750 km² | 5.125 km² | 2.375 km² |
| 30 m | 3.634 km² | 3.910 km² | 0.275 km² |
| 10 m | 3.721 km² | 3.812 km² | 0.091 km² |

(b) Divide each gap by the side of the pixel in kilometres: $$\tfrac{2.375}{0.25} = 9.5$$, $$\tfrac{0.275}{0.03} = 9.2$$, $$\tfrac{0.091}{0.01} = 9.1$$. The gap is close to 9.2 km times the side s. It shrinks in proportion to s.

The reason: the gap is the pixels that hold a part without being inside, that is the pixels that the edge passes through. The edge is a line of a fixed length. A line of the length P passes through a number of pixels that is proportional to $$\tfrac{P}{s}$$. Each has the area s². So the gap is proportional to $$\tfrac{P}{s} \cdot s^2 = P\,s$$. (The factor is not exactly 1. A slanting line cuts more pixels than a level one of the same length. So the 9.2 km are more than the length of the edge, which is about 7.4 km.) For a gap of 0.01 km², s must be about $$\tfrac{0.01}{9.1} = 0.0011$$ km, a pixel of about 1 m.

(c) Every lower bound is below every upper bound, because the pixels inside are part of the scar and the scar is part of the pixels that hold it. So the lower bounds, from all grids, have an upper bound, and by the least upper bound property they have a supremum. In the same way the upper bounds have an infimum. Because the gap goes to 0, the two are one number. That number is the area. The best image puts it between 3.721 and 3.812 km².

(d) The gap is the number of edge pixels times s². With $$s^{-1.5}$$ pixels it is proportional to $$s^{0.5}$$. It still goes to 0, more slowly: a pixel a hundred times smaller narrows the gap only tenfold. With $$s^{-2}$$ pixels the gap is proportional to $$s^0$$. It does not shrink at all, the lower and the upper bounds stay apart, and such a scar has no area in this sense. It is the coast of lesson 8.9 once more: whether a set has a length or an area is a question about how its edge behaves under refinement.

**Check.** The scar is roughly an oval of 3.0 km by 1.6 km. An ellipse with these axes has the area $$\pi \cdot 1.5 \cdot 0.8 = 3.77$$ km², inside the bounds of all three images. ✓

**Answer:** (a) 2.750 to 5.125, 3.634 to 3.910 and 3.721 to 3.812 km². (b) The gap is about 9.2 km times the side of the pixel, because the number of edge pixels is proportional to $$\tfrac{1}{s}$$, and a pixel of about 1 m would be needed. (c) The supremum of the lower bounds, which equals the infimum of the upper bounds. (d) Like $$s^{0.5}$$ the gap still closes, slowly. Like $$s^{0}$$ it never closes, and there is no area.

</details>

**23.** A student hands in this proof.

> Claim. Every continuous function on the interval $$0 < x \le 1$$ is bounded.
>
> Proof. (1) Suppose f is not bounded. Then for every n there is a place $$x_n$$ in the interval with $$\lvert f(x_n) \rvert > n$$. (2) The places $$x_n$$ lie between 0 and 1, so by the Bolzano-Weierstrass theorem a subsequence of them converges to a number c. (3) The number c lies in the interval. (4) Since f is continuous at c, the values of f along the subsequence converge to f(c). (5) But these values are larger than n for larger and larger n. They cannot converge. So f is bounded.

- (a) The claim is false. Give a function that shows it.
- (b) Which step of the proof is wrong? Follow your function through the proof and say what happens at that step.
- (c) Change the claim in two different ways so that the proof becomes correct.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The proof is the first move of the extreme value theorem in lesson 8.9, copied to an interval that lacks an end. The table of conditions in that lesson says which line has to fail.

(a) $$f(x) = \tfrac1x$$. It is continuous at every x of the interval, and it passes every bound as x goes to 0.

(b) Step (3). The limit of a sequence in the interval lies between 0 and 1 with both ends included, because limits keep "at most" and "at least". They do not keep "greater than". For $$f(x) = \tfrac1x$$ the places can be $$x_n = \tfrac{1}{n+1}$$, with $$f(x_n) = n + 1 > n$$. They converge to c = 0, which is not in the interval. Step (4) then has nothing to stand on: f is not continuous at 0, it is not even defined there.

Steps (1), (2) and (5) are sound. The proof fails at the one place where it used a property that the interval does not have.

(c) *First way.* Take the closed interval $$0 \le x \le 1$$. Then c lies in the interval, f is continuous at c, and the proof is that of lesson 8.9.

*Second way.* Keep the interval and add a condition: f has a limit as x goes to 0 from the right. Give f that limit as its value at 0. The extended function is continuous on the closed interval, so it is bounded there, and f is the same function without one place.

**Check.** The second way must exclude the function of (a), and it does: $$\tfrac1x$$ has no limit at 0 from the right. ✓

**Answer:** (a) $$f(x) = \tfrac1x$$. (b) Step (3): the limit c can be 0, which is outside the interval. (c) Close the interval, or demand that f has a limit at 0 from the right.

</details>

**24.** One model for the readers of a news article says that t hours after it appears, new readers arrive at the rate

$$v(t) = 4{,}000\; t \cdot 2^{-t} \quad\text{readers an hour}$$

- (a) What happens to the rate in the long run?
- (b) Show that there is a moment at which the rate is highest, before you look for it.
- (c) Compute v at t = 1.3, 1.4, 1.45 and 1.5. What does this table show, and what can it not prove?
- (d) From which time on is the rate below 1 reader an hour for good? Find the time to within two minutes, and justify the words "for good".

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A power times a falling exponential: a contest of orders (lesson 8.6). "There is a highest" on a stretch that never ends: box it first (lesson 8.9). "From which time on" is a zero to be caught by halving (lesson 8.7), with a reason why the function does not come back.

(a) $$\tfrac{t}{2^t}$$ goes to 0, because every exponential with a base above 1 beats every power. The rate goes to 0.

(b) A value that is reached: v(1) = 2,000. Now a bound for late times. From $$e^u \ge 1 + u$$ (lesson 8.6), used on half the exponent:

$$2^t = e^{t \ln 2} = \left(e^{\,t \ln 2 / 2}\right)^2 \ge \left(\frac{t \ln 2}{2}\right)^2 = 0.1201\,t^2$$

So $$v(t) \le \tfrac{4{,}000\,t}{0.1201\,t^2}$$, which is at most $$\tfrac{33{,}310}{t}$$ and so below 2,000 for all t from 17 on. On the closed interval from 0 to 17 the rate is continuous, so it has a largest value there. That value is at least 2,000, and everything later is below 2,000. So it is the largest value overall.

(c)

| t in hours | 1.3 | 1.4 | 1.45 | 1.5 |
| --- | --- | --- | --- | --- |
| v(t) | 2,111.9 | 2,122.0 | 2,122.9 | 2,121.3 |

The table shows a rate that climbs to about 2,123 readers an hour and turns down again between 1.4 and 1.5 hours, about an hour and 27 minutes after the article appears. It proves that the highest rate is at least 2,122.9, because that value is reached. It cannot prove that nothing higher lies between two rows or far from them. For that you need an argument about all t, like the one in (d). Stage 9 finds the place exactly.

(d) v(15) = 1.83 and v(16) = 0.977. Halving: v(15.5) = 1.338, v(15.75) = 1.143, v(15.875) = 1.057, v(15.9375) = 1.016, v(15.96875) = 0.996. The rate passes 1 between 15.94 and 15.97 hours, that is about 15 hours and 57 minutes after the article appears.

"For good" needs the rate to fall from there on. Compare the rates at t and at a later time t + s:

$$\begin{aligned} \frac{v(t + s)}{v(t)} &= \left(1 + \frac{s}{t}\right) 2^{-s} \\[4pt] &\le e^{\,s/t} \cdot e^{-s \ln 2} \\[4pt] &= e^{\,s\left(\frac1t - \ln 2\right)} \end{aligned}$$

by the same inequality $$1 + u \le e^u$$. The exponent is negative as soon as $$\tfrac1t < \ln 2$$, that is for t above 1.443. So from 1.443 hours on, every later rate is smaller. Once the rate is below 1, it stays below 1.

**Check.** The falling proved in (d) agrees with the table of (c): from 1.45 to 1.5 the rate goes down. And the bound of (b) is generous, as bounds for a box may be: v(17) is 0.52, far below 2,000. ✓

**Answer:** (a) It goes to 0. (b) v(1) = 2,000, and $$v(t) \le \tfrac{33{,}310}{t}$$ is below that from t = 17 on, so the largest value on the closed interval from 0 to 17 is the largest overall. (c) About 2,123 readers an hour near 1.45 hours. The table proves "at least 2,122.9" and nothing about what lies between its rows. (d) From about 15.96 hours on, because the rate falls for all t above 1.443.

</details>

## After the twenty-four

Mark each problem: the answer agrees, and you could defend every step. Then sort your misses.

- **You calculated with a form.** Problems 6, 10 and 13. "Infinity minus infinity", "0 over 0" and "1 to the power infinity" are names for work that has not been done yet. Step 6 of [lesson 8.3](/math/limits-and-continuity/computing-limits/) and Step 5 of [lesson 8.4](/math/limits-and-continuity/limits-at-infinity-and-infinite-limits/) are the places to read again.
- **You trusted a test on neighbours.** Problems 9 and 20. That two values in a row agree bounds the last step. What it is worth depends on the factor by which the steps shrink: Step 5 of [lesson 8.9](/math/limits-and-continuity/what-the-real-numbers-guarantee/).
- **You took a ceiling for a top, or "approaches" for "never reaches".** Problems 12, 17 and 23. Whether a best value exists, and whether a limit is reached, are separate questions with separate answers: Steps 1 and 6 of lesson 8.9.
- **You stopped at "at least one".** Problems 7, 16 and 19. A change of sign promises a zero and does not count the zeros, and no change of sign promises nothing: Step 4 of [lesson 8.7](/math/limits-and-continuity/continuity-and-the-intermediate-value-theorem/).
- **You did not ask what the answer depends on.** Problems 3, 4, 8, 15 and 21. A δ that depends on the place, a ramp whose width must fit the time step, a shortcut that depends on n x² and not on x, a long run that begins at $$10^{17}$$: Step 7 of [lesson 8.8](/math/limits-and-continuity/the-exact-definition/) and Step 2 of [lesson 8.6](/math/limits-and-continuity/orders-of-growth/).
- **You believed the machine or the data.** Problems 5, 14, 19 and 22, and the last part of problem 20. Ask what was rounded away, what was assumed between two readings, and what the instrument does: the four habits of [lesson 8.2](/math/limits-and-continuity/limits-from-tables-and-graphs/).
- **You answered the question that was put and missed the one behind it.** Problems 1, 10 and 18. A flood that is expected once in a hundred years, rings that get thinner, an album that is 90% full: each wording invites a wrong picture, and the limit corrects it.

<details class="check" markdown="1">
<summary>Which lessons each problem draws on</summary>

| Problems | Lesson |
| --- | --- |
| 2, 5, 22 | [Two Questions Algebra Cannot Answer](/math/limits-and-continuity/two-questions-algebra-cannot-answer/) |
| 4, 14, 19 | [Limits from Tables and Graphs](/math/limits-and-continuity/limits-from-tables-and-graphs/) |
| 2, 6, 10, 13, 14 | [Computing Limits](/math/limits-and-continuity/computing-limits/) |
| 2, 6, 10, 13, 17 | [Limits at Infinity and Infinite Limits](/math/limits-and-continuity/limits-at-infinity-and-infinite-limits/) |
| 1, 4, 13, 18, 20, 21 | [Limits of Sequences](/math/limits-and-continuity/limits-of-sequences/) |
| 3, 9, 10, 18, 21, 24 | [Orders of Growth](/math/limits-and-continuity/orders-of-growth/) |
| 7, 15, 16, 19, 20, 24 | [Continuity and the Intermediate Value Theorem](/math/limits-and-continuity/continuity-and-the-intermediate-value-theorem/) |
| 8, 11, 15, 17 | [The Exact Definition](/math/limits-and-continuity/the-exact-definition/) |
| 9, 12, 16, 22, 23, 24 | [What the Real Numbers Guarantee](/math/limits-and-continuity/what-the-real-numbers-guarantee/) |

</details>

With 19 or more right you are ready for the [paper lab](/math/limits-and-continuity/paper-lab/) of this stage.
