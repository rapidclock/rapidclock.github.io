---
title: "What the Real Numbers Guarantee"
description: "Values can close in on a number that is not among them, and among the fractions they can close in on nothing at all. You learn to tell a largest value from a least upper bound, to state the one property that makes the real numbers a line without gaps, and to use what follows from it: a rising sequence under a ceiling has a limit, a bounded sequence has a part that settles, a test for convergence that does not need the limit, and a continuous function on a closed interval reaches its largest and smallest value. You also learn to check, before you search for a best value, that there is one."
level: Intermediate
time: 3 h
math: true
prereqs:
  - /math/limits-and-continuity/limits-of-sequences/
  - /math/limits-and-continuity/continuity-and-the-intermediate-value-theorem/
  - /math/limits-and-continuity/the-exact-definition/
  - /math/reading-and-reasoning/contradiction-and-contrapositive/
  - /math/advanced-algebra/inequalities-as-tools/
next:
  - /math/limits-and-continuity/mixed-practice/
---

## The problem

A gas company plans a pipeline from a pumping station A to a harbour terminal B. The two lie 10 km apart on flat land. Exactly halfway between them is a protected wetland, a circle with a radius of 3 km. The permit has one sentence about it:

> "The pipe must run outside the reserve. The boundary line belongs to the reserve."

A kilometre of pipe costs 1.8 million, so the company asks its planning program for the shortest permitted route.

Without the second sentence of the permit the answer would be a piece of geometry. Pull a string tight from A to B around the circle. It runs straight until it touches the circle, follows the boundary, and runs straight to B. The straight pieces are tangents. A tangent from A meets the radius at a right angle, and A is 5 km from the centre, so by Pythagoras each straight piece is $$\sqrt{5^2 - 3^2} = 4$$ km long. The angle at the centre between the direction to A and the touching point has the cosine $$\tfrac35$$, which makes it 0.9273 radians. The same angle lies on the side of B. Of the half turn π from A to B that leaves $$\pi - 2 \cdot 0.9273 = 1.2870$$ radians for the piece along the boundary, and its length is $$3 \cdot 1.2870 = 3.861$$ km. Together:

$$4 + 3.861 + 4 = 11.861 \text{ km}$$

That route touches the boundary, and the boundary belongs to the reserve. So the program keeps a clearance. With a clearance of d the tight string runs around a circle of the radius 3 + d, and the same calculation gives its length. Here is what the program reports.

| clearance | 100 m | 10 m | 1 m | 1 mm |
| --- | --- | --- | --- | --- |
| longer than 11.861 km by | 131.2 m | 12.9 m | 1.29 m | 1.3 mm |

Every metre of clearance costs about 1.29 metres of pipe, which is 2,300 in money. So the program tries a smaller clearance, finds a shorter route, and tries a smaller one still. On its own it would never finish. In the end it stops only because it has reached its limit of 100 rounds, and what it prints depends on that limit and on nothing in the problem.

The program is not broken. It was asked for something that is not there. **There is no shortest permitted route.** For every permitted route there is a shorter one that is permitted too. And yet the lengths do not fall without end. None of them is below 11.861 km. That number is not the length of any permitted route. It is the number that the lengths close in on from above.

{% include figure.html name="lub-route" caption="The reserve between the station A and the terminal B. The tight route touches the boundary and is not permitted. Every permitted route keeps a clearance and is longer, and a smaller clearance always gives a shorter one." %}

This stage has been closing in on numbers since its first lesson. Tables closed in on limits. The sequence $$\left(1 + \tfrac1n\right)^n$$ rose towards e. Halving closed in on a solution of tan x = x. Each time it was taken for granted that there is a number at the place where the values pile up. Lesson 8.5 said so in a theorem and did not prove it. Lesson 8.7 built the intermediate value theorem on that theorem. Lesson 8.8 promised a test for convergence that does not need the limit, and one δ that serves a whole interval. Lesson 7.10 assumed that a landscape has a lowest point. All of these debts are due here, and they are all the same debt.

Two different things can go wrong when values close in on something. The place may be missing from the set you are allowed to choose from. That is the pipeline: the number 11.861 is there, and no permitted route has that length. Or the place may be missing from the number line itself. With real numbers that cannot happen. With fractions it happens all the time, and that is the whole difference between the two kinds of number.

**When values close in on something, what guarantees that the something exists, and when is it one of the values?**

## Building the idea

### Step 1: A ceiling is not a top

Take a set S of numbers. Lesson 5.10 called a number c an upper bound of S if no member of S is above it: $$x \le c$$ for every x in S. This lesson also says ceiling, as lesson 8.5 did. A lower bound, or floor, is the same thing from below.

The largest member of a set is called its **maximum**. It is a ceiling that belongs to the set. Not every set with a ceiling has one. Lesson 2.2 gave the standard example: the set of all x with x < 5. Every number from 5 on is a ceiling. No member is the largest, because between any member and 5 there is another member. But among the ceilings one stands out. It is 5, the lowest of them.

> The **least upper bound** of a set S is the number s with two properties: s is an upper bound of S, and no number below s is an upper bound of S.

Papers call it the **supremum** of S and write sup S. The mirror image is the **greatest lower bound**, or **infimum**, written inf S: a lower bound such that no number above it is a lower bound. The smallest member of a set, if there is one, is its **minimum**.

If a set has a maximum, the maximum is also its least upper bound. The two words part ways only when the set has no largest member. Then the supremum is a number just outside the set, and papers say that it is not attained, or not reached.

| the set | its upper bounds | sup | max |
| --- | --- | --- | --- |
| all x with $$0 \le x \le 1$$ | every number from 1 on | 1 | 1 |
| all x with 0 < x < 1 | every number from 1 on | 1 | none |
| $$\tfrac12, \tfrac23, \tfrac34, \tfrac45, \dots$$ | every number from 1 on | 1 | none |
| 3, 1, 4, 1, 5 | every number from 5 on | 5 | 5 |
| 1, 2, 3, 4, … | none | none | none |

The lengths of the permitted pipeline routes are a sixth example, seen from below. Their lower bounds are all the numbers up to 11.861. The infimum is 11.861, and there is no minimum.

A set with finitely many members, and at least one, always has a maximum and a minimum: compare the members one by one and keep the best so far. Only a set with endlessly many members can have a ceiling and no top. That is why "the best" is never in doubt when you choose among five offers, and why it can fail to exist when you choose among all clearances.

{% include figure.html name="lub-ceiling" caption="Two sets on the number line with the same upper bounds. The first contains its right end, which is its maximum. The second does not, so it has no maximum. In both cases the least upper bound is 1." %}

**A test for the supremum.** The definition has a second form that is easier to work with, and it has the shape of the sentences of lesson 8.8. A number s is the supremum of S exactly when

- no member of S is above s, and
- for every ε > 0 some member of S is above s − ε.

The second line says that the ceiling cannot be lowered by any amount, however small, without a member poking through. It is a game again. The doubter names ε, and you must show a member above s − ε.

Try it on the third set of the table, whose members are $$\tfrac{n}{n+1}$$. Every member is below 1. For the second line you need $$\tfrac{n}{n+1} > 1 - \varepsilon$$. Since $$1 - \tfrac{n}{n+1} = \tfrac{1}{n+1}$$, that is $$\tfrac{1}{n+1} < \varepsilon$$, which holds for every n above $$\tfrac1\varepsilon - 1$$. Against ε = 0.01 the member with n = 100 wins: $$\tfrac{100}{101} = 0.9901$$. So the supremum is 1.

**For functions.** The supremum of a function on a set of inputs is the supremum of its values there. Take $$f(x) = \tfrac{x}{1 + x}$$ for $$x \ge 0$$. Its values start at 0 and rise towards 1 without reaching it, because the top is always smaller than the bottom. So the infimum is 0, and it is a minimum, reached at x = 0. The supremum is 1, and it is not reached. Write max and min only for values that are reached.

**Three rules.** They are used in papers without comment.

- **More candidates can only help.** If every member of A is a member of B, then $$\sup A \le \sup B$$ and $$\inf A \ge \inf B$$. For the pipeline: forbidding more ground can only make the shortest route longer, and dropping a rule can only make it shorter. Without the reserve the best route is the straight line of 10 km. So 10 km is a lower bound for every route under every set of rules, however complicated. This is how lower bounds are found in practice. Drop the rule that makes the problem hard, solve the easy problem that is left, and you have a number that no solution of the hard problem can beat. Papers call the easy problem a relaxation.
- **A bound for all members is a bound for the supremum.** If $$x \le c$$ for every member, then $$\sup S \le c$$. Note the "at most". Every member of the second set in the table is below 1, and the supremum is 1, not below 1. A strict inequality can be lost, exactly as with limits in lesson 8.5.
- **Tops need not occur together.** For two functions on the same set, $$\sup (f + g) \le \sup f + \sup g$$, and the two sides can differ. Both sin t and cos t have the supremum 1. Their sum is $$\sqrt2 \sin\!\left(t + \tfrac\pi4\right)$$ by lesson 6.11, and its supremum is $$\sqrt2 = 1.414$$, not 2. Lesson 5.10 said it for bounds in general: a bound built from pieces takes the worst case of every piece, and the worst cases need not occur together.

**When the difference matters.** For a guarantee, a supremum is all you need. "The error is at most 0.01" is as useful when the worst case is only approached as when it is reached. For a choice, you need a maximum or a minimum, because you have to build the thing you chose. The planning program had to choose, and all there was to find was an infimum.

Lesson 8.6 read a paper by Jack Edmonds that defines the cost of an algorithm as "the least upper bound" of its cost over all problems of one size. There are only finitely many graphs with n vertices, so that set of costs is finite, and its least upper bound is a maximum: the worst case. The careful phrase costs nothing there. It starts to matter when the problems of one size are endlessly many.

### Step 2: The guarantee

In every example so far, a set with a ceiling had a least ceiling. Is that always so? For real numbers it is, and all of calculus stands on this one sentence.

> **The least upper bound property.** Every set of real numbers that has at least one member and at least one upper bound has a least upper bound, and that least upper bound is a real number.

Papers also say that the real numbers are **complete**. The mirror statement follows by putting a minus sign in front of every member: a set that has a member and a lower bound has a greatest lower bound.

The two conditions are needed. For a set without members every number is an upper bound, and there is no least one. A set without any upper bound, like 1, 2, 3 and so on, has no least one either.

Read the sentence for what it promises and for what it does not. It promises that at the place where a set piles up against its ceilings there is a number. It does not promise that this number belongs to the set. The pipeline shows the difference: the infimum 11.861 exists, and no route has it. Whether a supremum exists is a question about the number line. Whether it is reached is a question about the set.

**A line that lacks the property.** That this is a real property and not a matter of course shows on the fractions. Imagine for a moment that fractions were all the numbers there are. Let S be the set of all positive fractions x with $$x^2 < 2$$. It has members, such as 1 and 1.4. It has upper bounds, such as 2 and 1.5. If it had a least upper bound among the fractions, some fraction would sit exactly at the place where S ends. A formula from Richard Dedekind's essay of 1872, which the paper section reads, shows that no fraction does. From any positive number x make

$$y = \frac{x\,(x^2 + 6)}{3x^2 + 2}$$

A direct calculation, which problem 12 asks you to do, gives two identities:

$$y - x = \frac{2x\,(2 - x^2)}{3x^2 + 2} \qquad\qquad y^2 - 2 = \frac{(x^2 - 2)^3}{(3x^2 + 2)^2}$$

Now read them. If x is a fraction, so is y. If $$x^2 < 2$$, the first identity says y > x and the second says $$y^2 < 2$$. So y is a member of S that is larger than x, and x was not the largest. If $$x^2 > 2$$, the first identity says y < x and the second says $$y^2 > 2$$. So y is an upper bound of S that is lower than x, and x was not the least. And no fraction has $$x^2 = 2$$ (lesson 2.7). Every positive fraction is therefore either a member that can be beaten or a ceiling that can be lowered.

| start | first step | second step |
| --- | --- | --- |
| member 1 | $$\tfrac75 = 1.4$$ | $$\tfrac{1393}{985} = 1.4142132$$ |
| ceiling $$\tfrac32$$ | $$\tfrac{99}{70} = 1.4142857$$ | $$\tfrac{3880899}{2744210} = 1.4142135624$$ |

The members rise, the ceilings fall, and among the fractions there is nothing between them. The line of fractions has a gap there.

{% include figure.html name="lub-gap" caption="Fractions whose square is below 2 and fractions whose square is above 2, on a stretch of the line that is enlarged twice. The members rise and the ceilings fall. Among the fractions no number separates the two groups. On the real line exactly one does." %}

**The same place on the real line.** Now take all positive real numbers x with $$x^2 < 2$$. The property hands you a number: s, the least upper bound of this set. Its square is exactly 2, and the same formula shows it. If $$s^2$$ were below 2, then y made from s would be a member above s, and s would not be an upper bound. If $$s^2$$ were above 2, then y made from s would be an upper bound below s, and s would not be the least. So $$s^2 = 2$$. The guarantee has produced $$\sqrt2$$, where the fractions had a gap.

**Where the guarantee comes from.** It cannot be proved from the rules of arithmetic and of "less than" that you have used since Stage 1. The fractions obey every one of those rules, and they fail the property. It is a further property of the real numbers, and it is the one that makes them what they are. There are two ways to stand on it. You can take it as a basic law, one that is stated and not derived. Or you can build the real numbers out of fractions in such a way that the property can be proved, which is what Dedekind did.

