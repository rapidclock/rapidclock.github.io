---
title: "Paper Lab 8: Saying It Exactly. Bolzano 1817 and Knuth 1976"
description: "In 1817 Bernard Bolzano, a priest in Prague, refused to accept a theorem because a drawing showed it. He wrote down what continuous shall mean and built a proof on nothing but numbers. In 1976 Donald Knuth wrote a letter because programmers used the sign O for the opposite of what it says, and fixed what order of growth shall mean. You test both definitions on functions that were built to break them, run Bolzano's proof on numbers until it prints the binary digits of the square root of 2, find the step that he could not justify and the remark of his that is false, and audit a derivation of five lines in Knuth's letter down to the constant that its O hides."
kind: practice
level: Intermediate
time: 8 h
math: true
prereqs:
  - /math/limits-and-continuity/mixed-practice/
next:
  - /math/differential-calculus/the-derivative-at-a-point/
---

This lab reads two papers that are 159 years apart. Neither of them computes anything new.

Each takes a phrase that everybody was using and decides what it shall mean. In the first paper the phrase is "changes continuously". In the second it is "of the order of". Then each author shows what the decision buys. A theorem that had rested on a drawing gets a proof. A letter that programmers used for two opposite things keeps one meaning, and a second letter takes the other.

That makes this lab different from the seven before it. There you rebuilt numbers. Here you test sentences. A definition cannot be wrong in the way a sum can. It can be loose, so that two readers understand two things. It can let in things that nobody wanted. It can be useless for the next step. You find all three by trying the definition on examples that were built to break it, and a careful reader does that with every definition in every paper.

Every tool is from this stage: the sum that settles and the number e from [lesson 8.5](/math/limits-and-continuity/limits-of-sequences/), the signs O, Ω and Θ with their witnesses from [lesson 8.6](/math/limits-and-continuity/orders-of-growth/), continuity, the kinds of break and the halving from [lesson 8.7](/math/limits-and-continuity/continuity-and-the-intermediate-value-theorem/), the sentence with ε and δ from [lesson 8.8](/math/limits-and-continuity/the-exact-definition/), and the least upper bound from [lesson 8.9](/math/limits-and-continuity/what-the-real-numbers-guarantee/).

The first paper is Parts 1 to 6 and makes two sittings, with a good place to stop after Part 3. The second paper is Parts 7 to 10 and makes a third.

## The papers

- Bernard Bolzano, "Rein analytischer Beweis des Lehrsatzes, daß zwischen je zwey Werthen, die ein entgegengesetztes Resultat gewähren, wenigstens eine reelle Wurzel der Gleichung liege", Prague, printed by Gottlieb Haase, 1817, 60 pages. In English: "Purely analytic proof of the theorem that between any two values which give results of opposite sign there lies at least one real root of the equation".
- Donald E. Knuth, "Big Omicron and Big Omega and Big Theta", SIGACT News, volume 8, number 2, April to June 1976, pages 18 to 24.

Bolzano wrote in German. His sentences are translated for this page from the print of 1817, as closely as English allows. A sentence in quotation marks, or a quoted block, is the author's own: word for word in Knuth's case, and in this translation in Bolzano's. Everything else is this page's wording, and the figures are drawn for this page. Bolzano's paper has hardly a number in it. The functions and numbers on which you try his sentences are this page's, except where the text says that an example is his.

Bolzano's words need a small dictionary.

- He writes f x without brackets, and α and β for the two ends of a stretch. This page writes f(x).
- A quantity is **affirmed** if it is positive and **denied** if it is negative. This page says positive and negative.
- **ω** is a quantity that can be taken as small as one wishes. **Ω** and **Ω′** are the changes of two function values that belong to it.
- A **series** is a sum that can be continued by further terms. Its **value** after n terms is what [lesson 5.4](/math/advanced-algebra/infinite-geometric-series/) called a partial sum. He marks the number of terms by a small index at the letter F. This page writes $$F_n$$.
- The **exponent** of a geometric progression is its ratio, and he calls it e. It is a letter, not the number 2.718. He writes "e < ±1" for a ratio between −1 and 1.
- The paper is divided into a long preface and 18 numbered paragraphs, §1 to §18.

Knuth's letter needs less.

- **Omicron** is the Greek letter that looks like a capital O.
- $$H_n = 1 + \tfrac12 + \tfrac13 + \dots + \tfrac1n$$ is the n-th harmonic sum, and γ = 0.5772… is the constant of lesson 8.5 to which $$H_n - \ln n$$ falls.
- He writes log where the base does not matter and ln for the natural logarithm.

## The question

Around 1800 the theory of equations stood on two sentences, and Bolzano opens with them: "There are two propositions in the theory of equations of which one could still say, until recently, that a completely correct proof of them was unknown." One says that every polynomial splits into real factors of the first or second degree. That is the fundamental theorem of algebra of [lesson 7.10](/math/complex-numbers/fundamental-theorem-of-algebra/) in real clothes, and Gauss had proved it in 1799 and twice more in 1816. The other is the sentence in Bolzano's title. If a polynomial is positive at one place and negative at another, it is zero somewhere between.

Nobody doubted the second sentence. Draw the curve. It starts on one side of the axis and ends on the other, so it crosses. Even one of Gauss's new proofs assumed that an equation of odd degree can be solved, and Bolzano remarks that this assumption is "nothing but an easy consequence" of the sentence in his title.

So the question of 1817 is an odd one. It does not ask whether the sentence is true. It asks what makes it true. And as soon as the drawing is forbidden, a harder question stands behind it: what does "continuous" mean, if it may not mean "drawn without lifting the pen"?

The question of 1976 is about a habit. Lesson 8.6 handed you O, Ω and Θ as finished tools. In 1976 only O was in general use. People wrote it for upper bounds and, wrongly, for lower bounds too, and the sign Ω existed in a few papers with a meaning that did not fit computing. Knuth asks which definitions a whole field should agree on, and by what a notation should be judged.

## Part 1: A proof that everybody believes

Bolzano does not begin with his proof. He begins with the proofs in the books, sorts them into five kinds, and takes each apart. The first kind appeals to geometry: a continuous line whose heights are first positive and then negative must cut the axis somewhere between. His answer:

> There is nothing at all to be said against the correctness of this geometrical proposition, nor against its evidence. But it is just as clear that it is an intolerable offence against good method to want to derive truths of pure (or general) mathematics, that is of arithmetic, algebra or analysis, from considerations that belong to a merely applied (or special) part of it, namely to geometry.

He has two German words for what a proof can do. A proof can be a **Gewißmachung**, a making certain. Or it can be a **Begründung**, a giving of the ground. The drawing makes certain. It cannot give the ground, he says, because a truth about all quantities, "whether they are in space or not", cannot rest on a truth about quantities in space only.

That can sound like fussiness about the order of the books on a shelf. It is not. Problems 1 to 3 show functions for which the drawing gives no help or the wrong help. And there is a practical side that Bolzano could not know. A program cannot look at a drawing. Every routine that hunts for a zero between a positive and a negative value, like the halving of lesson 8.7, runs on this theorem and on its exact conditions.

The second kind of proof speaks of time and motion. Its core is that a continuous function "never reaches a higher value without first having gone through all lower ones". Here Bolzano stops, because the proof starts from a wrong idea of continuity. He gives the right one:

> According to a correct definition, the expression that a function f x varies according to the law of continuity for all values of x that lie inside or outside certain limits means only this: that, if x is any such value, the difference f(x + ω) − f x can be made smaller than any given quantity, if one may take ω as small as one ever wishes.

In a footnote he adds that some functions are continuous for all x and others only inside or outside certain limits. His example is the function $$x + \sqrt{(1 - x)(2 - x)}$$, which varies continuously "only for all values of x that are < +1 or > +2, but not for the values that lie between +1 and +2".

This sentence of 1817 is the oldest form of the definition that lesson 8.8 gave you. It has no drawing, no motion and no time in it. It speaks only of differences of numbers. Later, in §15, Bolzano uses it. He has two continuous functions f and φ with f(α) < φ(α). He writes A for the difference φ(α) − f(α), and Ω and Ω′ for the changes of f and of φ when α becomes α + ω. Then

$$\varphi(\alpha + \omega) - f(\alpha + \omega) = A + \Omega' - \Omega$$

and of this quantity he says that it stays positive "if ω is given a very small value, and then all the more for all smaller values".

**1.** Read the definition as a doubter would.

- (a) Write it in the form of lesson 8.8, with ε and δ. Which of his words are the ε? Which of his words hide the δ?
- (b) His last clause can be read in two ways. Reading A: the difference is smaller than the given quantity for **every** ω below some size. Reading B: however small a size you name, **some** ω below it makes the difference smaller than the given quantity. Lesson 8.7 met the function s with $$s(x) = \sin\tfrac1x$$ for x ≠ 0 and s(0) = 0. Test s at the place x = 0 under each reading. Take 0.5 as the given quantity.
- (c) Which reading does Bolzano use in §15? Would his step be allowed under the other one?
- (d) Look at the function of the footnote. What happens between 1 and 2? What happens at 1 itself? How would the footnote be worded today?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For every ε > 0 there is a δ > 0 such that every ω with $$\lvert \omega \rvert < \delta$$ gives

$$\lvert f(x + \omega) - f(x) \rvert < \varepsilon$$

"Any given quantity" is the ε. The δ hides in "if one may take ω as small as one ever wishes". The clause has no word for how small, and it has no word "every".

(b) Under reading B, look at the places $$\omega = \tfrac{1}{k\pi}$$ for k = 1, 2, 3 and so on. There $$s(\omega) = \sin k\pi = 0$$, so the difference to s(0) is 0, which is below 0.5. These places come below every size: 0.318, then 0.0318 for k = 10, then 0.000318 for k = 1,000. Reading B says: continuous at 0.

Under reading A, look at the places $$\omega = \tfrac{1}{\pi/2 + 2k\pi}$$. There s is 1, and the difference to s(0) is 1, which is not below 0.5. These places come below every size too: 0.637, 0.127, 0.0707 and so on. So no size works, and reading A says: not continuous at 0.

{% include figure.html name="lab8-readings" caption="The function s near 0, with the band of half-width 0.5 around s(0) = 0. The filled dots are places where s is 0, the hollow dots are places where s is 1. Both kinds come as close to 0 as you like. Reading B looks only at the filled ones." %}

Lesson 8.7 filed s under the breaks of the kind "no rest". Reading B would call it continuous. It would do so with any value between −1 and 1 put at the place 0, because sin(1/x) takes each of those values at places as close to 0 as you like. A definition under which the value at a place can be moved about freely has lost what it was made for.

(c) Reading A. Under reading B the words "all the more for all smaller values" would have no ground. From one good ω nothing follows for the smaller ones. The function s shows it: ω = 0.318 is good, and the smaller ω = 0.127 is bad. Under reading A the words say what the definition gives. So Bolzano means A and has written a sentence that also allows B. The form of today, "for every ω with $$\lvert\omega\rvert < \delta$$", is his thought with the quantifiers of [lesson 2.4](/math/reading-and-reasoning/quantifiers/) written out.

(d) Between 1 and 2 the first bracket is negative and the second is positive. At x = 1.5 the product is (−0.5)(0.5) = −0.25. A negative number has no real square root, so the expression has no value there. In today's words the function is not defined between 1 and 2, and the question of continuity does not come up at a place where there is no value. That was the first of the three demands of lesson 8.7. Bolzano says "does not vary continuously" where today one says "does not exist".

At x = 1 the value is 1 + 0 = 1. Coming from the left, x = 0.99 gives $$0.99 + \sqrt{0.0101} = 1.0905$$ and x = 0.9999 gives $$0.9999 + \sqrt{0.00010001} = 1.0099$$. The values go to 1, so the function is continuous from the left at 1, in the one-sided sense of lesson 8.7. It is steep there: a step of 0.0001 in x moves the value by 0.0099, about a hundred times as much. From the right there are no values. Bolzano writes "< +1", without the 1, and by his definition he must, because his ω may have either sign. Today's footnote: the function is defined for x ≤ 1 and for x ≥ 2, and it is continuous on both pieces, at the two ends from one side.

**Check.** Reading A gives the right verdict on a function that nobody doubts. For x² at 0 with the given quantity 0.5, every ω below 0.7 gives ω² < 0.49.

**Answer:** (a) For every ε > 0 there is a δ > 0 so that every ω with $$\lvert\omega\rvert < \delta$$ gives $$\lvert f(x + \omega) - f(x)\rvert < \varepsilon$$. (b) Reading B calls s continuous at 0, reading A does not. (c) Reading A, and under B the step would not be allowed. (d) Between 1 and 2 the function has no values. At 1 and at 2 it is continuous from one side.

</details>

Now back to the proof by motion. It assumed that a continuous function goes through all values on the way. Bolzano:

> That is indeed a very true assertion, but it cannot be regarded as the definition of the concept of continuity. It is rather a theorem about it, and one that can only be proved by presupposing the very proposition which it is here to be used to prove.

His objection is one of logic: the assertion is the thing to be proved, in other words. There is a second objection, which was found later in the century. As a definition, "goes through all values between" lets in too much.

**2.** Is "skips no value" good enough as a definition?

- (a) Take s from Problem 1. Show that on every interval from a to b the function s takes every value between s(a) and s(b). Sort the intervals into those that do not contain 0 and those that do.
- (b) Let $$t(x) = -\sin\tfrac1x$$ for x ≠ 0 and t(0) = 1. Show that t skips no value either, and that the sum s + t does.
- (c) Bolzano's general proposition, his §15, reads: if f and φ are continuous between α and β, with f(α) < φ(α) and f(β) > φ(β), then f(x) = φ(x) for some x between. Show that "a continuous f skips no value" is the case in which φ is a constant M. Then go the other way with the rules of lesson 8.7, and get the general proposition from this case.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) An interval that does not contain 0. There s is built from the continuous functions 1/x and sine, so it is continuous by the rules of lesson 8.7, and the intermediate value theorem of that lesson gives every value between s(a) and s(b).

An interval that contains 0, inside it or as an end. Say it contains positive numbers. For large k the two places $$\tfrac{1}{\pi/2 + 2k\pi}$$ and $$\tfrac{1}{3\pi/2 + 2k\pi}$$ lie inside it. Between them s is continuous and goes from 1 to −1, so it takes every value from −1 to 1 there. The numbers s(a) and s(b) lie between −1 and 1, whatever a and b are, and so does everything between them. If the interval contains only negative numbers besides 0, the same works with the negative places.

So s skips no value, on any interval. And s is not continuous at 0. Problem 12 of lesson 8.7 met the same fact from the other side.

(b) For t the same argument works. Near 0 it takes every value from −1 to 1, and its values at a, at b and at 0 all lie in that range. The value t(0) = 1 was chosen to be one of them.

The sum is $$\sin\tfrac1x - \sin\tfrac1x = 0$$ for x ≠ 0, and 0 + 1 = 1 at x = 0. On the interval from 0 to 1 it goes from 1 to 0 and never takes the value 0.5. So if "skips no value" were the definition of continuous, the sum of two continuous functions would not have to be continuous. Every calculation of lesson 8.7 used the rule that it is. A definition is judged by the rules that it carries, and this one does not carry the first of them.

(c) A constant function is continuous. With φ(x) = M the conditions read f(α) < M and f(β) > M, and the conclusion reads f(x) = M for some x between. If f starts above M and ends below it, let the two functions change places: the constant is then the first one and f the second. Together that is the intermediate value theorem as lesson 8.7 stated it.

