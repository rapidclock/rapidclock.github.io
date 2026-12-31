---
title: "The Exact Definition"
description: "The sentence 'for every epsilon there is a delta' says exactly what it means that values settle on a number. You learn to read it as a game between a doubter and yourself, to find the index N or the distance delta that answers a given tolerance, to write the short proof that it always works, to say exactly what it means that a limit fails, and to read the same sentence in its other forms: one-sided, at infinity, infinite, continuous and uniform. This is the form in which papers state every result about approximation and convergence."
level: Intermediate
time: 3 h
math: true
prereqs:
  - /math/limits-and-continuity/limits-of-sequences/
  - /math/limits-and-continuity/computing-limits/
  - /math/limits-and-continuity/continuity-and-the-intermediate-value-theorem/
  - /math/reading-and-reasoning/quantifiers/
  - /math/advanced-algebra/inequalities-as-tools/
next:
  - /math/limits-and-continuity/what-the-real-numbers-guarantee/
---

## The problem

A pharmacy buys a new balance. To test it, the pharmacist puts a test weight of exactly 200.00 grams on the pan. The pan bounces, as every pan does, and the reading swings around 200 while the swings die away. A good model of the reading, t seconds after the hand lets go of the weight, is

$$r(t) = 200 + 30\,e^{-2t} \cos(15\,t) \text{ grams}$$

The balance must decide by itself when the reading has settled, because then it freezes the display and beeps. The designer of its program reasoned like this: a reading that has settled no longer changes. So the program takes a reading 50 times a second, and it freezes the display as soon as two readings in a row differ by less than 0.01 grams.

The pharmacist puts the weight on. After 0.42 seconds the balance beeps and shows **212.95 grams**.

Nothing is broken. The reading was 212.943 at 0.40 seconds and 212.949 at 0.42 seconds, and these differ by less than 0.01. The pan was at the top of its first upward swing, and at the top of a swing every moving thing stands still for a moment. The designer's sentence, "it no longer changes", was true for a fiftieth of a second. A pharmacist who trusts the beep weighs out powders that are more than 6% off.

A colleague proposes a second rule: freeze when the readings get closer and closer to a value. But to which value? Between 0.20 and 0.41 seconds the readings climb from 180.09 to 213.10. In that stretch they get closer and closer to 220, and to 250, and to a million. And after 0.41 seconds they move away from 200 again and again, every time the pan swings out. The second rule cannot even be programmed, because it does not say what to check.

The data sheet of a good balance says it differently. It reads: *settling time 4 seconds to within 0.01 grams*. That means: from 4 seconds on, the reading is within 0.01 grams of the final value, and it stays there. For the model this can be checked. The cosine never has a size above 1, so

$$\lvert r(t) - 200 \rvert \le 30\,e^{-2t}$$

and $$30\,e^{-2t}$$ is below 0.01 as soon as $$e^{2t}$$ is above 3,000, which is from $$t = \tfrac12 \ln 3000 = 4.003$$ seconds on. The same calculation answers every other tolerance.

| stay within | 1 g | 0.1 g | 0.01 g | 0.001 g |
| --- | --- | --- | --- | --- |
| from this time on | 1.70 s | 2.85 s | 4.00 s | 5.15 s |

{% include figure.html name="eps-balance" caption="The reading of the balance. It beeps at the top of the first swing, where two readings in a row nearly agree. The band is the tolerance of one gram around 200. From 1.70 seconds on the reading stays inside it." %}

Each further decimal place costs another 1.15 seconds, and for every tolerance, however small, there is a time from which on the reading stays within it. That last sentence is what "the reading settles on 200" means. Lesson 8.5 said it for sequences in ordinary words, and lessons 8.2, 8.3 and 8.7 argued with "as close as you like" and "near enough" and promised that every such phrase would be made exact.

This lesson writes the sentence in symbols and puts it to work. The symbols matter for a practical reason. Every result about approximation, convergence, stability or error in a paper is stated in this form: for every tolerance there is a something such that from there on everything stays within the tolerance. Who can read that sentence, play it through with numbers and say what its failure would look like can read the result. Who cannot is left with "it gets close", which is the sentence that made the balance beep.

**How do you say "the values settle on L" so exactly that a doubter can test it, a program can check it and a proof can use it?**

## Building the idea

### Step 1: Three sentences that do not work

Everyday language offers three ways to say that values go to a number L. Each one fails, and each failure shows a piece of what the right sentence must contain.

**"The values get closer and closer to L."** The terms of $$\tfrac1n$$ are 1, 0.5, 0.33, 0.25 and so on. Each one is closer to −1 than the one before, so they get closer and closer to −1. Their limit is 0. Getting closer says nothing about how close. And it is not needed either: the readings of the balance move away from 200 at every outward swing, and still they settle on 200. So does the sequence 2, 0.5, 0.67, 0.25, 0.4, 0.17 and so on, which is $$\tfrac2n$$ for odd n and $$\tfrac1n$$ for even n. Every second step takes it further from 0, and its limit is 0.

**"The values come as close to L as you like."** The sequence 1, −1, 1, −1 and so on comes as close to 1 as you like. It is equal to 1 at every second term. It has no limit (lesson 8.5), because it also leaves again every time. What is missing is "and stay there".

**"The values approach L and never reach it."** The sequence 5, 5, 5 and so on has the limit 5 and reaches it at once. The reading of the balance is exactly 200 whenever the cosine is 0, which happens nearly five times a second. Whether a limit is reached or not plays no part.

{% include figure.html name="eps-three" caption="Three sequences against three sentences. The first gets closer and closer to −1 and does not go there. The second is as close to 1 as you like, again and again, and does not stay. The third goes to 0 although every second step takes it further away." %}

What survives is the sentence of lesson 8.5: for every tolerance there is an index from which on every term stays within the tolerance of L. It has two halves, and the earlier lessons had a phrase for each.

- *As close as you like.* The tolerance is somebody else's choice. It can be one gram or a millionth of a gram, and you do not get a say.
- *Near enough*, or *late enough*. The index, or the time, or the distance from a place, is your answer. It may depend on the tolerance that was named.

The whole content of the definition is the order of these two: first the tolerance is named, then you answer.

### Step 2: The sentence for sequences

Two Greek letters are used for this all over mathematics, and it helps to adopt them: ε, epsilon, for the tolerance, and δ, delta, for a distance on the input side. Lesson 2.1 already noted the habit that these two letters stand for something small.

> The sequence $$a_n$$ has the limit L if for every $$\varepsilon > 0$$ there is an index N such that $$\lvert a_n - L \rvert < \varepsilon$$ for every $$n \ge N$$.

With the signs of lesson 2.4 the sentence is one line:

$$\forall\, \varepsilon > 0 \quad \exists\, N \quad \forall\, n \ge N: \quad \lvert a_n - L \rvert < \varepsilon$$

Read it piece by piece. $$\lvert a_n - L \rvert$$ is the distance between the term and L (lesson 5.10), so $$\lvert a_n - L \rvert < \varepsilon$$ says that $$a_n$$ lies between L − ε and L + ε. The three signs in front say who chooses what, and in which order.

Lesson 2.4 taught you to read such a line as a game. A doubter names an ε. You answer with an N. Then the doubter may pick any n from N on, and you win if that term is within ε of L. The sequence has the limit L exactly when you can win every time, and that takes more than luck: you need a rule that turns every ε into an N. Lesson 2.4 played this game once, for $$\tfrac1n$$, and called it the seed of the limits.

Here is a full round, for

$$a_n = \frac{3n + 1}{n + 2} \qquad\text{and the claim that its limit is 3.}$$

**Scratch work.** Start at the goal and work backwards to n.

$$\lvert a_n - 3 \rvert = \left\lvert \frac{3n + 1 - 3(n + 2)}{n + 2} \right\rvert = \frac{5}{n + 2}$$

This is below ε exactly when $$n + 2 > \tfrac{5}{\varepsilon}$$, which is $$n > \tfrac{5}{\varepsilon} - 2$$.

| the doubter names ε | 0.1 | 0.01 | 0.001 |
| --- | --- | --- | --- |
| n must be above | 48 | 498 | 4,998 |
| you answer N | 49 | 499 | 4,999 |

Test the first column: $$a_{48} = \tfrac{145}{50} = 2.9$$, which is exactly 0.1 away and so not yet within the tolerance, and $$a_{49} = \tfrac{148}{51} = 2.902$$, which is.

**The proof.** The scratch work found the rule. The proof states the rule and shows that it wins, in the order of the game.

> Let ε > 0 be given. Choose a whole number N above $$\tfrac{5}{\varepsilon} - 2$$. Let $$n \ge N$$. Then $$n + 2 > \tfrac{5}{\varepsilon}$$, so $$\lvert a_n - 3 \rvert = \tfrac{5}{n + 2} < \varepsilon$$.

Every proof of this kind has these four parts, and each part is one move of the game.

1. *Let ε > 0 be given.* You do not choose ε, and you may assume nothing about it except that it is positive.
2. *Choose N.* Your rule. It may use ε. It may not use n, because n is named after it.
3. *Let n ≥ N.* Any such n, not a convenient one.
4. A chain that ends in "< ε".

The scratch work ran from the goal back to n, and the proof runs from n forward to the goal. That is safe only if every step of the scratch work can be walked in the forward direction. Here each step was "exactly when", so it can.

You have three freedoms, and using them makes these proofs short.

- **N does not have to be the smallest.** If 49 wins against ε = 0.1, so do 50 and 1,000. The definition asks for some N, not for the best.
- **You may make the distance larger before you solve.** $$\tfrac{5}{n+2}$$ is less than $$\tfrac5n$$, and $$\tfrac5n < \varepsilon$$ for $$n > \tfrac5\varepsilon$$. So "choose N above $$\tfrac5\varepsilon$$" is a correct rule too, and a simpler one. When the exact distance is an ugly expression, replace it by a larger and simpler one that still goes to 0.
- **The small print does not matter.** "< ε" or "≤ ε", "n ≥ N" or "n > N", N a whole number or any real number: all versions define the same limits. If you can get the distance to be at most ε for every ε, you can get it below ε by answering the doubter's ε with the N that belongs to $$\tfrac\varepsilon2$$.

One thing is not free: the order. Swap the first two signs and read the result.

$$\exists\, N \quad \forall\, \varepsilon > 0 \quad \forall\, n \ge N: \quad \lvert a_n - L \rvert < \varepsilon$$

Now a single N must serve every tolerance at once. From that N on, the distance $$\lvert a_n - L \rvert$$ is below every positive number, so it is 0. This sentence says that the sequence is equal to L from some index on. It is true of 7, 3, 5, 5, 5, 5 and so on, and false of $$\tfrac1n$$. Two signs changed places, and a statement about going to a number turned into a statement about being there.

{% include figure.html name="eps-rule" caption="The sequence of the example with two tolerances. The wider band is entered for good at the index 5, the narrower one at the index 13. A limit is not one answer. It is a rule that has an answer for every band." %}

### Step 3: The sentence for functions

For a function at a place a, the input is no longer an index that runs off to infinity. It is a number x that comes near a. So the answer to the doubter is no longer "from N on". It is "within the distance δ of a".

> The function f has the limit L at the place a if for every $$\varepsilon > 0$$ there is a $$\delta > 0$$ such that $$\lvert f(x) - L \rvert < \varepsilon$$ for every x with $$0 < \lvert x - a \rvert < \delta$$.

$$\begin{aligned} &\forall\, \varepsilon > 0 \\[4pt] &\exists\, \delta > 0 \\[4pt] &\forall\, x: \\[4pt] &0 < \lvert x - a \rvert < \delta \ \Rightarrow\ \lvert f(x) - L \rvert < \varepsilon \end{aligned}$$

Papers and textbooks call this sentence the **epsilon-delta definition** of a limit, and the sentence of Step 2 the epsilon-N definition, after the letters in them.

The game is the same. The doubter names a tolerance ε for the output. You answer with a tolerance δ for the input. Then the doubter picks any x that is within δ of a and is not a itself, and you win if f(x) is within ε of L.

This is the picture of lesson 8.7 with letters on it. The doubter draws a band of half the height ε around L. You answer with a window of half the width δ around a. You win if the graph over the window lies inside the band.

{% include figure.html name="eps-window" caption="The band is the doubter's, the window is yours. On the left the window answers the band: over the window, the graph stays inside. On the right the doubter has named a narrower band, and the old window fails. A narrower window answers it." %}

The condition $$0 < \lvert x - a \rvert$$ leaves out the place itself. That is the rule of lesson 8.2: a limit never looks at the place. The function may have another value there, or none. All the other x are inputs at which f has a value. At an end of the domain, such as 0 for the root, only the side inside the domain is asked, as in lesson 8.7. If you drop the "0 <" and put f(a) in the place of L, you get the definition of lesson 8.7 in symbols:

> f is continuous at a if for every $$\varepsilon > 0$$ there is a $$\delta > 0$$ such that $$\lvert f(x) - f(a) \rvert < \varepsilon$$ for every x with $$\lvert x - a \rvert < \delta$$.

"The change of the output can be made as small as you like" is the "for every ε". "By keeping the change of the input small enough" is the "there is a δ".

For a straight line the rule can be read off. Take $$f(x) = 4x - 5$$ at a = 3, where the limit should be 7.