You have relied on it since you first wrote down a decimal that does not end. The decimal 1.41421356… is a list of fractions: 1, 1.4, 1.41, 1.414 and so on. The list rises and stays below 2. What the decimal names is the least upper bound of that list. The property says that every unending decimal names a number, whether or not its digits follow a pattern. Lesson 5.4 found by a geometric series that 0.999… is 1. In today's words: the least upper bound of 0.9, 0.99, 0.999 and so on is 1.

**Is the world like this?** The property is about the numbers we calculate with. It is not a claim about space, time or matter. No measurement can tell a line of fractions from a line of real numbers, because every measurement has a tolerance, and within any tolerance of a real number there is a fraction. The real numbers are chosen because searches end in them. A limit, a solution or a best value that is closed in on exists as a number. Then it can be named, calculated with and approximated.

A computer is on the other side of that divide. It has finitely many numbers, and all of them are fractions. So there is no machine number whose square is 2. The nearest one is 1.4142135623730951, with the square 2.0000000000000004. Its neighbour below has the square 1.9999999999999996. A program that tests `x * x == 2` waits for a number that its machine does not have. What a program can deliver is never the number that a theorem of this lesson promises. It is a neighbour within a tolerance, and the tolerance has to be chosen by you.

### Step 3: What rises under a ceiling arrives

Here is the proof that lesson 8.5 owed.

> **The monotone convergence theorem.** A sequence that rises and has an upper bound converges, and its limit is the least upper bound of its terms.

Let the sequence be $$a_n$$. The set of its terms has members and has an upper bound. So it has a least upper bound, s. That is the guarantee, and it is the only place where it is used.

Now show that s is the limit. The doubter names ε > 0. The number s − ε is below s, so it is not an upper bound. Hence some term is above it: $$a_N > s - \varepsilon$$. The sequence rises, so every later term is at least as large: $$a_n \ge a_N > s - \varepsilon$$ for all n from N on. And no term is above s. Together:

$$s - \varepsilon < a_n \le s \qquad\text{for every } n \ge N$$

So $$\lvert a_n - s \rvert < \varepsilon$$ from N on, which is the sentence of lesson 8.8.

{% include figure.html name="lub-rise" caption="A rising sequence under its least upper bound s. The line at s minus ε is not an upper bound, so one term lies above it. Because the sequence rises, all later terms lie above it too, and none is above s." %}

Every part of the theorem was used once. The ceiling gave s. That s is the least ceiling gave the term $$a_N$$. Rising carried the inequality to all later terms. A falling sequence with a lower bound converges to the greatest lower bound of its terms, by the mirror of the same three sentences.

A rising sequence without an upper bound has a fate that is just as definite. Take any bound B. It is not an upper bound, so some term is above it, and then so are all later terms. That is the sentence for "goes to infinity" from lesson 8.8. So a rising sequence has two possible fates and no third: it converges, or it goes to infinity. It cannot wander.

**What is now settled.** The number e of lesson 8.5 exists. The decimals of Step 2 name numbers. And the halving of lesson 8.7 ends at a number, by the following consequence.

> **Nested intervals.** Let closed intervals $$[a_1, b_1], [a_2, b_2], [a_3, b_3], \dots$$ lie each inside the one before, and let their lengths $$b_n - a_n$$ go to 0. Then exactly one number lies in all of them.

The left ends rise, and $$b_1$$ is an upper bound for them. So they converge to their least upper bound, c. The right ends are $$b_n = a_n + (b_n - a_n)$$, and they go to c + 0. Is c in every interval? It is an upper bound of the left ends, so $$a_n \le c$$. And every right end $$b_m$$ is an upper bound of all the left ends, because the intervals are nested. A bound for all members is a bound for the supremum, so $$c \le b_m$$. A second number in all the intervals would be at most $$b_n - a_n$$ away from c for every n, and so it would be c.

Every condition earns its place. If the lengths do not go to 0, more than one number can be left: the closed intervals from 0 to $$1 + \tfrac1n$$ all contain every number from 0 to 1. The open intervals from 0 to $$\tfrac1n$$, ends not included, are nested, and their lengths go to 0. No number lies in all of them: 0 is left out of each, and every positive number is thrown out as soon as $$\tfrac1n$$ falls below it. And among the fractions the closed intervals that halving builds for $$x^2 - 2$$ have no fraction in common.

**What the theorem does not give.** It is an existence theorem, like the intermediate value theorem, and it is silent in the same places.

- It does not give the value of the limit. It gives only that the limit is at most every upper bound you know.
- An upper bound that you proved is not the limit. Lesson 8.5 proved that $$\left(1 + \tfrac1n\right)^n$$ stays below 3, and the limit is 2.718.
- It says nothing about speed. The sums $$1 + \tfrac14 + \tfrac19 + \dots + \tfrac1{n^2}$$ of lesson 8.5 rise and stay below 2, and after a million terms they are still about a millionth short of their limit.
- It needs both conditions. The sequence 1, 2, 3 and so on rises and has no ceiling. The sequence 1, −1, 1, −1 has a ceiling and does not rise.

### Step 4: A bounded sequence cannot get away entirely

Most sequences neither rise nor fall. The sequence 1, −1, 1, −1 is bounded and has no limit. So is sin n, by lesson 8.5. So is the midge population of lesson 8.5 at the rate 3.2, which flips between two levels for ever. A bounded sequence may fail to converge. But it cannot fail completely.

> **The Bolzano-Weierstrass theorem.** Every bounded sequence has a subsequence that converges.

A subsequence, in the words of lesson 8.5, is endlessly many of the terms, kept in their order. The proof is a hunt by halving, like the one in lesson 8.7.

All terms lie in some interval $$[a, b]$$. Cut it in the middle. The sequence has endlessly many terms, and each lies in the left half or in the right half. If each half held only finitely many terms, there would be finitely many in all. So at least one half holds terms for endlessly many indices n. Keep that half, and keep the left one if both qualify. Cut again, and keep a half that holds endlessly many terms. And so on.

The kept intervals are closed, nested, and their lengths $$\tfrac{b - a}{2^k}$$ go to 0. By Step 3 exactly one number c lies in all of them.

Now pick the subsequence. Choose a term in the first kept interval. Choose a later term in the second. That is possible because the second interval holds terms for endlessly many indices, so it holds one with a larger index than any you name. Go on like this. The k-th chosen term and the number c both lie in the k-th interval, so they are at most $$\tfrac{b - a}{2^k}$$ apart. The chosen terms converge to c.

{% include figure.html name="lub-halving" caption="The first 300 terms of sin n as marks on the line from −1 to 1, and four rounds of halving. Each round keeps a half that holds endlessly many terms. The kept intervals close in on one number, and a subsequence goes to it." %}

For 1, −1, 1, −1 the hunt ends at −1, and the subsequence is the terms with even index. For sin n the marks in the figure suggest that every stretch of the line from −1 to 1, however short, holds endlessly many terms. That is true, and its proof is not part of this lesson. Granting it, the hunt keeps the left half every time and ends at −1. Nobody can write the subsequence as a formula, and still the theorem says there is one. A few terms show what it might look like. The fractions $$\tfrac{22}{7}$$ and $$\tfrac{355}{113}$$ are close to π, so 22 is close to 7π and 355 is close to 113π, and the sine is small there: sin 22 = −0.00885 and sin 355 = −0.00003. Other indices head for the top: sin 8 = 0.989, sin 33 = 0.99991, sin 366 = 0.99999.

**What the theorem does not say.** It does not say which subsequence, and it does not give the limit. Different subsequences may have different limits, as −1 and 1 show. And it needs the bound: every subsequence of 1, 2, 3 and so on goes to infinity.

One detail will matter in Step 6. The limit c lies in the closed interval $$[a, b]$$ in which the terms lie, because limits keep "at most". If the terms come from a set that lacks one of its ends, the limit can fall out of the set. The numbers $$\tfrac1n$$ all lie in the stretch $$0 < x \le 1$$, and their limit 0 does not.

In plain words the theorem says that endlessly many points cannot all keep apart in a stretch of finite length. Somewhere they crowd together. That is the engine behind the next two steps.

### Step 5: A test that does not need the limit

The balance of lesson 8.8 froze its display when two readings in a row agreed to 0.01 grams. The definition of a limit asks for something else: that all readings from some time on are within ε of L. But the definition cannot be used as a test by anyone who does not know L yet, and that is the usual situation. There is a sentence that speaks only about the terms themselves.

> A sequence is a **Cauchy sequence** if for every ε > 0 there is an index N such that $$\lvert a_m - a_n \rvert < \varepsilon$$ for all m and n from N on.

From N on, all terms are within ε of each other. All of them, each with each, and not only neighbours.

> **The Cauchy criterion.** A sequence of real numbers converges exactly when it is a Cauchy sequence.

One direction is short. If the terms are within $$\tfrac\varepsilon2$$ of L from N on, then any two of them are within ε of each other, by the triangle inequality. The other direction is the valuable one, and it needs the guarantee. Among the fractions it is false: in the list 1, 1.4, 1.41, 1.414 and so on, 1.4 is within 0.1 of all later terms, 1.41 within 0.01 and 1.414 within 0.001, and no fraction is the limit. The proof for real numbers is in the next section. Its idea takes three lines. A Cauchy sequence is bounded. So by Step 4 a subsequence converges, to some L. And terms that stay close to each other must all go where some of them go.

**The trap of the neighbours.** If a sequence converges, neighbouring terms get close: $$a_{n+1} - a_n$$ goes to 0. The converse is false, and this is the mistake of the balance in its purest form.

- Take $$a_n = \sqrt n$$. With the partner of the root from lesson 8.3, the step from one term to the next is $$\sqrt{n+1} - \sqrt{n} = \tfrac{1}{\sqrt{n+1} + \sqrt{n}}$$. At n = 1,000,000 that is 0.0005. The steps go to 0, and the sequence goes to infinity.
- Take the sums $$H_n = 1 + \tfrac12 + \tfrac13 + \dots + \tfrac1n$$ of lesson 8.5. The step from $$H_n$$ to $$H_{n+1}$$ is $$\tfrac1{n+1}$$. But from $$H_n$$ to $$H_{2n}$$ the sum gains n terms that are each at least $$\tfrac1{2n}$$, so it gains at least $$\tfrac12$$. However far out you are, there are two terms that differ by a half. Against ε = 0.5 no N works. The sums are not a Cauchy sequence, and they do not converge. Problem 9 of lesson 8.5 showed what happens to a program that stops them by the size of the next term.

{% include figure.html name="lub-cauchy" caption="Two sequences whose neighbouring terms get closer and closer. On the left the square roots: the steps shrink and the terms climb without end. On the right a sequence whose later terms all fit into narrower and narrower tubes. Only the second is a Cauchy sequence." %}

**A test that can be used.** The Cauchy sentence speaks about all pairs of later terms. No program can look at all of them, because most have not been computed yet. What makes the sentence usable is a rule that bounds all later steps at once. The most common one is geometric.

> If each step is at most q times the step before, with a fixed q below 1, then the sequence converges, and from any term the rest of the way to the limit is at most $$\tfrac{q}{1 - q}$$ times the last step:
>
> $$\lvert L - a_n \rvert \le \frac{q}{1 - q}\, \lvert a_n - a_{n-1} \rvert$$

Call the last step g. The next steps are at most qg, then $$q^2 g$$, then $$q^3 g$$. However many of them you add, the total is below the geometric series $$qg + q^2 g + q^3 g + \dots = \tfrac{q}{1 - q}\, g$$ of lesson 5.4. So all later terms stay within that distance of $$a_n$$. That makes the sequence a Cauchy sequence, because the bound shrinks with g. And the limit, which the later terms go to, is within the same distance.

| each step is at most this times the one before | 0.5 | 0.9 | 0.99 | 0.999 |
| --- | --- | --- | --- | --- |
| the rest of the way is at most this times the last step | 1 | 9 | 99 | 999 |

This table is the practical content of the step. A program that stops "when the value no longer changes by more than the tolerance" has an error of up to $$\tfrac{q}{1 - q}$$ tolerances. With quick convergence, q = 0.5, that is one tolerance, and the test is honest. With slow convergence, q = 0.99, the answer may be wrong by 99 tolerances while the program reports success. Example 2 shows a laboratory that walked into this.

And one sentence of caution that no rule removes. **Finitely many terms never prove convergence.** Lesson 8.8 said that no list of tolerances proves a limit. In the same way no list of terms does. What proves it is knowledge about all later steps: a factor q, a bound from a model, a theorem. If you have no such knowledge, a stopping test is a hope.

### Step 6: On a closed interval the best value is reached

Now the question of the pipeline in general. When does a function have a largest value, not just a least upper bound?

> **The extreme value theorem.** A function that is continuous on a closed interval $$[a, b]$$ has a largest and a smallest value there. There are places c and d in $$[a, b]$$ with $$f(d) \le f(x) \le f(c)$$ for every x in $$[a, b]$$.

The theorem asks for three things: the interval has both its ends, the interval does not run off to infinity, and the function has no break. Take away any one, and there is a function without a largest value.

- **An end is missing.** On 0 < x < 1 the function f(x) = x has the supremum 1 and never reaches it. Worse, $$f(x) = \tfrac1x$$ on $$0 < x \le 1$$ has no upper bound at all.
- **The interval does not end.** On $$x \ge 0$$ the function $$\tfrac{x}{1 + x}$$ of Step 1 has the supremum 1 and never reaches it.
- **A break.** On $$0 \le x \le 1$$ let f(x) = x for x below 1, and f(1) = 0. The values climb towards 1, and at the one place where 1 would be reached the function is somewhere else.