The other way. Let g = f − φ. A difference of continuous functions is continuous. Then g(α) < 0 and g(β) > 0, so by the special case with M = 0 there is an x between with g(x) = 0, and that means f(x) = φ(x).

So the theorem of 1817 with its two functions and the intermediate value theorem are one theorem. Bolzano proves the form with two functions for a reason that Part 5 shows: he compares sizes and avoids negative values.

**Check.** The sum in (b) at three places: at x = 0.1 it is sin 10 − sin 10 = 0, at x = −2 it is 0, at x = 0 it is 0 + 1 = 1. The value 0.5 does not occur.

**Answer:** (a) Away from 0 by the intermediate value theorem. Near 0 the function takes every value from −1 to 1 in every interval, however short. (b) s + t is 0 everywhere except at 0, where it is 1, and it skips every value between. (c) Put φ = M for one direction and g = f − φ for the other.

</details>

## Part 2: A principle and a pair of neighbours

The third kind of proof appeals to a principle that sounded like a law of nature: a variable quantity can pass from a positive state to a negative one only through the state of being zero or through that of infinity. Bolzano first takes the picture out of it, the passing and the states, and what is left is this:

> If a variable quantity that depends on another, x, is found positive for x = α and negative for x = β, then there is always a value of x between α and β for which it is zero, or one for which it becomes infinite.

Nobody can take this for a first truth, he says. It is an involved assertion, it needs a proof, and its proof will hardly be easier than that of the theorem which it is to support. Then he goes one step further. The sentence is only true of quantities that vary continuously. His example is "the function $$x + \sqrt{(x - 2)(x + 1)}$$".

About a second example, the function $$\tfrac{a}{b - x}$$, he says that it is "really not continuously variable for all values of x, but only for all that are > or < b", because at x = b it has no definite value. He goes on:

> So one cannot say that the values which it takes for x = b + ω, which are all definite, can come as near as one ever wishes to the value which it receives for x = b. And this surely belongs to the concept of continuity.

**3.** Take the principle at its word.

- (a) Bolzano says that $$x + \sqrt{(x - 2)(x + 1)}$$ is positive for x = +2 and negative for x = −1, and that no value of x between makes it zero or infinite. Check the three claims.
- (b) A doubter of today objects: "Between −1 and 2 this function does not exist. No wonder that it has no zero there." Give a function that has a value at every x from −1 to 2, is negative at −1 and positive at 2, and is never zero and never infinite.
- (c) Take a = 1 and b = 3 in the second example. Compute $$\tfrac{1}{3 - x}$$ at 2 and 4, then at 2.9, 2.99, 3.01 and 3.1. In which sense does it "pass through infinity"?
- (d) Add the word "continuous" to the principle and strike the case of infinity. What is left?
- (e) Lesson 8.7 opened with an engineer who halved the interval from 1 to 2 for the equation tan x = x. Which of Bolzano's sentences describes what went wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At x = 2 the root is $$\sqrt{0 \cdot 3} = 0$$ and the value is 2, which is positive. At x = −1 the root is $$\sqrt{(-3) \cdot 0} = 0$$ and the value is −1, which is negative. Between −1 and 2 the bracket (x − 2) is negative and the bracket (x + 1) is positive. Their product is negative: −2 at x = 0, −2.25 at x = 0.5, −2 at x = 1. So the root has no real value and the function has none. It is neither zero nor infinite anywhere between. All three claims hold.

(b) A jump does it. Let j(x) = x − 1 for x < 0 and j(x) = x + 1 for x ≥ 0. Then j(−1) = −2 and j(2) = 3. For x < 0 the value is below −1, and for x ≥ 0 it is at least 1. It is never zero and never infinite. At 0 it jumps from −1 to 1, which is the kind of break that the table of lesson 8.7 calls a jump.

(c) The values at 2 and 4 are 1 and −1. On the way: 10 at 2.9, 100 at 2.99, then −100 at 3.01 and −10 at 3.1. At 3 itself there is no value, because no number can be divided by 0. The sizes grow beyond every bound on both sides of 3, and the sign is positive on one side and negative on the other. "Passing through infinity" is a picture for that. No value is infinite. One value is missing.

(d) What is left is: a continuous quantity that is positive for x = α and negative for x = β is zero for some x between. That is the theorem which the principle was to prove. Bolzano says it in these words: the assertion "passes word for word into the proposition that was to be proved". The third kind of proof is a circle.

(e) The sentence about the state of infinity. The difference tan x − x is 0.557 at x = 1 and −4.185 at x = 2. It is positive at one end and negative at the other, and the halving closes in on the place where the sign flips. That place is π/2, where tan x has no value. The function passes "through infinity" there and not through zero. The engineer applied the theorem and left out its condition. The test of lesson 8.7 catches it: put the answer back, and the values at the two ends of the last interval grow and do not shrink.

**Check.** For (b): the smallest size that j takes is 1, at x = 0, so no value is 0. For (e): tan 1 = 1.5574 and tan 2 = −2.1850, which give 0.557 and −4.185.

**Answer:** (a) The values are 2 and −1, and between −1 and 2 the function has no real value. (b) For example x − 1 below 0 and x + 1 from 0 on. (c) 1 and −1, and 10, 100, −100, −10. The sizes grow without bound near 3 and the sign flips, and at 3 there is no value. (d) The theorem itself. (e) The state of infinity: the sign of tan x − x flips at π/2, where there is no value.

</details>

The fourth kind of proof Bolzano read "somewhere", and he does not say where:

> Because f x is positive for x = α and negative for x = β, there must be two quantities a and b between α and β at which the passage from the positive values of f x to the negative ones takes place, in such a way that between a and b there falls no further value of x for which f x would still be positive or negative.

He says that the error hardly needs a refutation, and that he quotes it only to show "how unclear the concepts of even respected mathematicians still are on this subject". His refutation is two lines long. Between any two values of x, however close, there are infinitely many more. And a continuous function has "no last x that makes it positive, and no first x that makes it negative".

**4.** Why there are no neighbours.

- (a) Take f(x) = 1 − x between α = 0 and β = 2. Is there a last x at which f is positive? Is there a first x at which f is negative? Is there a first or a last x at which f is zero?
- (b) The author of the fourth proof thinks of a as the last place with a positive value and of b as the first place with a negative value, side by side. On a computer two such places exist. Explain why, and say what a halving program finds when it cannot halve any more.
- (c) Bolzano's own proof needs a replacement for "the last x at which f is positive". Part 4 will show which one he found: the greatest number U such that f is positive for **all** x below U. Find this U for f(x) = 1 − x, and say what f is at U.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) f is positive exactly for x < 1. If x is below 1, then $$\tfrac{x + 1}{2}$$ is larger and still below 1. So no x is the last one. This is the set "x < 5" of [lesson 2.2](/math/reading-and-reasoning/sets-and-intervals/), which has no largest member. In the same way f is negative exactly for x > 1, and that set has no smallest member. But f is zero at exactly one place, x = 1. That place is the first zero and the last zero at once.

(b) A computer holds finitely many numbers. Between two machine numbers that stand side by side there is no third, so every machine number has a neighbour. A halving program that starts with a positive value at one end and a negative value at the other keeps both signs at its ends. When the midpoint of the interval comes out equal to one of the ends, it stops. Then it holds two neighbours a and b with a positive value at one and a negative value at the other, and often no machine number at which the value is 0. That is the picture of the fourth proof. The program of lesson 8.9 printed such a pair for the square root of 2. The fourth proof describes machine numbers. It does not describe the real numbers, and the theorem is about those.

(c) For every u ≤ 1, all x below u give a positive value. For u = 1.1 they do not, because x = 1.05 gives −0.05. The greatest u is U = 1, and f(1) = 0. The place where f is zero is found without a last positive place. It is the edge of the positive stretch.

**Check.** For (a) with numbers: 0.9 is topped by 0.95, and 0.999 by 0.9995. For (c): 0.99 gives 0.01, which is positive, and U = 1 gives exactly 0.

**Answer:** (a) No last positive place and no first negative place. One zero, at x = 1. (b) Machine numbers have neighbours, so a halving program ends with two of them and opposite signs. (c) U = 1, and f(U) = 0.

</details>

The fifth kind of proof derives the sentence from the fundamental theorem of algebra. Bolzano's answer is short: the fundamental theorem is the more involved truth of the two, so it can rest on this one and not the other way round, and nobody had proved it without assuming this one.

After 26 pages every proof in the books is gone. What Bolzano owes the reader now is a proof that uses the definition of Problem 1 and nothing from geometry. It needs three tools, and he builds each of them.

## Part 3: A test that does not name the limit

The first tool is about sums that go on. In §1 to §4 Bolzano sorts them by what their value does when terms are added. The value of 1 + 1 + 1 + … grows beyond every bound. The value of a − a + a − a + … is "always either 0 or a". The interesting class is a third one: sums whose value changes less and less, so that after enough terms all the terms that may still come cannot move it by more than a quantity as small as you wish. His first example, in §5, is the geometric series. He gives its value after the term $$ae^r$$,

$$a + ae + ae^2 + \dots + ae^r = \frac{a\,(1 - e^{\,r+1})}{1 - e}$$

and the growth when s more terms are added,

$$ae^{\,r+1} \cdot \frac{1 - e^{\,s}}{1 - e}$$

and he says that for e < ±1 this is "always smaller than"

$$ae^{\,r+1} \cdot \frac{2}{1 - e}$$

**5.** §5 with numbers.

- (a) Get his formula for the growth from his formula for the value.
- (b) Where does the 2 come from?
- (c) Take a = 1 and e = 0.95. How far must the series be carried so that nothing that may still come adds 0.001 or more? Answer with his bound, and then with a bound that uses that e is positive.
- (d) A program adds the terms and stops as soon as a term is below 0.001. That term is not added any more. How much of the sum is it missing? Which rule of lesson 8.9 says the same?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Subtract the value after the term $$ae^r$$ from the value after s more terms:

$$\begin{aligned} &\frac{a\,(1 - e^{\,r+s+1})}{1 - e} - \frac{a\,(1 - e^{\,r+1})}{1 - e} \\[4pt] &\quad = \frac{a\,(e^{\,r+1} - e^{\,r+s+1})}{1 - e} = ae^{\,r+1} \cdot \frac{1 - e^{\,s}}{1 - e} \end{aligned}$$

(b) From the factor $$1 - e^{\,s}$$. The ratio lies between −1 and 1, so $$e^{\,s}$$ does too, and $$1 - e^{\,s}$$ lies between 0 and 2. The 2 is needed only when e is negative and s is odd. For a positive ratio the factor is below 1, and the bound is twice as large as it has to be.

(c) Here 1 − e = 0.05, so his bound is $$40 \cdot 0.95^{\,r+1}$$. It is below 0.001 when $$0.95^{\,r+1} < 0.000025$$:

$$r + 1 > \frac{\ln 0.000025}{\ln 0.95} = \frac{-10.5966}{-0.051293} = 206.59$$

So r + 1 = 207. On both sides of it: $$40 \cdot 0.95^{206} = 0.00103$$ and $$40 \cdot 0.95^{207} = 0.00098$$.

For a positive ratio the bound is $$20 \cdot 0.95^{\,r+1}$$, and

$$r + 1 > \frac{\ln 0.00005}{\ln 0.95} = \frac{-9.9035}{-0.051293} = 193.08$$

So r + 1 = 194. After 194 terms, the terms from $$0.95^{0}$$ to $$0.95^{193}$$, everything that is still to come adds up to less than 0.001. His bound asks for 13 terms more than are needed.

(d) The first term below 0.001 is $$0.95^{135} = 0.0009833$$, because $$0.95^{134} = 0.0010351$$. The program has added the terms up to $$0.95^{134}$$. What it is missing is

$$\begin{aligned} &0.95^{135} + 0.95^{136} + \dots = \frac{0.95^{135}}{1 - 0.95} \\[4pt] &\quad = \frac{0.0009833}{0.05} = 0.01967 \end{aligned}$$

That is almost twenty times the tolerance. The size of the next term says little about what is still to come. Lesson 8.9 had it as a rule for steps that shrink by a factor q: the rest of the way is at most $$\tfrac{q}{1 - q}$$ times the last step. With q = 0.95 that is 19 times $$0.95^{134}$$, and $$19 \cdot 0.0010351 = 0.01967$$, the same number. Bolzano's §5 is this rule, 200 years old.

**Check.** The whole sum is $$\tfrac{1}{1 - 0.95} = 20$$. After 194 terms the value is $$20\,(1 - 0.95^{194}) = 20 - 0.00095$$, and the missing 0.00095 is below 0.001. After 193 terms 0.001004 is missing, which is not.

**Answer:** (a) Subtract the two values. (b) From $$1 - e^{\,s} < 2$$, which is needed for a negative ratio. (c) 207 terms by his bound, 194 by the sharper one. (d) 0.01967, almost twenty times the tolerance, as the rule "rest ≤ q/(1 − q) times the last step" says.

</details>

Now Bolzano turns the property of §5 into a theorem. The values of such a sum after 1, 2, 3 and more terms form a list of numbers $$F_1, F_2, F_3, \dots$$, and §7 says:

> If a series of quantities F₁, F₂, F₃, …, Fₙ, …, Fₙ₊ᵣ, … has the property that the difference between its n-th term Fₙ and every later one Fₙ₊ᵣ, however far that one may be from the former, stays smaller than any given quantity if n has been taken large enough: then there is always a certain constant quantity, and only one, which the terms of this series approach more and more, and to which they can come as near as one wishes if the series is continued far enough.

In §10 he warns that the condition cannot be made weaker. Someone might think that it is enough for the terms of a sum to become as small as one wishes. His counterexample:

> The terms of the series 1/2 + 1/3 + 1/4 + 1/5 + … can become as small as one ever wishes; and yet it is a truth known from the properties of the rectangular hyperbola (but one that can also be derived from purely arithmetical considerations) that the value of this series can become greater than any given quantity if it is continued far enough.

**6.** The condition of §7, and the series that fails it.

- (a) Write the condition of §7 with quantifiers. Lesson 8.9 had a test that compares every later term with every other later term. Is Bolzano's condition the same test?
- (b) Add up Bolzano's series until its value passes 1, and until it passes 2. Then estimate, with a result of lesson 8.5, how many terms it takes to pass 10.
- (c) Give the "purely arithmetical consideration": show without a hyperbola and without logarithms that the series fails the condition of §7.
- (d) The "properties of the rectangular hyperbola" are the area under the curve $$y = \tfrac1x$$, which Stage 10 will compute. Lesson 8.5 had its content in the form $$\tfrac1k > \ln\left(1 + \tfrac1k\right)$$. Use it to put a number below the value of the series after the term $$\tfrac1N$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For every d > 0 there is an n such that for every r ≥ 1

$$\lvert F_{n+r} - F_n \rvert < d$$

Lesson 8.9 asked for more at first sight: for every ε > 0 there is an N such that any two terms from $$F_N$$ on differ by less than ε. But if two later terms each differ from $$F_n$$ by less than d, they differ from each other by less than 2d. So Bolzano's condition with d = ε/2 gives the test of lesson 8.9, and that test gives his condition at once. They are the same test. It is called the Cauchy criterion today, after the textbook of 1821. Bolzano printed it four years earlier.

(b) $$\tfrac12 + \tfrac13 + \tfrac14 = \tfrac{13}{12} = 1.0833$$. The value passes 1 with the third term.

For 2, go on: 1.0833 + 0.2 = 1.2833, then + 0.1667 = 1.4500, + 0.1429 = 1.5929, + 0.125 = 1.7179, + 0.1111 = 1.8290, + 0.1 = 1.9290, + 0.0909 = 2.0199. The value passes 2 with the term $$\tfrac1{11}$$, the tenth term.

