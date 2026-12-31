---
title: "Reading a Formula Aloud"
description: "How to turn a line of symbols into a sentence and then into steps: find the verb, name every letter, tell a label from an operation, unroll a sum sign, and use the verbs 'proportional to' and 'about equal'. Afterwards no mark in a formula is skipped."
level: Beginner
time: 100 min
math: true
prereqs:
  - /math/algebra-refresher/expressions/
  - /math/algebra-refresher/units-estimates-and-checks/
next:
  - /math/reading-and-reasoning/sets-and-intervals/
---

## The problem

You inspect steel rods that should be 20 mm thick. The customer's quality sheet has one line that decides whether a batch is accepted:

> A batch passes if $$s \le 0.25$$ mm, where
>
> $$s = \sqrt{\frac{1}{n-1}\sum_{i=1}^{n}\left(x_i - \bar{x}\right)^2}$$
>
> and $$x_1, \dots, x_n$$ are the diameters of n sample rods and $$\bar{x}$$ is their mean.

You measure five rods: 20.1, 19.8, 20.4, 20.0 and 19.7 mm.

A colleague glances at the line and says: "That is the spread. It is how far the rods are from the average, on average." The average is 20.0. The distances from it are 0.1, 0.2, 0.4, 0 and 0.3, and their average is 0.2. Pass.

A second colleague looks longer: "There are squares in it, and a root. Square the distances, average them, take the root." That gives 0.245. Pass again.

```text
"average distance from the mean"            0.200 mm   pass
"squares, averaged over the 5 rods, root"   0.245 mm   pass
the line as it is written                   0.274 mm   fail
```

The line as written rejects the batch. Both colleagues had the idea of the formula, and both skipped a mark. The first skipped the square and the root. The second read $$n - 1$$ as n. The customer will compute what the sheet says.

**How do you read a line of symbols so that no mark is skipped, and the line turns into steps that you can carry out?**

## Building the idea

### Step 1: A formula is a sentence, so find its verb

Read the line aloud, slowly:

> s **equals** the square root of: one over n minus one, times the sum, for i from 1 to n, of x-i minus x-bar, squared.

That is a sentence. It has a subject (s), a verb (equals) and a long object. Every formula has a verb, and the verb says what kind of claim is made. Find it first.

One warning before you go on. Speech has no brackets, and brackets matter. "One over n minus one" could be $$\frac{1}{n-1}$$ or $$\frac{1}{n} - 1$$. Say the grouping as well: "one over **the quantity** n minus one", and "the quantity x-i minus x-bar, **all squared**".

| Mark | Say | What it claims |
| --- | --- | --- |
| $$=$$ | equals, is | both sides are the same number |
| $$\neq$$ | is not equal to | they are different numbers |
| $$\coloneqq$$ or $$\equiv$$ | is defined as | the left side is a new name for the right side |
| $$\approx$$ | is about | the sides differ by an amount that does not matter here |
| $$\propto$$ | is proportional to | one side is a fixed multiple of the other |
| $$<,\ \le,\ >,\ \ge$$ | is less than, is at most, ... | the order of the two sides, as in [lesson 1.5](/math/algebra-refresher/inequalities-and-absolute-value/) |
| $$\ll,\ \gg$$ | is much less than, much greater than | one side is so small that it can be ignored next to the other |
| $$\to$$ | tends to, goes to | one side comes as close to the other as you like (Stage 8) |

The plain sign = does three different jobs, and the words around it tell you which. In "$$3x + 2 = 11$$, solve for x" it asks a question. In "$$(a + b)^2 = a^2 + 2ab + b^2$$" it states a fact that holds for all numbers. In "let $$E = \frac{1}{2}mv^2$$" it introduces a name. Authors who want to be clear write the third as $$\coloneqq$$.

### Step 2: Letters are names

A letter stands for a quantity. Mathematics needs more names than the alphabet has, so it also uses the Greek alphabet. You do not have to learn Greek. You have to be able to say the letter, because a mark that you cannot say is a mark that you skip.

| Letter | Name | Often used for |
| --- | --- | --- |
| $$\alpha,\ \beta,\ \gamma$$ | alpha, beta, gamma | angles, and constants that the author chooses |
| $$\delta,\ \Delta$$ | delta, capital delta | a small amount, and "the change in" |
| $$\varepsilon$$ | epsilon | a very small positive number, an error |
| $$\eta$$ | eta | an efficiency, a step size |
| $$\theta$$ | theta | an angle, the parameters of a model |
| $$\lambda$$ | lambda | a wavelength, a rate |
| $$\mu$$ | mu | a mean, and the prefix "micro" |
| $$\pi,\ \Pi$$ | pi, capital pi | 3.14159..., and "multiply all of these" |
| $$\rho$$ | rho | a density |
| $$\sigma,\ \Sigma$$ | sigma, capital sigma | a spread, and "add all of these" |
| $$\tau$$ | tau | a length of time |
| $$\varphi$$ | phi | an angle, a phase |
| $$\omega,\ \Omega$$ | omega, capital omega | how fast something turns, and the unit ohm |

<details class="check" markdown="1">
<summary>The whole Greek alphabet, for looking up</summary>