{% include figure.html name="lub-fail" caption="Three ways to have no largest value. An end of the interval is missing. The interval runs on for ever. The function has a break at the place where the top would be. In each case the values have the least upper bound 1 and never reach it." %}

**Why the theorem is true.** The proof is a method in three moves, and the method is worth more than the theorem, because it works far beyond intervals.

*First, the values have a ceiling.* Suppose they had none. Then for every n there would be a place $$x_n$$ in $$[a, b]$$ with $$f(x_n) > n$$. The places form a bounded sequence. By Step 4 a subsequence of them converges, to some c. Because the interval is closed, c lies in it. Because f is continuous at c, the values along the subsequence go to f(c), which is a number (problem 13 of lesson 8.8). But those values are above n for larger and larger n. They cannot settle on a number. So there is a ceiling.

*Second, the least ceiling is reached.* By the guarantee the values have a least upper bound, M. By the test of Step 1, for every n there is a place $$x_n$$ whose value is above $$M - \tfrac1n$$. These are better and better candidates. Again a subsequence of the places converges to some c in $$[a, b]$$, and again the values along it go to f(c). Those values are squeezed between $$M - \tfrac1n$$ and M, so their limit is M. Hence f(c) = M. The supremum is a value, and that makes it a maximum.

For the smallest value, apply the same to −f.

Here is where each condition was used.

| condition | what it gave | without it |
| --- | --- | --- |
| the interval is bounded | a subsequence of the candidates settles | the candidates may run off to infinity |
| the interval is closed | the place where they settle is allowed | the candidates may settle on a missing end |
| the function is continuous | the value at that place is the limit of the values | the value there may be anything |

The three functions without a largest value break the proof at exactly these three places.

**How papers say it.** A sequence of better and better candidates is called a maximising or minimising sequence. A set in which every sequence has a subsequence that converges to a point of the set is called **compact**. On the number line, in the plane and in a space of any number of coordinates, the compact sets are exactly the sets that are bounded and contain all their boundary points. So the sentence "since K is compact and f is continuous, the minimum is attained" is this theorem, and "by compactness, a subsequence converges" is the first half of each move. Lesson 7.10 borrowed the theorem for a disc in the plane. The proof is the same. Only Step 4 needs a second round, one coordinate after the other (problem 13).

**What the theorem does not give.** It gives no place. Finding the place is the business of Stage 9. It does not say that the place is the only one: sin x reaches its largest value twice between 0 and 4π. And it does not say that a function on another kind of set has no largest value. It only stops promising one.

**Back to the pipeline.** Suppose the permit said: "The pipe must keep at least 50 metres from the boundary." Then the allowed clearances are the numbers from 0.05 km up to 2 km, where the route would have to pass around A itself. That is a closed interval. The length of the tight route is a continuous function of the clearance. So a shortest permitted route exists. It is the one with a clearance of exactly 50 m, and it is 65 m longer than 11.861 km.

The choice between "outside" and "at least 50 metres outside" decided whether the problem has an answer. That is a rule for everyone who writes down a problem for an optimising program, or a contract, or a specification: **state limits with "at least" and "at most", and never with "more than" and "less than".** A margin, if one is wanted, is then a number that somebody has to choose and write down. Programs for linear optimisation do not work with strict inequalities at all, for exactly this reason. Some of them refuse the sign "<". Others accept it and silently read it as "≤".

**When the interval is not closed and bounded.** Often it is not: a price can be any positive number, a weight in a model any number at all. Then the theorem does not apply directly, and there are two repairs.

- **Box the problem.** Find a place $$x_0$$ and a closed interval around it such that everywhere outside the interval the values are worse than at $$x_0$$. The theorem gives a best value on the interval. Nothing outside can beat it, because it is at least as good as the value at $$x_0$$. So it is the best value overall. Examples 1 and 3 do this.
- **Accept that there is none.** If the values improve all the way to a missing end or all the way to infinity, there is no best value, and no program will find one. Then the problem has to be changed, by a margin or by a penalty. Example 3 shows a case from machine learning.

One consequence of the theorem is used so often that it deserves its own sentence. **A continuous function that is positive at every place of a closed interval never falls below a certain positive number.** The number is its smallest value, which is reached and is therefore one of its values, and so positive. Papers say that the function is bounded away from zero. Then $$\tfrac1f$$ is bounded, and dividing by f is safe. On an interval that lacks an end this is false: f(x) = x is positive on $$0 < x \le 1$$ and comes as close to 0 as you like.

### Step 7: One δ for the whole interval

The last debt is from lesson 8.8.

> A function that is continuous on a closed interval $$[a, b]$$ is uniformly continuous on it: for every ε > 0 there is one δ > 0 such that any two places of the interval that are less than δ apart have values less than ε apart.

The proof is the three moves again, in the form of a contradiction. Suppose some ε had no such δ. Then no δ works, and in particular none of $$1, \tfrac12, \tfrac13, \dots$$ does. So for every n there are two places $$x_n$$ and $$y_n$$ in the interval that are less than $$\tfrac1n$$ apart and whose values are at least ε apart. A subsequence of the $$x_n$$ converges to some c in the interval. The partners $$y_n$$ along it go to c as well, because they are less than $$\tfrac1n$$ away. By continuity at c the values at both go to f(c). So the difference of the values goes to 0. But it is at least ε every time. That is a contradiction.

The same three conditions carry the proof, and the same counterexamples show that each is needed. On $$0 < x \le 1$$ the function $$\tfrac1x$$ is continuous and not uniformly continuous: the places $$\tfrac1n$$ and $$\tfrac1{2n}$$ get as close as you like, and their values n and 2n move apart. On the whole line the square is not, as lesson 8.8 showed.

**What it is for.** A table, a plot and a grid search all judge a function by finitely many places. Between two neighbouring places of a grid the function could in principle do anything. Uniform continuity says that it cannot: if the grid is finer than δ, every place of the interval is within δ of a grid place, and the value there is within ε of a value in the table. So the largest value in the table is within ε of the largest value of the function. The program of lesson 8.8 judged a smooth sum by 20,001 samples and called that a test and not a proof. Uniform continuity is what can turn such a test into a proof: once you know a δ for your ε, take a grid finer than δ. If every error in the table is at least ε below the allowed one, then the error is below the allowed one at every place of the interval.

The theorem says that a δ exists. It does not say how small it is. For a number you need to know how steep the function can get. If $$\lvert f(x) - f(y) \rvert \le K\,\lvert x - y \rvert$$ everywhere on the interval, then $$\delta = \tfrac{\varepsilon}{K}$$ works. Lesson 8.8 found K = 20 for the square between 0 and 10. Stage 9 gets such a K from the derivative. Stage 10 uses the theorem itself to show that every continuous function on a closed interval has an integral.

**One guarantee, six tools.** Everything in this lesson came from the sentence of Step 2.

| you have | you get | name |
| --- | --- | --- |
| a set with a member and a ceiling | a least ceiling | least upper bound property |
| a rising sequence with a ceiling | a limit | monotone convergence theorem |
| closed nested intervals that shrink to length 0 | one number in all of them | nested intervals |
| a bounded sequence | a subsequence with a limit | Bolzano-Weierstrass theorem |
| terms that close in on each other | a limit | Cauchy criterion |
| a continuous function on a closed interval | a largest and a smallest value, and one δ for each ε | extreme value theorem, uniform continuity |

Each line promises that something exists. None says where it is or how to compute it. That division of labour runs through all of mathematics: one kind of theorem tells you that there is something to find, and another kind finds it. Searching without the first kind is what the planning program did.

## Where the formula comes from

In 1817 Bernard Bolzano set out to prove the intermediate value theorem without appealing to a picture. He saw that he needed a sentence like the least upper bound property, and he tried to derive it from the criterion that is now named after Cauchy, which he could state and could not justify. [The lab of this stage](/math/limits-and-continuity/paper-lab/) reads that paper and finds the place. Cauchy's textbook of 1821 used the criterion without proof. In the 1860s Karl Weierstrass proved the theorem about bounded sequences and the theorem about largest values in his lectures in Berlin, on a theory of real numbers of his own. And in 1872 three constructions of the real numbers out of fractions appeared in print: one by Richard Dedekind, and two others by Georg Cantor and Eduard Heine, both of which Dedekind mentions in his preface.

That existence is not a formality was learned the hard way. In the 1850s Bernhard Riemann based a theory on the assumption that among all functions of a certain kind there is one for which a certain quantity is smallest. The quantity cannot be negative, so it has a greatest lower bound, and Riemann took for granted that the bound is reached. In 1870 Weierstrass gave an example of a problem of the same type in which no admissible function reaches the greatest lower bound. For thirty years Riemann's way of arguing stood without a justification, until David Hilbert supplied one. In the meantime others had to prove the results by different means.

The steps proved most of their claims as they went. Four things are left.

**The two forms of the definition agree.** Let s be an upper bound of S. "No number below s is an upper bound" says the same as "for every ε > 0 the number s − ε is not an upper bound", because the numbers below s are exactly the numbers s − ε with ε > 0. And "s − ε is not an upper bound" says that some member is above s − ε. That is the test of Step 1.

**There is a whole number above every number.** It sounds too plain to need a proof. Suppose it were false. Then some number would be an upper bound of the set 1, 2, 3 and so on. By the guarantee the set would have a least upper bound, s. The number s − 1 is below s, so it is not an upper bound, and some whole number n is above it. But then n + 1 is above s, and n + 1 is a whole number. So s was not an upper bound.

Every N in lesson 8.8 was found by this sentence: "take a whole number N above $$\tfrac5\varepsilon$$" needs one to be there. So does the fact that $$\tfrac1n$$ goes to 0. The fractions have the property as well, so it is not what separates them from the real numbers. But there are number systems, used in some corners of mathematics, that obey every rule of arithmetic and contain numbers above all whole numbers. The guarantee rules those out too.

**A Cauchy sequence converges.** Let $$a_n$$ be a Cauchy sequence.

*It is bounded.* Play the definition with ε = 1. There is an N such that all terms from N on are within 1 of $$a_N$$. The terms before N are finitely many. So the largest of $$\lvert a_1 \rvert, \dots, \lvert a_{N-1} \rvert$$ and $$\lvert a_N \rvert + 1$$ is a bound for the sizes of all terms.

*A part of it converges.* By the Bolzano-Weierstrass theorem a subsequence converges, to some number L.

*All of it converges to L.* The doubter names ε. By the definition there is an N such that any two terms from N on are within $$\tfrac\varepsilon2$$ of each other. The subsequence goes to L, and its indices grow beyond every bound. So one of its terms, say $$a_k$$, has an index $$k \ge N$$ and lies within $$\tfrac\varepsilon2$$ of L. Then for every $$n \ge N$$:

$$\lvert a_n - L \rvert \le \lvert a_n - a_k \rvert + \lvert a_k - L \rvert < \tfrac\varepsilon2 + \tfrac\varepsilon2 = \varepsilon$$

The term $$a_k$$ served as a bridge. It is close to L because it belongs to the subsequence, and it is close to every later term because the sequence is a Cauchy sequence.

**The circle closes.** Step 3 derived the monotone convergence theorem from the least upper bound property. The road runs back as well. Suppose you knew only that rising sequences with a ceiling and falling sequences with a floor converge. Take a set S with a member $$x_0$$ and an upper bound $$b_0$$, and let $$a_0 = x_0 - 1$$. Then $$a_0$$ is not an upper bound and $$b_0$$ is one. Halve the interval between them. If the middle is an upper bound of S, make it the new right end. If it is not, make it the new left end. After every round the left end is not an upper bound and the right end is one.

The right ends fall and never go below $$a_0$$, so they converge, to some s. The left ends differ from them by the length of the interval, which goes to 0, so they go to s as well. Every member x of S is at most every right end, and limits keep "at most", so $$x \le s$$: the number s is an upper bound. And no number t below s is one, because some left end is above t, and a left end is not an upper bound, so some member is above it.

So each of the two sentences gives the other. (The lengths go to 0 only if the whole numbers have no upper bound. That too follows from the theorem about rising sequences: if 1, 2, 3 and so on had an upper bound they would converge, and the terms of a sequence that converges get close to each other, while these stay 1 apart.) The same is true of the nested intervals, of the Bolzano-Weierstrass theorem and of the Cauchy criterion, each together with the sentence about whole numbers. They are one fact in five forms, and a book may start from any of them. Lesson 8.5 started from the theorem about rising sequences, without saying so. Dedekind noted in 1872 that this theorem is equivalent to his own principle, as the paper section shows.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** One sentence: a set of real numbers with a member and a ceiling has a least ceiling. One picture: the least ceiling cannot be lowered by any ε without a member poking through. One method in three moves: take better and better candidates. A subsequence of them settles, because the stretch is bounded. The place where it settles is allowed, because the stretch is closed, and the value there is the limit of the values, because the function is continuous. Every theorem of this lesson is the sentence, the picture or the method.
</div>

## Worked by hand

### Example 1: How thick should the cable be?

**Asked.** The terminal's pumps are fed through a power cable. A thicker cable costs more copper. A thinner one has more resistance (lesson 4.6) and turns more of the energy into heat. For a cross-section of A square millimetres the yearly cost is

$$C(A) = 40\,A + \frac{250{,}000}{A}$$

where the first part pays for the copper and the second for the lost energy. (a) Show that a cheapest cross-section exists among all A > 0, before you know where it is. (b) Find it. (c) The cable is sold with 35, 50, 70, 95, 120 and 150 mm². Which should be bought? (d) The duct takes at most 60 mm². Is there a best cable then? And if the rule were "less than 60 mm²"?

