---
title: "Limits of Sequences"
description: "A list of numbers that goes on for ever either settles on one number or it does not, and a great deal of computing rests on telling which. You learn what the limit of a sequence is, three ways in which a sequence can fail to have one, how the tools for limits of functions carry over, why a rising sequence under a ceiling must converge, how the number e is defined as a limit and how every '1 to the power infinity' is decided, and when a sequence that is built by repeating a rule may be handed to the equation L = g(L). On the way a swarm of insects refuses to settle, a square-root key produces logarithms, a child's swing gets its true period, and a gambler with the odds on his side goes broke."
level: Intermediate
time: 3 h
math: true
prereqs:
  - /math/limits-and-continuity/limits-at-infinity-and-infinite-limits/
  - /math/advanced-algebra/recurrences/
  - /math/exponentials-and-logarithms/the-number-e/
next:
  - /math/limits-and-continuity/orders-of-growth/
---

## The problem

A lake district counts its midges. The insects of one summer lay their eggs and die, so every summer's swarm is made of the children of the swarm before. A biologist describes a lake by one number, its rate r. In an almost empty lake each midge leaves r children that live to fly next summer. In a crowded lake the larvae compete for food, and the number of children per midge falls in step with how full the lake is.

Write $$x_n$$ for the swarm of summer n, as a share of the largest swarm that the lake can feed. A share of 0.2 means a fifth of capacity. Each midge then leaves $$r\,(1 - x_n)$$ children, and the swarm of the next summer is

$$x_{n+1} = r\,x_n\,(1 - x_n)$$

The district has two lakes. The cold upper lake has the rate 2.8, the warm and shallow lower lake has 3.2. This summer both swarms stand at a fifth of capacity. The planner of the district needs the long-run level of each lake for a budget, and reasons like this:

> "In the long run the share stops changing. Then next summer equals this summer, so the level L satisfies L = r L (1 − L). Divide by L: 1 = r (1 − L), so L = 1 − 1/r. Upper lake: 1 − 1/2.8 = 0.643. Lower lake: 1 − 1/3.2 = 0.6875. The lower lake will carry the larger swarm, 69% of capacity."

A colleague does not solve anything. She puts 0.2 into the rule and turns the handle, summer by summer. In the table, "upper" is the upper lake with the rate 2.8 and "lower" is the lower lake with the rate 3.2.

| summer | upper | lower | summer | upper | lower |
| --- | --- | --- | --- | --- | --- |
| 0 | 0.2000 | 0.2000 | 6 | 0.6628 | 0.7995 |
| 1 | 0.4480 | 0.5120 | 7 | 0.6258 | 0.5130 |
| 2 | 0.6924 | 0.7995 | 8 | 0.6557 | 0.7995 |
| 3 | 0.5963 | 0.5129 | 9 | 0.6321 | 0.5130 |
| 4 | 0.6740 | 0.7995 | 20 | 0.6438 | 0.7995 |
| 5 | 0.6152 | 0.5130 | 30 | 0.6430 | 0.7995 |

The upper lake does what the report says. Its share jumps above and below 0.643 and the jumps die away. The lower lake does nothing of the kind. A swarm of 80% of capacity is followed by one of 51%, and that by one of 80%, for as long as anyone cares to compute. In no summer is the share 0.6875, or near it. The district will get a plague of midges every second year, and the report promised a steady 69%.

{% include figure.html name="seq-pond" caption="Thirty summers on the two lakes. On the left the swarm closes in on the planner's level. On the right the level is there as well, and the swarm never goes near it." %}

The planner's algebra has no mistake in it. The number 0.6875 does satisfy the equation: $$3.2 \cdot 0.6875 \cdot 0.3125 = 0.6875$$. A lake that starts at exactly that share stays there for ever. What is wrong is a word that was left out. The calculation shows that *if* the share settles on some number, that number is 1 − 1/r. Whether the share settles was never asked.

The same step is taken every day, and not only with insects. A program repeats a rule "until the numbers stop changing" and reports the last one. A spreadsheet averages more and more measurements. Lesson 4.2 paid interest more and more often and watched the balance "close in on" a number that it called e, on the evidence of a table. Each time there is an endless list of numbers, and each time somebody assumes that the list settles.

**When does an endless list of numbers settle on one number? How can you tell without computing for ever? And what may you conclude from an equation that the limit "must satisfy"?**

## Building the idea

### Step 1: A sequence and its limit

A **sequence** is an endless list of numbers in a fixed order: a first term, a second, a third, and so on, one for every whole number. Lesson 5.2 introduced the word. The term with the number n is written $$a_n$$, and n is called its index. Papers write the whole list as $$(a_n)$$ or $$\{a_n\}$$. Some lists start with the index 1 and some with 0, as the summers of the lakes did. For everything in this lesson that makes no difference.

A sequence is a function whose inputs are the whole numbers. So "what do the terms do in the long run?" is the question of lesson 8.4, "what does f(x) do far out?", asked of a function that is defined only at 1, 2, 3 and so on. The answer has the same shape.

> The sequence $$a_n$$ has the **limit** L if, for every tolerance, however small, there is an index N from which on every term lies within the tolerance of L.

In symbols this is $$\lim_{n \to \infty} a_n = L$$, or shorter $$a_n \to L$$. A sequence that has a limit **converges**. One that has none **diverges**. Lesson 5.4 used the two words for sums with endlessly many terms, and that was the same idea: such a sum converges exactly when the sequence of its partial sums does.

Take $$a_n = \tfrac{n}{n + 1}$$, the list $$\tfrac12, \tfrac23, \tfrac34, \tfrac45$$ and so on. The terms look as if they close in on 1. The sentence asks for more than a look. It asks for the gap, and the gap here is

$$1 - \frac{n}{n + 1} = \frac{1}{n + 1}$$

| tolerance | 0.1 | 0.01 | 0.001 | 0.000001 |
| --- | --- | --- | --- | --- |
| every term is that near to 1 from the index | 10 | 100 | 1,000 | 1,000,000 |

The gap is below 0.1 as soon as n + 1 is above 10, so from the index 10 on. For the tolerance t the index $$N = \tfrac{1}{t}$$ will do, rounded up if it is not whole. Whatever tolerance is named, there is an answer. That is what the sentence demands, so $$\tfrac{n}{n+1} \to 1$$.

For the upper lake there is no formula for the gap, only the table. It suggests that the share is within 0.01 of 0.6429 from summer 10 on, and within 0.001 from summer 20 on. Suggests, no more: a table shows some terms and the sentence speaks of all terms from N on. Example 3 turns the suggestion into a proof.

{% include figure.html name="seq-def" caption="The band is the tolerance around L. Three early terms fall into the band, one at a time, and the terms after them leave it again. Only from the index N on does every term stay inside. A smaller tolerance gives a narrower band and, as a rule, a later N." %}

Four things follow from the sentence, and each one settles a question that comes up in practice.

**The beginning does not matter.** Change the first million terms of a sequence, or delete them, and neither the fact that it converges nor its limit changes. The sentence only speaks of what happens from some index on, and that index can be chosen beyond any changes. A limit is a statement about the tail of the list. This cuts both ways: no finite part of a list, however long, can prove what the limit is.

**"From some index on, every term" is more than "again and again".** The sequence 1, −1, 1, −1 and so on comes within any tolerance of 1 endlessly often. It also leaves again endlessly often, and it has no limit. In the figure, the three early terms in the band prove nothing.

**There is at most one limit.** The argument is the one that lesson 8.2 gave for functions. If the terms were within a quarter of the distance of both of two different numbers from some index on, the two numbers would be closer together than they are.

**The terms may reach the limit or not.** The terms of $$\tfrac1n$$ never equal their limit 0. A constant sequence equals its limit from the start. Both are convergent. Whether a term ever equals L is not part of the sentence.

### Step 2: Three ways to have no limit

A sequence can fail to settle in three ways, and each one has its own remedy in practice, so it is worth telling them apart. They can also mix: the sequence 1, 2, 1, 4, 1, 6 and so on, which comes up below, jumps to and fro and runs off at every second term.

{% include figure.html name="seq-three" caption="Three sequences without a limit. The first passes every bound. The second flips between two values. The third stays between −1 and 1 and never repeats." %}

**It runs off.** The terms of $$\tfrac{n}{2}$$ pass every bound. As in lesson 8.4 this gets a symbol, $$\lim_{n \to \infty} a_n = \infty$$, and the same warning: the symbol describes a way of having no limit. A sequence that goes to ∞ diverges.

**It flips.** The sequence $$(-1)^n$$ has only two values and visits both for ever. The lower lake does this in the long run, between values near 0.5130 and 0.7995.

**It wanders.** The terms of $$\sin n$$, with n in radians, lie between −1 and 1 and show no pattern. They come back near every value in that range again and again and stay nowhere. ("Where the formula comes from" proves that they have no limit.)

The tool for proving that there is no limit is the **subsequence**. Choose endlessly many terms of a sequence and keep them in their order, and you have a subsequence. The terms with an even index form one, $$a_2, a_4, a_6$$ and so on. Those with an odd index form another, and so do $$a_{10}, a_{100}, a_{1000}$$ and so on.

If a sequence has the limit L, every subsequence has the limit L as well. From the index N on all terms are within the tolerance, and that includes the chosen ones. Read backwards, this gives two tests.

- **Two subsequences with different limits: no limit.** The even terms of $$(-1)^n$$ are all 1 and the odd terms are all −1. On the lower lake, the table shows the even summers closing in on 0.7995 and the odd ones on 0.5130.
- **One subsequence that passes every bound: no limit.** The sequence 1, 2, 1, 4, 1, 6, 1, 8 and so on returns to 1 for ever, and still it has no limit, because its even terms run off.

The second test has a name of its own. A sequence is **bounded** if all of its terms lie between two fixed numbers. Every convergent sequence is bounded: from some index on its terms are within 1 of the limit, and the finitely many terms before that have a largest and a smallest among them. So a sequence that is not bounded cannot converge.

The other direction fails, and this is the mistake to watch for. $$(-1)^n$$ and $$\sin n$$ are bounded and do not converge. Being bounded keeps a sequence from running off. It does nothing against flipping and wandering.

### Step 3: The tools carry over

Since the limit of a sequence is a limit at infinity, everything that lessons 8.3 and 8.4 built can be used as it stands.

**The laws.** If $$a_n \to A$$ and $$b_n \to B$$, then the sums go to A + B, the products to AB, the quotients to $$\tfrac{A}{B}$$ if B is not 0, and $$c\,a_n$$ goes to cA for a constant c. The conditions are part of the laws: both limits must exist first.

**The squeeze.** If $$a_n \le b_n \le c_n$$ from some index on, and the two outer sequences have the same limit L, then $$b_n \to L$$. Its most used form is "zero times bounded": if $$a_n \to 0$$ and $$b_n$$ is bounded, then $$a_n b_n \to 0$$. So $$\tfrac{\sin n}{n} \to 0$$ and $$\tfrac{(-1)^n}{n} \to 0$$, although neither $$\sin n$$ nor $$(-1)^n$$ has a limit.

**Limits keep "at most".** If $$a_n \le b_n$$ for every n and both converge, then $$A \le B$$. A strict "less than" may be lost on the way: every $$\tfrac1n$$ is greater than 0, and the limit is 0, which is not.

**The dominant term.** Divide the top and the bottom by the term that grows fastest. For powers of n this is lesson 8.4. With powers of different bases, the largest base dominates:

$$\frac{3^n + 2^n}{3^{n+1} - 2^n} = \frac{1 + \left(\tfrac23\right)^n}{3 - \left(\tfrac23\right)^n} \longrightarrow \frac{1 + 0}{3 - 0} = \frac13$$

The terms are 0.714, 0.565 and 0.395 for n = 1, 2 and 5, then 0.341 for n = 10 and 0.3335 for n = 20.

**A function may be applied.** Lesson 8.3 listed the functions whose limit at a place is their value there: polynomials, rational functions where the bottom is not 0, roots, the exponential, the logarithm, sine and cosine. For such a function f, if $$a_n \to A$$ then $$f(a_n) \to f(A)$$. If $$a_n \to 2$$, then $$\sqrt{a_n} \to \sqrt2$$ and $$e^{a_n} \to e^2$$. Step 6 depends on this.

**The bridge from functions.** If a function f has the limit L as the real number x goes to ∞, then the sequence f(n) has the limit L, because the whole numbers are among the real numbers that are "far enough out". This opens the whole toolbox of lesson 8.3. For example

$$\begin{aligned} &n \sin\frac1n = \frac{\sin u}{u} \quad\text{with } u = \frac1n \to 0^+ \\[4pt] &\text{so}\quad n \sin\frac1n \to 1 \end{aligned}$$

The bridge carries traffic in one direction only.

{% include figure.html name="seq-sample" caption="The function has no limit far out. The sequence that looks at it only at the whole numbers sees a constant." %}

The sequence $$\sin(\pi n)$$ is 0, 0, 0 and so on, with the limit 0. The function $$\sin(\pi x)$$ swings between −1 and 1 for ever. A sequence sees a function only at the whole numbers, and what happens between them is hidden from it. Lesson 6.4 met this as a problem of measurement: a wave that is sampled once per period looks like a constant.

Four limits are used so often that they are worth knowing by heart.

| sequence | limit | where it comes from |
| --- | --- | --- |
| $$\dfrac{1}{n^p}$$ with p positive | 0 | lesson 8.4 |
| $$r^n$$ with r between −1 and 1 | 0 | "Where the formula comes from" |
| $$\sqrt[n]{a}$$ with a positive | 1 | $$a^{1/n} = e^{(\ln a)/n}$$, and the exponent goes to 0 |
| $$\sqrt[n]{n}$$ | 1 | "Where the formula comes from" |

For the second row everything depends on r. If r = 1 the sequence is constant. If r is greater than 1 the powers run off to ∞. If r is −1 or below, they flip between positive and negative values and have no limit.

### Step 4: Rising, with a ceiling

The tools of Step 3 need a formula for the terms. Many sequences that matter have none: the partial sums of a series, the outputs of a rule that is repeated. For them there is one principle that proves convergence without knowing the limit, and it is the most important sentence of this lesson.

Call a sequence rising if no term is smaller than the one before, $$a_{n+1} \ge a_n$$ for every n, and falling if no term is larger than the one before. Papers call a sequence that does one or the other **monotone**.

> **The monotone convergence theorem.** A sequence that rises and has an upper bound converges. A sequence that falls and has a lower bound converges.

The picture behind it is simple. A rising sequence can never turn back, and the ceiling keeps it from running off. With both exits closed the terms have to pile up somewhere. The place where they pile up is the lowest ceiling that the sequence has, and the limit is that number.

That a lowest ceiling always exists is a property of the real numbers. It is not a property of every kind of number. The sequence 1, 1.4, 1.41, 1.414, 1.4142 and so on, the decimals of $$\sqrt2$$ cut off ever later, rises and stays below 2. All of its terms are fractions. Its limit, $$\sqrt2$$, is not a fraction (lesson 2.7). Among the fractions alone the terms pile up at a hole. Lesson 8.9 looks at what the real numbers have that the fractions lack and derives the theorem from it. Until then it is used as a fact.

Here it is at work on a famous sum. Let $$s_n$$ be the sum of the first n terms of

$$\begin{aligned} &1 + \frac14 + \frac19 + \frac1{16} + \frac1{25} + \dots \\[4pt] &\text{that is}\quad s_n = \frac1{1^2} + \frac1{2^2} + \dots + \frac1{n^2} \end{aligned}$$

The sequence rises, because each step adds a positive number. For a ceiling, compare with a sum that telescopes (lesson 5.3). For k from 2 on,

$$\frac{1}{k^2} < \frac{1}{k\,(k - 1)} = \frac{1}{k - 1} - \frac{1}{k}$$

