---
title: "Paper Lab 13: Multivariable Calculus. Cauchy 1847, Support Vectors 1995 and Jaynes 1957"
description: "Three papers about going down a landscape, about limits, and about the price of a limit. In 1847 Augustin Cauchy turned a system of equations into a landscape and walked downhill, in three pages. In 1995 Corinna Cortes and Vladimir Vapnik looked for the widest street between two crowds and let a few points carry it. In 1957 Edwin Jaynes asked what to believe when you know nothing but an average. You repeat all three by hand, on numbers small enough for paper, and find a rule that stops halfway, a word that turns a problem upside down, a count that is hundreds of times too large, and a sign that does not fit its own next line."
kind: practice
level: Advanced
time: 12 h
math: true
prereqs:
  - /math/multivariable-calculus/mixed-practice/
next:
  - /math/probability-and-statistics/outcomes-events-and-the-rules-of-probability/
---

Three papers, and in each of them somebody looks for the best place in a landscape.

Cauchy has equations that nobody can untangle. He turns them into a landscape whose lowest places are the solutions, and then he simply goes downhill. Cortes and Vapnik have two crowds of points and look for the widest street between them. Their best place is held by limits, and each limit has a price. Jaynes knows one single number about a thing, its average, and asks what one may honestly believe about all the rest. His best place has a limit too, and its price turns out to be the temperature.

Behind the three questions stand three ideas of this stage: the gradient and the walk against it ([lesson 13.3](/math/multivariable-calculus/gradient-and-directional-derivatives/) and [lesson 13.9](/math/multivariable-calculus/convexity-and-gradient-descent/)), the price of a limit ([lesson 13.8](/math/multivariable-calculus/constraints-and-lagrange-multipliers/)), and the bell and its relatives ([lesson 13.13](/math/multivariable-calculus/the-gaussian-integral/)).

There is also a thread that runs through all three. *A search for the best place has a second side.* From the front you try places, and each one tells you: the best is at least as good as this. From behind you try prices, and each list of prices tells you: better than that it can't be. When the two sides meet, you know that you have arrived, and you know it without having looked anywhere else. Cauchy did not have the second side. You will feel in Part 3 how much he misses it.

The three papers do not need each other. Cauchy is Parts 1 to 4, the street is Parts 5 to 9, the average is Parts 10 to 12. Take one or two sittings for each. You need a pocket calculator with e to a power and the natural logarithm.

## The papers

- Augustin Cauchy, "Méthode générale pour la résolution des systèmes d'équations simultanées", Comptes rendus hebdomadaires des séances de l'Académie des sciences, volume 25, session of 18 October 1847, pages 536 to 538. In English: "General method for the solution of systems of simultaneous equations".
- Corinna Cortes and Vladimir Vapnik, "Support-Vector Networks", Machine Learning, volume 20, 1995, pages 273 to 297.
- E. T. Jaynes, "Information Theory and Statistical Mechanics", Physical Review, volume 106, number 4, 15 May 1957, pages 620 to 630. In Part 11 there is one more example, a die, from the lectures that Jaynes gave at Brandeis University in 1962.

Cauchy wrote in French. A sentence of his in quotation marks or in a quoted block is translated for this page from the print of 1847. Sentences from the two other papers are quoted word for word. The figures are drawn for this page.

Three dictionaries, one for each paper. Cauchy:

- **u** is a function that never becomes negative, and the search is for a place where it is zero. The same letter, printed upright, is also its value at the place where one stands.
- **X, Y, Z** are the partial derivatives of u at that place. (Not places.)
- **θ** is a positive number, the length factor of the step. (Not an angle.) **Θ** is the value of u after the step.
- $$\mathbf{D_\theta\Theta}$$ is the derivative of Θ with respect to θ.
- From his equation (7) on, u, v, w are the left sides of several equations. On this page they are called v and w, and u remains the landscape.

Cortes and Vapnik:

- $$\mathbf{x}_i$$ is a pattern, a list of numbers, and $$y_i$$ is its label, 1 or −1. (So y is no coordinate.) **ℓ** is the number of patterns.
- **w** and **b** describe the street, **ρ** is its width. (Not a density.)
- $$\alpha_i$$ is the price of the limit that the pattern number i sets. **Λ** is the list of all prices.
- **W(Λ)** is the height of a second landscape. (It has nothing to do with **w**.)
- $$\xi_i$$, read "xi", says how far a pattern has trespassed. **C** is the price of trespassing. **K** is a dot product in disguise.

Jaynes:

- $$p_i$$ is the share of belief that goes to the possibility number i. All shares together make 1. It is what Stage 14 will call a probability.
- $$\langle f\rangle$$ is the average of f with these shares.
- **H** is the entropy of the shares. A large H means: I know little.
- **λ** and **μ** are multipliers, so prices. **Z** is the sum that makes the shares add up to 1.

## The question

*How do you solve equations that can't be solved?* Two curved lines are enough, and the elimination that you learned in Stage 1 runs into an equation of high degree, or into nothing at all. Cauchy wants the orbit of a star from the times and angles that somebody has read off a telescope. Six unknowns, and more equations than that.

*Where do you draw the line between two kinds of things?* A machine at the post office sees a digit. Is it a 1 or a 7? With a thousand examples there are countless lines that separate all the ones from all the sevens. They agree about the examples, and they disagree about the next letter. Which line deserves your trust?

*What do you believe when you know almost nothing?* Somebody tells you the average of a quantity, and no more. Countless distributions have this average. If you pick one of them, you claim things that nobody has told you. Is there one that claims nothing extra?

## Part 1: An equation becomes a landscape

This is how Cauchy begins:

> Given a system of simultaneous equations that is to be solved, one usually begins by reducing them to a single one by successive eliminations, and then solves the resulting equation completely, if that is possible. But it is important to observe, first, that in a great number of cases the elimination cannot be carried out in any way; second, that the resulting equation is in general very complicated, even when the given equations are fairly simple.

So he goes another way. Take a function u of the unknowns that is never negative. To find where it is zero, "it will suffice to make the function u decrease indefinitely, until it vanishes". He stands at some place, with the value u and with the partial derivatives X, Y, Z, and makes small changes α, β, γ. Then, to first order,

$$\begin{aligned} & f(x+\alpha,\ y+\beta,\ \dots) \\[4pt] &\quad = u + \alpha X + \beta Y + \gamma Z + \dots \end{aligned}\tag{2}$$

and with α = −θX, β = −θY, γ = −θZ this becomes

$$\begin{aligned} & f(x-\theta X,\ y-\theta Y,\ \dots) \\[4pt] &\quad = u - \theta\,(X^2 + Y^2 + Z^2 + \dots) \end{aligned}\tag{3}$$

That is the gradient method, and this is where it comes from. The bridge to his equations comes at the end. For several equations v = 0, w = 0, … put

$$u = v^2 + w^2 + \dots \tag{8}$$

A sum of squares is zero only when every square is.

**1.** Two equations with a harmless face:

$$\begin{aligned} & x^2 + y = 3 \\[4pt] & x + y^2 = 5 \end{aligned}$$

- (a) Eliminate x. Which equation do you get for y? Find one solution by trying whole numbers.
- (b) Put v = x² + y − 3 and w = x + y² − 5, and u = v² + w². Find X and Y in letters. Then stand at (1, 1) and find v, w, u, X and Y.
- (c) What does (3) promise for θ = 0.01? And what is u really at the new place?
- (d) The same for θ = 0.1. By what can you see, *before* you calculate the truth, that this promise can't be kept?
- (e) Why does he go against (X, Y) and in no other direction?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) x = 5 − y² goes into the first equation: (5 − y²)² + y − 3 = 0, and multiplied out

$$y^4 - 10y^2 + y + 22 = 0$$

An equation of the fourth degree, out of two that a child can read. y = 2 gives 16 − 40 + 2 + 22 = 0. So y = 2, x = 5 − 4 = 1. (There are three more solutions. We shall come back to them.)

(b) By the chain rule, v² gives 2v times the derivative of v, and w² the same:

$$\begin{aligned} X &= 4xv + 2w \\[4pt] Y &= 2v + 4yw \end{aligned}$$

At (1, 1): v = −1, w = −3, u = 1 + 9 = 10, X = −4 − 6 = −10, Y = −2 − 12 = −14.

(c) X² + Y² = 100 + 196 = 296. The promise is 10 − 2.96 = 7.04. The new place is (1.10, 1.14), with v = 1.21 + 1.14 − 3 = −0.65 and w = 1.1 + 1.2996 − 5 = −2.6004. So u = 0.4225 + 6.7621 = 7.18. Not far from the promise.

(d) The promise is 10 − 29.6 = −19.6. *A sum of squares can't be negative.* So the promise is broken before anybody has checked it. The truth at (2, 2.4) is v = 3.4 and w = 2.76, so u = 11.56 + 7.62 = 19.2. The step has gone right through the valley and up the other side.

(e) Among all steps of the same length, this one makes αX + βY + γZ the most negative (lesson 13.3). Then the sum is −θ times a sum of squares, and *that has a sign*. For another direction you would first have to look at the sign.

{% include figure.html name="lab13-landscape" caption="The landscape u = (x² + y − 3)² + (x + y² − 5)² from above, with its four lowest places, all at height 0. The walk starts at (1, 1) and follows Cauchy's third rule, which Part 2 explains." %}

**Check.** The solution (1, 2) gives v = 1 + 2 − 3 = 0 and w = 1 + 4 − 5 = 0, so u = 0 ✓.

**Answer:** (a) y⁴ − 10y² + y + 22 = 0; y = 2, x = 1. (b) X = 4xv + 2w, Y = 2v + 4yw; −1, −3, 10, −10, −14. (c) 7.04 promised, 7.18 true. (d) −19.6 is impossible for a sum of squares; the truth is 19.2. (e) It is the steepest way down, and the change to first order has a sure sign.

</details>

There is a choice hidden in equation (8), and Cauchy does not mention it. Two people can have the same equations and get two different landscapes.

**2.** Somebody writes the second equation in another unit, so that every number in it is ten times as large: 10x + 10y² = 50.

- (a) Do the solutions change? Does the landscape?
- (b) Find X and Y at (1, 1) in the new landscape. Compare the direction of the first step with the old one.
- (c) "The method listens to the loudest equation." Explain.
- (d) In Cauchy's problem some equations are about angles and others about times. How would you make them comparable?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The solutions stay: 10w is zero exactly where w is. But now u = v² + 100w². The lowest places are the same, and all the slopes between them are different.

(b) X = 4xv + 200w = −4 − 600 = −604 and Y = 2v + 400yw = −2 − 1,200 = −1,202. The step goes along (604, 1,202), that is 1 to 1.99. Before, it was (10, 14), 1 to 1.4.

(c) The gradient of w alone at (1, 1) is (1, 2y) = (1, 2). The new direction is nearly exactly this one. The first equation, with its small numbers, has almost no voice any more. The walk will first repair the second equation, and only then, in small steps along a narrow valley, the first.

(d) Divide each equation by the error that you have to expect in it. An angle that is known to a hundredth of a degree and is wrong by three hundredths then counts 3, and a time that is known to ten seconds and is wrong by thirty also counts 3. Now all squares are pure numbers, and they speak equally loudly. These are the weights 1/σ² of lesson 13.8, and the round valley of lesson 13.9.

**Check.** 1,202/604 = 1.990 and 14/10 = 1.4 ✓.

**Answer:** (a) The solutions no, the landscape yes. (b) (604, 1,202) against (10, 14). (c) An equation with large numbers makes the gradient almost alone. (d) Divide each equation by its expected error.

</details>

## Part 2: How far?

The direction is clear. For the length of the step the paper has two rules, and a third for the end. Θ is the value of u after a step with the factor θ.

> The value Θ … will become smaller than u if θ is sufficiently small. If θ now grows, and if, as we have supposed, the function f(x, y, z, …) is continuous, the value Θ of u will decrease until it vanishes, or at least until it coincides with a minimum value, determined by the equation with a single unknown

$$D_\theta\,\Theta = 0 \tag{5}$$

> It will therefore suffice either to solve this last equation, or at least to give θ a sufficiently small value …

*Solve a problem with one unknown in every step.* A landscape with six letters has become a curve with one, again and again. Try it where the curve is a parabola.

**3.** A dough shall have twice as much water as flour, by weight, and 3 kilograms in all. With x for the flour and y for the water, the equations are 2x − y = 0 and x + y − 3 = 0. (You see the answer. The method does not, so watch it.) Start at (0, 0).

- (a) Find u, X and Y at the start, and write Θ as a function of θ. What is the best θ, and where do you arrive?
- (b) Do the second step in the same way.
- (c) Do the third step. What is the pattern, in the values of u and in the directions?
- (d) How many steps until both amounts are right to half a gram?
- (e) Prove what you see in the directions, for every landscape: with rule (5), each step stands at a right angle to the one before.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With v = 2x − y and w = x + y − 3 we have X = 2(2v + w) and Y = 2(−v + w). At (0, 0): v = 0, w = −3, u = 9, X = −6, Y = −6. After the step x = y = 6θ, so v = 6θ and w = 12θ − 3:

$$\begin{aligned} \Theta &= (6\theta)^2 + (12\theta - 3)^2 \\[4pt] &= 180\,\theta^2 - 72\,\theta + 9 \end{aligned}$$

The derivative 360θ − 72 is zero at θ = 0.2. New place (1.2, 1.2), and Θ = 7.2 − 14.4 + 9 = 1.8.

(b) v = 1.2, w = −0.6, X = 2(2.4 − 0.6) = 3.6, Y = 2(−1.2 − 0.6) = −3.6. After the step x = 1.2 − 3.6θ and y = 1.2 + 3.6θ, so v = 1.2 − 10.8θ, and w stays at −0.6. The best θ makes v zero: θ = 1/9. New place (0.8, 1.6), and u = 0.36.

(c) v = 0, w = −0.6, X = Y = −1.2. This is the first step again, five times as small. So it goes to (0.8 + 0.24, 1.6 + 0.24) = (1.04, 1.84), with u = 0.072. The values are 9, 1.8, 0.36, 0.072, …: *each is a fifth of the one before*. The directions alternate, (1, 1), (−1, 1), (1, 1), …

(d) After two steps the errors are (0.2, 0.4) instead of (1, 2), so a fifth. After 2n steps the larger error is 2/5ⁿ. It must be below 0.0005, so 5ⁿ > 4,000. 5⁵ = 3,125 is not enough, 5⁶ is. That would be twelve steps. But look at the odd steps too. After the first one the errors are 0.2 and 0.8, and two more steps again leave a fifth. After 2n + 1 steps the larger error is 0.8/5ⁿ, so 5ⁿ > 1,600, and n = 5 is enough. *Eleven steps.* (After ten the water is still wrong by 0.64 grams, after eleven by 0.26.)

(e) Θ(θ) is u at the place x − θX, y − θY, …. By the chain rule its derivative is

$$D_\theta\,\Theta = -(X'X + Y'Y + Z'Z + \dots)$$

where X′, Y′, Z′ are the partial derivatives *at the new place*. Rule (5) makes this zero. So the dot product of the new gradient with the old one is zero.

In a picture: you walk straight on as long as it goes down. You stop where your path just touches a contour line. The steepest way from there goes at a right angle to that line.

{% include figure.html name="lab13-dough" caption="The dough from above. Solid: rule (5), which goes on until the path touches a contour line, and then turns at a right angle. Dashed: rule (6) of Problem 4, which stops earlier. Both end at one kilogram of flour and two of water." %}

**Check.** (−6) · 3.6 + (−6) · (−3.6) = 0 ✓. And at (1, 2) both equations hold: 2 − 2 = 0, 1 + 2 − 3 = 0 ✓.

**Answer:** (a) 9, −6, −6; Θ = 180θ² − 72θ + 9; θ = 0.2; (1.2, 1.2). (b) θ = 1/9, (0.8, 1.6), u = 0.36. (c) (1.04, 1.84), 0.072; u is divided by 5 each time, right angles. (d) 11. (e) The derivative of Θ is minus the dot product of the two gradients.

</details>

The third rule is the most interesting one, because it costs nothing at all. "It is good to observe", he writes, that if the value u is already very small, "one will ordinarily be able to deduce from it another value Θ that is much smaller, by equating to zero the second member of the formula (3)":

$$\theta = \frac{u}{X^2 + Y^2 + Z^2 + \dots} \tag{6}$$

*Go exactly as far as the slope says that zero must be.* That sounds like Newton. Is the new value "much smaller"?

**4.** Test rule (6).

- (a) Apply it to the dough, from (0, 0). Where do you arrive, and what part of u is left?
- (b) One equation with one unknown, v(x) = 0, so u = v². Which step does rule (6) make? Compare it with Newton's step (lesson 9.16).
- (c) What happens to u = x²?
- (d) Prove: if the equations are linear, then along the line of the step u is a parabola in θ, and rule (6) *never* leaves less than a quarter of u.
- (e) So what would you change in rule (6)? Try it on (a). And what must you believe about the way ahead before you use it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) θ = 9/72 = 0.125, so the new place is (0.75, 0.75). There v = 0.75, w = −1.5, and u = 0.5625 + 2.25 = 2.8125. That is 31 per cent of 9. Rule (5) has left 20 per cent.

(b) X = 2vv′, so θ = v²/(4v²v′²) = 1/(4v′²), and the step is