$$\lvert f(x) - 7 \rvert = \lvert 4x - 12 \rvert = 4\,\lvert x - 3 \rvert$$

This is below ε exactly when $$\lvert x - 3 \rvert < \tfrac\varepsilon4$$. So δ is $$\tfrac\varepsilon4$$.

> Let ε > 0 be given. Choose $$\delta = \tfrac\varepsilon4$$. Let x be a number with $$0 < \lvert x - 3 \rvert < \delta$$. Then $$\lvert f(x) - 7 \rvert = 4\,\lvert x - 3 \rvert < 4\delta = \varepsilon$$.

The same four parts, with δ in the place of N. For a line with the slope m the rule is $$\delta = \tfrac{\varepsilon}{\lvert m \rvert}$$: an error of the input is multiplied by the size of the slope. The steeper the line, the more exactly the input must be held. A level line, with m = 0, makes no demand at all, and any δ wins.

### Step 4: Finding δ on a curve

On a curve the steepness changes from place to place, and the rule is no longer one division. Take $$f(x) = x^2$$ at a = 3, where the limit is 9.

**With one tolerance.** Let the doubter name ε = 0.5. Then x² must lie between 8.5 and 9.5, and since x is near 3 and positive, x must lie between $$\sqrt{8.5} = 2.9155$$ and $$\sqrt{9.5} = 3.0822$$. To the left of 3 there is room for 0.0845, and to the right only for 0.0822. A window reaches equally far to both sides, so it must fit into the smaller room.

$$\delta = 0.0822 \quad\text{answers}\quad \varepsilon = 0.5$$

and so does every smaller δ.

{% include figure.html name="eps-square" caption="The square near 3, with the band from 8.5 to 9.5. The curve gets steeper to the right, so the band is used up sooner on the right side. The window takes the smaller of the two distances." %}

**With every tolerance.** Solving the inequalities exactly works here, but it gets hard quickly, and it is not needed. There is a method that asks for less and works for every polynomial and for much else. Split off the distance $$\lvert x - 3 \rvert$$, and put a ceiling on what is left.

$$\lvert x^2 - 9 \rvert = \lvert x - 3 \rvert \cdot \lvert x + 3 \rvert$$

The first factor is yours to make small. The second is near 6 when x is near 3, but it is not a fixed number, and that is the whole difficulty. Get rid of it by a promise that you make before the game starts: whatever ε is named, δ will be at most 1. Then x lies between 2 and 4, so $$\lvert x + 3 \rvert$$ is below 7, and

$$\lvert x^2 - 9 \rvert < 7\,\lvert x - 3 \rvert$$

The right side is below ε when $$\lvert x - 3 \rvert < \tfrac\varepsilon7$$. There are now two demands on δ, the promise and this one, and the smaller of the two numbers meets both.

$$\delta = \min\!\left(1, \tfrac{\varepsilon}{7}\right)$$

> Let ε > 0 be given. Choose $$\delta = \min\!\left(1, \tfrac\varepsilon7\right)$$. Let x be a number with $$0 < \lvert x - 3 \rvert < \delta$$. Since δ is at most 1, x lies between 2 and 4, so $$\lvert x + 3 \rvert < 7$$. Since δ is at most $$\tfrac\varepsilon7$$, $$\lvert x^2 - 9 \rvert = \lvert x - 3 \rvert \cdot \lvert x + 3 \rvert < \tfrac\varepsilon7 \cdot 7 = \varepsilon$$.

Two checks against what you already know.

For ε = 0.5 the rule gives $$\tfrac{0.5}{7} = 0.0714$$. The largest δ that wins was 0.0822. The rule is safe and not sharp, and the first freedom of Step 2 says that this is allowed.

The promise is not decoration. Let the doubter name the generous tolerance ε = 10. Without the promise the rule would give $$\delta = \tfrac{10}{7} = 1.43$$. Then x = 4.42 is allowed, and $$4.42^2 = 19.54$$ is 10.54 away from 9. The ceiling 7 was only valid inside the promised window, and outside it the proof has nothing to stand on. With the promise, δ is 1, and x² stays between 4 and 16.

The method in three lines:

1. Write $$\lvert f(x) - L \rvert$$ as $$\lvert x - a \rvert$$ times a rest.
2. Promise δ ≤ 1, or any other convenient number, and find a ceiling K for the rest inside that window.
3. Choose $$\delta = \min\!\left(1, \tfrac{\varepsilon}{K}\right)$$.

Where the rest has no ceiling inside the window, as for $$\tfrac1x$$ with a window that reaches down to 0, make the promise stricter until it has one. In Example 1 the promise δ ≤ 1 is strict enough to keep the bottom of a fraction away from 0. In problem 2 (d) it is not, and you have to choose a smaller one.

### Step 5: Saying that a limit fails

A definition that is written with the signs of lesson 2.4 can be negated by the rules of lesson 2.4: flip every sign, keep the order, and negate the sentence at the end. So "L is not the limit of f at a" is

$$\begin{aligned} &\exists\, \varepsilon > 0 \\[4pt] &\forall\, \delta > 0 \\[4pt] &\exists\, x: \\[4pt] &0 < \lvert x - a \rvert < \delta \ \text{ and } \ \lvert f(x) - L \rvert \ge \varepsilon \end{aligned}$$

In the game the roles are swapped. Now you name one tolerance. Whatever window the other side offers, you find a point in it whose value is outside the band.

This is worth reading twice, because it settles what counts as evidence.

- **To refute a limit, one tolerance is enough.** You choose it, and you choose it to suit yourself.
- **To prove a limit, no list of tolerances is enough.** A rule for every ε is needed. Winning against 0.1, 0.01 and 0.001 proves nothing about 0.0001.

Lesson 8.2 said that a table is evidence and never proof. This is the reason, and it holds for refuting too. The one tolerance is yours, but the bad point must be there in every window, however narrow, and a table has a nearest row. What happens still nearer to the place, it does not say. A refutation needs a reason that covers all windows, as in the next example.

Take a switch: s(x) = 0 for x < 0 and s(x) = 1 for $$x \ge 0$$. In the words of lesson 8.7 it has a jump at 0. Somebody claims that its limit at 0 is 1. Name $$\varepsilon = \tfrac12$$. For any δ the point $$x = -\tfrac\delta2$$ is inside the window, and its value 0 is a whole unit away from 1. The claim is refuted.

More is true: no number L is the limit. Every window around 0 holds points with the value 0 and points with the value 1. If both values were within $$\tfrac12$$ of the same L, the triangle inequality of lesson 5.10 would give

$$1 = \lvert 1 - 0 \rvert \le \lvert 1 - L \rvert + \lvert L - 0 \rvert < \tfrac12 + \tfrac12 = 1$$

and 1 is not below 1. This is the standard way to show that there is no limit at all: **find two values that keep turning up, however narrow the window or however late the index, and that are at least twice some ε apart.** It works the same way for the sequence 1, −1, 1, −1, with ε = 1: the terms 1 and −1 are 2 apart and cannot both be within 1 of one number.

{% include figure.html name="eps-fail" caption="The switch at 0, with a band of the same height around three candidates for the limit. The band is drawn a little narrower than the one half of the text, so that it is plain what lies outside. Whichever candidate is tried, every window holds points whose values lie outside the band." %}

The program of the balance can now be judged in these words. It checked that two neighbouring readings were within 0.01 of each other. The definition asks that all readings from some time on are within 0.01 of L. Those are different sentences. There is a correct test that does not need to know L, and it compares every later reading with every other later reading, not only neighbours. Lesson 8.9 comes back to it.

### Step 6: One template, many limits

Lessons 8.2 to 8.5 met limits from one side, limits at infinity, infinite limits and limits of sequences. Each has its exact sentence, and all the sentences are cut from one template: for every demand on the output there is a restriction of the input under which the demand is met. Only the demand and the restriction change.

| statement | the doubter names | you answer | you win if |
| --- | --- | --- | --- |
| $$a_n \to L$$ | ε > 0 | an index N | $$n \ge N$$ gives $$\lvert a_n - L \rvert < \varepsilon$$ |
| $$f(x) \to L$$ at a | ε > 0 | δ > 0 | $$0 < \lvert x - a \rvert < \delta$$ gives $$\lvert f(x) - L \rvert < \varepsilon$$ |
| the same from the right | ε > 0 | δ > 0 | $$a < x < a + \delta$$ gives $$\lvert f(x) - L \rvert < \varepsilon$$ |
| $$f(x) \to L$$ as $$x \to \infty$$ | ε > 0 | a number M | x > M gives $$\lvert f(x) - L \rvert < \varepsilon$$ |
| $$f(x) \to \infty$$ at a | a bound B | δ > 0 | $$0 < \lvert x - a \rvert < \delta$$ gives f(x) > B |
| $$a_n \to \infty$$ | a bound B | an index N | $$n \ge N$$ gives $$a_n > B$$ |

"Near a" becomes "within δ of a". "Far out" becomes "beyond M". "Close to L" becomes "within ε of L", and "large" becomes "above B". Lesson 8.4 had these sentences in words, in one table. Nothing has changed except that every vague word now has a letter that somebody must name.

Two of the rows, played once each.

*The balance.* "r(t) goes to 200 as t goes to infinity" is the fourth row. The doubter names ε. The opening found the answer: $$M = \tfrac12 \ln\tfrac{30}{\varepsilon}$$. For t beyond M, $$\lvert r(t) - 200 \rvert \le 30\,e^{-2t} < 30\,e^{-2M} = \varepsilon$$. The settling time on a data sheet is the M that belongs to the ε on the same line of the data sheet.

*A pole.* "$$\tfrac{1}{x^2}$$ goes to ∞ at 0" is the fifth row. The doubter names a bound, say B = 1,000,000. You need $$\tfrac{1}{x^2} > B$$, which is $$x^2 < \tfrac1B$$, so $$\delta = \tfrac{1}{\sqrt{B}} = 0.001$$ wins, and in general $$\delta = \tfrac{1}{\sqrt B}$$ for every positive B. A bound that is 0 or negative is no demand at all, and any δ wins. Here a larger B is the harder demand, where before it was a smaller ε.

When a paper states a sentence of this kind that you have not seen before, four questions take it apart.

1. Who names what, and in which order?
2. What may each answer depend on? Everything that was named before it, and nothing that is named after it.
3. What is promised at the end?
4. What would the negation say? That is what a failure would look like.

### Step 7: What the answer may depend on

The second of those questions deserves a step of its own, because one word in papers turns on it.

In the definition of a limit at a, the δ is named after ε, and the place a was fixed before the game began. So δ may depend on ε and on a. It may not depend on x, which comes last. Go back to the square and let the place move. At a place a > 0 the method of Step 4 gives $$\lvert x^2 - a^2 \rvert = \lvert x - a \rvert \cdot \lvert x + a \rvert$$, and with the promise δ ≤ 1 the second factor is below 2a + 1.

| place a | 3 | 100 | 10,000 |
| --- | --- | --- | --- |
| a δ that wins | $$\min\!\left(1, \tfrac{\varepsilon}{7}\right)$$ | $$\min\!\left(1, \tfrac{\varepsilon}{201}\right)$$ | $$\min\!\left(1, \tfrac{\varepsilon}{20{,}001}\right)$$ |

The same tolerance on the output needs a stricter and stricter tolerance on the input as the place moves out. And no cleverness repairs that. Suppose one δ answered ε = 1 at every place. Take $$x = a + \tfrac\delta2$$. Then $$x^2 - a^2 = a\,\delta + \tfrac{\delta^2}{4}$$, which is above 1 as soon as a is above $$\tfrac1\delta$$. So far enough out, that δ fails.

On a stretch that ends, it is different. For x and a between 0 and 10, $$\lvert x + a \rvert$$ is at most 20, so

$$\lvert x^2 - a^2 \rvert \le 20\,\lvert x - a \rvert$$

and $$\delta = \tfrac{\varepsilon}{20}$$ wins at every place of the stretch at once.

> A function is **uniformly continuous** on a set if for every $$\varepsilon > 0$$ there is one $$\delta > 0$$ that wins at every place of the set: $$\lvert f(x) - f(y) \rvert < \varepsilon$$ for all x and y in the set with $$\lvert x - y \rvert < \delta$$.

The square is uniformly continuous on the interval from 0 to 10 and not on the whole line. In symbols, the difference to "continuous at every place" is again only an order. Continuous at every place: for every a and every ε there is a δ. Uniformly: for every ε there is a δ that serves every a.

{% include figure.html name="eps-uniform" caption="The same band height at two places of the square. Where the curve is steeper, the window that answers the band is narrower. Along the whole line no window is narrow enough for all places." %}

This is how to read the word in a paper. **"Uniformly" means that an answer does not depend on something it might have depended on.** "Uniformly in x" says that one δ, or one N, serves every x.

The same question arises for a sequence of functions. Take $$f_n(x) = x^n$$ for x between 0 and 1, the ends not included. For each x the values go to 0, and against ε = 0.01 the index must be above $$\tfrac{\ln 0.01}{\ln x}$$.

| x | 0.9 | 0.99 | 0.999 |
| --- | --- | --- | --- |
| first index N with $$x^N < 0.01$$ | 44 | 459 | 4,603 |

Every x has its N, and no N serves all x. The functions go to 0 at every place, and not uniformly. A paper that claims an approximation "uniformly on the unit cube", as the one at the end of this lesson does, claims the stronger thing: one approximation that is within ε at every point at once.