$$\begin{aligned} s_n &< 1 + \left(1 - \frac12\right) + \left(\frac12 - \frac13\right) + \dots \\[4pt] &\quad {} + \left(\frac{1}{n - 1} - \frac1n\right) \\[4pt] &= 2 - \frac1n \\[4pt] &< 2 \end{aligned}$$

Rising, and never above 2: the theorem says that $$s_n$$ converges. No amount of adding could have shown that.

{% include figure.html name="seq-rising" caption="The sums of the reciprocal squares. They rise and never pass 2, so they must converge. The theorem does not say where: the limit is the lower dashed line, well under the ceiling that was used." %}

Three points about what the theorem gives and what it does not.

**It says that a limit exists, and not what it is.** The ceiling 2 is not the limit. From the proof we know only that the limit is at most 2. Adding terms gives $$s_{10} = 1.5498$$, $$s_{100} = 1.6350$$ and $$s_{1000} = 1.6439$$. The limit is 1.6449…, and in 1735 Leonhard Euler found that it is exactly $$\tfrac{\pi^2}{6}$$, which no one had expected and which this track can show only in Stage 17. A ceiling is evidence that there is a limit. The limit itself has to be found in some other way.

**A rising sequence has only two fates.** Either it has a ceiling, and then it converges. Or it has none, and then it passes every bound and stays beyond it, because it cannot come back down: it goes to ∞. Flipping and wandering are closed to it. So for a rising sequence the whole question of convergence is the question "is there a ceiling?". The partial sums of $$1 + \tfrac12 + \tfrac13 + \dots$$ rise as well, and lesson 5.3 showed that they pass every bound. They go to ∞, although each step is smaller than the one before.

**"From some index on" is enough.** A sequence that rises only from its hundredth term on is covered, because the beginning does not matter.

To show that a sequence rises there are three standard moves. Show that the difference $$a_{n+1} - a_n$$ is never negative. Or, for positive terms, show that the ratio $$\tfrac{a_{n+1}}{a_n}$$ is never below 1. Or, for a sequence that is built by a rule, use induction (lesson 5.5).

### Step 5: The number e, defined at last

Lesson 4.2 paid 100% interest in n parts and watched the balance of one unit after a year:

$$a_n = \left(1 + \frac1n\right)^n$$

The values are 2, 2.25, 2.3704, 2.4414 and so on, and $$a_{1000} = 2.7169$$. The lesson called the number that these values close in on e. That was a table and a name. Nothing in it showed that there is such a number.

Look at what the formula does as n grows. The base goes to 1 and the exponent goes to ∞. Two quick answers offer themselves, and both are wrong.

- "The base goes to 1, and 1 to any power is 1. So the limit is 1."
- "The base is greater than 1, and a number greater than 1 to an endless power passes every bound. So the limit is ∞."

Each takes one of the two limits first and the other afterwards. But n sits in the base and in the exponent at once. The base pulls the power towards 1, the exponent pulls it away, and the result depends on which pull is stronger. This is one more indeterminate form, beside those of lessons 8.3 and 8.4, and it is written $$1^\infty$$.

Now the proof that the limit exists. Two problems of Stage 5 already did the work.

- The sequence rises. Lesson 5.10, problem 13, showed that each $$a_n$$ is larger than the one before, with the inequality between the two means.
- The sequence has a ceiling. Lesson 5.8, problem 13, expanded the power with the binomial theorem and showed that every $$a_n$$ is below 3.

By the monotone convergence theorem the sequence converges, and its limit is the definition of the number:

$$e = \lim_{n \to \infty} \left(1 + \frac1n\right)^n$$

The theorem does not give a single digit of e. For those, take a second sequence with one more factor:

$$b_n = \left(1 + \frac1n\right)^{n+1}$$

Its terms are 4, 3.375, 3.1605, 3.0518 and so on, and $$b_{1000} = 2.7196$$. This one falls ("Where the formula comes from" shows why). Its limit is e as well, because $$b_n = a_n \cdot \left(1 + \tfrac1n\right)$$ and the second factor goes to 1. A rising sequence stays at or below its limit and a falling one at or above, so for every n

$$\left(1 + \frac1n\right)^n \le e \le \left(1 + \frac1n\right)^{n+1}$$

and the two walls are $$\tfrac{a_n}{n}$$ apart, less than $$\tfrac3n$$. For n = 1000 this cage reads $$2.71692 \le e \le 2.71964$$. Two digits after the point are safe. The cage closes slowly, and problem 10 looks for faster roads. But for the first time e is a number whose digits can be found to any accuracy with a guarantee, and not only "what the table seems to approach".

{% include figure.html name="seq-cage" caption="The two sequences that define e. One rises, one falls, the distance between them shrinks like 3/n, and e is the one number that lies between all of them." %}

**Every rate at once.** For a real number x, lesson 4.2 claimed

$$\lim_{n \to \infty} \left(1 + \frac{x}{n}\right)^n = e^x$$

The clean way to see it is to take the logarithm, which turns the power into a product:

$$\begin{aligned} &\ln\left(1 + \frac{x}{n}\right)^n = n \ln\left(1 + \frac{x}{n}\right) \\[4pt] &\quad = x \cdot \frac{\ln(1 + u)}{u} \\[4pt] &\text{with } u = \frac{x}{n} \end{aligned}$$

As n grows, u goes to 0, and $$\tfrac{\ln(1 + u)}{u}$$ goes to 1. (Lesson 8.3 derived that limit in its paper section from one that lesson 4.2 had only made plausible. "Where the formula comes from" proves it from the cage.) So the logarithm of the power goes to x, and since the exponential may be applied, the power itself goes to $$e^x$$.

**How to decide any form $$1^\infty$$.** The same two lines work for every power $$(1 + u_n)^{v_n}$$ in which $$u_n$$ goes to 0 and $$v_n$$ goes to ∞. Its logarithm is

$$v_n \ln(1 + u_n) = u_n v_n \cdot \frac{\ln(1 + u_n)}{u_n}$$

and the fraction goes to 1. So the product $$u_n v_n$$ decides: the base minus 1, times the exponent. If that product goes to c, the power goes to $$e^c$$. If it goes to ∞, so does the power. If it goes to −∞, the power goes to 0. And if the product does none of these, the power has no limit either: for $$\left(1 + \tfrac{(-1)^n}{n}\right)^n$$ the product is $$(-1)^n$$, and the terms close in on e and on $$\tfrac1e$$ in turns.

In the table, "product" is the base minus 1, times the exponent, and the last column is the term for n = 1000.

| sequence | product | limit | n = 1000 |
| --- | --- | --- | --- |
| $$\left(1 + \tfrac1n\right)^n$$ | 1 | e = 2.71828 | 2.71692 |
| $$\left(1 - \tfrac1n\right)^n$$ | −1 | 1/e = 0.36788 | 0.36770 |
| $$\left(1 + \tfrac2n\right)^n$$ | 2 | e² = 7.38906 | 7.37431 |
| $$\left(1 + \tfrac{1}{n^2}\right)^n$$ | 1/n, to 0 | 1 | 1.00100 |
| $$\left(1 + \tfrac1n\right)^{n^2}$$ | n, to ∞ | ∞ | about 10⁴³⁴ |

Five sequences of the form $$1^\infty$$, and the limits are 2.718, 0.368, 7.389, 1 and ∞. The two quick answers from the beginning of this step are in the table, in the last two rows, and they are right there for a reason that can be computed. An indeterminate form is not a form without an answer. It is a form whose answer cannot be read off and has to be worked out.

### Step 6: Sequences that are built by a rule

The lakes, a loan, a program that repeats a step: these sequences come without a formula for the n-th term. They come with a first term and a rule that makes each term from the one before,

$$x_{n+1} = g(x_n)$$

Lesson 5.6 solved such rules exactly when g is a straight line. For a curve like the lake's $$g(x) = r\,x\,(1 - x)$$ there is no formula to be had, and limits are the only way to say anything about the long run.

Start with the planner's step and do it carefully. Suppose the sequence converges, to L. Then $$x_{n+1}$$ also goes to L, because it is the same list with the first term dropped. And if g is one of the functions that may be applied, $$g(x_n)$$ goes to g(L). The two sides of the rule are equal for every n, so their limits are equal:

$$L = g(L)$$

The limit is a **fixed point** of the rule, as lesson 5.6 called it. This is called passing to the limit in the rule, and it is correct and useful. But read what was shown: *if* the sequence converges, *then* its limit is among the solutions of L = g(L). The equation is a list of candidates. It cannot tell whether one of them is reached.

How wrong it can go is seen best on a rule where nobody would be fooled. Let $$x_0 = 1$$ and $$x_{n+1} = 2x_n + 1$$. The terms are 1, 3, 7, 15, 31 and so on. Passing to the limit gives L = 2L + 1, so L = −1. A sequence of growing positive numbers does not converge to −1. It does not converge at all, so the "if" fails and the "then" is empty. Lesson 5.4 met the same slip in other clothes, as the "proof" that 1 + 2 + 4 + 8 + … equals −1.

So the work with a rule has two parts, in this order.

**First, prove that the sequence converges.** There are two standard ways.

- (A) Show that it is monotone and bounded, and use the theorem of Step 4.
- (B) Find a candidate L and show that the gap to it shrinks at least by a fixed factor c below 1 at every step: $$\lvert x_{n+1} - L \rvert \le c\,\lvert x_n - L \rvert$$. Then the gap after n steps is at most $$c^n$$ times the first gap, and $$c^n \to 0$$.

**Then, and only then, pass to the limit** to find out which number it is. With way (B) this is already done, since the gap to L goes to 0.

An example of way (A). Let $$a_1 = \sqrt2$$ and $$a_{n+1} = \sqrt{2 + a_n}$$:

$$\sqrt2, \qquad \sqrt{2 + \sqrt2}, \qquad \sqrt{2 + \sqrt{2 + \sqrt2}}, \qquad \dots$$

In decimals these are 1.41421, 1.84776, 1.96157, then 1.99037 and 1.99759.

*Ceiling.* Every term is below 2. The first is, and if $$a_n < 2$$ then $$a_{n+1} = \sqrt{2 + a_n} < \sqrt4 = 2$$. By induction all are.

*Rising.* Since $$a_n < 2$$, we have $$a_n^2 < 2a_n = a_n + a_n < 2 + a_n$$. Taking roots of these positive numbers, $$a_n < \sqrt{2 + a_n} = a_{n+1}$$.

So the sequence converges. Only now pass to the limit. The root may be applied, so $$L = \sqrt{2 + L}$$. Squaring gives $$L^2 - L - 2 = 0$$, with the solutions 2 and −1. All terms are at least $$\sqrt2$$, so the limit is at least $$\sqrt2$$, and −1 is out. The limit is 2.

Notice that the equation offered a false candidate, −1, which squaring had let in. The facts about the terms removed it. Here too the equation only lists and the sequence decides.

An example of way (B). Let $$x_0 = 1$$ and $$x_{n+1} = 1 + \tfrac{1}{x_n}$$. The terms are 1, 2, 1.5, 1.6667, 1.6, 1.625, 1.6154 and so on. They jump up and down, so way (A) is closed. The candidates are the solutions of $$L = 1 + \tfrac1L$$, that is of $$L^2 = L + 1$$. The positive one is $$\varphi = \tfrac{1 + \sqrt5}{2} = 1.6180$$, the number that lesson 5.6 found in the rabbits of Fibonacci. Subtract the equation for φ from the rule:

$$x_{n+1} - \varphi = \frac{1}{x_n} - \frac{1}{\varphi} = \frac{\varphi - x_n}{\varphi\,x_n}$$

Every term is at least 1, as the rule shows. So the bottom is at least φ, and

$$\lvert x_{n+1} - \varphi \rvert \le \frac{1}{\varphi}\,\lvert x_n - \varphi \rvert = 0.618\,\lvert x_n - \varphi \rvert$$

The gap loses at least 38% at every step. After n steps it is at most $$0.618^n$$ times the first gap, which was 0.618. The sequence converges to φ, and the estimate even says how fast: at most 0.001 after 14 steps.

In way (B) the factor must be one fixed number below 1. "The gap gets smaller at every step" is not enough. A gap of $$1 + \tfrac1n$$ gets smaller at every step and never gets below 1.

The lakes are a case for way (B) as well, and Example 3 works it out. The gap to the level is multiplied at each step by a factor near 0.8 on the upper lake and near 1.2 on the lower one. A level that multiplies gaps by 1.2 cannot be the limit of a sequence that never lands on it exactly.

## Where the formula comes from

The steps used six facts without proof. Here they are, in the order in which they depend on each other. Everything rests on the sentence of Step 1 and on the monotone convergence theorem, and that theorem is the one debt that is left for lesson 8.9.

**Powers of a number between −1 and 1 go to 0.** Let r lie between 0 and 1 and write $$r = \tfrac{1}{1 + h}$$ with a positive h. Bernoulli's inequality (lesson 5.5) says $$(1 + h)^n \ge 1 + nh$$. So

$$0 < r^n = \frac{1}{(1 + h)^n} \le \frac{1}{1 + nh} < \frac{1}{nh}$$

Name a tolerance t. From the index $$\tfrac{1}{ht}$$ on, the right side is below t, and so is $$r^n$$. For a negative r the size of $$r^n$$ is the n-th power of the size of r, and that goes to 0 by what was just shown. The proof also shows the price of an r close to 1: h is small then, and the index $$\tfrac{1}{ht}$$ is large.

**The n-th root of n goes to 1.** For n from 2 on the root is greater than 1. Write it as $$1 + h_n$$ with a positive $$h_n$$. Then $$n = (1 + h_n)^n$$. Expand with the binomial theorem (lesson 5.8). All terms are positive, so the power is at least as large as any one of them. Keep the term with $$h_n^2$$:

$$\begin{aligned} &n = (1 + h_n)^n \ge \frac{n\,(n - 1)}{2}\,h_n^2 \\[4pt] &\text{so}\quad 0 < h_n \le \sqrt{\frac{2}{n - 1}} \end{aligned}$$

The right side goes to 0, and the squeeze gives $$h_n \to 0$$. For n = 100 the root is 1.0471 and the bound says "at most 1.1421". The bound is rough, and it is enough.

**The upper wall of the cage falls.** Step 5 claimed that $$b_n = \left(1 + \tfrac1n\right)^{n+1}$$ falls. Turn the base upside down:

$$1 + \frac1n = \frac{n + 1}{n} = \frac{1}{1 - \frac{1}{n + 1}} \qquad\text{so}\qquad b_n = \frac{1}{c_{n+1}}$$

where $$c_m = \left(1 - \tfrac1m\right)^m$$.

So $$b_n$$ falls if $$c_m$$ rises. That follows from the inequality of the means, exactly as in lesson 5.10. Take m copies of $$1 - \tfrac1m$$ and one number 1. Their sum is m, so their arithmetic mean is $$\tfrac{m}{m + 1} = 1 - \tfrac{1}{m + 1}$$. Their product is $$c_m$$. The geometric mean is below the arithmetic mean, because the numbers are not all equal:

$$\begin{aligned} &\sqrt[m+1]{c_m} < 1 - \frac{1}{m + 1} \\[4pt] &\text{so}\quad c_m < \left(1 - \frac{1}{m + 1}\right)^{m+1} = c_{m+1} \end{aligned}$$

There is a second result in this for free. Since $$b_n \to e$$, the sequence $$c_{n+1} = \tfrac{1}{b_n}$$ goes to $$\tfrac1e$$. That is the second row of the table in Step 5, proved without logarithms.

**A cage for the logarithm.** The first wall rises strictly, so no term reaches e, and in the same way no term of the second wall does: $$\left(1 + \tfrac1n\right)^n < e < \left(1 + \tfrac1n\right)^{n+1}$$. Take the natural logarithm of all three. It rises, so the order is kept, and $$\ln e = 1$$:

$$n \ln\left(1 + \frac1n\right) < 1 < (n + 1) \ln\left(1 + \frac1n\right)$$

Divide the left half by n and the right half by n + 1:

$$\frac{1}{n + 1} < \ln\left(1 + \frac1n\right) < \frac1n$$

For n = 10 this reads $$0.0909 < 0.0953 < 0.1$$. Problem 9 runs on this cage, and problem 6 on the one for e.

**$$\ln(1 + u)$$ over u goes to 1.** Let u be a real number between 0 and 1, and let n be the whole number with $$\tfrac{1}{n + 1} < u \le \tfrac1n$$. The logarithm rises, so by the cage

$$\begin{aligned} \frac{1}{n + 2} &< \ln\left(1 + \frac{1}{n + 1}\right) < \ln(1 + u) \\[4pt] &\le \ln\left(1 + \frac1n\right) < \frac1n \end{aligned}$$

Divide by u, which lies between $$\tfrac{1}{n+1}$$ and $$\tfrac1n$$. The quotient is largest when the top is large and the bottom small, and the other way round:

$$\frac{n}{n + 2} < \frac{\ln(1 + u)}{u} < \frac{n + 1}{n}$$

As u goes to 0 from the right, n passes every bound, and both walls go to 1. For a negative u, write $$u = -v$$ and $$w = \tfrac{v}{1 - v}$$. Then $$1 - v = \tfrac{1}{1 + w}$$, so $$\ln(1 - v) = -\ln(1 + w)$$, and

$$\begin{aligned} &\frac{\ln(1 - v)}{-v} = \frac{\ln(1 + w)}{w} \cdot \frac{w}{v} \\[4pt] &\quad = \frac{\ln(1 + w)}{w} \cdot \frac{1}{1 - v} \\[4pt] &\quad \longrightarrow 1 \cdot 1 \end{aligned}$$

So $$\lim_{u \to 0} \tfrac{\ln(1 + u)}{u} = 1$$ from both sides. Renaming $$u = e^h - 1$$, as lesson 8.3 did in the other direction, turns this into

$$\lim_{h \to 0} \frac{e^h - 1}{h} = 1$$

Lesson 4.2 took three things on trust: that $$\left(1 + \tfrac1n\right)^n$$ settles on a number, that $$\left(1 + \tfrac{r}{n}\right)^n$$ settles on $$e^r$$, and that $$e^h \approx 1 + h$$ for small h. All three are now proved, given the monotone convergence theorem.

**The sequence sin n has no limit.** Suppose it had one, L. The addition formulas of lesson 6.8 give

$$\sin(n + 1) - \sin(n - 1) = 2 \cos n \,\sin 1$$

The left side would go to L − L = 0. Since $$\sin 1$$ is a fixed number that is not 0, $$\cos n$$ would go to 0. In the same way

$$\cos(n + 1) - \cos(n - 1) = -2 \sin n \,\sin 1$$

and the left side would go to 0 − 0, so $$\sin n$$ would go to 0. But $$\sin^2 n + \cos^2 n = 1$$ for every n, and the left side would go to 0 + 0. That is a contradiction, so there is no limit. Notice how the proof uses the laws: it never computes a single term.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Three sentences carry the lesson. The limit: for every tolerance, from some index on, every term. The theorem: rising with a ceiling converges, and nothing says where. The rule: if it converges, then L = g(L), so prove the "if" first. For a form $$1^\infty$$, take the logarithm and look at base minus 1, times exponent. For $$r^n$$ and $$\sqrt[n]{n}$$, write the number as 1 + h and expand.
</div>

## Worked by hand

### Example 1: Logarithms from the square-root key

Before there were machines, a table of logarithms had to be made from additions, multiplications and square roots, by hand. Henry Briggs, who published the first large table of logarithms to base 10 in 1624, began by taking the square root of 10 fifty-four times in a row, to some thirty decimal places. This example shows what he was after, on a pocket calculator that has a square-root key and no logarithm key.

Press the root key k times on the number 2, subtract 1, and multiply by $$2^k$$:

$$a_k = 2^k \left(\sqrt[2^k]{2} - 1\right)$$

**Asked.** (a) The terms for k = 1, 2, 3, 5 and 10. (b) The form of the limit, the limit itself, and a proof. (c) How the error shrinks, and how many roots Briggs needed. (d) The logarithm of 2 to base 10 from root keys alone. (e) What happens if you keep pressing.

**Plan.** Compute. Rename $$h = \tfrac{1}{2^k}$$ to see a limit of lesson 8.2, and prove it with the limit that was just derived. Read the error off the table. Use the change of base of lesson 4.4 and the quotient law.

**Work.** (a) The root in row k is what the display shows after k presses of the key.

| k | root shown | $$a_k$$ | error |
| --- | --- | --- | --- |
| 1 | 1.414213562 | 0.828427 | 0.135280 |
| 2 | 1.189207115 | 0.756828 | 0.063681 |
| 3 | 1.090507733 | 0.724062 | 0.030915 |
| 5 | 1.021897149 | 0.700709 | 0.007562 |
| 10 | 1.000677131 | 0.693382 | 0.000235 |

The factors $$2^k$$ are 2, 4, 8, 32 and 1024. The last column is $$a_k - 0.693147$$, the distance to the number that part (b) will find.

(b) The first factor goes to ∞. The bracket goes to 0, because the roots of 2 go to 1 (Step 3). This is the form ∞ · 0, and nothing can be read off it. With $$h = \tfrac{1}{2^k}$$ the term is $$\tfrac{2^h - 1}{h}$$, and h goes to 0. Lesson 8.2 met this quotient in a table and guessed 0.693. Now write $$2^h = e^{h \ln 2}$$ and put $$u = h \ln 2$$, which also goes to 0:

$$\frac{2^h - 1}{h} = \ln 2 \cdot \frac{e^{u} - 1}{u} \longrightarrow \ln 2 \cdot 1$$

So $$a_k \to \ln 2 = 0.693147\ldots$$ The limit as h goes to 0 through all real numbers exists, so it exists along the particular values $$h = \tfrac12, \tfrac14, \tfrac18$$ and so on. That is the bridge of Step 3, used at 0 in place of ∞.

(c) The last column roughly halves with each root: 0.1353, 0.0637, 0.0309. From k = 5 to k = 10 it falls by the factor $$\tfrac{0.007562}{0.000235} = 32.2$$, close to $$2^5$$. Each press of the key buys one more binary digit, which is 0.3 of a decimal digit. For the number 10 the same computation gives $$1024 \left(\sqrt[1024]{10} - 1\right) = 2.305176$$ against $$\ln 10 = 2.302585$$, an error of 0.0026. Halve that 44 more times and it is about $$1.5 \cdot 10^{-16}$$. With 54 roots Briggs had a number good to fifteen places, and his table gives fourteen. (Why the error halves is a question for Stage 11.)

(d) By the change of base, $$\log_{10} 2 = \tfrac{\ln 2}{\ln 10}$$. Both logarithms are limits of sequences of this kind, and the bottom one is not 0, so the quotient law applies. The factors $$2^k$$ cancel:

$$\begin{aligned} &\log_{10} 2 = \lim_{k \to \infty} \frac{\sqrt[2^k]{2} - 1}{\sqrt[2^k]{10} - 1} \\[4pt] &k = 10: \quad \frac{0.000677131}{0.002251148} = 0.30079 \end{aligned}$$

The true value is 0.30103. Ten presses on 2, ten on 10 and one division give three digits of a logarithm.

(e) If ten roots are good, are thirty better? On a calculator that keeps nine places after the point, the display after 20 roots is 1.000000661, and $$2^{20} \cdot 0.000000661 = 0.693109$$. That is worse than the value for k = 15, which is 0.693142. After 25 roots the display reads 1.000000020 and the product is 0.671. After 30 roots it reads 1.000000000, and the product is 0 from then on.

{% include figure.html name="seq-briggs" caption="The same sequence twice. Worked out exactly, it closes in on ln 2. On a calculator with ten digits it follows for a while, then loses its grip, and ends at 0." %}

**Close.** The sequence converges to ln 2. What the calculator produces is another sequence, and that one converges to 0. In the form ∞ · 0 the small factor is a difference of two nearly equal numbers, and far out it has no digits left to multiply. Briggs carried thirty places for exactly this reason. The fourth habit of lesson 8.2 holds for sequences as well: go far enough, and not too far.

**Answer:** (a) 0.828427, 0.756828, 0.724062, 0.700709, 0.693382. (b) The form ∞ · 0, with the limit ln 2. (c) The error about halves with each root. (d) 0.30079 from ten roots, against 0.30103. (e) On ten digits the best value comes near k = 15, and from k = 30 on the result is 0.

### Example 2: Your move. The true period of a swing

A playground swing hangs on chains of 2.5 m. For small swings its period is $$T_0 = 2\pi\sqrt{\tfrac{L}{g}}$$ with L = 2.5 m and g = 9.81 m/s². Lesson 6.14 showed that a wider swing takes a little longer and gave the rule $$T \approx T_0\left(1 + \tfrac{\theta_0^2}{16}\right)$$ for a swing that reaches the angle $$\theta_0$$, in radians, on each side.

A child who swings up to 60° on each side is beyond "a little". The exact period of a pendulum, which this track can derive only in Stage 10, is

$$T = \frac{T_0}{M\left(1,\, \cos\frac{\theta_0}{2}\right)}$$

Here M(a, b) is the **arithmetic-geometric mean** of two positive numbers. It is defined by a pair of sequences. Start with $$a_0 = a$$ and $$b_0 = b$$, and at every step replace the two numbers by their two means:

$$a_{n+1} = \frac{a_n + b_n}{2} \qquad\qquad b_{n+1} = \sqrt{a_n\,b_n}$$

M(a, b) is the number that both sequences close in on. Carl Friedrich Gauss studied this mean around 1800 and found its link to the kind of integral that the pendulum leads to.

**Asked.** (a) The two sequences for a swing of 60°, until they agree to six places. (b) A proof that $$b_n \le b_{n+1} \le a_{n+1} \le a_n$$ at every step, for any start with $$0 < b_0 \le a_0$$. (c) A proof that both sequences converge, and to the same number. (d) The period of the swing at 60°, against $$T_0$$ and against the rule of lesson 6.14. (e) What passing to the limit in the two rules tells you about M.

**Plan.** Compute. For (b) use the inequality of the two means (lesson 5.10). For (c) use the theorem of Step 4, then look at the gap. For (e) do what the planner did, and read the result with care.

Try each part before you open it.

<details class="check" markdown="1">
<summary>Part (a): the two sequences</summary>

The start is $$a_0 = 1$$ and $$b_0 = \cos 30° = 0.8660254$$.

| n | $$a_n$$ | $$b_n$$ | gap $$a_n - b_n$$ |
| --- | --- | --- | --- |
| 0 | 1.0000000 | 0.8660254 | 0.1339746 |
| 1 | 0.9330127 | 0.9306049 | 0.0024078 |
| 2 | 0.9318088 | 0.9318080 | 0.0000008 |
| 3 | 0.9318084 | 0.9318084 | 0.0000000 |

For example $$a_1 = \tfrac{1 + 0.8660254}{2} = 0.9330127$$ and $$b_1 = \sqrt{0.8660254} = 0.9306049$$. After three steps the two agree to seven places: $$M(1,\, 0.8660254) = 0.9318084$$.

</details>

<details class="check" markdown="1">
<summary>Part (b): the order of the four numbers</summary>

Suppose $$0 < b_n \le a_n$$. Three small steps.

The inequality of the two means says $$\sqrt{a_n b_n} \le \tfrac{a_n + b_n}{2}$$. That is $$b_{n+1} \le a_{n+1}$$.

Replace $$b_n$$ by the larger $$a_n$$ in the arithmetic mean: $$a_{n+1} = \tfrac{a_n + b_n}{2} \le \tfrac{a_n + a_n}{2} = a_n$$.

Replace $$a_n$$ by the smaller $$b_n$$ in the geometric mean: $$b_{n+1} = \sqrt{a_n b_n} \ge \sqrt{b_n b_n} = b_n$$.

Together: $$b_n \le b_{n+1} \le a_{n+1} \le a_n$$. In particular $$0 < b_{n+1} \le a_{n+1}$$, so the supposition holds again at the next step, and by induction at every step.

</details>

<details class="check" markdown="1">
<summary>Part (c): both converge, to the same number</summary>

By part (b) the sequence $$a_n$$ falls, and all its terms are at least $$b_0$$. The sequence $$b_n$$ rises, and all its terms are at most $$a_0$$. By the monotone convergence theorem both converge. Call the limits A and B.

Now the gap. Since $$b_{n+1} \ge b_n$$,

$$\begin{aligned} a_{n+1} - b_{n+1} &\le a_{n+1} - b_n \\[4pt] &= \frac{a_n + b_n}{2} - b_n \\[4pt] &= \frac{a_n - b_n}{2} \end{aligned}$$

The gap at least halves at every step. So it is at most $$\tfrac{a_0 - b_0}{2^n}$$, which goes to 0. Both sequences converge, so the difference law may be used: $$A - B = \lim\,(a_n - b_n) = 0$$. The two limits are equal.

The table shows much more than halving. The gap goes 0.134, 0.0024, 0.0000008: each is roughly a seventh of the square of the one before. In fact $$a_{n+1} - b_{n+1} = \tfrac12\left(\sqrt{a_n} - \sqrt{b_n}\right)^2$$, as multiplying out shows, and a square of a small number is very small. The number of correct digits about doubles at every step. Halving is what the proof guarantees. Squaring is what happens.

</details>

<details class="check" markdown="1">
<summary>Part (d): the period of the swing</summary>

$$\begin{aligned} &T_0 = 2\pi\sqrt{\frac{2.5}{9.81}} = 3.172 \text{ s} \\[4pt] &T = \frac{3.172}{0.9318084} = 3.404 \text{ s} \end{aligned}$$

The wide swing takes 7.3% longer, almost a quarter of a second on every swing. The rule of lesson 6.14, with $$\theta_0 = \tfrac{\pi}{3} = 1.0472$$:

$$\begin{aligned} &1 + \frac{1.0472^2}{16} = 1.0685 \\[4pt] &\text{so}\quad T \approx 3.172 \cdot 1.0685 = 3.389 \text{ s} \end{aligned}$$

The rule catches 6.9 of the 7.3 percent. At 60° it is still good to half a percent of the period. At 90° it gives 1.154 against the true 1.180, and from there on it falls behind quickly.

{% include figure.html name="seq-swing" caption="The period of a pendulum against the width of its swing, both measured against the period for small swings. The dashed curve is the rule of lesson 6.14." %}

</details>

<details class="check" markdown="1">
<summary>Part (e): passing to the limit</summary>

Both sequences converge (part (c)), so passing to the limit is allowed. The first rule gives $$A = \tfrac{A + B}{2}$$, that is A = B. The root may be applied, so the second rule gives $$B = \sqrt{AB}$$, that is $$B^2 = AB$$ and again A = B.

Both equations say that the two limits are equal, and that was known. About the value of the common limit they say nothing: every positive number M satisfies $$M = \tfrac{M + M}{2}$$ and $$M = \sqrt{M \cdot M}$$. The list of candidates is the whole positive number line.

This is the opposite of the examples in Step 6. There the rule had one or two fixed points, and the limit forgot where the sequence had started. Here every number is a fixed point, and the limit depends on the start and on nothing else. There is no formula for M(a, b) in terms of the functions of this track. The sequence is the way to compute it, and it is a very good way: three steps for seven digits.

</details>

**Close.** A check on M: it must lie between the two starting numbers, since it lies between $$b_n$$ and $$a_n$$ for every n. Indeed 0.866 < 0.9318 < 1. A check on the physics: for a tiny swing $$\cos\tfrac{\theta_0}{2}$$ is nearly 1, the mean of 1 and nearly 1 is nearly 1, and T is nearly $$T_0$$, as it must be.