| Small | Capital | Name | Small | Capital | Name |
| --- | --- | --- | --- | --- | --- |
| $$\alpha$$ | A | alpha | $$\nu$$ | N | nu |
| $$\beta$$ | B | beta | $$\xi$$ | $$\Xi$$ | xi |
| $$\gamma$$ | $$\Gamma$$ | gamma | o | O | omicron |
| $$\delta$$ | $$\Delta$$ | delta | $$\pi$$ | $$\Pi$$ | pi |
| $$\varepsilon$$ | E | epsilon | $$\rho$$ | P | rho |
| $$\zeta$$ | Z | zeta | $$\sigma$$ | $$\Sigma$$ | sigma |
| $$\eta$$ | H | eta | $$\tau$$ | T | tau |
| $$\theta$$ | $$\Theta$$ | theta | $$\upsilon$$ | $$\Upsilon$$ | upsilon |
| $$\iota$$ | I | iota | $$\varphi$$ | $$\Phi$$ | phi |
| $$\kappa$$ | K | kappa | $$\chi$$ | X | chi |
| $$\lambda$$ | $$\Lambda$$ | lambda | $$\psi$$ | $$\Psi$$ | psi |
| $$\mu$$ | M | mu | $$\omega$$ | $$\Omega$$ | omega |

Three of them are easy to mistake for Latin letters: $$\nu$$ (nu) for v, $$\rho$$ (rho) for p, and $$\chi$$ (chi) for x.

</details>

Four facts about letters save a great deal of confusion.

1. **A letter has no meaning of its own.** The text must give it one, usually in a clause that starts with "where" or "let". The column "often used for" above lists habits. Habits are not rules. Almost the only letter with a fixed meaning is $$\pi$$.
2. **Capital and small are different letters.** n and N, t and T, $$\delta$$ and $$\Delta$$ can stand for unrelated things in one and the same line.
3. **Within one argument a letter keeps its meaning. Between two texts it need not.** One book's p is a pressure and the next book's p is a probability. Even within one text a letter can be used again for something new in another section. On this page k is a counter in one place and a constant in another.
4. **Some habits are strong.** i, j, k, m and n count things and are whole numbers. x, y and z are unknowns. t is a time. $$\varepsilon$$ and $$\delta$$ are small. Careful authors tell you when they break one of these habits. Not all authors are careful, and m is a mass at least as often as it is a count. So a habit is a first guess, and the "where" clause decides.

### Step 3: Decorations say "which one", and only the superscript calculates

Small marks sit around a letter. Each has a job.

| Written | Say | Its job |
| --- | --- | --- |
| $$x_1,\ x_2,\ x_i$$ | x one, x two, x i | a **subscript** is a label: which x. $$x_2$$ is the second of several x's |
| $$v_{\max},\ T_{\text{room}}$$ | v max, T room | a subscript made of a word is also a label |
| $$a_{n+1}$$ | a n plus one | a label that you compute: the one after $$a_n$$ |
| $$x^2,\ 2^{n+1}$$ | x squared, two to the n plus one | a **superscript** is a power, as in [lesson 1.2](/math/algebra-refresher/powers-roots-scientific-notation/) |
| $$x^{(2)},\ T^{*},\ x'$$ | x upper two, T star, x prime | not powers: labels in the upper position, for "another version of this quantity" |
| $$\bar{x}$$ | x bar | usually the mean of the x's |
| $$\hat{x}$$ | x hat | usually an estimate or a prediction of x |
| $$\tilde{x}$$ | x tilde | a changed or adjusted version of x |
| $$\Delta x$$ | delta x | the change in x. One symbol written with two characters. It is not $$\Delta$$ times x |

The rule of thumb: **a subscript never calculates, a superscript usually does.** $$x_2$$ has nothing to do with $$2x$$ or $$x^2$$. It is a name, like "the second rod". When a superscript is meant as a label, authors warn you with brackets, as in $$x^{(2)}$$, or use a mark that cannot be a number, such as a star or a prime.

Both positions can be filled at once. $$x_2^3$$ is the cube of the quantity called $$x_2$$. If $$x_2 = 5$$, it is 125.

### Step 4: A letter followed by a bracket may be a function

$$a(b + c)$$ means a times the bracket. But a line such as $$f(x) = x^2 + 1$$ defines f as a rule: put a number in, get a number out. Then $$f(3)$$ is read "f of 3" and equals 10. It is not f times 3. You tell the two apart from the text: f was introduced as a function, or defined by a rule, and a was introduced as a number. Stage 3 is about functions.

Some rules have names with several letters, set in upright type: $$\max$$, $$\min$$, $$\log$$, $$\sin$$, $$\exp$$. The three letters are one name. $$\max(3, 7)$$ is the larger of the two, 7. $$\min(3, 7)$$ is the smaller, 3. Papers in computing go further and use whole words as names, such as $$step\_num$$. That is one quantity, and not a product of letters.

### Step 5: The small words

The words between the formulas carry as much as the symbols.

| Words | What they do |
| --- | --- |
| let x be ..., write x for ..., denote by x ... | introduce a name |
| where x is ... | explains, after the formula, what its letters are. Read this clause **first** |
| given x, for a given x | x is known and stays fixed |
| such that, with, satisfying | a condition that the thing just named must meet |
| for $$i = 1, \dots, n$$ | the line holds once for each of these values of i |
| $$x_1, \dots, x_n$$ | the three dots mean "carry on in the same way": n quantities, the first called $$x_1$$ and the last $$x_n$$ |
| respectively | in the same order: "a and b are 2 and 3, respectively" means $$a = 2$$, $$b = 3$$ |
| i.e. | that is: the same thing said again |
| e.g. | for example: one case out of several |

### Step 6: The sum sign is a loop

$$\Sigma$$ is a capital sigma, the Greek S, for "sum". It saves writing a long addition.

$$\sum_{i=1}^{4} i^2 \;=\; 1^2 + 2^2 + 3^2 + 4^2 \;=\; 30$$

Read it: "the sum, for i from 1 to 4, of i squared". Carry it out as a loop:

1. Set i to the value below the sign.
2. Work out the expression to the right of the sign for this i. Write the result down.
3. Raise i by one. If it is not above the value on top of the sign, go back to 2.
4. Add everything that you wrote down.