One fact, without its proof for now: a function that is continuous at every place of a closed interval $$[a, b]$$ is uniformly continuous on it. The proof needs the tools of lesson 8.9, and Stage 10 leans on the fact when it builds the integral.

## Where the formula comes from

A definition is not derived. It is chosen, and what can be shown is why this one was chosen. The idea is in a paper of Bernard Bolzano from 1817, which [the lab of this stage](/math/limits-and-continuity/paper-lab/) reads, and in the textbook that Augustin-Louis Cauchy wrote for his students in Paris in 1821. The form with ε and δ became the standard through the lectures of Karl Weierstrass in Berlin in the 1860s. It answers the objection of lesson 8.1, where Berkeley mocked quantities that were treated as zero and as not zero in the same calculation. Nothing in the sentence is infinitely small. ε and δ are ordinary positive numbers, and each line of a proof is ordinary arithmetic with inequalities.

The test of the definition is that every argument of this stage that said "near enough" goes through with it, and nothing in the argument has to change. Here are those arguments again, with every tolerance named.

**A limit is unique.** Suppose the sequence $$a_n$$ had two limits, L and M, and they were different. Name $$\varepsilon = \tfrac12 \lvert L - M \rvert$$, half their distance. From some index $$N_1$$ on the terms are within ε of L, and from some index $$N_2$$ on within ε of M. Take an n beyond both. Then

$$\lvert L - M \rvert \le \lvert L - a_n \rvert + \lvert a_n - M \rvert < 2\varepsilon = \lvert L - M \rvert$$

A number is not below itself. So there are no two limits. The bands around L and M do not overlap, and no term can be in both.

**The sum law.** Let f have the limit L and g the limit M at a. Let ε > 0 be given. Lesson 8.3 said: ask each function for half the tolerance. In symbols: there is a $$\delta_1$$ that answers $$\tfrac\varepsilon2$$ for f, and a $$\delta_2$$ that answers $$\tfrac\varepsilon2$$ for g. Choose $$\delta = \min(\delta_1, \delta_2)$$, "the stricter of the two". For x with $$0 < \lvert x - a \rvert < \delta$$ both answers apply, and the triangle inequality gives

$$\begin{aligned} &\lvert f(x) + g(x) - (L + M) \rvert \\[4pt] &\quad \le \lvert f(x) - L \rvert + \lvert g(x) - M \rvert < \tfrac\varepsilon2 + \tfrac\varepsilon2 = \varepsilon \end{aligned}$$

For sequences the proof is the same with $$N = \max(N_1, N_2)$$, the later of two indices in place of the smaller of two distances.

Two things in this short proof are worth a second look. The roles changed. When you prove a limit, ε is given to you. When you use a limit that is already known, as the limits of f and g were used here, you are the doubter, and you may name any tolerance you like and are owed an answer. And the doubter's ε is a budget, which you may split among several parts as you please. Halves are a habit and nothing more.

**The product law.** Lesson 8.3 drew a rectangle with two strips:

$$f g - L M = (f - L)\,g + L\,(g - M)$$

Let ε > 0 be given. Three demands, each answered by its own δ.

1. $$\lvert g(x) - M \rvert < 1$$. Then $$\lvert g(x) \rvert < \lvert M \rvert + 1$$. This is a promise of the kind that Step 4 made: it puts a ceiling on the long side of the first strip.
2. $$\lvert f(x) - L \rvert < \dfrac{\varepsilon}{2\,(\lvert M \rvert + 1)}$$.
3. $$\lvert g(x) - M \rvert < \dfrac{\varepsilon}{2\,(\lvert L \rvert + 1)}$$. The "+ 1" is there so that the bottom is not 0 when L is 0.

Choose δ as the smallest of the three. Then

$$\begin{aligned} \lvert f g - L M \rvert &\le \lvert f - L \rvert \cdot \lvert g \rvert + \lvert L \rvert \cdot \lvert g - M \rvert \\[4pt] &< \tfrac\varepsilon2 + \tfrac\varepsilon2 \\[4pt] &= \varepsilon \end{aligned}$$

Lesson 8.3 tried it with L = 3, M = 4 and the tolerance 0.01. The recipe gives the demands $$\tfrac{0.01}{2 \cdot 5} = 0.001$$ on f and $$\tfrac{0.01}{2 \cdot 4} = 0.00125$$ on g, and the worst case $$3.001 \cdot 4.00125 = 12.0078$$ is within 0.01 of 12.

**The squeeze.** Let $$g \le f \le h$$ near a, and let g and h have the limit L. Let ε > 0 be given, let $$\delta_1$$ answer it for g and $$\delta_2$$ for h, and choose the smaller. Inside that window

$$L - \varepsilon < g(x) \le f(x) \le h(x) < L + \varepsilon$$

so f(x) is within ε of L.

**A continuous function of a continuous function.** Lesson 8.7 argued with a band that became a window and promised the symbols. Let g be continuous at a, and f continuous at b = g(a). Let ε > 0 be given.

- Because f is continuous at b, there is an η > 0 with $$\lvert f(y) - f(b) \rvert < \varepsilon$$ for every y with $$\lvert y - b \rvert < \eta$$.
- Now use η as the tolerance for g. Because g is continuous at a, there is a δ > 0 with $$\lvert g(x) - g(a) \rvert < \eta$$ for every x with $$\lvert x - a \rvert < \delta$$.

For such an x, the number y = g(x) is within η of b, and so $$\lvert f(g(x)) - f(g(a)) \rvert < \varepsilon$$. The answer of the first game became the question of the second. You will meet this pattern in papers constantly: an auxiliary tolerance, often called η or ε′, that is chosen in the middle of a proof to connect two statements.

**Limits keep "at most".** Lessons 8.5 and 8.7 used this: if $$a_n \le c$$ for every n and the sequence has the limit L, then $$L \le c$$. Suppose L were above c. Name ε = L − c, which is positive. From some index on, the terms are within ε of L, so they are above L − ε = c. That contradicts $$a_n \le c$$. Note what is not kept: $$\tfrac1n$$ is above 0 for every n, and its limit is not above 0. A limit can turn "<" into "≤", and nothing worse.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** The doubter names the tolerance, then you answer, and your answer may use everything named before it. A proof has four parts: let ε be given, choose, let x or n be any allowed one, and a chain that ends in "< ε". Find the rule by working backwards from the goal. If the distance is ugly, make it larger and simpler. If a factor will not sit still, promise a first window, put a ceiling on the factor there, and take the smaller of two numbers. To say that a limit fails, flip every sign. Then one tolerance is yours to choose.
</div>

## Worked by hand

### Example 1: The timing of a speed check

**Asked.** On a stretch of motorway the speed of every car is checked between two gantries that stand 2 kilometres apart. The system measures the time t in seconds that a car takes from the first to the second, and computes the speed

$$v(t) = \frac{7200}{t} \text{ km/h}$$

A car that takes exactly 72 seconds has driven at 100 km/h. The clocks of the two gantries are kept in step, though never perfectly.

- (a) How large may the error of the measured time be, so that the computed speed of this car is within 1 km/h of 100? And within 0.1 km/h?
- (b) Give a rule that answers every tolerance ε, and prove that it works.
- (c) The authority thinks of gantries that stand only 200 metres apart. What changes?

**Plan.** The tolerance on the speed is the ε, and the allowed error of the time is the δ. For (a), solve the inequalities exactly, find the room on each side of 72 and take the smaller. For (b), split off $$\lvert t - 72 \rvert$$. What is left will have t in the bottom, and that has no ceiling near t = 0, so the first promise must keep the window away from 0.

**Work.** (a) The speed is within 1 of 100 when $$99 < \tfrac{7200}{t} < 101$$. All numbers are positive, so taking reciprocals turns the inequalities round:

$$\begin{aligned} &\frac{7200}{101} < t < \frac{7200}{99}, \\[4pt] &\text{that is}\quad 71.2871 < t < 72.7273 \end{aligned}$$

Below 72 there is room for 0.7129 seconds, above 72 for 0.7273. The window must fit into the smaller room: δ = 0.71 seconds.

For the tolerance 0.1 the bounds are $$\tfrac{7200}{100.1} = 71.9281$$ and $$\tfrac{7200}{99.9} = 72.0721$$. The rooms are 0.0719 and 0.0721, and δ = 0.0719 seconds.

(b) Scratch work:

$$\left\lvert \frac{7200}{t} - 100 \right\rvert = \frac{\lvert 7200 - 100\,t \rvert}{t} = \frac{100}{t} \cdot \lvert t - 72 \rvert$$

Promise δ ≤ 1. Then t is above 71, and $$\tfrac{100}{t}$$ is below $$\tfrac{100}{71}$$. So the distance is below $$\tfrac{100}{71} \lvert t - 72 \rvert$$, and that is below ε when $$\lvert t - 72 \rvert < \tfrac{71}{100}\,\varepsilon$$.

$$\delta = \min(1,\ 0.71\,\varepsilon)$$

> Let ε > 0 be given. Choose $$\delta = \min(1, 0.71\,\varepsilon)$$. Let t be a time with $$\lvert t - 72 \rvert < \delta$$. Since δ ≤ 1, t is above 71, so $$\tfrac{100}{t} < \tfrac{100}{71}$$. Then $$\lvert v(t) - 100 \rvert = \tfrac{100}{t} \lvert t - 72 \rvert < \tfrac{100}{71} \cdot 0.71\,\varepsilon = \varepsilon$$.

(c) With 200 metres the formula is $$v = \tfrac{720}{t}$$, and 100 km/h is 7.2 seconds. For the tolerance 1 the lower bound is $$\tfrac{720}{101} = 7.1287$$, so the room is 0.0713 seconds. A section that is ten times shorter needs clocks that agree ten times better.

{% include figure.html name="eps-camera" caption="The computed speed against the measured time, near 72 seconds. The band is one km/h around 100. The curve falls more steeply on the left, so the room on the left is the smaller one, and it sets the window." %}

**Close.** This is how the definition is used outside mathematics: as a contract between two tolerances. The tolerance of the result is set by somebody else, here by the law. The tolerance of the measurement is what you must deliver, and the rule of (b) says how it follows. Three things carry over to every such contract. The room on the two sides differs, and the smaller one counts. The rule of the proof, 0.71 ε, is a little smaller than the exact answers 0.7129 and 0.0719, and it had only to be safe. And for small ε the rule is a plain proportion: the best factor is 0.72, as the exact answer 0.0719 for the tolerance 0.1 shows. It is one over the steepness of the curve at 72, and 0.71 is that number with a small safety margin. Stage 9 turns this observation into a tool.

**Check.** At t = 72.71 the speed is $$\tfrac{7200}{72.71} = 99.02$$, and at t = 71.29 it is 101.00 to two decimals, just inside. Both are within 1 of 100.

**Answer:** (a) 0.71 seconds, and 0.0719 seconds. (b) $$\delta = \min(1, 0.71\,\varepsilon)$$. (c) The allowed timing error shrinks to 0.071 seconds.

### Example 2: Your move. How long must the receiver average?

**Asked.** A surveyor sets a satellite receiver on a fixed point. It takes one position fix a second and reports the average of all fixes so far. After n fixes the error of the average is at most

$$e_n = \frac{12}{n} + \frac{3}{\sqrt n} \text{ metres}$$

The first part is a start-up error that fades. The second is noise that averages out.

- (a) After how many fixes is the error surely below 0.5 metres?
- (b) And below 0.05 metres?
- (c) Give a rule that answers every ε, and prove that $$e_n$$ goes to 0.
- (d) Is your N the smallest that works? Does that matter?

**Plan.** The error has two parts that shrink at different speeds. Solving $$e_n < \varepsilon$$ exactly is awkward. Give each part half the tolerance, as in the sum law.

<details class="check" markdown="1">
<summary>Part (a): the tolerance 0.5</summary>

Each part should be below 0.25.

$$\begin{aligned} &\frac{12}{n} < 0.25 \ \text{ when } n > 48, \\[4pt] &\frac{3}{\sqrt n} < 0.25 \ \text{ when } \sqrt n > 12, \text{ so } n > 144 \end{aligned}$$

Both hold from n = 145 on. N = 145 fixes, which is 2 minutes and 25 seconds.

</details>

<details class="check" markdown="1">
<summary>Part (b): the tolerance 0.05</summary>

Each part should be below 0.025.

$$\begin{aligned} \frac{12}{n} &< 0.025 \ \text{ when } n > 480 \\[4pt] \frac{3}{\sqrt n} &< 0.025 \ \text{ when } \sqrt n > 120, \text{ so } n > 14{,}400 \end{aligned}$$

N = 14,401 fixes. That is four hours.

</details>

<details class="check" markdown="1">
<summary>Part (c): the rule and the proof</summary>

$$\tfrac{12}{n} < \tfrac\varepsilon2$$ when $$n > \tfrac{24}{\varepsilon}$$, and $$\tfrac{3}{\sqrt n} < \tfrac\varepsilon2$$ when $$\sqrt n > \tfrac6\varepsilon$$, which is $$n > \tfrac{36}{\varepsilon^2}$$.