**Answer:** (a) M(1, 0.8660254) = 0.9318084 after three steps. (b), (c) See the parts. (d) 3.404 s against $$T_0 = 3.172$$ s, which is 7.3% longer. The rule of lesson 6.14 gives 3.389 s. (e) Only that the two limits are equal. The value has to be computed.

### Example 3: Off the usual path. One lake settles, the other never does

Back to the two lakes, with $$x_{n+1} = r\,x_n\,(1 - x_n)$$ and $$x_0 = 0.2$$.

**Asked.** For r = 2.8 and for r = 3.2: does the share converge to the planner's level $$L = 1 - \tfrac1r$$? Give a proof each time.

**The wrong turn.** The planner's report:

> "Next summer equals this summer in the long run, so L = r L (1 − L), so L = 1 − 1/r. The lower lake settles at 0.6875."

Every step of the algebra is right, and the conclusion is false. The first clause assumes what was to be shown. A second wrong turn is quieter: to look at the left half of the table and say "the upper lake converges, you can see it". Twelve terms of a table are the beginning of a sequence, and the beginning does not matter.

**Plan.** Way (B) of Step 6. Find out what one step of the rule does to the gap between the share and the level.

**Work.** The level satisfies $$L = r\,L\,(1 - L)$$. Subtract this from the rule and factor:

$$\begin{aligned} x_{n+1} - L &= r\left[(x_n - L) - (x_n^2 - L^2)\right] \\[4pt] &= r\,(x_n - L)(1 - x_n - L) \end{aligned}$$

Since $$r\,(1 - L) = 1$$, the last factor times r is $$1 - r\,x_n$$. So

$$x_{n+1} - L = (1 - r\,x_n)\,(x_n - L)$$

One summer multiplies the gap by $$1 - r\,x_n$$. For a share close to the level this factor is close to $$1 - rL = 2 - r$$.

| | upper lake, r = 2.8 | lower lake, r = 3.2 |
| --- | --- | --- |
| level L | 0.6429 | 0.6875 |
| factor at the level, 2 − r | −0.8 | −1.2 |
| what a small gap does | changes sign, loses a fifth | changes sign, gains a fifth |

The sign explains the jumping in both columns of the opening table. The size decides everything else.

*The upper lake.* Take any share between 0.5 and 0.7. The factor $$1 - 2.8x$$ then lies between $$1 - 1.4 = -0.4$$ and $$1 - 1.96 = -0.96$$, so its size is at most 0.96. And the next share is again between 0.5 and 0.7: the product $$x\,(1 - x) = \tfrac14 - \left(x - \tfrac12\right)^2$$ is largest at one half and falls from there, so for these shares the rule gives values between $$2.8 \cdot 0.7 \cdot 0.3 = 0.588$$ and $$2.8 \cdot 0.5 \cdot 0.5 = 0.7$$. The share of summer 2 is 0.6924, inside the range. So from summer 2 on the share never leaves the range, and

$$\begin{aligned} &\lvert x_{n+1} - L \rvert \le 0.96\,\lvert x_n - L \rvert \\[4pt] &\text{so}\quad \lvert x_n - L \rvert \le 0.96^{\,n-2} \cdot 0.05 \end{aligned}$$

The right side goes to 0. The upper lake converges to $$L = \tfrac{9}{14} = 0.6429$$. The planner was right about this lake, and now it is proved.

*The lower lake.* Suppose the share converged to L = 0.6875. Then from some summer on, every share would be within 0.05 of L, between 0.6375 and 0.7375. For such shares the factor $$1 - 3.2x$$ lies between −1.04 and −1.36. Its size is at least 1.04. So from that summer on every gap would be larger than the one before, and a sequence of growing gaps cannot go to 0. One loophole is left: a gap that is exactly 0. If some summer's share were exactly 0.6875, all later ones would be too.

Close the loophole with fractions. The start is $$\tfrac15$$ and the rate is $$\tfrac{16}{5}$$. If a share is $$\tfrac{p}{q}$$ with q a power of 5 and p not divisible by 5, the next one is

$$\frac{16}{5} \cdot \frac{p}{q} \cdot \frac{q - p}{q} = \frac{16\,p\,(q - p)}{5\,q^2}$$

The bottom is again a power of 5. The top is again not divisible by 5, because none of 16, p and q − p is. So every share is a fraction in lowest terms whose bottom is a power of 5: $$\tfrac15$$, $$\tfrac{64}{125}$$, $$\tfrac{62464}{78125}$$ and so on. The level is $$\tfrac{11}{16}$$, whose bottom is 16. No share ever equals it.

So the share does not converge to 0.6875. The only other fixed point of the rule is 0, and the share cannot converge to that either: for a share below one half the rule gives at least $$3.2 \cdot \tfrac12 = 1.6$$ times the share, so small shares grow, and by the same fractions no share is ever 0. A limit would have to be a fixed point, and none is left. The share of the lower lake diverges. It is bounded, because the rule never gives more than $$\tfrac{3.2}{4} = 0.8$$, so it does not run off. That it flips, and does not wander, is what the table shows. It is not proved here. A proof would take two summers as one step and use way (B) once more: near 0.5130, two summers together multiply a gap by about 0.16.

{% include figure.html name="seq-cobweb" caption="Each step of the staircase goes up or down to the curve of the rule and then across to the line y = x. The dot is the level. On the left the stairs wind in onto it. On the right the start was placed right beside the level on purpose, at 0.66, and the stairs wind away from it until they run round one square for ever." %}

**Close.** What the lower lake does in place of settling can be read from the table: its shares come closer and closer to a pair of numbers, 0.5130 and 0.7995, which the rule sends to each other. Check one: $$3.2 \cdot 0.5130 \cdot 0.4870 = 0.7995$$. The long-run average of the two is 0.656. The planner's 0.6875 is not the value in any summer, and it is not the average either.

The factor at the level is 2 − r for every rate. Its size is below 1 exactly when r lies between 1 and 3. For those rates a share near the level is pulled in. Beyond 3 it is pushed away. One line of algebra would have told the planner which case each lake was.

**Answer:** The upper lake converges to $$\tfrac{9}{14} = 0.6429$$, with gaps that shrink at least by the factor 0.96 per summer from summer 2 on. The lower lake does not converge. In the long run it alternates between shares near 0.5130 and 0.7995.

## What people get wrong

- **Solving L = g(L) and calling the solution the limit.** The equation is what a limit must satisfy if there is one. *How to notice:* you never showed that the sequence converges. Compute five terms. If they move away from your L, or jump around it without closing in, stop. For a rule, work out the factor by which one step multiplies the gap.
- **"The steps get smaller, so it converges."** The sums $$1 + \tfrac12 + \tfrac13 + \dots$$ grow by less and less and pass every bound. A program that stops "when the change is below 0.000001" reports a number for them all the same. *How to notice:* small steps are needed for convergence and do not prove it. Ask for a ceiling, or for a gap that shrinks by a fixed factor.
- **Taking a ceiling for the limit.** The sums of $$\tfrac{1}{k^2}$$ are below 2, and their limit is 1.645. *How to notice:* the theorem of Step 4 was your only argument. It proves that a limit exists and that it is at most the ceiling.
- **Reading $$1^\infty$$ as 1.** "The base goes to 1, so the power goes to 1" would make e equal to 1. *How to notice:* n stands in the base and in the exponent. Multiply the base minus 1 by the exponent. If that product does not go to 0, the limit is not 1.
- **"It keeps coming back to 5, so the limit is 5."** Endlessly many terms near a number give a subsequence with that limit, and no more. *How to notice:* ask whether every term from some index on is near. Look for a second subsequence that goes elsewhere.
- **"It is bounded, so it converges."** Without "rising" or "falling" a bounded sequence may flip or wander. *How to notice:* you used a ceiling and a floor and never looked at the order of the terms.
- **Using the sum law on a sum whose number of terms grows.** $$\tfrac1n + \tfrac1n + \dots + \tfrac1n$$ with n terms is 1 for every n, although each term goes to 0. *How to notice:* the laws are for a fixed number of sequences. If the number of pieces depends on n, they do not apply.
- **Trusting a machine far out.** The calculator of Example 1 gave 0 as the limit, and $$\left(1 + \tfrac1n\right)^n$$ comes out as 1 on a computer for $$n = 10^{16}$$. *How to notice:* the values get better for a while and then worse. Take the term before the trouble starts, or find a sequence that gets there faster.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find the limit of each sequence, or say that it has none.

- (a) $$\dfrac{3n^2 - n}{n^2 + 5}$$
- (b) $$\sqrt{4n^2 + 3n} - 2n$$
- (c) $$n \sin\dfrac{2}{n}$$
- (d) $$0.99^n$$
- (e) $$(-1.01)^n$$
- (f) $$\sqrt[n]{5n}$$
- (g) $$\dfrac{n!}{n^n}$$
- (h) $$\dfrac{1 + 2 + 3 + \dots + n}{n^2}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Divide the top and the bottom by n²: $$\dfrac{3 - \frac1n}{1 + \frac{5}{n^2}} \to 3$$.

(b) The form is ∞ − ∞. With the partner of the root, $$\dfrac{3n}{\sqrt{4n^2 + 3n} + 2n} = \dfrac{3}{\sqrt{4 + \frac3n} + 2} \to \dfrac{3}{4}$$.

(c) Put $$u = \tfrac2n$$, which goes to 0. Then $$n = \tfrac2u$$ and the term is $$2 \cdot \tfrac{\sin u}{u} \to 2$$.

(d) 0.99 lies between −1 and 1, so the powers go to 0. They take their time: $$0.99^{100} = 0.366$$ and $$0.99^{1000} = 0.00004$$.

(e) No limit. The sizes $$1.01^n$$ pass every bound, so the sequence is not bounded. The signs alternate, so it does not go to ∞ or to −∞ either.

(f) $$\sqrt[n]{5n} = \sqrt[n]{5} \cdot \sqrt[n]{n} \to 1 \cdot 1 = 1$$, by two rows of the table in Step 3 and the product law.

(g) Write the term as a product of n fractions: $$\dfrac{n!}{n^n} = \dfrac1n \cdot \dfrac2n \cdot \dfrac3n \cdots \dfrac{n}{n}$$. The first factor is $$\tfrac1n$$ and all the others are at most 1. So $$0 < \tfrac{n!}{n^n} \le \tfrac1n$$, and the squeeze gives 0.

(h) The top is $$\tfrac{n\,(n + 1)}{2}$$ (lesson 5.3). So the term is $$\dfrac{n + 1}{2n} = \dfrac12 + \dfrac{1}{2n} \to \dfrac12$$. Each single piece $$\tfrac{k}{n^2}$$ goes to 0, and the sum does not. The number of pieces grows with n, so the sum law has nothing to say here.

**Check.** At n = 1000 the terms are (a) 2.99899, (b) 0.74986, (c) 1.9999987, (f) 1.00855 and (h) 0.5005. For (g), n = 10 gives 0.00036.

**Answer:** (a) 3. (b) $$\tfrac34$$. (c) 2. (d) 0. (e) No limit. (f) 1. (g) 0. (h) $$\tfrac12$$.

</details>

**2.** Does the sequence converge? If it does, give the limit. If it does not, say in which of the three ways it fails, or whether it mixes two of them, and prove it with subsequences or with a bound.

- (a) $$(-1)^n\,\dfrac{n}{n + 1}$$
- (b) $$\sin\dfrac{n\pi}{2}$$
- (c) $$n^{(-1)^n}$$
- (d) $$\dfrac{1 + (-1)^n}{n}$$
- (e) $$\sqrt{n + 1} - \sqrt{n}$$
- (f) the n-th digit after the point of $$\tfrac17 = 0.142857142857\ldots$$
- (g) $$\dfrac{n^2 + 1}{n + 100}$$
- (h) $$\cos\dfrac1n$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Diverges, it flips. The terms with an even index are $$\tfrac{n}{n+1}$$ and go to 1. Those with an odd index are $$-\tfrac{n}{n+1}$$ and go to −1. Two subsequences with different limits.

(b) Diverges, it flips. The terms are 1, 0, −1, 0, 1, 0, −1, 0 and so on. The terms with the indices 1, 5, 9 and so on are all 1. Those with the indices 2, 4, 6 and so on are all 0.

(c) Diverges, a mixture: it jumps to and fro, and it is not bounded. The terms are 1, 2, $$\tfrac13$$, 4, $$\tfrac15$$, 6 and so on. For an even index the term is n, and that subsequence passes every bound. The sequence does not go to ∞ either, because the terms with an odd index, $$\tfrac1n$$, go to 0.

(d) Converges to 0. The terms are 0, 1, 0, $$\tfrac12$$, 0, $$\tfrac13$$ and so on. They jump, and still $$0 \le \tfrac{1 + (-1)^n}{n} \le \tfrac2n$$, so the squeeze gives 0. Jumping is not the same as having no limit.

(e) Converges to 0. With the partner, $$\sqrt{n + 1} - \sqrt{n} = \dfrac{1}{\sqrt{n + 1} + \sqrt{n}}$$, and the bottom passes every bound.

(f) Diverges, it flips, between six values. The digits repeat with the period 6: 1, 4, 2, 8, 5, 7. The digits number 1, 7, 13 and so on are all 1. The digits number 2, 8, 14 and so on are all 4.

(g) Diverges, it runs off. Divide by n: $$\dfrac{n + \frac1n}{1 + \frac{100}{n}}$$. The top goes to ∞ and the bottom to 1. The first terms give no hint of this: $$a_1 = \tfrac{2}{101}$$. For a limit only the tail counts.

(h) Converges to 1. The cosine may be applied: $$\tfrac1n \to 0$$, so $$\cos\tfrac1n \to \cos 0 = 1$$.

**Check.** (e) at n = 100: $$\sqrt{101} - 10 = 0.0499$$, and $$\tfrac{1}{2\sqrt{100}} = 0.05$$. (g) at n = 100: $$\tfrac{10{,}001}{200} = 50.005$$, and at n = 10,000 the term is about 9,901. (h) at n = 10: 0.9950.

**Answer:** (a) Diverges. (b) Diverges. (c) Diverges, unbounded. (d) 0. (e) 0. (f) Diverges. (g) Goes to ∞. (h) 1.

</details>

**3.** Each sequence has the form $$1^\infty$$. Find its limit. Decide first, in your head, whether the base or the exponent will win.

- (a) $$\left(1 + \dfrac3n\right)^n$$
- (b) $$\left(1 - \dfrac2n\right)^n$$
- (c) $$\left(1 + \dfrac1n\right)^{3n}$$
- (d) $$\left(1 + \dfrac1n\right)^{\sqrt{n}}$$
- (e) $$\left(1 + \dfrac{1}{\sqrt{n}}\right)^n$$
- (f) $$\left(\dfrac{n}{n + 1}\right)^n$$
- (g) $$\left(\dfrac{n + 2}{n - 1}\right)^n$$
- (h) $$\left(1 - \dfrac{1}{n^2}\right)^n$$

<details class="check" markdown="1">
<summary>Solution</summary>

In each case multiply the base minus 1 by the exponent (Step 5).

(a) $$\tfrac3n \cdot n = 3$$. The limit is $$e^3 = 20.0855$$.

(b) $$-\tfrac2n \cdot n = -2$$. The limit is $$e^{-2} = 0.1353$$.

(c) $$\tfrac1n \cdot 3n = 3$$. The limit is $$e^3$$ again. A second way: the term is the cube of $$\left(1 + \tfrac1n\right)^n$$, and the product law gives $$e \cdot e \cdot e$$.

(d) $$\tfrac1n \cdot \sqrt{n} = \tfrac{1}{\sqrt{n}} \to 0$$. The limit is $$e^0 = 1$$. The base wins: the exponent grows too slowly.