**Plan.** The inputs A > 0 are not a closed interval, so the extreme value theorem does not apply as it stands. Box the problem as in Step 6. For (b) use the inequality between the two means from lesson 5.10. For (c) a finite list is compared entry by entry. For (d) find out whether the cost rises or falls below the best place.

**Work.** (a) Try one value: $$C(100) = 4{,}000 + 2{,}500 = 6{,}500$$. The first part alone is above 6,500 as soon as A is above 162.5. The second part alone is above 6,500 as soon as A is below $$\tfrac{250{,}000}{6{,}500} = 38.5$$. So outside the closed interval from 38 to 163 every value is above 6,500.

On that interval C is continuous: it is a sum of a multiple of A and a quotient whose bottom is not 0. By the extreme value theorem it has a smallest value there, at some place $$A^*$$. That value is at most C(100) = 6,500, because 100 lies in the interval. So it is below every value outside. It is the smallest value among all A > 0.

(b) For two positive numbers u and v lesson 5.10 proved $$u + v \ge 2\sqrt{uv}$$, with equality exactly when u = v. Take u = 40 A and $$v = \tfrac{250{,}000}{A}$$. Their product is 10,000,000 whatever A is. So

$$C(A) \ge 2\sqrt{10{,}000{,}000} = 6{,}324.56$$

with equality exactly when $$40\,A = \tfrac{250{,}000}{A}$$, that is $$A^2 = 6{,}250$$ and A = 79.06. The cheapest cross-section is 79.06 mm², at 6,324.56 a year.

(c) The two sizes next to 79.06 are 70 and 95.

$$\begin{aligned} C(70) &= 2{,}800 + 3{,}571.43 = 6{,}371.43 \\[4pt] C(95) &= 3{,}800 + 2{,}631.58 = 6{,}431.58 \end{aligned}$$

The other sizes are further off and cost more: 7,000 for 50 mm² and 6,883.33 for 120 mm². Buy 70 mm². It costs 46.87 a year more than the ideal size, which is 0.7%.

(d) Compare two sizes A < B.

$$\begin{aligned} C(B) - C(A) &= 40\,(B - A) - \frac{250{,}000\,(B - A)}{A\,B} \\[4pt] &= (B - A)\left(40 - \frac{250{,}000}{A\,B}\right) \end{aligned}$$

If both are below 79.06, then A B is below 6,250, the bracket is negative, and C(B) < C(A). So below 79.06 the cost falls as the cable gets thicker. With "at most 60" the best cable is the thickest allowed, 60 mm², at $$C(60) = 2{,}400 + 4{,}166.67 = 6{,}566.67$$. With "less than 60" there is no best cable: the costs fall towards 6,566.67 and never reach it.

{% include figure.html name="lub-cable" caption="The yearly cost of the cable against its cross-section. Outside the box every value lies above the value at 100, so the smallest value in the box is the smallest overall. The marks show the sizes that are sold." %}

**Check.** At A = 79.06 the two parts are 3,162.40 and 3,162.16. They agree to the rounding of A, and their sum is 6,324.56. ✓ Electrical engineers know this balance as Kelvin's law: the best size is the one where the copper costs as much per year as the losses.

**Close.** Four things carry over. First, existence came before location, and it came from boxing: the value at one trial place fenced off everything far away. The box also tells a program where to search. Second, in (b) the algebra showed the place, and a place that is shown needs no existence theorem. The theorem earns its keep when no formula gives the place, as in Example 3. Third, a best value sits inside or at an end, and if it sits at an end, everything depends on whether the end is allowed. Fourth, a finite list always has a best entry, which is why the "less than 60" of (d) does no harm in the shop: the best size on the list below 60 is 50.

**Answer:** (a) Outside the interval from 38 to 163 the cost is above C(100) = 6,500, and inside it a smallest value is reached. (b) 79.06 mm², at 6,324.56 a year. (c) 70 mm², at 6,371.43. (d) 60 mm² at 6,566.67, and with "less than 60" there is no best cable.

### Example 2: Your move. A logger that is too fast

A laboratory tests circuit boards in a heated chamber. The chamber starts at 20 °C and is set to 80 °C, and t seconds after the start its temperature is

$$T(t) = 80 - 60\,e^{-t/300}$$

The test procedure says: "The chamber counts as stable when two readings in a row differ by less than 0.05 °C. Then the test begins." For years the logger took one reading a minute. Now a new logger takes one reading a second, and the tests begin to give strange results.

**Asked.** (a) With one reading a minute, at which reading is the chamber declared stable, and how hot is it then? (b) The same with one reading a second. (c) Explain both results with the rule of Step 5. (d) Rewrite the sentence of the procedure so that it means the same for every logger.

Work each part before you open it.

<details class="check" markdown="1">
<summary>Part (a): one reading a minute</summary>

The n-th reading is taken after 60 n seconds: $$T_n = 80 - 60\,q^n$$ with $$q = e^{-60/300} = e^{-0.2} = 0.8187$$. The step from one reading to the next is

$$\begin{aligned} T_n - T_{n-1} &= 60\,q^{n-1} - 60\,q^n \\[4pt] &= 60\,(1 - q)\,q^{n-1} \\[4pt] &= 10.876 \cdot 0.8187^{\,n-1} \end{aligned}$$

It is below 0.05 when $$0.8187^{\,n-1} < \tfrac{0.05}{10.876} = 0.004597$$. Take logarithms and mind the sign, as in lesson 4.5: $$n - 1 > \tfrac{\ln 0.004597}{\ln 0.8187} = \tfrac{-5.3824}{-0.2} = 26.9$$. So the 28th reading is the first that passes, after 28 minutes. The temperature is then

$$T_{28} = 80 - 60 \cdot 0.8187^{28} = 80 - 0.22 = 79.78\ °\text{C}$$

The chamber is declared stable 0.22 degrees below its final temperature. For a test at 80 °C that is harmless.

</details>

<details class="check" markdown="1">
<summary>Part (b): one reading a second</summary>

Now $$q = e^{-1/300} = 0.99667$$ and $$60\,(1 - q) = 0.19967$$. The step is below 0.05 when $$q^{\,n-1} < \tfrac{0.05}{0.19967} = 0.2504$$, that is when

$$n - 1 > \frac{\ln 0.2504}{-1/300} = 1.3847 \cdot 300 = 415.4$$

The 417th reading passes, after 417 seconds, which is not quite 7 minutes. The temperature is then

$$T = 80 - 60\,e^{-417/300} = 80 - 14.94 = 65.06\ °\text{C}$$

The chamber is declared stable 15 degrees too cold, and the boards are tested at 65 °C in place of 80 °C. The procedure was not changed by a single word.

</details>

<details class="check" markdown="1">
<summary>Part (c): the rule of Step 5</summary>

Every step is exactly q times the one before. So the rest of the way is $$\tfrac{q}{1 - q}$$ times the last step, here with equality.

| | q | $$\tfrac{q}{1-q}$$ | last step | rest of the way |
| --- | --- | --- | --- | --- |
| a reading a minute | 0.8187 | 4.52 | 0.0491 | 0.22 |
| a reading a second | 0.99667 | 299.5 | 0.0499 | 14.94 |

The sentence "two readings in a row differ by less than 0.05" bounds the last step. The error is the last step times a factor that the sentence does not mention, and the faster logger raised that factor from 4.5 to 300. Reading more often makes neighbouring readings agree better, and it makes their agreement mean less.

</details>

<details class="check" markdown="1">
<summary>Part (d): a sentence that means the same for every logger</summary>

The simplest repair fixes the time between the two readings that are compared, in place of their position in the list: "The chamber counts as stable when two readings one minute apart differ by less than 0.05 °C." With the new logger that compares reading n with reading n − 60, and it gives the result of (a) again.

A better repair says what is wanted, which is a bound on the error: "The chamber counts as stable when it is within 0.25 °C of its final temperature." By the rule that asks for a step below $$0.25 \cdot \tfrac{1 - q}{q}$$. For readings a minute apart that is 0.055 °C. For readings a second apart it is 0.0008 °C, which is far below what a thermometer resolves. So with one reading a second no test on neighbours can work at all.

If q is not known, three readings give it, because the ratio of two steps in a row is q. The first readings a minute apart are 20.000, 30.876 and 39.781. The steps are 10.876 and 8.905, and their ratio is 0.8188. So the factor is $$\tfrac{0.8188}{0.1812} = 4.519$$, and the rule predicts the end:

$$39.781 + 4.519 \cdot 8.905 = 39.781 + 40.24 = 80.02$$

Two minutes after the start the final temperature is known to a few hundredths of a degree, as long as the chamber goes on behaving as it has begun. The 0.02 comes from rounding the readings to three decimals. A prediction multiplies small errors in the steps, and the more so the closer q is to 1. Problem 7 shows how far that can go. Thermometers that show a result within seconds work like this. They do not wait. They predict.

</details>

{% include figure.html name="lub-chamber" caption="The temperature of the chamber and the two moments at which the same sentence of the procedure declares it stable: after 28 minutes with a reading a minute, and after 7 minutes with a reading a second." %}

**Check.** Put the stopping times into the formula for the step. With a reading a minute: $$10.876 \cdot 0.8187^{27} = 0.0491$$, below 0.05, and one reading earlier it is 0.0600. ✓ With a reading a second: $$0.19967 \cdot e^{-416/300} = 0.0499$$. ✓

**Close.** A stopping rule on neighbours is a statement about the last step. What you care about is the rest of the way. Between the two stands the factor $$\tfrac{q}{1 - q}$$, and a rule that leaves it out means something different on every instrument. Whenever you meet "stop when the change is below the tolerance", in a procedure, in a program or in a paper, ask how fast the steps shrink.

**Answer:** (a) The 28th reading, at 79.78 °C. (b) The 417th reading, after about 7 minutes, at 65.06 °C. (c) The rest of the way is 4.52 and 299.5 times the last step. (d) Compare readings a fixed time apart, or bound the error with the factor $$\tfrac{q}{1-q}$$.

### Example 3: Off the usual path. Training that never ends

**Asked.** A team trains the smallest classifier there is. It has one weight w, and for an input x it gives the probability

$$p = \frac{1}{1 + e^{-w x}}$$

for the answer "yes". This is the function of problem 7 in lesson 4.5. There are two training examples: the input 1 with the answer "yes", and the input −1 with the answer "no". The loss measures how little probability the model gives to the right answers. For both examples it comes to the same expression, so the loss is

$$L(w) = \ln\!\left(1 + e^{-w}\right)$$

Training starts at w = 0 and repeats the step $$w \leftarrow w + \tfrac{1}{1 + e^{w}}$$, the usual rule, which Stage 9 derives. Three members of the team each train a model. They stop when the loss changes by less than a tolerance, and they choose $$10^{-4}$$, $$10^{-6}$$ and $$10^{-8}$$. Which weight is the right one?

**Plan.** Look at the numbers. Then ask the questions of this lesson: do the values of the loss converge, is their greatest lower bound reached, and do the places converge?

**Work.** Here is the training.

| step | 1 | 10 | 100 | 1,000 | 10,000 | 1,000,000 |
| --- | --- | --- | --- | --- | --- | --- |
| weight w | 0.500 | 2.263 | 4.589 | 6.905 | 9.210 | 13.816 |
| loss | 0.4741 | 0.0990 | 0.0101 | 0.00100 | 0.00010 | 0.000001 |

The three runs stop at step 102 with w = 4.61, at step 1,003 with w = 6.91, and at step 10,004 with w = 9.21.

**The wrong turn.** The team's report says: "The loss falls at every step, and a loss cannot be negative. A falling sequence with a lower bound converges. So the training converges. The three runs differ only in how exactly they found the best weight, and the run with the smallest tolerance is the most exact."

The first two sentences are true. The monotone convergence theorem applies to the values of the loss, and they converge. The third sentence claims more, because "the training" is also the weight. Look at what the values converge to, and at what the theorem is silent about.

*The greatest lower bound is not reached.* For every w the number $$e^{-w}$$ is positive, so L(w) is above ln 1 = 0. As w grows, $$e^{-w}$$ goes to 0 and L(w) goes to 0. So the infimum of the loss is 0, and no weight has the loss 0. There is no best weight. The domain is the whole number line, which is not bounded, and the candidates do what the table of Step 6 warns of: they run off to infinity.

*The values converge, and the places do not.* The loss goes to 0. The weight grows without bound, roughly like the logarithm of the number of steps: the table shows 4.589, 6.905, 9.210 and 13.816 against ln 100 = 4.605, ln 1,000 = 6.908, ln 10,000 = 9.210 and ln 1,000,000 = 13.816. The three reported weights are not three approximations of one number. They are three places on a road without an end, and the tolerance decided where each run stepped off.

It matters for what the model says. For a new input x = 0.2 the three models give the probabilities 0.715, 0.799 and 0.863 for "yes". With more training the probability goes to 1 for every positive input: complete certainty, learned from two examples.

The machine adds a twist. Once w is above 36.8, the sum $$1 + e^{-w}$$ is rounded to exactly 1 and the loss is printed as exactly 0. That would look like a minimum that has been reached. The training would not even get that far. Near w = 33.3 the step $$\tfrac{1}{1 + e^{w}}$$ is so small that adding it to w changes no digit of w, and the weight stands still. That would look like a best weight. With w growing like the logarithm of the number of steps it would take about $$e^{33.3} \approx 3 \cdot 10^{14}$$ steps, so nobody sees it. Both would be rounding effects and not a best weight.