> Let ε > 0 be given. Choose a whole number N above both $$\tfrac{24}{\varepsilon}$$ and $$\tfrac{36}{\varepsilon^2}$$. Let $$n \ge N$$. Then $$\lvert e_n - 0 \rvert = \tfrac{12}{n} + \tfrac{3}{\sqrt n} < \tfrac\varepsilon2 + \tfrac\varepsilon2 = \varepsilon$$.

For ε = 0.5 the two numbers are 48 and 144, and for ε = 0.05 they are 480 and 14,400, as in (a) and (b).

</details>

<details class="check" markdown="1">
<summary>Part (d): is N the smallest?</summary>

No. $$e_{77} = \tfrac{12}{77} + \tfrac{3}{\sqrt{77}} = 0.156 + 0.342 = 0.498$$ is already below 0.5, and $$e_{76} = 0.502$$ is not. So the smallest N for the tolerance 0.5 is 77, about half of 145. For the tolerance 0.05 a short program finds the smallest N: 4,066, against 14,401.

For the proof it does not matter at all. The definition asks for some N.

For the surveyor it matters a great deal: 4,066 seconds are 1 hour and 8 minutes, and 14,401 seconds are 4 hours. A proof needs an N that is safe. A plan needs an N that is good. Use the rough rule to know that an answer exists, and a sharper calculation when the answer costs money.

</details>

**Close.** Halving the budget was wasteful here, because the two parts are so unequal. For small ε the noise term $$\tfrac{3}{\sqrt n}$$ decides almost alone, and it sets the price of accuracy: the N for a tolerance grows like $$\tfrac{1}{\varepsilon^2}$$. Ten times the accuracy costs a hundred times the waiting. In the words of lesson 8.6, the error is of the order $$\tfrac{1}{\sqrt n}$$, and Stage 14 shows why averages of noisy measurements behave like this.

**Answer:** (a) 145 fixes. (b) 14,401 fixes. (c) N above $$\tfrac{24}{\varepsilon}$$ and above $$\tfrac{36}{\varepsilon^2}$$. (d) No: 77 and 4,066 are the smallest. It matters for the plan and not for the proof.

### Example 3: Off the usual path. A voltage that does not settle

**Asked.** A power supply is switched on. Its output, t milliseconds later, is

$$v(t) = 5 + 1.2\,e^{-t/2} + 0.02 \sin(40\,t) \text{ volts}$$

The draft of its data sheet says: "The output converges to 5 volts." A test engineer checks the draft against the tolerances 0.5, 0.1 and 0.05 volts. Is the sentence of the draft true? If not, what should the data sheet say?

**Plan.** The sentence claims the fourth row of the table in Step 6, with L = 5. Find the time M for each of the three tolerances. Then ask what the definition asks: is there an M for every tolerance?

**Work.** The sine has at most the size 1, so

$$\lvert v(t) - 5 \rvert \le 1.2\,e^{-t/2} + 0.02$$

This is below ε when $$1.2\,e^{-t/2} < \varepsilon - 0.02$$, which is $$t > 2 \ln\dfrac{1.2}{\varepsilon - 0.02}$$.

| tolerance ε | 0.5 | 0.1 | 0.05 |
| --- | --- | --- | --- |
| within ε from this time on | 1.83 ms | 5.42 ms | 7.38 ms |

All three tests pass.

**The wrong turn.** The engineer writes: "Three tolerances tested, each stricter than the one before, and each has its time. The output converges to 5 volts." Three rounds were won. The definition asks for a rule that wins every round, and the scratch work already shows that there is none: the formula for the time has ε − 0.02 in the bottom of a fraction inside a logarithm.

| tolerance ε | 0.05 | 0.03 | 0.025 | 0.02 |
| --- | --- | --- | --- | --- |
| within ε from this time on | 7.38 ms | 9.57 ms | 10.96 ms | never |

That the bound fails at 0.02 does not yet prove that the claim fails. A bound can be clumsy. So refute the claim itself, with the negation of Step 5. Name ε = 0.01. Let any time M be offered. The sine is equal to 1 once in every stretch of $$\tfrac{2\pi}{40} = 0.157$$ milliseconds, so there are moments after M at which

$$v(t) - 5 = 1.2\,e^{-t/2} + 0.02 > 0.02 > 0.01$$

So no M answers ε = 0.01, and 5 is not the limit.

Nothing else is the limit either. After 14.2 milliseconds the part $$1.2\,e^{-t/2}$$ is below 0.001. From then on the output keeps coming back to values above 5.02 and to values below 4.981. These are more than 0.039 apart, so no number is within 0.01 of both.

{% include figure.html name="eps-ripple" caption="The output of the power supply. On the left the first 12 milliseconds, with the band of 0.05 volts around 5: the output enters it and stays. On the right one late millisecond, enlarged, with the band of 0.01 volts: the output crosses it again and again and never stays inside." %}

What the data sheet can truthfully say is two sentences, and both can be tested: "The output is within 0.05 volts of 5 volts from 7.4 milliseconds on. After that it keeps a ripple of 0.04 volts from peak to peak."

**Close.** In engineering very little converges in the exact sense. There is always a ripple, a noise floor, a last digit that flickers. What a data sheet promises is one round of the game: one tolerance, and its time. A limit promises every round. Before you believe or write "converges", decide which of the two is meant. In a paper the same care is needed with phrases such as "converges in practice" or "the loss converged after 300 epochs", which report that the changes became small, and that is the test that made the balance beep.

*How to notice:* look at how the time grows as the tolerance shrinks. For a true limit there is a time for every positive ε. Here the time runs off to infinity while ε is still at 0.02. On a plot of the distance $$\lvert v(t) - 5 \rvert$$ with a logarithmic scale, a true limit keeps falling, and this one runs into a floor.

**Answer:** No. The output has no limit. It stays within 0.05 volts of 5 from 7.4 milliseconds on, and no tolerance below 0.02 volts is ever kept.

## What people get wrong

- **Reading the order backwards.** "There is a δ such that for every ε" is another sentence, and usually a false or a useless one. *How to notice:* say who moves first. If your answer was fixed before the tolerance was named, you are playing the wrong game.
- **Letting δ depend on x, or N on n.** The scratch work ends with something like $$\lvert x - 2 \rvert < \tfrac{\varepsilon}{\lvert x + 2 \rvert}$$, and it is tempting to call the right side δ. But δ is named before x. *How to notice:* look at your formula for δ. Only ε and the place a may occur in it.
- **Choosing ε yourself in a proof of a limit.** "Let ε = 0.1" proves one round. *How to notice:* the proof must begin with "let ε > 0 be given" and may never give this ε a value. You choose a tolerance in two cases only: when you refute a limit, and when you use a limit that is already known.
- **Taking a few tolerances for a proof.** Tables, plots and tests always check a few tolerances. They cannot prove a limit. Strictly, they cannot refute one either, because they end at a nearest point or a last moment. They can only make you suspicious. *How to notice:* ask what happens at a tolerance a thousand times smaller than the smallest that was tested. If nothing but hope answers, it is not a proof.
- **Handing in the scratch work.** The scratch work starts at $$\lvert f(x) - L \rvert < \varepsilon$$ and ends at a condition on x. The proof must run the other way. If one step of the scratch work only holds in one direction, the proof can break. *How to notice:* the last line of a proof must be "< ε". If your last line is about $$\lvert x - a \rvert$$, you have written the scratch work.
- **Forgetting the promise.** A ceiling such as $$\lvert x + 3 \rvert < 7$$ holds only in the window that was promised. Without the "min" the rule fails for large ε. *How to notice:* test your δ against a large tolerance such as ε = 10 or ε = 100.
- **Using the value at the place.** The definition of the limit excludes x = a. A function with a wrong value at a still has its limit there. *How to notice:* your counterexample to a limit is the point a itself.
- **Hunting for the best δ.** Time spent on the largest δ or the smallest N is wasted in a proof, and exact inequalities are where mistakes are made. *How to notice:* you are solving a quadratic or a cubic inequality. Make the distance larger and simpler instead.
- **Taking "the steps are small" for "the limit is near".** The balance compared neighbouring readings. So does every program that stops when the last change is below a tolerance. *How to notice:* the test never mentions L, and it compares only neighbours. Lesson 8.5 showed a sum that passes this test at every tolerance and has no limit.
- **Dividing by a negative logarithm without turning the sign.** $$0.9^n < \varepsilon$$ means $$n \ln 0.9 < \ln \varepsilon$$, and since ln 0.9 is negative, $$n > \tfrac{\ln \varepsilon}{\ln 0.9}$$. *How to notice:* your condition says that n must be below a number. Then the early terms would win and the late ones would lose, which is no limit. If the number comes out negative, a minus sign was lost as well.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** For each sequence, the limit is given. Find an index N that answers ε = 0.01, and a rule that answers every ε.

- (a) $$a_n = \tfrac{4n - 1}{2n + 3}$$, limit 2
- (b) $$a_n = \tfrac{1}{\sqrt n}$$, limit 0
- (c) $$a_n = 0.9^n$$, limit 0
- (d) $$a_n = \tfrac{(-1)^n}{n^2}$$, limit 0

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\lvert a_n - 2 \rvert = \left\lvert \tfrac{4n - 1 - 2(2n + 3)}{2n + 3} \right\rvert = \tfrac{7}{2n + 3}$$. This is below ε when $$2n + 3 > \tfrac7\varepsilon$$, which is $$n > \tfrac12\left(\tfrac7\varepsilon - 3\right)$$. For ε = 0.01 that is n > 348.5, so N = 349.

A simpler rule is also correct: $$\tfrac{7}{2n + 3} < \tfrac{7}{2n}$$, which is below ε for $$n > \tfrac{3.5}{\varepsilon}$$. It gives N = 351 for ε = 0.01, two steps later than needed and just as good.

(b) $$\tfrac{1}{\sqrt n} < \varepsilon$$ when $$\sqrt n > \tfrac1\varepsilon$$, which is $$n > \tfrac{1}{\varepsilon^2}$$. For ε = 0.01: n > 10,000, so N = 10,001.

(c) $$0.9^n < \varepsilon$$ when $$n \ln 0.9 < \ln \varepsilon$$. The number ln 0.9 is negative, so dividing by it turns the sign round: $$n > \tfrac{\ln \varepsilon}{\ln 0.9}$$. For ε = 0.01 that is $$\tfrac{-4.6052}{-0.10536} = 43.7$$, so N = 44.

(d) The size of the term is $$\tfrac{1}{n^2}$$, whatever its sign. It is below ε when $$n > \tfrac{1}{\sqrt\varepsilon}$$. For ε = 0.01: n > 10, so N = 11.

**Check.** (a) $$a_{349} = \tfrac{1395}{701} = 1.99001$$, within 0.01 of 2, and $$a_{348} = \tfrac{1391}{699} = 1.98999$$, not within. (c) $$0.9^{44} = 0.0097$$ and $$0.9^{43} = 0.0108$$. (d) $$\tfrac{1}{11^2} = 0.0083$$, and $$\tfrac{1}{10^2}$$ is exactly 0.01, which is not below 0.01.

**Answer:** (a) N = 349; any whole N above $$\tfrac12\left(\tfrac7\varepsilon - 3\right)$$. (b) N = 10,001; above $$\tfrac{1}{\varepsilon^2}$$. (c) N = 44; above $$\tfrac{\ln \varepsilon}{\ln 0.9}$$. (d) N = 11; above $$\tfrac{1}{\sqrt\varepsilon}$$.

</details>

**2.** For each function and place, find the largest δ that answers ε = 0.1. Then give a rule that answers every ε. The rule need not be the largest δ.

- (a) $$f(x) = 4x - 3$$ at 2
- (b) $$f(x) = 7 - 2x$$ at 1
- (c) $$f(x) = \sqrt x$$ at 4
- (d) $$f(x) = \tfrac1x$$ at 0.5

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The limit is 5, and $$\lvert f(x) - 5 \rvert = 4\,\lvert x - 2 \rvert$$. Largest δ for 0.1: 0.025. Rule: $$\delta = \tfrac\varepsilon4$$.

(b) The limit is 5, and $$\lvert f(x) - 5 \rvert = \lvert 2 - 2x \rvert = 2\,\lvert x - 1 \rvert$$. The slope −2 enters with its size. Largest δ for 0.1: 0.05. Rule: $$\delta = \tfrac\varepsilon2$$.

(c) The limit is 2. $$1.9 < \sqrt x < 2.1$$ exactly when 3.61 < x < 4.41, because squaring keeps the order of positive numbers. The room is 0.39 on the left and 0.41 on the right. Largest δ: 0.39.

For a rule, use the partner of the root from lesson 8.3:

$$\lvert \sqrt x - 2 \rvert = \frac{\lvert x - 4 \rvert}{\sqrt x + 2} \le \frac{\lvert x - 4 \rvert}{2}$$

The bottom is at least 2 wherever the root has a value. So promise δ ≤ 4, which keeps x above 0, and choose $$\delta = \min(4, 2\varepsilon)$$. For ε = 0.1 the rule gives 0.2, which is below 0.39 and so wins.

(d) The limit is 2. $$1.9 < \tfrac1x < 2.1$$ exactly when $$\tfrac{1}{2.1} < x < \tfrac{1}{1.9}$$, that is 0.47619 < x < 0.52632. The room is 0.02381 on the left and 0.02632 on the right. Largest δ: 0.0238.