For 10, use the harmonic sum. The value after the term $$\tfrac1N$$ is $$H_N - 1$$, and lesson 8.5 showed that $$H_N$$ is close to ln N + 0.5772. So

$$\begin{aligned} &\ln N + 0.5772 - 1 > 10 \\[4pt] &\text{when}\quad N > e^{\,10.4228} = 33{,}600 \end{aligned}$$

About 33,600 terms. A program that adds them finds that the value passes 10 with the term $$\tfrac{1}{33{,}617}$$. The same estimate puts the passing of 3 near the term $$\tfrac1{31}$$, and the passing of 20 near 740 million terms. The series grows beyond every bound, and it does so at a pace that no table of values would ever let you guess.

(c) Take the terms from $$\tfrac{1}{n+1}$$ to $$\tfrac{1}{2n}$$. There are n of them, and each is at least $$\tfrac{1}{2n}$$. Together they add at least $$n \cdot \tfrac{1}{2n} = \tfrac12$$. So however far the series has been carried, the next stretch of the same length adds at least one half. The difference between a value and a later one does not stay below d = 0.5, for any n. The condition fails. Lesson 8.9 called this the trap of the neighbours: each step is tiny, and the steps together are not.

(d) $$\ln\left(1 + \tfrac1k\right) = \ln\tfrac{k+1}{k}$$, and a sum of logarithms is the logarithm of the product:

$$\begin{aligned} \frac12 + \frac13 + \dots + \frac1N &> \ln\frac32 + \ln\frac43 + \dots \\[4pt] &\quad {} + \ln\frac{N+1}{N} \\[4pt] &= \ln\frac{N+1}{2} \end{aligned}$$

In the product each numerator cancels the next denominator. The right side passes every bound as N grows. It passes 10 when N + 1 is above $$2e^{10}$$, which is 44,053. So by then the series has certainly passed 10. In fact it has done so earlier, at 33,617.

**Check.** For (b): the estimate for 3 is $$e^{\,3.4228} = 30.7$$, and adding the terms gives 2.9950 after $$\tfrac1{30}$$ and 3.0272 after $$\tfrac1{31}$$. For (c) with n = 4: $$\tfrac15 + \tfrac16 + \tfrac17 + \tfrac18 = 0.6345$$, which is above 0.5.

**Answer:** (a) For every d > 0 there is an n so that $$\lvert F_{n+r} - F_n\rvert < d$$ for every r ≥ 1. It is the Cauchy criterion of lesson 8.9. (b) It passes 1 with the 3rd term, 2 with the 10th, and 10 after about 33,600 terms. (c) The n terms after $$\tfrac1n$$ add at least 0.5. (d) The value after $$\tfrac1N$$ is above $$\ln\tfrac{N+1}{2}$$.

</details>

So far all is in order. Now comes the proof of §7, and it begins with these words:

> The assumption that there is a quantity X which the terms of this series approach as closely as one ever wishes when it is continued further and further certainly contains nothing impossible.

It contains nothing impossible, he argues, because under this assumption the quantity X can be determined as exactly as one wishes. Suppose X is wanted to within d. Pick a term $$F_n$$ from which all later terms differ by less than d. Such a term exists by the condition. Then X differs from $$F_n$$ by at most d. After that he shows that there cannot be two such quantities. If X and Y both did the job, the differences $$X - F_{n+r} = \omega$$ and $$Y - F_{n+r} = \omega'$$ could both be made as small as one wishes, and so could X − Y = ω − ω′. But X − Y does not change with r.

**7.** What this proof proves.

- (a) Say in one sentence each what the two arguments show. What is not shown?
- (b) Test the proof in a world that has only fractions. Take $$s_n = 1 + \tfrac{1}{1!} + \tfrac{1}{2!} + \dots + \tfrac{1}{n!}$$. Write $$s_1$$ to $$s_6$$ as fractions. Lesson 8.5 showed that $$0 < e - s_n < \tfrac{1}{n \cdot n!}$$ and that e is not a fraction. Does the list satisfy the condition of §7? Carry out Bolzano's "determining" for d = 0.001. Is there an X among the fractions?
- (c) What follows for the proof?
- (d) Lesson 8.9 has the same theorem. What did it rest on there?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The first argument shows: **if** there is such an X, any term far enough along gives it to within d. The second shows: there is at most one such X. That there is at least one is not shown. "Contains nothing impossible" is offered in its place, and that is weaker than "exists". Bolzano shows how the number would be computed if it were there.

(b) The fractions are

$$\begin{aligned} &s_1 = 2, \quad s_2 = \frac52, \quad s_3 = \frac83, \quad s_4 = \frac{65}{24}, \\[4pt] &s_5 = \frac{163}{60}, \quad s_6 = \frac{1957}{720} \end{aligned}$$

The condition holds. Every later sum lies between $$s_n$$ and e, so it differs from $$s_n$$ by less than $$\tfrac{1}{n \cdot n!}$$, and that goes to 0.

The determining for d = 0.001: with n = 6 the bound is $$\tfrac{1}{6 \cdot 720} = 0.00023$$, which is below 0.001. So X would be within 0.001 of $$\tfrac{1957}{720} = 2.71806$$. Every step can be carried out, and every number in it is a fraction.

But no fraction X does the job. The terms approach e, they can approach only one number, and e is not a fraction.

(c) In the world of fractions the condition of §7 holds for this list, every step of Bolzano's proof can be taken, and the conclusion is false. A correct proof cannot lead from a true condition to a false conclusion. So somewhere the proof must use a property that the real numbers have and the fractions lack. It uses none. So it has a gap, and the gap is the existence of X.

This is a test that works on any proof: carry it to a world in which the theorem is false. If no step breaks there, the proof is not complete.

(d) Lesson 8.9 took one sentence about the real numbers as given and called it the guarantee: every set of numbers that has an upper bound has a least upper bound. From it came the theorem about rising sequences, then the theorem that a bounded sequence has a part that converges, and from those the Cauchy criterion. So today §7 is proved, and it is proved from a property that the fractions lack. In 1817 nobody had said what a real number is. Dedekind did it in 1872, in the paper that lesson 8.9 read. Until then §7 could be believed and used, and it could not be proved.

**Check.** $$\tfrac{1957}{720} = 2.718056$$ and e = 2.718282. The difference is 0.000226, which is below the bound 0.000231.

**Answer:** (a) If X exists it can be computed to any accuracy, and there is at most one X. That X exists is not shown. (b) 2, 5/2, 8/3, 65/24, 163/60, 1957/720. The condition holds, the determining gives 2.71806 to within 0.001, and no fraction is the limit. (c) The proof never uses what separates the real numbers from the fractions, so it has a gap. (d) The least upper bound property, taken as given.

</details>

Right after the proof, in §8, Bolzano adds a warning that deserves to be better known. The way of determining X by the terms of the series never gives X exactly, unless the terms stop changing. But:

> One should beware of concluding from this that the quantity X must always be irrational. For if, for example, the series 0.1, 0.11, 0.111, 0.1111, … were given, the quantity which its terms approach as closely as one ever wishes would by no means be irrational, but the fraction 1/9. From the fact that a quantity cannot be determined exactly in one particular way it does not yet follow that it cannot be fully determined in any other way.

**8.** Digits do not tell the kind of a number.

- (a) Show that the terms 0.1, 0.11, 0.111, … approach $$\tfrac19$$, with a formula for the distance.
- (b) Lesson 8.5 has two lists whose limits are known to many digits: the sums $$s_n$$ of Problem 7, and the differences $$H_n - \ln n$$. What is known about the kind of each limit?
- (c) A long computation ends, and the program prints 0.3333333333333333. A colleague writes in the report: "The result is exactly one third." What can the printed line support?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The term with n ones is $$\tfrac{1}{10} + \tfrac{1}{100} + \dots + \tfrac{1}{10^n}$$, a geometric sum:

$$\frac{1}{10} \cdot \frac{1 - 10^{-n}}{1 - \tfrac{1}{10}} = \frac{1 - 10^{-n}}{9}$$

Its distance to $$\tfrac19$$ is $$\tfrac{1}{9 \cdot 10^n}$$. That is below any given quantity for n large enough, and it is never 0. No term equals $$\tfrac19$$.

(b) The limit of the $$s_n$$ is e, and e is not a fraction. Lesson 8.5 proved it. The limit of $$H_n - \ln n$$ is γ = 0.5772…, and to this day nobody knows whether γ is a fraction. It has been computed to a great many digits. Bolzano's sentence says why that does not settle it.

(c) The line supports: the result agrees with one third in the 16 digits that were printed. It cannot support "exactly". The number 0.33333333333333331 would print the same. Digits give an interval, and both fractions and numbers that are not fractions lie in every interval. If the report needs "exactly one third", the reason has to come from the problem, for instance from a formula that gives one third. The digits can only fail to contradict it.

**Check.** For (a) with n = 3: $$\tfrac19 - 0.111 = 0.000111\ldots = \tfrac{1}{9000}$$.

**Answer:** (a) The distance is $$\tfrac{1}{9 \cdot 10^n}$$. (b) e is known not to be a fraction. For γ it is not known. (c) Agreement with one third to 16 digits, and nothing about "exactly".

</details>

## Part 4: The greatest number below which all is in order

The second tool is the heart of the paper. Bolzano introduces it, in §11, with a situation from practice. One often learns that every value of x below a certain u has some property M, without learning whether the values above u still have it. If one knows in addition that not all x have M, then something can be concluded, and §12 says what:

> If a property M does not belong to all values of a variable quantity x, but does belong to all that are smaller than a certain u: then there is always a quantity U which is the greatest of those of which it can be asserted that all smaller x have the property M.

In the remark that follows, his §13, he calls this theorem "of the greatest importance", for analysis and for its applications alike. And he says what had been used in its place until then, a theorem that is false:

> If a property M does not belong to all x, but to all that are smaller than a certain one, then there is always a greatest x to which the property M belongs.

The two sentences differ by a few words. The first speaks of the greatest U such that everything below U has M. The second speaks of the greatest x that has M.

**9.** Try both sentences on five properties. For each property find the U of §12, and say whether there is a greatest x that has M.

- (a) M: x ≤ 3.
- (b) M: x < 3.
- (c) M: x ≤ 0 or x² < 2.
- (d) M: x < 1, or x lies between 2 and 3.
- (e) Bolzano's own example. On the axis a point c is marked, and the origin of x is put at the distance D from it, so that c has the place x = D. The curve is a hyperbola with its centre at c, and its height at the place x is $$\tfrac{1}{D - x}$$. M: the height is positive. Take D = 4.
- (f) Let S be the set of all numbers u such that every x below u has M. In the words of lesson 8.9, what is U for the set S? Does U itself belong to S?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Every x below 3 has M. Not every x below 3.1 has it, because 3.05 does not. So U = 3. The greatest x that has M is 3 as well.

(b) Again every x below 3 has M, and not every x below 3.1. So U = 3. There is no greatest x that has M, because the set x < 3 has no largest member.

(c) Every x below u has M as long as u² ≤ 2. So U is the positive number with U² = 2, which is 1.41421…. There is no greatest x that has M. The number U itself does not have M, because its square is 2 and not below 2, and below it there is no last number.

(d) Every x below 1 has M. Not every x below 1.1 has it, because 1.05 does not. So U = 1. The numbers between 2 and 3 have M too, and they lie above U. So U is not the upper end of the numbers that have M. It marks the place where "everything below is in order" ends, which is the first failure. And there is no greatest x that has M, because the stretch between 2 and 3 has no largest member.

(e) $$\tfrac{1}{4 - x}$$ is positive for x < 4. At x = 4 it has no value, and for x > 4 it is negative. So U = 4, which is D, and there is no greatest x with a positive height. Bolzano says the same: there is "by no means" a greatest such x, but there is a U, and it is +D. This is case (b) in the clothes of geometry.

{% include figure.html name="lab8-property" caption="The five properties on the number line. The thick stretches are the numbers that have M. A filled end belongs to the stretch, a hollow end does not. The tick marked U is the number of §12. Only in the first line is it also the greatest number that has M." %}

(f) U is the least upper bound of S. And it belongs to S. Take any x below U. Then x is not an upper bound of S, so some u in S is larger than x, and by the meaning of S that x has M. So every x below U has M, which says that U is in S.

That is the point of the few words. The set of all x that have M may have no greatest member, as in (b), (c), (d) and (e), and in (d) even its least upper bound, 3, is the wrong number. Bolzano found the one set whose top always belongs to it. The false theorem of the books is the fourth proof of the preface once more: it asks for a last x with a property, and often there is none.

**Check.** For (c): 1.41 has the square 1.9881 and has M, and 1.42 has the square 2.0164 and does not. So U lies between them. For (d): 2.5 has M and is larger than U = 1.

**Answer:** (a) U = 3, and 3 is the greatest x with M. (b) U = 3, no greatest x. (c) U = 1.41421…, no greatest x. (d) U = 1, no greatest x, and numbers above U have M. (e) U = 4, no greatest x. (f) U is the least upper bound of S and belongs to S, so it is the greatest member of S.

</details>

The proof of §12 is a procedure. Bolzano knows a number u such that all x below u have M. Because not all x have M, he also knows a positive D such that not all x below u + D have M. Now he asks a row of questions: does M belong to all x that are below

$$u + \frac{D}{2^m}\,?$$

He asks for m = 0, then 1, then 2 and so on. The first answer is no, by the choice of D. If every answer is no, then u itself is the U. Otherwise some m is the first to get a yes. Then he knows more than before: all x below $$u + \tfrac{D}{2^m}$$ have M, and not all x below $$u + \tfrac{D}{2^{m-1}}$$. The two numbers are $$\tfrac{D}{2^m}$$ apart. So he is in the old situation with a larger u and a smaller D, and he asks again, with a new exponent n, then again. What he gets is a sum that can be continued:

$$u + \frac{D}{2^m} + \frac{D}{2^{m+n}} + \dots + \frac{D}{2^{m+n+\dots+r}}$$

One of the lines on page 46 of the print of 1817 begins a little differently:

$$u + \frac{1}{2^m} + \frac{D}{2^{n+n}} + \dots$$

**10.** Run the proof on numbers. Take the property of Problem 9 (c), "x ≤ 0 or x² < 2", with u = 1 and D = 1.

- (a) For a positive number c, how do you answer the question "do all x below c have M?" with one multiplication?
- (b) Ask Bolzano's questions until the sum has four terms after the u. Which exponents come out?
- (c) Write the sum as a decimal and in the binary system, as lesson 5.4 did for one tenth. What is each question asking about the binary digits?
- (d) Lesson 8.7 halved an interval to find a zero. Do that for x² − 2 on the interval from 1 to 2, seven steps. Compare the midpoints with the numbers in Bolzano's questions.
- (e) Find the two slips of the typesetter in the line from page 46. How can you be sure that they are slips?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Square c. If c² ≤ 2, every positive x below c has x² < c² ≤ 2, and the x that are not positive have M anyway. So the answer is yes. If c² > 2, the numbers just below c still have squares above 2, because squaring is continuous. So the answer is no. All the c that come up are fractions, and no fraction has the square 2. So in practice: yes if c² < 2, no if c² > 2.

(b) The questions, in his order:

| round | question at c | c² | answer |
| --- | --- | --- | --- |
| 1 | 1 + 1 = 2 | 4 | no |
| 1 | 1 + 1/2 = 1.5 | 2.25 | no |
| 1 | 1 + 1/4 = 1.25 | 1.5625 | yes, m = 2 |
| 2 | 1.25 + 1/4 = 1.5 | 2.25 | no, known |
| 2 | 1.25 + 1/8 = 1.375 | 1.890625 | yes, n = 1 |
| 3 | 1.375 + 1/8 = 1.5 | 2.25 | no, known |
| 3 | 1.375 + 1/16 = 1.4375 | 2.0664 | no |
| 3 | 1.375 + 1/32 = 1.40625 | 1.9775 | yes, exponent 2 |
| 4 | 1.40625 + 1/32 = 1.4375 | 2.0664 | no, known |
| 4 | 1.40625 + 1/64 = 1.421875 | 2.0217 | no |
| 4 | 1.40625 + 1/128 = 1.4140625 | 1.99957 | yes, exponent 2 |

The first question of every round after the first repeats the last no of the round before. Bolzano says so himself: he is "again certain" that at least the first of the new questions will be denied. The exponents are 2, 1, 2, 2, and the sum is

$$\begin{aligned} &1 + \frac{1}{2^2} + \frac{1}{2^{2+1}} + \frac{1}{2^{2+1+2}} + \frac{1}{2^{2+1+2+2}} \\[4pt] &\quad = 1 + \frac14 + \frac18 + \frac1{32} + \frac1{128} \end{aligned}$$

(c) As a decimal it is 1.4140625. In the binary system the terms are ones in the places 2, 3, 5 and 7 after the point: 1.0110101.

Leave out the repeated questions. Then each question after the first asks about one binary place: may this digit be a 1? A yes writes a 1 and a no writes a 0. The procedure prints the binary digits of the number whose square is 2. They go on 1.0110101000001001…, so the next round will get five times no and then a yes, at the place 13.

{% include figure.html name="lab8-halving" caption="The questions of Problem 10 on the number line, one row for each new question. A filled dot is a yes: all numbers below it have M. A hollow dot is a no. The stretch between the last yes and the last no is halved each time, and the number with the square 2 stays inside it." %}

(d) The midpoints, each with the half that is kept:

1.5 is too large, keep 1 to 1.5. Then 1.25 is too small, keep 1.25 to 1.5. Then 1.375 is too small, 1.4375 too large, 1.40625 too small, 1.421875 too large, and 1.4140625 too small. After seven steps the interval is 1.4140625 to 1.421875.

These are the numbers of Bolzano's new questions after the first, in the same order. His u is the left end of the interval and his last no is the right end. The halving of lesson 8.7 is this proof. That lesson said that the proof is the method. Here it is in a paper of 1817, and not as a way to compute a number but as a proof that the number exists.

(e) The first term after u must be $$\tfrac{D}{2^m}$$. It is a part of the stretch D. With a 1 in its place, this term would stay the same when the stretch is made ten times longer, while all the others grow with it. The exponent of the next term must be m + n. The second round halves what the first round left, $$\tfrac{D}{2^m}$$, a further n times, so the exponents add. And the same sum stands correctly, with D and with m + n, in other lines of the same proof. A misprint in a formula can be repaired from the logic around it. Whoever copies formulas from papers without that check copies the slips too.

**Check.** 1.4140625² = 1.99957 and 1.421875² = 2.0217, so the number with the square 2 lies between the two ends. The width is $$\tfrac{1}{128} = 0.0078125$$, which is 1.421875 − 1.4140625.

**Answer:** (a) Yes if c² < 2, no if c² > 2. (b) The exponents are 2, 1, 2, 2. (c) 1.4140625, in the binary system 1.0110101. Each new question decides one binary digit. (d) The midpoints 1.5, 1.25, 1.375, 1.4375, 1.40625, 1.421875, 1.4140625 are the numbers of his questions. (e) The 1 must be a D, and n + n must be m + n.

</details>

The procedure gives a sum that can be continued. Each of its terms is at most half of the one before, so it falls at least as fast as a geometric progression with the ratio one half. By §5 it has the property of §7. So, Bolzano says, there is a quantity U which the sum approaches as closely as one wishes. Then he shows two things about this U. M belongs to all x below U. And M does not belong to all x below U + ε, however small ε is.

**11.** The two halves, and the one weak point.

- (a) Show the first half for the numbers of Problem 10 and x = 1.414.
- (b) Show the second half for ε = 0.001. Carry the questions on until one of them helps.
- (c) Where exactly does the proof use §7? Run it in the world of fractions, as in Problem 7.
- (d) Lesson 8.9 took as given: every set with an upper bound has a least upper bound. Get this sentence from §12. Start from a set T that has a member and an upper bound, and choose a property M.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The value 1.4140625 of the sum is above 1.414, and the question at 1.4140625 was answered with yes: all numbers below it have M. So 1.414 has M. In general, any x below U is passed by some value of the sum, because the values come as close to U as one wishes, and every value of the sum got a yes.

(b) U is the number with the square 2, so U + 0.001 = 1.41521…. The next round starts at 1.4140625 with the step $$\tfrac{1}{128}$$:

| question at c | c² | answer |
| --- | --- | --- |
| 1.4140625 + 1/256 = 1.41796875 | 2.0106 | no |
| 1.4140625 + 1/512 = 1.416015625 | 2.0051 | no |
| 1.4140625 + 1/1024 = 1.4150390625 | 2.0023 | no |

The third no is at a number below 1.41521. So not all numbers below U + 0.001 have M. For instance 1.4145 has the square 2.0008. In general the numbers of the no answers come down to U just as the numbers of the yes answers come up to it. The gap between the last yes and the last no is halved or more in every round.

(c) It uses §7 once: to know that there is a number U which the values 1.25, 1.375, 1.40625, 1.4140625 and so on approach. Everything else is arithmetic with these values.

In the world of fractions the property M makes sense, every question is about a fraction with a power of 2 below the line, and every question has an answer. The values of the sum are fractions. But they approach no fraction, because no fraction has the square 2. And the theorem is false there: among the fractions there is no greatest U such that all smaller fractions have M. If U² < 2, a slightly larger fraction still has a square below 2. If U² > 2, a slightly smaller fraction still has a square above 2, and the fractions between the two do not have M. Lesson 8.9 did both steps with a formula of Dedekind.

So §12 is true for the real numbers and false for the fractions, and the only place where the proof can tell the two apart is §7, the theorem whose proof had the gap.

(d) Let M be the property "x is not an upper bound of T", which says that some member of T is larger than x. Take any member t of T. Every x below t has M. And not every x has M, because T has an upper bound. So §12 gives a U: the greatest number such that all x below it have M.

U is an upper bound of T. If it were not, some member t′ of T would be larger than U. But all x below t′ have M, so t′ would be one of the numbers of which U is the greatest, and it is larger than U. That cannot be.

No smaller number is an upper bound, because every x below U has M, which says that it is not an upper bound. So U is the least upper bound of T.

Problem 9 (f) went the other way and found the U of §12 as the least upper bound of the set S. The guarantee may be used there, because S has a member, the u of §12, and an upper bound: any x that lacks M. So §12 and the guarantee of lesson 8.9 are one sentence in two wordings. Bolzano was the first to print it, and the first to see that the theorem about the zero hangs on it.

**Check.** For (b): 1.4150390625 − 1.4142136 = 0.00083, which is below 0.001. For (d) on a small case: T is the set of all x < 5. A number is not an upper bound of T exactly if it is below 5, so M is "x < 5", U = 5, and 5 is the least upper bound of T.

**Answer:** (a) 1.414 is below 1.4140625, which got a yes. (b) The no at 1.4150390625 lies below U + 0.001. (c) Only to know that the values approach a number U. Among the fractions they approach none and §12 is false. (d) Take M as "x is not an upper bound of T". The U of §12 is the least upper bound of T.

</details>

Before he goes on, Bolzano blocks a shortcut. Somebody might want to prove §12 in two lines: if there were no greatest U, one could take u larger and larger, "and so as large as one ever wishes", and M would belong to all x. He calls this a very faulty inference, because it rests on a premise that nobody says aloud:

> that a quantity which can always be taken greater and greater than it has already been taken can become as great as one ever wishes.

"How false this is", he goes on, "is shown for example by the well-known series 1/2 + 1/4 + 1/8 + …, whose value can always be made greater than it already is, and nevertheless always stays < 1." He adds that a mathematician had made this mistake a short time before, in a book that claimed a complete theory of parallel lines.

**12.** Two mistakes that are mirror images.

- (a) §10 refuted the inference "the terms become as small as one wishes, so the value settles". §14 refutes the inference "the value always grows, so it passes every bound". Fill in a table for four series from the paper: 1 + 1 + 1 + …, then 1/2 + 1/4 + 1/8 + …, then 1/2 + 1/3 + 1/4 + …, and a − a + a − a + … with a not 0. The columns: do the terms go to 0? Does the value always grow? Does it stay below a bound? Does it settle?
- (b) Which column follows from which others? Name the theorems.
- (c) After how many terms is the value of 1/2 + 1/4 + 1/8 + … above 0.999?
- (d) A team reports the loading time of its page after four releases: 2.0, 1.5, 1.25 and 1.125 seconds. The manager writes: "We have become faster with every release. Half a second is a matter of time." Name the premise that nobody says aloud. What would the team have to show?

<details class="check" markdown="1">
<summary>Solution</summary>

(a)

| series | terms go to 0 | value always grows | stays below a bound | settles |
| --- | --- | --- | --- | --- |
| 1 + 1 + 1 + … | no | yes | no | no |
| 1/2 + 1/4 + 1/8 + … | yes | yes | yes, below 1 | yes, on 1 |
| 1/2 + 1/3 + 1/4 + … | yes | yes | no | no |
| a − a + a − a + … | no | no | yes | no |

{% include figure.html name="lab8-series" caption="The values of two of the series after 1 to 30 terms. In both the terms go to 0 and the value grows with every term. One stays below 1. The other has passed 3 at the right edge and passes every bound." %}

(b) The second and third rows agree in the first two columns and differ in the last two. So "terms go to 0" and "always grows" together decide nothing. Three inferences do hold. If the value settles, it stays below a bound: every convergent sequence is bounded (lesson 8.5). If the value always grows and stays below a bound, it settles: that is the theorem about rising sequences of lesson 8.5, which lesson 8.9 proved. And if the value settles, the terms go to 0, because a term is the difference of two values that both come close to the same number. None of the three can be turned round. Row 4 stays below a bound and does not settle. The series 1/2 − 1/4 + 1/8 − …, which is not in the table, settles and does not always grow. In row 3 the terms go to 0 and the value does not settle.

(c) After n terms the value is $$1 - \tfrac{1}{2^n}$$. It is above 0.999 when $$2^n > 1{,}000$$, so from n = 10 on, where it is $$1 - \tfrac{1}{1024} = 0.99902$$.

(d) The premise is Bolzano's: what can always be improved can be improved as far as one wishes. The four times are $$1 + \tfrac{1}{2^n}$$ for n = 0, 1, 2, 3. If the gains go on halving, the time falls with every release for ever and never gets below 1 second. To promise half a second the team would have to show something about the size of the gains: for instance that each future release saves at least 0.05 seconds, which would reach 0.5 seconds within 13 releases from 1.125. "Better every time" is no such statement.

**Check.** For (c): after 9 terms the value is $$1 - \tfrac{1}{512} = 0.99805$$, which is not above 0.999. For (d): 1.125 − 13 · 0.05 = 0.475.

**Answer:** (a) See the table. (b) Grows and bounded gives settles. Settles gives bounded, and it gives terms to 0. None of these can be turned round. (c) After 10 terms. (d) The premise that what always improves improves without limit. The team must show a lower bound for the gains.

</details>

## Part 5: The theorem

Now the main theorem can be stated and proved. It is §15, and Problem 2 quoted it already: if f and φ are continuous between α and β, with f(α) < φ(α) and f(β) > φ(β), then there is a value of x between α and β at which f(x) = φ(x).

The proof takes two pages. Bolzano looks at the numbers ω for which f(α + ω) < φ(α + ω), and he calls that property M. Here ω is the way from α towards β. So it is never negative, and "all ω below 0.25" means all from 0 up to 0.25. By the sentence that Part 1 quoted from §15, M belongs to all ω below some size. It does not belong to all ω, because at β the inequality has turned round. So §12 gives a greatest U such that all ω below U have M. Then he asks how f and φ stand to each other at the place α + U. It cannot be that f < φ there. Continuity would carry the inequality a little further, and U would not be the greatest. It cannot be that f > φ there. Continuity would carry that inequality a little way back, and M would fail for some ω below U. So f = φ at α + U.

**13.** Follow the proof with two functions: f(x) = 4x and φ(x) = x³ + 1, between α = 0 and β = 1.

- (a) Check the conditions of the theorem.
- (b) Show, without solving anything, that all ω below 0.25 have the property M.
- (c) Let g(ω) = φ(ω) − f(ω). Show that g falls as ω grows from 0 to 1. Why does that make Bolzano's questions easy to answer here? Find U to four decimals.
- (d) Somebody claims that U is 0.25. Refute it in Bolzano's way, by carrying the inequality a little further. Somebody else claims that U is 0.26. Refute that too.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Both are polynomials and continuous everywhere. f(0) = 0 is below φ(0) = 1. f(1) = 4 is above φ(1) = 2.

(b) For 0 ≤ ω < 0.25 the value 4ω is below 1, and ω³ + 1 is at least 1. So f < φ. This is Bolzano's argument with numbers in it: the gap A at the start is 1, the change of f is Ω = 4ω, the change of φ is Ω′ = ω³, and A + Ω′ − Ω stays positive as long as 4ω < 1.

(c) For 0 ≤ a < b ≤ 1,

$$\begin{aligned} g(b) - g(a) &= (b^3 - a^3) - 4(b - a) \\[4pt] &= (b - a)\,(b^2 + ab + a^2 - 4) \end{aligned}$$

The first bracket is positive. In the second, each of the three products is at most 1, so their sum is at most 3 and the bracket is negative. So g(b) < g(a): the function falls.

Because g falls, "all ω below c have M" holds exactly when g(c) ≥ 0. One value answers each question. For a function that goes up and down this would not be so, and M at c would say nothing about the numbers below c.

Some values: g(0.25) = 0.015625, g(0.3) = −0.173, g(0.26) = −0.0224, g(0.255) = −0.0034, g(0.254) = 0.00039, g(0.2541) = 0.000006, g(0.2542) = −0.00037. So U lies between 0.2541 and 0.2542, and U = 0.2541 to four decimals.

{% include figure.html name="lab8-cross" caption="The two functions of Problem 13. To the left of U the line lies below the curve, and these are the ω that have the property M. At U they are equal." %}

(d) At 0.25 the gap is g(0.25) = 0.0156, and it is positive. Going on by a step h lowers g by at most 4h, because φ does not fall and f rises by exactly 4h. So g stays positive for all h below $$\tfrac{0.0156}{4} = 0.0039$$. All ω below 0.2539 have M, and 0.25 is not the greatest.

At 0.26 the gap is g(0.26) = −0.0224, and it is negative. Going back by a step h raises g by at most 4h. That follows from the formula in (c), where the second bracket lies between −4 and −1. So g is still negative for all steps back below $$\tfrac{0.0224}{4} = 0.0056$$, for instance at ω = 0.256. So not all ω below 0.26 have M.

The same two arguments work at every number except the one where g is 0. There the gap gives no room to carry anything. That is the whole proof of §15.

**Check.** $$0.2541^3 = 0.016406$$, so φ(0.2541) = 1.016406 and f(0.2541) = 1.0164. The two differ by 0.000006.