The letter i lives only inside the sum. It is a counter. Outside the sum it has no value, and any other letter does the same job: $$\sum_{k=1}^{4} k^2$$ is the same number, 30.

How far does the sign reach? As far as the term that follows it, up to the next plus or minus that is not inside a bracket. So $$\sum_{i=1}^{3} x_i^2$$ squares each x first and then adds. To square the total you must write the bracket: $$\left(\sum_{i=1}^{3} x_i\right)^2$$. For the numbers 1, 2, 3 the first is 14 and the second is 36.

A capital pi does the same with multiplication: $$\prod_{k=1}^{4} k = 1 \times 2 \times 3 \times 4 = 24$$. Lesson 5.1, in Stage 5, does algebra with both signs. Here you only need to unroll them.

### Step 7: The whole line, from the inside out

Now the quality sheet can be read completely.

{% include figure.html name="reading-formula-anatomy" caption="Every mark is an instruction. Two are labels (the i below x, and the bar), one is a loop, and three calculate." %}

Read the "where" clause first: the $$x_i$$ are the diameters, n is how many there are, $$\bar{x}$$ is their mean. Then work from the innermost bracket outwards, and keep a table. Here $$n = 5$$ and $$\bar{x} = 20.0$$.

| i | $$x_i$$ | $$x_i - \bar{x}$$ | $$(x_i - \bar{x})^2$$ |
| --- | --- | --- | --- |
| 1 | 20.1 | 0.1 | 0.01 |
| 2 | 19.8 | −0.2 | 0.04 |
| 3 | 20.4 | 0.4 | 0.16 |
| 4 | 20.0 | 0.0 | 0.00 |
| 5 | 19.7 | −0.3 | 0.09 |
| | | sum | 0.30 |

The sum sign has done its work: 0.30. Next comes the factor in front, one over $$n - 1$$, which is one quarter: 0.075. Last comes the root, which covers everything under its bar:

$$s = \sqrt{0.075} \approx 0.274 \text{ mm}$$

That is above 0.25, so the batch fails. Dividing by 5 instead of 4 gives $$\sqrt{0.06} \approx 0.245$$, the second colleague's number.

Why the sheet divides by $$n - 1$$ and not by n is a question for Stage 14. To read a line you do not need to know why it is the way it is. You need to do what it says.

### Step 8: Two verbs that say less than "equals"

**Proportional to.** $$y \propto x$$ means: there is a fixed number k with $$y = kx$$. The line does not tell you k. It tells you how y answers when x changes: double x and y doubles, take a third of x and y becomes a third.

The right side can be any expression. $$y \propto x^2$$ means $$y = kx^2$$: double x, and y becomes four times as large. $$y \propto \frac{1}{x^2}$$ means $$y = \frac{k}{x^2}$$: double x, and y drops to a quarter.

{% include figure.html name="reading-inverse-square" caption="Light from a small lamp spreads out. At twice the distance the same light covers four times the area, so each square gets a quarter of it: brightness is proportional to one over the distance squared." %}

A proportionality answers every question of the form "how many times as much?" without knowing k, because k cancels:

$$\frac{y_{\text{new}}}{y_{\text{old}}} = \frac{k\,x_{\text{new}}^2}{k\,x_{\text{old}}^2} = \left(\frac{x_{\text{new}}}{x_{\text{old}}}\right)^2$$

In general: **if y is proportional to the p-th power of x, and x is multiplied by c, then y is multiplied by c to the power p.**

**About equal.** $$x \approx y$$ says that the two differ by an amount that does not matter for the purpose at hand. It always leaves a question open: how close? $$\pi \approx 3.14$$ is off by 0.05%. $$\pi \approx 3$$ is off by 4.5%, which is fine for a rough estimate and useless for a gear. When you meet $$\approx$$, look for the sentence that says how good the approximation is and when it holds. It often contains $$\ll$$, as in "for $$x \ll 1$$".

## Why it works

Formulas were not always written in symbols. Until about 500 years ago, algebra was written in full sentences, and "is equal to" appeared in words on every line. In 1557 Robert Recorde had enough of it. In his book *The Whetstone of Witte* he proposed a pair of parallel lines of one length,

> bicause noe .2. thynges, can be moare equalle.

The equals sign is an abbreviation, invented to avoid writing three words again and again. So is every other mark: the plus sign, the raised 2 for "times itself", the $$\Sigma$$ for "add all of these". A formula is a sentence in shorthand. That is why reading aloud works, as long as you say the grouping too: it undoes the shorthand.

Shorthand needs rules for what belongs together, or the sentence could be read in several ways. There are few of them.

- The order of operations from [lesson 1.3](/math/algebra-refresher/expressions/): brackets, then powers, then multiplication and division, then addition and subtraction.
- **A bar is a bracket.** Everything under a root's bar belongs to the root. Everything above a fraction bar is one group, and everything below it is another.
- A sum sign reaches to the end of the term after it.
- A decoration belongs to the one thing that it touches: a single letter, or a whole bracket. In $$2x^2$$ the power belongs to x alone. In $$(2x)^2$$ it belongs to $$2x$$.

With these, the sheet's line has exactly one reading. You can make the grouping visible by writing it on one line, as you would type it into a calculator:

$$s = \Big(\ \frac{1}{n-1} \times \big(\ (x_1 - \bar{x})^2 + \dots + (x_n - \bar{x})^2\ \big)\ \Big)^{1/2}$$

If you can type a formula into a calculator with all the brackets in the right places, you have read it.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Four questions turn any formula into steps. What is the verb? What is each letter, and where does the text say so? Which marks are labels and which calculate? What comes out when I put in the smallest numbers that I can think of?
</div>

## Worked by hand

### Example 1: A formula from physics, mark by mark

The air pushes against a moving car with the force