For a rule: $$\left\lvert \tfrac1x - 2 \right\rvert = \tfrac{\lvert 1 - 2x \rvert}{x} = \tfrac2x \cdot \lvert x - 0.5 \rvert$$. Promise δ ≤ 0.25. Then x is above 0.25 and $$\tfrac2x$$ is below 8. Choose $$\delta = \min\!\left(0.25, \tfrac\varepsilon8\right)$$. For ε = 0.1 it gives 0.0125.

**Check.** In (c) and (d) the two rooms differ, and the smaller one was taken. In (c) the root is steeper on the left of 4, in (d) the curve $$\tfrac1x$$ is steeper on the left of 0.5, and in both the left room is the smaller.

**Answer:** (a) 0.025; $$\tfrac\varepsilon4$$. (b) 0.05; $$\tfrac\varepsilon2$$. (c) 0.39; for example $$\min(4, 2\varepsilon)$$. (d) 0.0238; for example $$\min\!\left(0.25, \tfrac\varepsilon8\right)$$.

</details>

**3.** Translate.

- (a) Write in symbols: f has the limit L at a from the left.
- (b) Write in symbols: f(x) goes to −∞ as x goes to ∞.
- (c) Write in symbols: the sequence $$a_n$$ does not have the limit L.
- (d) Write in symbols: f is not continuous at a.
- (e) Say in words what this sentence claims: $$\forall\, \varepsilon > 0 \ \ \exists\, M \ \ \forall\, x < M: \ \lvert f(x) - 3 \rvert < \varepsilon$$
- (f) And this one: $$\forall\, B \ \ \exists\, \delta > 0 \ \ \forall\, x: \ a < x < a + \delta \ \Rightarrow\ f(x) < B$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Only the x on the left of a are asked: $$\forall\, \varepsilon > 0 \ \ \exists\, \delta > 0 \ \ \forall\, x: \ a - \delta < x < a \ \Rightarrow\ \lvert f(x) - L \rvert < \varepsilon$$

(b) The demand is a bound B that the values must stay below, and the restriction is "far out": $$\forall\, B \ \ \exists\, M \ \ \forall\, x > M: \ f(x) < B$$

(c) Flip every sign of the definition and negate the end: $$\exists\, \varepsilon > 0 \ \ \forall\, N \ \ \exists\, n \ge N: \ \lvert a_n - L \rvert \ge \varepsilon$$

(d) In the same way: $$\exists\, \varepsilon > 0 \ \ \forall\, \delta > 0 \ \ \exists\, x: \ \lvert x - a \rvert < \delta \ \text{ and } \ \lvert f(x) - f(a) \rvert \ge \varepsilon$$

(e) The restriction "x < M" means far out to the left. The sentence says that f(x) has the limit 3 as x goes to −∞.

(f) Only the x just to the right of a are asked, and the values must stay below every bound B, however far down. The sentence says that f(x) goes to −∞ as x comes to a from the right.

**Check.** In (c) and (d) the order of the signs is the order of the definition, and only the signs have changed. In (b) and (f) no ε appears, because the demand is a bound and not a tolerance.

**Answer:** As in the solution. (e) The limit of f at −∞ is 3. (f) f goes to −∞ at a from the right.

</details>

**4.** Four sentences about a sequence $$a_n$$ and a number L. They are built from the same pieces.

- A: $$\forall\, \varepsilon > 0 \ \ \exists\, N \ \ \forall\, n \ge N: \ \lvert a_n - L \rvert < \varepsilon$$
- B: $$\exists\, N \ \ \forall\, \varepsilon > 0 \ \ \forall\, n \ge N: \ \lvert a_n - L \rvert < \varepsilon$$
- C: $$\forall\, \varepsilon > 0 \ \ \forall\, N \ \ \exists\, n \ge N: \ \lvert a_n - L \rvert < \varepsilon$$
- D: $$\exists\, \varepsilon > 0 \ \ \exists\, N \ \ \forall\, n \ge N: \ \lvert a_n - L \rvert < \varepsilon$$

Take L = 0.

- (a) Say in plain words what each sentence claims.
- (b) Decide each sentence for each of these sequences: $$\tfrac1n$$; then 1, 0, 1, 0, 1, 0 and so on; then 3, 2, 1, 0, 0, 0 and so on; then 1, 2, 3, 4 and so on.
- (c) Which sentences follow from which? Find a sequence for which C is true and D is false.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A is the definition: the sequence has the limit 0.

B: one index serves every tolerance. From that index on the size of the terms is below every positive number, so the terms are 0. The sequence is equal to 0 from some index on.

C: for every tolerance and after every index there is still a term within the tolerance. The sequence comes back as close to 0 as you like, again and again. Nothing says that it stays.

D: there is some tolerance, perhaps a huge one, that is kept from some index on. The sequence does not run away: it is bounded. Before the index N there are only finitely many terms, and they cannot spoil a bound.

(b)

| sequence | A | B | C | D |
| --- | --- | --- | --- | --- |
| $$\tfrac1n$$ | true | false | true | true |
| 1, 0, 1, 0 and so on | false | false | true | true |
| 3, 2, 1, 0, 0, 0 and so on | true | true | true | true |
| 1, 2, 3, 4 and so on | false | false | false | false |

For the second sequence: A fails with $$\varepsilon = \tfrac12$$, because the terms 1 keep coming. C holds, because the terms 0 keep coming. D holds with ε = 2.

(c) B gives A: an N that serves every ε serves each one. A gives C: if all terms from some index on are within ε, then after every index there is one. A gives D: take the N that belongs to ε = 1.

C does not give D. The sequence 0, 1, 0, 2, 0, 3, 0, 4 and so on returns to 0 for ever, so C holds. Its other terms pass every bound, so D fails. And D does not give C: the sequence 1, 1, 1 and so on stays within 2 of 0 and never comes within $$\tfrac12$$ of 0.

**Check.** The table agrees with (c): wherever B is true, so is A, and wherever A is true, so are C and D.

**Answer:** (a) A: the limit is 0. B: the terms are 0 from some index on. C: the terms come as close to 0 as you like again and again. D: the sequence is bounded. (b) As in the table. (c) B gives A, and A gives C and D. For example 0, 1, 0, 2, 0, 3 and so on.

</details>

### In the wild

**5.** A measuring card turns a voltage into a whole number with 12 bits, so it tells $$2^{12} = 4096$$ levels apart. When its input is switched to a new source with the voltage $$V_0$$, the voltage at the converter follows with a delay:

$$\begin{aligned} &V(t) = V_0 \left(1 - e^{-t/\tau}\right) \\[4pt] &\text{with}\quad \tau = 2 \text{ microseconds} \end{aligned}$$

If the card reads too early, the number is wrong. The reading is good when the voltage is within half a level of $$V_0$$. Take $$V_0$$ to be the full range of the card, so that half a level is $$\tfrac{V_0}{8192}$$.

- (a) How long must the card wait after switching?
- (b) How many readings in a second are possible at most, if every reading follows a switch?
- (c) Answer (a) and (b) for a card with 16 bits.
- (d) Give the waiting time for b bits. What does each further bit cost?
- (e) Does the voltage ever reach $$V_0$$? Does it have the limit $$V_0$$? Name the row of the table in Step 6, and the answer to the doubter.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The distance from the final value is $$\lvert V(t) - V_0 \rvert = V_0\,e^{-t/\tau}$$. It is below $$\tfrac{V_0}{8192}$$ when $$e^{t/\tau} > 8192 = 2^{13}$$, which is $$t > 13 \ln 2 \cdot \tau = 9.01\,\tau$$. With τ = 2 microseconds: 18.0 microseconds.

(b) One reading every 18.02 microseconds is $$\tfrac{1{,}000{,}000}{18.02} = 55{,}500$$ readings in a second, rounded to three digits.

(c) Half a level is now $$\tfrac{V_0}{2^{17}}$$. The wait is $$17 \ln 2 \cdot \tau = 11.78\,\tau = 23.6$$ microseconds, and that allows about 42,400 readings in a second.

(d) For b bits: $$t > (b + 1) \ln 2 \cdot \tau$$. Each further bit costs $$\ln 2 \cdot \tau = 0.693\,\tau$$, here 1.39 microseconds. Accuracy is bought with time, at a fixed price for each bit.

(e) It never reaches $$V_0$$: the distance $$V_0\,e^{-t/\tau}$$ is positive at every time. It has the limit $$V_0$$ as t goes to infinity. That is the fourth row: for every ε > 0 the time $$M = \tau \ln\tfrac{V_0}{\varepsilon}$$ answers, because the distance falls and is exactly ε at that time. If ε is larger than $$V_0$$, this M is negative, and every time from 0 on is good. For the card, "has settled" is one round of this game, with the ε that its number of bits sets.

**Check.** (a) $$e^{-9.01} = 0.000122$$, and $$\tfrac{1}{8192} = 0.000122$$. (d) From 12 to 16 bits are four bits: 4 · 1.39 = 5.56, and 23.57 − 18.02 = 5.55 microseconds. The two agree up to rounding.

**Answer:** (a) 18.0 microseconds. (b) About 55,500. (c) 23.6 microseconds and about 42,400. (d) $$(b + 1) \ln 2 \cdot \tau$$; each bit costs 0.693 τ. (e) It never reaches $$V_0$$, and it has the limit $$V_0$$, with $$M = \tau \ln\tfrac{V_0}{\varepsilon}$$.

</details>

**6.** Below its full power a wind turbine delivers a power that grows with the cube of the wind speed. For one machine and wind speeds v between 4 and 13 metres a second,

$$P(v) = 2000 \left(\frac{v}{12}\right)^3 \text{ kilowatts}$$

The operator of the grid wants tomorrow's power to be forecast within 50 kilowatts.

- (a) The forecast wind speed is 12 metres a second. How exact must it be?
- (b) Write both tolerances of (a) as percentages. What does the comparison say?
- (c) Give a rule that answers every tolerance ε at 12 metres a second, and prove it. Compare it with (a).
- (d) Answer (a) again for a forecast of 6 metres a second. Why is the answer so different?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At 12 metres a second the power is 2,000. It is within 50 when $$1950 < 2000 \left(\tfrac{v}{12}\right)^3 < 2050$$, that is $$1684.8 < v^3 < 1771.2$$. Cube roots keep the order: 11.8992 < v < 12.0992. The room is 0.1008 below and 0.0992 above. The wind speed must be right within 0.099 metres a second.

(b) 50 out of 2,000 is 2.5%. 0.0992 out of 12 is 0.83%. The wind must be known three times as exactly, in proportion, as the power is wanted. That factor of three is the exponent of the cube law.

(c) Scratch work, with $$12^3 = 1728$$. The polynomial $$v^3 - 1728$$ is 0 at v = 12, so the factor v − 12 can be divided out (lesson 5.9). What is left is $$v^2 + 12\,v + 144$$, and multiplying out confirms it.

$$\begin{aligned} \lvert P(v) - 2000 \rvert &= \frac{2000}{1728}\,\lvert v^3 - 1728 \rvert \\[4pt] &= \frac{2000}{1728}\,\lvert v - 12 \rvert \\[4pt] &\quad \cdot (v^2 + 12\,v + 144) \end{aligned}$$

Promise δ ≤ 1. Then v is below 13, and the last bracket is below 169 + 156 + 144 = 469. So

$$\lvert P(v) - 2000 \rvert < \frac{2000 \cdot 469}{1728}\,\lvert v - 12 \rvert < 543\,\lvert v - 12 \rvert$$

Choose $$\delta = \min\!\left(1, \tfrac{\varepsilon}{543}\right)$$.

> Let ε > 0 be given. Choose $$\delta = \min\!\left(1, \tfrac{\varepsilon}{543}\right)$$. Let v be a speed with $$\lvert v - 12 \rvert < \delta$$. Since δ ≤ 1, v is between 11 and 13, so $$v^2 + 12v + 144 < 469$$. Then $$\lvert P(v) - 2000 \rvert < 543\,\lvert v - 12 \rvert < 543 \cdot \tfrac{\varepsilon}{543} = \varepsilon$$.

For ε = 50 the rule gives 0.092. The exact answer was 0.0992. The rule is a little too careful, as it may be.

(d) At 6 metres a second the power is $$2000 \cdot \tfrac18 = 250$$. It is within 50 when $$200 < 2000 \left(\tfrac{v}{12}\right)^3 < 300$$, that is $$172.8 < v^3 < 259.2$$, so 5.570 < v < 6.376. The room is 0.430 below and 0.376 above: the wind speed must be right within 0.376 metres a second.

The same tolerance on the power allows nearly four times the error of the wind. At 6 metres a second the curve is much flatter than at 12. The δ depends on the place, as in Step 7.

**Check.** (a) $$2000 \left(\tfrac{12.0992}{12}\right)^3 = 2050.0$$. (d) $$2000 \left(\tfrac{6.376}{12}\right)^3 = 300.0$$.

**Answer:** (a) Within 0.099 metres a second. (b) 2.5% of the power against 0.83% of the speed. (c) $$\delta = \min\!\left(1, \tfrac{\varepsilon}{543}\right)$$, which gives 0.092 for ε = 50. (d) Within 0.376 metres a second, because the curve is flatter there.

</details>

**7.** Find the mistake. Each of these four arguments has one. Say what it is, and repair the argument or its conclusion.