**Answer:** (a) f(0) = 0 < 1 = φ(0) and f(1) = 4 > 2 = φ(1), and both are continuous. (b) For ω < 0.25, 4ω < 1 ≤ ω³ + 1. (c) g(b) − g(a) = (b − a)(b² + ab + a² − 4) < 0, and U = 0.2541. (d) From 0.25 the inequality carries on by 0.0039. From 0.26 the opposite inequality carries back by 0.0056.

</details>

Bolzano's own proof is longer than this sketch, for a reason that is strange today. He compares f and φ "merely according to their absolute size, that is without regard to a sign". Quantities are sizes for him, and a negative quantity is a size with a direction. So he needs four cases: α and β both positive, both negative, α equal to 0, and α and β of opposite sign, where he looks at the place x = 0 first. Today one function g = φ − f does the work of the pair, as in Problem 2, and there is one case. The price of the shortcut was paid in the meantime: negative numbers had to become numbers like all others.

In §16 he adds a remark. The theorem does not say that there is only one x with f(x) = φ(x). Then:

> For if f α < φ α and f(α + U) = φ(α + U), then indeed f(α + U + ω) > φ(α + U + ω) must hold if ω is taken small enough; that is, the function f x, which before was smaller than φ x, must, soon after the two have become equal, become greater than φ x.

If f becomes smaller than φ again further on, he argues, then there are two more places where they are equal, one on the way back and one on the way to β. And he concludes: "In this way it is clear that the values of x which make f x = φ x must altogether always be present in an odd number."

**14.** Test the remark of §16 with f(x) = x³ + 7x and φ(x) = 5x² + 3, between α = 0 and β = 4.

- (a) Check the conditions of §15.
- (b) Compute f and φ at x = 0, 1, 2, 3 and 4. Where are they equal?
- (c) Find all places where they are equal. Factor φ(x) − f(x).
- (d) Which sentence of the remark is false? What does §12 give at the first such place, and what did Bolzano read into it?
- (e) Repair the claim about the odd number. Then find a pair of functions for which the repaired claim needs one more condition.
- (f) A program looks for the places where f = φ by halving on the sign of φ − f, starting from the interval 0 to 4. Which place does it find? Can it ever find the other one?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Both are polynomials. f(0) = 0 < 3 = φ(0), and f(4) = 64 + 28 = 92 > 83 = φ(4).

(b)

| x | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| f(x) | 0 | 8 | 22 | 48 | 92 |
| φ(x) | 3 | 8 | 23 | 48 | 83 |

They are equal at x = 1 and at x = 3. At x = 2, between the two, f is the smaller one again.

(c) $$\varphi(x) - f(x) = -x^3 + 5x^2 - 7x + 3$$. It is 0 at x = 1, so (x − 1) is a factor, and dividing twice gives

$$\varphi(x) - f(x) = (x - 1)^2\,(3 - x)$$

The only zeros are 1 and 3. The two functions are equal at exactly two places. That is an even number.

(d) The false sentence is that f "must, soon after the two have become equal, become greater". At the first place, α + U = 1, the theorem of §12 gives this: for every ε, not all ω below 1 + ε have the property f < φ. That is true, and the ω that lacks it is 1 itself, where f = φ. Nothing forces f above φ after the place. Here f stays below φ on both sides of 1: the factor (x − 1)² is positive on both sides. Bolzano read "f < φ fails somewhere below U + ε" as "f > φ just after U". It can fail by equality.

{% include figure.html name="lab8-touch" caption="The difference φ − f of Problem 14. At 1 it touches the axis and stays positive. At 3 it crosses. The two functions are equal twice between 0 and 4." %}

(e) Two repairs are in use. Count each place as often as its factor occurs, as [lesson 5.9](/math/advanced-algebra/polynomials-in-depth/) counted the zeros of a polynomial: the place 1 counts twice and the place 3 once, which makes three. Or count only the places where φ − f changes its sign: here that is the place 3 alone, which makes one. Both counts are odd.

The second repair still needs a condition: the number of places must be finite. Two continuous functions can be equal on a whole stretch. Let f be 0 on the interval from 0 to 4, and let φ be 1 − x up to 1, then 0 up to 3, then 3 − x. They satisfy the conditions of §15, and they are equal at every place from 1 to 3. So the repaired sentence reads: if f and φ are equal at finitely many places only, the number of places where their difference changes sign is odd.

(f) Call the difference g. g(0) = 3 and g(4) = −9. The midpoint 2 gives g(2) = 1, which is positive, so the program keeps 2 to 4. Then g(3) = 0: it has found the place 3.

From this start it cannot find the place 1: the first step throws away the half from 0 to 2. And no sign would have told it to look there, because the sign of g does not change at 1: g(0.5) = 0.625 and g(1.5) = 0.375 are both positive. A method that looks at signs sees only crossings. It meets a zero where the curve touches the axis only by luck, when a midpoint hits it exactly, as it would at the first step from −2 to 4. And such zeros are not exotic. They occur whenever two things just touch: a ball that just reaches a height, a beam that just carries a load, a budget that is just met.

**Check.** (2 − 1)²(3 − 2) = 1 = 23 − 22, and (4 − 1)²(3 − 4) = −9 = 83 − 92. Both agree with the table.

**Answer:** (a) f(0) = 0 < 3 and f(4) = 92 > 83. (b) Equal at 1 (both 8) and at 3 (both 48). (c) φ − f = (x − 1)²(3 − x), so exactly two places. (d) The sentence that f must become greater soon after. §12 gives only that f < φ fails somewhere, and it fails by equality. (e) Count with multiplicity, or count the changes of sign, and demand finitely many places. (f) It finds 3. It cannot find 1, unless another start puts a midpoint exactly on it.

</details>

The remark is not used anywhere in what follows. The theorem stands. But here is a great mathematician who has just spent a preface on the false inferences of others, and one page after his main proof he makes one himself, with the words "it is clear". Read the remarks after a theorem with the same care as the theorem.

## Part 6: From two functions to every polynomial

Two steps are left. The first is the third tool. In §17 Bolzano shows that the functions of his title are continuous in the sense of his definition. He takes a function of the form $$a + bx^m + cx^n + \dots + px^r$$ with whole positive exponents and lets x become x + ω. By the binomial theorem of [lesson 5.8](/math/advanced-algebra/binomial-theorem/), the change of the function is ω times a bracket with finitely many terms. He lets S be what comes out when all terms of the bracket, for one definite $$\omega_1$$, are added "as if they all had the same sign". If the change is to be smaller than a given D, he says, take an ω that is smaller than $$\omega_1$$ and also smaller than $$\tfrac{D}{S}$$.

**15.** §17 for the polynomial p(x) = x³ − 4x + 1 at the place x = 2.

- (a) Write the change p(2 + ω) − p(2) as ω times a bracket.
- (b) The binomial theorem gives the bracket term by term, before anything is collected: the terms $$3 \cdot 2^2$$, $$3 \cdot 2 \cdot \omega$$ and $$\omega^2$$ from x³, and the term −4 from −4x. Compute Bolzano's S for $$\omega_1 = 1$$. Which ω does his rule allow for D = 0.01? Test one.
- (c) Collect the bracket and find its largest size for ω between −1 and 1. Which ω would that allow?
- (d) Lesson 8.8 proved that x² is continuous at 3 and ended with δ = min(1, ε/7). Put Bolzano's rule into that form. What are the three moves that the two proofs share?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) p(2) = 8 − 8 + 1 = 1, and

$$p(2 + \omega) = (8 + 12\omega + 6\omega^2 + \omega^3) - (8 + 4\omega) + 1$$

So $$p(2 + \omega) - p(2) = 8\omega + 6\omega^2 + \omega^3 = \omega\,(8 + 6\omega + \omega^2)$$.

(b) With all signs made equal and ω = 1 the terms are 12, 6, 1 and 4, and S = 23. The rule allows every ω that is below 1 and below $$\tfrac{0.01}{23} = 0.000435$$. Test ω = 0.0004: the change is 0.0004 · (8 + 0.0024 + 0.00000016) = 0.0032, which is below 0.01.

(c) The bracket is $$8 + 6\omega + \omega^2$$. For ω from −1 to 1 it lies between 8 − 6 + 1 = 3 and 8 + 6 + 1 = 15. With 15 in place of 23 the rule allows ω below $$\tfrac{0.01}{15} = 0.000667$$.

Bolzano's S is larger than needed because he adds the 12 and the 4 although they have opposite signs and take 4 from each other. He does not care, and he is right not to. The proof needs some ω that works. It does not need the largest. An engineer who sets a tolerance by this rule does care, because a ceiling that is too high by half costs a third of the allowed play.

(d) $$\delta = \min\left(\omega_1, \tfrac{D}{S}\right)$$, here min(1, D/23). The three moves: a promise that keeps ω in a known range, here ω ≤ 1. A ceiling for the factor that multiplies ω on that range, here S. And a division of the tolerance by the ceiling. Lesson 8.8 made the same three: the promise, the ceiling, and the smaller of two numbers at the end. Bolzano's D is the ε, his bound for ω is the δ, and his proof of 1817 is a proof with ε and δ in every respect but the letters.

**Check.** With ω = 0.0004 directly: 2.0004³ = 8.004801, minus 4 · 2.0004 = 8.0016, plus 1 gives 1.003201. The change from p(2) = 1 is 0.0032.

**Answer:** (a) ω (8 + 6ω + ω²). (b) S = 23, so ω < 0.000435, and ω = 0.0004 changes p by 0.0032. (c) At most 15, which allows ω < 0.000667. (d) δ = min(1, D/23): a promise, a ceiling, a division.

</details>

The last paragraph, §18, is the theorem of the title, stated for a polynomial that is positive for x = α and negative for x = β. The proof is short. If α and β have the same sign, each term of the polynomial keeps its sign on the whole stretch between them. So Bolzano collects the positive terms into one function and the negative terms, as sizes, into another. Both are of the form of §17, so both are continuous. The polynomial is positive where the first is the greater and negative where the second is. By §15 they are equal somewhere between, and there the polynomial is 0. If α and β have opposite signs, he looks at the value at x = 0 first.

**16.** §18 for p(x) = x³ − 4x + 1.

- (a) Compute p at −3, −2, −1, 0, 1 and 2. Between which whole numbers does p have zeros, and how many are there in all?
- (b) Between 1 and 2, split p as Bolzano does and check the conditions of §15. Which pair comes out between 0 and 1?
- (c) Between −3 and −2 both ends are negative. Write x = −t and split again, with sizes.
- (d) Why can the split not be used directly between −1 and 1? What does Bolzano do?
- (e) Find the three zeros to three decimals. Then check them with the sum and the product of the zeros from lesson 5.9.

<details class="check" markdown="1">
<summary>Solution</summary>

(a)

| x | −3 | −2 | −1 | 0 | 1 | 2 |
| --- | --- | --- | --- | --- | --- | --- |
| p(x) | −14 | 1 | 4 | 1 | −2 | 1 |

The sign changes between −3 and −2, between 0 and 1, and between 1 and 2. A polynomial of degree 3 has at most three zeros, so there is exactly one in each of the three stretches.

(b) For positive x the positive terms are x³ and 1, and the negative term has the size 4x. So φ(x) = x³ + 1 and f(x) = 4x. At 2: f = 8 is below φ = 9. At 1: f = 4 is above φ = 2. The conditions of §15 hold with α = 2 and β = 1, and the theorem does not mind which end is called α. Between 0 and 1 the same split gives the pair of Problem 13, with f(0) = 0 < 1 and f(1) = 4 > 2. So the U of Problem 13, 0.2541, is a zero of p.

(c) With x = −t and t between 2 and 3, p = −t³ + 4t + 1. The positive terms are 4t and 1, and the negative term has the size t³. So take f(t) = t³ and φ(t) = 4t + 1. At t = 2: f = 8 is below φ = 9. At t = 3: f = 27 is above φ = 13. §15 gives a t between 2 and 3 with t³ = 4t + 1, and x = −t is a zero of p.

(d) The split into positive and negative terms depends on the sign of x. For positive x the term x³ is positive and −4x is negative, and for negative x it is the other way round. On a stretch that contains 0 no single split works. Bolzano looks at x = 0. Here p(0) = 1 is positive, like p(−1) = 4. So the change of sign is between 0 and 1, where both ends are not negative, and the split of (b) applies.

(e) The zero between 0 and 1 is 0.254. For the others, try values. p(1.8) = −0.368 and p(1.9) = 0.259. Then p(1.86) = −0.0051 and p(1.861) = 0.0012, so the zero is 1.861 to three decimals. On the other side p(−2.2) = −0.848 and p(−2.1) = 0.139. Then p(−2.115) = −0.0009 and p(−2.114) = 0.0085, so the zero is −2.115.

Lesson 5.9: for x³ + bx² + cx + d the zeros add up to −b and their product is −d. Here b = 0 and d = 1. The sum is −2.115 + 0.254 + 1.861 = 0.000. The product is (−2.115)(0.254)(1.861) = −0.9997, which is −1 up to the rounding.

**Check.** p(0.254) = 0.016387 − 1.016 + 1 = 0.0004, close to 0 and positive, and p(0.255) = −0.0034. The zero lies between the two, nearer to 0.254.

**Answer:** (a) −14, 1, 4, 1, −2, 1. One zero in each of the stretches −3 to −2, 0 to 1 and 1 to 2. (b) φ = x³ + 1 and f = 4x, with 8 < 9 at 2 and 4 > 2 at 1. Between 0 and 1 it is the pair of Problem 13. (c) f = t³ and φ = 4t + 1, with 8 < 9 and 27 > 13. (d) The split changes at 0, so he looks at p(0) first. (e) −2.115, 0.254 and 1.861, with the sum 0 and the product −1.

</details>

That is the whole paper. Sixty pages for a sentence that a drawing shows in a second.

**17.** Take stock.

- (a) Which paragraph rests on which? Put §5, §7, §12, §15, §17 and §18 into a chain, with the definition of continuity and the binomial theorem as outside supports.
- (b) Which link is not proved? If it is taken as given, is every other step sound?
- (c) This lab found four flaws in the print: the gap in the proof of §7, the false remark of §16, the two slips on page 46, and one more that you have not seen yet: the print of 1817 heads the paragraph after §16 as "§. 7." Sort the four by what they do to the result.
- (d) The preface demanded a proof that gives the ground and uses no geometry. Does the paper deliver that?

<details class="check" markdown="1">
<summary>Solution</summary>

(a)

{% include figure.html name="lab8-chain" caption="What rests on what in the paper of 1817. An arrow points from a paragraph to the one that uses it. The box with the broken edge is the link that is stated and not proved." %}

§5 shows that sums which fall like a geometric progression satisfy the condition of §7. §7 gives such sums a limit. §12 uses that for the sum of the halvings and gets the greatest U. §15 uses §12 and the definition of continuity and gets the place where two functions are equal. §17 uses the binomial theorem and shows that polynomials with positive terms are continuous. §18 puts §15 and §17 together.

(b) §7. Its proof shows how the limit is computed and that there is only one, and takes for granted that there is one. With §7 as a given, every later step is sound. Today §7 is itself proved from the least upper bound property, and Problem 11 showed that this property is §12. So within the paper the order could be turned round: take §12 as the given, and §7 follows. One of the two must be given. That is what "the real numbers are complete" means.

(c) The gap in §7 touches the foundation. The result stands only because the missing piece is true and was supplied later. The remark of §16 is false, and nothing rests on it. The slips on page 46 and the heading "§. 7." are the typesetter's and are repaired by reading. So: one flaw that needed fifty years of mathematics, one that needs a warning in the margin, and two that need a pencil. A reader who reports all four in one list with equal weight has not understood the paper.