$$F_d = \tfrac{1}{2}\,\rho\,v^2\,C_d\,A$$

where $$\rho$$ is the density of the air, v the speed of the car, A the area of its front, and $$C_d$$ a number without a unit that depends on the shape of the car. For one car, $$C_d = 0.30$$ and $$A = 2.2$$ m². Air has $$\rho = 1.2$$ kg/m³. (a) How large is the force at 30 m/s, which is 108 km/h? (b) By what factor does it grow at 36 m/s?

**Asked.** A force in newtons, and a factor without a unit.

**Plan.** Name every mark before any arithmetic. The verb is "equals". The letters are F, rho, v, C and A, and the "where" clause explains them. The d below F and below C is a label, short for "drag". It is not a factor. The raised 2 is a power and belongs to v alone. Then put the numbers in. For (b), everything except v stays the same, so the line says $$F_d \propto v^2$$.

**Work.**

$$\begin{aligned} F_d &= 0.5 \times 1.2 \times 30^2 \times 0.30 \times 2.2 && \\ &= 0.6 \times 900 \times 0.66 && \text{the first two, and the last two} \\ &= 356.4 \text{ N} && \end{aligned}$$

For (b), the speed is multiplied by $$\frac{36}{30} = 1.2$$. The force is proportional to the square of the speed, so it is multiplied by $$1.2^2 = 1.44$$:

$$F_d = 356.4 \times 1.44 \approx 513 \text{ N}$$

**Close.** *Units:* kg/m³ times m²/s² times m² is kg·m/s², which is the newton. *Second route for (b):* put 36 into the full formula. $$0.5 \times 1.2 \times 1296 \times 0.66 = 513.2$$. The same. *Size:* 356 N is about the weight of 36 kg. That is a believable push for the air at motorway speed.

At 108 km/h the air pushes back with about 356 N. Driving 20% faster costs 44% more force. The power that the engine needs is force times speed, so it is proportional to $$v^3$$ and grows by $$1.2^3 \approx 1.73$$. The last 20 km/h are the expensive ones, and the formula says so before any car is built.

### Example 2: A subscript that counts rounds

To find a square root by hand, people have used this rule for two thousand years. It is called Heron's method, after Heron of Alexandria.

$$x_{k+1} = \frac{1}{2}\left(x_k + \frac{a}{x_k}\right), \qquad k = 0, 1, 2, \dots$$

Here a is the number whose root is wanted, and $$x_0$$ is a first guess. Use it to find $$\sqrt{10}$$, starting from $$x_0 = 3$$. Find $$x_1$$ and $$x_2$$.

**Asked.** Two numbers, and how close the second is to $$\sqrt{10}$$.

**Plan.** The subscripts are labels that count rounds: $$x_0$$ is the guess, $$x_1$$ the value after one round, $$x_2$$ after two. The subscript $$k + 1$$ is "the one after $$x_k$$". The clause "$$k = 0, 1, 2, \dots$$" says that the same line is used again and again. So the line is a recipe: from the current value, make the next one.

<details class="check" markdown="1">
<summary>Your move: write the line with k = 0 and with the numbers. Find x₁. Then open.</summary>

With $$k = 0$$ the line reads $$x_1 = \frac{1}{2}\left(x_0 + \frac{a}{x_0}\right)$$.

$$x_1 = \frac{1}{2}\left(3 + \frac{10}{3}\right) = \frac{1}{2} \times \frac{19}{3} = \frac{19}{6} \approx 3.1667$$

</details>

<details class="check" markdown="1">
<summary>Your move: now k = 1. Find x₂ as a fraction and as a decimal. Then open.</summary>

With $$k = 1$$ the line reads $$x_2 = \frac{1}{2}\left(x_1 + \frac{a}{x_1}\right)$$, and $$\frac{10}{x_1} = 10 \times \frac{6}{19} = \frac{60}{19}$$.

$$\begin{aligned} x_2 &= \frac{1}{2}\left(\frac{19}{6} + \frac{60}{19}\right) = \frac{1}{2} \times \frac{361 + 360}{114} \\[4pt] &= \frac{721}{228} \approx 3.16228 \end{aligned}$$

</details>

**Close.** Put it back into the question: is $$x_2$$ squared equal to 10? $$3.16228^2 \approx 10.00002$$. A calculator gives $$\sqrt{10} = 3.162278$$, so $$x_2$$ is right to five decimal places after two rounds of arithmetic with fractions.

Why does the recipe work? $$x_k$$ and $$\frac{a}{x_k}$$ multiply to a. So they cannot both be above the root, and they cannot both be below it: if one is too large, the other is too small. The root lies between them, and the recipe takes the point halfway, which is closer to the root than the worse of the two. Reading the line aloud ("half of: the guess, plus a over the guess") is what makes this visible.

### Example 3: Two books, two sets of letters

How many molecules of air are there in an empty one-litre bottle? You look up the gas law and find it twice.

- Book A: $$PV = nRT$$
- Book B: $$PV = NkT$$

A table of constants gives $$R = 8.314$$ J/(mol·K), $$k = 1.381 \times 10^{-23}$$ J/K and $$N_A = 6.022 \times 10^{23}$$ per mol. In the room the pressure is $$P = 101{,}325$$ Pa and the temperature is $$T = 293$$ K. One litre is 0.001 m³, and one pascal times one cubic metre is one joule.

Neither book's "where" clause is in front of you. Here is the plan. Work it before you open the solution.

**Plan.** Before any arithmetic, find out what n and N are. The units of the constants tell you. Then solve the right line for the number of molecules, and use the other line as a check.

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** A count of molecules: a pure number, and surely a very large one.