- (a) Claim: $$x^2$$ has the limit 4 at 2. "Let ε > 0 be given. $$\lvert x^2 - 4 \rvert = \lvert x - 2 \rvert \cdot \lvert x + 2 \rvert$$, and this is below ε when $$\lvert x - 2 \rvert < \tfrac{\varepsilon}{\lvert x + 2 \rvert}$$. So choose $$\delta = \tfrac{\varepsilon}{\lvert x + 2 \rvert}$$."
- (b) Claim: $$\tfrac1n$$ has the limit 0. "Choose N = 101 and ε = 0.01. For every $$n \ge N$$, $$\tfrac1n < 0.01$$. So the limit is 0."
- (c) The function f has the value 0 everywhere except at 0, where f(0) = 1. Claim: f does not have the limit 0 at 0. "Name $$\varepsilon = \tfrac12$$. Whatever δ is offered, the point x = 0 lies in the window, and $$\lvert f(0) - 0 \rvert = 1 \ge \tfrac12$$."
- (d) Claim: $$x^2 + x$$ has the limit 2 at 1. "We need $$\lvert x^2 + x - 2 \rvert < \varepsilon$$, that is $$\lvert x - 1 \rvert \cdot \lvert x + 2 \rvert < \varepsilon$$. Near 1 the number x + 2 is above 2, so $$\lvert x - 1 \rvert < \tfrac{\varepsilon}{\lvert x + 2 \rvert} < \tfrac\varepsilon2$$. So $$\delta = \tfrac\varepsilon2$$."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The δ depends on x. In the game δ is named first and x afterwards, so a δ that needs x cannot be named. Repair: promise δ ≤ 1. Then x is between 1 and 3 and $$\lvert x + 2 \rvert < 5$$. Choose $$\delta = \min\!\left(1, \tfrac\varepsilon5\right)$$.

(b) The claim is true and the argument proves one round. The tolerance was chosen by the prover, and the index was chosen before it. Repair: let ε > 0 be given, choose a whole number N above $$\tfrac1\varepsilon$$, and for $$n \ge N$$ conclude $$\tfrac1n \le \tfrac1N < \varepsilon$$.

(c) The definition of the limit asks only about x with $$0 < \lvert x - 0 \rvert$$. The point x = 0 is not allowed. The conclusion is wrong, not only the argument: every other point of every window has the value 0, so the limit at 0 is 0, and any δ at all answers any ε. What the argument does show is something else: f is not continuous at 0, because for continuity the place itself counts.

(d) The argument starts from the goal and works out what follows from it. It shows that if the goal holds, then $$\lvert x - 1 \rvert < \tfrac\varepsilon2$$. The proof needs the other direction. And in the other direction the estimate is the wrong way round: a ceiling for $$\lvert x + 2 \rvert$$ is needed, and "above 2" is a floor.

The δ that came out does not work. Take ε = 1, so δ = 0.5, and x = 1.49. Then $$x^2 + x - 2 = 2.2201 + 1.49 - 2 = 1.7101$$, which is not within 1 of 0.

Repair: promise δ ≤ 1, so x is between 0 and 2 and $$\lvert x + 2 \rvert < 4$$. Choose $$\delta = \min\!\left(1, \tfrac\varepsilon4\right)$$. Then $$\lvert x^2 + x - 2 \rvert = \lvert x - 1 \rvert \cdot \lvert x + 2 \rvert < \tfrac\varepsilon4 \cdot 4 = \varepsilon$$.

**Check.** (d) With the repaired rule and ε = 1, δ is 0.25. The worst allowed x is just below 1.25, where $$x^2 + x - 2$$ is just below 0.8125. That is within 1.

**Answer:** (a) δ may not depend on x; $$\min\!\left(1, \tfrac\varepsilon5\right)$$ works. (b) ε was chosen and not given, and N came first; N above $$\tfrac1\varepsilon$$ works. (c) The place itself is excluded; the limit is 0, and the function is not continuous at 0. (d) The argument runs from the goal backwards and bounds the wrong way; $$\min\!\left(1, \tfrac\varepsilon4\right)$$ works.

</details>

**8.** A test report on a cooling unit says: "The temperature was within 1 degree of the set value from 2 minutes on, within 0.1 degree from 5 minutes on, and within 0.01 degree from 9 minutes on. The test ended after 30 minutes."

Decide each statement: true, false, or cannot be decided from the report.

- (a) The temperature converges to the set value.
- (b) The temperature does not converge to the set value.
- (c) Suppose the maker adds: "The distance from the set value is at most $$\tfrac{3}{t^2}$$ degrees at every time t > 0, in minutes." Then the temperature converges to the set value.
- (d) Suppose instead the maker adds: "After the start-up the temperature swings for ever by 0.002 degrees above and below the set value." Then the temperature converges to the set value.
- (e) Is the added sentence of (c) in agreement with the three results of the report?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Cannot be decided. Three tolerances were tested, over 30 minutes. The definition asks about every tolerance and about all later times. The report is silent on the tolerance 0.001 and on minute 31.

(b) Cannot be decided, for the same reason. Nothing in the report names a tolerance that fails.

(c) True. Let ε > 0 be given. $$\tfrac{3}{t^2} < \varepsilon$$ when $$t > \sqrt{\tfrac3\varepsilon}$$. So $$M = \sqrt{\tfrac3\varepsilon}$$ answers every ε. A bound that holds at all times and goes to 0 is what a proof needs, and no test can deliver it.

(d) False. Name ε = 0.001. At every later time there are moments when the temperature is 0.002 away from the set value. So no time answers this ε. The three results of the report are not in conflict with that: 0.01 is above 0.002.

(e) Test it. The bound gives $$\tfrac34 = 0.75$$ at 2 minutes, $$\tfrac{3}{25} = 0.12$$ at 5 minutes and $$\tfrac{3}{81} = 0.037$$ at 9 minutes. The report says 1, 0.1 and 0.01. At 2 minutes the bound is the stricter of the two, at 5 and at 9 minutes the report is. Both are ceilings for the same distance, and two ceilings can both be true: the distance lies below the lower one. So there is no conflict. But the bound does not explain the report either: it guarantees 0.1 only from $$\sqrt{30} = 5.5$$ minutes on and 0.01 only from $$\sqrt{300} = 17.3$$ minutes on.

**Check.** (c) and (d) differ in one thing only: whether there is an answer for every tolerance. The report could not tell them apart, because both agree with all three of its results.

**Answer:** (a) Cannot be decided. (b) Cannot be decided. (c) True, with $$M = \sqrt{\tfrac3\varepsilon}$$. (d) False, by ε = 0.001. (e) Yes: the bound and the report are both ceilings, and two ceilings can both hold.

</details>

**9.** A program decides whether two computed numbers a and b are "equal" by the test `abs(a - b) < 1e-9`. The numbers of the machine are not evenly spaced: near 1 neighbouring numbers are about $$2.2 \cdot 10^{-16}$$ apart, and near $$10^9$$ they are about $$1.2 \cdot 10^{-7}$$ apart.

- (a) Both numbers are near $$10^9$$. What does the test amount to?
- (b) One number is $$10^{-12}$$ and the other $$5 \cdot 10^{-12}$$. What does the test say? Is that sensible?
- (c) A second test compares against the size of the numbers: `abs(a - b) <= 1e-9 * max(abs(a), abs(b))`. What does it say in (a) and in (b)?
- (d) What does the second test say when b is exactly 0 and a is not?
- (e) In the game of this lesson, which role does the number `1e-9` play in the first test? What does the lesson say about checking with one such number?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Two different machine numbers near $$10^9$$ are at least $$1.2 \cdot 10^{-7}$$ apart, which is more than a hundred times $$10^{-9}$$. So the test passes only if a and b are the very same machine number. Any rounding in the last place makes it fail. The tolerance is far below what the machine can tell apart at that size.

(b) The difference is $$4 \cdot 10^{-12}$$, which is below $$10^{-9}$$. The test says "equal" for two numbers of which one is five times the other. The tolerance is far above the size of the numbers.

(c) In (a) the allowed difference is $$10^{-9} \cdot 10^9 = 1$$. Numbers near a thousand million that differ by less than 1 agree to about nine digits, and that is a sensible meaning of "equal up to rounding". In (b) the allowed difference is $$10^{-9} \cdot 5 \cdot 10^{-12} = 5 \cdot 10^{-21}$$, and the test says "not equal". Also sensible.

(d) The right side is $$10^{-9} \cdot \lvert a \rvert$$, and the left side is $$\lvert a \rvert$$. The test fails for every a that is not 0. Measured against its own size, nothing is close to 0. For two small numbers the relative test was sensible, as (c) showed. For a comparison with 0 itself it is useless, and an absolute tolerance is needed again. This is why library routines for this job take two tolerances, one of each kind.

(e) It is an ε: a tolerance for the distance of two values. The test plays one round of the game with one fixed ε. That can be a perfectly good engineering decision, but two things from the lesson apply. One round says nothing about other tolerances. And an ε has a unit and a scale, like every tolerance: 0.01 grams meant something for the balance because the weights were around 200 grams. A bare number such as `1e-9` means nothing until you know the size of what is compared.

**Check.** (a) $$\tfrac{1.2 \cdot 10^{-7}}{10^{-9}} = 120$$. (c) $$\tfrac{1}{1.2 \cdot 10^{-7}}$$ is about 8 million: the second test accepts about 8 million machine numbers on each side of a number near $$10^9$$.

**Answer:** (a) A test for exact equality. (b) "Equal", which is not sensible. (c) Agreement in nine digits in (a), "not equal" in (b). (d) "Not equal" for every a except 0. (e) It is one ε, and it must fit the scale of the numbers.

</details>

**10.** A small robot measures distances with an infrared sensor. For a wall at the distance d, from 10 to 80 centimetres, the sensor gives the voltage $$V = \tfrac{27}{d}$$ volts, and the robot computes $$d = \tfrac{27}{V}$$. The robot reads the voltage with an error of at most 0.01 volts.

- (a) How large can the error of the computed distance be at 10, 20, 40 and 80 centimetres?
- (b) The robot needs every distance within 0.5 centimetres. How exactly would the voltage have to be read at each of the four distances?
- (c) Is there one tolerance for the voltage that guarantees 0.5 centimetres over the whole range from 10 to 80 centimetres? Say it with the word of Step 7.
- (d) A newer sensor follows the same law out to any distance. Is there still one such tolerance?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At the distance d the true voltage is $$\tfrac{27}{d}$$, and the reading lies within 0.01 of it. The computed distance then lies between $$\tfrac{27}{V + 0.01}$$ and $$\tfrac{27}{V - 0.01}$$.

| distance | voltage | computed distance between | largest error |
| --- | --- | --- | --- |
| 10 cm | 2.7 | 9.963 and 10.037 | 0.037 cm |
| 20 cm | 1.35 | 19.853 and 20.149 | 0.149 cm |
| 40 cm | 0.675 | 39.416 and 40.602 | 0.602 cm |
| 80 cm | 0.3375 | 77.698 and 82.443 | 2.443 cm |

The same error of the voltage costs 66 times as much at 80 centimetres as at 10.

(b) The computed distance is within 0.5 of d when the voltage lies between $$\tfrac{27}{d + 0.5}$$ and $$\tfrac{27}{d - 0.5}$$. The room below the true voltage is the smaller one:

$$\frac{27}{d} - \frac{27}{d + 0.5} = \frac{13.5}{d\,(d + 0.5)}$$

| distance | 10 cm | 20 cm | 40 cm | 80 cm |
| --- | --- | --- | --- | --- |
| allowed error of the voltage | 0.129 V | 0.033 V | 0.0083 V | 0.0021 V |

At 10 and 20 centimetres the reading is good enough as it is. At 40 centimetres it is a little too coarse, and at 80 centimetres nearly five times too coarse.

(c) Yes. The allowed error $$\tfrac{13.5}{d\,(d + 0.5)}$$ gets smaller as d grows, so over the range it is smallest at 80 centimetres, where it is 0.002096 volts. A δ may be rounded down and never up: 0.0021 would miss by a hair. A reading that is good to 0.002 volts is good enough everywhere from 10 to 80. In the words of Step 7: on the voltages from 0.3375 to 2.7, the function $$\tfrac{27}{V}$$ is uniformly continuous, and for ε = 0.5 the δ = 0.002 serves every place.

(d) No. As d grows, the allowed error $$\tfrac{13.5}{d\,(d + 0.5)}$$ goes to 0. Whatever tolerance δ of the voltage is fixed, there are distances at which it is not enough. On the voltages from 2.7 down to 0, with 0 not included, $$\tfrac{27}{V}$$ is continuous at every place and not uniformly continuous. The stretch has an open end at 0, and the curve gets steeper without bound as V comes near it.

**Check.** (b) At 80 centimetres: a voltage of 0.3375 − 0.0021 = 0.3354 gives $$\tfrac{27}{0.3354} = 80.50$$. (a) and (b) agree at 40 centimetres: an error of 0.01 volts is a little more than the allowed 0.0083, and it produced an error of 0.602, a little more than 0.5.

**Answer:** (a) 0.037, 0.149, 0.602 and 2.443 centimetres. (b) 0.129, 0.033, 0.0083 and 0.0021 volts. (c) Yes, 0.002 volts: the function is uniformly continuous on that range. (d) No.

</details>

### Stretch

**11.** Prove each statement with the definition: scratch work first, then the four parts.