(e) $$\tfrac{1}{\sqrt{n}} \cdot n = \sqrt{n} \to \infty$$. The sequence goes to ∞. The exponent wins: the base comes to 1 too slowly.

(f) The base is $$1 - \tfrac{1}{n + 1}$$, so the product is $$-\tfrac{n}{n + 1} \to -1$$ and the limit is $$\tfrac1e = 0.3679$$. A second way: the term is 1 over $$\left(1 + \tfrac1n\right)^n$$, and the quotient law gives $$\tfrac1e$$.

(g) The base is $$1 + \tfrac{3}{n - 1}$$, so the product is $$\tfrac{3n}{n - 1} \to 3$$. The limit is $$e^3$$.

(h) $$-\tfrac{1}{n^2} \cdot n = -\tfrac1n \to 0$$. The limit is 1. A second way: $$1 - \tfrac{1}{n^2} = \left(1 - \tfrac1n\right)\left(1 + \tfrac1n\right)$$, so the term is $$\left(1 - \tfrac1n\right)^n \left(1 + \tfrac1n\right)^n \to \tfrac1e \cdot e = 1$$.

**Check.** At n = 10,000: (a) 20.0765, (b) 0.13531, (d) 1.01005, (f) 0.36790, (g) 20.0825, (h) 0.99990. For (e), n = 100 already gives $$1.1^{100} = 13{,}781$$.

**Answer:** (a) $$e^3$$. (b) $$e^{-2}$$. (c) $$e^3$$. (d) 1. (e) ∞. (f) $$\tfrac1e$$. (g) $$e^3$$. (h) 1.

</details>

**4.** True or false? Give a reason for each true statement and an example against each false one.

- (a) If $$a_n$$ converges, then $$a_{n+1} - a_n$$ goes to 0.
- (b) If $$a_{n+1} - a_n$$ goes to 0, then $$a_n$$ converges.
- (c) A bounded sequence converges.
- (d) A convergent sequence is bounded.
- (e) If every term is positive and the sequence converges, then the limit is positive.
- (f) If the terms with an even index go to L and the terms with an odd index go to L, then the sequence goes to L.
- (g) If the squares $$a_n^2$$ converge, then $$a_n$$ converges.
- (h) If $$a_n \to 0$$ and $$b_n$$ is bounded, then $$a_n b_n \to 0$$.
- (i) If a rising sequence has one subsequence that converges, then the whole sequence converges.
- (j) Changing the first thousand terms of a sequence can change its limit.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. $$a_{n+1}$$ is the same sequence with its first term dropped, so it has the same limit L. By the difference law, $$a_{n+1} - a_n \to L - L = 0$$.

(b) False. For $$a_n = \sqrt{n}$$ the steps go to 0, by problem 2 (e), and the sequence runs off. This is the most common false belief about sequences, and problem 9 shows what it costs.

(c) False. $$(-1)^n$$ is bounded and flips.

(d) True, by Step 2: from some index on the terms are within 1 of the limit, and the finitely many terms before that have a largest and a smallest.

(e) False. Every $$\tfrac1n$$ is positive and the limit is 0. What is true: the limit is not negative.

(f) True. Name a tolerance. The even terms are within it from some index $$N_1$$ on, and the odd terms from some index $$N_2$$ on. Every term is even or odd, so from the larger of the two indices on every term is within the tolerance.

(g) False. For $$a_n = (-1)^n$$ the squares are all 1.

(h) True. This is "zero times bounded" from Step 3. If the sizes of all $$b_n$$ are at most B, then $$-B\,\lvert a_n \rvert \le a_n b_n \le B\,\lvert a_n \rvert$$, and both walls go to 0.

(i) True. Let the subsequence have the limit L. It rises as well, so none of its terms is above L. Take any term $$a_n$$ of the whole sequence. Somewhere after it comes a term of the subsequence, which is at least $$a_n$$ because the sequence rises, and at most L. So $$a_n \le L$$ for every n. The sequence rises and has the ceiling L, so it converges. Its limit is L, because the subsequence must have the same limit as the whole.

(j) False. The limit depends only on the terms from some index on, and that index can be taken beyond 1,000.

**Check.** For (i), try to break it: the argument needs "rising" twice, and without it the statement is false, as $$(-1)^n$$ with its even terms shows. For (f), note that it fails if only one of the two halves is known to converge.

**Answer:** (a) True. (b) False. (c) False. (d) True. (e) False. (f) True. (g) False. (h) True. (i) True. (j) False.

</details>

### In the wild

**5.** Lesson 6.9 found where Mercury stands on its orbit by repeating one step on a calculator until the numbers stopped changing. This problem asks why that worked, and when it works badly.

A body moves round the Sun on an ellipse with the eccentricity e, a number between 0 and 1. (In this problem e is always the eccentricity and never the number 2.718.) Its place at a given time follows from an angle E that solves Kepler's equation

$$E = M + e \sin E$$

where M is an angle that grows evenly with time. All angles are in radians. No formula solves the equation for E. The method of lesson 6.9 is the rule $$E_0 = M$$, $$E_{n+1} = M + e \sin E_n$$. Take for granted that the equation has a solution, and call it $$E^*$$. (Lesson 8.7 proves that there is one.)

- (a) For Mars, e = 0.0934. Take M = 2 and compute $$E_1$$ to $$E_4$$ to six places.
- (b) Lesson 8.3 proved that $$\lvert \sin a - \sin b \rvert \le \lvert a - b \rvert$$ for all a and b. Show that $$\lvert E_{n+1} - E^* \rvert \le e\,\lvert E_n - E^* \rvert$$, and conclude that the rule converges to $$E^*$$ for every M and every e below 1.
- (c) Show that $$\lvert E_0 - E^* \rvert \le e$$, so that $$\lvert E_n - E^* \rvert \le e^{\,n+1}$$. How many steps guarantee an error below $$10^{-8}$$ for Mars?
- (d) Halley's comet has e = 0.967 (lesson 5.12). How many steps does the same guarantee ask for, for an error below $$10^{-6}$$? A program reaches that accuracy after 12 steps when M = 1 and after 58 steps when M = 2. Is that a contradiction?
- (e) The formula of lesson 6.9 says $$\sin a - \sin b = 2 \cos\tfrac{a + b}{2} \sin\tfrac{a - b}{2}$$. Use it to show that one step multiplies the gap by at most $$e\,\lvert \cos m \rvert$$, where m lies halfway between $$E_n$$ and $$E^*$$. The solutions are $$E^*$$ = 1.9114 for M = 1 and $$E^*$$ = 2.5440 for M = 2. Explain the 12 and the 58. Where on its orbit is the comet when the rule is slowest?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$E_1 = 2 + 0.0934 \sin 2 = 2 + 0.0934 \cdot 0.909297 = 2.084928$$. In the same way $$E_2 = 2.081325$$, $$E_3 = 2.081490$$ and $$E_4 = 2.081483$$. The terms jump from side to side and close in fast.

(b) $$E^*$$ satisfies $$E^* = M + e \sin E^*$$. Subtract this from the rule:

$$\begin{aligned} &E_{n+1} - E^* = e\,(\sin E_n - \sin E^*) \\[4pt] &\text{so}\quad \lvert E_{n+1} - E^* \rvert \le e\,\lvert E_n - E^* \rvert \end{aligned}$$

by the inequality for the sine. This is way (B) of Step 6 with the fixed factor e. After n steps the gap is at most $$e^n$$ times the first gap, and $$e^n \to 0$$ because e lies between 0 and 1. Nothing in the argument used the value of M.

(c) $$E_0 = M$$, and $$E^* - M = e \sin E^*$$, whose size is at most e. Together with (b): $$\lvert E_n - E^* \rvert \le e^n \cdot e = e^{\,n+1}$$. For Mars $$0.0934^7 = 6.2 \cdot 10^{-8}$$ is not yet small enough, and $$0.0934^8 = 5.8 \cdot 10^{-9}$$ is. So n + 1 = 8: seven steps are guaranteed to do. Every step buys a full decimal digit, because e is close to one tenth.

(d) The guarantee needs $$0.967^{\,n+1} \le 10^{-6}$$. Taking logarithms, $$n + 1 \ge \tfrac{\ln 10^{-6}}{\ln 0.967} = \tfrac{-13.816}{-0.03356} = 411.7$$. So n + 1 = 412, which is 411 steps.

There is no contradiction. The guarantee is a ceiling for the gap. It holds for every M, so it has to cover the worst one. For a particular M the rule may be far quicker, and 12 and 58 are both below 411. A bound that holds in all cases is not a forecast for one case.

(e) With a = $$E_n$$ and b = $$E^*$$, and since the size of $$\sin u$$ is at most the size of u,

$$\begin{aligned} \lvert \sin E_n - \sin E^* \rvert &= 2\,\lvert \cos m \rvert \left\lvert \sin\frac{E_n - E^*}{2} \right\rvert \\[4pt] &\le \lvert \cos m \rvert\,\lvert E_n - E^* \rvert \end{aligned}$$

where $$m = \tfrac{E_n + E^*}{2}$$ is the midpoint. So one step multiplies the gap by at most $$e\,\lvert \cos m \rvert$$. Once the terms are near $$E^*$$, the midpoint m is near $$E^*$$ too, and the factor is close to $$e\,\lvert \cos E^* \rvert$$.

For M = 1: $$0.967 \cdot \lvert \cos 1.9114 \rvert = 0.967 \cdot 0.3341 = 0.323$$. For M = 2: $$0.967 \cdot \lvert \cos 2.5440 \rvert = 0.967 \cdot 0.8267 = 0.799$$. And $$0.323^{12} = 1.3 \cdot 10^{-6}$$, while $$0.799^{58} = 2.2 \cdot 10^{-6}$$. Both are near one millionth, which fits the two counts.

The factor is worst where the size of the cosine is 1, at $$E^* = 0$$ and at $$E^* = \pi$$. Those are the two ends of the long axis: the point nearest the Sun and the point farthest from it. There the factor is almost e itself, 0.967, and each step removes only 3% of the gap. For a comet near the Sun, which is when people want to know where it is, the rule is at its slowest. Lesson 9.16 builds a faster method.

**Check.** For (a): put $$E_4$$ into the equation. $$2 + 0.0934 \sin 2.081483 = 2 + 0.0934 \cdot 0.872409 = 2.081483$$. ✓ For (c): the true gaps for Mars are 0.0034, 0.00016 and 0.0000072 after one, two and three steps, each well under the bounds 0.0087, 0.00081 and 0.000076.

**Answer:** (a) 2.084928, 2.081325, 2.081490, 2.081483. (b), (c) The gap shrinks at least by the factor e per step, and seven steps guarantee $$10^{-8}$$ for Mars. (d) 411 steps, and no contradiction: the guarantee covers the worst M. (e) The factor is about $$e\,\lvert \cos E^* \rvert$$, which is 0.323 and 0.799. The rule is slowest at the nearest and the farthest point of the orbit.

</details>

**6.** A Bloom filter is a small table that answers "have I seen this item before?" for a web crawler, a database or a spell checker. It has m bits, all 0 at the start, and k hash functions. Each function sends an item to one of the m bits, every bit with the same chance, independently of the others. To insert an item, set its k bits to 1. To ask about an item, look at its k bits: if all are 1, the answer is "seen". An item that was never inserted can get this answer by bad luck. That is a false positive.

After n items have been inserted, a given bit is still 0 with the chance

$$z = \left(1 - \frac1m\right)^{kn}$$

because each of the kn settings misses it with the chance $$1 - \tfrac1m$$. A false positive needs k bits that are all 1, which has the chance $$(1 - z)^k$$ when the bits are treated as independent.

- (a) Take m = 10,000 bits, n = 1,000 items and k = 7. Write z as a power of $$c_m = \left(1 - \tfrac1m\right)^m$$, and use the limit of $$c_m$$ to estimate z without raising anything to the power 7,000.
- (b) "Where the formula comes from" showed that $$\left(1 + \tfrac1n\right)^n < e < \left(1 + \tfrac1n\right)^{n+1}$$. Derive from it that $$\tfrac1e\left(1 - \tfrac1m\right) < c_m < \tfrac1e$$. How far can the estimate of (a) be off?
- (c) Find the chance of a false positive.
- (d) The filter is scaled up: m and n both grow, with m = 10n, and k stays 7. Show that the chance of a false positive converges, and say what that means for a designer.
- (e) Memory is short, and only 5 bits per item are possible. Compare k = 7 with k = 3.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$kn = 7000 = 0.7\,m$$, so $$z = \left[\left(1 - \tfrac1m\right)^m\right]^{0.7} = c_m^{\,0.7}$$. The sequence $$c_m$$ goes to $$\tfrac1e$$, and 10,000 is far out. So $$z \approx e^{-0.7} = 0.4966$$. About half the bits are still 0.

(b) The upper wall with m − 1 in place of n is $$e < \left(\tfrac{m}{m - 1}\right)^m$$. Turn both sides upside down: $$c_m = \left(\tfrac{m - 1}{m}\right)^m < \tfrac1e$$. The lower wall with m − 1 is $$\left(\tfrac{m}{m - 1}\right)^{m-1} < e$$. Multiply by $$\tfrac{m}{m - 1}$$ to get $$\left(\tfrac{m}{m - 1}\right)^m < e \cdot \tfrac{m}{m - 1}$$, and turn upside down: $$c_m > \tfrac1e \cdot \tfrac{m - 1}{m}$$.

So $$c_m$$ is below $$\tfrac1e$$ by at most one part in m, here one part in ten thousand. Raising to the power 0.7 does not make that worse. The estimate 0.4966 is right to four places: z lies between 0.49655 and 0.49659.

(c) $$(1 - 0.4966)^7 = 0.5034^7 = 0.0082$$. About one unseen item in 120 is wrongly reported as seen.

(d) With m = 10n the exponent is $$kn = 0.7\,m$$ for every size, so $$z = c_m^{\,0.7}$$ as in (a). As m grows, $$c_m \to \tfrac1e$$. The power 0.7 and the polynomial $$(1 - z)^7$$ are functions that may be applied, so $$z \to e^{-0.7}$$ and the chance goes to $$\left(1 - e^{-0.7}\right)^7 = 0.0082$$.

For a designer: the quality of a large filter does not depend on its size. It depends on two numbers only, the bits per item $$\tfrac{m}{n}$$ and k. By (b) the limit is reached to four places at ten thousand bits already, so the formula with e can be used for every filter of practical size.

(e) With 5 bits per item, $$kn = \tfrac{k}{5}\,m$$, so $$z \approx e^{-k/5}$$.

For k = 7: $$z = e^{-1.4} = 0.2466$$ and the chance is $$0.7534^7 = 0.138$$. For k = 3: $$z = e^{-0.6} = 0.5488$$ and the chance is $$0.4512^3 = 0.092$$.

With little memory, fewer hash functions are better. Seven functions set so many bits that three quarters of the table are 1, and then almost anything looks "seen".

**Check.** A direct computation with logarithms gives $$z = 0.496568$$ for (a), inside the range of (b), and 0.008196 for (c). For (e), in both cases the chance is larger than in (c), as it must be with half the memory.

**Answer:** (a) $$z = c_m^{\,0.7} \approx e^{-0.7} = 0.4966$$. (b) The estimate is off by less than one part in ten thousand. (c) 0.0082. (d) It converges to $$\left(1 - e^{-0.7}\right)^7$$: only the bits per item and k matter. (e) 13.8% with k = 7 against 9.2% with k = 3.

</details>

**7.** Find the mistake in each argument, and give the right answer.