**What the letters are.** R is measured in joules *per mole* and per kelvin. So in book A the product nRT can only be an energy if n is an amount in moles. k is measured in joules per kelvin, with no "per mole". So in book B the letter N is a plain count. A mole is a fixed number of molecules, $$N_A$$ of them. So N is the letter that was asked for, and book B is the line to use.

**Work.** Solve $$PV = NkT$$ for N by dividing both sides by kT.

$$\begin{aligned} N &= \frac{PV}{kT} = \frac{101{,}325 \times 0.001}{1.381 \times 10^{-23} \times 293} \\[4pt] &= \frac{101.325}{4.046 \times 10^{-21}} \approx 2.50 \times 10^{22} \end{aligned}$$

**Close.** *Second route:* book A. $$n = \frac{PV}{RT} = \frac{101.325}{8.314 \times 293} = \frac{101.325}{2436} \approx 0.0416$$ mol, and $$0.0416 \times 6.022 \times 10^{23} \approx 2.50 \times 10^{22}$$. The same. *Units:* joules divided by joules is a pure number, as a count must be.

The two books state one law. Comparing them gives $$nR = Nk$$ with $$N = n\,N_A$$, so $$R = N_A\,k$$. Test it: $$6.022 \times 10^{23} \times 1.381 \times 10^{-23} \approx 8.316$$. It agrees with the table up to rounding.

**The wrong turn** is to trust the habit "n is the letter for a count", solve book A for n, and report 0.0416 molecules. Two checks expose it. *Size:* less than one molecule in a bottle of air cannot be right. *Units:* $$\frac{PV}{RT}$$ is joules divided by joules per mole, which is moles. A count has no unit.

**Answer:** about $$2.5 \times 10^{22}$$ molecules, which is 25 thousand billion billion.

</details>

## What people get wrong

- **A subscript read as a factor or as a power.** $$x_2$$ is neither $$2x$$ nor $$x^2$$. *How to notice:* the text says "where $$x_1, \dots, x_n$$ are ...". A list of things is being named.
- **Every superscript read as a power.** $$x^{(2)}$$, $$T^*$$ and $$x'$$ are names. *How to notice:* brackets around the raised mark, or a raised mark that is not a number.
- **$$\Delta x$$ read as a product.** It is one quantity: the change in x.
- **The "where" clause skipped.** Then the letters get the meaning that they had in the last book. *How to notice:* a units check that fails, or an answer of absurd size, as in Example 3.
- **The reach of a sum sign guessed.** $$\sum x_i^2$$ and $$\left(\sum x_i\right)^2$$ differ. For 1, 2, 3 they are 14 and 36. *How to notice:* unroll the sum for two or three terms before you compute.
- **A bar not treated as a bracket.** $$\sqrt{a + b}$$ is not $$\sqrt{a} + b$$, and $$\frac{1}{n - 1}$$ is not $$\frac{1}{n} - 1$$.
- **$$\propto$$ or $$\approx$$ read as "equals".** From $$y \propto x$$ and $$x = 4$$ nothing follows about the value of y. Only ratios follow.
- **A name of several letters read as a product.** $$\max$$, $$\log$$ and $$step\_num$$ are single names. *How to notice:* upright type, or an underscore.

## Your turn

Read each line aloud before you do anything else.

### Warm-up

**1.** Say each line in words, name its verb, and say what kind of claim it makes.
(a) $$A = \pi r^2$$ (b) $$v_{\max} \le 30$$ (c) $$E_k \coloneqq \tfrac{1}{2}mv^2$$ (d) $$T \propto \sqrt{L}$$ (e) $$x \approx 3.16$$ (f) $$m \ll M$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) "A equals pi times r squared." Verb: equals. It states that two quantities are the same number.

(b) "v max is at most 30." Verb: is at most. It gives an upper limit. The word max is a label on v.

(c) "E k is defined as one half m v squared." Verb: is defined as. It introduces the name $$E_k$$. The k is a label. The 2 is a power and belongs to v only.

(d) "T is proportional to the square root of L." Verb: is proportional to. It says $$T = c\sqrt{L}$$ for a fixed number c that the line does not give.

(e) "x is about 3.16." Verb: is about. It says that x and 3.16 differ by an amount that is taken not to matter.

(f) "m is much less than capital M." Verb: is much less than. It says that m can be ignored next to M. The two letters are different quantities.

**Answer:** the verbs are equals, is at most, is defined as, is proportional to, is about, and is much less than.

</details>

**2.** For each mark that is attached to a letter, say whether it is a label or an operation. Where numbers are given, compute.
(a) $$x_2^3$$ with $$x_2 = 5$$ (b) $$a_{n+1}$$ (c) $$2^{n+1}$$ with $$n = 3$$ (d) $$T_{\text{room}}$$ (e) $$x^{(3)}$$ (f) $$\Delta t$$ with t going from 4 s to 9 s

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The 2 is a label, the 3 is a power: the cube of the quantity called $$x_2$$. $$5^3 = 125$$.

(b) A label that is computed: the member of the list after $$a_n$$. Nothing is added to the value of a.

(c) A power: a product of $$n + 1$$ factors, each of them 2. $$2^4 = 16$$.

(d) A label: the temperature of the room.

(e) A label, by convention: the brackets warn that this is not a cube. It is "the third x".

(f) One symbol: the change in t. $$\Delta t = 9 - 4 = 5$$ s.

**Answer:** (a) 125, (c) 16, (f) 5 s. The marks in (b), (d) and (e) are labels.

</details>

**3.** Unroll each sign and compute.
(a) $$\sum_{k=1}^{4} k^2$$ (b) $$\sum_{i=0}^{3} 2^i$$ (c) $$\prod_{k=1}^{4} k$$ (d) $$\sum_{j=2}^{5} (2j - 1)$$ (e) $$\sum_{i=1}^{3} c$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$1 + 4 + 9 + 16 = 30$$