**The repair.** The problem has to be changed so that it has an answer. The usual change is a penalty on large weights:

$$f(w) = \ln\!\left(1 + e^{-w}\right) + 0.005\,w^2$$

Now box it. At w = 0 the value is f(0) = ln 2 = 0.693. Outside the interval from −12 to 12 the penalty alone is at least $$0.005 \cdot 144 = 0.72$$. So everything outside is worse than w = 0. On the closed interval f is continuous, so it has a smallest value there, and that is the smallest value overall. A best weight exists.

A table finds it: f(3) = 0.0936, f(3.3) = 0.0907, f(3.4) = 0.0906, f(3.5) = 0.0910 and f(4) = 0.0981. The best weight is near 3.36, with the value 0.0906. Training with the penalty repeats $$w \leftarrow w + \tfrac{1}{1 + e^{w}} - 0.01\,w$$. It is at 3.343 after 100 steps and at 3.359 after 500, and it stays there. With the three tolerances of the team the training now stops at w = 3.16, 3.34 and 3.36. These are approximations of one number, and the smallest tolerance is the most exact: now the report would be right. For the input 0.2 the best weight gives the probability 0.662.

{% include figure.html name="lub-train" caption="The loss against the weight. Without the penalty the curve falls towards 0 for ever and has no lowest point. With the penalty the curve turns up again, and inside the box it has a lowest point." %}

**Check.** At the reported stopping place of the first run, w = 4.609, the probability for the input 0.2 is $$\tfrac{1}{1 + e^{-0.9218}} = 0.715$$. ✓ And the penalty at the edge of the box is 0.72, above ln 2 = 0.693. ✓

**Close.** "The loss has converged" and "the model has converged" are different sentences. The first is about values, and a floor under the values is enough for it. The second is about places, and it needs a best place to exist. When a loss keeps creeping down and the weights keep growing, the cause may be that the problem as posed has an infimum and no minimum. Then more training time is no cure, and a smaller tolerance is no cure. The problem has to be given a boundary, by a penalty or by a limit on the weights. The table cannot show that the best weight is the only one. Stage 9 has the tools for that.

**Answer:** None of the three. The loss has the infimum 0 and no minimum, so there is no best weight, and the weights grow without bound. With the penalty $$0.005\,w^2$$ a best weight exists, near 3.36.

## What people get wrong

- **Writing max where there is only a sup.** "Let M be the largest value" is a claim that a largest value exists. On an open interval, on an unbounded one or for a function with a break it may not. *How to notice:* try to name the place where the largest value is taken. If the best candidates sit ever closer to a missing end, or ever further out, there is no such place.
- **Reading "the supremum is 1" as "the value 1 is reached".** The supremum of $$\tfrac{x}{1+x}$$ for $$x \ge 0$$ is 1, and no x gives 1. *How to notice:* solve f(x) = sup. If the equation has no solution in the domain, the supremum is not reached.
- **Assuming that something exists and then calculating with it.** "Let N be the largest whole number. Then $$N^2$$ is a whole number too, so $$N^2 \le N$$, and so N = 1." Every step after the first is correct. The mistake is the word "let". Lesson 8.5 met it with limits: the equation L = g(L) lists candidates for a limit and does not show that there is one. *How to notice:* before "let x be the largest", "the limit" or "the solution", ask which theorem says that it exists.
- **Taking a bound that was proved for the least bound.** Showing that all values are below 3 shows that the supremum is at most 3. It may be 2.718. *How to notice:* run the test of Step 1. For a small ε, is there really a value above the bound minus ε?
- **Stopping when neighbours agree.** The steps of $$\sqrt n$$ and of the sums $$1 + \tfrac12 + \tfrac13 + \dots$$ go to 0, and both sequences go to infinity. Even for a sequence that converges, the rest of the way can be hundreds of times the last step. *How to notice:* take the ratio q of two steps in a row and multiply the last step by $$\tfrac{q}{1-q}$$. If the ratio creeps up towards 1, no factor is safe.
- **Mixing up values and places.** A loss, a cost or an error can converge while the weights, sizes or settings that produce it run away. *How to notice:* print the places as well as the values. If the places still move by the same amount when the tolerance is made a hundred times smaller, nothing has been found.
- **Using the extreme value theorem without its three conditions.** "f is continuous, so it has a maximum" is false on 0 < x < 1 and false on the whole line. *How to notice:* say the three out loud: both ends belong to the interval, the interval ends, the function has no break. If one fails, box the problem or expect that no best value exists.
- **Thinking that a bounded sequence converges.** It has a subsequence that converges, which is much less. The sequence 1, −1, 1, −1 is bounded and has two subsequences with different limits. *How to notice:* look for two parts of the sequence that settle on different numbers.
- **Adding suprema.** $$\sup(f + g)$$ is at most $$\sup f + \sup g$$ and is often smaller, because the two functions need not be large at the same place. *How to notice:* ask whether there is one place where both are near their tops.
- **Keeping a strict inequality through a limit or a supremum.** If every member is below c, the supremum is at most c, not below c. If every term is positive, the limit is at least 0, not above 0. *How to notice:* test the claim on $$\tfrac1n$$, whose terms are all positive and whose limit and infimum are 0.
- **Testing for a number that the machine does not have.** `x * x == 2` is never true for a machine number, and `f(x) == 0` is true only by accident. The theorems promise real numbers, and a machine has finitely many fractions. *How to notice:* every comparison with "equals" between computed decimals is a suspect. Ask what tolerance was meant.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** For each set, give the least upper bound and the greatest lower bound, and say whether each is a member of the set.

- (a) all x with $$-2 \le x < 3$$
- (b) the numbers $$2 + \tfrac1n$$ for n = 1, 2, 3, …
- (c) the numbers $$(-1)^n \left(1 - \tfrac1n\right)$$ for n = 1, 2, 3, …
- (d) all fractions x with $$x^2 < 9$$
- (e) all x with $$x^2 - 5x + 6 < 0$$
- (f) the whole numbers n with $$n^2 < 50$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The infimum is −2, and it is a member, so it is the minimum. The supremum is 3, and it is not a member. There is no maximum.

(b) The members are 3, 2.5, 2.333 and so on, falling towards 2. The supremum is 3, a member. The infimum is 2: every member is above 2, and a member below 2 + ε exists as soon as $$\tfrac1n < \varepsilon$$. It is not a member, because $$\tfrac1n$$ is never 0.

(c) The members are 0, $$\tfrac12$$, $$-\tfrac23$$, $$\tfrac34$$, $$-\tfrac45$$ and so on. Those with even n rise towards 1. Those with odd n fall towards −1. Every member has a size below 1. So the supremum is 1 and the infimum is −1, and neither is a member.

(d) $$x^2 < 9$$ holds exactly for −3 < x < 3. The supremum is 3 and the infimum is −3. Both are fractions, and neither is a member, because $$3^2 = 9$$ is not below 9. Here a set of fractions has a fraction as its least upper bound. The set of Step 2 has none. Whether the least upper bound of a set of fractions is a fraction depends on the set.

(e) $$x^2 - 5x + 6 = (x - 2)(x - 3)$$ is negative exactly between its zeros. The infimum is 2 and the supremum is 3, and neither is a member.

(f) $$7^2 = 49$$ and $$8^2 = 64$$, so the set is −7, −6, …, 6, 7. It is finite. The supremum is 7 and the infimum is −7, and both are members.

**Check.** The test of Step 1 for (c), with ε = 0.01: a member above 0.99 is needed. The member with n = 102 is $$1 - \tfrac1{102} = 0.9902$$. ✓

**Answer:** (a) sup 3, not a member; inf −2, a member. (b) sup 3, a member; inf 2, not a member. (c) sup 1 and inf −1, neither a member. (d) sup 3 and inf −3, neither a member. (e) sup 3 and inf 2, neither a member. (f) sup 7 and inf −7, both members.

</details>

**2.** For each function, find the supremum and the infimum of its values on the given inputs, and say whether each is reached. Where one is not reached, say which condition of the extreme value theorem fails.

- (a) $$x^2 - 4x$$ for $$0 \le x \le 5$$
- (b) $$\tfrac{1}{1 + x^2}$$ on the whole number line
- (c) $$\tfrac1x$$ for $$0 < x \le 2$$
- (d) the part of x after the decimal point, for $$0 \le x \le 2$$
- (e) sin x for 0 < x < π
- (f) $$e^{-x}$$ for $$x \ge 0$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Complete the square: $$x^2 - 4x = (x - 2)^2 - 4$$. The smallest value is −4, at x = 2. The largest is at the end that is further from 2: f(5) = 5, against f(0) = 0. All three conditions hold, and both values are reached.

(b) The bottom is smallest at x = 0, so the largest value is 1, reached at 0. The values are positive and go to 0 far out, so the infimum is 0, and it is not reached. The interval does not end.

(c) The function falls, so its smallest value is at the right end: $$\tfrac12$$, reached at x = 2. There is no upper bound, so there is no supremum. The left end is missing.

(d) The values are at least 0 and below 1. The infimum is 0, reached at 0, 1 and 2. The supremum is 1, and it is not reached: just before x = 1 the values come as close to 1 as you like, and at x = 1 the function jumps back to 0. It has breaks at 1 and at 2.

(e) The largest value is 1, reached at $$\tfrac\pi2$$. The values are positive and go to 0 at both ends, so the infimum is 0, not reached. Both ends are missing. Note that the largest value is reached all the same. The conditions of the theorem are enough for a largest value. They are not necessary for one.

(f) The function falls. Its largest value is 1, reached at x = 0. Its infimum is 0, not reached. The interval does not end.

**Check.** For (a), three values: f(0) = 0, f(2) = −4, f(5) = 5. ✓

**Answer:** (a) max 5 at x = 5, min −4 at x = 2. (b) max 1 at x = 0; inf 0, not reached. (c) min 0.5 at x = 2; no upper bound. (d) min 0; sup 1, not reached. (e) max 1 at x = π/2; inf 0, not reached. (f) max 1 at x = 0; inf 0, not reached.

</details>

**3.** For each sequence decide three things: whether the steps between neighbouring terms go to 0, whether it is a Cauchy sequence, and whether it converges.

- (a) $$a_n = \tfrac{(-1)^n}{n}$$
- (b) $$a_n = \ln n$$
- (c) $$s_n = \tfrac{1}{1 \cdot 3} + \tfrac{1}{2 \cdot 3^2} + \tfrac{1}{3 \cdot 3^3} + \dots + \tfrac{1}{n \cdot 3^n}$$
- (d) $$a_n = (-1)^n\, \tfrac{n}{n+1}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) By the triangle inequality $$\lvert a_m - a_n \rvert \le \tfrac1m + \tfrac1n$$. If both indices are above $$\tfrac2\varepsilon$$, that is below ε. So it is a Cauchy sequence, the steps go to 0, and it converges. The limit is 0.

(b) The step is $$\ln(n + 1) - \ln n = \ln\!\left(1 + \tfrac1n\right)$$, which goes to ln 1 = 0. But $$\ln(2n) - \ln n = \ln 2 = 0.693$$ for every n. However far out, there are two terms that differ by 0.693. Against ε = 0.5 no N works. It is not a Cauchy sequence, and it does not converge. It goes to infinity.

(c) The step into the n-th term is $$\tfrac{1}{n \cdot 3^n}$$. The ratio of one step to the one before is

$$\frac{n \cdot 3^n}{(n + 1) \cdot 3^{n+1}} = \frac{n}{3\,(n + 1)} < \frac13$$

By the rule of Step 5 with $$q = \tfrac13$$ the sums converge, and the rest of the way is at most $$\tfrac{1/3}{2/3} = \tfrac12$$ of the last step. So the steps go to 0, it is a Cauchy sequence, and it converges. For example $$s_5 = 0.405144$$ with the last step 0.000823, so the limit lies between 0.405144 and 0.405556.

(d) The terms are $$-\tfrac12, \tfrac23, -\tfrac34, \tfrac45$$ and so on. Neighbours have opposite signs, and their distance is $$\tfrac{n}{n+1} + \tfrac{n+1}{n+2}$$, which goes to 2. The steps do not go to 0. So it is not a Cauchy sequence and does not converge.

**Check.** For (c): $$s_7 = 0.405438$$, inside the range from the rule. (Stage 11 shows that the limit is ln 1.5 = 0.405465.) ✓

**Answer:** (a) Yes, yes, yes. (b) Yes, no, no. (c) Yes, yes, yes. (d) No, no, no.

</details>

**4.** For each sequence, find all numbers that are the limit of some subsequence.

- (a) $$a_n = (-1)^n + \tfrac1n$$
- (b) $$a_n = \cos\tfrac{n\pi}{2}$$
- (c) $$a_n$$ is the part of 0.3 n after the decimal point
- (d) $$a_n = n$$ for odd n, and $$a_n = \tfrac1n$$ for even n

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The terms with even index are $$1 + \tfrac1n$$ and go to 1. Those with odd index are $$-1 + \tfrac1n$$ and go to −1. A subsequence that converges contains endlessly many terms of one of the two kinds, and those go to 1 or to −1. By lesson 8.5 a part of a sequence that converges has the same limit as the whole. So the possible limits are 1 and −1.

(b) The terms are 0, −1, 0, 1, and then the same four again. Each of the three values occurs for endlessly many indices and gives a constant subsequence. There are no other limits: different values are at least 1 apart, so a subsequence can settle only if it is constant from some index on. The possible limits are −1, 0 and 1.