- (a) "Let $$a_0 = 2.1$$ and $$a_{n+1} = 3a_n - 4$$. Passing to the limit, L = 3L − 4, so L = 2. The sequence starts near 2 and converges to 2."
- (b) "Let $$x_0 = 0.99$$ and $$x_{n+1} = x_n^2$$. Passing to the limit, L = L², so L is 0 or 1. The start is next to 1, so the limit is 1."
- (c) "Let $$s_n = \tfrac{n}{n^2 + 1} + \tfrac{n}{n^2 + 2} + \dots + \tfrac{n}{n^2 + n}$$. Every term is below $$\tfrac1n$$ and goes to 0. A sum of things that go to 0 goes to 0. So $$s_n \to 0$$."
- (d) "Every term of $$\tfrac{n + 1}{n}$$ is greater than 1. So the limit is greater than 1."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Nobody showed that the sequence converges, and it does not. Subtract 2 = 3 · 2 − 4 from the rule: $$a_{n+1} - 2 = 3\,(a_n - 2)$$. The gap to 2 is tripled at every step: $$a_n - 2 = 0.1 \cdot 3^n$$. The terms are 2.1, 2.3, 2.9, 4.7, 10.1, 26.3 and so on, and they go to ∞. The fixed point 2 pushes everything away. Only the start 2 itself stays.

(b) Here the sequence does converge: it falls, because the square of a number between 0 and 1 is smaller than the number, and it is bounded below by 0. So the limit is one of the two candidates. But "the nearest candidate" is not an argument. The terms are $$0.99^2$$, $$0.99^4$$, $$0.99^8$$ and so on, that is $$x_n = 0.99^{2^n}$$, a subsequence of the powers of 0.99, which go to 0. After ten steps the term is $$0.99^{1024} = 0.00003$$. The limit is 0. A falling sequence that starts below 1 can never have the limit 1, since a falling sequence stays at or above its limit.

(c) The sum law is for a fixed number of sequences. Here the number of terms is n, and it grows. Squeeze the sum: each of the n terms lies between the last one and the first one, so

$$\begin{aligned} &n \cdot \frac{n}{n^2 + n} \le s_n \le n \cdot \frac{n}{n^2 + 1} \\[4pt] &\text{that is}\quad \frac{n}{n + 1} \le s_n \le \frac{n^2}{n^2 + 1} \end{aligned}$$

Both walls go to 1, so $$s_n \to 1$$.

(d) A limit keeps "at least" and may lose "greater than". $$\tfrac{n + 1}{n} = 1 + \tfrac1n \to 1$$, and 1 is not greater than 1. What is true: the limit is at least 1.

**Check.** For (c): $$s_{10} = 0.9486$$ and $$s_{100} = 0.9950$$, between the walls 0.9091 and 0.9901, and 0.9901 and 0.9999. For (b): $$0.99^{4} = 0.9606$$ and $$0.99^{16} = 0.8515$$, falling as claimed.

**Answer:** (a) The sequence goes to ∞, since the gap to 2 triples at every step. (b) The limit is 0. (c) The limit is 1. (d) The limit is 1, which is at least 1 and not greater than 1.

</details>

**8.** Papers measure the size of a list of numbers $$x_1, \dots, x_k$$, for instance the errors of a model on k test cases, with the p-norm

$$\lVert x \rVert_p = \left(\lvert x_1 \rvert^p + \lvert x_2 \rvert^p + \dots + \lvert x_k \rvert^p\right)^{1/p}$$

For p = 1 this is the sum of the sizes, and for p = 2 it is the length of lesson 6.12. Papers also write $$\lVert x \rVert_\infty$$ and mean the largest of the sizes. This problem shows where that name comes from.

- (a) For the list (3, 4), compute the p-norm for p = 1, 2, 4 and 10.
- (b) Prove that the p-norm of (3, 4) goes to 4 as p goes to ∞.
- (c) Prove the same for any list of k numbers whose largest size is M: the p-norm goes to M.
- (d) From which whole p on is the p-norm of (3, 4) within 1% of 4? Answer the same question for the list (4, 4), and say what makes the difference.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$3 + 4 = 7$$. $$\sqrt{9 + 16} = 5$$. $$\sqrt[4]{81 + 256} = \sqrt[4]{337} = 4.2846$$. $$\sqrt[10]{59{,}049 + 1{,}048{,}576} = \sqrt[10]{1{,}107{,}625} = 4.0220$$.

(b) The dominant term is $$4^p$$. The sum $$3^p + 4^p$$ is at least $$4^p$$ and at most $$2 \cdot 4^p$$. The p-th root rises, so

$$4 \le \left(3^p + 4^p\right)^{1/p} \le 4 \cdot \sqrt[p]{2}$$

The right wall goes to 4, because $$\sqrt[p]{2} \to 1$$ (Step 3). The squeeze gives 4.

(c) The same two walls. The sum of the k powers is at least $$M^p$$, since the largest size is among them, and at most $$k\,M^p$$, since none is larger. So $$M \le \lVert x \rVert_p \le M \cdot \sqrt[p]{k}$$, and $$\sqrt[p]{k} \to 1$$ for the fixed number k.

(d) Divide by 4: the norm of (3, 4) is $$4\left(1 + 0.75^p\right)^{1/p}$$. The bracket to the power $$\tfrac1p$$ is 1.0120 for p = 8 and 1.0081 for p = 9. So from p = 9 on the norm is within 1% of 4. It stays there, because $$0.75^p$$ and $$\tfrac1p$$ both shrink as p grows, and so does the power.

For (4, 4) the norm is $$4 \cdot \sqrt[p]{2}$$, exactly the right wall. $$\sqrt[p]{2} \le 1.01$$ means $$p \ge \tfrac{\ln 2}{\ln 1.01} = 69.7$$, so from p = 70 on.

The difference is the tie. In (3, 4) the smaller entry dies away like $$0.75^p$$ and soon counts for nothing. In (4, 4) both entries count for ever, and only the root can bring the factor 2 down. Lesson 8.4 met a tie in its paper section as well, between two scores, and there too the tie was the one case that behaved unlike all the others.

**Check.** For (a): the values 7, 5, 4.2846, 4.0220 fall towards 4 and stay above it, as the walls of (b) demand. The right wall for p = 10 is $$4 \cdot 2^{0.1} = 4.287$$, above 4.0220. ✓ For (d): $$2^{1/69} = 1.01010$$ and $$2^{1/70} = 1.00995$$.

**Answer:** (a) 7, 5, 4.2846 and 4.0220. (b), (c) Squeeze between M and $$M \cdot \sqrt[p]{k}$$. (d) From p = 9 for (3, 4) and from p = 70 for (4, 4): a tie slows the approach.

</details>

**9.** A program adds up $$1 + \tfrac12 + \tfrac13 + \tfrac14 + \dots$$ and stops as soon as the next term is smaller than a tolerance. With the tolerance $$10^{-6}$$ it prints 14.39. With $$10^{-9}$$ it prints 21.30. A colleague reads the two runs like this:

> "The first run was not accurate enough. The sum converges to about 21.3."

Write $$H_n$$ for the sum of the first n terms, as lesson 5.3 did.

- (a) What is wrong with the colleague's reading? Predict what the program prints for the tolerance $$10^{-12}$$ after you have done part (d).
- (b) Let $$c_n = H_n - \ln n$$. Show with the cage $$\tfrac{1}{n+1} < \ln\left(1 + \tfrac1n\right) < \tfrac1n$$ that $$c_n$$ falls.
- (c) Show that $$H_n > \ln(n + 1)$$ for every n, so that every $$c_n$$ is positive. Hint: $$\ln(n + 1)$$ is a telescoping sum of the numbers $$\ln\left(1 + \tfrac1k\right)$$.
- (d) Conclude that $$c_n$$ converges. The limit is called Euler's constant, γ = 0.5772…. Explain the 14.39 and the 21.30 with it.
- (e) How many terms does the program need before the sum passes 100? How long is that at a billion terms per second?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The program stops when the steps are small. Small steps do not show that a sequence converges (problem 4 (b)). The sums $$H_n$$ rise, and lesson 5.3 showed that they pass every bound. There is nothing that they converge to, and every tolerance gives a different "limit". The rule "stop when the change is small" turns any sequence with shrinking steps into a number, whether it has a limit or not.

(b) $$c_{n+1} - c_n = \left(H_{n+1} - H_n\right) - \left(\ln(n + 1) - \ln n\right) = \tfrac{1}{n + 1} - \ln\left(1 + \tfrac1n\right)$$. By the left half of the cage this is negative. So $$c_{n+1} < c_n$$.

(c) Since $$\ln\left(1 + \tfrac1k\right) = \ln(k + 1) - \ln k$$, the sum of these numbers for k from 1 to n telescopes to $$\ln(n + 1) - \ln 1 = \ln(n + 1)$$. By the right half of the cage each of them is below $$\tfrac1k$$. So

$$\ln(n + 1) = \sum_{k=1}^{n} \ln\left(1 + \frac1k\right) < \sum_{k=1}^{n} \frac1k = H_n$$

and $$c_n = H_n - \ln n > \ln(n + 1) - \ln n > 0$$.

(d) The sequence $$c_n$$ falls and has the floor 0. By the monotone convergence theorem it converges. Its first terms are $$c_1 = 1$$, $$c_{10} = 0.6264$$, $$c_{100} = 0.5822$$, $$c_{1000} = 0.5777$$, and the limit is γ = 0.5772…. So for large n

$$H_n \approx \ln n + 0.5772$$

This is the formula that lesson 5.3 stated without a reason. Stage 10 adds the picture behind it, the sum as an area under a curve. The program with the tolerance $$10^{-6}$$ stops when the next term would be below one millionth, after about a million terms: $$\ln 10^6 + 0.5772 = 13.816 + 0.577 = 14.39$$. With $$10^{-9}$$ it adds about a billion terms: $$20.723 + 0.577 = 21.30$$. Each factor of 1,000 in the tolerance adds $$\ln 1000 = 6.91$$ to the output. For $$10^{-12}$$ it will print $$27.631 + 0.577 = 28.21$$, if anyone waits for it.

(e) $$\ln n + 0.5772 = 100$$ gives $$n = e^{99.4228} \approx 1.5 \cdot 10^{43}$$ terms. At a billion terms per second that is $$1.5 \cdot 10^{34}$$ seconds, about $$5 \cdot 10^{26}$$ years. The sum does pass 100, and every other bound, but no machine will ever see it do so. A divergent sequence can look entirely settled to anyone who watches it for a finite time.

**Check.** For (b) and (c): the values in (d) fall and stay positive. For (d): two sequences are in play, and they must not be confused. $$H_n$$ diverges. $$H_n - \ln n$$ converges. The second statement is the exact form of "$$H_n$$ grows like ln n".

**Answer:** (a) The sums have no limit, and the stopping rule cannot tell. (b), (c) See above. (d) $$H_n \approx \ln n + 0.5772$$, which gives 14.39, 21.30 and, for $$10^{-12}$$, 28.21. (e) About $$1.5 \cdot 10^{43}$$ terms, some $$5 \cdot 10^{26}$$ years.

</details>

**10.** You need the number e to six places after the point, and you have the sequence $$a_n = \left(1 + \tfrac1n\right)^n$$.

| n | 100 | 200 | 1000 |
| --- | --- | --- | --- |
| $$a_n$$ | 2.704814 | 2.711517 | 2.716924 |
| $$e - a_n$$ | 0.013468 | 0.006765 | 0.001358 |

- (a) Read from the table how the error depends on n. How large must n be for an error below 0.0000005?
- (b) Suppose that $$a_n = e - \tfrac{c}{n}$$ plus a rest that is much smaller than $$\tfrac1n$$. Show that the sequence $$2a_{2n} - a_n$$ has no term $$\tfrac{c}{n}$$ in its error. Compute it for n = 100 and compare with $$a_{200}$$.
- (c) Someone takes the direct road and lets a computer work out $$a_n$$ for very large n. It prints 2.71828180 for $$n = 10^8$$, 2.71852350 for $$10^{12}$$, 3.03503521 for $$10^{15}$$ and 1.00000000 for $$10^{16}$$. The machine keeps 16 digits, and near 1 the numbers that it can hold are $$2.2204 \cdot 10^{-16}$$ apart. Explain the last two outputs, and say why the second is already worse than the first.
- (d) What do (a), (b) and (c) say about the plan "to get closer to a limit, go further out"?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From n = 100 to n = 200 the error halves: $$\tfrac{0.013468}{0.006765} = 1.99$$. From 100 to 1000 it falls by the factor 9.9. So the error is close to $$\tfrac{c}{n}$$, with $$c = 100 \cdot 0.013468 = 1.35$$ from the first column and 1.358 from the last. (The exact value is $$\tfrac{e}{2} = 1.359$$, which Stage 11 can show.) An error below 0.0000005 needs $$n > \tfrac{1.359}{0.0000005}$$, about 2.7 million.

(b) $$2a_{2n} - a_n = 2\left(e - \tfrac{c}{2n}\right) - \left(e - \tfrac{c}{n}\right) = 2e - \tfrac{c}{n} - e + \tfrac{c}{n} = e$$, up to the rests. The two terms with c cancel. For n = 100:

$$\begin{aligned} &2 \cdot 2.711517 - 2.704814 = 2.718220 \\[4pt] &\text{error } 0.000062 \end{aligned}$$

That is 109 times better than $$a_{200}$$, from the same two numbers. Lesson 8.2 used this move on a limit of a function in its problem 12. It works for any sequence whose error behaves like $$\tfrac{c}{n}$$, and it needs no knowledge of c.

(c) For $$n = 10^{16}$$ the base is $$1 + 10^{-16}$$. That is less than half a step away from 1, so the machine stores 1, and 1 to any power is 1. The machine has walked into the first wrong answer of Step 5.

For $$n = 10^{15}$$ the base should be $$1 + 10^{-15}$$. In steps of $$2.2204 \cdot 10^{-16}$$ that is a little more than 4.5 steps above 1, and the machine stores the nearest number it has, 5 steps above 1: $$1 + 1.1102 \cdot 10^{-15}$$. By Step 5, base minus 1 times exponent decides: $$1.1102 \cdot 10^{-15} \cdot 10^{15} = 1.1102$$, and the machine prints $$e^{1.1102} = 3.0350$$.

For $$n = 10^{12}$$ the stored base is off by up to $$1.1 \cdot 10^{-16}$$, half a step. Times the exponent $$10^{12}$$ that is an error of up to 0.00011 in the exponent of e, so the output can be anything between $$e^{0.99989}$$ and $$e^{1.00011}$$, that is 2.7180 to 2.7186. It printed 2.7185. For $$n = 10^8$$ the same count gives an error of about $$10^{-8}$$ in the exponent, as large as the error $$\tfrac{c}{n} = 1.4 \cdot 10^{-8}$$ of the sequence itself. This is about the best that the direct road can do on this machine: seven places.

(d) Going further out helps while the mathematics is the larger source of error, and hurts once the machine is. For this sequence the two meet near $$n = 10^8$$, and more than seven places are out of reach. A better plan changes the sequence: the move of (b), or the sum of problem 11, which gives nine places with twelve terms.

**Check.** For (b): $$e = 2.718282$$ and $$2.718282 - 2.718220 = 0.000062$$. ✓ For (c): $$\tfrac{10^{-15}}{2.2204 \cdot 10^{-16}} = 4.504$$ and $$5 \cdot 2.2204 \cdot 10^{-16} = 1.1102 \cdot 10^{-15}$$. ✓

**Answer:** (a) The error is about $$\tfrac{1.36}{n}$$, so n must be about 2.7 million. (b) $$2a_{200} - a_{100} = 2.718220$$, with the error 0.000062. (c) The machine cannot hold a base so close to 1: it stores 1 for $$10^{16}$$ and $$1 + 1.1102 \cdot 10^{-15}$$ for $$10^{15}$$. (d) Further out is better only up to a point. Beyond it, change the sequence.

</details>

### Stretch

**11.** A faster road to e. Let

$$s_n = 1 + \frac{1}{1!} + \frac{1}{2!} + \frac{1}{3!} + \dots + \frac{1}{n!}$$