(b) The counter starts at 0: $$2^0 + 2^1 + 2^2 + 2^3 = 1 + 2 + 4 + 8 = 15$$

(c) $$1 \times 2 \times 3 \times 4 = 24$$

(d) The counter starts at 2: $$3 + 5 + 7 + 9 = 24$$

(e) The expression does not contain the counter. The loop still runs three times and writes c down each time: $$c + c + c = 3c$$.

**Check.** Count the terms: from a lower value a to an upper value b there are $$b - a + 1$$ of them. That is 4, 4, 4, 4 and 3 terms.

**Answer:** (a) 30, (b) 15, (c) 24, (d) 24, (e) $$3c$$

</details>

**4.** Write each sentence as a line of symbols.
(a) The kinetic energy E is defined as half the mass m times the square of the speed v.
(b) y is proportional to the square of x.
(c) x bar is the sum of $$x_1$$ to $$x_n$$, divided by n.
(d) Epsilon is much smaller than 1.
(e) The largest of the n values $$x_1$$ to $$x_n$$ is at most 100.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$E \coloneqq \tfrac{1}{2}mv^2$$

(b) $$y \propto x^2$$

(c) $$\bar{x} = \dfrac{1}{n}\sum_{i=1}^{n} x_i$$

(d) $$\varepsilon \ll 1$$

(e) $$\max(x_1, \dots, x_n) \le 100$$

**Check.** Read each of your lines aloud. It should give back the sentence.

**Answer:** as above. In (c) any letter may serve as the counter, and in (a) a plain = with the word "let" in front says the same. In (e) you may also write $$x_i \le 100$$ for $$i = 1, \dots, n$$. If the largest value is at most 100, then all of them are, and the other way round.

</details>

**5.** The strength of a radio signal in open air is proportional to $$\frac{1}{d^2}$$, where d is the distance from the transmitter. You carry a laptop from 2 m to 5 m away from the router. What fraction of the signal strength is left?

<details class="check" markdown="1">
<summary>Solution</summary>

The distance is multiplied by $$\frac{5}{2} = 2.5$$. The strength is proportional to the power −2 of the distance, so it is multiplied by

$$2.5^{-2} = \frac{1}{6.25} = 0.16$$

**Check.** *Second route:* write $$S = \frac{k}{d^2}$$. Then $$\frac{S_{\text{new}}}{S_{\text{old}}} = \frac{k/25}{k/4} = \frac{4}{25} = 0.16$$. The k cancels, as promised.

**Answer:** 16% of the signal strength is left. It has dropped by 84%.

</details>

### In the wild

**6.** A university computes a weighted mean of grades,

$$\bar{x}_w = \frac{\sum_{i=1}^{n} w_i\,x_i}{\sum_{i=1}^{n} w_i}$$

where $$x_i$$ is the grade in course i and $$w_i$$ the number of credits of that course. A student has four courses with 6, 4, 4 and 2 credits and the grades 72, 85, 64 and 90, in that order. (a) What is the w below the bar? (b) Compute $$\bar{x}_w$$. (c) Compare it with the plain mean of the four grades.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A label: "the weighted one". It tells this mean apart from the plain mean $$\bar{x}$$. The i below w and x is a counter, and $$n = 4$$.

(b) Unroll both sums.

$$\begin{aligned} \sum w_i x_i &= 6 \times 72 + 4 \times 85 + 4 \times 64 + 2 \times 90 \\[4pt] &= 432 + 340 + 256 + 180 = 1208 \end{aligned}$$

$$\sum w_i = 6 + 4 + 4 + 2 = 16$$

$$\bar{x}_w = \frac{1208}{16} = 75.5$$

(c) The plain mean is $$\frac{72 + 85 + 64 + 90}{4} = \frac{311}{4} = 77.75$$.

**Check.** *Size:* a mean, weighted or not, lies between the smallest and the largest value, 64 and 90. Both do. The weighted mean is lower because the largest course has a grade below the plain mean and the smallest course has the best grade.

**Answer:** (b) 75.5, (c) 2.25 points below the plain mean of 77.75.

</details>

**7.** A much cited paper on language models sets the step size of its training by this line:

$$\begin{aligned} &lrate = d_{\text{model}}^{-0.5} \cdot \min\big(step\_num^{-0.5}, \\[4pt] &\qquad step\_num \cdot warmup\_steps^{-1.5}\big) \end{aligned}$$

with $$d_{\text{model}} = 512$$ and $$warmup\_steps = 4000$$. (Vaswani and others, *Attention Is All You Need*, 2017.) (a) Which marks are names and which calculate? (b) Compute $$lrate$$ at step 1,000, at step 4,000 and at step 16,000. (c) Describe in one sentence what the line does.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$lrate$$, $$step\_num$$ and $$warmup\_steps$$ are names of several letters. "model" is a label on d. The raised numbers are powers: $$-0.5$$ is one over the square root, and $$-1.5$$ is one over the root cubed. $$\min$$ picks the smaller of its two entries. The dot is multiplication.

(b) Two numbers are needed every time: $$512^{-0.5} = \frac{1}{\sqrt{512}} \approx 0.04419$$ and $$4000^{-1.5} = \frac{1}{4000 \sqrt{4000}} \approx 3.953 \times 10^{-6}$$.

The first entry is $$step\_num^{-0.5}$$ and the second is $$step\_num \cdot 4000^{-1.5}$$.

| step | first entry | second entry | the smaller | $$lrate$$ |
| --- | --- | --- | --- | --- |
| 1,000 | 0.03162 | 0.003953 | second | $$1.75 \times 10^{-4}$$ |
| 4,000 | 0.01581 | 0.01581 | equal | $$6.99 \times 10^{-4}$$ |
| 16,000 | 0.007906 | 0.06325 | first | $$3.49 \times 10^{-4}$$ |