(d) Largely, yes. No step uses a drawing, a motion or time. The ground of the theorem is laid bare: continuity as a statement about differences, and a property of the numbers themselves, which is §12. The one thing the paper could not deliver was the ground of that ground. Bolzano saw exactly where a proof was needed, and he wrote one. That it has a gap he does not say. But nobody before him had seen that there was anything to be proved at this place.

**Check.** The chain agrees with the uses in this lab: Problem 10 used §5 for the halvings, Problem 13 used §12 inside §15, and Problem 16 used §15 and §17 inside §18.

**Answer:** (a) §5 to §7 to §12 to §15 to §18, with the definition of continuity into §15, and the binomial theorem into §17 and §17 into §18. (b) §7. With it as given the rest is sound. (c) §7 touches the foundation, §16 is false and unused, the other two are misprints. (d) Yes, except for the existence of the limit in §7.

</details>

## Part 7: The wrong letter

Knuth's letter to the editor of a newsletter for theoretical computer science begins:

> Most of us have gotten accustomed to the idea of using the notation O(f(n)) to stand for any function whose magnitude is upper-bounded by a constant times f(n), for all large n.

Then comes the complaint. People "have occasionally been using the O-notation for lower bounds, for example when they reject a particular sorting method 'because its running time is O(n²).' I have seen instances of this in print quite often, and finally it has prompted me to sit down and write a Letter to the Editor about the situation."

**18.** "Because its running time is O(n²)."

- (a) Sorting by merging needs about $$n \log_2 n$$ comparisons, as the program of lesson 8.6 measured. Is its running time O(n²)? What follows for the quoted reason?
- (b) What did the authors of such sentences mean? Write the sentence correctly.
- (c) Sorting by insertion needs n − 1 comparisons for a list that is already in order, and $$\tfrac{n(n-1)}{2}$$ for a list in the reverse order, which is the worst case. For each of the two counts say whether it is O(n²), Ω(n²), Θ(n²), O(n) and Ω(n). Which of the five statements hold for the number of comparisons on **every** input?
- (d) The documentation of a library says: "Looking up a key takes O(n) time." A colleague concludes that lookups are slow for large n. Is the conclusion justified? What would you ask?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Yes. $$\log_2 n \le n$$ for all n ≥ 1, so $$n \log_2 n \le n^2$$, and the witnesses are C = 1 and n₀ = 1. Merging is O(n²). It is also O(n³) and O(2ⁿ). So is every method that anyone would use. "It is O(n²)" says that a method is at most that bad. Nobody rejects something for being at most that bad.

(b) They meant that the running time is at least of the order n², at least for some inputs. Correct: "because its running time is Ω(n²) in the worst case", or with both sides, "Θ(n²) in the worst case".

(c)

| count | O(n²) | Ω(n²) | Θ(n²) | O(n) | Ω(n) |
| --- | --- | --- | --- | --- | --- |
| best case, n − 1 | yes | no | no | yes | yes |
| worst case, n(n − 1)/2 | yes | yes | yes | no | yes |

For every input the count lies between the two. So it is O(n²) and Ω(n), and nothing else in the table can be said without naming the input. "Insertion sort is Θ(n²)" is false as it stands and true with "in the worst case" added. For random lists lesson 8.6 measured about $$\tfrac{n^2}{4}$$, so "on average" makes it true as well.

Note what the table shows. O does not mean "worst case" and Ω does not mean "best case". Each sign can be put on each count. One says which count is meant, and the other says in which direction it is bounded.

(d) No. A lookup that takes the same 50 nanoseconds for every n is O(n) too. The sentence gives an upper bound, and from an upper bound nothing follows about slowness. Ask whether the bound is reached: is the time Θ(n) in the worst case, and how common is the worst case? Many writers say O where they have Θ in mind. That is the habit against which the letter was written. A reader cannot know which was meant and has to ask or measure.

**Check.** For (c) with n = 1,000: the best case is 999, the worst is 499,500, and n² is 1,000,000. The worst case is between 0.49 n² and 0.5 n². The best case is 0.001 n², and that factor goes to 0 as n grows.

**Answer:** (a) Yes, with C = 1. So being O(n²) is no reason to reject anything. (b) "Its running time is Ω(n²) in the worst case." (c) Best case: O(n²), O(n), Ω(n). Worst case: O(n²), Ω(n²), Θ(n²), Ω(n). For every input: O(n²) and Ω(n). (d) No. Ask whether the bound is reached.

</details>

Knuth then reports what he found in the library. The sign O appears first, as far as Landau knew, in a book by Bachmann of 1894. Landau invented the small o. The sign Ω was introduced by Hardy and Littlewood in a paper of 1914, as a "new" notation. After talking with people about it "for several years", Knuth proposes these definitions:

> O(f(n)) denotes the set of all g(n) such that there exist positive constants C and n₀ with $$\lvert g(n)\rvert \le Cf(n)$$ for all n ≥ n₀.
>
> Ω(f(n)) denotes the set of all g(n) such that there exist positive constants C and n₀ with $$g(n) \ge Cf(n)$$ for all n ≥ n₀.
>
> Θ(f(n)) denotes the set of all g(n) such that there exist positive constants C, C′, and n₀ with $$Cf(n) \le g(n) \le C'f(n)$$ for all n ≥ n₀.

He adds how to say them aloud: "order at most f(n)", "order at least f(n)" and "order exactly f(n)". These are the definitions of lesson 8.6, with its witnesses. The Θ, he writes, "was suggested to me independently by Bob Tarjan and by Mike Paterson". A page later he points at something that a quick reader misses:

> Note that there is a slight lack of symmetry in the above definitions of O, Ω, and Θ, since absolute value signs are used on g(n) only in the case of O. This is not really an anomaly, since O refers to a neighborhood of zero while Ω refers to a neighborhood of infinity.

**19.** Witnesses. Program A needs 4n² + 7 steps for an input of the size n, and program B needs n² + 100n. Let g(n) = 3n² − 100n + 7 be the number of steps that B saves.

- (a) From which n on is B the faster one?
- (b) Show that g is Θ(n²). Use the lower constant C = 2 and find the smallest n₀ that goes with it.
- (c) Now take C = 2.9. Which n₀ goes with it? Is there a largest usable C? Which paragraph of Bolzano's paper describes this situation?
- (d) Why do the bars stand in the definition of O and not in that of Ω? Try both definitions on h(n) = −n², first as they are and then with the bars moved.
- (e) Show from the definitions that a function which is positive for all large n is Θ(f) exactly if it is both O(f) and Ω(f).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) g(33) = 3,267 − 3,300 + 7 = −26 and g(34) = 3,468 − 3,400 + 7 = 75. For n ≥ 34 the term 3n² gains on 100n with every step, so g stays positive. B is faster from n = 34 on. Below that, A is.

(b) Upper side: −100n + 7 is negative for n ≥ 1, so g(n) ≤ 3n². C′ = 3 works for every n. Lower side: g(n) ≥ 2n² means n² − 100n + 7 ≥ 0, and that is n(n − 100) ≥ −7. For n = 100 the left side is 0, and for n = 99 it is −99. So it holds from n₀ = 100 on, and not before. In numbers, g(99) = 19,510 is below 2 · 99² = 19,602, and g(100) = 20,007 is above 2 · 100² = 20,000.

So $$2n^2 \le g(n) \le 3n^2$$ for all n ≥ 100, and g is Θ(n²).

{% include figure.html name="lab8-witness" caption="The saving g between the two curves 2n² and 3n². Below n = 34 it is negative. It stays under 3n² everywhere, and it gets above 2n² only at n = 100. A definition with n₀ does not care what happens before." %}

(c) g(n) ≥ 2.9n² means 0.1n² − 100n + 7 ≥ 0. At n = 1,000 the left side is 100,000 − 100,000 + 7 = 7. At n = 999 it is 99,800.1 − 99,900 + 7 = −92.9. So n₀ = 1,000. The closer C is to 3, the later the bound starts to hold.

C = 3 is not usable: g(n) ≥ 3n² would need −100n + 7 ≥ 0, which fails for every n ≥ 1. Every C below 3 is usable. So there is no largest usable C. This is §13: the property "C is a usable constant" belongs to all C below 3, there is no greatest C that has it, and the U of §12 is 3. The 3 is the limit of $$\tfrac{g(n)}{n^2}$$, and Θ never asks for it.

(d) h(n) = −n². By the definitions as they are: is h in O(n)? $$\lvert h(n)\rvert = n^2$$ is not at most Cn for large n, so no. Is h in Ω(n²)? −n² ≥ Cn² fails for every positive C, so no. Both answers are sensible. As an error term, h is large. As a cost, h is not large, and it is not a cost at all.

Now move the bars. Without bars in O, h(n) ≤ C · 1 holds with any C, and −n² would be O(1): an error of the size n² would be called bounded. With bars in Ω, $$\lvert h(n)\rvert \ge n^2$$ holds, and −n² would be "of order at least n²", which for a cost is nonsense.

So the bars follow the use. O is used for error terms, which are small and may have either sign. That is what "a neighborhood of zero" means. Ω is used for costs and other quantities that grow, and they are positive: "a neighborhood of infinity". For g the bars make no difference, because n₀ can be put past the last negative value.

(e) If $$Cf(n) \le g(n) \le C'f(n)$$ for n ≥ n₀, the left half is the condition for Ω, and the right half, with g positive, is $$\lvert g(n)\rvert \le C'f(n)$$, the condition for O. The other way: if g is in Ω(f) with the witnesses C and n₁, and in O(f) with C′ and n₂, both inequalities hold from the larger of n₁ and n₂ on, and that is the condition for Θ.

**Check.** g(1,000) = 3,000,000 − 100,000 + 7 = 2,900,007, which is above 2.9 · 1,000² = 2,900,000 by 7.

**Answer:** (a) From n = 34. (b) 2n² ≤ g(n) ≤ 3n² for n ≥ 100. (c) n₀ = 1,000. Every C below 3 is usable and 3 is not, as in §13. (d) O bounds the size of error terms of either sign, Ω bounds positive quantities from below. (e) Split the double inequality, or take the larger n₀.

</details>

## Part 8: Two Omegas

The sign Ω was not new, and its old meaning was another one. Knuth:

> Unfortunately, Hardy and Littlewood didn't define Ω(f(n)) as I wanted them to; their definition was a negation of o(f(n)), namely a function whose absolute value exceeds Cf(n) for infinitely many n, when C is a sufficiently small positive constant. For all the applications I have seen so far in computer science, a stronger requirement (replacing "infinitely many n" by "all large n") is much more appropriate.

He changes the definition of two famous mathematicians, and he says why he feels free to do so: their definition "is by no means in wide use", and there are other ways to say what they wanted to say.

**20.** Infinitely many n, or all large n. A list keeps its items in one block of memory. When an item arrives and the block is full, a block of twice the size is taken and all items are moved over. The first block holds one item. Count one step for each item that is written or moved. Then the n-th append costs c(n) = n steps if n − 1 is a power of two, which is the case for n = 2, 3, 5, 9, 17 and so on, and c(n) = 1 step otherwise.

- (a) Write down c(1) to c(9) and their sum.
- (b) Which of these hold: c(n) = O(n), c(n) = O(1), c(n) = Ω(1), c(n) = Ω(n) by Knuth's definition, c(n) = Ω(n) by the definition of Hardy and Littlewood?
- (c) Somebody argues: "Each append is Ω(n), so n appends are Ω(n²)." Under which definition is the first half true? Find a formula for the total T(n) of the first n appends, compute T(100), T(1,000) and T(1,000,000), and judge the conclusion.
- (d) Show that with Knuth's definition the argument of (c) would be sound. Then say what the definition of Hardy and Littlewood is good for. Use the words of the quotation: "a negation of o".
- (e) Two programs use this list. One fills it with a million items overnight. The other appends one item for every sample of a sound signal and must be done before the next sample comes. Which statement about c does each of them need?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1, 2, 3, 1, 5, 1, 1, 1, 9. The sum is 24.

(b) c(n) ≤ n, so c(n) = O(n) holds. c(n) = O(1) fails, because c takes the values 3, 5, 9, 17 and so on, which pass every bound. c(n) ≥ 1, so c(n) = Ω(1) holds. Knuth's Ω(n) fails: for any C > 0, all the n with c(n) = 1 and n above $$\tfrac1C$$ have c(n) < Cn, and there are such n beyond every n₀. The Ω(n) of Hardy and Littlewood holds: c(n) ≥ n for infinitely many n.

(c) The first half is true under the definition of Hardy and Littlewood only. For the total, every append costs 1 for writing its own item. In addition the appends number 2, 3, 5, 9 and so on move 1, 2, 4, 8 and so on items. Let $$2^K$$ be the largest power of two that is at most n − 1. Then

$$\begin{aligned} T(n) &= n + (1 + 2 + 4 + \dots + 2^K) \\[4pt] &= n + 2^{K+1} - 1 \end{aligned}$$

For n = 100, K = 6 and T = 100 + 127 = 227. For n = 1,000, K = 9 and T = 1,000 + 1,023 = 2,023. For n = 1,000,000, K = 19 and T = 1,000,000 + 1,048,575 = 2,048,575.

Since $$2^K \le n - 1$$, the total is at most n + 2(n − 1) − 1, which is below 3n. And it is at least n. So T(n) = Θ(n). A million appends cost about two million steps, and not the 500 billion that Ω(n²) would suggest. The conclusion is false.

{% include figure.html name="lab8-append" caption="The cost of each of the first 40 appends as a bar, and the running total as a line of dots between the two straight lines n and 3n. The tall bars are rare enough that the total never leaves the corridor." %}

(d) Suppose c(k) ≥ Ck for **all** k from n₀ on. Then for n ≥ 2n₀ the appends from $$\tfrac n2$$ to n alone cost at least $$\tfrac n2 \cdot C \cdot \tfrac n2 = \tfrac{C}{4} n^2$$. So T(n) = Ω(n²). Lower bounds that hold for all large n can be added up. Lower bounds that hold now and then cannot, and running times are sums.

The older definition answers another question: can an upper bound be improved? c(n) = O(n) is true. Could it be replaced by something smaller, by c(n) = o(n)? No, because $$\tfrac{c(n)}{n}$$ is 1 again and again and does not go to 0. That is what "Ω(n) for infinitely many n" says: not o(n). Hardy and Littlewood wanted a sign for "this estimate cannot be improved". Knuth wanted a sign for "at least this much, always". Each definition fits its question, and one sign cannot carry both.

(e) The night job needs the total: T(n) = Θ(n), at most 3 steps per append on average. The average over a long run has its own name, the amortised cost. The single expensive appends do not matter there.

The sound program needs the worst single append. With a million items in the list, one append in a while moves all of them, and the next sample does not wait. Here the statement that counts is that c(n) reaches n again and again, and that is the old Ω. The average says nothing about it. A program that must answer every time within a fixed delay is judged by its worst step. It must avoid the big move, for instance by taking its block of memory in full before it starts.

**Check.** T(9) by the formula: K = 3, so 9 + 15 = 24, the sum of (a).

**Answer:** (a) 1, 2, 3, 1, 5, 1, 1, 1, 9, with the sum 24. (b) O(n) and Ω(1) hold. O(1) and Knuth's Ω(n) fail. The Ω(n) of Hardy and Littlewood holds. (c) T(n) = n + $$2^{K+1}$$ − 1, which gives 227, 2,023 and 2,048,575. T(n) is below 3n, so the conclusion is false. (d) Bounds for all large n add up. The older Ω says that O(n) cannot be improved to o(n). (e) The night job needs T(n) = Θ(n). The sound program needs the worst single append, which is n again and again.