Lesson 4.2 wrote the balance of an account as a sum of such layers.

- (a) Show that $$s_n$$ rises and stays below 3, so that it converges. Call its limit S.
- (b) Expand $$a_n = \left(1 + \tfrac1n\right)^n$$ with the binomial theorem and show that its term number k is $$\tfrac{1}{k!}\left(1 - \tfrac1n\right)\left(1 - \tfrac2n\right) \cdots \left(1 - \tfrac{k-1}{n}\right)$$. Conclude that $$a_n \le s_n$$ and so $$e \le S$$.
- (c) Fix a whole number m. For n ≥ m, drop all terms of the expansion after number m. Let n go to ∞ and conclude that $$s_m \le e$$. Why may the sum law be used here? Conclude that S = e.
- (d) Show that $$0 < e - s_n < \tfrac{1}{n \cdot n!}$$. How good is $$s_{10}$$?
- (e) Show that e is not a fraction. Hint: suppose $$e = \tfrac{p}{q}$$ and multiply the inequality of (d), for n = q, by q!.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each step adds a positive number, so $$s_n$$ rises. For k from 1 on, $$k! = 1 \cdot 2 \cdot 3 \cdots k \ge 2^{k-1}$$, since every factor after the first is at least 2. So

$$s_n \le 1 + 1 + \frac12 + \frac14 + \dots + \frac{1}{2^{n-1}} < 1 + 2 = 3$$

by the geometric series of lesson 5.4. Rising with a ceiling: $$s_n$$ converges.

(b) Term number k of the expansion is $$\binom{n}{k}\tfrac{1}{n^k}$$. Write the binomial coefficient out:

$$\begin{aligned} \binom{n}{k}\frac{1}{n^k} &= \frac{n\,(n-1)(n-2)\cdots(n-k+1)}{k!\; n^k} \\[4pt] &= \frac{1}{k!} \cdot \frac{n}{n} \cdot \frac{n-1}{n} \cdot \frac{n-2}{n} \cdots \frac{n-k+1}{n} \end{aligned}$$

and the fractions are 1, $$1 - \tfrac1n$$, $$1 - \tfrac2n$$ and so on. Each of them is at most 1, so the term is at most $$\tfrac{1}{k!}$$. Adding the terms for k from 0 to n gives $$a_n \le s_n$$. Limits keep "at most", so $$e \le S$$.

(c) All terms of the expansion are positive, so dropping some makes the sum smaller. For n ≥ m,

$$a_n \ge \sum_{k=0}^{m} \frac{1}{k!}\left(1 - \frac1n\right)\left(1 - \frac2n\right) \cdots \left(1 - \frac{k-1}{n}\right)$$

Now let n go to ∞ while m stays fixed. The right side is a sum of m + 1 sequences, and each is a product of at most m factors. Those numbers do not depend on n, so the sum law and the product law apply. Every bracket goes to 1, so the right side goes to $$s_m$$. The left side goes to e. Limits keep "at least": $$e \ge s_m$$.

This holds for every m, so e is a ceiling of the sequence $$s_m$$, and its limit S is at most e. With (b), S = e.

The care in (c) was needed. In (b) the number of terms grew with n, and no limit was taken term by term. In (c) the number of terms was frozen first. Problem 7 (c) shows what happens without that.

(d) For N greater than n, the terms after number n are

$$\begin{aligned} &s_N - s_n \\[4pt] &\ = \tfrac{1}{(n+1)!}\left[1 + \tfrac{1}{n+2} + \tfrac{1}{(n+2)(n+3)} + \dots\right] \\[4pt] &\ \le \tfrac{1}{(n+1)!}\left[1 + \tfrac{1}{n+2} + \tfrac{1}{(n+2)^2} + \dots\right] \end{aligned}$$

The bracket on the right is part of a geometric series with the sum $$\tfrac{1}{1 - \frac{1}{n+2}} = \tfrac{n+2}{n+1}$$. Let N go to ∞: $$e - s_n \le \tfrac{n + 2}{(n+1)\,(n+1)!}$$. This is below $$\tfrac{1}{n \cdot n!}$$, because $$(n+1)! = (n+1) \cdot n!$$ and $$n\,(n + 2) < (n + 1)^2$$. And $$e - s_n$$ is positive, because the sequence rises strictly to e.

For n = 10: $$10! = 3{,}628{,}800$$, so the error of $$s_{10} = 2.7182818011$$ is below $$\tfrac{1}{36{,}288{,}000} = 2.8 \cdot 10^{-8}$$. Ten terms give seven places. The sequence $$a_n$$ needed millions of terms for six.

(e) Suppose $$e = \tfrac{p}{q}$$ with whole numbers p and q. Since e lies between 2 and 3 it is not whole, so q is at least 2. Multiply $$0 < e - s_q < \tfrac{1}{q \cdot q!}$$ by q!:

$$0 < q!\,e - q!\,s_q < \frac1q < 1$$

The number $$q!\,e = q! \cdot \tfrac{p}{q}$$ is whole, because q divides q!. The number $$q!\,s_q$$ is whole too: it is the sum of the numbers $$\tfrac{q!}{k!}$$ for k up to q, and k! divides q! for each of them. So the middle of the inequality is a whole number, strictly between 0 and 1. There is no such number. So e is not a fraction.

**Check.** For (d): $$e - s_{10} = 2.7182818285 - 2.7182818011 = 2.7 \cdot 10^{-8}$$, just under the bound $$2.8 \cdot 10^{-8}$$. ✓ For (a): $$s_3 = 2.6667$$ and $$s_5 = 2.7167$$, rising and below 3.

**Answer:** (a) to (c) The sums rise, stay below 3, and their limit is e. (d) The error of $$s_n$$ is below $$\tfrac{1}{n \cdot n!}$$, which is $$2.8 \cdot 10^{-8}$$ for n = 10. (e) A fraction $$\tfrac{p}{q}$$ would put a whole number strictly between 0 and 1.

</details>

**12.** Averages. For a sequence $$a_n$$ let $$m_n = \tfrac{a_1 + a_2 + \dots + a_n}{n}$$ be the average of its first n terms.

- (a) Compute $$m_1$$ to $$m_6$$ for $$a_n = (-1)^n$$, and find the limit of $$m_n$$.
- (b) Prove: if $$a_n \to L$$, then $$m_n \to L$$. Hint: subtract L from every term to reduce to L = 0. Then split the sum at an index N beyond which all terms are small.
- (c) A sensor needs a warm-up. Its readings are 30, 25, 22, 21, and from the fifth reading on exactly 20. Find the average of the first 10 and of the first 100 readings. From which n on is the average within 0.01 of 20?
- (d) What do (a) and (c) say about reporting a running average?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The sums of the first n terms are −1, 0, −1, 0, −1, 0. So the averages are −1, 0, $$-\tfrac13$$, 0, $$-\tfrac15$$, 0. In general $$m_n$$ is 0 for an even n and $$-\tfrac1n$$ for an odd n, and $$m_n \to 0$$. The sequence itself has no limit, and its averages have one.

(b) Put $$d_n = a_n - L$$. Then $$d_n \to 0$$, and the average of the first n numbers $$d_k$$ is $$m_n - L$$. So it is enough to show: if $$d_n \to 0$$, the averages of $$d_n$$ go to 0.

Name a tolerance t. Since $$d_n \to 0$$, there is an index N beyond which every $$d_k$$ has a size below $$\tfrac{t}{2}$$. Let C be the sum of the sizes of $$d_1$$ to $$d_N$$, a fixed number. For n greater than N, split the sum and use the triangle inequality (lesson 5.10):

$$\left\lvert \frac{d_1 + \dots + d_n}{n} \right\rvert \le \frac{C}{n} + \frac{(n - N)}{n} \cdot \frac{t}{2} < \frac{C}{n} + \frac{t}{2}$$

The early terms are few and get divided by a growing n. The late terms are many, and each is small. If n is also greater than $$\tfrac{2C}{t}$$, the first part is below $$\tfrac{t}{2}$$ as well, and the average is within t of 0. So from the larger of N and $$\tfrac{2C}{t}$$ on, every average is within the tolerance.

(c) The first four readings are 10, 5, 2 and 1 above 20, together 18. All later ones are exactly 20. So the sum of the first n readings is 20n + 18, and

$$\begin{aligned} &m_n = 20 + \frac{18}{n} \\[4pt] &m_{10} = 21.8 \\[4pt] &m_{100} = 20.18 \end{aligned}$$

The average is within 0.01 of 20 when $$\tfrac{18}{n} < 0.01$$, from n = 1,801 on. The sensor itself was exact from the fifth reading on.

(d) Two warnings. By (a), a running average can settle although the thing that is averaged never does: the average hides a flip. Anyone who looks only at the average of the lower lake's swarms will see a calm 0.656 and miss the plague years. By (c), a running average remembers a bad start for a very long time, because the old readings are only diluted and never dropped. The cure in practice is the first remark of Step 1 turned into an instruction: the beginning does not change the limit, so throw the beginning away before you average.

**Check.** For (c): $$\tfrac{30 + 25 + 22 + 21 + 6 \cdot 20}{10} = \tfrac{218}{10} = 21.8$$. ✓ For (b), test the proof on (c): there $$d_n$$ is 0 beyond N = 4 and C = 18, and the proof's bound $$\tfrac{C}{n}$$ is the exact gap.

**Answer:** (a) −1, 0, $$-\tfrac13$$, 0, $$-\tfrac15$$, 0, with the limit 0. (b) See the proof. (c) 21.8 and 20.18, and within 0.01 only from n = 1,801 on. (d) An average can hide a flip, and it forgets a bad start slowly.

</details>

**13.** The lake at three other rates. The rule is $$x_{n+1} = r\,x_n\,(1 - x_n)$$, with a start between 0 and 1.

- (a) Let r be between 0 and 1. Show that the share goes to 0 for every start. What does the planner's formula $$L = 1 - \tfrac1r$$ give here?
- (b) Let r = 2. Show that $$x_{n+1} - \tfrac12 = -2\left(x_n - \tfrac12\right)^2$$. Find a formula for $$x_n$$ when $$x_0 = 0.2$$, and compare the speed with that of the upper lake.
- (c) Let r = 4. Write the start as $$x_0 = \sin^2\theta$$ and show that $$x_n = \sin^2\left(2^n\theta\right)$$.
- (d) Still r = 4. Follow the starts $$\sin^2\tfrac{\pi}{5}$$ and $$\sin^2\tfrac{\pi}{7}$$ for a few summers.
- (e) Still r = 4. Two lakes start at 0.2 and at 0.2000001. After about how many summers do their shares have nothing to do with each other? What does that mean for a forecast?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For a share between 0 and 1 the factor $$1 - x_n$$ is between 0 and 1, so $$0 < x_{n+1} < r\,x_n$$. By induction $$0 < x_n < r^n x_0$$, and $$r^n \to 0$$. The squeeze gives $$x_n \to 0$$: the midges die out, because even in an empty lake each one leaves less than one child. The planner's formula gives a negative level, for example −0.25 for r = 0.8. A negative share means nothing. The equation L = r L (1 − L) has a second solution, L = 0, which the planner lost by dividing by L. For these rates it is the one that counts.

(b) $$x_{n+1} - \tfrac12 = 2x_n - 2x_n^2 - \tfrac12 = -2\left(x_n^2 - x_n + \tfrac14\right) = -2\left(x_n - \tfrac12\right)^2$$.

Let $$d_n = \tfrac12 - x_n$$ be the gap. Then $$d_{n+1} = 2d_n^2$$, or $$2d_{n+1} = (2d_n)^2$$: the doubled gap is squared at every step. With $$2d_0 = 0.6$$ that gives $$2d_n = 0.6^{2^n}$$, so

$$x_n = \frac12 - \frac12 \cdot 0.6^{\,2^n}$$

The shares are 0.2, 0.32, 0.4352, 0.49160, 0.4998589 and 0.49999996. The gaps are 0.3, 0.18, 0.065, 0.0084, 0.00014 and 0.00000004. The number of correct digits doubles at every step, as it did for the arithmetic-geometric mean. On the upper lake the gap lost a fifth per summer, and five summers gained half a digit. At r = 2 the factor at the level, 2 − r, is 0, and that is why.

(c) If $$x_n = \sin^2\varphi$$, then $$1 - x_n = \cos^2\varphi$$, and

$$x_{n+1} = 4 \sin^2\varphi \cos^2\varphi = (2 \sin\varphi \cos\varphi)^2 = \sin^2(2\varphi)$$

by the double-angle formula of lesson 6.8. Each summer doubles the angle. Starting from θ, the angle after n summers is $$2^n\theta$$.

(d) From $$\tfrac{\pi}{5}$$ the angles are $$\tfrac{\pi}{5}, \tfrac{2\pi}{5}, \tfrac{4\pi}{5}, \tfrac{8\pi}{5}$$ and so on. Now $$\sin^2\tfrac{4\pi}{5} = \sin^2\tfrac{\pi}{5}$$, because the two angles add up to π. So the shares are 0.3455, 0.9045, 0.3455, 0.9045 and so on: a flip between two values for ever.

From $$\tfrac{\pi}{7}$$ the angles are $$\tfrac{\pi}{7}, \tfrac{2\pi}{7}, \tfrac{4\pi}{7}, \tfrac{8\pi}{7}$$, and $$\sin^2\tfrac{8\pi}{7} = \sin^2\tfrac{\pi}{7}$$, because the angles differ by π. The shares are 0.1883, 0.6113, 0.9505, 0.1883 and so on: a round of three summers. In the same way the start $$\sin^2\tfrac{\pi}{2^k - 1}$$ comes back to itself after k summers, and for k from 3 on not sooner. (For k = 2 it is $$\tfrac34$$, the fixed point.) Together with the flip there are rounds of every length from 2 on.

(e) Let the two starting angles differ by δ. Then the angles after n summers differ by $$2^n\delta$$: the difference doubles every summer. How large is δ? The formulas of lesson 6.8 give $$\sin^2(\theta + \delta) - \sin^2\theta = \sin(2\theta + \delta)\,\sin\delta$$, and for a tiny δ that is about $$\delta \cdot \sin 2\theta$$. At the share 0.2 we have $$\sin 2\theta = 2\,\sqrt{0.2}\,\sqrt{0.8} = 0.8$$. So a difference of 0.0000001 in the share is $$\delta = 1.25 \cdot 10^{-7}$$ in the angle. The angles differ by a whole radian when $$2^n \cdot 1.25 \cdot 10^{-7} = 1$$, so $$2^n = 8 \cdot 10^6$$ and n = 23. After about 20 summers the two lakes differ visibly, and after 23 they have nothing in common.

{% include figure.html name="seq-chaos" caption="Two lakes with the rate 4 whose starts differ in the seventh place. For some fifteen summers no eye can tell them apart." %}

For a forecast: every further summer needs one more binary digit of the starting share. To forecast 23 summers you would have to count the first swarm to seven places, and for 50 summers to fifteen. No lake can be counted like that. The rule is exact, there is no chance in it anywhere, and still the far future cannot be computed from a measured start. This behaviour is called chaos. The rule became famous through an article by the biologist Robert May in 1976, whose point was that such a simple rule already shows it.

**Check.** For (b): the formula for n = 3 gives $$\tfrac12 - \tfrac12 \cdot 0.6^8 = 0.5 - 0.0083981 = 0.4916019$$, and the rule gives $$2 \cdot 0.4352 \cdot 0.5648 = 0.4916019$$. ✓ For (d): $$4 \cdot 0.3455 \cdot 0.6545 = 0.9045$$. ✓ For (c): the fixed points must fit, and they do: $$\theta = \tfrac{\pi}{3}$$ gives the share $$\tfrac34 = 1 - \tfrac14$$, and doubling $$\tfrac{\pi}{3}$$ gives $$\tfrac{2\pi}{3}$$ with the same squared sine.