(c) The second entry grows in proportion to the step number, and the first falls like one over the root of the step number. They cross at $$step\_num = warmup\_steps$$. So the step size rises along a straight line for 4,000 steps and then falls slowly.

**Check.** *A known case:* at step 4,000 both entries must agree, because $$4000 \times 4000^{-1.5} = 4000^{-0.5}$$. They do. *Proportion:* from step 4,000 to step 16,000 the step number is multiplied by 4, so a quantity proportional to the power −0.5 is multiplied by $$4^{-0.5} = \frac{1}{2}$$. And 3.49 is half of 6.99.

**Answer:** about 0.000175, 0.000699 and 0.000349. The step size climbs to its peak at step 4,000 and then decays.

</details>

**8.** A bank describes a loan by the line $$B_{n+1} = 1.004\,B_n - 250$$ with $$B_0 = 12{,}000$$, where $$B_n$$ is the balance after n months. (a) Say what 1.004 and 250 mean. (b) Find $$B_1$$, $$B_2$$ and $$B_3$$. (c) Which monthly payment would leave the balance at 12,000 for ever?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Multiplying by 1.004 adds 0.4%: the interest for one month. Subtracting 250 is the monthly payment. The subscripts count months, and the line makes next month's balance from this month's.

(b) $$B_1 = 1.004 \times 12{,}000 - 250 = 12{,}048 - 250 = 11{,}798$$

$$\begin{aligned} B_2 &= 1.004 \times 11{,}798 - 250 \\[4pt] &= 11{,}845.19 - 250 \\[4pt] &= 11{,}595.19 \end{aligned}$$

$$\begin{aligned} B_3 &= 1.004 \times 11{,}595.19 - 250 \\[4pt] &= 11{,}641.57 - 250 \\[4pt] &= 11{,}391.57 \end{aligned}$$

(c) The balance stays the same if the payment equals the interest: $$0.004 \times 12{,}000 = 48$$ a month.

**Check.** *Size:* in the first month the balance should fall by $$250 - 48 = 202$$, and by a little more each month after that, because the interest shrinks. The drops are 202.00, 202.81 and 203.62.

**Answer:** (b) 11,798.00, then 11,595.19, then 11,391.57. (c) 48 a month.

</details>

**9.** Kepler's third law says $$T^2 \propto a^3$$: the square of the time T that a planet needs for one orbit is proportional to the cube of its mean distance a from the Sun. Mars is 1.524 times as far from the Sun as the Earth is, and Jupiter 5.203 times. How long are their years, in Earth years?

<details class="check" markdown="1">
<summary>Solution</summary>

Compare each planet with the Earth, for which $$T = 1$$ year. The constant cancels:

$$\left(\frac{T}{1 \text{ year}}\right)^2 = \left(\frac{a}{a_{\text{Earth}}}\right)^3$$

Mars: $$1.524^3 \approx 3.540$$, and $$\sqrt{3.540} \approx 1.881$$.

Jupiter: $$5.203^3 \approx 140.85$$, and $$\sqrt{140.85} \approx 11.87$$.

**Check.** *Size:* a planet further out must take longer, and by more than its distance ratio, because the power is $$\frac{3}{2}$$. 1.88 is more than 1.524, and 11.87 is more than 5.203. The measured values are 1.88 and 11.86 years.

**Answer:** about 1.88 years for Mars and 11.9 years for Jupiter.

</details>

**10.** A handbook says: $$(1 + x)^n \approx 1 + nx$$ for $$x \ll 1$$. Test it for $$n = 5$$ with (a) $$x = 0.01$$, (b) $$x = 0.1$$, (c) $$x = 0.5$$. How far off is the right side each time, in percent of the true value? What does "much less than 1" have to mean here?

<details class="check" markdown="1">
<summary>Solution</summary>

| x | true value $$(1 + x)^5$$ | $$1 + 5x$$ | off by |
| --- | --- | --- | --- |
| 0.01 | 1.05101 | 1.05 | 0.1% |
| 0.1 | 1.61051 | 1.5 | 6.9% |
| 0.5 | 7.59375 | 3.5 | 54% |

For example, in (b): $$\frac{1.61051 - 1.5}{1.61051} \approx 0.069$$.

At $$x = 0.01$$ the approximation is excellent. At $$x = 0.1$$, which most people would call small, it is already 7% off, because here $$nx = 0.5$$ is not small. So "$$x \ll 1$$" must be read as "so small that even $$nx$$ is much less than 1".

**Check.** *Direction:* the true value is larger every time. That fits: expanding the power gives $$1 + nx$$ plus further terms, all positive when x is positive.

**Answer:** 0.1%, 6.9% and 54% off. The line is safe when $$nx$$ is much smaller than 1, and it is not enough that x alone is.

</details>

### Stretch

**11.** Find the mistake. The root mean square of n numbers is defined as

$$x_{\text{rms}} = \sqrt{\frac{1}{n}\sum_{i=1}^{n} x_i^2}$$

A student computes it for 3, 4 and 5: "The sum is 12. Squared, that is 144. Divided by 3 it is 48. The root of 48 is 6.93."

<details class="check" markdown="1">
<summary>Solution</summary>

The student squared the sum. The line squares each number and then adds: the power sits on $$x_i$$, inside the reach of the sum sign.

$$\begin{aligned} &\sum_{i=1}^{3} x_i^2 = 9 + 16 + 25 = 50, \\[4pt] &x_{\text{rms}} = \sqrt{\frac{50}{3}} = \sqrt{16.67} \approx 4.08 \end{aligned}$$

**Check.** *Size:* the name says "mean". A mean of numbers between 3 and 5 lies between 3 and 5. The student's 6.93 is larger than every one of the numbers, and that alone shows it is wrong. 4.08 fits.