- (a) $$x \sin\tfrac1x$$ has the limit 0 at 0.
- (b) $$x^3$$ has the limit 8 at 2.
- (c) $$\sqrt x$$ is continuous at every place a > 0.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Scratch work: the sine has at most the size 1, so $$\left\lvert x \sin\tfrac1x - 0 \right\rvert \le \lvert x \rvert$$. The distance is at most the distance of x from 0.

> Let ε > 0 be given. Choose δ = ε. Let x be a number with $$0 < \lvert x \rvert < \delta$$. Then $$\left\lvert x \sin\tfrac1x \right\rvert \le \lvert x \rvert < \delta = \varepsilon$$.

The function has no value at 0, and its graph swings without rest near 0. Neither matters. The squeeze of lesson 8.3 is this proof in other words.

(b) Scratch work: $$x^3 - 8$$ is 0 at x = 2, so the factor x − 2 can be divided out (lesson 5.9), and $$\lvert x^3 - 8 \rvert = \lvert x - 2 \rvert \cdot \lvert x^2 + 2x + 4 \rvert$$. Promise δ ≤ 1. Then x is between 1 and 3, and $$x^2 + 2x + 4 < 9 + 6 + 4 = 19$$.

> Let ε > 0 be given. Choose $$\delta = \min\!\left(1, \tfrac{\varepsilon}{19}\right)$$. Let x be a number with $$0 < \lvert x - 2 \rvert < \delta$$. Since δ ≤ 1, x is between 1 and 3, so $$\lvert x^2 + 2x + 4 \rvert < 19$$. Then $$\lvert x^3 - 8 \rvert < \tfrac{\varepsilon}{19} \cdot 19 = \varepsilon$$.

(c) Scratch work, with the partner of the root: $$\lvert \sqrt x - \sqrt a \rvert = \tfrac{\lvert x - a \rvert}{\sqrt x + \sqrt a} \le \tfrac{\lvert x - a \rvert}{\sqrt a}$$, as long as x is not negative. Promise δ ≤ a, which keeps x above 0.

> Let a > 0 and ε > 0 be given. Choose $$\delta = \min(a, \varepsilon \sqrt a)$$. Let x be a number with $$\lvert x - a \rvert < \delta$$. Since δ ≤ a, x is positive, and $$\sqrt x + \sqrt a > \sqrt a$$. Then $$\lvert \sqrt x - \sqrt a \rvert = \tfrac{\lvert x - a \rvert}{\sqrt x + \sqrt a} < \tfrac{\varepsilon \sqrt a}{\sqrt a} = \varepsilon$$.

The δ depends on the place: the nearer a is to 0, the smaller $$\varepsilon \sqrt a$$. That fits the picture, since the root is steepest near 0.

**Check.** (b) For ε = 1 the rule gives $$\delta = \tfrac{1}{19} = 0.0526$$. At x = 2.0526, $$x^3 = 8.648$$, which is within 1 of 8. (c) For a = 4 the rule is $$\min(4, 2\varepsilon)$$, the rule of problem 2 (c).

**Answer:** (a) δ = ε. (b) $$\delta = \min\!\left(1, \tfrac{\varepsilon}{19}\right)$$. (c) $$\delta = \min(a, \varepsilon \sqrt a)$$.

</details>

**12.** Three facts that earlier lessons used. Prove them from the definition. In each proof you use a limit that is known, so you are the doubter, and you may name the tolerance.

- (a) A sequence that has a limit is bounded.
- (b) If $$a_n$$ has a limit L > 0, then from some index on every term is above $$\tfrac{L}{2}$$.
- (c) If $$a_n$$ has a limit L > 0, then $$\tfrac{1}{a_n}$$ has the limit $$\tfrac1L$$. Leave aside the finitely many terms that might be 0.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Name ε = 1. There is an index N from which on $$\lvert a_n - L \rvert < 1$$, and for those terms $$\lvert a_n \rvert < \lvert L \rvert + 1$$. Before N there are only the terms $$a_1$$ to $$a_{N-1}$$, finitely many, and among finitely many numbers one has the largest size. Let K be the largest of the numbers $$\lvert a_1 \rvert, \dots, \lvert a_{N-1} \rvert$$ and $$\lvert L \rvert + 1$$. Then every term has at most the size K.

(b) Name $$\varepsilon = \tfrac{L}{2}$$, which is positive. There is an index N from which on $$\lvert a_n - L \rvert < \tfrac{L}{2}$$, and that means $$a_n > L - \tfrac{L}{2} = \tfrac{L}{2}$$.

(c) Scratch work:

$$\left\lvert \frac{1}{a_n} - \frac1L \right\rvert = \frac{\lvert L - a_n \rvert}{\lvert a_n \rvert \cdot L}$$

The bottom must be kept away from 0, and (b) does that: from some index $$N_1$$ on, $$a_n > \tfrac{L}{2}$$, so the bottom is above $$\tfrac{L^2}{2}$$ and the whole distance is below $$\tfrac{2}{L^2}\,\lvert a_n - L \rvert$$. That is below ε when $$\lvert a_n - L \rvert < \tfrac{L^2}{2}\,\varepsilon$$.

> Let ε > 0 be given. By (b) there is an index $$N_1$$ from which on $$a_n > \tfrac{L}{2}$$. Since $$a_n$$ has the limit L, there is an index $$N_2$$ from which on $$\lvert a_n - L \rvert < \tfrac{L^2}{2}\,\varepsilon$$. Choose N as the larger of the two. For $$n \ge N$$: $$\left\lvert \tfrac{1}{a_n} - \tfrac1L \right\rvert = \tfrac{\lvert a_n - L \rvert}{a_n \cdot L} < \tfrac{2}{L^2} \cdot \tfrac{L^2}{2}\,\varepsilon = \varepsilon$$.

This is the heart of the quotient law of lesson 8.3, and (b) is the reason for its condition: the limit of the bottom must not be 0, or nothing keeps the bottom away from 0.

**Check.** (a) For $$a_n = \tfrac{10}{n}$$, with L = 0 and ε = 1, the index is N = 11, and the bound is the largest of 10, 5, 3.33 and so on down to 1 and of 0 + 1. That is 10, the first term. (c) Try L = 4 and ε = 0.01: the demand on $$a_n$$ is $$\tfrac{16}{2} \cdot 0.01 = 0.08$$. The worst case is $$a_n = 3.92$$, and $$\tfrac{1}{3.92} = 0.2551$$ is within 0.01 of 0.25.

**Answer:** (a) Use ε = 1 and the largest of the finitely many early terms. (b) Use $$\varepsilon = \tfrac{L}{2}$$. (c) Ask for $$\lvert a_n - L \rvert < \tfrac{L^2}{2}\,\varepsilon$$ beyond the index from (b).

</details>

**13.** Continuity can be tested with sequences. This problem proves it in both directions.

- (a) Let f be continuous at a, and let $$x_n$$ be a sequence with the limit a. Prove that $$f(x_n)$$ has the limit f(a).
- (b) Let f be not continuous at a. Prove that there is a sequence $$x_n$$ with the limit a for which $$f(x_n)$$ does not have the limit f(a). Start from the negation in problem 3 (d), and offer the windows $$\delta = 1, \tfrac12, \tfrac13$$ and so on.
- (c) The function h is 0 at 0. For every other x, h(x) is the part of $$\tfrac1x$$ after the decimal point, so that h(0.4) = 0.5, because $$\tfrac{1}{0.4} = 2.5$$. Use (a) to show with one sequence that h is not continuous at 0.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Two games in a row, as in the proof for a function of a function.

> Let ε > 0 be given. Because f is continuous at a, there is a δ > 0 with $$\lvert f(x) - f(a) \rvert < \varepsilon$$ for every x with $$\lvert x - a \rvert < \delta$$. Now name this δ as a tolerance for the sequence: because $$x_n$$ has the limit a, there is an index N with $$\lvert x_n - a \rvert < \delta$$ for every $$n \ge N$$. For those n, $$\lvert f(x_n) - f(a) \rvert < \varepsilon$$.

(b) "Not continuous at a" is: there is an ε > 0 such that for every δ > 0 there is an x with $$\lvert x - a \rvert < \delta$$ and $$\lvert f(x) - f(a) \rvert \ge \varepsilon$$. Keep that ε.

Offer $$\delta = \tfrac1n$$, for n = 1, 2, 3 and so on. Each time the sentence hands back a point. Call it $$x_n$$. It has two properties:

$$\lvert x_n - a \rvert < \tfrac1n \qquad\text{and}\qquad \lvert f(x_n) - f(a) \rvert \ge \varepsilon$$