(c) The terms are 0.3, 0.6, 0.9, 0.2, 0.5, 0.8, 0.1, 0.4, 0.7, 0, and then the same ten again. As in (b), each value comes back for ever, and different values are at least 0.1 apart. The possible limits are the ten numbers 0, 0.1, 0.2, …, 0.9.

(d) The sequence is not bounded, so the Bolzano-Weierstrass theorem promises nothing. It has a subsequence that converges all the same: the terms with even index go to 0. The terms with odd index go to infinity, so a subsequence that converges can contain only finitely many of them. The only possible limit is 0. The bound in the theorem is enough for a subsequence that converges, and it is not necessary for one.

**Check.** In (c), the tenth term is the part of 3.0 after the decimal point, which is 0, and the eleventh is that of 3.3, which is 0.3 again. ✓

**Answer:** (a) 1 and −1. (b) −1, 0 and 1. (c) 0, 0.1, 0.2, …, 0.9. (d) Only 0.

</details>

### In the wild

**5.** Cars of 5 m length drive in one lane at a speed of v metres a second. Each driver keeps enough room to stop: the distance covered in a reaction time of 1 second, plus a braking distance of $$0.08\,v^2$$ metres. So each car takes up $$5 + v + 0.08\,v^2$$ metres of road, and the number of cars that pass a point in one second is

$$q(v) = \frac{v}{5 + v + 0.08\,v^2}$$

- (a) Show that q has a largest value among all speeds v > 0, before you find it.
- (b) Find the best speed in km/h and the largest flow in cars per hour.
- (c) Roadworks limit the speed to 20 km/h. What is the best flow now?
- (d) What changes if the sign says "slower than 20 km/h"?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Box the problem. Try v = 10: $$q(10) = \tfrac{10}{5 + 10 + 8} = \tfrac{10}{23} = 0.435$$. For large v drop two parts of the bottom, which makes the fraction larger: $$q(v) < \tfrac{v}{0.08\,v^2} = \tfrac{12.5}{v}$$, and that is below 0.4 as soon as v is above 31.25. For small v drop the other two parts: $$q(v) < \tfrac{v}{5}$$, which is below 0.4 as soon as v is below 2. So outside the closed interval from 2 to 32 the flow is below 0.4, which is less than q(10).

On that interval q is continuous, because the bottom is never 0. By the extreme value theorem it has a largest value there. That value is at least q(10), so it is larger than every value outside. It is the largest value overall.

(b) Divide top and bottom by v:

$$q(v) = \frac{1}{\tfrac5v + 1 + 0.08\,v}$$

The flow is largest where $$\tfrac5v + 0.08\,v$$ is smallest. By the inequality of the two means from lesson 5.10,

$$\frac5v + 0.08\,v \ge 2\sqrt{\tfrac5v \cdot 0.08\,v} = 2\sqrt{0.4} = 1.2649$$

with equality exactly when $$\tfrac5v = 0.08\,v$$, that is $$v^2 = 62.5$$ and v = 7.906 m/s. That is 28.5 km/h. The largest flow is $$\tfrac{1}{2.2649} = 0.4415$$ cars a second, which is 1,589 cars an hour.

(c) 20 km/h is $$\tfrac{50}{9} = 5.556$$ m/s, below the best speed. For two speeds u < v that are both below 7.906,

$$\begin{aligned} &\left(\frac5u + 0.08\,u\right) - \left(\frac5v + 0.08\,v\right) \\[4pt] &\quad = (v - u)\left(\frac{5}{u\,v} - 0.08\right) > 0 \end{aligned}$$

because u v is below 62.5. So the bottom falls and the flow rises as the speed rises towards 7.906. Under the limit the best speed is the limit itself:

$$\begin{aligned} q\!\left(\tfrac{50}{9}\right) &= \frac{\tfrac{50}{9}}{5 + \tfrac{50}{9} + \tfrac{200}{81}} = \frac{450}{405 + 450 + 200} \\[4pt] &= \frac{450}{1055} = 0.42654 \end{aligned}$$

cars a second, which is 1,536 cars an hour.

(d) Then no speed is the best one. The flow rises towards 1,536 cars an hour as the speed comes up to the limit, and no permitted speed reaches it. For a planner this does not matter: "the lane carries up to 1,536 cars an hour" is a statement about a least upper bound, and it is just as true. It would matter to a program that is asked for the best permitted speed.

**Check.** At the best speed the braking distance is $$0.08 \cdot 62.5 = 5$$ m, the same as the length of the car, and $$q = \tfrac{7.906}{5 + 7.906 + 5} = 0.4415$$. ✓ In this model the largest flow is reached at a speed that feels like a traffic jam. Real drivers keep much less room than they need for a full stop. So a real motorway lane carries more, about 2,000 cars an hour, and at a higher speed.

**Answer:** (a) Outside the interval from 2 to 32 m/s the flow is below q(10), and inside it a largest value is reached. (b) 28.5 km/h and 1,589 cars an hour. (c) 1,536 cars an hour, at 20 km/h. (d) The supremum is still 1,536, and no permitted speed reaches it.

</details>

**6.** A refinery mixes two components into petrol. Component P has the octane number 91 and costs 0.60 a litre. Component Q has the octane number 98 and costs 0.75 a litre. In the refinery's model a blend with the share s of Q, where $$0 \le s \le 1$$, has the octane number 91 + 7 s and costs 0.60 + 0.15 s a litre.

- (a) A customer orders petrol with an "octane number of at least 95". Which blend is the cheapest?
- (b) Another customer writes "octane number more than 95". Show that no blend is the cheapest, and give the infimum of the cost.
- (c) The laboratory can tell octane numbers apart in steps of 0.1. So the refinery reads "more than 95" as "at least 95.1". What does this cost per litre, and what on 50 million litres a year?
- (d) An optimising program stores s as a machine number and is given the condition 91 + 7 s > 95. It returns a blend. How can a program return an answer to a problem that has none?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$91 + 7s \ge 95$$ means $$s \ge \tfrac47 = 0.5714$$. The permitted shares are a closed interval, from $$\tfrac47$$ to 1. The cost rises with s, so the cheapest blend has $$s = \tfrac47$$ and costs $$0.60 + 0.15 \cdot \tfrac47 = 0.6857$$ a litre.

(b) Now the permitted shares are $$\tfrac47 < s \le 1$$, and the left end is missing. For every permitted s the share halfway between $$\tfrac47$$ and s is permitted too, and it is cheaper. So no blend is the cheapest. Every permitted cost is above 0.6857, and costs as close to it as you like occur. The infimum is 0.6857, and it is not reached.

(c) $$91 + 7s \ge 95.1$$ means $$s \ge \tfrac{4.1}{7} = 0.5857$$, with the cost 0.6879 a litre. The margin of 0.1 costs $$0.15 \cdot \tfrac{0.1}{7} = 0.00214$$ a litre. On 50 million litres that is 107,000 a year. The word "more" in the order has a price, and somebody had to decide how much "more" is.

(d) A machine has finitely many numbers. The machine numbers that satisfy the condition are a finite set, and a finite set has a smallest member. The program returns it. It lies just above $$\tfrac47$$ and differs from it by about $$10^{-15}$$. It is not even the next machine number after $$\tfrac47$$: the sum 91 + 7 s is rounded as well, and for the first few it still comes out as 95. No laboratory could tell that blend from the forbidden one. The answer was made by the rounding of the machine and not by the problem. A program cannot see that the problem it was given has no solution. It reports the edge.

**Check.** At $$s = \tfrac47$$ the octane number is $$91 + 4 = 95$$ exactly, which "at least 95" allows and "more than 95" forbids. ✓

**Answer:** (a) $$s = \tfrac47$$, at 0.6857 a litre. (b) The infimum is 0.6857, not reached. (c) 0.00214 a litre, 107,000 a year. (d) The machine numbers that pass are a finite set, and it has a smallest member just above $$\tfrac47$$.

</details>

**7.** A program computes a temperature inside a wall by repeating an update until the value changes by less than 0.01. After the rounds 16 and 17 it has the values 2.42735 and 2.43661, so it stops and reports 2.43661. A colleague lets it run one more round and gets 2.44495.

- (a) Estimate the factor q by which the steps shrink.
- (b) Estimate the rest of the way from round 17, and predict the limit.
- (c) By how many tolerances is the reported value off?
- (d) The values are in fact $$2.52 - 0.5 \cdot 0.9^n$$ after n rounds. After which round is the error below 0.0001? How small is the step then?
- (e) Repeat (a) and (b) with the three values rounded to four decimals: 2.4273, 2.4366 and 2.4450. What does the result say about the prediction?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The steps are $$2.43661 - 2.42735 = 0.00926$$ and $$2.44495 - 2.43661 = 0.00834$$. Their ratio is $$q = \tfrac{0.00834}{0.00926} = 0.9006$$.

(b) The factor of Step 5 is $$\tfrac{q}{1 - q} = \tfrac{0.9006}{0.0994} = 9.06$$. From round 17 the rest of the way is about $$9.06 \cdot 0.00926 = 0.0839$$. The predicted limit is $$2.43661 + 0.0839 = 2.5205$$.

(c) The reported value is off by about 0.084, which is 8 tolerances. The test "changes by less than 0.01" was passed, and the first decimal place of the answer is wrong.

(d) The error after n rounds is $$0.5 \cdot 0.9^n$$. It is below 0.0001 when $$0.9^n < 0.0002$$, that is $$n > \tfrac{\ln 0.0002}{\ln 0.9} = \tfrac{-8.5172}{-0.10536} = 80.8$$. So after round 81. The step into round 81 is $$0.5 \cdot 0.1 \cdot 0.9^{80} = 0.0000109$$. To be within 0.0001 of the limit, the program must run until its steps are about nine times smaller than that tolerance.

(e) The steps are now 0.0093 and 0.0084, their ratio is 0.9032, and the factor is $$\tfrac{0.9032}{0.0968} = 9.33$$. The rest of the way from round 17 comes out as $$9.33 \cdot 0.0093 = 0.0868$$, and the predicted limit as 2.5234. The true limit is 2.52. Rounding the data in the fifth decimal has moved the prediction in the third.

The reason is twofold. The ratio q is a quotient of two small differences, and differences of nearly equal numbers lose digits (lesson 8.3). And the factor $$\tfrac{q}{1-q}$$ is touchy when q is near 1: it is 9 for q = 0.90 and 10.1 for q = 0.91. So the prediction is a good alarm, and a poor replacement for running on. It tells you reliably that the program is far from done. It does not tell you the answer to many digits.

**Check.** With the true formula the error at round 17 is $$0.5 \cdot 0.9^{17} = 0.0834$$. The estimate of (b) was 0.0839. ✓

**Answer:** (a) q = 0.90. (b) About 0.084 to go, and a limit near 2.5205. (c) 8 tolerances. (d) After round 81, when the step is 0.0000109. (e) q = 0.9032 and a limit of 2.5234: the prediction is sensitive to rounding when q is near 1.

</details>

**8.** Write the whole numbers one after the other behind a decimal point:

$$c = 0.123456789101112131415\dots$$

- (a) Explain why c is a real number.
- (b) Is c a fraction? Use the fact from lesson 5.4 that a number is a fraction exactly when its decimal repeats one block of digits from some place on.
- (c) Nobody will ever write down all digits of c. In what sense is c known all the same?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Cut the decimal off after one digit, two digits, three digits and so on: 0.1, 0.12, 0.123. Each of these is a fraction. They rise, because each step adds a digit that is 0 or more, and all are below 0.2. A rising sequence with an upper bound converges, to the least upper bound of its terms. That number is c. It lies between 0.123 and 0.124.

(b) Suppose the digits repeated a block of p digits from some place on. The whole numbers 100, 1,000, 10,000 and so on all occur in c, and they bring runs of zeros of every length. Far enough out there is a run of more than 2p zeros. Such a run contains a full copy of the block, so the block would consist of zeros only. Then all digits from some place on would be 0. But digits other than 0 keep coming: every whole number that is written down starts with one. So the decimal does not repeat, and c is not a fraction.

(c) There is a rule that gives any digit you ask for. So for every tolerance you can write down a fraction that is within the tolerance of c: cut the decimal off after k digits, and the error is at most $$10^{-k}$$. That is all that knowing a real number can mean in practice. The guarantee adds the other half: that these fractions close in on a number at all.

The number c is called Champernowne's number, after David Champernowne, who studied it as a student in 1933.

**Check.** The cut-off decimals 0.123 and 0.1234 differ by 0.0004, which is below $$10^{-3}$$. ✓

**Answer:** (a) Its cut-off decimals rise and stay below 0.2, so they have a least upper bound. (b) No: it contains runs of zeros of every length and never ends in zeros. (c) A rule gives a fraction within any tolerance.

</details>

**9.** A strip of sheet metal is to be bent into the shape of the parabola $$y = x^2$$ between x = 0 and x = 1, in metres, for a reflector. How long must the strip be? Measure the curve by chords: cut the stretch from 0 to 1 into n equal parts, mark the n + 1 points on the curve above the cuts, and add up the lengths of the n straight pieces between neighbouring points.

- (a) Compute the total for n = 1, n = 2 and n = 4.
- (b) Why does the total rise when every part is halved? Why does it never pass 2? What follows?
- (c) The next totals are 1.47778 for n = 8 and 1.47865 for n = 16. Estimate the factor by which the steps shrink, and from it the length.
- (d) A rocky coast is measured in the same way on a map, with a pair of dividers that is set to a step of G kilometres. Lewis Fry Richardson found that the measured length of real coasts grows as the step shrinks, by laws like $$1{,}200 \cdot G^{-0.25}$$ km. Take this model. What happens to the totals, and what is the length of the coast?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For n = 1 the chord runs from (0, 0) to (1, 1): $$\sqrt{1 + 1} = 1.41421$$.