**Answer:** (a) The share goes to 0, and the formula gives a meaningless negative level. (b) $$x_n = \tfrac12 - \tfrac12 \cdot 0.6^{2^n}$$: the correct digits double at every step. (c) Each summer doubles the angle. (d) A flip between 0.3455 and 0.9045, and a round of three: 0.1883, 0.6113, 0.9505. (e) After about 23 summers. Each summer of forecast costs one more binary digit of the start.

</details>

## In a paper

J. L. Kelly, jr., "A New Interpretation of Information Rate", The Bell System Technical Journal, volume 35, July 1956, pages 917 to 926.

Kelly worked at Bell Laboratories, where Claude Shannon had worked out how much information a noisy line can carry. (Lesson 6.4 read a paper of Shannon's.) Kelly asks what that amount is worth to somebody who does not encode anything: a gambler with a private wire, who hears the results of games before the bookmaker does and can still bet at even money. On a perfect wire the gambler stakes everything each time, and

> In this case his capital would grow exponentially and after N bets he would have $$2^N$$ times his original bankroll.

Then comes the definition on which the whole paper rests.

> We will make use of a quantity G called the exponential rate of growth of the gambler's capital, where $$G = \lim_{N \to \infty} \tfrac{1}{N} \log \tfrac{V_N}{V_0}$$ where $$V_N$$ is the gambler's capital after N bets, $$V_0$$ is his starting capital, and the logarithm is to the base two. In the above example G = 1.

G is the limit of a sequence. Its N-th term is the logarithm of the capital's growth so far, divided by the number of bets: the average number of doublings per bet. On the perfect wire $$\tfrac{V_N}{V_0} = 2^N$$, every term is $$\tfrac{1}{N} \cdot N = 1$$, and the limit of a constant sequence is that constant.

Now the wire makes mistakes. Each result arrives right with the chance q and wrong with the chance p = 1 − q.

> Now the gambler could still bet his entire capital each time, and, in fact, this would maximize the expected value of his capital, $$\langle V_N \rangle$$, which in this case would be given by $$\langle V_N \rangle = (2q)^N V_0$$. This would be little comfort, however, since when N was large he would probably be broke and, in fact, would be broke with probability one if he continued indefinitely. Let us, instead, assume that he bets a fraction, ℓ, of his capital each time.

A win multiplies the capital by 1 + ℓ and a loss by 1 − ℓ. With W wins and L losses among the N bets, the paper writes

$$V_N = (1 + \ell)^W (1 - \ell)^L\, V_0$$

and from this

$$\begin{aligned} G &= \lim_{N \to \infty} \left[\frac{W}{N} \log(1 + \ell) + \frac{L}{N} \log(1 - \ell)\right] \\[4pt] &= q \log(1 + \ell) + p \log(1 - \ell) \end{aligned}$$

to which it adds the words "with probability one".

**Do it by hand.** Take a wire that is right 6 times in 10: q = 0.6 and p = 0.4.

*Staking everything.* After N bets the gambler has $$2^N$$ times the start if all N results arrived right, which has the chance $$0.6^N$$, and nothing otherwise. The expected value is the average over a great many such gamblers: $$0.6^N \cdot 2^N = 1.2^N$$ times the start, the paper's $$(2q)^N$$.

| bets | expected capital | chance of any money |
| --- | --- | --- |
| 10 | 6.19 | 0.0060 |
| 50 | 9,100 | 8.1 in a million million |
| 100 | 83 million | 6.5 in $$10^{23}$$ |

The middle column is $$1.2^N$$ times the start, and the last one is $$0.6^N$$.

Two sequences describe the same gambler. One goes to ∞ and the other to 0. The average is carried by a vanishing handful of players with astronomical sums, and everybody else has nothing. Which of the two sequences you look at decides what you believe about the plan, and the paper's first achievement is to say that the expected value is the wrong one to look at.

*Staking a fraction.* Take the logarithm to base 2 of the formula for $$V_N$$ and divide by N. That gives the bracket in the paper's limit. If the share of wins $$\tfrac{W}{N}$$ goes to q, the share of losses goes to p, and the laws for sums and for constant multiples give the paper's G. For q = 0.6:

$$\begin{aligned} G(0.2) &= 0.6 \cdot \log_2 1.2 + 0.4 \cdot \log_2 0.8 \\[4pt] &= 0.6 \cdot 0.26303 - 0.4 \cdot 0.32193 = 0.02905 \end{aligned}$$

$$\begin{aligned} G(0.4) &= 0.6 \cdot \log_2 1.4 + 0.4 \cdot \log_2 0.6 \\[4pt] &= 0.6 \cdot 0.48543 - 0.4 \cdot 0.73697 = -0.00353 \end{aligned}$$

With a fifth of the capital on every bet, the capital grows by 0.029 doublings per bet in the long run: it doubles about every 34 bets. With two fifths on every bet, G is negative, and the capital halves about every 283 bets. Every single one of those bets is a good bet. On average it multiplies the capital by $$0.6 \cdot 1.4 + 0.4 \cdot 0.6 = 1.08$$. And the gambler who makes it again and again is ruined.

{% include figure.html name="seq-kelly" caption="Kelly's growth rate for a wire that is right 6 times in 10. Staking more helps up to a fifth of the capital. Beyond that it hurts, and from 39% on the capital shrinks in the long run although every bet is favourable." %}

The paper then finds the best fraction with a general statement about logarithms that needs Stage 9, and gets

> Thus we put $$(1 + \ell) = 2q$$, $$(1 - \ell) = 2p$$ and $$G_{\max} = 1 + p \log p + q \log q = R$$ which is the rate of transmission as defined by Shannon.

For q = 0.6 this says ℓ = 0.2, and

$$\begin{aligned} G_{\max} &= 1 + 0.4 \cdot \log_2 0.4 + 0.6 \cdot \log_2 0.6 \\[4pt] &= 1 - 0.52877 - 0.44218 = 0.02905 \end{aligned}$$

which is the value computed above from the other formula. Neighbours confirm that 0.2 is at least better than they are: $$G(0.1) = 0.02170$$ and $$G(0.3) = 0.02128$$.

**Read the claims closely.**

*"With probability one" is not "always".* The step from $$\tfrac{W}{N}$$ to q is a limit of a sequence that depends on chance. There are runs of results for which it fails, for instance a run in which the wire is wrong every time. They can happen. Taken together they have the probability 0. Stage 14 proves this, as the law of large numbers. With that granted, G is one number, the same for every gambler: the limit has erased the luck.

*A limit over N says nothing about any particular N.* After 100 bets with ℓ = 0.2 and exactly 60 wins, the capital is $$1.2^{60} \cdot 0.8^{40} = 7.49$$ times the start, as G predicts: $$2^{0.02905 \cdot 100} = 7.49$$. With 55 wins it is $$1.2^{55} \cdot 0.8^{45} = 0.986$$ times the start. The gambler needs 56 wins out of 100 to be ahead at all, and Stage 14 can count that about 18 gamblers in 100 do not get them. Kelly says so himself, a few lines on: "if the game were to be stopped after N bets the answer to this question would depend on the relative values (to the gambler) of being broke or possessing a fortune."

*What G says about the capital itself.* Use the sentence of Step 1. If G is positive, then from some N on every term $$\tfrac1N \log_2 \tfrac{V_N}{V_0}$$ is above $$\tfrac{G}{2}$$, so $$V_N$$ is above $$V_0 \cdot 2^{GN/2}$$, which goes to ∞. If G is negative, the same argument puts $$V_N$$ below something that goes to 0. That much is proved. "The capital is about $$V_0 \cdot 2^{GN}$$" is not: a capital of $$V_0 \cdot 2^{GN + \sqrt{N}}$$ has the same G and is larger by a factor that passes every bound. G fixes the rate in the exponent and nothing finer. Lesson 8.6 gives the two kinds of "about" their own symbols.

*"Eventually get ahead and stay ahead."* The paper closes the argument by comparing two gamblers who never stop:

> the one which uses the value ℓ found above will, with probability one, eventually get ahead and stay ahead of one using any other ℓ.

This is "from some index on, every term" for the ratio of two capitals. Between the stakes 0.2 and 0.1 the growth rates differ by 0.02905 − 0.02170 = 0.00735, so the ratio of the two capitals goes to ∞. But "eventually" comes without a number. At 0.00735 doublings per bet the better gambler pulls ahead by one doubling in 136 bets on average, and for a long time luck moves the capitals by far more than that. The limit is true, and it may arrive later than the gambler's patience.

<details class="check" markdown="1">
<summary>Work it: a weaker wire</summary>

The wire is right only 55 times in 100.

(a) Find the best fraction by the paper's rule, its G, and the number of bets in which the capital doubles. (b) Check G against the paper's formula with the two logarithms. (c) A gambler stakes twice the best fraction. What happens in the long run? What does one bet do to this capital on average? (d) Staking everything: what is the chance of still having money after 10 bets?

Use $$\log_2 1.1 = 0.137504$$, $$\log_2 0.9 = -0.152003$$, $$\log_2 1.2 = 0.263034$$, $$\log_2 0.8 = -0.321928$$, $$\log_2 0.55 = -0.862496$$ and $$\log_2 0.45 = -1.152003$$.

**Solution.** (a) $$1 + \ell = 2q = 1.1$$, so ℓ = 0.1: stake a tenth.

$$\begin{aligned} G &= 0.55 \cdot 0.137504 - 0.45 \cdot 0.152003 \\[4pt] &= 0.07563 - 0.06840 = 0.00723 \end{aligned}$$

The capital doubles in $$\tfrac{1}{0.00723} = 138$$ bets. The wire of the main text needed 34. A wire that is right 55% of the time and not 60% has half the edge and a quarter of the growth.

(b) $$1 + 0.45 \cdot (-1.152003) + 0.55 \cdot (-0.862496) = 1 - 0.51840 - 0.47437 = 0.00723$$. The two formulas agree.

(c) With ℓ = 0.2:

$$\begin{aligned} G &= 0.55 \cdot 0.263034 - 0.45 \cdot 0.321928 \\[4pt] &= 0.14467 - 0.14487 = -0.00020 \end{aligned}$$

Negative, by a hair. The capital shrinks in the long run, very slowly: it halves in about 5,000 bets. One bet multiplies the capital on average by $$0.55 \cdot 1.2 + 0.45 \cdot 0.8 = 1.02$$. The average over all gamblers grows by 2% per bet while almost every single gambler slowly loses. Staking twice the best fraction throws the whole edge away.

(d) $$0.55^{10} = 0.0025$$. One gambler in 400 is still in the game.

</details>

## In code

Optional. Nothing later depends on it.

The program lets 1,001 gamblers make 1,000 bets each on the wire of the paper section, for five different stakes. It keeps the logarithm of the capital, so that the numbers stay in range. For each stake it prints Kelly's G, the capital that G predicts, the capital of the gambler in the middle of the field, and the share of gamblers who are ahead of their start. At the end, 100,000 gamblers stake everything ten times.

```python
"""A gambler whose wire is right 6 times in 10, at even money."""
import math
import random

Q = 0.6  # the chance that the wire is right


def growth(stake):
    """Kelly's G for this stake, in bits per bet."""
    return Q * math.log2(1 + stake) + (1 - Q) * math.log2(1 - stake)


def play(stake, bets, rng):
    """log2 of (capital / starting capital) after this many bets."""
    up, down = math.log2(1 + stake), math.log2(1 - stake)
    total = 0.0
    for _ in range(bets):
        total += up if rng.random() < Q else down
    return total


def all_in(bets, players, rng):
    """Players who stake everything: how many survive, and the average."""
    alive = 0
    for _ in range(players):
        if all(rng.random() < Q for _ in range(bets)):
            alive += 1
    return alive, alive * 2 ** bets / players


def main():
    rng = random.Random(1956)
    bets, players = 1000, 1001
    print(f"{players} players, {bets} bets each")
    print("stake      G    2^(G N)     median   ahead")
    for stake in (0.1, 0.2, 0.3, 0.4, 0.5):
        logs = sorted(play(stake, bets, rng) for _ in range(players))
        median = 2 ** logs[players // 2]
        ahead = sum(1 for v in logs if v > 0) / players
        g = growth(stake)
        print(f"{stake:5.1f} {g:8.5f} {2 ** (g * bets):10.3g}"
              f" {median:10.3g} {ahead:7.1%}")
    alive, average = all_in(10, 100_000, rng)
    print()
    print("stake everything, 10 bets, 100,000 players")
    print(f"  still in the game: {alive}   theory: {100_000 * Q ** 10:.0f}")
    print(f"  average capital:   {average:.2f}  theory: {(2 * Q) ** 10:.2f}")


if __name__ == "__main__":
    main()
```

```text
1001 players, 1000 bets each
stake      G    2^(G N)     median   ahead
  0.1  0.02170   3.41e+06   3.41e+06  100.0%
  0.2  0.02905   5.56e+08   5.56e+08   99.7%
  0.3  0.02128   2.54e+06   2.54e+06   93.7%
  0.4 -0.00353     0.0866     0.0371   42.1%
  0.5 -0.04902   1.75e-15   5.83e-16    2.9%

stake everything, 10 bets, 100,000 players
  still in the game: 607   theory: 605
  average capital:   6.22  theory: 6.19
```

Read the table against the paper section. For the stakes 0.1 to 0.3 the gambler in the middle has exactly what G predicts, and a fifth is the best. At 0.4 the middle gambler has lost 96% of the start. And yet 42% of the gamblers at 0.4 are still ahead after a thousand bets. G is −0.0035 doublings per bet, which makes three and a half halvings in a thousand bets, and luck moves a capital by many more doublings than that, up or down. The limit has not arrived at N = 1,000. At the stake 0.5 it has: 3% are ahead.

The last three lines are the first table of the paper section, in the flesh. Of 100,000 gamblers who staked everything, 607 are left after ten bets. Each of them has 1,024 times the start, and that is what makes the average capital 6.22.

**Your turn.** Watch the limit itself. For one gambler with the stake 0.2, print the terms $$\tfrac1N \log_2 \tfrac{V_N}{V_0}$$ of Kelly's sequence at N = 10, 100, 1,000, 10,000 and 100,000. Do it for three gamblers, with the seeds 11, 12 and 13, and print G below them.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def rate_so_far(seed, stake, marks):
    """One player: the average growth per bet, read off at each mark."""
    rng = random.Random(seed)
    up, down = math.log2(1 + stake), math.log2(1 - stake)
    total, done, out = 0.0, 0, []
    for mark in marks:
        while done < mark:
            total += up if rng.random() < Q else down
            done += 1
        out.append(total / mark)
    return out


marks = (10, 100, 1000, 10_000, 100_000)
print("bets:   " + "".join(f"{m:>9,}" for m in marks))
for seed in (11, 12, 13):
    row = rate_so_far(seed, 0.2, marks)
    print(f"seed {seed} " + "".join(f"{v:9.4f}" for v in row))
print(f"G        {growth(0.2):.4f}")
```

```text
bets:          10      100    1,000   10,000  100,000
seed 11    0.0875   0.0466   0.0214   0.0334   0.0303
seed 12   -0.0294   0.0524   0.0220   0.0261   0.0289
seed 13    0.0290   0.0232   0.0425   0.0321   0.0302
G        0.0290
```

After ten bets the three gamblers are at 0.09, −0.03 and 0.03 doublings per bet, and nothing can be told. After 100,000 bets all three are within 0.0013 of G. The figure shows the same three runs at every N in between.

{% include figure.html name="seq-rate" caption="Kelly's sequence for the three gamblers of the solution. The scale along the bottom multiplies by 10 at each mark. Every line is a sequence that converges to G, each in its own way." %}

Each run is a different sequence, and "with probability one" says that all of them, except a set of runs with the probability 0, have the same limit.

</details>