The first property makes a the limit of $$x_n$$: for a tolerance ε′ choose N above $$\tfrac{1}{\varepsilon'}$$, and for $$n \ge N$$ the distance is below $$\tfrac1n \le \tfrac1N < \varepsilon'$$. The second property says that no term of $$f(x_n)$$ is within ε of f(a). So $$f(x_n)$$ does not have the limit f(a).

(c) Take $$x_n = \tfrac{1}{n + 0.5}$$. It has the limit 0. And $$\tfrac{1}{x_n} = n + 0.5$$, so $$h(x_n) = 0.5$$ for every n. The values have the limit 0.5, and h(0) = 0. If h were continuous at 0, then by (a) the values would have the limit 0. So h is not continuous at 0.

Together, (a) and (b) say: f is continuous at a exactly when $$f(x_n) \to f(a)$$ for every sequence $$x_n \to a$$. Lesson 8.7 used the one direction when it let limits pass through continuous functions. The other direction is the practical one for showing a break: one badly behaved sequence is enough.

**Check.** (c) $$x_1 = \tfrac{1}{1.5} = 0.667$$ with $$\tfrac{1}{x_1} = 1.5$$, and $$x_2 = 0.4$$ with $$\tfrac{1}{x_2} = 2.5$$. Both have the part 0.5 after the decimal point.

**Answer:** (a) Use the δ of f as the tolerance for the sequence. (b) The points handed back for $$\delta = \tfrac1n$$ form the sequence. (c) $$x_n = \tfrac{1}{n + 0.5}$$ gives $$h(x_n) = 0.5$$, which does not go to h(0) = 0.

</details>

## In a paper

George Cybenko, "Approximation by Superpositions of a Sigmoidal Function", Mathematics of Control, Signals, and Systems, volume 2, 1989, pages 303 to 314.

In the 1980s it was an open question what the simplest kind of neural network can compute at all. Such a network takes n inputs, each a number between 0 and 1. It has one layer of N units. Unit number j forms a weighted sum of the inputs, adds a number $$\theta_j$$, and passes the result through a fixed function σ of one variable. The output of the network is a weighted sum of what the units deliver:

$$G(x) = \sum_{j=1}^{N} \alpha_j\, \sigma\!\left(y_j^T x + \theta_j\right)$$

Here x stands for all n inputs together, and $$y_j^T x$$ is the weighted sum of the inputs with the weights of unit j. For a single input it is the plain product $$y_j \cdot x$$. Stage 12 explains the notation.

The paper asks which functions σ make such sums able to imitate any reasonable function f, and its main interest is in what it calls sigmoidal functions. It defines σ to be sigmoidal if σ(t) goes to 1 as t goes to +∞ and to 0 as t goes to −∞. Those are two limits at infinity, the fourth row of the table in Step 6 and its mirror image. The standard example is the S-shaped function $$\tfrac{1}{1 + e^{-t}}$$, called the logistic function. Problem 7 of lesson 4.5 met it as a way to turn a score into a probability.

The answer is the paper's Theorem 2. The paper sets its three formulas on lines of their own.

> Let σ be any continuous sigmoidal function. Then finite sums of the form $$G(x) = \sum_{j=1}^{N} \alpha_j \sigma(y_j^T x + \theta_j)$$ are dense in $$C(I_n)$$. In other words, given any $$f \in C(I_n)$$ and $$\varepsilon > 0$$, there is a sum, G(x), of the above form, for which $$\lvert G(x) - f(x) \rvert < \varepsilon$$ for all $$x \in I_n$$.

$$I_n$$ is the unit cube: all inputs between 0 and 1, the ends included. $$C(I_n)$$ is the set of all functions that are continuous on it. "Dense" is a word of a later stage, and the paper translates it at once into the sentence of this lesson.

{% include figure.html name="eps-stairs" caption="The square on the interval from 0 to 1, with the band of the tolerance 0.1 around it. The staircase of ten steps stays inside the band. So does the sum of ten S-shaped units, which is smooth and stays much nearer to the curve." %}

**Do it by hand.** Take the four questions of Step 6 to the sentence that follows "in other words".

*Who names what, and in which order?* First a function f and a tolerance ε are given. Then the answer: a sum G. Naming G means naming the number N of its units and all the numbers $$\alpha_j$$, $$y_j$$ and $$\theta_j$$. Last comes x: "for all x". In signs:

$$\begin{aligned} &\forall\, f \quad \forall\, \varepsilon > 0 \quad \exists\, G \quad \forall\, x \in I_n: \\[4pt] &\lvert G(x) - f(x) \rvert < \varepsilon \end{aligned}$$

*What may the answer depend on?* G may depend on f and on ε. It may not depend on x, because x is named after it. One and the same network must be within ε at every point of the cube. That is the "uniformly" of Step 7, and the summary of the paper uses the word: the sums "can uniformly approximate any continuous function".

*What is promised?* That the network is nowhere further than ε from f.

*What would the negation say?* That there is a continuous f and a tolerance ε which no network of this kind meets, however many units it has: every G is off by at least ε at some point.

Now play one round, with a single input, $$f(x) = x^2$$ and ε = 0.1. A sigmoidal function with a large weight is nearly a step. For the logistic function, $$\sigma(w\,(x - m))$$ with a large w is close to 0 for x a little to the left of m and close to 1 a little to the right. So build the answer from true steps first.

Cut the interval into 10 pieces with the ends $$x_j = \tfrac{j}{10}$$. Put a step at the middle of each piece, at $$m_j = \tfrac{j - 0.5}{10}$$, and give it the height by which f rises over the piece:

$$\begin{aligned} &d_j = x_j^2 - x_{j-1}^2 = \frac{2j - 1}{100}, \\[4pt] &\text{that is}\quad 0.01,\ 0.03,\ 0.05,\ \dots,\ 0.19 \end{aligned}$$

Let S(x) be the sum of the heights of all steps at or to the left of x. Between $$m_j$$ and $$m_{j+1}$$ the staircase has the height $$x_j^2$$, and x is within 0.05 of $$x_j$$. The same holds before the first step, where the staircase is at $$0 = x_0^2$$, and after the last, where it is at $$1 = x_{10}^2$$. So

$$\begin{aligned} \lvert x^2 - S(x) \rvert &= \lvert x - x_j \rvert \cdot \lvert x + x_j \rvert \\[4pt] &\le 0.05 \cdot \lvert x + x_j \rvert \\[4pt] &< 0.1 \end{aligned}$$

because x and $$x_j$$ are at most 1 and, where the distance is not 0, not both equal to 1. The staircase with 10 steps wins against ε = 0.1. Its worst place is x = 0.95, where the last step has just been taken: the staircase is at 1 and the curve at 0.9025, a distance of 0.0975.

The same argument answers every tolerance. With k pieces the distance is below $$\tfrac{1}{2k} \cdot 2 = \tfrac1k$$, so any k from $$\tfrac1\varepsilon$$ up wins. For ε = 0.01 that is 100 steps. This is a rule in the sense of Step 2, with the number of units in the role of N.

Then replace each step by a steep logistic unit:

$$G(x) = \sum_{j=1}^{10} d_j\, \sigma\!\left(w\,(x - m_j)\right)$$

In the paper's letters, N = 10, $$\alpha_j = d_j$$, $$y_j = w$$ and $$\theta_j = -w\,m_j$$. The program at the end of the lesson measures how far this G is from the square.

| steepness w | 10 | 40 | 200 | 1,000 | 10,000 |
| --- | --- | --- | --- | --- | --- |
| largest distance from x² | 0.120 | 0.023 | 0.060 | 0.087 | 0.096 |

With w = 10 the units are too flat, they blur into each other, and G loses. From w = 40 on it wins. As w grows, G turns into the staircase and its error climbs towards 0.0975. At w = 40 the smooth units fit the curve about four times better than the steps do.

**Read the claims closely.** The theorem is one of the most quoted in machine learning, usually as "a neural network can approximate anything". Set that beside what the sentence says.

*"There is a sum."* The theorem states that an answer exists. It does not say how to find it. The paper's proof does not build G. It assumes that some f cannot be approximated and derives a contradiction, with two theorems that lie far beyond this stage. The staircase above is a construction for one input. The proof gives none, for any number of inputs. The author says so in the summary:

> While the approximating properties we have described are quite powerful, we have focused only on existence.

*How many units?* The sentence puts no limit on N, and the text before the theorem says so in plain words: networks of this kind approximate with arbitrary precision

> providing that no constraints are placed on the number of nodes or the size of the weights.

The round above shows both effects. A stricter ε needed more units, about $$\tfrac1\varepsilon$$ of them, and the weights had to be large enough: with 10 the sum lost, with 40 it won. With n inputs, the same construction on a grid would need about $$\left(\tfrac1\varepsilon\right)^n$$ pieces: for ε = 0.01 and ten inputs that is $$10^{20}$$. The paper expects no miracle here:

> At this point, we can only say that we suspect quite strongly that the overwhelming majority of approximation problems will require astronomical numbers of terms.

*"Any continuous f."* The word cannot be dropped. Every G is a sum of continuous functions and so continuous. The exercise below shows that a continuous function cannot stay within 0.4 of a function that jumps by 1. The paper has a separate theorem for functions that jump, and it has to weaken the promise: there G is within ε of f except on a set of small total size. Its comment:

> Because of continuity, we are always in the position of having to make some incorrect decisions about some points.

*"For all x in the cube."* And nowhere else. The G of the round above was built for inputs between 0 and 1. At x = 2 all ten units deliver nearly 1, so G(2) is nearly the sum of all heights, which is 1. The square of 2 is 4. A theorem about a closed, bounded set says nothing about what happens outside it.

*What is not in the sentence at all.* Training. The theorem says that a good choice of the numbers $$\alpha_j$$, $$y_j$$ and $$\theta_j$$ exists. Whether a learning procedure that starts from data ever finds such a choice is another question, and the theorem is silent on it.

*One thing that is easy to miss.* The definition of "sigmoidal" asks for two limits and for nothing between them. The paper points this out:

> It is worth noting that, in neural network applications, continuous sigmoidal activation functions are typically taken to be monotonically increasing, but no monotonicity is required in our results.

A definition says what it says. The picture that a word calls up, here an S-shaped rising curve, is not part of it.

<details class="check" markdown="1">
<summary>Work it: what decides the number of units</summary>

The paper asks, in its last paragraph, which properties of f play a role in the number of terms. Find one such property with the staircase.

(a) Use the same staircase, with equal pieces and the steps in the middle, for $$f(x) = \sqrt x$$ on the interval from 0 to 1 and ε = 0.1. The worst piece is the first. How many pieces are needed?

(b) Now place the steps differently: give every step the same height $$\tfrac1k$$, and put step j at the place $$c_j$$ where the root has the value $$\tfrac{2j - 1}{2k}$$. Why do these places exist? How large is the error, and how many steps win against ε = 0.1?

(c) The switch s is 0 for $$x < \tfrac12$$ and 1 for $$x \ge \tfrac12$$. Show that no continuous function G is within 0.4 of s at every point of the interval from 0 to 1.

**Solution.**

(a) On the first half piece, from 0 to $$\tfrac{1}{2k}$$, the staircase is at 0 and the root climbs to $$\sqrt{\tfrac{1}{2k}}$$. That is at most 0.1 when $$\tfrac{1}{2k} \le 0.01$$, so k = 50. At the end of that half piece the step is taken, so the distance stays below 0.1. The later pieces are harmless, since the root gets flatter. Fifty pieces are needed, five times as many as for the square. The root is very steep near 0, and equal pieces must all be as short as the steepest place demands.

(b) The places exist by the intermediate value theorem of lesson 8.7: the root is continuous and takes the values 0 and 1 at the ends, so it takes every value between. Here they can even be computed: $$c_j = \left(\tfrac{2j - 1}{2k}\right)^2$$.

Between $$c_j$$ and $$c_{j+1}$$ the staircase has the height $$\tfrac{j}{k}$$, and the root runs from $$\tfrac{2j - 1}{2k}$$ to $$\tfrac{2j + 1}{2k}$$. So the distance is at most $$\tfrac{1}{2k}$$. For k = 5 that is exactly 0.1, which does not win. For k = 6 it is 0.083. Six steps win.

Six units against fifty, for the same function and the same tolerance. The number of units depends on how steep f is and on how cleverly the units are placed, and the theorem is silent on both.

(c) Suppose G were continuous and within 0.4 of s everywhere. At $$x = \tfrac12$$ the switch is 1, so $$G\!\left(\tfrac12\right) > 0.6$$. For every x below $$\tfrac12$$ the switch is 0, so G(x) < 0.4. Take the sequence $$x_n = \tfrac12 - \tfrac1n$$ from n = 2 on, so that it stays in the interval. It has the limit $$\tfrac12$$. Since G is continuous, $$G(x_n)$$ has the limit $$G\!\left(\tfrac12\right)$$ (problem 13). Every $$G(x_n)$$ is below 0.4, and limits keep "at most", so $$G\!\left(\tfrac12\right) \le 0.4$$. That contradicts $$G\!\left(\tfrac12\right) > 0.6$$.

The same argument works for every tolerance below half the height of the jump. A continuous function needs room to climb, and at a jump there is none.

**Check.** (a) and (b) agree with the program's output for the root: 0.0997 with 50 equal pieces, and 0.0833 with 6 steps of equal height.

**Answer:** (a) 50 pieces. (b) The error is at most $$\tfrac{1}{2k}$$, and 6 steps win. (c) $$G\!\left(\tfrac12\right)$$ would have to be above 0.6 and at most 0.4.

</details>

## In code

Optional. Nothing later depends on it.

The program builds the staircase and the smooth sum G of the paper section for any function on the interval from 0 to 1, and measures the largest distance from the function on a fine grid of points. A grid is a test and not a proof, in the sense of Step 5: it can show that a G loses, and it can only suggest that a G wins. Here the hand calculation has already proved the staircase, and the program is used to explore what the proof does not cover.

```python
import math


def sigma(t):
    """The logistic function: near 0 far left, near 1 far right."""
    if t < -700:
        return 0.0
    return 1 / (1 + math.exp(-t))


def units(f, k):
    """k steps for f on [0, 1]: (place, height) pairs."""
    out = []
    for j in range(1, k + 1):
        place = (j - 0.5) / k
        height = f(j / k) - f((j - 1) / k)
        out.append((place, height))
    return out


def staircase(f, k):
    us = units(f, k)
    return lambda x: f(0) + sum(h for m, h in us if x >= m)


def smooth(f, k, w):
    """The sum G of the paper: alpha = height, y = w, theta = -w * place."""
    us = units(f, k)
    return lambda x: f(0) + sum(h * sigma(w * (x - m)) for m, h in us)


def largest_error(g, f, points=20001):
    xs = [i / (points - 1) for i in range(points)]
    return max(abs(g(x) - f(x)) for x in xs)


def square(x):
    return x * x


if __name__ == "__main__":
    print("f(x) = x^2 on [0, 1], with k = 10 units")
    err = largest_error(staircase(square, 10), square)
    print(f"staircase: largest error {err:.4f}")
    for w in (10, 40, 200, 1000, 10000):
        err = largest_error(smooth(square, 10, w), square)
        verdict = "wins" if err < 0.1 else "loses"
        print(f"steepness {w:>6}: error {err:.4f}  {verdict} against 0.1")
```

```text
f(x) = x^2 on [0, 1], with k = 10 units
staircase: largest error 0.0975
steepness     10: error 0.1196  loses against 0.1
steepness     40: error 0.0231  wins against 0.1
steepness    200: error 0.0598  wins against 0.1
steepness   1000: error 0.0868  wins against 0.1
steepness  10000: error 0.0960  wins against 0.1
```

The staircase is at 0.0975, as computed by hand. The smooth sum loses with flat units, wins by a wide margin at w = 40, and drifts back towards the staircase as the units get steeper.

**Your turn.** Use the program for three questions. Check that the staircase for the square needs 100 steps against ε = 0.01. Find how few units the smooth sum needs against the same ε when the steepness is always four times the number of units. Then test parts (a) and (b) of the exercise above for the root.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
print("Task 1: the staircase against 0.01")
for k in (99, 100):
    err = largest_error(staircase(square, k), square)
    print(f"k = {k}: largest error {err:.6f}")

print("Task 2: the smooth sum with w = 4k against 0.01")
k = 10
while largest_error(smooth(square, k, 4 * k), square, 2001) >= 0.01:
    k += 1
err = largest_error(smooth(square, k, 4 * k), square)
print(f"k = {k}, w = {4 * k}: largest error {err:.6f}")

print("Task 3: the root against 0.1")
for k in (49, 50):
    err = largest_error(staircase(math.sqrt, k), math.sqrt)
    print(f"equal pieces, k = {k}: largest error {err:.4f}")


def equal_rise(k):
    """Steps of the height 1/k where the root has risen by half a step."""
    places = [((2 * j - 1) / (2 * k)) ** 2 for j in range(1, k + 1)]
    return lambda x: sum(1 / k for c in places if x >= c)


for k in (5, 6):
    err = largest_error(equal_rise(k), math.sqrt)
    print(f"equal rises,  k = {k}: largest error {err:.4f}")
```

```text
Task 1: the staircase against 0.01
k = 99: largest error 0.010074
k = 100: largest error 0.009975
Task 2: the smooth sum with w = 4k against 0.01
k = 24, w = 96: largest error 0.009923
Task 3: the root against 0.1
equal pieces, k = 49: largest error 0.1010
equal pieces, k = 50: largest error 0.0997
equal rises,  k = 5: largest error 0.1000
equal rises,  k = 6: largest error 0.0833
```

The staircase needs 100 steps, as the rule $$k \ge \tfrac1\varepsilon$$ said: 99 steps miss by a hair. The smooth sum does it with 24 units. Nothing in the theorem predicted that. It says that some N exists, and good constructions can be far better than the first one that comes to mind.

For the root, 50 equal pieces win and 49 lose. With steps of equal height, 6 win, and 5 sit exactly on the tolerance, which is not inside it.

</details>