**Answer:** 4.08. The mistake is in the reach of the sum sign: $$\sum x_i^2$$ was read as $$\left(\sum x_i\right)^2$$.

</details>

**12.** A forum post gives the time that a dropped stone needs to fall the height h, typed on one line as `t = sqrt 2h/g`, with $$g = 9.81$$ m/s². The line can be read as (A) $$t = \sqrt{\frac{2h}{g}}$$ or as (B) $$t = \frac{\sqrt{2h}}{g}$$. (a) Decide between them without looking anything up. (b) How long does a stone fall from a bridge 20 m high?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Use the units check of [lesson 1.10](/math/algebra-refresher/units-estimates-and-checks/). The result must be a time.

Reading A: h over g is $$\frac{\text{m}}{\text{m/s}^2} = \text{s}^2$$, and its root is s. A time.

Reading B: the root of a length is $$\sqrt{\text{m}}$$, and divided by m/s² that is $$\frac{\text{s}^2}{\sqrt{\text{m}}}$$. Not a time.

So only reading A can be right.

(b) $$t = \sqrt{\frac{2 \times 20}{9.81}} = \sqrt{4.077} \approx 2.02$$ s

**Check.** *Size:* about two seconds for a drop of six floors fits experience. Reading B would give $$\frac{\sqrt{40}}{9.81} \approx 0.64$$, which is too quick, and has the wrong unit anyway.

**Answer:** (a) reading A, (b) about 2.0 seconds.

</details>

**13.** A note says "$$y \propto x$$", and nothing more. (a) Someone concludes: "x is 4, so y is 4." What is wrong? (b) Now you are also told that $$y = 10$$ when $$x = 4$$. Find y when $$x = 6$$. (c) Find the constant k in $$y = kx$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$y \propto x$$ means $$y = kx$$ with a constant k that the note does not give. With $$x = 4$$ alone, y could be any number. There is too little information. The conclusion "y is 4" silently takes $$k = 1$$.

(b) x is multiplied by $$\frac{6}{4} = 1.5$$, so y is multiplied by 1.5: $$y = 15$$.

(c) From the one known pair: $$k = \frac{y}{x} = \frac{10}{4} = 2.5$$.

**Check.** *Second route for (b):* $$y = 2.5 \times 6 = 15$$. The same.

**Answer:** (a) the value of k is missing, (b) 15, (c) 2.5.

</details>

## In a paper

> $$\begin{aligned} &m_t \leftarrow \beta_1 \cdot m_{t-1} + (1 - \beta_1) \cdot g_t \\[4pt] &\hat{m}_t \leftarrow m_t / (1 - \beta_1^t) \end{aligned}$$

Source: D. P. Kingma and J. Ba, *Adam: A Method for Stochastic Optimization*, 2015, two lines of Algorithm 1. Adam is the method by which most of today's neural networks are trained. The paper adds: "Good default settings for the tested machine learning problems are α = 0.001, β1 = 0.9, β2 = 0.999 and ϵ = 10⁻⁸."

The two lines are a reading test, because the same position means different things.

- The arrow $$\leftarrow$$ is the verb. Say "becomes": the left side gets the value of the right side. It is the "is defined as" of a recipe that runs in rounds.
- The t below m and g is a label that counts rounds. $$g_t$$ is a measurement taken in round t, and $$m_t$$ is a running average of those measurements.
- The 1 below $$\beta$$ is a label of another kind. It has nothing to do with rounds. There is a second constant called $$\beta_2$$.
- The t *above* $$\beta_1$$ is a power. The paper says so in the caption of the algorithm, because a reader could not know. So $$\beta_1^t$$ is a product of t factors, each of them 0.9.
- The hat on m marks a corrected version of m.

Now rebuild the lines with numbers. Take $$\beta_1 = 0.9$$, start with $$m_0 = 0$$, and let every measurement be the same, $$g_t = 2$$.

| round t | $$m_t = 0.9\,m_{t-1} + 0.1 \times 2$$ | $$1 - 0.9^t$$ | $$\hat{m}_t$$ |
| --- | --- | --- | --- |
| 1 | 0.2 | 0.1 | 2 |
| 2 | 0.38 | 0.19 | 2 |
| 3 | 0.542 | 0.271 | 2 |

The running average $$m_t$$ starts at 0 and creeps towards 2. It would need dozens of rounds to come close. The second line divides by exactly the factor that is missing, and the corrected value is 2 from the first round on. That is what the hat is for, and you can see it only if you read the raised t as a power and the lowered t as a label.

## In code

Optional. Nothing later depends on it.

A sum sign is a loop, and in a program it is written as one.

```python
import math


def spread(xs):
    """The line on the quality sheet: s for the measurements xs."""
    n = len(xs)
    mean = sum(xs) / n
    total = 0.0
    for x in xs:  # the sum sign: once for each measurement
        total += (x - mean) ** 2
    return math.sqrt(total / (n - 1))


if __name__ == "__main__":
    rods = [20.1, 19.8, 20.4, 20.0, 19.7]
    print(round(spread(rods), 3))
```

It prints `0.274`. Task: write Heron's rule from Example 2 as a loop, and count the rounds that it needs from $$x_0 = 3$$ until two values in a row agree to 12 decimal places.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
def heron(a, x, rounds=0):
    while True:
        nxt = 0.5 * (x + a / x)
        rounds += 1
        if abs(nxt - x) < 1e-12:
            return nxt, rounds
        x = nxt


if __name__ == "__main__":
    print(heron(10, 3))
```

It prints `(3.162277660168379, 5)`: five rounds, of which the fifth only confirms the fourth. Each round roughly doubles the number of correct digits.

</details>