$$-\theta X = -\frac{2vv'}{4v'^2} = -\frac{v}{2v'}$$

Newton's step is −v/v′. *Rule (6) goes exactly half of Newton's way.*

(c) From x to x/2, so u falls to a quarter. Again and again to a quarter, and never faster.

The reason is easy to see. u is a square. Near its zero it is a parabola that lies *flat* on the ground, and no line with a slope. The slope says "zero is there", and the parabola reaches the ground only at twice the distance.

(d) Let G = X² + Y² + …. The parabola starts at u with the slope −G, so Θ = u − Gθ + cθ². Its lowest value is u − G²/(4c), and that is not negative, because u is a sum of squares. So c ≥ G²/(4u). At θ = u/G the first two parts cancel:

$$\Theta = c\,\frac{u^2}{G^2} \ \ge\ \frac{G^2}{4u}\cdot\frac{u^2}{G^2} = \frac{u}{4}$$

(e) Double it, θ = 2u/G. For one equation that is Newton. For the dough, θ = 0.25 leads to (1.5, 1.5), with v = 1.5, w = 0 and u = 2.25, a quarter of 9. A little better than (a), not wonderful. You must believe that the way straight ahead leads down *to zero*. For one unknown it does, if there is a solution near. With several unknowns the line of the step mostly passes beside the solution, and then the doubled step can even end higher than it began.

"Much smaller" is right in one sense: a quarter, then a sixteenth, then a sixty-fourth, for almost no work. But that was one equation with one unknown. With several equations the rule can even lead upwards. In the loud landscape of Problem 2 it goes from (1, 1) down to u = 0.76 in five steps, and the sixth step brings 1.82. And the method that doubles the number of correct digits in each step is another one, and he knows it. It comes in Part 4.

**Check.** (d) for the dough: c = 180, G = 72, so Θ = 180 · 81/5,184 = 2.8125 ✓, and 2.8125 ≥ 2.25 ✓.

**Answer:** (a) (0.75, 0.75), 31 per cent. (b) −v/(2v′), half of Newton's step. (c) It falls to a quarter. (d) See the solution. (e) Twice the step; it gives 25 per cent, and it needs a zero straight ahead.

</details>

## Part 3: Where the walk gets stuck

Two sentences of the paper deserve a second look. This is the first:

> … and, continuing in this way, one will find successively smaller and smaller values of u, which will converge towards a minimum value of u.

And the next one:

> If the function u, which is supposed not to admit negative values, has zero values, they can always be determined by the preceding method, provided that one chooses the values of x, y, z, … suitably.

In 2012 the mathematician Claude Lemaréchal read these three pages again and wrote: "Convergence is just sloppily mentioned". Take each sentence and look for a landscape that contradicts it.

**5.** One unknown is enough: x³ − 3x + 3 = 0.

- (a) Make a table of v = x³ − 3x + 3 and u = v² for the whole numbers from −3 to 2. Where is the solution? How many are there?
- (b) Start at x = 2 and go downhill with rule (5). Where do you end, and what is u there?
- (c) From which starts does the walk find the solution? So what does "suitably" mean?
- (d) Start at x = 2 with rule (6), and calculate five steps. What happens, and why?
- (e) You have a system with as many equations as unknowns, and the walk ends at a flat place with u > 0. What does that tell you about the derivative table J of the equations at this place?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The table:

| x | −3 | −2 | −1 | 0 | 1 | 2 |
| :-- | --: | --: | --: | --: | --: | --: |
| v | −15 | 1 | 5 | 3 | 1 | 5 |
| u | 225 | 1 | 25 | 9 | 1 | 25 |

v changes its sign only between −3 and −2. For x > 0 its lowest value is at v′ = 3x² − 3 = 0, so x = 1, and there v = 1 is still positive. One solution, near −2.1.

(b) u falls from 25 at x = 2 down to 1 at x = 1. There v′ = 0, so u′ = 2vv′ = 0 as well. Going on, u would rise again. Rule (5) stops exactly there, and the next gradient is zero. *The walk has ended, and nothing is solved.*

(c) u′ = 2vv′. Between −1 and 1 v is positive and v′ negative, so u falls to the right, towards 1. For x < −1 it falls to the left until the solution. The top of the watershed is at x = −1, with u = 25. So "suitably" means: *to the left of −1*. Whoever knows that knows a good part of the answer already.

(d) At x = 2 we have v = 5 and v′ = 9. The step is −v/(2v′) = −0.278, so x = 1.722 and u = 8.65. Then 1.473 with u = 3.16, 1.220 with 1.33, 0.825 with 1.18, and then x = 1.391 with u = 2.31. *It goes up again.* Rule (6) asks: "where is zero?" There is none here. Near the flat place the slope is almost nothing, so the answer is "very far away", and the walk jumps to and fro over the hollow. If you let a computer go on, you see something funny. In step 10 the walk happens to land at 1.021, almost exactly on the flat place. The next jump is so long that it flies over the hill, down to −2.93, and from there the walk finds the solution. That is luck. Nothing in the rule was looking for it.

(e) The gradient of u = v² + w² + … is 2Jᵀr, with r = (v, w, …) (lesson 13.10). It is zero although r is not. So Jᵀ sends an arrow that is not zero to zero, and det J = 0. *Such a trap lies only where det J is 0, so only where lesson 13.6 no longer promises a way back.* In the system of Problem 1, J = (2x, 1; 1, 2y), and so all possible traps lie on the curve 4xy = 1.

{% include figure.html name="lab13-trap" caption="The landscape u = (x³ − 3x + 3)² for one unknown. To the right of −1 every walk downhill ends in the hollow at x = 1, at the height 1. The solution lies on the other side of the hill." %}

**Check.** At x = −2.1038: −9.3114 + 6.3114 + 3 = 0.0000 ✓.

**Answer:** (a) One, between −3 and −2. (b) At x = 1 with u = 1. (c) From every start to the left of −1. (d) 25, 8.65, 3.16, 1.33, 1.18, then 2.31, so up again; there is no zero in this hollow. (e) det J = 0.

</details>

And the first sentence? If the values get smaller and smaller, must they reach a minimum?

**6.** Take u = x², the simplest valley there is, with its lowest place at 0.

- (a) Somebody visits the places 2, 3/2, 4/3, 5/4, 6/5, … in this order. Show that each step goes downhill and that each has the form of the paper, with a positive θ. What do the values of u approach?
- (b) So what exactly is proved by "smaller and smaller, and never negative"?
- (c) What has gone wrong with this walk? Rules (5) and (6) would not have made the mistake. Which of the paper's three suggestions allows it?
- (d) Here is a cure that programs use today. Try θ = 1. As long as the step brings less than a third of what (3) promises, halve θ. Then go. Do this with u = x² from x = 2.
- (e) Now a flat place with u > 0 that is *no* trap. Two people have weighed the dough and found 3 and 3.6 kilograms. The recipe says 2x = y. So there are three equations for two unknowns, as Cauchy allows. Find the lowest place of u. How can you tell it from a trap?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From 1 + 1/k to 1 + 1/(k + 1) the place moves to the left, so towards 0, and u falls. X = 2x is positive, and so θ = (step)/(2x) is positive. But the places approach 1, and so u approaches 1. The minimum is 0.

(b) That the values *converge*. A sequence that falls and has a floor has a limit, that is what lesson 8.9 has guaranteed. Whether the limit is a minimum is another question.

(c) The steps are too short. They get short so quickly that all of them together don't add up to the way that is needed. The culprit is "or at least to give θ a sufficiently small value". For *one* step this is good advice. For a walk of many steps it is not enough, because "sufficiently small" has no lower end.

(d) From x = 2: u = 4, X = 4, and (3) promises a fall of 16θ. θ = 1 leads to −2, with u = 4, a fall of 0. Not enough. θ = ½ leads to 0, with a fall of 4 out of the promised 8. Enough. Done in one step. The rule cuts off both dangers: a step that is too long does not bring its share, and a step that is too short is never tried, because one comes from above.

(e) With 2x − y = 0, x + y = 3 and x + y = 3.6 the gradient is zero where

$$\begin{aligned} & 2(2x-y) + (x+y-3) \\[2pt] &\quad + (x+y-3.6) = 0 \\[6pt] & -(2x-y) + (x+y-3) \\[2pt] &\quad + (x+y-3.6) = 0 \end{aligned}$$

Subtract the second from the first: 3(2x − y) = 0. So y = 2x, and then 2(x + y) = 6.6. That gives x = 1.1 and y = 2.2, and u = 0.09 + 0.09 = 0.18. These are Legendre's equations (lab 12), and the answer is the mean of the two weighings.

How to tell? There are two questions. First: is it the lowest place at all? Here it is. The three equations are straight, so u is a sum of squares of something straight. That is convex, and a convex landscape has no trap (lesson 13.9). In Problem 5 the equation is curved, and a deeper place lay behind the hill. Second: is the lowest place an answer? Ask what is left over. Here each of the two weighings is wrong by 0.3 kilograms. If the scales can be wrong by so much, this *is* the answer. If they are good to ten grams, something else is wrong. In Problem 5 there was no scale at all: an equation that is not fulfilled, is not fulfilled.

**Check.** (e) The errors are 0, 0.3 and −0.3. Dot product with the column of x, (2, 1, 1): 0 ✓. With the column of y, (−1, 1, 1): 0 ✓.

**Answer:** (a) u approaches 1. (b) Only that the values have a limit. (c) Steps that shrink too quickly; the "sufficiently small value". (d) θ = ½, and one step. (e) (1.1, 2.2) with u = 0.18; compare what is left with the error of the measurements.

</details>

## Part 4: Newton for the end

Near the goal the walk downhill is slow, and Cauchy says so in his own way. Once the method has given values that are "already well approximated", one can "obtain new, very rapid approximations with the help of the linear or Newtonian method". So: *first downhill, because that works from far away, and then Newton, because that is quick near the goal.* Most programs that solve equations today still do it like this.

**7.** Back to x² + y = 3 and x + y² = 5, with the solution (1, 2).

- (a) One step with rule (6) leads from (1, 1) to about (1.3, 1.5). Take over there with Newton for two equations (lesson 13.5): solve J s = −r, with J = (2x, 1; 1, 2y) and r = (v, w), and go to (1.3, 1.5) + s.
- (b) The table under this list shows u, step by step, for four walks. Three start at (1, 1), with rule (6), with rule (5) and with steps twice as long as in rule (6). The fourth is Newton's, from (1.3, 1.5). Which of them are slow, and which one doubles its correct digits?
- (c) Prove: Newton's direction s always goes downhill in the landscape u, as long as J has a way back. How steeply?
- (d) Newton's method from (½, ½)? And from (½, 0.6)?
- (e) Put (c) and (d) together to a rule that uses Newton's direction and still can't run away. Try it from (½, 0.6).

| Step | Rule (6) | Rule (5) | Twice (6) | Newton |
| --: | --: | --: | --: | --: |
| 0 | 10 | 10 | 10 | 2.14 |
| 1 | 2.30 | 1.27 | 3.29 | 0.12 |
| 2 | 0.79 | 0.0087 | 0.69 | 4.2 · 10⁻⁵ |
| 3 | 0.22 | 0.0017 | 0.52 | 1.2 · 10⁻¹¹ |
| 4 | 0.073 | 0.00035 | 0.10 | |

<details class="check" markdown="1">
<summary>Solution</summary>

(a) v = 1.69 + 1.5 − 3 = 0.19 and w = 1.3 + 2.25 − 5 = −1.45. The equations for the step s = (s, t) are

$$\begin{aligned} 2.6\,s + t &= -0.19 \\[4pt] s + 3\,t &= 1.45 \end{aligned}$$

det J = 7.8 − 1 = 6.8, and so s = (−0.57 − 1.45)/6.8 = −0.2971 and t = (3.77 + 0.19)/6.8 = 0.5824. The new place is (1.0029, 2.0824). u falls from 2.14 to 0.12.

(b) The three walks downhill are slow. In the long run rule (6) takes a little less than half of u away in each step, and rule (5) about four fifths. So each new correct digit costs as many steps as the one before. (The first step of rule (6) leaves 23 per cent, less than a quarter. That is no contradiction to Problem 4 (d), because these equations are curved.) The powers of ten in Newton's column go from −1 to −5 and to −11: the number of correct digits about doubles in each step. (The doubled rule is no better here than the simple one. It mostly leaps across the valley instead of along it.)

(c) The gradient of u is 2Jᵀr and s = −J⁻¹r. Their dot product is

$$2(J^{\mathsf T}\mathbf r)\cdot\mathbf s = 2\,\mathbf r\cdot(J\mathbf s) = -2\,\mathbf r\cdot\mathbf r = -2u$$

That is negative as long as u is not zero. So Newton's step begins downhill. If you count the way in whole steps, the slope at its start is −2u.

(d) At (½, ½) J = (1, 1; 1, 1), and det J = 0. There is no step. At (½, 0.6) det J = 1.2 − 1 = 0.2. With v = −2.15 and w = −4.14 the step is s = (−7.8, 9.95). It leads to (−7.3, 10.55), and u rises from 21.8 to 13,503.

(e) Take Newton's direction, and test the step before you go: as long as u does not fall, halve it. By (c) this must succeed at some time. (After Problem 6 you will ask for more than a mere fall: at least a third of what the slope promises. Here that changes nothing. By (c) a quarter of the step promises a quarter of 2u, so 10.9, and it brings 7.5.) From (½, 0.6): the full step gives 13,503, half of it (−3.4, 5.575) and u = 714, a quarter of it (−1.45, 3.0875) and u = 14.3. That is less than 21.8, so go. After that full steps are enough: 0.21, then 0.00027, then 2.3 · 10⁻⁹. The walk ends at (−0.7729, 2.4027). It is a solution too, but another one.

**Check.** (c) with numbers, at (1.3, 1.5): X = 4 · 1.3 · 0.19 + 2 · (−1.45) = −1.912 and Y = 0.38 − 8.7 = −8.32. The dot product with s is 0.568 − 4.845 = −4.277, and −2u = −2 · 2.1386 = −4.277 ✓.

**Answer:** (a) (1.0029, 2.0824). (b) The three downhill walks are slow, Newton doubles the digits. (c) The slope is −2u for a whole step. (d) No step at all; a leap to u = 13,503. (e) Halve Newton's step until u falls; it finds (−0.7729, 2.4027).

</details>

The table hides a warning. Look at rule (5): after one step u is 1.27, after two 0.0087. That is luck with the landscape. From the third step on it has the same slow rhythm as the others.

You have now seen the whole paper, and it is only three pages long. What is missing? *Cauchy can't know whether he has arrived at the best place.* If u is 0, all is well. If it is not, and the equations are curved, he can't tell a trap from the true lowest place (Problem 5). For the landscapes of the next two papers there is an answer to this question. It comes from behind.

## Part 5: The widest street

Two crowds of points, and a line between them. This is the picture on page 275 of the second paper, and its caption says all: "The support vectors, marked with grey squares, define the margin of largest separation between the two classes."

Think of a street. Its middle line is **w** · **x** + b = 0. On its two edges the expression is 1 and −1. (Why just 1? If you multiply **w** and b by the same number, the middle line stays where it is, and only the values at the edges change. So the scale may be chosen, and this is the simplest choice.) All points with the label 1 must stand at one edge or behind it, all points with the label −1 at the other or behind it. The paper puts both demands into one line:

$$y_i(\mathbf w\cdot\mathbf x_i + b) \ge 1 \tag{10}$$

Read it slowly. If $$y_i = 1$$, it says that the expression is at least 1. If $$y_i = -1$$, it says that the expression is at most −1.

Here is a post office small enough for paper. For each digit a machine measures two numbers: x is the amount of ink in the top row, y is the width, both in little squares. Three digits are ones, three are sevens.

| Digit | P | Q | S | R | T | U |
| :-- | --: | --: | --: | --: | --: | --: |
| Is a | one | one | one | seven | seven | seven |
| x | 1 | 3 | 1 | 4 | 6 | 5 |
| y | 3 | 1 | 1 | 4 | 3 | 6 |
| Label | −1 | −1 | −1 | 1 | 1 | 1 |

(In this table and below, y is a width. The labels are written out, so that nothing gets mixed up.)

**8.** Two streets for six digits.

- (a) Street A has **w** = (½, ½) and b = −3. Check the six demands (10). Which digits stand exactly on an edge?
- (b) How wide is a street with a given **w**? Find it from the distance of its two edges. How wide is street A?
- (c) "All ones have x at most 3 and all sevens have x at least 4. So put the line at x = 3.5." Find **w** and b for this street B, with the edges at 3 and 4. How wide is it?
- (d) **w** = (5, 5) and b = −30 describes the same middle line as street A, and it fulfils (10) with a lot of room. What does the formula of (b) say now? Why is that no contradiction?
- (e) A new digit is a one like Q, but the machine has measured it wrongly by 1.3, in the most unlucky direction. What do the two streets say? What is a wide street good for?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The expression is (x + y)/2 − 3. P: −1, Q: −1, S: −2, R: 1, T: 1.5, U: 2.5. The ones are all at most −1, the sevens all at least 1. Exactly on an edge stand P, Q and R.

(b) Walk from one edge straight across to the other, along the unit arrow of **w**, over the distance ρ. The expression grows by **w** · (ρ **w**/length of **w**) = ρ times the length of **w**. It must grow by 2. So

$$\rho = \frac{2}{\lvert\mathbf w\rvert}$$

Street A: the length of **w** is √0.5 = 0.7071, and ρ = 2.828, which is 2√2.

(c) The expression must be −1 at x = 3 and 1 at x = 4, so **w** = (2, 0) and b = −7. Its width is 2/2 = 1.

(d) 2/(5√2) = 0.28. The formula measures the distance between the places where the expression is −1 and 1. For this **w** these are two lines very close to the middle line, and no digit stands there. *(10) allows many ways to write the same line, and the smallest **w** among them is the one whose edges touch the digits.* So the widest street is the one with the *shortest* **w**, and that is how the task is set: make ½ **w** · **w** as small as possible, under the limits (10).

(e) Q has the distance 1.414 from the middle line of street A, half of the width. An error of 1.3 does not carry it across. In street B it has the distance 0.5, and an error of 0.5 to the right is enough to read it as a seven. A wide street forgives errors of measurement up to half its width, for *every* digit that stands outside of it.

**Check.** The line through P and Q is x + y = 4, and R lies on x + y = 8. The distance of these two parallel lines is 4/√2 = 2.828 ✓.

**Answer:** (a) All hold; P, Q and R. (b) 2 divided by the length of **w**; 2.83. (c) (2, 0), −7, width 1. (d) 0.28, the distance of two lines that touch nothing. (e) A reads it as a one, B as a seven.

</details>

{% include figure.html name="lab13-street" caption="Six digits and two streets. Street A stands on P and Q on one side and on R on the other. Street B, between the dashed lines, is less than half as wide." %}

## Part 6: Each limit gets a price

So this is the task: ½ **w** · **w** as small as possible, under six limits. Without limits **w** = 0 would be best, a street without end. It is the digits that hold it up. The authors do what you did in lesson 13.8. Each limit gets a multiplier $$\alpha_i \ge 0$$. (Not negative, because each limit is an "at least" here, and asking for more can only make the street more expensive.) Then

$$\begin{aligned} L = {} & \tfrac12\,\mathbf w\cdot\mathbf w \\[2pt] & - \sum_i \alpha_i\big[y_i(\mathbf x_i\cdot\mathbf w + b) - 1\big] \end{aligned}\tag{42}$$

They write "that non-zero values $$\alpha_i$$ are only achieved in the cases where" the bracket is zero, and for the patterns that stand at an edge they have the word **support vectors**.

**9.** Find the prices for the six digits.

- (a) Set the derivatives of L with respect to **w** and to b to zero. What do the two equations say?
- (b) Somebody guesses that only P and R touch the street. Then the widest street stands at a right angle to the line from P to R. Find **w** and b. Which demand is broken?
- (c) Now let P, Q and R touch it. Find **w**, b and the three prices.
- (d) The digits S, T and U are taken away. What changes? And if T moves to (60, 30)? And if T moves to (4, 2)?
- (e) The equations of (a) are those of a beam at rest. What are the forces?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The derivative of ½ **w** · **w** is **w**, and so

$$\begin{aligned} \mathbf w &= \sum_i \alpha_i\, y_i\, \mathbf x_i \\[4pt] 0 &= \sum_i \alpha_i\, y_i \end{aligned}$$

The street is a sum of the digits that hold it. And both sides press equally strongly: the prices of the ones together are as large as the prices of the sevens.

(b) From P to R it is (3, 1), with the length √10. **w** points along (3, 1), and the expression must grow by 2 on the way, so **w** = 2(3, 1)/10 = (0.6, 0.2). From P: 0.6 + 0.6 + b = −1, so b = −2.2. Test the others: S −1.4, T 2, U 2, all well. But Q gives 1.8 + 0.2 − 2.2 = −0.2, and that must be at most −1. *Q stands on the street.* The guess is wrong.

(c) Three equalities: $$w_1 + 3w_2 + b = -1$$, $$3w_1 + w_2 + b = -1$$, $$4w_1 + 4w_2 + b = 1$$. The first two give $$w_1 = w_2$$, and then 4w + b = −1 and 8w + b = 1, so w = ½ and b = −3. That is street A.

For the prices, call them p, q and r. Then r = p + q, and

$$\begin{aligned} -p - 3q + 4r &= \tfrac12 \\[4pt] -3p - q + 4r &= \tfrac12 \end{aligned}$$

So p = q, r = 2p, and 4p = ½. The prices are p = q = ⅛ and r = ¼. All three are positive, so all three limits really pinch.

(d) Nothing changes. Their prices are 0, and the solution only contains P, Q and R. T may go to (60, 30) or to the moon, as long as it stays behind its edge. But (4, 2) gives 2 + 1 − 3 = 0, the middle of the street. Then everything has to be calculated anew.

(e) Think of the street as a stiff board between the digits. R presses with the force ¼ on one side, P and Q with ⅛ each on the other side. The forces are in balance, that is the second equation. And the board does not turn. That is in the first equation, if you read it along the street. The place opposite R is (2, 2), just in the middle between P and Q. So P and Q press with equal forces at equal distances, like two equal children on a seesaw.

**Check.** **w** = ¼(4, 4) − ⅛(1, 3) − ⅛(3, 1) = (1 − 0.5, 1 − 0.5) = (½, ½) ✓.

**Answer:** (a) **w** is the sum of the $$\alpha_i y_i \mathbf x_i$$, and the sum of the $$\alpha_i y_i$$ is 0. (b) (0.6, 0.2) and −2.2; Q breaks it. (c) (½, ½), −3; ⅛, ⅛, ¼. (d) Nothing, nothing, everything. (e) The prices are the pressures of the digits on the street.

</details>

**10.** Are these really *prices*?

- (a) R demands more room: the expression at R shall be at least 1 + ε, not 1. P and Q stay as they are. Find the new **w** and the new cost ½ **w** · **w**. By how much does the cost grow for a small ε?
- (b) The same for P: the expression at P shall be at most −1 − ε. The others stay.
- (c) How much does it cost if T demands a little more room?
- (d) What is a digit with a very high price telling you? Name two reasons why it could be so high.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Again $$w_1 = w_2 = w$$, with 4w + b = −1 and 8w + b = 1 + ε. So w = (2 + ε)/4, and the cost is

$$w^2 = \frac{(2+\varepsilon)^2}{16} = \frac14 + \frac{\varepsilon}{4} + \frac{\varepsilon^2}{16}$$

It grows by ε/4. The price of R is ¼ ✓.

(b) From the three equalities: $$3w_1 + w_2 = 2 + \varepsilon$$ (R minus P) and $$w_1 + 3w_2 = 2$$ (R minus Q). So $$w_1 = (4 + 3\varepsilon)/8$$ and $$w_2 = (4 - \varepsilon)/8$$, and the cost is

$$\begin{aligned} & \tfrac{1}{128}\big[(4+3\varepsilon)^2 + (4-\varepsilon)^2\big] \\[4pt] &\quad = \frac14 + \frac{\varepsilon}{8} + \dots \end{aligned}$$

The price of P is ⅛ ✓.

(c) Nothing. At T the expression is 1.5, and as long as 1 + ε stays below that, the limit does not pinch.

(d) If its demand were a little weaker, the street would gain a lot. Mostly the street would also be much wider without it, unless another digit stands just behind. (Compare only digits of the same street. R has the highest price of the six simply because it stands alone against two.) A price far above the others has two usual reasons. Either it is a rare but true case, a one that really looks nearly like a seven. Then it is the most valuable digit in the whole collection. Or it carries the wrong label, or it was measured wrongly. *The list of prices is a list of the digits that somebody should look at with their own eyes.* The method can't tell you which of the two reasons it is.

**Check.** (a) with ε = 0.1: w = 0.525, cost 0.275625. Forecast: 0.25 + 0.025 = 0.275 ✓.

**Answer:** (a) ε/4. (b) ε/8. (c) 0. (d) A rare true case or a wrong label.

</details>

Only a few digits carry the street. From this the authors draw a conclusion about digits that the machine has never seen. "If the training vectors are separated without errors by an optimal hyperplane", the expected probability of an error on a new pattern is bounded:

$$\begin{aligned} & E[\Pr(\text{error})] \\[4pt] &\quad \le \frac{E[\text{number of support vectors}]}{\text{number of training vectors}} \end{aligned} \tag{5}$$

(E means: on average over many collections of patterns. Pr is the share of errors on new ones.) It sounds like magic. The proof is a game that you can play with six digits.

**11.** Take one digit out of the six. Find the widest street for the other five. Then ask this street about the digit that you have taken out. Do it with each of the six in turn, and count the wrong answers.

- (a) What happens with S, T and U? You need no calculation.
- (b) Take out Q. You know the new street from Problem 9 (b). How does it read Q? And how does the street without P read P? (Swapping x and y looks like a short cut. Look at T before you take it.)
- (c) Take out R. Now Q and T are the digits that touch. Find **w** and b, check the others, and read R.
- (d) So how many wrong answers are there? How many could there have been at most? Why does this give the bound (5)?
- (e) In the paper's Table 2, a machine learns from 7,300 digits and has, for the degrees 1, 2 and 7, on average 200, 127 and 190 support vectors. Which bounds come out? What does the bound *not* contain, and what does it not promise?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Their price is 0, so the street does not change. It reads them correctly.

(b) Without Q the street is **w** = (0.6, 0.2) with b = −2.2, and Q gets −0.2. Negative, so a one: right, though without much conviction. Now without P. Swap x and y, and P and Q change places while S and R stay where they are. That would give the street **w** = (0.2, 0.6) with b = −2.2. T gets 0.8 and U 2.4. That is not enough for T, which should have at least 1! So T touches as well, and one has to calculate again: Q, R and T. (*Symmetry is an argument only if everything is symmetrical.*) Try Q and T alone, as in (c). With **w** = (6, 4)/13 and b = −35/13 R gets 5/13, too little. So all three touch:

$$\begin{aligned} 3w_1 + w_2 + b &= -1 \\[2pt] 4w_1 + 4w_2 + b &= 1 \\[2pt] 6w_1 + 3w_2 + b &= 1 \end{aligned}$$

The last two give $$2w_1 = w_2$$, and then $$w_1 + 3w_2 = 7w_1 = 2$$. So **w** = (2/7, 4/7) and b = −17/7. P gets (2 + 12 − 17)/7 = −3/7. Negative, so right again.

(c) From Q to T it is (3, 2), with the square of the length 13. So **w** = 2(3, 2)/13 = (6, 4)/13. At Q: 22/13 + b = −1, so b = −35/13. P gets (6 + 12 − 35)/13 = −17/13, S −25/13, U (30 + 24 − 35)/13 = 19/13. All demands hold. R gets (24 + 16 − 35)/13 = 5/13. Positive, right.

(d) None. At most *three* could have been wrong, one for each support vector, because the others can't change anything. Now think of a collection of ℓ patterns, drawn at random. The one that you take out is as good as a new one, because it has not taken part. So on average over all collections, the share of errors on a new pattern is the share of errors in this game, and that is at most the number of support vectors divided by ℓ.

(e) 200/7,300 = 2.7%, 127/7,300 = 1.7%, 190/7,300 = 2.6%. The paper says the same: the bound "does not exceed 3%", and the errors of a single machine on new digits do not exceed 1.5%. (For the degree 1 the digits could not be separated. The paper counts 34 wrong ones for each machine on average, already in training. Part 8 shows what is done then. The game of (d) still works, because digits that stand wrongly are counted among the 200.) The bound does not contain the *number of measurements*, two here, 256 in the paper, and in Part 9 many millions.

What it does not promise: it is a statement about the average over many collections, not about the one that you have. Exactly, it is about a street that has been built from ℓ − 1 patterns. And it needs new patterns that come from the same source as the old ones. A post office in another country, with another habit of writing a 1, is not covered.

**Check.** (b) At R (8 + 16 − 17)/7 = 1 ✓, at T (12 + 12 − 17)/7 = 1 ✓, at Q (6 + 4 − 17)/7 = −1 ✓, at U (10 + 24 − 17)/7 = 17/7 ✓, at S (2 + 4 − 17)/7 = −11/7 ✓. And the prices of Q, R and T are 10/49, 8/49 and 2/49, all positive, so all three limits pinch ✓.

**Answer:** (a) They are read correctly. (b) −0.2 and −3/7, both right. (c) (6, 4)/13, −35/13; R gets 5/13, right. (d) None of at most three. (e) 2.7, 1.7 and 2.6 per cent; not the number of measurements; no promise for one single collection.

</details>

## Part 7: The same problem from behind

Put the two equations of Problem 9 (a) into L. The letter b drops out, **w** is replaced by its sum, and only the prices are left:

$$\begin{aligned} W(\Lambda) &= \sum_i \alpha_i - \tfrac12\,\mathbf w\cdot\mathbf w \\[4pt] &= \sum_i \alpha_i \\[2pt] &\quad - \tfrac12\sum_{i,\,j}\alpha_i\alpha_j\,y_i y_j\ \mathbf x_i\cdot\mathbf x_j \end{aligned}\tag{47}$$

"To find the desired saddle point it remains to locate the maximum" of this, for prices that are not negative and whose sums on both sides are equal. So there are two problems. The first one looks for the street and *minimises*. The second one looks for the prices and *maximises*. Books call the second one the **dual problem**. Why should the two have the same answer?

**12.** This is the second side of the search, the view from behind.

- (a) Calculate W for the prices ⅛, ⅛ and ¼. Compare with ½ **w** · **w** of street A, and with 2/ρ², which is the paper's equation (19).
- (b) Prove: *every* list of allowed prices gives a number W that no street can beat. For every street that keeps the demands, ½ **w** · **w** ≥ W(Λ).
- (c) Somebody has guessed prices: 0.1 for P, 0.1 for Q, 0.2 for R. What do they prove about the width of *all* streets?
- (d) And what do the prices of (a) prove?
- (e) On page 295 the paper says about the machine with trespassers (Part 8): "minimize the functional" $$W(\Lambda) = \Lambda^{\mathsf T}\mathbf 1 - \tfrac12\Lambda^{\mathsf T}\mathbf D\Lambda$$, for prices between 0 and C. And on page 293: "To construct a soft margin separating hyperplane we maximize the functional" ½ **w** · **w** + C(…), where the second part is a cost of trespassing. Do literally what is written. What comes out?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The sum of the prices is ½, and ½ **w** · **w** = ½ · ½ = ¼. So W = ½ − ¼ = ¼. The cost of street A is ¼ too, and 2/ρ² = 2/8 = ¼. Three times the same number.

(b) Take any street that keeps the demands. Then each bracket in L is at least 0, each price is at least 0, and so L is at most ½ **w** · **w**. Now hold the prices and move **w** freely. L is a parabola in **w** that opens upwards, with its lowest place at the sum of the $$\alpha_i y_i\mathbf x_i$$, and there its value is W(Λ). (b does not count, because its factor is zero.) Together:

$$\tfrac12\,\mathbf w\cdot\mathbf w \ \ge\ L \ \ge\ W(\Lambda)$$

(c) The sum is 0.4, **w** = 0.2(4, 4) − 0.1(1, 3) − 0.1(3, 1) = (0.4, 0.4), and ½ · 0.32 = 0.16. So W = 0.24. No street costs less than 0.24. The cost is 2/ρ², so ρ² ≤ 2/0.24 = 8.33, and no street is wider than 2.89. *A guess of three numbers has said something about all streets there are.* Street A has 2.83, so at most 0.06 is missing, about two per cent.

(d) No street costs less than ¼, and street A costs ¼. So it is the widest. You have not tried a single other one.

(e) The first one: take the prices t, t, 2t. Then **w** = (4t, 4t) and W = 4t − 16t². For t = ⅛ this is ¼. But for large t it falls without end. With the limit C = 1 the lowest value of this row is at t = ½, with W = −2. Other lists go deeper still. With all six prices at 1, **w** = (10, 8) and W = 6 − 82 = −76, and that is the bottom. It says that the cost is at least −76, which nobody has doubted. The second one: ½ **w** · **w** gets larger and larger with a longer **w**. There is no largest value, and the street gets narrower and narrower.

Both words are turned round. It must be *maximize* on page 295 and *minimize* on page 293. The formulas are right, and page 292 has the right word for the first machine. How to notice: *ask what a silly candidate would get.* If the silliest wins, the word is wrong.

**Check.** (e) The largest value of 4t − 16t² is at t = 4/32 = ⅛ ✓, the prices of Problem 9.

**Answer:** (a) ¼, three times. (b) Limits kept and prices not negative make L smaller than the cost, and W is the lowest L. (c) At most 2.89. (d) Street A is the widest. (e) −2 with the prices t, t, 2t, and −76 at the very bottom (for C = 1); no end at all; the two words are exchanged.

</details>

Look back at Problem 5. There the walk could not tell a trap from the best place. Here you can, because a list of prices is a *certificate*. If somebody sends you a street and the prices that belong to it, you check them in two minutes, without knowing how they were found.

There is another gift in (47), and the whole of Part 9 lives on it. The patterns appear only in pairs, as $$\mathbf x_i\cdot\mathbf x_j$$. *The second problem never looks at a pattern alone.*

## Part 8: When somebody stands on the wrong side

Real crowds mix. A sloppy one looks like a seven, and there is no street at all. The new idea of 1995 is to let patterns trespass and to make them pay. Pattern number i may miss its demand by $$\xi_i \ge 0$$:

$$y_i(\mathbf w\cdot\mathbf x_i + b) \ge 1 - \xi_i \tag{22}$$

and the cost of the street is now

$$\tfrac12\,\mathbf w\cdot\mathbf w + C\,(\xi_1 + \xi_2 + \dots)$$

(The paper allows powers of the ξ too, and its own digits were read with the squares. The version here is the one that is mostly used today.) C is the price of one unit of trespassing, and you have to choose it.

**13.** One measurement is enough to see everything. Only the ink in the top row, x. The ones have 0, 1 and 4, and the 4 is a sloppy one. The sevens have 5, 5 and 6. With one number, **w** is a number w too, and the street is a piece of the line.

- (a) Nobody may trespass. Find w, b, the width and the cost.
- (b) Forget the digit at 4, and let it pay. Find w, b, the width, its ξ and the cost.
- (c) Now all streets in between. Let the right edge stay at 5, so 5w + b = 1, with ½ ≤ w ≤ 2. Find ξ for the digit at 4, write the cost as a function of w, and find the best w for a given C.
- (d) What does C do? Fill in: for C below …, for C above …, and in between the width is ….
- (e) For which C is the digit at 4 read correctly, as a one? What is its price α?
- (f) How would you choose C?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The street goes from 4 to 5. The width is 1, so w = 2. From 5w + b = 1: b = −9. The cost is ½ · 4 = 2.

(b) From 1 to 5, width 4, w = ½, b = −1.5. At 4 the expression is 0.5. It should be at most −1, so ξ = 1.5. The cost is ⅛ + 1.5C.

(c) b = 1 − 5w. At 4: 4w + b = 1 − w. This may be at most −1 + ξ, so ξ = 2 − w. (The digits at 0 and 1 pay nothing: at 1 the expression is 1 − 4w, and that is at most −1 as long as w ≥ ½.) The cost is

$$\tfrac12 w^2 + C\,(2 - w)$$

Its derivative is w − C. So *the best w is C itself*, if C lies between ½ and 2.

(Is the right edge in the right place? If it moved beyond 5, both sevens at 5 would have to pay, and only one digit, the one at 4, would save something. Two against one.)

(d) For C below ½, w stays at ½: street from 1 to 5, width 4. (But not down to 0. Below C = 0.1 it pays to let the digits at 1 and 5 trespass too, and the street gets even wider. With C = 0.05 the street from 0 to 6, with w = ⅓ and b = −1, costs 0.172, and the street from 1 to 5 costs 0.2.) For C above 2, w stays at 2: width 1, and nobody trespasses. In between the width is 2/C. *C is a knob for the width of the street.*

(e) The expression at 4 is 1 − w. It is negative for w > 1, so for C > 1. As long as the digit trespasses, its price is exactly C: one unit more room for it would save C. (Sum of $$\alpha_i y_i x_i$$: the two sevens at 5 share the price C, so w = 5C − 4C = C ✓.) That is the reason for the paper's limit 0 ≤ Λ ≤ C1. *Nobody pays more than C for a unit, because for C you can always buy it.* (Above C = 2 nobody trespasses. Then w = 2 = 5α − 4α, and the price stays at 2. Below C = ½ the digit at 1 also holds the street, with a price p, and w = 5(C + p) − 4C − p = ½ gives p = (½ − C)/4. For C below 0.1 that would be more than C. This is where the 0.1 comes from.)

(f) Not from these six digits. They would always vote for a large C, because then they are all read correctly. You need digits that did not take part. Build the street with several values of C, let each of them read these other digits, and take the best. And before that, look at the digits with the price C. There may be a wrong label among them.

{% include figure.html name="lab13-trespass" caption="One measurement, six digits, three values of C. Each bar is the street, with its middle line. The smaller C is, the wider the street, and the deeper the digit at 4 stands in it." %}

**Check.** At the two ends (c) agrees with (a) and (b): w = 2 gives cost 2 + 0 = 2 ✓, and w = ½ gives ⅛ + 1.5C ✓.

**Answer:** (a) 2, −9, width 1, cost 2. (b) ½, −1.5, width 4, ξ = 1.5, cost ⅛ + 1.5C. (c) ξ = 2 − w; ½w² + C(2 − w); w = C. (d) Width 4 below ½ (down to 0.1), width 1 above 2, 2/C between. (e) For C > 1; α = C up to C = 2, then 2. (f) With digits that did not take part.

</details>

**14.** In the large experiment 60,000 digits teach ten machines. The first says "zero or not", the second "one or not", and so on. Then 10,000 new digits are read. For an unknown digit all ten machines give their number f, and the largest one wins. This is Table 3, with the number of support vectors, the errors in training, and the errors on the new digits:

| Machine | Vectors | Training | New |
| :-- | --: | --: | --: |
| 0 | 1,379 | 7 | 19 |
| 1 | 989 | 16 | 14 |
| 2 | 1,958 | 8 | 35 |
| 3 | 1,900 | 11 | 35 |
| 4 | 1,224 | 2 | 36 |
| 5 | 2,024 | 4 | 49 |
| 6 | 1,527 | 8 | 32 |
| 7 | 2,064 | 16 | 43 |
| 8 | 2,332 | 4 | 48 |
| 9 | 2,765 | 1 | 63 |

- (a) The text says: "The average frequency of training errors is 0.02% ≈ 12 per class." Test this with the table.
- (b) "The combined performance of the ten classifiers on the test set is 1.1% error." How many digits is that? Add up the test errors of the ten machines. How can the ten together make fewer errors than they make one by one?
- (c) Prove: if all ten machines are right about a digit, the winner is right. So how do the two numbers of (b) have to compare?
- (d) A single machine is wrong in 0.14 to 0.63 per cent of the cases. Is that a good argument for it? Compare with a machine that always says "no".
- (e) Test the bound (5) with the first and the last machine. (The digits here do trespass, and the theorem of the paper speaks only of digits that are separated without errors. The authors only say that the bound "holds". The game of Problem 11 goes on all the same, as long as each trespasser is counted among the vectors.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 7 + 16 + 8 + 11 + 2 + 4 + 8 + 16 + 4 + 1 = 77. That is 7.7 per class, or 7.7/60,000 = 0.013%. The text says 12 per class. It makes no difference for the argument, but text and table can't both be right.

(b) 1.1% of 10,000 are 110 digits. The test errors add up to 374. Many of the 374 are repaired by the comparison: if two machines say "yes" about a digit, or none does, the largest f decides, and mostly it decides well.

(c) If all ten are right, the machine of the true class has f > 0, and the nine others have f < 0. Then the largest one is the true one. So every wrong winner needs at least one wrong machine, and there are at most 374 digits with a wrong machine. The number of wrong winners can't be larger than that. 110 ≤ 374 ✓.

(d) No. Only about one digit in ten belongs to the class. A machine that always says "no" is right in about 90 per cent of the cases, so it is wrong in 10. The machines here are fifteen times better than that or more, and *that* is the comparison that counts. "99.5 per cent correct" by itself says little.

(e) 1,379/60,000 = 2.3%, and the machine errs in 19/10,000 = 0.19%. 2,765/60,000 = 4.6% against 0.63%. The bound holds both times, with a factor of 7 to 12 to spare. A true bound, and not a close one.

**Check.** 19 + 14 + 35 + 35 + 36 + 49 + 32 + 43 + 48 + 63 = 374 ✓.

**Answer:** (a) 77 errors, so 7.7 per class and 0.013%. (b) 110 against 374; the comparison repairs many. (c) No wrong winner without a wrong machine, so at most 374. (d) No, "always no" has 10% errors. (e) 2.3 against 0.19 and 4.6 against 0.63 per cent.

</details>

## Part 9: Curved streets

A lamp on the stairs has two switches, one at the bottom and one at the top. Write 1 for "up" and −1 for "down". The lamp is on when both switches stand the same way, and off when they differ. Four points, two crowds. And *no* straight line separates them.

The way out is older than the paper, and it is simple. Give the machine more numbers. Not only x and y, but also x², y² and xy. In a space with more directions the crowds may lie better. But with 256 pixels and products of several of them, the lists get so long that no computer can hold them. The authors remember what they have seen in (47): *only dot products are needed*. So one never writes the long lists. One calculates their dot product directly:

$$K(\mathbf u,\mathbf v) = (\mathbf u\cdot\mathbf v + 1)^d \tag{37}$$

**15.** The lamp, with d = 2. The labels are 1 for (1, 1) and (−1, −1), and −1 for (1, −1) and (−1, 1).

- (a) Show that no line separates the two crowds. (Write down the four demands and add them cleverly.)
- (b) Multiply out K for **u** = (x, y) and **v** = (x′, y′). Of which two lists is it the dot product?
- (c) Calculate K for all pairs of the four points.
- (d) All four points play the same part, so let all four prices be a. Find W(a) and the best a.
- (e) The machine says $$f(x, y) = \sum_i \alpha_i y_i K(\mathbf x_i, \mathbf x)$$, with b = 0. Calculate it. What has the machine found?
- (f) Where are the edges of the street, in the plane of the two switches? And how wide is it, in the space of the lists?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$w_1 + w_2 + b \ge 1$$ and $$-w_1 - w_2 + b \ge 1$$. Added: b ≥ 1. The other two are $$w_1 - w_2 + b \le -1$$ and $$-w_1 + w_2 + b \le -1$$. Added: b ≤ −1. Both at once is impossible.

(b) (xx′ + yy′ + 1)² is

$$\begin{aligned} & x^2x'^2 + y^2y'^2 + 2\,xy\,x'y' \\[4pt] &\quad + 2xx' + 2yy' + 1 \end{aligned}$$

That is the dot product of the list (x², y², √2 xy, √2 x, √2 y, 1) with the same list for x′ and y′. Six numbers. And you have calculated it with *three* multiplications.

(c) A point with itself: (2 + 1)² = 9. Two opposite points, such as (1, 1) and (−1, −1): (−2 + 1)² = 1. Two neighbours: (0 + 1)² = 1.

(d) The sum of the prices is 4a. In the double sum there are 4 pairs of a point with itself, each 9, then 4 ordered pairs of opposite points with equal labels, each 1, and 8 ordered pairs of neighbours with different labels, each −1. Together 36 + 4 − 8 = 32. So

$$W = 4a - 16a^2$$

with its top at a = ⅛, and there W = ¼.

(e) The sum over the four points is

$$\begin{aligned} f = \tfrac18\big[ & (x+y+1)^2 + (-x-y+1)^2 \\[2pt] & - (x-y+1)^2 - (-x+y+1)^2\big] \end{aligned}$$

The first two together are 2(x + y)² + 2, the last two 2(x − y)² + 2. The difference is 2 · 4xy = 8xy. So

$$f(x, y) = xy$$

*It has found the rule of the lamp.* "Do they stand the same way?" is the question whether the product is positive.

(f) The edges are the curves xy = 1 and xy = −1, two hyperbolas with two branches each, and the middle line xy = 0 is the two axes. In the space of the lists, W = 2/ρ² = ¼ gives ρ = 2√2. There the street is straight, as every street of this method is. It only looks curved from below.

{% include figure.html name="lab13-switches" caption="The four positions of two switches, and the street that the machine has found. It runs along both axes. The four curves are its edges, and each point stands exactly on one of them." %}

**Check.** At all four points f = xy is exactly the label, 1 or −1. All demands hold as equalities, and all four are support vectors ✓. The prices are positive, and ⅛ + ⅛ = ⅛ + ⅛ ✓.

**Answer:** (a) b would have to be at least 1 and at most −1. (b) (x², y², √2 xy, √2 x, √2 y, 1). (c) 9 with itself, else 1. (d) 4a − 16a², a = ⅛. (e) f = xy. (f) xy = 1 and xy = −1; 2√2.

</details>

How long are the lists that are never written? The paper gives the number for 256 pixels, for each degree d, in a column with the title "dimensionality of feature space".

**16.** Count them.

- (a) For the degree 2 the paper describes its lists like this: all $$x_i$$, all $$x_i^2$$, all products $$x_ix_j$$ with two different letters. How many are there for n = 256?
- (b) How many different products are there with 1 to d factors out of n letters, when a letter may come several times and the order does not matter? (Lesson 5.7.) Find the numbers for d = 3, 5 and 7.
- (c) Table 2 says: about 33,000 for d = 2, 1 · 10⁶ for d = 3, 1 · 10⁹ for d = 4, 1 · 10¹² for d = 5, 1 · 10¹⁴ for d = 6, 1 · 10¹⁶ for d = 7. Which of these fit? What has been counted in the others?
- (d) "The dimensionality of the feature space for a 7 degree polynomial is however 10¹⁰ times larger than … for a 3rd degree polynomial classifier." What is the right factor?
- (e) Does this harm the argument of the paper?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 256 + 256 + 256 · 255/2 = 512 + 32,640 = 33,152.

(b) Add one more letter that stands for "nothing", so that every product has exactly d places. Then it is a cup with d scoops out of n + 1 flavours, $$\tbinom{n+d}{d}$$, and the empty cup has to go. For n = 256:

$$\begin{aligned} \tbinom{259}{3} - 1 &= 2{,}862{,}208 \\[4pt] \tbinom{261}{5} - 1 &\approx 9.7\cdot 10^{9} \\[4pt] \tbinom{263}{7} - 1 &\approx 1.6\cdot 10^{13} \end{aligned}$$

(c) d = 2 and d = 3 fit: 33,152, and 2.9 · 10⁶ has the right power of ten. For d = 4 the right number is 1.9 · 10⁸, and the table is five times too large. For d = 5 it is a hundred times too large, for d = 6 more than two hundred times (4.2 · 10¹¹ is right), for d = 7 six hundred times. It fits something else: 256⁴ = 4 · 10⁹, 256⁵ = 1.1 · 10¹², 256⁶ = 3 · 10¹⁴, 256⁷ = 7 · 10¹⁶. *There $$x_1x_2$$ and $$x_2x_1$$ have been counted as two.* One may write the lists like this too, and the dot product stays right. But then many of the numbers in the list are the same, and a list in which the same number comes twice has no new direction.

(d) 1.59 · 10¹³ / 2.86 · 10⁶ = 5.6 million, so between 10⁶ and 10⁷.

(e) No. The claim is that the length of the lists does *not* matter for the errors, and the errors stay at 4.2 or 4.3 per cent from the degree 4 to the degree 7. A list of 10¹³ numbers is as good for this argument as one of 10¹⁶. And nobody writes it: K needs 256 multiplications for the dot product and four more for the seventh power.

**Check.** The formula of (b) for d = 2: 258 · 257/2 − 1 = 33,152 ✓, the same as (a).

**Answer:** (a) 33,152. (b) 2.86 · 10⁶, 9.7 · 10⁹, 1.6 · 10¹³. (c) The first two; the others count each order extra. (d) 5.6 million. (e) No.

</details>

## Part 10: What to believe when you know only the mean

At a bridge somebody has counted for a year and tells you one number: *in a car sit 1.4 people on average.* No car has more than three. What share of the cars has only one person in it?

"At first glance, the problem seems insoluble because the given information is insufficient", writes Jaynes about questions of this kind. Three shares, and two equations: the shares add up to 1, and the average is 1.4. Many answers fit. Jaynes asks for the one that claims the least, and he measures "claiming little" with a formula that Claude Shannon had found nine years before:

$$H = -K\sum_i p_i \ln p_i \tag{2-3}$$

(K only sets the unit. We take K = 1.) H is large when the belief is spread widely, and 0 when it all sits in one place. Then comes the sentence for which the paper is famous:

> It is now evident how to solve our problem; in making inferences on the basis of partial information we must use that probability distribution which has maximum entropy subject to whatever is known. This is the only unbiased assignment we can make; to use any other would amount to arbitrary assumption of information which by hypothesis we do not have.

**17.** The cars on the bridge.

- (a) Let t be the share of cars with three people. Write the two other shares with t. Which values of t are possible? Between which bounds does the share with one person lie?
- (b) Calculate H for t = 0, t = 0.1 and t = 0.2.
- (c) Find the shares with the largest H, with Lagrange. Show first that each share is the same factor times the one before.
- (d) Has somebody now *found out* how many cars have one person in them? What have you got?
- (e) "Why not simply make the squares small?" The sum −Σp² is also largest when all shares are equal. Try it for a road on which the mean is 1.2.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The shares are $$p_1$$, $$p_2$$ and t. From $$p_1 + p_2 = 1 - t$$ and $$p_1 + 2p_2 = 1.4 - 3t$$ follow $$p_2 = 0.4 - 2t$$ and $$p_1 = 0.6 + t$$. No share is negative, so t lies between 0 and 0.2, and $$p_1$$ between 60 and 80 per cent. *That* is all that you know for certain.

(b) (0.6, 0.4, 0): 0.673. (0.7, 0.2, 0.1): 0.802. (0.8, 0, 0.2): 0.500. The middle claims less than both ends.

(c) With a multiplier for each of the two limits, the derivative with respect to the share $$p_n$$ is

$$-\ln p_n - 1 - (\lambda - 1) - \mu n = 0$$

(The first multiplier is called λ − 1, so that the 1 disappears.) So $$p_n = e^{-\lambda-\mu n}$$, and that is Jaynes's equation (2-4). From one n to the next comes the factor $$r = e^{-\mu}$$. The shares are in the proportion 1 : r : r², and the mean is 1.4:

$$\frac{1 + 2r + 3r^2}{1 + r + r^2} = 1.4$$

$$1.6\,r^2 + 0.6\,r - 0.4 = 0$$

That gives r = 0.3465. The sum 1 + r + r² is 1.4666, and the shares are 68.2, 23.6 and 8.2 per cent. H = 0.8069.

(d) No. Nobody has looked into a car. You have the most careful guess, the one that adds nothing to the two things that you were told. If somebody counts and finds 75, 10 and 15 per cent, the method was not wrong. Then you have learned that there is *another* reason at work, families perhaps, and you put it in as a further limit.

(e) The shares are $$p_1 = 0.8 + t$$, $$p_2 = 0.2 - 2t$$ and t. The sum of the squares has the derivative

$$\begin{aligned} & 2(0.8 + t) - 4(0.2 - 2t) + 2t \\[4pt] &\quad = 0.8 + 12t \end{aligned}$$

It is zero at t = −0.067. *A share of minus seven per cent.* The paper warns of this: such a solution "does not in general satisfy the condition" $$p_i \ge 0$$. With the entropy this can't happen, because an e to a power is never negative. (You could forbid negative shares and look at the edge, as in lesson 13.7. Then the squares choose t = 0, so 80, 20 and 0 per cent. That is allowed, but it claims that no car at all has three people in it, and nobody has told you that. With the entropy "no possibility is ignored", writes Jaynes.)

{% include figure.html name="lab13-cars" caption="All answers that fit the mean 1.4, from no car with three people to 20 per cent of them. The curve is their entropy. Its top is at 8.2 per cent." %}

**Check.** 0.682 + 2 · 0.236 + 3 · 0.082 = 1.400 ✓.

**Answer:** (a) 0.6 + t, 0.4 − 2t, t from 0 to 0.2; between 60 and 80 per cent. (b) 0.673, 0.802, 0.500. (c) 68.2, 23.6, 8.2 per cent. (d) No, the guess that adds nothing. (e) −6.7 per cent of the cars.

</details>

But why this formula, and no other? In Appendix A Jaynes repeats Shannon's reason. There are three wishes. H shall change smoothly with the shares. For n equal possibilities it shall grow with n. And it must not matter in how many stages somebody tells you the news. His example for the third wish is

$$\begin{aligned} H(\tfrac12, \tfrac13, \tfrac16) &= H(\tfrac12, \tfrac12) \\[4pt] &\quad + \tfrac12\,H(\tfrac23, \tfrac13) \end{aligned}$$

First you hear "the first one, or one of the other two". Then, in half of the cases, you hear which of the two.

**18.** The three wishes leave only one formula.

- (a) Check the example with (2-3).
- (b) Nine equal keys lie in three drawers, 3, 4 and 2 of them. One key fits. Tell the news in two stages: first the drawer, then the key. For n equal possibilities H is ln n. Which equation follows for H(3/9, 4/9, 2/9)?
- (c) Do the same with N keys and drawers with $$n_1, n_2, \dots$$ of them. Show that (2-3) comes out.
- (d) Does 1 − Σp² fulfil the third wish? Use the example.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Left: ½ ln 2 + ⅓ ln 3 + ⅙ ln 6 = 0.3466 + 0.3662 + 0.2986 = 1.0114. Right: ln 2 = 0.6931, and H(⅔, ⅓) = 0.6365, of which half is 0.3183. Together 1.0114.

(b) In one stage: ln 9. In two stages: first H(3/9, 4/9, 2/9). Then, with the share 3/9, you still have to choose among 3 keys, with 4/9 among 4, with 2/9 among 2. So

$$\begin{aligned} \ln 9 &= H + \tfrac39\ln 3 \\[2pt] &\quad + \tfrac49\ln 4 + \tfrac29\ln 2 \end{aligned}$$

That gives H = 2.1972 − 1.1363 = 1.0609.

(c) With the shares $$p_i = n_i/N$$, and because they add up to 1,

$$\begin{aligned} H &= \ln N - \sum_i p_i \ln n_i \\[4pt] &= -\sum_i p_i\,(\ln n_i - \ln N) \\[4pt] &= -\sum_i p_i \ln p_i \end{aligned}$$

Every share that is a fraction can be made with keys, and for the others the first wish helps, smoothness. (That ln n is the only choice for n equal possibilities follows from the same wish: a choice among mn things is one among m and then one among n, so the value for mn is the sum of the two values. With "it grows with n" only the logarithm is left, up to the factor K.)

(d) (½, ⅓, ⅙): 1 − 0.3889 = 0.6111. In two stages 0.5 + ½ · 0.4444 = 0.7222. No. With squares it matters how the news is told.

**Check.** (b) directly with (2-3): ⅓ · 1.0986 + 4/9 · 0.8109 + 2/9 · 1.5041 = 0.3662 + 0.3604 + 0.3342 = 1.0608 ✓.

**Answer:** (a) 1.0114 on both sides. (b) H = ln 9 − (3 ln 3 + 4 ln 4 + 2 ln 2)/9 = 1.0609. (c) −Σp ln p. (d) No, 0.6111 against 0.7222.

</details>

Lagrange finds flat places. Is this flat place really the top? For the street there was a certificate from behind. Here is one too.

**19.** Let $$q_n = e^{-\lambda-\mu n}$$ be the shares of Problem 17 (c), and $$p_n$$ any other shares with the same mean F.

- (a) Show for all x > 0: ln x ≥ 1 − 1/x. (Lesson 9.11 has ln x ≤ x − 1.)
- (b) Conclude $$\sum_n p_n \ln(p_n/q_n) \ge 0$$. When is it 0?
- (c) Show that $$-\sum_n p_n \ln q_n$$ has the same value for *all* shares with the mean F, and find it.
- (d) Put the two together. What have you proved?
- (e) Now somebody has the wrong μ, so that the mean of the q is not F. What do they still prove?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Put 1/x into ln x ≤ x − 1: −ln x ≤ 1/x − 1. Change all signs, and the relation turns round.

(b) Each term is at least $$p_n(1 - q_n/p_n) = p_n - q_n$$, and the sum of these is 1 − 1 = 0. It is 0 only if every quotient is 1, so if both are the same. (If a $$p_n$$ is 0, its term is 0, and that is at least $$-q_n$$.)

(c) $$-\ln q_n = \lambda + \mu n$$, and so the sum is

$$\sum_n p_n(\lambda + \mu n) = \lambda + \mu F$$

Only the sum of the shares and their mean have come in. Both are given.

(d) From (b): $$-\sum p_n\ln p_n \le -\sum p_n \ln q_n = \lambda + \mu F$$. The left side is the entropy of the other shares. The right side is the entropy of q itself, because q also has the mean F. So *q has the largest entropy, and it is the only one that has*. No second derivatives, no edges to look at.

(e) (b) and (c) did not use that q has the mean F. So for *every* μ, with the λ that belongs to it, no shares with the mean F have more entropy than λ + μF. That is the view from behind again: every price gives a ceiling.

**Check.** For the bridge μ = −ln 0.3465 = 1.0599, and λ = ln Z with $$Z = r + r^2 + r^3 = 0.5082$$, so λ = −0.6770. λ + 1.4μ = 0.8069 ✓, the entropy of Problem 17. And (0.7, 0.2, 0.1) has less, 0.8018 ✓.

**Answer:** (a) Put 1/x into the known one. (b) Each term is at least p − q; only for p = q. (c) λ + μF. (d) q has the largest entropy, and no other shares have it. (e) A ceiling: H ≤ λ + μF for every μ.

</details>

## Part 11: Prices in the exponent

For the shares to add up to 1, $$e^{\lambda}$$ must be the sum

$$Z(\mu) = \sum_i e^{-\mu f(x_i)} \tag{2-7}$$

and λ = ln Z. (f is the thing whose average is known. For the cars f = n.) Physicists call Z the **partition function**. It looks like a mere factor, and everything is inside it.

**20.** What Z knows.

- (a) Show that the average is $$\langle f\rangle = -\tfrac{d}{d\mu}\ln Z$$.
- (b) Show that the second derivative of ln Z is the mean of f² minus the square of the mean of f. Calculate it for the bridge. Why does it follow that ln Z is convex?
- (c) The largest entropy for the mean F is S = ln Z + μF. Show: dS/dF = μ. Test it: with the mean 1.5 one gets r = 0.4343, μ = 0.8341 and S = 0.9012.
- (d) What is μ at the bridge if the mean is 2? And which sign does it have if the mean is 2.3?
- (e) In a gas f is the energy, and one knows from other experiments that 1/T is the entropy that one more joule brings (with the factor k of Boltzmann in the entropy). What then is μ?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) By the chain rule, with $$f_i$$ for $$f(x_i)$$:

$$\frac{d}{d\mu}\ln Z = \frac{1}{Z}\sum_i(-f_i)\,e^{-\mu f_i} = -\sum_i p_i f_i$$

(b) Once more, with the quotient rule:

$$\begin{aligned} \frac{d^2}{d\mu^2}\ln Z &= \frac{Z''}{Z} - \Big(\frac{Z'}{Z}\Big)^2 \\[4pt] &= \langle f^2\rangle - \langle f\rangle^2 \end{aligned}$$

That is the mean of the squared distances from the mean (lesson 5.3), so it is never negative. For the bridge: 0.6819 + 4 · 0.2363 + 9 · 0.0819 − 1.96 = 0.404. A function whose second derivative is never negative is convex.

(c) When F grows, μ changes too:

$$\frac{dS}{dF} = \Big(\frac{d\ln Z}{d\mu} + F\Big)\frac{d\mu}{dF} + \mu$$

The bracket is −F + F = 0. What is left is μ. *The multiplier is the price of the limit*, as in lesson 13.8, here in units of entropy for each person more. Test: S grows by 0.9012 − 0.8069 = 0.0943. The mean of the two prices, 0.947, times 0.1 is 0.0947.

(d) With the mean 2 the three shares can be equal, and equal shares have the largest entropy of all. So the limit costs nothing, and μ = 0. For 2.3 μ is negative: less of the mean would bring more entropy, and the shares now grow with n.

(e) μ is the entropy (without k) that one more joule brings, so μ = 1/(kT). This is the paper's (3-1). *Temperature is the price of energy, upside down.* If energy is scarce, one more joule opens many new possibilities. The price is high, and that is what we call cold.

**Check.** (a) with a small difference: ln Z at μ = 1.0599 is −0.6770. At μ = 1.0699 it is −0.6910. The difference divided by 0.01 is −1.40 ✓.

**Answer:** (a) The derivative of the exponential brings down −f. (b) 0.404; never negative. (c) 0.0943 against 0.0947. (d) 0; negative. (e) 1/(kT).

</details>

**21.** Two old friends.

- (a) In the model of the air from Stage 4 the pressure at the height h is $$101.3\,e^{-h/8{,}400}$$ kilopascals. Now forget all physics. Somebody only tells you that the molecules of the air have the mean height 8.4 kilometres, and that none is below the ground. What do you believe about their heights? What share of them is higher than Everest, 8.85 kilometres?
- (b) A measuring instrument has errors x of both signs, and you only know the mean of x². Which curve do you have to believe in? Find μ for the mean square σ².
- (c) In (a) equally long pieces of height counted as equally possible. What if somebody takes equal pieces of ln h? So what has gone into the answer apart from the mean?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) f = h, and the sum becomes an integral over all h ≥ 0: Z = 1/μ. The mean is −d ln Z/dμ = 1/μ, so 1/μ = 8.4 km. The share between h and h + dh is

$$\frac{1}{8.4}\,e^{-h/8.4}\,dh$$

*That is the formula of Stage 4.* It follows from the mean height alone. Above Everest is the share $$e^{-8.85/8.4} = 0.349$$. The pressure there is the weight of what is above, and it is indeed about a third of the pressure at the sea.

(b) f = x², so the density is $$e^{-\mu x^2}/Z$$. A bell. From lesson 13.13, Z = √(π/μ), so ln Z = ½ ln π − ½ ln μ, and the mean of x² is 1/(2μ). So μ = 1/(2σ²). *Whoever knows only the size of the errors must believe in the bell.* That is one of the two great reasons for it. The other comes in Stage 14.

(c) Then dh/h stands in the place of dh, and the curve would be $$e^{-\mu h}/h$$. Towards the ground it rises so steeply that its area has no end (lesson 10.10). So there is no answer at all, until somebody also says at which height to begin. With a beginning at 1 metre and the same mean, 64 per cent of the molecules would be in the lowest kilometre. With the curve of (a) it is 11 per cent. The largest entropy needs a list of possibilities that count as equal *before* anything is known. For dice and cars one hardly notices it. For lengths it is a decision. Jaynes knows it. The continuous case is "fundamentally more complicated", says a footnote on page 622, and "only the discrete case will be considered here". So (a) and (b) go one step further than his paper. In physics, he says, the laws of physics supply this list, "the enumeration of the different possible, mutually exclusive states", and nothing else.

**Check.** The share of the molecules below 8.4 km is 1 − 1/e = 63 per cent. More than half lie below the mean, because a few very high ones pull it up ✓.

**Answer:** (a) An exponential with the mean 8.4 km; 35 per cent. (b) The bell, with μ = 1/(2σ²). (c) The list of what counts as equally possible.

</details>

In 1962 Jaynes gave lectures, and there he plays with the same idea on a die. It has been thrown many times, and the average was not 3.5, "as we might expect from an honest die, but 4.5". What do you believe about the next throw?

**22.** First the wrong way that seems natural, then the walk downhill.

- (a) Let the shares rise in a straight line: $$P_n = (12n - 7)/210$$. Check the sum and the mean.
- (b) He remarks that "there is a limit to how high an average you can get with this linear variation". Find it.
- (c) Now the entropy. By Problem 19 (e) every μ gives a ceiling D(μ) = ln Z(μ) + 4.5μ. The *lowest* ceiling is the answer. What is the slope of D? What is its second derivative? So what does the landscape D look like?
- (d) Look for the lowest place with Newton, from μ = 0. One step by hand. Two more steps give μ = −0.3710.
- (e) Calculate the six shares.
- (f) Three papers in one problem: what in (c) and (d) is Cauchy's, what is Cortes and Vapnik's, what is Jaynes's?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Σ(12n − 7) = 12 · 21 − 42 = 210 ✓. Σn(12n − 7) = 12 · 91 − 7 · 21 = 945, and 945/210 = 4.5 ✓.

(b) A straight line with the sum 1 and the mean F is

$$P_n = \tfrac16 + \frac{F - 3.5}{17.5}\,(n - 3.5)$$

because Σ(n − 3.5)² = 17.5. P₁ = 0 for (F − 3.5)/7 = 1/6, so F = 3.5 + 7/6 = 4.67. For a higher mean P₁ is negative. (These are again the smallest squares of Problem 17 (e).)

(c) D′(μ) = 4.5 − ⟨n⟩, *the wanted mean minus the mean of the model*. D″ is the mean of the squared distances from the mean, and that is positive. So D is convex. It has one valley, and no trap.

(d) At μ = 0 all shares are equal, with the mean 3.5 and the mean square distance 35/12 = 2.917. Newton for D′ = 0:

$$\mu = 0 - \frac{4.5 - 3.5}{2.917} = -0.343$$

There the mean is 4.434, still too low. Then −0.3706, then −0.3710.

(e) $$e^{0.3710} = 1.4492$$, and its powers are 1.449, 2.100, 3.043, 4.411, 6.392 and 9.263, with the sum Z = 26.66. The shares are 5.4, 7.9, 11.4, 16.5, 24.0 and 34.7 per cent.

(f) Going downhill step by step, with Newton at the end, is Cauchy's. That the prices have a landscape of their own, whose lowest ceiling meets the highest floor, is the second problem of Cortes and Vapnik. Jaynes has said *what* is to be made large, and why.

{% include figure.html name="lab13-die" caption="A die with the mean 4.5. Bars: the shares with the largest entropy. Dots: the straight line, which gives the same mean and claims more." %}

**Check.** 0.054 + 2 · 0.079 + 3 · 0.114 + 4 · 0.165 + 5 · 0.240 + 6 · 0.347 = 4.50 ✓. And D there is ln 26.66 − 4.5 · 0.3710 = 1.6137, the entropy of these shares. The straight line has 1.5953, a little less ✓.

**Answer:** (a) 1 and 4.5. (b) 4.67. (c) 4.5 − ⟨n⟩; positive; one valley. (d) −0.343. (e) 5.4, 7.9, 11.4, 16.5, 24.0, 34.7 per cent. (f) The walk, the second landscape, the aim.

</details>

## Part 12: A sign, and why so little knowledge is enough

In physics the paper needs more than one average: the energy E and also the numbers $$n_1, n_2, \dots$$ of the molecules of each kind. Each gets its multiplier. With the energy goes β = 1/(kT). With the numbers go $$\lambda_1, \lambda_2, \dots$$, and "the chemical potentials" are

$$\mu_i = -kT\lambda_i \tag{3-6}$$

Two lines later the paper says, for the function $$F = -kT\ln Z$$,

$$\langle n_i\rangle = \frac{\partial F}{\partial\mu_i} \tag{3-7}$$

$$\begin{aligned} F = {} & \langle E\rangle - TS \\[4pt] & + \mu_1\langle n_1\rangle + \mu_2\langle n_2\rangle + \dots \end{aligned}\tag{3-8}$$

**23.** One of these three lines does not fit the others.

- (a) The largest entropy is S = k(ln Z + β⟨E⟩ + $$\lambda_1\langle n_1\rangle$$ + …). Multiply by T and solve for −kT ln Z. What stands in front of $$\langle n_1\rangle$$?
- (b) Test (3-7) with $$\langle n_i\rangle = -\partial\ln Z/\partial\lambda_i$$, once for $$\mu_i = -kT\lambda_i$$ and once for $$\mu_i = +kT\lambda_i$$.
- (c) Name the two ways to repair it. Which one would you choose?
- (d) By which quick test could a reader notice it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) TS = kT ln Z + ⟨E⟩ + kT$$\lambda_1\langle n_1\rangle$$ + …, because kTβ = 1. So

$$\begin{aligned} -kT\ln Z = {} & \langle E\rangle - TS \\[4pt] & + kT\lambda_1\langle n_1\rangle + \dots \end{aligned}$$

Compare with (3-8): in front of $$\langle n_1\rangle$$ stands +kT$$\lambda_1$$, and the paper calls it $$\mu_1$$.

(b) By the chain rule ∂F/∂$$\mu_i$$ = −kT · ∂ln Z/∂$$\lambda_i$$ · d$$\lambda_i$$/d$$\mu_i$$ = kT⟨$$n_i$$⟩ · d$$\lambda_i$$/d$$\mu_i$$. With the plus sign the last factor is 1/(kT), and (3-7) is right. With the minus sign of (3-6) it is −1/(kT), and ⟨$$n_i$$⟩ comes out negative.

(c) Either (3-6) gets a plus. Then all three lines fit. Or (3-6) keeps its minus, and (3-7) and (3-8) both get one. The second way is the usual one in physics: then μ is the energy that one more molecule brings, and in F stands E − TS − μn. Two signs instead of one, but the reader finds the same μ in other books.

(d) A number of molecules can't be negative. Take the simplest case, one kind, and ask of each line whether ⟨n⟩ is positive. *A sign can be tested without understanding the whole theory.*

**Check.** One kind of molecule, n = 0 or 1, no energy, kT = 1: Z = 1 + $$e^{-\lambda}$$, F = −ln Z, and ⟨n⟩ = $$e^{-\lambda}$$/Z. dF/dλ = $$e^{-\lambda}$$/Z, which is +⟨n⟩. So μ = +λ makes (3-7) right ✓.

**Answer:** (a) +kTλ₁. (b) Right with the plus, −⟨n⟩ with the minus. (c) One plus in (3-6), or a minus in both others; the second is usual. (d) A number of molecules must be positive.

</details>

One question is left, and it is the deepest. How can a method that is about *not knowing* predict the pressure in a bottle to six digits? The paper gives a small model. Let the possible values of x lie more and more densely, so that near x there are xⁿ of them on each piece of the same length.

**24.** The mean ⟨x⟩ is known.

- (a) Show that $$Z = n!/\mu^{n+1}$$ (up to a factor that does not matter), and find the mean.
- (b) Find the mean square distance from the mean, and show that it is $$\langle x\rangle^2/(n+1)$$. This is the paper's (3-12).
- (c) How large is the typical distance from the mean, in per cent of the mean, for n = 0, n = 99, and n = 10²³?
- (d) So what is the answer to the question?
- (e) For the cars on the bridge, the mean says little about the next car. What is different?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Z is the integral of $$x^n e^{-\mu x}$$ from 0 to ∞. Substitute s = μx, and it is $$1/\mu^{n+1}$$ times the integral of $$s^n e^{-s}$$, which is n! (lesson 10.14). ln Z = ln n! − (n + 1) ln μ, and minus the derivative is ⟨x⟩ = (n + 1)/μ.

(b) The second derivative of ln Z is (n + 1)/μ². With μ = (n + 1)/⟨x⟩ this is ⟨x⟩²/(n + 1).

(c) The square root of 1/(n + 1): 100 per cent, 10 per cent, and 3 · 10⁻¹² of the mean, so 0.0000000003 per cent.

(d) Two things pull against each other. The number of possibilities, xⁿ, grows extremely fast with x. The share of each single one, $$e^{-\mu x}$$, falls extremely fast. A little below the mean there are far too few possibilities, a little above it each of them counts for far too little. Only in a narrow place is the product large. Already for n = 99 the curve is 19,000 times lower at one and a half times the mean than at the mean. In a gas n is about as large as the number of the molecules. Whoever then chooses the most careful belief believes, with near certainty, in one value. *The certainty does not come from what you know about the molecules. It comes from their number.* Jaynes writes that the results "approach practical certainty because of the way the *possible* values of x are distributed".

(e) There are three possibilities, and all of them are far apart. For *one* car the entropy method stays what it is, an honest shrug. The paper says it like this: "the theory makes definite predictions as to experimental behavior only when, and to the extent that, it leads to sharp distributions." For the total number of people in ten thousand cars it would again be very sharp.

**Check.** n = 0 is Problem 21 (a): the mean 1/μ and the mean square distance 1/μ² ✓.

**Answer:** (a) (n + 1)/μ. (b) ⟨x⟩²/(n + 1). (c) 100 per cent, 10 per cent, 3 · 10⁻¹² of the mean. (d) The number of the possibilities makes the peak sharp. (e) Three possibilities, far apart.

</details>

**25.** The last problem is the most useful one. Three people bring you their results. In each case the calculation is right. What do you ask?

- (a) "My phone measures its distance to three masts, and there are errors in it. My program walks downhill on the sum of the squares and says that I am in the middle of the lake. The sum there is 40,000 square metres."
- (b) "I have photographs of 200 mushrooms from the forest behind my house, and a person who knows them has marked each as edible or poisonous. My machine has found the widest street, and all 200 are right. Now I am on holiday in another country."
- (c) "The damage that an insurance pays has a mean of 2,000 euros. I know nothing else, so I take the curve with the largest entropy. A damage above 40,000 euros comes once in 485 million cases. We don't need to put money aside for it."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 40,000 square metres for three distances: each is wrong by about √(40,000/3) = 115 metres. Is that the usual error of the phone? If it measures to ten metres, this is no solution. Then two questions of Part 3 follow. Has the walk ended in a trap? Start it again from other places. And are all three equations equally trustworthy (Problem 2)? One distance that bounced off a hillside can pull the place into the lake.

(b) Three questions. How many support vectors are there? With 80 of 200, the bound (5) says no more than 40 per cent. Do the new mushrooms come from the same source? They don't, and that ends every guarantee. And do both mistakes cost the same? The street treats them alike. To throw away an edible mushroom is a pity, to eat a poisonous one can be the end. One can give the two sides different prices C, or simply not eat.

(c) $$e^{-20}$$ = 2 · 10⁻⁹, so the calculation is right. But "I know nothing else" is not true. Everybody knows that there are great fires and floods, and that a few cases make up a large part of all damage. That is knowledge, and it has not been put in. *The largest entropy is honest only about what it has been told.* The exponential curve is what somebody must believe who has never heard of a fire.

**Check.** 485 million times 2.06 · 10⁻⁹ is 1.0 ✓.

**Answer:** (a) Compare 115 metres with the error of the phone, try other starts, look for the one bad distance. (b) Support vectors, another forest, unequal costs. (c) The knowledge about rare great damages is missing.

</details>

## What became of the three papers

**Cauchy** promised to return to the subject "with more details … in a forthcoming Memoir". It does not seem to exist. As long as people calculated by hand, a method with so many small steps was of little use, and Newton's method was quicker. A computer does not mind small steps. Today the walk against the gradient drives most of the learning machines that you read about. The landscape there has billions of letters instead of six, and nobody can wait for rule (5). A small fixed θ and a gradient from a few examples are enough. And the question of Part 3, whether the walk gets stuck, is discussed as eagerly as ever.

**The support vectors** were one of the most successful methods for telling things apart for about fifteen years, in post offices, in medicine and in the reading of texts. The machine of this paper made 1.1 per cent errors on the large collection of digits, and it knew nothing at all about pictures. The authors quote the remark that it would do just as well if the pixels were mixed up by a fixed rule. This is praise and warning in one. Networks that *use* where a pixel stands, with many layers and much more data, have taken over the pictures since then. For small collections, and for lists of measurements instead of pictures, the widest street is still a good first try.

**The largest entropy** has gone its own way. The rule $$e^{-\lambda-\mu f}$$ with several f at once is what the last layer of a network does when it turns numbers into shares (lesson 13.10 calculated its gradient: "share minus truth"; in Problem 22 it was the wanted mean minus the believed one, turned round because μ has a minus in the exponent). Biologists use it to guess where an animal lives from the few places where somebody has seen it. The dispute whether a probability is a frequency or a state of knowledge, about which Jaynes argued for decades, is not over. You will get your own opinion in Stage 14.

## What to take from this lab

- **Make a landscape from your equations, and choose the units first.** The loudest equation leads the walk.
- **A promise below zero is no promise.** A sum of squares can't be negative. You see at once that the straight line of (3) is not true so far out. The step can still be good, as Newton's is, but only a calculation can tell.
- **Smaller and smaller is not yet small.** A sequence that falls and has a floor has a limit. Whether this limit is the bottom is another question.
- **Look at what is left over.** Compare it with the error of your measurements, and you can tell a trap from an answer.
- **Look for the second side.** A list of prices proves that nobody can do better, without trying anything else.
- **The price list is a reading list.** The cases with the highest prices are the rarest ones or the wrong ones. Look at them with your own eyes.
- **Test every "maximize" and "minimize" with a silly candidate.** Words get exchanged more easily than formulas.
- **"99.5 per cent correct" needs a neighbour.** What does a machine achieve that always says "no"?
- **Believe what you know, and nothing more.** But then put in *everything* that you know. An honest method can't make up for knowledge that you have kept back.
- **A sign can be tested on the smallest case.** One molecule was enough for page 624.

## Read the original

Cauchy's three pages are free on the internet, in the Comptes rendus of 1847 and in his collected works. There is an English translation by Richard Pulskamp. Read the last paragraph too, about the star. It explains why somebody would want such a method when there are no computers.

"Support-Vector Networks" is long, and you know its heart already. Read pages 273 to 283 and then Appendix A, with your corrections: *minimize* on page 293, *maximize* on page 295, and (44) in the place of (43) on page 292, where the two sides have to press equally. Then look at the photographs of the digits that the machine got wrong, on pages 289 and 290. How many can you read?

Jaynes writes better than most. Sections 1 and 2 of the paper need nothing that you have not done here, and Section 4 on "subjective" and "objective" can be read like an essay. Leave out the examples from quantum physics at the first reading.

## In code

Optional. Nothing later depends on it.

The program repeats all three papers. It walks with Cauchy's rules and with Newton. Then it looks for the prices of the digits, always two at a time, so that both sides stay equal. This is how such machines have been taught since 1998. It does so for the six digits, and for the lamp with K instead of the dot product. At the end it finds the shares for the bridge and for the die.

```python
"""A walk downhill, the widest street, and the most careful belief."""
import math
from itertools import permutations


# ---- Cauchy 1847: x² + y = 3 and x + y² = 5
def parts(x, y):
    return x * x + y - 3, x + y * y - 5


def height(x, y):
    return sum(v * v for v in parts(x, y))


def downhill(x, y, steps, best):
    """Rule (5) if best is true, else rule (6)."""
    heights = [height(x, y)]
    for _ in range(steps):
        v, w = parts(x, y)
        gx, gy = 4 * x * v + 2 * w, 2 * v + 4 * y * w
        t = heights[-1] / (gx * gx + gy * gy)
        if best:                       # squeeze the lowest place on the line
            low, high = 0.0, 4 * t
            for _ in range(100):
                a, b = low + (high - low) / 3, high - (high - low) / 3
                if height(x - a * gx, y - a * gy) < height(
                        x - b * gx, y - b * gy):
                    high = b
                else:
                    low = a
            t = low
        x, y = x - t * gx, y - t * gy
        heights.append(height(x, y))
    return heights


def newton(x, y, steps):
    heights = [height(x, y)]
    for _ in range(steps):
        v, w = parts(x, y)
        det = 4 * x * y - 1
        x, y = x - (2 * y * v - w) / det, y - (2 * x * w - v) / det
        heights.append(height(x, y))
    return heights


# ---- Cortes and Vapnik 1995: the prices of the patterns
def plain(u, v):
    return sum(a * b for a, b in zip(u, v))


def squared(u, v):
    return (plain(u, v) + 1) ** 2


def street(points, labels, kernel=plain, limit=math.inf, rounds=2000):
    """Change two prices at a time, so that both sides stay equal."""
    n = len(points)
    k = [[kernel(p, q) for q in points] for p in points]
    price = [0.0] * n

    def f(i):
        return sum(price[j] * labels[j] * k[i][j] for j in range(n))

    for _ in range(rounds):
        for i, j in permutations(range(n), 2):
            bend = k[i][i] + k[j][j] - 2 * k[i][j]
            if bend == 0:
                continue
            t = (labels[i] - f(i) - labels[j] + f(j)) / bend
            for m, sign in ((i, labels[i]), (j, -labels[j])):
                room = limit - price[m] if t * sign > 0 else price[m]
                t = math.copysign(min(abs(t), room), t)
            price[i] += t * labels[i]
            price[j] -= t * labels[j]
    size = sum(price[i] * labels[i] * f(i) for i in range(n))
    low, high = -math.inf, math.inf    # with b = labels[i] - f(i), the
    for i in range(n):                 # pattern i stands on its edge
        edge, up = labels[i] - f(i), labels[i] > 0
        if price[i] < limit - 1e-9:    # it does not trespass
            low, high = (max(low, edge), high) if up else (
                low, min(high, edge))
        if price[i] > 1e-9:            # it is not behind its edge
            low, high = (low, min(high, edge)) if up else (
                max(low, edge), high)
    return price, (low + high) / 2, 2 / math.sqrt(size)


# ---- Jaynes 1957: the largest entropy for a given mean
def careful(values, mean):
    mu = 0.0
    for _ in range(50):                # Newton on ln Z + mu * mean
        e = [math.exp(-mu * v) for v in values]
        share = [x / sum(e) for x in e]
        now = sum(p * v for p, v in zip(share, values))
        spread = sum(p * v * v for p, v in zip(share, values)) - now**2
        mu += (now - mean) / spread
    return mu, share


if __name__ == "__main__":
    for name, row in (("rule (6)", downhill(1, 1, 5, False)),
                      ("rule (5)", downhill(1, 1, 5, True)),
                      ("Newton  ", newton(1.3, 1.5, 3))):
        print(name, "  ".join("%.1e" % u for u in row))

    digits = [(1, 3), (3, 1), (1, 1), (4, 4), (6, 3), (5, 6)]
    price, b, width = street(digits, [-1, -1, -1, 1, 1, 1])
    print("digits: prices", " ".join("%.3f" % p for p in price),
          " b = %.2f  width %.3f" % (b, width))

    lamp = [(1, 1), (-1, -1), (1, -1), (-1, 1)]
    price, b, width = street(lamp, [1, 1, -1, -1], squared)
    print("lamp:   prices", " ".join("%.3f" % p for p in price),
          " b = %.2f  width %.3f" % (abs(b), width))

    for name, values, mean in (("bridge", (1, 2, 3), 1.4),
                               ("die", range(1, 7), 4.5)):
        mu, share = careful(values, mean)
        print("%-7s mu = %.4f " % (name + ":", mu),
              " ".join("%.1f" % (100 * p) for p in share))
```

It prints:

```text
rule (6) 1.0e+01  2.3e+00  7.9e-01  2.2e-01  7.3e-02  3.7e-02
rule (5) 1.0e+01  1.3e+00  8.7e-03  1.7e-03  3.5e-04  7.5e-05
Newton   2.1e+00  1.2e-01  4.2e-05  1.2e-11
digits: prices 0.125 0.125 0.000 0.250 0.000 0.000  b = -3.00  width 2.828
lamp:   prices 0.125 0.125 0.125 0.125  b = 0.00  width 2.828
bridge: mu = 1.0599  68.2 23.6 8.2
die:    mu = -0.3710  5.4 7.9 11.4 16.5 24.0 34.7
```

**Your turn.** Give the prices an upper limit C, and teach the machine the digits of Problem 13: ones at 0, 1 and 4, sevens at 5, 5 and 6. Try C = 0.25, 0.75, 1.5 and 4. Compare the width with 2/C. How is the digit at 4 read?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
ink = [(0,), (1,), (4,), (5,), (5,), (6,)]
label = [-1, -1, -1, 1, 1, 1]
for limit in (0.25, 0.75, 1.5, 4):
    price, b, width = street(ink, label, limit=limit)
    w = sum(p * y * x[0] for p, y, x in zip(price, label, ink))
    says = "seven" if 4 * w + b > 0 else "one"
    print("C = %.2f  width %.2f  price of the 4: %.2f  read as a %s"
          % (limit, width, price[2], says))
```

It prints:

```text
C = 0.25  width 4.00  price of the 4: 0.25  read as a seven
C = 0.75  width 2.67  price of the 4: 0.75  read as a seven
C = 1.50  width 1.33  price of the 4: 1.50  read as a one
C = 4.00  width 1.00  price of the 4: 2.00  read as a one
```

The width is 4 for the smallest C, then 2.67 and 1.33, which is 2/C, and 1 for the largest. As long as the digit at 4 trespasses, its price is C. With C = 4 nobody trespasses any more, and the price stops at 2. For C = 0.75 the digit at 4 is read as a seven, for C = 1.5 as a one. The machine has not become cleverer in between. You have only told it how much you believe a single digit.

</details>