For n = 2 the points are (0, 0), (0.5, 0.25) and (1, 1):

$$\begin{aligned} &\sqrt{0.5^2 + 0.25^2} + \sqrt{0.5^2 + 0.75^2} \\[4pt] &\quad = 0.5590170 + 0.9013878 = 1.4604048 \end{aligned}$$

To five decimals that is 1.46040.

For n = 4 the heights are 0, 0.0625, 0.25, 0.5625 and 1, so the rises are 0.0625, 0.1875, 0.3125 and 0.4375, each over a run of 0.25:

$$0.25769 + 0.31250 + 0.40020 + 0.50389 = 1.47428$$

(b) Halving puts a new point on the curve between the two ends of every chord. One chord is replaced by two that go by way of the new point. By the triangle inequality of lesson 5.10 the way round is at least as long as the direct way. So the total rises, or stays.

Each chord is at most its run plus its rise, by the triangle inequality once more. The runs add up to 1. The curve climbs all the way, so the rises add up to 1 as well. Hence every total is at most 2.

The totals for n = 1, 2, 4, 8 and so on are a rising sequence with an upper bound. They converge to their least upper bound. That number is what "the length of the curve" means. The guarantee is what makes the phrase name a number.

(c) The steps are 0.04619, 0.01388, 0.00350 and 0.00087. Their ratios are 0.300, 0.252 and 0.249, so the steps shrink by a factor near $$\tfrac14$$. The rest of the way is then about $$\tfrac{1/4}{3/4} = \tfrac13$$ of the last step: $$\tfrac13 \cdot 0.00087 = 0.00029$$. The length is about $$1.47865 + 0.00029 = 1.4789$$ m. Cut the strip a little longer than 1.479 m.

This is an estimate and not a proof. That the steps go on shrinking by a quarter has been read off from three ratios. Stage 10 computes the length exactly, as 1.478943.

(d) As G shrinks, $$G^{-0.25}$$ grows without bound. With a step of 100 km the coast measures 379 km, with 1 km it measures 1,200 km, and with a step of one metre 6,748 km. The totals rise and have no upper bound. By Step 3 they go to infinity. In this model the coast has no length. The question "how long is the coast" has an answer only together with a step.

The strip and the coast were measured by the same method. The difference is that one set of totals has a ceiling and the other has none.

**Check.** The second chord for n = 4 has the run 0.25 and the rise 0.1875, and $$0.25^2 + 0.1875^2 = 0.09765625 = 0.3125^2$$. ✓

**Answer:** (a) 1.41421, 1.46040 and 1.47428. (b) By the triangle inequality the totals rise and stay below 2, so they converge. (c) A factor near 0.25, and a length of about 1.4789 m. (d) The totals go to infinity, and the coast has no length in this model.

</details>

**10.** The position of a milling machine's table is off by two errors that change with the angle t of its drive screw: $$e_1(t) = 0.03 \sin t$$ and $$e_2(t) = 0.04 \cos t$$, both in millimetres.

- (a) The designer adds the largest values of the two errors and writes "total error up to 0.07 mm". Find the true supremum of $$e_1 + e_2$$ and an angle at which it is reached.
- (b) A second machine has $$e_2(t) = 0.04 \sin t$$. What is the supremum of the sum now?
- (c) State the rule behind (a) and (b), and say when the sum of the two largest values is the largest value of the sum.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) By lesson 6.11 a sine and a cosine of the same angle add up to one sine wave:

$$\begin{gathered} 0.03 \sin t + 0.04 \cos t = 0.05 \sin(t + \varphi) \\[4pt] \text{with}\quad 0.05 = \sqrt{0.03^2 + 0.04^2} \end{gathered}$$

and with $$\tan\varphi = \tfrac{0.04}{0.03}$$, so φ = 0.9273. The supremum is 0.05 mm. It is reached where $$t + \varphi = \tfrac\pi2$$, at t = 0.6435. The designer's 0.07 is a true upper bound, and it is 40% too large.

(b) Now both errors are multiples of sin t, and the sum is 0.07 sin t. Its supremum is 0.07 mm, reached at $$t = \tfrac\pi2$$.

(c) The rule is $$\sup(f + g) \le \sup f + \sup g$$. The two sides are equal when there is one place at which both functions are at their tops, or places at which both come as close to their tops as you like. In (b) both errors peak at the same angle. In (a) one peaks at $$\tfrac\pi2$$ and the other at 0, and where one is at its top the other is 0.

**Check.** At t = 0.6435 the sine is 0.6 and the cosine is 0.8. The errors are $$0.03 \cdot 0.6 = 0.018$$ and $$0.04 \cdot 0.8 = 0.032$$, and together 0.05. ✓

**Answer:** (a) 0.05 mm, at t = 0.6435. (b) 0.07 mm. (c) The supremum of a sum is at most the sum of the suprema, with equality when both are near their tops at the same places.

</details>

### Stretch

**11.** Let A and B be sets of real numbers that each have a member and an upper bound. Prove with the test of Step 1:

- (a) The set of all sums a + b, with a from A and b from B, has the least upper bound sup A + sup B.
- (b) If every member of A is a member of B, then $$\sup A \le \sup B$$.
- (c) The set of all numbers −a, with a from A, has the greatest lower bound −sup A.
- (d) Use (a) and (b) to explain why $$\sup(f + g)$$ can be smaller than sup f + sup g.

<details class="check" markdown="1">
<summary>Solution</summary>

Write s = sup A and t = sup B.

(a) Every sum is at most s + t, because $$a \le s$$ and $$b \le t$$. So s + t is an upper bound. Now let ε > 0. By the test there is a member a above $$s - \tfrac\varepsilon2$$ and a member b above $$t - \tfrac\varepsilon2$$. Their sum is above s + t − ε. So no number below s + t is an upper bound, and s + t is the least one.

(b) The number sup B is an upper bound of B. Every member of A is a member of B, so sup B is an upper bound of A as well. The least upper bound of A is at most any upper bound of A.

(c) From $$a \le s$$ follows $$-a \ge -s$$, so −s is a lower bound of the new set. Let ε > 0. Some member a is above s − ε, and then −a is below −s + ε. So no number above −s is a lower bound.

(d) The values of f + g are the sums f(x) + g(x), with the same x in both. The set of all sums f(x) + g(y), with x and y chosen freely, is larger, and by (a) its least upper bound is sup f + sup g. The values of f + g are a part of that set. By (b) their least upper bound is at most sup f + sup g, and it is smaller when the best x for f and the best y for g cannot be taken equal.

**Check.** Try (a) on A = all x below 1 and B = all x below 2. The sums are all numbers below 3, with the least upper bound 3 = 1 + 2. ✓

**Answer:** (a) s + t is an upper bound, and for every ε a sum above s + t − ε exists. (b) An upper bound of B is one of A. (c) The mirror of the test. (d) The values of f + g are only a part of all sums f(x) + g(y).

</details>

**12.** Dedekind's formula of Step 2 makes from a positive number x the number $$y = \tfrac{x\,(x^2 + 6)}{3x^2 + 2}$$.

- (a) Derive the two identities $$y - x = \tfrac{2x\,(2 - x^2)}{3x^2 + 2}$$ and $$y^2 - 2 = \tfrac{(x^2 - 2)^3}{(3x^2 + 2)^2}$$.
- (b) Start from $$x = \tfrac75$$ and take one step. Give y as a fraction, and find $$y^2 - 2$$ from the second identity.
- (c) The Babylonian rule of lesson 5.6 makes $$z = \tfrac12\left(x + \tfrac2x\right)$$. Show that $$z^2 - 2 = \tfrac{(x^2 - 2)^2}{4x^2}$$, and take one step from $$\tfrac75$$.
- (d) Compare the two rules in the words of lesson 8.6.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Put both over the same bottom.

$$\begin{aligned} y - x &= \frac{x\,(x^2 + 6) - x\,(3x^2 + 2)}{3x^2 + 2} \\[4pt] &= \frac{x\,(4 - 2x^2)}{3x^2 + 2} \\[4pt] &= \frac{2x\,(2 - x^2)}{3x^2 + 2} \end{aligned}$$

For the second, the top of $$y^2 - 2$$ over the bottom $$(3x^2 + 2)^2$$ is

$$\begin{aligned} &x^2\,(x^2 + 6)^2 - 2\,(3x^2 + 2)^2 \\[4pt] &\quad = x^6 + 12x^4 + 36x^2 - 18x^4 - 24x^2 - 8 \\[4pt] &\quad = x^6 - 6x^4 + 12x^2 - 8 \end{aligned}$$

By the binomial theorem of lesson 5.8, $$(u - 2)^3 = u^3 - 6u^2 + 12u - 8$$. With $$u = x^2$$ that is exactly the top. So $$y^2 - 2 = \tfrac{(x^2 - 2)^3}{(3x^2 + 2)^2}$$.

(b) With $$x = \tfrac75$$: $$x^2 = \tfrac{49}{25}$$, so $$x^2 + 6 = \tfrac{199}{25}$$ and $$3x^2 + 2 = \tfrac{197}{25}$$.

$$y = \frac75 \cdot \frac{199}{197} = \frac{1393}{985} = 1.4142132$$

Here $$x^2 - 2 = -0.04$$ and $$3x^2 + 2 = 7.88$$, so $$y^2 - 2 = \tfrac{(-0.04)^3}{7.88^2} = \tfrac{-0.000064}{62.09} = -0.00000103$$.

(c) Square z and subtract 2.

$$\begin{aligned} z^2 - 2 &= \frac14\left(x^2 + 4 + \frac{4}{x^2}\right) - 2 \\[4pt] &= \frac14\left(x^2 - 4 + \frac{4}{x^2}\right) \\[4pt] &= \frac14\left(x - \frac2x\right)^2 = \frac{(x^2 - 2)^2}{4x^2} \end{aligned}$$

From $$\tfrac75$$: $$z = \tfrac12\left(\tfrac75 + \tfrac{10}{7}\right) = \tfrac{99}{70} = 1.4142857$$, and $$z^2 - 2 = \tfrac{0.04^2}{4 \cdot 1.96} = \tfrac{0.0016}{7.84} = 0.000204$$.

(d) The Babylonian rule squares the error of the square at every step: that is quadratic convergence, and the number of correct digits doubles. Dedekind's formula cubes it, and the number of correct digits triples. From the same start, one step leaves an error of 0.0002 with the first rule and of 0.000001 with the second. There is a second difference. The square in $$z^2 - 2$$ is never negative, so the Babylonian rule lands above $$\sqrt2$$ from either side. The cube keeps its sign, so Dedekind's formula stays on the side where it started. That is what he needed: a larger member from a member, and a lower ceiling from a ceiling.

**Check.** $$\left(\tfrac{1393}{985}\right)^2 = \tfrac{1{,}940{,}449}{970{,}225}$$, and $$2 \cdot 970{,}225 = 1{,}940{,}450$$. The square is short of 2 by $$\tfrac{1}{970{,}225} = 0.00000103$$. ✓

**Answer:** (a) Both follow by putting the terms over one bottom. (b) $$y = \tfrac{1393}{985}$$, with $$y^2 - 2 = -0.00000103$$. (c) $$z = \tfrac{99}{70}$$, with $$z^2 - 2 = 0.000204$$. (d) Quadratic against cubic convergence, and Dedekind's formula stays on its side of $$\sqrt2$$.

</details>

**13.** Lesson 7.10 used that a continuous landscape over a disc has a lowest point. This problem proves it. Call a function f of two variables continuous if $$f(x_n, y_n)$$ goes to f(x, y) whenever $$x_n$$ goes to x and $$y_n$$ goes to y.

- (a) Let $$(x_n, y_n)$$ be points of the rectangle $$a \le x \le b$$, $$c \le y \le d$$. Show that some subsequence of the points converges in both coordinates, to a point of the rectangle.
- (b) Show that a continuous function on the rectangle has a smallest value.
- (c) Why does the same proof work on the disc $$x^2 + y^2 \le R^2$$? Where does it fail on the disc without its rim?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The numbers $$x_n$$ are a bounded sequence. By the Bolzano-Weierstrass theorem some subsequence of them converges, to some x. Now look at the $$y_n$$ with the same indices. They are a bounded sequence too, so a subsequence of this subsequence converges, to some y. Along it the first coordinates still go to x, because a part of a sequence that converges has the same limit (lesson 8.5). So along the second subsequence both coordinates converge. Limits keep "at most", so $$a \le x \le b$$ and $$c \le y \le d$$: the limit point lies in the rectangle.

(b) The three moves of Step 6, for the smallest value.

*The values have a floor.* If not, there would be points $$P_n$$ of the rectangle with $$f(P_n) < -n$$. By (a) a subsequence of the points converges to a point P of the rectangle, and by continuity the values along it go to f(P), a number. But they are below −n for larger and larger n. That cannot be.

*The greatest floor is reached.* Let m be the greatest lower bound of the values. For every n there is a point $$P_n$$ with $$f(P_n) < m + \tfrac1n$$. A subsequence converges to a point P of the rectangle, and the values along it go to f(P). They are squeezed between m and $$m + \tfrac1n$$, so their limit is m. Hence f(P) = m.