</details>

## Part 9: A sign that runs one way, and its rivals

Knuth defines O(f(n)) as a set of functions and thanks Ron Rivest for the idea. Then a formula with an O in it is a statement about sets, and that explains an old oddity:

> The phenomenon of one-way equalities arises in this connection, i.e., we write $$1 + O(n^{-1}) = O(1)$$ but not $$O(1) = 1 + O(n^{-1})$$. The equal sign here really means ⊆ (set inclusion), and this has bothered many people who propose that we not be allowed to use the = sign in this context.

He wants to keep the sign all the same, because thousands of mathematicians have used it for many years and understand it well enough. Lesson 8.6 put it as: the equals sign runs one way.

**21.** Read "=" as "is contained in".

- (a) Show that every member of 1 + O(1/n) is a member of O(1). Then find a member of O(1) that is not in 1 + O(1/n), and one that goes to 1 and still is not.
- (b) Which of these are true when "=" is read as ⊆? Give a member that fails for each false one.
- (c) A derivation is a chain A = B = C = D of such steps. What does it prove? What does it not prove?

The seven statements for (b):

$$\begin{aligned} &\text{(i)}\ \ O(n) = O(n^2) \\[4pt] &\text{(ii)}\ \ O(n^2) = O(n) \\[4pt] &\text{(iii)}\ \ n + O(1) = O(n) \\[4pt] &\text{(iv)}\ \ O(n) + O(n) = O(n) \\[4pt] &\text{(v)}\ \ O(n) - O(n) = 0 \\[4pt] &\text{(vi)}\ \ e^{O(1)} = O(1) \qquad \text{(vii)}\ \ e^{O(\ln n)} = O(n) \end{aligned}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A member of 1 + O(1/n) is a function 1 + g(n) with $$\lvert g(n)\rvert \le \tfrac{C}{n}$$ for n ≥ n₀. Then $$\lvert 1 + g(n)\rvert \le 1 + C$$ for those n, so it is in O(1).

The constant function 2 is in O(1). It is not in 1 + O(1/n), because 2 − 1 = 1 is not at most $$\tfrac Cn$$ for large n. And $$1 + \tfrac{1}{\sqrt n}$$ is in O(1) and goes to 1, and still is not in 1 + O(1/n): $$\tfrac{1}{\sqrt n} \le \tfrac Cn$$ would mean $$\sqrt n \le C$$ for all large n.

(b) (i) True: $$\lvert g\rvert \le Cn \le Cn^2$$. (ii) False: n² is in O(n²) and not in O(n). (iii) True: $$\lvert n + g\rvert \le n + C \le (1 + C)n$$. (iv) True: the sum of two functions that are at most Cn and C′n in size is at most (C + C′)n. (v) False. The two signs O(n) stand for two different unknown functions. With n and 2n the difference is −n. The true statement is O(n) − O(n) = O(n). (vi) True: if $$\lvert g\rvert \le C$$ then $$e^g \le e^C$$, a constant. (vii) False: 2 ln n is in O(ln n), and $$e^{2\ln n} = n^2$$ is not in O(n). A constant factor in the exponent is a power outside. Lesson 8.6 said that exponentials magnify. The true statement is that $$e^{O(\ln n)}$$ is at most some power of n.

(c) Each step is an inclusion, and inclusions can be chained: A ⊆ B ⊆ C ⊆ D gives A ⊆ D. So the chain proves that the thing at the left end, which is usually one definite function, belongs to the set at the right end. It does not prove anything from right to left. And information is lost at every step and never comes back: once a term has become an O, nothing later in the chain can know its sign or its exact size.

**Check.** For (vii) with numbers: at n = 1,000, $$e^{2\ln n}$$ is 1,000,000, a thousand times n, and the factor grows with n.

**Answer:** (a) $$\lvert 1 + g\rvert \le 1 + C$$. The function 2 is not in 1 + O(1/n), and neither is $$1 + \tfrac{1}{\sqrt n}$$. (b) True: (i), (iii), (iv), (vi). False: (ii), (v), (vii). (c) That the left end belongs to the set at the right end, and nothing in the other direction.

</details>

Near the end of the letter Knuth looks at the competition. Before there was an O, Paul du Bois-Reymond had written, in 1871, a relation sign between two positive functions for what is now f = o(g). Hardy added more signs: one for f = O(g), one for f = Θ(g), one for the case that $$\tfrac{f(n)}{g(n)}$$ has a limit that is neither 0 nor ∞. Knuth calls this notation "excellent" and quotes a theorem of Hardy about functions "built up recursively from the ordinary arithmetic operations and the exp and log functions": for any two of them exactly one of three things holds. Either f = o(g), or g = o(f), or their quotient has a limit that is neither 0 nor ∞.

Then he notes that later writers bent the notation. Vinogradov writes f(n) ≪ g(n) where Hardy's sign would say f = O(g):

> thus, Vinogradov is comfortable with the formula $$200^2 \ll \tbinom{n}{2}$$, while I am not.

**22.** The rivals.

- (a) Is Vinogradov's formula true, in the sense 200² = O of the binomial coefficient? Name witnesses. For which n is 200² in fact the larger of the two? Knuth does not say what makes him uncomfortable. What might it be?
- (b) Hardy's theorem says that $$(\ln n)^{\ln n}$$ and n² can be compared. Which one is of the smaller order? From which n on is it also the smaller number?
- (c) Lesson 8.6 had a pair that cannot be compared: the function that is n for even n and n² for odd n, and $$n^{1.5}$$. Why does Hardy's theorem not apply? What does the theorem tell you about where to expect such trouble?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tbinom n2 = \tfrac{n(n-1)}{2}$$ passes every bound, and 200² = 40,000 is a constant. So the formula is true. With C = 1 the witness n₀ is 284: $$\tbinom{284}{2} = 40{,}186$$, while $$\tbinom{283}{2} = 39{,}903$$. For all n up to 283 the left side is the larger number.

A guess at the discomfort, and it is this page's guess: the sign ≪ looks like "much less than", and here it stands between a number and something that is smaller than it for the first 283 values of n. Worse, 200² ≪ 1 is just as true, because a constant is O(1). A sign that looks like a statement about sizes and is in truth a statement about what happens in the long run, up to a factor, invites the reader to believe more than is said. The O at least does not look like an inequality.

(b) Write both as powers of e: $$(\ln n)^{\ln n} = e^{\ln n \cdot \ln\ln n} = n^{\ln\ln n}$$, and $$n^2$$. The exponent ln ln n passes every bound, so n² is of the smaller order: $$n^2 = o\left((\ln n)^{\ln n}\right)$$.

n² is the smaller number as soon as ln ln n > 2, which means $$n > e^{e^2} = e^{7.389} = 1{,}618.2$$. So from n = 1,619 on. Before that the function of the larger order is the smaller one: at n = 1,000 it is $$1{,}000^{1.9326} = 628{,}000$$ against 1,000,000. Lesson 8.6 warned how late the long run can begin. Here it begins at 1,619, and the lead grows slowly: at n = 1,000,000 the exponent is still only 2.63.

(c) The function with the two cases is not built from arithmetic, exp and log alone. It needs a rule that looks at whether n is even. Hardy's theorem says that as long as two functions are written with +, −, ·, ÷, exp and log only, one of them wins in the long run or their ratio settles on a number. So functions that cannot be compared in this way need something that swings: a case distinction, a (−1)ⁿ, a sine or a cosine, or a rounding to whole numbers. The last is the most frequent one in programs. The total T(n) of Problem 20 holds a power of two that jumps, and its quotient with n swings between 2 and 3 for ever. When a cost function in a paper contains none of these, you can sort it into the ladder of lesson 8.6 without fear.

**Check.** For (b): ln 1,619 = 7.38956 and ln 7.38956 = 2.00007, just above 2. And ln 1,618 = 7.38895 with ln 7.38895 = 1.99999, just below.

**Answer:** (a) True, with C = 1 and n₀ = 284. For n ≤ 283 the constant is larger. The sign looks like "much less" and says only "at most a constant times, in the long run". (b) n² is of the smaller order, and it is the smaller number from n = 1,619 on. (c) The two-case function is not built from arithmetic, exp and log. Trouble comes only from things that swing.

</details>

One more passage. The three signs, Knuth says, are meant for the vast majority of applications, but not for every need:

> For example, if you are dealing with a function like $$(\log\log n)^{\cos n}$$ you might want a notation for "all functions which oscillate between log log n and 1/log log n where these limits are best possible". In such a case, a local notation for the purpose, confined to the pages of whatever paper you are writing at the time, should suffice; it isn't necessary to worry about standard notations for a concept unless that concept arises frequently.

**23.** A function that fits no sign. Take natural logarithms, so the function is $$w(n) = (\ln\ln n)^{\cos n}$$.

- (a) Compute w(22), w(44), w(355) and w(710). Why are these four n good places to look? Remember $$\tfrac{22}{7}$$ and $$\tfrac{355}{113}$$.
- (b) Take as given that for whole numbers n the value cos n comes as close to 1 and to −1 as you like, again and again. Is w in O(1)? In Ω(1), by Knuth's definition? Is it Θ of anything on the ladder of lesson 8.6?
- (c) For which n is ln ln n above 3, and for which above 4? What does that say about w when n is the size of an input?
- (d) When is it right to invent a notation, by Knuth's rule?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac{22}{7}$$ and $$\tfrac{355}{113}$$ are close to π. So 22 is close to 7π and 355 is close to 113π, both odd multiples of π, where the cosine is −1. Their doubles 44 and 710 are close to even multiples, where it is 1.

| n | cos n | ln ln n | w(n) |
| --- | --- | --- | --- |
| 22 | −0.99996 | 1.1285 | 0.8861 |
| 44 | 0.99984 | 1.3308 | 1.3308 |
| 355 | −1.00000 | 1.7702 | 0.5649 |
| 710 | 1.00000 | 1.8818 | 1.8818 |

At 44 and 710 the function is ln ln n to four decimals, and at 22 and 355 it is one divided by that.

(b) Again and again cos n is above $$\tfrac12$$. There w(n) is at least $$\sqrt{\ln\ln n}$$, which passes every bound. So w is not in O(1). Again and again cos n is below $$-\tfrac12$$. There w(n) is at most $$\tfrac{1}{\sqrt{\ln\ln n}}$$, which goes to 0. So w is below every positive constant again and again, and it is not in Ω(1). It is in O(log log n) and in $$\Omega\left(\tfrac{1}{\log\log n}\right)$$, and the two bounds are far apart. No rung f of the ladder makes it Θ(f). The constant rung fails, because w is not in O(1). Every other rung passes every bound, and w comes back below 1 again and again. (Every positive function is Θ of itself, so f = w would do. That says nothing.) And it is the cosine that does it, in agreement with Problem 22.

(c) ln ln n > 3 needs $$n > e^{e^3} = e^{20.086} = 5.3 \cdot 10^8$$. And ln ln n > 4 needs $$n > e^{e^4} = e^{54.598} = 5.1 \cdot 10^{23}$$, which is far more than the size of any input that a program has ever been given. So as long as n counts something, such as items, bytes or steps, w stays between about $$\tfrac14$$ and 4. (A number can be larger than any count. For n = 10¹⁰⁰, ln ln n is 5.4, and for the numbers of 600 digits in cryptography it is 7.2.) In theory it is unbounded, and in practice it is a constant that wobbles. The same holds for a factor log log n in the running time of an algorithm: against a method without that factor, the constants decide and the order does not. The order of growth is a statement about the long run, and for log log n the long run does not fit into the universe.

(d) When the concept is needed often. For a thing that comes up once, say it in words, in the paper where it comes up. Every new sign costs every reader some effort, and a sign pays that back only through use. The same test applies to a helper function in a program and to an abbreviation in a report.

**Check.** For (a): 7π = 21.9911, so 22 is 0.0089 past it, and cos 0.0089 = 0.99996. And 113π = 354.99997.

**Answer:** (a) 0.8861, 1.3308, 0.5649 and 1.8818. The four n are close to whole multiples of π. (b) Not O(1), not Ω(1), not Θ of anything simple. It lies between 1/ln ln n and ln ln n. (c) Above 5.3 · 10⁸ and above 5.1 · 10²³. For every n that is the size of an input, w is between about 1/4 and 4. (d) Only when the concept comes up often.

</details>

## Part 10: Five lines

Why not replace O by Hardy's relation signs, which have none of the trouble with the equals sign? Knuth's answer is the reason why O has survived every reform:

> The main reason why O is so handy is that we can use it right in the middle of formulas (and in the middle of English sentences, and in tables which show the running times for a family of related algorithms, etc.).

A relation sign forces everything except the function that is estimated onto one side. With O the unknown part can sit inside a formula, and the calculation goes on around it. He gives an example and says that it "would be extremely cumbersome in relational notation". Here it is, with the missing bracket at the end restored and the lines numbered:

$$\begin{aligned} \left(1 + \frac{H_n}{n}\right)^{H_n} &= \exp\left(H_n \ln\left(1 + \frac{H_n}{n}\right)\right) &&(1) \\[4pt] &= \exp\left(H_n\left(\frac{H_n}{n} + O\left(\frac{\log n}{n}\right)^{2}\right)\right) &&(2) \\[4pt] &= \exp\left(\frac{H_n^{\,2}}{n} + O\left(\frac{(\log n)^3}{n^2}\right)\right) &&(3) \\[4pt] &= \exp\left(\frac{(\ln n + \gamma)^2}{n} + O\left(\frac{(\log n)^3}{n^2}\right)\right) &&(4) \\[4pt] &= \left(1 + O\left(\frac{(\log n)^3}{n^2}\right)\right) e^{(\ln n + \gamma)^2/n} &&(5) \end{aligned}$$

Knuth gives no reasons for the steps. He calls such derivations "simple". Each "=" after the first is an inclusion in the sense of Problem 21.

**24.** Supply the reasons.

- (a) Line 1 is the meaning of a power with any exponent. For line 2 you need a fact about ln(1 + x) for small x and a fact about the size of $$H_n$$. State both, with the lessons that hold them.
- (b) Get line 3 from line 2.
- (c) Line 4 replaces $$H_n$$ by ln n + γ. How good is that replacement? Lesson 8.5 showed that $$H_n - \ln n$$ falls to γ. Show that it is above γ by less than $$\tfrac1n$$, and then get line 4. What would happen to the result if only $$H_n = \ln n + O(1)$$ were known?
- (d) Get line 5 from line 4.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Lesson 8.6 proved $$e^y \ge 1 + y$$ for every y. With y = x it gives ln(1 + x) ≤ x. With $$y = -\tfrac{x}{1 + x}$$ it gives $$e^{-x/(1+x)} \ge \tfrac{1}{1 + x}$$, and so $$\ln(1 + x) \ge \tfrac{x}{1 + x}$$. For $$x = \tfrac1n$$ these two are the cage of lesson 8.5. The lower end is $$x - \tfrac{x^2}{1 + x}$$, so for x ≥ 0

$$0 \le x - \ln(1 + x) \le x^2$$

That is ln(1 + x) = x + O(x²), as the table of lesson 8.6 has it. Here $$x = \tfrac{H_n}{n}$$, and that goes to 0, because $$H_n \le 1 + \ln n$$: lesson 8.5 showed that $$H_n - \ln n$$ falls, and it starts at 1. The same bound gives $$H_n = O(\log n)$$, so $$x^2 = O\left(\left(\tfrac{\log n}{n}\right)^2\right)$$. Together:

$$\ln\left(1 + \frac{H_n}{n}\right) = \frac{H_n}{n} + O\left(\frac{(\log n)^2}{n^2}\right)$$

(b) Multiply the bracket of line 2 by $$H_n$$. The first term gives $$\tfrac{H_n^{\,2}}{n}$$. The second gives $$H_n$$ times something of the size $$\tfrac{(\log n)^2}{n^2}$$ at most, and with $$H_n = O(\log n)$$ that is $$O\left(\tfrac{(\log n)^3}{n^2}\right)$$.

(c) Let $$c_n = H_n - \ln n$$ and $$d_n = H_n - \ln(n + 1)$$. Lesson 8.5 showed that $$c_n$$ falls. In the same way $$d_n$$ rises: $$d_{n+1} - d_n = \tfrac{1}{n+1} - \ln\tfrac{n+2}{n+1}$$, which is positive by the cage. The two differ by $$c_n - d_n = \ln\left(1 + \tfrac1n\right)$$, which is below $$\tfrac1n$$ and goes to 0. So both go to γ, one from above and one from below, and

$$0 < H_n - \ln n - \gamma < \frac1n$$

So $$H_n = \ln n + \gamma + O\left(\tfrac1n\right)$$. Square it: the cross term is $$2(\ln n + \gamma) \cdot O\left(\tfrac1n\right) = O\left(\tfrac{\log n}{n}\right)$$, and the square of the last term is smaller still. Divide by n:

$$\frac{H_n^{\,2}}{n} = \frac{(\ln n + \gamma)^2}{n} + O\left(\frac{\log n}{n^2}\right)$$

The new error is of smaller order than the error that is already there, $$\tfrac{(\log n)^3}{n^2}$$, and disappears into it.

With only $$H_n = \ln n + O(1)$$, the square would be $$(\ln n)^2 + O(\log n)$$, and after the division the error would be $$O\left(\tfrac{\log n}{n}\right)$$. That is larger than $$\tfrac{(\log n)^3}{n^2}$$ by the factor $$\tfrac{n}{(\log n)^2}$$, and the whole estimate would be only as good as that. This is why γ stands in the result. A formula keeps exactly those terms that are larger than its error.

(d) $$\exp(A + B) = e^A \cdot e^B$$. Here B is the O-term, and it goes to 0. For h near 0, $$e^h = 1 + O(h)$$, from the table of lesson 8.6. So $$e^B = 1 + O(B)$$, which is the first factor of line 5.

**Check.** For (c) at n = 100: $$H_{100} = 5.187378$$ and ln 100 + γ = 4.605170 + 0.577216 = 5.182386. The difference is 0.004992, which is between 0 and 0.01.

**Answer:** (a) ln(1 + x) = x + O(x²) from the cage, and $$H_n = O(\log n)$$. (b) Multiply out, with $$H_n = O(\log n)$$ once more. (c) $$0 < H_n - \ln n - \gamma < \tfrac1n$$, so the replacement costs $$O\left(\tfrac{\log n}{n^2}\right)$$, which is absorbed. With only O(1) the error would be $$O\left(\tfrac{\log n}{n}\right)$$. (d) $$e^{A + B} = e^A e^B$$ and $$e^B = 1 + O(B)$$.

</details>

An O hides a constant, and it hides whether the bound is ever reached. The last problem takes both out of hiding.

**25.** The print and the numbers.

- (a) Three things in the printed derivation look like slips. In the last line the bracket that begins with "(1 + O(" is never closed. In line 2 the square stands outside the O, and in lines 3 to 5 the powers stand inside. And the lines mix log and ln. Which of the three are errors?
- (b) Let $$E_1 = H_n \ln\left(1 + \tfrac{H_n}{n}\right)$$ be the exponent of line 1 and $$E_5 = \tfrac{(\ln n + \gamma)^2}{n}$$ the exponent of line 5. For n = 100, with $$H_{100} = 5.187378$$ and γ = 0.577216, compute both, then the two sides of the derivation and their ratio.
- (c) The derivation says that the ratio minus 1 is at most a constant times $$\tfrac{(\ln n)^3}{n^2}$$ in size. Which constant comes out at n = 100? For n = 10,000 the ratio minus 1 is −0.000004587. Which constant comes out there?
- (d) Stage 11 will show that for small x the difference ln(1 + x) − x is close to $$-\tfrac{x^2}{2}$$. Take that on trust. To which number should the constants of (c) go? Is the O of line 5 the best possible?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Only the first. The missing bracket is a slip of the print, and the logic repairs it: the O-term must be closed before the factor e begins.

The square outside the O is unusual and correct. $$O(x)^2$$ is the set of all products of two members of O(x), and such a product is at most C · C′ · x² in size. So it is contained in O(x²), and that is all that the chain needs.

The mixing is deliberate. Inside an O the base of the logarithm does not matter, because two logarithms differ by a constant factor, and Knuth writes the neutral log. Outside an O the base matters. $$\ln\left(1 + \tfrac{H_n}{n}\right)$$ and ln n + γ are exact, and γ belongs to the natural logarithm. A reader who "corrects" the ln to log, or the other way round, has understood less than the printer.

(b) $$\tfrac{H_n}{n} = 0.05187378$$, and ln 1.05187378 = 0.0505731. So

$$\begin{aligned} E_1 &= 5.187378 \cdot 0.0505731 = 0.262342 \\[4pt] E_5 &= \frac{5.182386^2}{100} = 0.268571 \end{aligned}$$

The left side of the derivation is $$e^{0.262342} = 1.29997$$. The last factor of line 5 is $$e^{0.268571} = 1.30809$$. Their ratio is $$e^{0.262342 - 0.268571} = e^{-0.006229} = 0.993790$$.

(c) At n = 100 the ratio minus 1 is −0.006210, and $$\tfrac{(\ln 100)^3}{100^2} = \tfrac{97.665}{10{,}000} = 0.0097665$$. The constant is $$\tfrac{-0.006210}{0.0097665} = -0.636$$.

At n = 10,000, $$\tfrac{(\ln n)^3}{n^2} = \tfrac{781.32}{10^8} = 0.0000078132$$, and the constant is $$\tfrac{-0.000004587}{0.0000078132} = -0.587$$.

So the hidden constant is about −0.6. The O hid its sign: the simple formula of line 5 is a little too large, for every n from 3 on that a program has tried.

(d) The main error enters at line 2, where ln(1 + x) is replaced by x. With $$x = \tfrac{H_n}{n}$$ the neglected part is close to $$-\tfrac{x^2}{2}$$, and after the multiplication by $$H_n$$ the exponent is off by about

$$-\frac{H_n^{\,3}}{2n^2}$$

Since $$H_n$$ is close to ln n for large n, this is about $$-\tfrac12 \cdot \tfrac{(\ln n)^3}{n^2}$$. The constants should go to $$-\tfrac12$$. They do, and slowly: −0.636, −0.587, and −0.560 at n = 1,000,000, because $$H_n$$ is larger than ln n by γ and that difference fades only as ln n grows.

So the error is not just at most of the order $$\tfrac{(\log n)^3}{n^2}$$. Its size is of exactly that order. The error itself is negative, and by Problem 19 (d) Knuth's Θ is for positive functions only. So one may write 1 − Θ(…) in line 5, with a minus sign in place of the plus. Knuth writes O, which is true and is all he needs. Whoever uses the formula knows more after this problem than the formula says: the sign of the error, its size, and that no cleverer bookkeeping will make it smaller.

{% include figure.html name="lab8-constant" caption="The constant that the O of line 5 hides, for n from 10 to a million, on a logarithmic axis for n. It is negative throughout, and from n = 50 on it creeps towards −1/2, the broken line." %}

**Check.** For (d) at n = 100: $$-\tfrac{H_n^{\,3}}{2n^2} = -\tfrac{139.59}{20{,}000} = -0.006979$$. The true difference of the exponents is $$E_1 - E_5 = -0.006229$$. They agree in size and sign. The rest, 0.00075, comes from the neglected next term of the logarithm and from the replacement of line 4, and both are positive.

**Answer:** (a) Only the missing bracket. (b) $$E_1 = 0.262342$$ and $$E_5 = 0.268571$$. The two sides are 1.29997 and 1.30809, with the ratio 0.993790. (c) −0.636 at n = 100 and −0.587 at n = 10,000. (d) To −1/2. The error is of exactly the stated order, so the O is the best possible.

</details>

## What became of the two papers

Bolzano's paper found few readers. At the end of 1819 he lost his chair in Prague, for what he had taught and preached, and he spent the rest of his life as a private scholar. The criterion of §7 appeared in 1821 in the textbook that Cauchy wrote for his students in Paris, again without a proof, and it carries Cauchy's name. The paper was read again from about 1870 on, when the mathematicians around Weierstrass were rebuilding analysis in just this way: no drawings, every limit a statement about differences, and a property of the real numbers at the bottom. By then Dedekind and Cantor had said what a real number is, and the gap of §7 could be closed. The halving of §12 is the standard proof of the theorem that lesson 8.9 called the Bolzano-Weierstrass theorem. In many countries the theorem of the title is called Bolzano's theorem. In 1905 the paper was reprinted in a series of classics of the exact sciences.

Knuth's proposal was adopted. His three definitions are, almost word for word, those of today's textbooks on algorithms, and the Hardy and Littlewood meaning of Ω lives on in number theory, where it is still needed. The complaint of his first paragraph has not gone away. People say O every day where they mean Θ, and "because it is O(n²)" can still be read in print.

## What to take from this lab

- **A definition is a decision, and a decision can be tested.** Try it on the thing it was made for, and then on things that were built to break it: sin(1/x), a jump, a function with two cases.
- **Look for the quantifier that is not written.** "As small as one wishes" hid a "for all", and Hardy and Littlewood differed from Knuth by "infinitely many" against "all large". Whole theories turn on such words.
- **A property that follows from a concept is not the concept.** Skipping no value follows from continuity and does not define it.
- **There is often no last one and no first one.** Ask for the edge and not for the last member: the greatest U such that all is in order below it.
- **Test a proof in a world where its theorem is false.** If every step still works there, the proof has a gap. Among the fractions §7 has no proof and no truth.
- **What always improves need not improve without limit, and small steps need not add up to something small.** The two mistakes are mirror images, and each has one series as its witness.
- **A method that looks at signs sees only crossings.** A zero where two curves touch is invisible to it.
- **Sort the flaws that you find by what they break.** A gap in the foundation, a false remark that nothing uses and a misprint are three different findings.
- **O is an upper bound and nothing more.** Ask whether it is reached, for which inputs, and whether the sum or the single step matters to you.
- **A notation is judged by what you can calculate with it.** O won because it can stand in the middle of a formula. Invent a sign only for what comes up often.
- **An O hides a constant and a sign.** Two values from a calculator bring both out, and tell you whether the bound could be better.

## Read the original

Bolzano's paper is free to read in scanned form, in the print of 1817 and in the reprint of 1905, which is number 153 of Ostwald's Klassiker der exakten Wissenschaften and is set in ordinary Latin type. An English translation by S. B. Russ appeared in the journal Historia Mathematica in 1980 and again in The Mathematical Works of Bernard Bolzano, Oxford University Press, 2004. The preface is pages 3 to 28 of the original and holds Parts 1 and 2 of this lab. It can be read like an essay. The paragraphs §1 to §10 are Part 3, §11 to §14 are Part 4, and the last ten pages are Parts 5 and 6. If you read the original, remember that fx means f(x), that "< ±1" means between −1 and 1, and that a "series" is sometimes a sum and sometimes the list of its values.

Knuth's letter is seven pages long and is reprinted in his Selected Papers on Analysis of Algorithms. It reads easily, and after this lab there is no line in it that you cannot check. Look at the last page, where he explains why he keeps the letter O although he finds another notation more logical, and compares that with keeping decimal numbers.

## In code

Optional. Nothing later depends on it.

The first half of the program asks Bolzano's questions with exact fractions, without the repeated ones, and prints the answers side by side. They are the binary digits of the square root of 2. The second half computes both ends of Knuth's derivation for three values of n and the constant that the O hides.

```python
"""Bolzano's questions of 1817, and the constant in Knuth's last line."""
from fractions import Fraction
import math

GAMMA = 0.5772156649015329


def bolzano(all_below_have_m, u, d, questions):
    """Ask whether all x below u + d/2, u + d/4, ... have the property.

    A yes moves u up to the number asked about. Returns the answers
    as 1 for yes and 0 for no, and the last u.
    """
    answers = []
    step = Fraction(d)
    for _ in range(questions):
        step /= 2
        if all_below_have_m(u + step):
            u += step
            answers.append(1)
        else:
            answers.append(0)
    return answers, u


def square_below_two(c):
    """Do all x below the positive fraction c have x * x < 2?"""
    return c * c < 2


def knuth(n):
    """Both ends of the derivation and the constant that the O hides."""
    h = math.fsum(1 / k for k in range(1, n + 1))
    first = h * math.log1p(h / n)
    last = (math.log(n) + GAMMA) ** 2 / n
    size = math.log(n) ** 3 / n ** 2
    return h, first, last, math.expm1(first - last) / size


if __name__ == "__main__":
    answers, u = bolzano(square_below_two, Fraction(1), 1, 24)
    print("Bolzano's questions for x * x < 2, from u = 1 and D = 1")
    print("  answers   1." + "".join(str(a) for a in answers))
    print("  last yes ", u, "=", float(u))
    print("  square   ", float(u * u))
    whole = bin(math.isqrt(2 * 4 ** 24))[2:]
    print("  root of 2", whole[0] + "." + whole[1:], "in binary")
    print("Knuth's five lines: n, H, first and last exponent, constant")
    for n in (100, 10_000, 1_000_000):
        h, first, last, c = knuth(n)
        print(f"  {n:>9,} {h:10.6f} {first:.10f} {last:.10f} {c:8.4f}")
```

```text
Bolzano's questions for x * x < 2, from u = 1 and D = 1
  answers   1.011010100000100111100110
  last yes  11863283/8388608 = 1.4142135381698608
  square    1.9999999315429164
  root of 2 1.011010100000100111100110 in binary
Knuth's five lines: n, H, first and last exponent, constant
        100   5.187378 0.2623418737 0.2685712311  -0.6358
     10,000   9.787606 0.0095750381 0.0095796253  -0.5871
  1,000,000  14.392727 0.0002071491 0.0002071506  -0.5599
```

Twenty-four questions give the root of 2 to seven decimals, and the last yes is a fraction whose square misses 2 by less than a ten-millionth. No number of questions gives the root itself. The procedure never ends, and what it approaches is not a fraction. That was the gap of §7, and the first two lines of output are what Bolzano had in hand: every value of the sum, and no proof that they approach a number.

In the second table the two exponents agree better and better, and the last column moves from −0.64 towards −0.5 as Problem 25 predicted.

**Try it.** Run `bolzano` with the test c ≤ 3, from u = 0 and D = 8, and then with the test c < 3. The answers differ, 011000… against 010111…, and both rows describe the number 3: the binary system has two ways of writing it, as the decimal system has 3.000… and 2.999…. Which of the two tests belongs to the property "x < 3"? It is the first. All x below 3 have the property, so the question at c = 3 gets a yes, and the same holds for the property "x ≤ 3". The procedure cannot tell the two properties apart, and §12 does not need it to. Then change `square_below_two` so that it tests c · c · c + 1 ≥ 4 · c, start from u = 0 and D = 1, and compare the last yes with the U of Problem 13.