(c) The disc lies in the square from −R to R in both coordinates, so by (a) a subsequence of any points of the disc converges to some point (x, y) of that square. Is the limit in the disc? Every point of the sequence has $$x_n^2 + y_n^2 \le R^2$$. Squares and sums are continuous, so the left side goes to $$x^2 + y^2$$, and limits keep "at most": $$x^2 + y^2 \le R^2$$. The limit is in the disc, and (b) goes through word for word. The landscape of lesson 7.10 is the size of a polynomial, which is continuous. So it has a lowest point in the disc, and the gap in that proof is closed.

Without the rim the condition is $$x^2 + y^2 < R^2$$, and a strict inequality can be lost in the limit. The candidates may settle on a point of the rim, which is not allowed. The function f(x, y) = x on the disc without its rim shows it: its values have the greatest lower bound −R, and no point of the set reaches it.

**Check.** The moves were used in the order of Step 6: bounded gave the subsequence, closed kept the limit in the set, continuous carried the values to the limit. ✓

**Answer:** (a) Take a subsequence for the first coordinate and a subsequence of it for the second. (b) The three moves of Step 6. (c) The disc is bounded and contains its rim, so limits of its points stay in it. Without the rim a limit can fall on the rim.

</details>

## In a paper

Richard Dedekind, "Continuity and Irrational Numbers", 1872, in the English translation by Wooster Woodruff Beman in *Essays on the Theory of Numbers*, 1901.

In the autumn of 1858 Dedekind had to teach calculus for the first time, at the Polytechnic School in Zürich, and found that he could not prove its first theorem honestly. He says so in the preface:

> In discussing the notion of the approach of a variable magnitude to a fixed limiting value, and especially in proving the theorem that every magnitude which grows continually, but not beyond all limits, must certainly approach a limiting value, I had recourse to geometric evidences.

That theorem is the one of Step 3. Dedekind resolved to think until he had found what a proof of it has to stand on, and he records the day on which he succeeded: 24 November 1858. He published only in 1872. What he found is one sentence about the points of a line.

> If all points of the straight line fall into two classes such that every point of the first class lies to the left of every point of the second class, then there exists one and only one point which produces this division of all points into two classes, this severing of the straight line into two portions.

A division of this kind, made among numbers, he calls a cut. The essay then does three things. It shows that the fractions have cuts which no fraction produces, with the formula of Step 2 and problem 12. It creates a new number for every such cut, and so defines the real numbers. And it proves that the real numbers no longer have a cut without a number. In the last section the essay comes back to where it started. It states the theorem of the preface, proves it from the cuts, and states a second one beside it.

> If a magnitude x grows continually but not beyond all limits it approaches a limiting value.

After a short proof the essay goes on to its companion.

> If in the variation of a magnitude x we can for every given positive magnitude δ assign a corresponding position from and after which x changes by less than δ then x approaches a limiting value.

**Do it by hand.** Three things can be checked on paper.

*His principle is the least upper bound property.* Take a set S that has a member and an upper bound. Put every upper bound of S into the second class, and every other number into the first. Each number a of the first class is below each number b of the second: a is not an upper bound, so some member x is above it, and $$x \le b$$. By the principle one number α produces this division, so α is the largest number of the first class or the smallest of the second. It cannot be the largest of the first. If α were not an upper bound, some member x would be above it, and then the number halfway between α and x would not be an upper bound either. It would be in the first class and larger than α. So α is the smallest number of the second class: the least upper bound of S.

The road runs back as well. Given a division of all numbers into two classes of this kind, the first class has members and has upper bounds, namely all numbers of the second class. Its least upper bound is the number that produces the division. So the principle and the property of Step 2 are one guarantee in two wordings.

*His proof is the proof of Step 3.* For a magnitude x that grows and stays bounded, Dedekind puts into the second class every number that x stays below, and into the first class all others. These are the upper bounds and the numbers that are not upper bounds. The number that produces the cut cannot be the largest of the first class, "since x never ceases to grow", so it is the least of the second. Then, for any number below it, x is in the end above that number and below the limit. That is the argument with s − ε, in the words of 1872.

*His formula.* The essay gives the formula for the square root of any whole number D that is not a square:

$$\begin{aligned} &y = \frac{x\,(x^2 + 3D)}{3x^2 + D} \\[4pt] &\text{with}\quad y^2 - D = \frac{(x^2 - D)^3}{(3x^2 + D)^2} \end{aligned}$$

For D = 2 it is the formula of Step 2. The exercise below uses it for D = 3.

**Read the claims closely.**

*What is proved and what is assumed.* About the sentence on the points of a line Dedekind writes:

> I am utterly unable to adduce any proof of its correctness, nor has any one the power.

So for the line of geometry the sentence is an assumption, an axiom. For numbers it is a theorem in the essay, number IV of its fifth section, and it can be one because the real numbers were defined as cuts just before. These are the two ways of standing on the guarantee from Step 2, and the essay uses each for a different object. When you read that something "cannot be proved", look for the object the sentence is about.

*What the claim is not about.* Two sentences later:

> If space has at all a real existence it is not necessary for it to be continuous; many of its properties would remain the same even were it discontinuous.

The property belongs to the numbers we choose to calculate with. Whether physical space has it is a different question, and Dedekind does not claim to know. An author who marks the edge of his claim this clearly is rare, and the sentence is a good one to remember when a model is taken for the world.

*"Equivalent."* After proving the theorem about growing magnitudes the essay says:

> This theorem is equivalent to the principle of continuity

That is a stronger word than "follows from". It says that each of the two gives the other, which is the circle of "Where the formula comes from". The essay adds what the equivalence means in practice: the theorem fails as soon as a single real number is assumed to be missing. The exercise below takes one number away and watches it fail.

*"Changes by less than δ."* The second theorem is the Cauchy criterion in words, and the trap of Step 5 is in how it is read. "From and after which x changes by less than δ" does not mean that each step is smaller than δ. The proof in the essay makes the meaning plain: if x has the value a at that position, then afterwards x stays between a − δ and a + δ. All later values are compared with one value, and not each value with its neighbour. Note also the letter. Dedekind's δ plays the part that ε plays today. In the game of lesson 8.8 the role of a number counts and not its letter, and this is a case.

*A claim about what was known.* In the section on calculating with the new numbers the essay says that its definitions lead to

> real proofs of theorems (as, e. g., $$\sqrt{2}\cdot\sqrt{3}=\sqrt{6}$$), which to the best of my knowledge have never been established before.

Everybody had used that equation for centuries. The claim is that nobody had been in a position to prove it, because a proof needs a definition of what the product of two irrational numbers is, and there had been none. Note the hedge "to the best of my knowledge". It is a claim about the literature and not about mathematics, and it is worded as one.

*The tone.* Dedekind expects that his reader will be let down.

> the majority of my readers will be very much disappointed in learning that by this commonplace remark the secret of continuity is to be revealed.

The sentence on which calculus stands looks too plain to be worth saying. Most foundations do. What makes it deep is the list of things that fail without it, and the fractions show the whole list.

<details class="check" markdown="1">
<summary>Work it: a formula, a cut and a missing number</summary>

**Asked.** (a) Use Dedekind's formula for D = 3. Start from the upper bound x = 2, take one step, and check the result with the identity for $$y^2 - 3$$. (b) Let S be the set of all positive real numbers whose square is below 3. Describe the two classes of the cut that belongs to it, and say which class contains the number that produces the cut. (c) Take the number 1 away from the real line. Give a magnitude that grows continually, not beyond all limits, and approaches no limiting value in what is left.

**Work.** (a) With x = 2 and D = 3:

$$y = \frac{2\,(4 + 9)}{12 + 3} = \frac{26}{15} = 1.7333$$

The identity gives $$y^2 - 3 = \tfrac{(4 - 3)^3}{15^2} = \tfrac{1}{225} = 0.0044$$. Directly: $$\left(\tfrac{26}{15}\right)^2 = \tfrac{676}{225} = 3 + \tfrac{1}{225}$$. ✓ The new number is a lower upper bound: it is below 2, and its square is still above 3.

(b) The second class holds the upper bounds of S. These are the positive numbers whose square is at least 3. The first class holds everything else: all numbers that are 0 or negative, and the positive numbers whose square is below 3. The number that produces the cut is $$\sqrt3$$. Its square is 3, which is not below 3, so it is not a member of S. It is an upper bound, the least one, and it belongs to the second class.

(c) Take $$x_n = \tfrac{n}{n+1}$$: the values $$\tfrac12, \tfrac23, \tfrac34$$ and so on. They grow, and they stay below 2. On the full line they approach 1. On the line without 1 they approach nothing. Any other number L has a positive distance from 1, say d. From some index on the values are within $$\tfrac{d}{2}$$ of 1, and then they are more than $$\tfrac{d}{2}$$ away from L. So no number that is left is their limit.

**Check.** For (c) with L = 0.9: d = 0.1, and from n = 20 on the values are above 0.95, which is more than 0.05 away from 0.9. ✓

**Answer:** (a) $$y = \tfrac{26}{15}$$, with $$y^2 - 3 = \tfrac{1}{225}$$. (b) The second class is the positive numbers with a square of at least 3, and it contains $$\sqrt3$$ as its smallest number. (c) $$\tfrac{n}{n+1}$$ grows, stays below 2 and has no limit once 1 is removed.

</details>

## In code

Optional. Nothing later depends on it.

Python can calculate with exact fractions, so it can show the world of Step 2 in which fractions are all there is. The program halves for $$x^2 = 2$$ in that world, then uses Dedekind's step, and at the end looks at the two machine numbers next to the place where $$\sqrt2$$ would be.

```python
import math
from fractions import Fraction


def halve(lo, hi, rounds):
    """Halving for x^2 = 2 in exact fractions."""
    for _ in range(rounds):
        mid = (lo + hi) / 2
        if mid * mid < 2:
            lo = mid
        else:
            hi = mid
    return lo, hi


def dedekind(x, d=2):
    """One step of Dedekind's formula for the square root of d."""
    return x * (x * x + 3 * d) / (3 * x * x + d)


def digits(n):
    return len(str(n))


def miss(x, d=2):
    """How far the square of the fraction x is from d."""
    return abs(float(x * x - d))


if __name__ == "__main__":
    print("Halving in exact fractions")
    for rounds in (10, 100, 1000):
        lo, hi = halve(Fraction(1), Fraction(2), rounds)
        size = digits(lo.denominator)
        print(f"{rounds:>5} rounds: the left end has a bottom of {size} digits")
    print("Is one of the ends a solution?", lo * lo == 2 or hi * hi == 2)

    print("Dedekind's step, from the member 1")
    x = Fraction(1)
    for step in range(1, 6):
        x = dedekind(x)
        size = digits(x.denominator)
        print(f"step {step}: digits below {size:>3}, miss {miss(x):.1e}")

    print("Machine numbers next to the place")
    top = math.sqrt(2)
    below = math.nextafter(top, 0)
    print(repr(below), "has the square", repr(below * below))
    print(repr(top), "has the square", repr(top * top))
```

```text
Halving in exact fractions
   10 rounds: the left end has a bottom of 3 digits
  100 rounds: the left end has a bottom of 30 digits
 1000 rounds: the left end has a bottom of 300 digits
Is one of the ends a solution? False
Dedekind's step, from the member 1
step 1: digits below   1, miss 4.0e-02
step 2: digits below   3, miss 1.0e-06
step 3: digits below  10, miss 1.7e-20
step 4: digits below  31, miss 7.8e-62
step 5: digits below  93, miss 7.5e-186
Machine numbers next to the place
1.414213562373095 has the square 1.9999999999999996
1.4142135623730951 has the square 2.0000000000000004
```

A thousand rounds of halving give an interval of the width $$2^{-1000}$$, and neither end solves the equation. No end ever will. Dedekind's step comes much closer much faster, and the bottoms of its fractions triple in length with every step, but its miss is never 0 either. And the two machine numbers lie on either side of the place, with nothing between them.

**Your turn.** Add the Babylonian rule of lesson 5.6, and compare the two rules step by step by the number of zeros behind the decimal point of the miss. Then run Dedekind's step for the square root of 3 from below and from above at once, and watch the members and the ceilings close in.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def babylon(x, d=2):
    """One step of the Babylonian rule for the square root of d."""
    return (x + d / x) / 2


def zeros(x, d=2):
    """How many zeros follow the decimal point in the miss."""
    return int(-math.log10(miss(x, d)))


print("zeros behind the decimal point in the miss, step by step")
x = y = Fraction(1)
for step in range(1, 6):
    x, y = babylon(x), dedekind(y)
    print(f"step {step}: Babylonian {zeros(x):>3}, Dedekind {zeros(y):>3}")

print("members and ceilings for the square root of 3")
low, high = Fraction(1), Fraction(2)
for step in range(1, 4):
    low, high = dedekind(low, 3), dedekind(high, 3)
    print(f"step {step}: {float(low):.12f} < root < {float(high):.12f}")
print("every member below every ceiling:", low < high)
```

```text
zeros behind the decimal point in the miss, step by step
step 1: Babylonian   0, Dedekind   1
step 2: Babylonian   2, Dedekind   5
step 3: Babylonian   5, Dedekind  19
step 4: Babylonian  11, Dedekind  61
step 5: Babylonian  23, Dedekind 185
members and ceilings for the square root of 3
step 1: 1.666666666667 < root < 1.733333333333
step 2: 1.732026143791 < root < 1.732050807744
step 3: 1.732050807569 < root < 1.732050807569
every member below every ceiling: True
```

The count of zeros roughly doubles with every Babylonian step and roughly triples with every step of Dedekind's formula, as problem 12 found from the identities. For the square root of 3 the members and the ceilings agree to twelve decimals after three steps. They are fractions all the way, and the number they close in on is not one.

</details>
