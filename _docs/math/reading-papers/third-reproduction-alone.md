---
title: "A Third Reproduction Alone: Bell 1964"
description: "Two people in two tents are asked for pictures they cannot see each other choose, and their answers agree in a way that no agreement made beforehand can produce. You prove that with a pencil. In 1964 John Bell proves with the same thought that, if quantum theory is right, nature does it too. This time you have nothing but the paper: no hints, no results to compare with, and slips in the print that nobody announces. At the end you write the report, and then you get a shelf of further papers, each with a number to hit."
kind: practice
level: Advanced
time: 12 h
math: true
prereqs:
  - /math/reading-papers/second-reproduction-alone/
  - /math/linear-algebra/dot-product-length-and-projection/
  - /math/linear-algebra/symmetric-matrices-and-quadratic-forms/
  - /math/vector-calculus/surface-integrals-and-flux/
  - /math/probability-and-statistics/confidence-intervals-and-error-bars/
next:
  - /math/reading-papers/
---

On the last weekend of August there is a fair on the meadow by the river. At the upper end stands a tent, and in it sits Hedda. At the lower end, eighty metres away, stands another one with Espen.

A visitor goes into each tent. In each there is a small wheel with three pictures: a boat, a moon, a plum. Both visitors turn their wheel, the wheel stops, and Hedda or Espen says *yes* or *no* to the picture. That is all. The visitor writes the picture and the answer on a slip of paper. At the exit sits Synne, who keeps the accounts of the fair, and lays the two slips of each round side by side.

On Saturday 900 rounds are played. In 300 of them both wheels stop at the same picture. In these rounds *both give the same answer, every single time*. In the other 600 rounds the pictures are different, and then the answers are the same in 150.

{% include figure.html name="bl-fair" caption="One round on Saturday. Two wheels, two pictures, two answers, and eighty metres of grass." %}

"We have agreed on nothing," says Hedda. "Each of us feels what the other one feels."

"They have agreed on everything," says Leif, who pours the beer. "Before each round they settle what they will say to the boat, what to the moon and what to the plum. Then they go into their tents. Anybody can do that."

It sounds right, and it explains the 300. In the evening Synne sits down with a pencil to write such a list, one that would give the numbers of Saturday. At half past eleven there is still none. At midnight Synne knows that there cannot be one. Leif is wrong. *In these tents something happens after the wheels have stopped.*

How can anybody know that, from two columns of yes and no?

## The paper

- John S. Bell, "On the Einstein Podolsky Rosen paradox", *Physics*, volume 1, number 3, 1964, pages 195 to 200.

Five pages of text and one with references. It stood in the first volume of a new journal that was given up again in 1968. Bell was on leave from the research centre CERN and wrote it as a visitor in the United States. The paper answers a question that many people held to be a matter of taste. When a measurement on a particle gives a result by chance, *was the result settled before, and we just did not know it?* Bell shows that one can do more than argue about it. A calculation that fits on half a page, together with an experiment, can rule out that two things are true *together*: that the results are settled beforehand, and that the two places leave each other alone. At least one of them must go, and the calculation does not say which.

The proof needs almost nothing: numbers that are +1 or −1, averages, and arrows of length 1. Hence it is the right paper for the end of this stage.

## How to work on this page

Two lessons ago you had hints. In the last one you had the results. Now you have nothing but the paper.

1. **First the paper, then the page.** Each part begins with the lines it is about. Close their gaps alone, in your notebook, *before you read the problems*. The page prints all the lines that count, so it also works without a copy of the paper.
2. **The problems are the questions of a colleague who has listened to you.** They do not lead you through the proof. They test whether you own it.
3. **Each problem has only one folded box, and it is for afterwards.** Open the boxes of a part when the whole part is done, not after each problem. If your answer differs from ours, find out which of the two is wrong. *It may be ours. You are now somebody who can decide that.*
4. **The print has slips.** We have found six in the formulas and the words around them, and one sentence that has been torn apart. They are not announced. Keep a list.

The notebook has its four columns: *claimed, assumed, checked, open.* On the first page stand the seven questions from the lesson on Hopfield, for you to ask.

Take six sittings: Part 1, Part 2, Part 3, Parts 4 and 5, Part 6, Part 7.

## The question

These are the lines on which everything stands. A pair of particles is made at one place, and the two fly apart. Far away on each side stands a magnet that one can turn. Each particle goes through its magnet and is thrown either up or down.

> The result A of measuring $$\vec\sigma_1\cdot\vec a$$ is then determined by a and λ, and the result B of measuring $$\vec\sigma_2\cdot\vec b$$ in the same instance is determined by b and λ, and
>
> $$A(\vec a, \lambda) = \pm 1, \quad B(\vec b, \lambda) = \pm 1. \qquad (1)$$
>
> The vital assumption [2] is that the result B for particle 2 does not depend on the setting a, of the magnet for particle 1, nor A on b.
>
> If ρ(λ) is the probability distribution of λ then the expectation value of the product of the two components $$\vec\sigma_1\cdot\vec a$$ and $$\vec\sigma_2\cdot\vec b$$ is
>
> $$P(\vec a, \vec b) = \int d\lambda\,\rho(\lambda)\,A(\vec a, \lambda)\,B(\vec b, \lambda) \ \ (2)$$
>
> This should equal the quantum mechanical expectation value, which for the singlet state is
>
> $$\langle \vec\sigma_1 \cdot \vec a\;\vec\sigma_2 \cdot \vec b\rangle = -\vec a \cdot \vec b. \qquad (3)$$
>
> But it will be shown that this is not possible.

As much physics as you need: the arrow a, of length 1, says how the first magnet stands, and the arrow b how the second one stands. "Up" is written as +1 and "down" as −1. The sign $$\vec\sigma_1 \cdot \vec a$$ is just the name of the question "up or down along a?", put to particle 1. "Singlet state" is the name for the way in which the pair is made. The rest is mathematics.

The formula (2) with its λ is called a theory with **hidden variables**: there is something that settles each result, and we do not see it.

## Part 1: The fair and the paper

**1.** *The night with the pencil.* Leif says: before each round Hedda and Espen agree on a card. On it stands an answer for the boat, one for the moon and one for the plum.

- (a) What does "the same picture, the same answer, 300 times out of 300" say about the card in the upper tent and the card in the lower one?
- (b) How many different cards are there? Say for each of them in how many of the pairs of two *different* pictures the two answers agree.
- (c) They may change the card from round to round, toss coins for it, or be as clever as they like. What is the smallest share of equal answers, over the rounds with different pictures? Find a reason that fits into one sentence.
- (d) 150 out of 600. Could that be bad luck with an honest card?
- (e) Which properties of the two wheels have you used? What would become of the proof if somebody had known on Friday where the wheels would stop?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) They are the same card. If they differed at the moon, say, then sooner or later both wheels would stop at the moon, and the answers would differ. *The perfect agreement seems to speak for Leif. In truth it leaves Leif no freedom at all.*

(b) $$2^3 = 8$$. On two of them all three answers are the same, and then every pair agrees. On the other six one picture stands alone. There are 3 · 2 = 6 pairs of two different pictures (upper tent first), and only the two pairs without the lonely picture agree, so 2 of 6.

{% include figure.html name="bl-cards" caption="All eight cards, one per column. Full is yes, empty is no. Below: how many of the six pairs of different pictures get the same answer." %}

(c) Every card gives at least 2/6 = **1/3**. The average over many cards cannot lie below the smallest value, whatever rule they are chosen by. In one sentence: **three pictures and only two answers, so two of the pictures get the same answer.**

(d) At least 200 of 600 are to be expected. The scatter is $$\sqrt{600 \cdot \tfrac13 \cdot \tfrac23} = 11.5$$. Saturday lies 50 below, **4.3 times the scatter**. By chance alone that happens less than once in a hundred thousand Saturdays.

(e) That all six pairs are equally frequent, *whatever stands on the card*. If the wheels were known on Friday, one could choose for each round a card on which these two pictures differ. Then the share could be 0. So there are two things that must not happen: **the wheel of one tent must not reach the other tent, and the wheels must not reach the cards.**

**Check.** With two pictures instead of three the argument breaks down: a card "yes, no" has no pair that agrees. It must be so, since the reason in (c) needs one picture more than there are answers ✓.

**Answer:** (a) It is the same card. (b) 8; two with 6 of 6, six with 2 of 6. (c) 1/3. (d) No, 4.3 scatters. (e) That they are fair and independent of the cards; without this nothing is proved.

</details>

**2.** *Waffles.* On Sunday Synne does not sit at the exit but in the grass. Between the tents stands Birger's waffle stall, and Birger shouts all day. After half an hour Synne notices that there are three cries: "Fresh waffles!", "Hot waffles!" and "Waffles with jam!"

- (a) From the stall one can see the wheel in Espen's tent. Write the instructions for Espen, Birger and Hedda with which exactly the numbers of Saturday come out.
- (b) Would two different cries be enough? Look for instructions that bring the share of equal answers down as far as possible, while equal pictures still always give equal answers.
- (c) Could a visitor who sees only the slips of Hedda's tent have noticed anything?
- (d) In the afternoon Synne asks Birger to have a long break. In the next 240 rounds with different pictures the answers are the same 83 times. What do you write in the notebook?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Espen and Hedda have the same card, drawn anew for each round. Espen reads the answer from it. Birger shouts which picture Espen has: fresh for the boat, hot for the moon, jam for the plum. Hedda now knows Espen's picture, and from the card also Espen's answer. If Hedda has the same picture, Hedda says the same. If not, Hedda tosses two coins, says the same as Espen when both show heads, and otherwise the opposite. That gives **1/4**.

(b) Yes. For each round they also agree on a *special* picture. Birger has one cry for "Espen has the special picture" and one for "Espen has another one". After the first cry Hedda knows the picture and says the opposite for both others: never the same. After the second cry two pictures are possible for Espen, and the card has different answers for them. If Hedda has one of these two, Hedda reads from the card, and that is different from Espen's answer whenever Espen has the other one. If Hedda has the special picture, any answer agrees with one of the two. Of the six pairs one agrees: **1/6**. (With two cries it cannot be less. Two of Espen's pictures must share a cry, say boat and moon. If the card has the same answer for them, Hedda must give it to both, and then boat and moon agree. If it has different answers, whatever Hedda says to the plum agrees with one of them.) For 1/4 they use an ordinary card in every second round, because (1/6 + 1/3)/2 = 1/4.

(c) No. If the card is drawn by a coin, half of Hedda's answers are *yes*, with and without waffles. **Only when both columns lie side by side does one see it.** Keep this in mind for Problem 10.

(d) 83/240 = 0.346, a little above 1/3, as with honest cards. The share of Saturday, 0.25, would have meant 60, with a scatter of √(240 · ¼ · ¾) = 6.7. So 83 lies 3.4 times the scatter above it, and that is hardly chance. "Without the cry the wonder is gone. *The numbers have not proved that Birger does it. They have proved that something does, and the afternoon has shown where to look.*"

**Check.** In (a) the share for all rounds is 1/3 · 1 + 2/3 · 1/4 = 1/2. Over the whole day the two tents seem to have nothing to do with each other ✓. On Saturday it was 450 of 900.

**Answer:** (a) The cry names Espen's picture; Hedda agrees in a quarter of the cases with different pictures. (b) Yes, down to 1/6. (c) No. (d) Without waffles the share is that of cards.

</details>

**3.** *The dictionary.* Now read (1) to (3).

- (a) For a, b, λ, ρ, A, B and P write down what kind of thing it is, and who decides about it.
- (b) Where in the formula (2) can one *see* the "vital assumption"?
- (c) Problem 1 (e) had two conditions. Where is the second one in (2)? Where in the lines above does the paper name it?
- (d) Results in the fair are "equal" or "not equal", and in the paper there is a mean P. How are they connected? What does (3) say for the share of equal results?
- (e) Translate Saturday into the paper: which three directions, and which small change in one of the tents?
- (f) What, then, have you already proved in Problem 1?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The signs of the lines above:

| Sign | Kind | Who decides |
| --- | --- | --- |
| a, b | arrows of length 1 | the people at the magnets |
| λ | anything at all | nobody sees it |
| ρ(λ) | a density with total 1 | the maker of the theory |
| A, B | functions with the values ±1 | the maker of the theory |
| P(a, b) | a mean between −1 and 1 | can be measured |

λ is the card, and A(a, λ) is what stands on the card λ at the picture a.

(b) In A(a, λ) there is no b, and in B(b, λ) no a. *An assumption about the world has become a gap in a bracket.*

(c) In **ρ(λ) there is no a and no b.** The cards are drawn without regard to the settings. In these lines the paper calls one assumption vital, and it does not mention this one. It comes back to it on its last page. Put it into the column "assumed" now.

(d) If a share s of the pairs gives equal results, the product is +1 there and −1 elsewhere, so P = s − (1 − s) = 2s − 1, and s = (1 + P)/2. With (3) and the angle θ between a and b

$$s = \frac{1 - \cos\theta}{2} = \sin^2\frac\theta2$$

For θ = 0 this is 0: with parallel magnets the results are *always opposite*. For θ = 120° it is 3/4.

(e) Three directions in a plane, each 120° from the next, are the boat, the moon and the plum. And in one of the tents *yes* and *no* are exchanged. Then "always opposite" becomes "always the same", and 3/4 equal becomes **1/4**. This is Saturday, exactly.

(f) **The claim of the paper.** With (2) there is a card λ for each pair, and for these three directions the share is at least 1/3 (in the fair's counting). By (3) it is 1/4. So (2) cannot equal (3). *What is still missing is a proof that also works when nothing is exact.* No real device gives 300 out of 300, and no real magnet stands at exactly 120°. Then the first step of Problem 1, "it is the same card", is no longer exactly true, and one has to show how much of the conclusion is left. Part 4 is about this.

**Check.** For θ = 180° (3) gives +1 and s = 1. If the second magnet is turned upside down, "up" is called "down", and opposite results become equal ✓.

**Answer:** (b) A has no b, B has no a. (c) ρ has no a and no b; it is not named there. (d) P = 2s − 1; s = sin²(θ/2). (e) Directions 120° apart, and one tent exchanges yes and no. (f) That (2) and (3) contradict each other, if everything is exact.

</details>

**4.** *The ground.* The paper takes (3) from quantum theory in half a sentence. You can check it with Stage 12 if you accept three rules. Take all directions in one plane, and call their angles α and β.

First, to the question "up or down along the angle α?" belongs the matrix

$$M(\alpha) = \begin{pmatrix} \cos\alpha & \sin\alpha \\ \sin\alpha & -\cos\alpha \end{pmatrix}$$

Second, the singlet state is the table $$S = \tfrac{1}{\sqrt2}\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$$. Third, the mean of the product of the two results is what you get when you multiply each entry of S by the entry of $$M(\alpha)\,S\,M(\beta)$$ in the same place and add everything up.

- (a) What does M(α) do with an arrow of the plane? What are its eigenvalues, and what have they to do with the results?
- (b) Calculate the mean of the product.
- (c) If nobody looks at the second particle, M(β) is replaced by the unit matrix. What is the mean of the results of the first one?
- (d) In which column of the notebook do you put (3) now?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) It is a **mirror**: it reflects the plane in the line with the angle α/2 ([lesson 12.4](/math/linear-algebra/matrices-as-machines/)). An arrow on the mirror stays, one at right angles to it is turned round. So the eigenvalues are **+1 and −1**, exactly the two possible results.

(b) First $$S\,M(\beta)$$, then $$M(\alpha)$$ from the left. Only the two entries off the diagonal are needed, since S has zeros on it. The upper right entry of $$M(\alpha)\,S\,M(\beta)$$ is

$$\begin{aligned} &\tfrac{1}{\sqrt2}(-\cos\alpha\cos\beta - \sin\alpha\sin\beta) \\[4pt] &\qquad = -\tfrac{1}{\sqrt2}\cos(\alpha - \beta) \end{aligned}$$

and the lower left one is the same with a plus. Multiplied by $$\tfrac{1}{\sqrt2}$$ and $$-\tfrac{1}{\sqrt2}$$ and added:

$$\begin{aligned} &-\tfrac12\cos(\alpha-\beta) - \tfrac12\cos(\alpha-\beta) \\[4pt] &\qquad = -\cos(\alpha - \beta) \end{aligned}$$

This is −a · b, because two arrows of length 1 have the cosine of their angle as dot product.

(c) The off-diagonal entries of $$M(\alpha)\,S$$ are both $$\tfrac{1}{\sqrt2}\cos\alpha$$, and with the entries of S they give $$\tfrac12\cos\alpha - \tfrac12\cos\alpha = 0$$. *Each particle alone is a fair coin, whatever the direction.* It is the same as in the tents.

(d) "Checked, if the three rules hold." The rules themselves are the ground on which the paper stands. They come from experience, and it has confirmed them for many years. *Bell's proof does not say that they are true. It says that they cannot be true together with (2).*

**Check.** α = β gives −1: in the same direction always opposite, as Bell writes on his first page ✓.

**Answer:** (a) A reflection; ±1, the two results. (b) −cos(α − β). (c) 0. (d) Checked, up to the rules of quantum theory.

</details>

## Part 2: What goes without any difficulty

A proof that something is impossible has to be compared with what is possible. Bell does this first, on a page and a half, before the main proof. The next lines are the first of three examples.

> Firstly, there is no difficulty in giving a hidden variable account of spin measurements on a single particle. Suppose we have a spin half particle in a pure spin state with polarization denoted by a unit vector p. Let the hidden variable be (for example) a unit vector λ with uniform probability distribution over the hemisphere λ · p > 0. Specify that the result of measurement of a component σ · a is
>
> $$\text{sign}\;\vec\lambda \cdot \vec a\,', \qquad (4)$$
>
> where a′ is a unit vector depending on a and p in a way to be specified, and the sign function is +1 or −1 according to the sign of its argument. Actually this leaves the result undetermined when λ · a′ = 0, but as the probability of this is zero we will not make special prescriptions for it. Averaging over λ the expectation value is
>
> $$\langle\vec\sigma\cdot\vec a\rangle = 1 - 2\theta'/\pi, \qquad (5)$$
>
> where θ′ is the angle between a′ and p. Suppose then that a′ is obtained from a by rotation towards p until
>
> $$1 - \frac{2\theta'}{\pi} = \cos\theta \qquad (6)$$
>
> where θ is the angle between a and p. Then we have the desired result
>
> $$\langle\vec\sigma\cdot\vec a\rangle = \cos\theta \qquad (7)$$

**5.** *One particle.* For a moment there is no pair, only one particle with its arrow p. Quantum theory says that the mean of the results along a is cos θ.

- (a) Derive (5) first in the plane, where λ lies on a half circle, and then on the sphere. Why does the same come out?
- (b) Which set of arrows λ is meant by "the probability of this is zero"? Why is it zero?
- (c) What happens for a′ = p, and what for a′ at right angles to p? Does this fit what (7) wants?
- (d) A listener asks: "So each result is settled by λ. But then the results do not scatter at all!" What do you answer?

<details class="check" markdown="1">
<summary>Solution</summary>

{% include figure.html name="bl-lune" caption="The sphere, seen along the line at right angles to p and a′. All arrows λ lie in the upper half. In the tinted wedge, with the angle θ′, the result is −1." %}

(a) In the plane λ lies on a half circle with the middle p. The result is −1 where λ makes more than 90° with a′. If a′ is turned by θ′ away from p, then the border turns with it by θ′ as well, and it cuts off a piece of the half circle with the angle θ′. Its share is θ′/π, so the mean is

$$\left(1 - \frac{\theta'}\pi\right) - \frac{\theta'}\pi = 1 - \frac{2\theta'}\pi$$

On the sphere look along the axis that is at right angles to both p and a′. The hemisphere now looks like a half disc, and the piece with −1 looks like a slice of cake with the angle θ′. In space it is the peel of a segment of an orange. If one turns the sphere about this axis, segment comes to lie on segment, so *the area of a segment is proportional to its angle*. The hemisphere is the segment with the angle π. The share is again θ′/π.

(b) The arrows at right angles to a′. They form a great circle, a line without width on the sphere, and a line has the area 0.

(c) For a′ = p the mean is +1 without any scatter, for right angles it is 0. In both cases a′ can remain where a is. The measurement along p itself always gives +1, as quantum theory says.

(d) Each single result is settled, and we do not know λ. A thrown die obeys mechanics too. *The scatter sits in ρ, not in A.* This is what is meant by "the statistical features of quantum mechanics arise because the value of this variable is unknown in individual instances".

**Check.** θ′ = π gives the mean −1: a′ points against p, and the whole hemisphere lies on the other side ✓.

**Answer:** (a) The share with −1 is θ′/π, in the plane and on the sphere. (b) A great circle, with the area 0. (c) +1 and 0; no rotation is needed. (d) The scatter comes from our not knowing λ.

</details>

**6.** *The rotation.* The page does not say how far a has to be turned.

- (a) Solve (6) for θ′. Calculate θ′ for θ = 30°, 60°, 90°, 120° and 150°.
- (b) Read the sentence before (6) once more, word by word, next to your table.
- (c) At which θ is the turn largest, and how large is it?
- (d) The words "for example" allow other choices. Take $$\rho(\lambda) = \tfrac1\pi\,\vec\lambda\cdot\vec p$$ on the same hemisphere, in place of the uniform one. Show that the total is 1. Then calculate the mean of sign λ · a, *without any rotation*. (Look at the shadow of the hemisphere on the plane at right angles to p.)
- (e) There was a claim that no theory with hidden variables can exist, not even for one particle. What does this half page do to it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\theta' = \tfrac\pi2(1 - \cos\theta)$$, in degrees 90° · (1 − cos θ).

| θ | θ′ | turn |
| ---: | ---: | ---: |
| 30° | 12.1° | −17.9° |
| 60° | 45° | −15° |
| 90° | 90° | 0 |
| 120° | 135° | +15° |
| 150° | 167.9° | +17.9° |

(b) "By rotation **towards p**" is right only for θ below 90°. For larger angles θ′ is larger than θ, and a has to be turned *away* from p. That is the first slip. It does no harm, for (6) alone decides, and (6) is right. *One notices such a thing only by putting in numbers.*

(c) The derivative of θ′ − θ is $$\tfrac\pi2\sin\theta - 1$$. It is zero where sin θ = 2/π, at **θ = 39.5°** and at 140.5°. The turn there is −18.9° and +18.9°.

(d) A small piece of the sphere at λ, with the area dΩ, throws a shadow with the area $$\vec\lambda\cdot\vec p\;d\Omega$$ on the plane at right angles to p ([lesson 16.4](/math/vector-calculus/surface-integrals-and-flux/)). So this ρ means: *the shadow of the tip of λ is spread evenly over a disc of radius 1.* The disc has the area π, and the total is 1.

{% include figure.html name="bl-shadow" caption="The disc with the shadows of all λ, for θ = 60°. In the tinted part the result is −1. Its inner border is half an ellipse." %}

The border λ · a = 0 is a great circle whose plane is tilted by θ. The shadow of its upper half is half an ellipse with the half axes 1 and cos θ. The piece with −1 lies between this and the half circle:

$$\frac\pi2 - \frac\pi2\cos\theta$$

Its share is (1 − cos θ)/2, and so the mean is 1 − (1 − cos θ) = **cos θ**. No rotation, and (7) is there at once. (That was for θ below 90°. Above 90° the half ellipse lies on the other side of the middle, and the piece with −1 is the half disc *plus* half an ellipse with the half axis −cos θ. It is the same formula, because now cos θ is negative.)

(e) It is finished. *Somebody who says "impossible" is refuted by one example.* Here are even two. Bell says of such proofs that they "have been examined elsewhere [4] and found wanting". And one learns from this how careful one has to be with one's own proof of impossibility.

**Check.** In (d) θ = 90° makes the ellipse a line. Half of the disc is left on each side, and the mean is 0 ✓.

**Answer:** (a) 12.1°, 45°, 90°, 135°, 167.9°. (b) "Towards p" is wrong for θ > 90°. (c) 39.5°, by 18.9°. (d) cos θ, directly. (e) It is refuted by an example.

</details>

*Write in the notebook:* "checked: hidden variables are possible for one particle. So what comes must have to do with the *two places*."

Now the pair. This is the second example, exactly as it is printed.

> Secondly, there is no difficulty in reproducing, in the form (2), the only features of (3) commonly used in verbal discussions of this problem:
>
> $$\begin{aligned} P(\vec a, \vec a) &= -P(\vec a, -\vec a) = -1 \\[4pt] P(\vec a, \vec b) &= 0 \ \text{ if }\ \vec a\cdot\vec b = 0 \end{aligned} \qquad (8)$$
>
> For example, let λ now be unit vector λ, with uniform probability distribution over all directions, and take
>
> $$\begin{aligned} A(\vec a, \vec\lambda) &= \text{sign}\;\vec a\cdot\vec\lambda \\[4pt] B(\vec a, \vec b) &= -\text{sign}\;\vec b\cdot\vec\lambda \end{aligned} \qquad (9)$$
>
> This gives
>
> $$P(\vec a, \vec b) = -1 + \frac2\pi\theta, \qquad (10)$$
>
> where θ is the angle between a and b, and (10) has the properties (8).
>
> Unlike (3), the function (10) is not stationary at the minimum value −1 (at θ = 0). It will be seen that this is characteristic of functions of type (2).

**7.** *An arrow as a card.*

- (a) Is everything in these lines printed as it was meant?
- (b) Derive (10).
- (c) Check both properties (8).
- (d) What stands on the card in this theory? How would you play the fair with it, and what share of equal answers would come out for different pictures?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) No. The second line of (9) must begin with **B(b, λ)**. B depends on the direction b and on λ. "B(a, b)" would even be the very thing that is forbidden: the result of the second magnet with the setting of the first in the bracket. *A misprint exactly at the most sensitive spot of the paper.*

(b) The product AB is −1 where a · λ and b · λ have the same sign, and +1 where they have different signs. Different signs occur in the two segments between the two border circles. Each of them has the angle θ. Together they cover 2θ of 2π, the share θ/π of the sphere. So

$$P = \frac\theta\pi - \left(1 - \frac\theta\pi\right) = -1 + \frac{2\theta}\pi$$

(c) θ = 0 gives −1. For −a the angle is π, and P = +1. At right angles θ = π/2 and P = 0 ✓.

(d) On the card there is an arrow. It answers *infinitely many* questions at once: *yes* to every direction on its side, *no* to the others. For the fair Hedda and Espen agree before each round on an arrow, by chance, and boat, moon and plum are directions 120° apart. Then θ/π = 2/3 of the results are equal, and with *yes* and *no* exchanged in one tent **1/3**. That is the smallest share that Problem 1 allows. *The simplest card is as good as any card can be at these angles.*

**Check.** The share of equal results in (10) is (1 + P)/2 = θ/π, a straight line from 0 to 1 ✓.

**Answer:** (a) B(a, b) should be B(b, λ). (b) The share θ/π has different signs. (c) Both hold. (d) An arrow; 1/3.

</details>

**8.** *A kink and a valley.* (3) and (10) agree at 0°, 90° and 180°. So how does one tell them apart?

- (a) What does "stationary" mean here? Calculate the slopes of both functions at θ = 0.
- (b) At which angle between 0° and 90° do they differ most, and by how much?
- (c) The second magnet stands 6° askew. How often do both give the same result by (3), and how often by (10)?
- (d) For small θ replace both shares by the simplest formula that is right there. What does doubling the angle do in each case?

<details class="check" markdown="1">
<summary>Solution</summary>

{% include figure.html name="bl-kink" caption="The mean of the product against the angle. The curve is (3), the straight line (10). At 0 one of them begins level and the other one with a slope." %}

(a) The derivative is zero: the curve is level there. That of −cos θ is sin θ, at 0 it is **0**. The slope of (10) is **2/π** everywhere. If one also draws negative angles, (10) has a kink at 0 and (3) a round valley.

(b) The difference is $$-1 + \tfrac{2\theta}\pi + \cos\theta$$, its derivative 2/π − sin θ. That is zero at sin θ = 2/π, so at **39.5°**, and there (10) lies above (3) by −0.5607 + 0.7712 = **0.2105**. *Remember this number.*

(c) By (3) sin²(3°) = 0.00274, once in **365** pairs. By (10) 6/180, once in **30**.

(d) $$\sin^2\tfrac\theta2 \approx \tfrac{\theta^2}4$$ against θ/π. Doubling the angle gives **four times** as many equal results in one case, and **twice** as many in the other. *This is the difference on which everything depends.* Keep it for Problem 13.

**Check.** At 45° the shares are 0.146 and 0.25, at 90° both are 0.5 ✓.

**Answer:** (a) Slopes 0 and 2/π. (b) 39.5°, 0.2105. (c) 1 in 365, 1 in 30. (d) θ²/4 and θ/π: four times and twice.

</details>

Between these sentences stands another one.

> For comparison, consider the result of a modified theory [6] in which the pure singlet state is replaced in the course of time by an isotropic mixture of product states; this gives the correlation function
>
> $$-\tfrac13\,\vec a\cdot\vec b \qquad (11)$$
>
> It is probably less easy, experimentally, to distinguish (10) from (3), than (11) from (3).

**9.** *"Probably less easy".* In words: the pair has lost its common state on the way. One particle now has an arrow λ, and the other one −λ, with λ evenly in all directions. Each result then falls by itself, as in (7), with the means λ · a and −λ · b.

- (a) Derive (11). You need the mean of (λ · a)(λ · b) over the sphere, and there is a way without an integral.
- (b) Which of the properties (8) does (11) have?
- (c) Can (11) be written in the form (2), with A and B that are only ±1?
- (d) The last sentence contains "probably". Put numbers to it. Choose for each comparison an angle that suits it. Suppose that (3) is right. How many pairs do you need until the other formula could survive only about once in a thousand times? (For a mean, take a difference of three times its error.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For a given λ the two results are independent, so the mean of their product is −(λ · a)(λ · b). Lay a along the first axis. Then b = (cos θ, sin θ, 0), and

$$(\vec\lambda\cdot\vec a)(\vec\lambda\cdot\vec b) = \lambda_1^2\cos\theta + \lambda_1\lambda_2\sin\theta$$

The mean of $$\lambda_1\lambda_2$$ is 0, by symmetry. The means of $$\lambda_1^2, \lambda_2^2, \lambda_3^2$$ are equal, and together they are 1, because the arrow has the length 1. So each is **1/3**, and the mean is −⅓ cos θ.

(b) Only the second: it is 0 at right angles. But P(a, a) = −⅓. In the same direction the results are equal in a third of the pairs.

(c) Yes. It is "a matter of indifference", says the paper, "whether λ denotes a single variable or a set, or even a set of functions". One adds two numbers u and v to the arrow, evenly between 0 and 1, and sets A = +1 if u < (1 + λ · a)/2, and correspondingly for B with v. *A coin that is thrown later can just as well be thrown at the start and written on the card.* So chance in the tents would not have helped Leif either.

(d) For (11) set both magnets **parallel**. By (3) equal results never occur, by (11) in a third of the pairs. *One single equal pair refutes (3).* If there is none among 17 pairs, (11) is finished, because $$(2/3)^{17}$$ is 0.001.

For (10) that does not work, since it is right there. At 45° the values are −0.7071 and −0.5, and they differ by 0.2071. Each product is ±1, so its square is always 1, and its variance is 1 minus the square of its mean: 1 − 0.7071² = 0.5. So the mean of n products has the error $$\sqrt{0.5/n}$$. For three times the error:

$$3\sqrt{\frac{0.5}n} = 0.2071, \qquad n = 105$$

So **17 pairs against 105**, with perfect devices. "Probably" is right. With real devices both numbers grow, because then one equal pair at parallel magnets proves nothing.

**Check.** The largest difference between (11) and (3) is ⅔, at 0° and 180°. That between (10) and (3) is 0.2105 ✓.

**Answer:** (a) $$\lambda_1^2$$ has the mean ⅓. (b) The second. (c) Yes, with two more numbers on the card. (d) About 17 and 105.

</details>

The third example is the most important one.

> Thirdly, and finally, there is no difficulty in reproducing the quantum mechanical correlation (3) if the results A and B in (2) are allowed to depend on b and a respectively as well as on a and b. For example, replace a in (9) by a′, obtained from a by rotation towards b until
>
> $$1 - \frac2\pi\theta' = \cos\theta,$$
>
> where θ′ is the angle between a′ and b. However, for given values of the hidden variables, the results of measurements with one magnet now depend on the setting of the distant magnet, which is just what we would wish to avoid.

**10.** *The waffles of the paper.*

- (a) Show that (3) comes out.
- (b) Who is Birger here, and what does Birger shout?
- (c) Is anything in this theory *wrong*? Does it contradict itself, or any measurement?
- (d) Could one use it to send a message from one magnet to the other?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (10) holds for every pair of directions, so also for a′ and b: P = −1 + 2θ′/π = −(1 − 2θ′/π) = **−cos θ**.

(b) For the rotation one needs b. So the direction of the second magnet has to arrive at the first one before the result falls. *Birger shouts b.* (And "towards b" is wrong for angles above 90°, the same slip as in Problem 6.)

(c) No. For this pair it agrees with every result of quantum theory. Bell writes in the introduction that a complete theory of this kind has been "explicitly constructed", and that it "has indeed a grossly non-local structure". *The proof that follows does not say that there are no hidden variables. It says what they cost.*

(d) No. Seen alone, A(a, b, λ) = sign a′ · λ is +1 for half of all λ, wherever b points. Whoever has only the first column sees a fair coin, as in Problem 2 (c). *The cry goes from one tent to the other, and nobody can write a letter with it.*

**Check.** For θ = 60° a′ is 45° from b, and (10) gives −1 + 0.5 = −0.5 = −cos 60° ✓.

**Answer:** (a) −cos θ. (b) The direction b must be known at the first magnet. (c) No. (d) No, each side alone is a coin.

</details>

*Write in the notebook:* "three examples: one particle, goes. Two particles and (8), goes. Two particles and (3), goes only with waffles. **Claimed: without waffles it never goes.**"

## Part 3: The contradiction

This is the heart of the paper. It is less than a page.

> The main result will now be proved. Because ρ is a normalized probability distribution,
>
> $$\int d\lambda\,\rho(\lambda) = 1, \qquad (12)$$
>
> and because of the properties (1), P in (2) cannot be less than −1. It can reach −1 at a = b only if
>
> $$A(\vec a, \lambda) = -B(\vec a, \lambda) \qquad (13)$$
>
> except at a set of points λ of zero probability. Assuming this, (2) can be rewritten
>
> $$\begin{aligned} &P(\vec a, \vec b) = \\[4pt] &\ -\int d\lambda\,\rho(\lambda)\,A(\vec a, \lambda)\,A(\vec b, \lambda). \quad (14) \end{aligned}$$

**11.** *From agreement to one card.*

- (a) Prove the sentence with (13).
- (b) There are infinitely many directions, and for each of them there may be a set of exceptions. Infinitely many sets of probability zero can together be everything. Is this a hole in the proof?
- (c) A real device: with parallel magnets the results are opposite in 99 of 100 pairs. What is P(a, a)? By how much can (14) then be wrong at most?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Add 1 in the form of (12):

$$\begin{aligned} &1 + P(\vec a, \vec a) \\[4pt] &= \int d\lambda\,\rho(\lambda)\,[1 + A(\vec a, \lambda)\,B(\vec a, \lambda)] \end{aligned}$$

The bracket is 0 or 2, never negative. So P ≥ −1. And a mean of numbers that are never negative is 0 only if they are all 0, up to a set of probability zero. There AB = −1, and this is (13).

(b) No. The proof uses (13) only for **the two directions b and c**, and two sets of probability zero together have the probability zero. *One has to look how often a sentence with "for every direction" is really used.* If all directions were needed at the same time, the hole would be real.

(c) P = 0.01 − 0.99 = **−0.98**. In 1 of 100 pairs A(b) and −B(b) differ, and there the product is wrong by 2. So (14) is wrong by at most **0.02**. *From −1 to −0.98 is a small step for a device, and yet (13) is now false.* A proof that begins with "assuming this" says nothing about such a device. But the damage can be counted, and 0.02 is little against the gap that you will find in Problem 12 (d). So the proof can be mended. Problem 18 does it.

**Check.** (a) for the fair: there "the same" stands in place of "opposite", and (13) is the sentence "it is the same card" from Problem 1 (a) ✓.

**Answer:** (a) The mean of 1 + AB is zero, and 1 + AB is never negative. (b) No, only two directions are used. (c) −0.98; 0.02.

</details>

> It follows that c is another unit vector
>
> $$\begin{aligned} &P(\vec a, \vec b) - P(\vec a, \vec c) \\[4pt] &= -\int d\lambda\,\rho(\lambda)\,[A(\vec a, \lambda)A(\vec b, \lambda) \\[2pt] &\qquad\qquad - A(\vec a, \lambda)A(\vec c, \lambda)] \\[4pt] &= \int d\lambda\,\rho(\lambda)\,A(\vec a, \lambda)A(\vec b, \lambda) \\[2pt] &\qquad\qquad [A(\vec b, \lambda)A(\vec c, \lambda) - 1] \end{aligned}$$
>
> using (1), whence
>
> $$\begin{aligned} &\lvert P(\vec a, \vec b) - P(\vec a, \vec c)\rvert \\[4pt] &\qquad \le \int d\lambda\,\rho(\lambda)\,[1 - A(\vec b, \lambda)A(\vec c, \lambda)] \end{aligned}$$
>
> The second term on the right is P(b, c), whence
>
> $$1 + P(\vec b, \vec c) \ge \lvert P(\vec a, \vec b) - P(\vec a, \vec c)\rvert \ \ (15)$$

**12.** *Four lines.*

- (a) Repair the first sentence.
- (b) Where exactly is "using (1)" used, and how many times on the way to (15)?
- (c) For a single card λ compare $$\lvert A_a A_b - A_a A_c\rvert$$ with $$1 - A_b A_c$$. Go through all cards. What do you notice, and where does the ≥ in (15) come from?
- (d) Put the three directions of the fair into (15), each 120° from the next, with the values of (3). What comes out? Now turn one of the three arrows round. Try it with each of the three.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Two sentences have run into each other. It should read, for instance: "Let c be another unit vector. It follows that …". As printed it claims that c *follows* from something.

(b) **Three times.** First, $$A_a A_c = A_a A_b\,(A_b A_c)$$ because $$A_b^2 = 1$$. This is how the common factor is pulled out. Second, $$\lvert A_a A_b\rvert = 1$$, so that it disappears when absolute values are taken. Third, and easy to overlook: $$A_b A_c$$ is never above 1, so the absolute value of $$A_b A_c - 1$$ is $$1 - A_b A_c$$. *If A could also lie between −1 and 1, the first step would be lost.* Part 4 has to do with this.

(c) If $$A_b = A_c$$, both sides are 0. If $$A_b \ne A_c$$, both are 2. **For each card they are equal.** So the ≥ comes only from the average: the absolute value of a mean is at most the mean of the absolute values. (Numbers with different signs partly cancel in a mean.) *(15) is an equation for every card, and only the mixture of cards loses something.*

(d) P is +½ for all three pairs. (15) says 1 + ½ ≥ 0, which is true. *Nothing happens.* If a is turned round, a is 60° away from b and from c, and (15) says 1 + ½ ≥ 0. Again nothing. But if b is turned round (c does the same), a and b are 60° apart, b and c too, and a and c still 120°:

$$1 - \tfrac12 \ge \left\lvert -\tfrac12 - \tfrac12\right\rvert$$

That is ½ ≥ 1, and it is **false**. The three lines are the same as in the fair. *An inequality that is kept shows nothing. One has to look for the place where it hurts.*

**Check.** For (10) at the same angles P is −⅓, −⅓ and +⅓: 1 − ⅓ ≥ ⅔ ✓. It holds as an equation. The arrow as a card goes exactly up to the limit.

**Answer:** (a) "Let c be another unit vector." (b) Three times: $$A_b^2 = 1$$, $$\lvert A_aA_b\rvert = 1$$ and $$A_bA_c \le 1$$. (c) Equal for each card; the ≥ comes from averaging. (d) Kept; with b or c turned, ½ ≥ 1, false.

</details>

> Unless P is constant, the right hand side is in general of order $$\lvert b-c\rvert$$ for small $$\lvert b-c\rvert$$. Thus P(b, c) cannot be stationary at the minimum value (−1 at b = c) and cannot equal the quantum mechanical value (3).

**13.** *Ten small steps.* This is how Bell ends the first proof, in two sentences.

- (a) Put (3) into (15), with a small angle y between b and c. How large are the two sides, for the best a? Calculate them for y = 10°.
- (b) Now without a formula. Let D(b, c) be the share of the pairs that give *equal* results for the settings b and c. What does it mean for the card λ if it belongs to this share?
- (c) Between b and c, which are 10° apart, put nine more directions, one degree from the next. Prove with cards: D for the whole way is at most the sum of the ten D for the single steps.
- (d) What does (3) say for 1° and for 10°?
- (e) Write the theorem of the paper in one sentence that contains the word "steps".

<details class="check" markdown="1">
<summary>Solution</summary>

(a) On the left stands 1 − cos y, about y²/2. On the right $$\lvert\vec a\cdot(\vec b-\vec c)\rvert$$. If a points along b − c, this is the length of b − c, so 2 sin(y/2), about y. For small y the square is far below. For 10°: **0.0152 ≥ 0.1743**, false.

(b) Equal results mean A(b)B(c) = +1, so −A(b)A(c) = +1: *the card has different answers at b and at c.* D counts the cards that change their answer between b and c.

(c) A card that has different answers at b and at c must change on the way, and so **on at least one of the ten steps**. The share of the cards that change somewhere is at most the sum of the ten shares. If D depends only on the angle, as in (3), this means

$$D(10^\circ) \le 10 \cdot D(1^\circ)$$

This is the union bound of [lesson 14.1](/math/probability-and-statistics/outcomes-events-and-the-rules-of-probability/). *For the change of the answer there is no other way than through the steps.*

{% include figure.html name="bl-steps" caption="How many of a million pairs give equal results. Lists of answers can climb at most in a straight line from step to step. The quantum rule climbs with the square." %}

(d) sin²(0.5°) = 0.0000762 and sin²(5°) = 0.00760. That is **a hundred times as much, and ten times were allowed**.

(e) For instance: "What is written on a card can change in ten small steps by at most ten times as much as in one, but quantum theory asks for a hundred times as much."

**Check.** For the arrow as a card D = θ/π, and 10° gives exactly ten times 1°. A great circle is crossed only once ✓.

**Answer:** (a) y²/2 against y; 0.0152 against 0.1743. (b) The card changes its answer between b and c. (c) It must change on one of the ten steps. (d) 0.0000762 and 0.00760, a hundred times. (e) See above.

</details>

*Write in the notebook:* "**the heart:** what is settled beforehand adds up. The quantum rule grows with the square."

**14.** *Which three directions?* Later in the paper Bell takes a · c = 0 and a · b = b · c = 1/√2.

- (a) By how much is (15) violated for these directions, with (3)?
- (b) Are there better ones? Find the largest possible violation of (15), for all directions in space.
- (c) Draw your three arrows. Where have you seen them?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The violation is the right side minus the left:

$$F = \lvert\vec a\cdot\vec b - \vec a\cdot\vec c\rvert + \vec b\cdot\vec c - 1$$

Here F = 1/√2 + 1/√2 − 1 = √2 − 1 = **0.414**.

(b) First hold b and c fixed, with the angle y. $$\lvert\vec a\cdot(\vec b-\vec c)\rvert$$ is largest if a points along b − c, and then it is the length $$\lvert b-c\rvert$$ = 2 sin(y/2). With s = sin(y/2) we have cos y = 1 − 2s², so

$$F = 2s + (1 - 2s^2) - 1 = 2s - 2s^2$$

This parabola has its top at s = ½, so at **y = 60°**, with F = **½**. *One unknown after the other: first the best a, then the best angle.*

(c) a along b − c makes 60° with b and 120° with c. These are the directions of Problem 12 (d), so **boat, moon and plum**. Synne's wheel was the best possible one for three directions. Bell's own choice shows less, 0.414 against 0.5.

{% include figure.html name="bl-arrows" caption="Left: the directions of the paper. Right: the best ones. If the middle arrow is turned round, all three are 120° apart." %}

**Check.** For Bell's own b and c, 45° apart, the formula gives 0.472. So even there Bell's a is not the best one, and 0.414 lies below ✓.

**Answer:** (a) 0.414. (b) ½, at 60° between b and c, a along b − c. (c) The three pictures of the fair.

</details>

## Part 4: Not exactly, but nearly

No magnet stands at exactly 60°, and no device gives exactly −1. If the proof stopped here, somebody could say: *then P is just not quite (3), but nearly.*

> Nor can the quantum mechanical correlation (3) be arbitrarily closely approximated by the form (2). The formal proof of this may be set out as follows. We would not worry about failure of the approximation at isolated points, so let us consider instead of (2) and (3) the functions
>
> $$\overline P(\vec a, \vec b) \ \text{ and }\ \overline{-\vec a\cdot\vec b}$$
>
> where the bar denotes independent averaging of P(a′, b′) and −a′ · b′ over vectors a′ and b′ within specified small angles of a and b. Suppose that for all a and b the difference is bounded by ε:
>
> $$\lvert \overline P(\vec a, \vec b) + \vec a\cdot\vec b\rvert \le \epsilon \qquad (16)$$
>
> Then it will be shown that ε cannot be made arbitrarily small.
>
> Suppose that for all a and b
>
> $$\lvert \overline{\vec a\cdot\vec b} - \vec a\cdot\vec b\rvert \le \delta \qquad (17)$$
>
> Then from (16)
>
> $$\lvert \overline P(\vec a, \vec b) + \vec a\cdot\vec b\rvert \le \epsilon + \delta \qquad (18)$$

**15.** *The bar.*

- (a) What does the bar do for somebody who builds a device? And what does it do for the proof?
- (b) Suppose a′ is spread evenly over all directions within 5° of a, and b′ likewise. How large is δ?
- (c) Compare (16) with the two sentences before it. Is it printed as it was meant? Then prove (18).
- (d) Which of the two, ε and δ, can the experimenter make small, and which one is the claim about?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Every real magnet is a little askew, and the beam has a certain width. What one measures is always an average over a small cone. For the proof the bar is a protection: a theory could give nonsense in a few single directions and be right everywhere else. *Such exceptions disappear in the average.*

(b) The mean of all arrows a′ within the cone points along a, and its length m is the mean of cos. On a sphere all heights between cos 5° and 1 are equally frequent, because zones of equal height have equal area ([lesson 10.11](/math/integral-calculus/areas-volumes-and-lengths/)). So

$$m = \frac{1 + \cos 5^\circ}2 = 0.9981$$

Averaging a′ and b′ independently gives m² · a · b. The difference is largest for a = b: δ = 1 − m² = **0.0038**.

(c) **A bar is missing in (16), over a · b.** The difference that is to be bounded by ε is the one between the two functions with the bar. And as it is printed, (16) would say more than (18), so that (17) and δ would not be needed at all. *A line that nobody needs is a hint too.* With the bar, (18) is the triangle inequality: $$\overline P + \vec a\cdot\vec b = (\overline P + \overline{\vec a\cdot\vec b}) + (\vec a\cdot\vec b - \overline{\vec a\cdot\vec b})$$. The first bracket is at most ε in size, the second at most δ.

(d) δ is pure geometry, and with narrow cones it becomes as small as one likes. **ε says how well the theory (2) can follow quantum theory.** It is what the claim is about.

**Check.** For a cone of 10° δ is 0.0151, four times as much for twice the angle ✓.

**Answer:** (a) It describes real devices, and it removes isolated exceptions. (b) 0.0038. (c) A bar is missing over a · b; then the triangle inequality. (d) δ; the claim is about ε.

</details>

> From (2)
>
> $$\begin{aligned} &\overline P(\vec a, \vec b) = \\[4pt] &\ \int d\lambda\,\rho(\lambda)\,\overline A(\vec a, \lambda)\,\overline B(\vec b, \lambda) \quad (19) \end{aligned}$$
>
> where
>
> $$\lvert\overline A(\vec a, \lambda)\rvert \le 1 \ \text{ and }\ \lvert\overline B(\vec b, \lambda)\rvert \le 1 \ \ (20)$$
>
> From (18) and (19), with a = b,
>
> $$\begin{aligned} &d\lambda\,\rho(\lambda)\,[\overline A(\vec b, \lambda)\,\overline B(\vec b, \lambda) + 1] \\[4pt] &\qquad \le \epsilon + \delta \qquad (21) \end{aligned}$$

**16.** *Between yes and no.*

- (a) What is $$\overline A(\vec a, \lambda)$$? For the arrow as a card and a cone of 5°: for how many λ is it neither +1 nor −1?
- (b) Is (21) printed as it was meant? Derive it.
- (c) In Part 3 stood (13), "it is the same card". What has taken its place?
- (d) The bracket in (21) is never negative. Why, and why will this matter?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The mean of the answers of *one* card λ to all questions in the small cone around a. If it answers all of them in the same way, it is ±1. If the border between *yes* and *no* runs through the cone, it lies between. For the arrow this happens if λ is less than 5° away from the great circle at right angles to a. This belt covers all heights between −sin 5° and sin 5°, so the share sin 5° = **8.7 per cent** of the sphere.

(b) **The integral sign is missing.** With a = b (18) says $$\lvert\overline P(\vec b, \vec b) + 1\rvert \le \epsilon + \delta$$. With (19), and 1 written as ∫ρ, this is

$$\int d\lambda\,\rho(\lambda)\,[\overline A(\vec b, \lambda)\,\overline B(\vec b, \lambda) + 1] \le \epsilon + \delta$$

Without the sign there would be a density on the left and a number on the right. *What kind of thing is it?* The first question finds this slip at once.

(c) (21) itself. (13) said: A and −B are the same, always. (21) says: **on average they are nearly the same.** From a condition that no device fulfils there has become one that can be measured.

(d) By (20) the product is at least −1. So one may add this bracket, or estimate it from above, without worrying about signs. In the next lines absolute values are taken, and there it stays as it is.

**Check.** For ε = δ = 0 (21) gives (13) back ✓.

**Answer:** (a) The mean answer of one card within the cone; 8.7 per cent. (b) The integral sign is missing. (c) The inequality (21). (d) Because the product is ≥ −1; the absolute value changes nothing.

</details>

> From (19)
>
> $$\begin{aligned} &\overline P(\vec a, \vec b) - \overline P(\vec a, \vec c) \\[4pt] &= \int d\lambda\,\rho(\lambda)\,[\overline A(\vec a, \lambda)\overline B(\vec b, \lambda) \\[2pt] &\qquad\qquad - \overline A(\vec a, \lambda)\overline B(\vec c, \lambda)] \\[4pt] &= \int d\lambda\,\rho(\lambda)\,\overline A(\vec a, \lambda)\overline B(\vec b, \lambda) \\[2pt] &\qquad\qquad [1 + \overline A(\vec b, \lambda)\overline B(\vec c, \lambda)] \\[4pt] &- \int d\lambda\,\rho(\lambda)\,\overline A(\vec a, \lambda)\overline B(\vec c, \lambda) \\[2pt] &\qquad\qquad [1 + \overline A(\vec b, \lambda)\overline B(\vec b, \lambda)] \end{aligned}$$
>
> Using (20) then
>
> $$\begin{aligned} &\lvert\overline P(\vec a, \vec b) - \overline P(\vec a, \vec c)\rvert \\[4pt] &\ \le \int d\lambda\,{\propto}(\lambda)\,[1 + \overline A(\vec b, \lambda)\overline B(\vec c, \lambda)] \\[4pt] &\ + \int d\lambda\,\rho(\lambda)\,[1 + \overline A(\vec b, \lambda)\overline B(\vec b, \lambda)] \end{aligned}$$
>
> Then using (19) and 21)
>
> $$\lvert\overline P(\vec a, \vec b) - \overline P(\vec a, \vec c)\rvert \le 1 + \overline P(\vec b, \vec c) + \epsilon + \delta$$
>
> Finally, using (18),
>
> $$\begin{aligned} &\lvert\vec a\cdot\vec c - \vec a\cdot\vec b\rvert - 2(\epsilon + \delta) \\[4pt] &\qquad \le 1 - \vec b\cdot\vec c + 2(\epsilon + \delta) \end{aligned}$$
>
> or
>
> $$\begin{aligned} 4(\epsilon + \delta) \ge{} &\lvert\vec a\cdot\vec c - \vec a\cdot\vec b\rvert \\[4pt] &+ \vec b\cdot\vec c - 1 \qquad (22) \end{aligned}$$

**17.** *The last chain.*

- (a) What is wrong in the print?
- (b) The middle equation looks as if it had fallen from the sky. What has been added, and what taken away? How can one find it oneself?
- (c) Account for the four in (22): which step costs how much?
- (d) Bell puts in his three directions. What does he get for ε, with the cone of Problem 15? What do you get with the best directions?
- (e) Have we now proved more or less than in Part 3?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) "∝(λ)" is not a sign for anything here. It must be **ρ(λ)**, as in the line below. And before "21)" a bracket is missing.

(b) Added and taken away is one and the same product:

$$\overline A(\vec a)\,\overline B(\vec b)\,\overline A(\vec b)\,\overline B(\vec c)$$

It stands in both integrals, once with plus and once with minus. How one finds it: in Part 3 one pulled out A(b)², which was 1. That no longer works, since $$\overline A(\vec b)^2$$ may be smaller than 1. So one asks what one *would like to have*: a bracket that can be measured, 1 + A(b)B(c), and a bracket that is nearly zero, 1 + A(b)B(b). *One writes down the desired end and pays the difference.*

(c) The second integral costs **1** time (ε + δ), by (21). Replacing $$\overline P(\vec b, \vec c)$$ by −b · c costs **1**. Replacing the two P on the left costs **1 each**. Together **4**.

(d) $$\epsilon + \delta \ge \tfrac14(\sqrt2 - 1) = 0.1036$$, and with δ = 0.0038 ε must be at least **0.0998**. With the best directions the right side of (22) is ½, so ε + δ ≥ **1/8**, and ε at least 0.121.

(e) **More.** For ε = δ = 0 (22) becomes (15) with (3) put in. So Part 3 is contained in it. And in addition we know a *distance*: every theory of the form (2) is wrong somewhere by at least about a tenth, and that can be measured with a few hundred pairs.

**Check.** Bell's own example must respect the bound. (10) is wrong by 0.2105 at most, and that is above 0.125 ✓.

**Answer:** (a) ∝ in place of ρ, and a missing bracket. (b) A product that stands in both integrals. (c) 1 + 1 + 2 = 4. (d) 0.0998; 0.121. (e) More: a distance.

</details>

**18.** *Without ε.* ε and δ make the chain look more complicated than it is.

- (a) Leave (18) and (21) out altogether. Which inequality between four means can you read off that holds for *every* theory of the form (2)?
- (b) A real source is not perfect. Let P(a, b) = −v cos θ with a number v below 1. From which v on is your inequality violated, with Bell's directions and with the best ones?
- (c) How often may a device with parallel magnets give equal results at most, so that it can still show something?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The first integral is 1 + P(b, c), the second 1 + P(b, b). So

$$\lvert P(\vec a, \vec b) - P(\vec a, \vec c)\rvert \le 2 + P(\vec b, \vec b) + P(\vec b, \vec c)$$

Here nothing is assumed about P(b, b). *All four numbers can be measured, and no theory of quanta is needed.* For P(b, b) = −1 it is (15).

(b) Best directions, 60°, 60° and 120°: on the left v/2 + v/2 = v, on the right 2 − v − v/2. Violated if $$v > 2 - \tfrac32 v$$, so **v > 0.8**. Bell's directions: $$v/\sqrt2 > 2 - v - v/\sqrt2$$, so $$v > 2/(1 + \sqrt2)$$ = **0.828**.

(c) Equal results at θ = 0 have the share (1 − v)/2. With v = 0.8 that is **a tenth**. Whoever finds more than 10 per cent of equal pairs with parallel magnets need not go on, at least not in this way.

**Check.** v = 1: 1 against ½ ✓, as in Problem 12 (d).

**Answer:** (a) $$\lvert P(a,b)-P(a,c)\rvert$$ ≤ 2 + P(b, b) + P(b, c). (b) 0.828 and 0.8. (c) At most in 10 per cent.

</details>

{% include viz.html type="function-plot" family="tripod" caption="Above: the mean of the product against the angle, for the particles (curve) and for the arrow as a card (straight). The three dots are the three pairs of directions. Below: the difference that Problem 18 compares, and a mark at the most that lists of answers allow." %}

*Try it:* begin with 60° and 60°, then take Bell's 45° and 45°. Then bring c close to b, only 5° away, and look how the arrow stays exactly at its mark while the particles pass theirs. And finally lower the quality v of the source until nothing can be seen any more.

## Part 5: One letter

**19.** *What was the second b for?* The next step is not in the paper. It was taken five years later, and everything you need for it lies in front of you.

In the last chain b appears in both tents. In the first tent it was needed so that 1 + A(b)B(b) becomes small. In Problem 18 this advantage has been given up.

- (a) Replace the b of the *first* magnet by a new direction d, everywhere in the chain. Which inequality do you get? Then do it with 1 − … in place of 1 + … in both brackets.
- (b) Look for four directions in a plane with which (3) violates it as much as possible.
- (c) Prove that (3) cannot do more, with whatever directions in space.
- (d) From which v on does it work now?
- (e) What does it say about ε? Compare with Problem 17, and with the theory (10).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With plus: $$\lvert P(\vec a, \vec b) - P(\vec a, \vec c)\rvert \le 2 + P(\vec d, \vec c) + P(\vec d, \vec b)$$. With minus the same with 2 minus the two means. Both together:

$$\begin{aligned} &\lvert P(\vec a, \vec b) - P(\vec a, \vec c)\rvert \\[4pt] &\qquad + \lvert P(\vec d, \vec b) + P(\vec d, \vec c)\rvert \le 2 \end{aligned}$$

Two settings on each side, four means, and **nothing has to be perfect**.

(b) With (3) the left side is $$\lvert\vec a\cdot(\vec b-\vec c)\rvert$$ + $$\lvert\vec d\cdot(\vec b+\vec c)\rvert$$. a should point along b − c and d along b + c. If b and c are at right angles, both sums have the length √2. Then a and d are at right angles too, and b lies in the middle between them, 45° from each. In total **2√2 = 2.83**.

(c) For given b and c at most $$\lvert b-c\rvert$$ + $$\lvert b+c\rvert$$ comes out. The two are the diagonals of a rhombus with the side 1, and $$\lvert b-c\rvert^2$$ + $$\lvert b+c\rvert^2$$ = 4. Two numbers whose squares add up to 4 have a sum of at most 2√2, namely when they are equal ([lesson 5.10](/math/advanced-algebra/inequalities-as-tools/)). *Nature violates the inequality, but not without limit.*

(d) $$2\sqrt2\,v > 2$$, so **v > 0.707**. Before it was 0.8.

(e) If each of the four means is wrong by at most ε, then 2√2 − 4ε ≤ 2, so

$$\epsilon \ge \frac{\sqrt2 - 1}2 = 0.2071$$

That is **exactly twice** what Bell proves. And the simple theory (10), which he takes as an example on his third page, is wrong by 0.2105 at most. *There is hardly any room left between the two.* The arrow as a card is nearly the best of all theories without waffles, and the paper does not say so.

{% include figure.html name="bl-scale" caption="How far every theory of the form (2) must be wrong somewhere: three proofs, each better than the one before. The last bar: how far the arrow as a card is wrong." %}

**Check.** Put d = b into (a) with the plus sign: it is the inequality of Problem 18 ✓.

**Answer:** (a) The sum of the two absolute values is at most 2. (b) 2√2, with 45° between neighbours. (c) The diagonals of a rhombus. (d) 0.707. (e) ε ≥ 0.2071; (10) has 0.2105.

</details>

## Part 6: Change sides

You have proved a sentence with "always". Now change sides and try to break it. You are on Leif's side: *no waffles, only cards, and yet the numbers of Saturday.* Where is there still a hole?

> Conceivably they might apply only to experiments in which the settings of the instruments are made sufficiently in advance to allow them to reach some mutual rapport by exchange of signals with velocity less than or equal to that of light. In that connection, experiments of the type proposed by Bohm and Aharonov [6], in which the settings are changed during the flight of the particles, are crucial.

These are almost the last words of the paper. "They" are the predictions of quantum theory.

**20.** *A bad connection.* The next summer the waffle stall stands behind the hill. Now Hedda says in some rounds: "The picture is blurred, I see nothing." Such rounds are left out, for nobody can be blamed for a blurred picture. At the end Synne counts: equal pictures, always equal answers. Different pictures, equal answers in a quarter. And no waffles far and wide.

- (a) How do they do it? Find the cards and a rule for the blurred pictures.
- (b) Check both numbers. In what share of the rounds is Hedda's picture blurred?
- (c) Can Synne see from Hedda's slips that something is wrong?
- (d) What should Synne demand? Take a "blurred" as a *no* and calculate both numbers again.
- (e) What does it mean for an experiment with particles, and for your column "assumed"?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) They use only the six cards on which one picture stands alone. On such a card two pictures have the same answer, and it is these two that spoil the share. With the card they agree on *one of these two* as the blurred one. If Hedda's wheel stops there, Hedda sees nothing. Espen always answers.

{% include figure.html name="bl-lost" caption="One card: yes, no, no. Rows are Espen's picture, columns are Hedda's. The last column is blurred. Of the four fields that remain for different pictures only one agrees." %}

(b) Take the card *yes, no, no* with the third picture blurred. Hedda answers only for the first and the second. For different pictures four pairs are left (Espen first): (1, 2), (2, 1), (3, 1), (3, 2). Only (3, 2) agrees, so **1/4**. For equal pictures both read the same card: always. The picture is blurred in **a third** of the rounds.

(c) Not from what stands on them. If all six cards and both choices are equally frequent, every picture is blurred equally often, and half of the answers are *yes*. Only the *number* of blurred slips is strange, a third in Hedda's tent and none in Espen's. But a worn wheel would look the same.

(d) That every round counts, and that "blurred" is an answer. As a *no* it gives for equal pictures 2/3 · 1 + 1/3 · 1/2 = **5/6** and for different ones 2/3 · 1/4 + 1/3 · 1/2 = **1/3**. *The wonder has gone, and only because nothing has been left out.*

(e) A device that does not notice every particle leaves rounds out. If λ decides which ones, cards can pass for something that they are not. So "**the pairs that were counted are a fair sample**" is an assumption that is not in the paper, and one needs it as long as many particles are lost.

**Check.** Of the nine fields three are blurred, two show equal pictures and four different ones: 3 + 2 + 4 = 9 ✓.

**Answer:** (a) One of the two equal pictures on the card is the blurred one. (b) 1 and 1/4; a third. (c) No. (d) Count all rounds; 5/6 and 1/3. (e) That the counted pairs are a fair sample has to be assumed or made unnecessary.

</details>

**21.** *In good time.* The other hole is the one Bell himself names.

- (a) The tents are 80 m apart, and sound travels 340 metres in a second. Suppose both wheels stop at the same moment. How quickly after that would Hedda have to answer, so that no cry from Espen's tent can help?
- (b) In 2015 two devices stood 1,280 m apart in Delft. How long does light take for this distance?
- (c) In this time a direction has to be drawn by chance, the magnet has to be set and the result has to be read. In Delft the first two took at most 480 ns, reading 3.7 µs. What is left over?
- (d) Somebody saves effort and prints the list of all settings the day before. No signal is sent. Why is the experiment worthless all the same? Which sign in (2) would be wrong?
- (e) An opponent says: "The drawing by chance and the particles have a common cause, long ago." Can you refute that?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 80/340 = **0.24 s**. That is about as fast as somebody can press a button when a light goes on. Against Birger, who sees Espen's wheel from half way, only 0.12 s would be safe, and against a sign with a lamp not even that would help.

(b) 1,280 m / (3.00 · 10⁸ m/s) = **4.27 µs**.

(c) 4.27 − 3.70 − 0.48 = 0.09 µs, so **90 nanoseconds**. The paper from Delft uses exactly this time to cover the uncertainty of its clocks and distances. *So the 1,280 metres are not a record but a calculation: one needed them.*

(d) Then the card can be chosen to suit the list. **ρ(λ) would have to be written ρ(λ; a, b)**, and the proof breaks at the first step: P(a, b) and P(a, c) would no longer be means over the *same* cards. In the fair Hedda and Espen would take a card on which the two pictures of this round differ.

(e) **No.** Whoever allows that everything that happens is arranged with everything else can explain every result of every experiment, this one and all others. One can only push the common cause further back, for instance by drawing with the light of distant stars. *It stays in the column "assumed", and it is good to know that it is there.*

**Check.** 0.48 + 3.7 + 0.09 = 4.27 ✓.

**Answer:** (a) 0.24 s. (b) 4.27 µs. (c) 90 ns. (d) The cards could know the settings; ρ would depend on a and b. (e) No; one can only move the cause further back.

</details>

**22.** *245 pairs.* The experiment in Delft uses the inequality of Problem 19 with four combinations of settings. It reports S = 2.42 ± 0.20 from 245 pairs, where S is the sum of the four means with the best signs, and lists give at most 2.

- (a) Where does the ± 0.20 come from? Calculate it. Assume that the four combinations are equally frequent and that the four means are of equal size.
- (b) How many times the error lies between S and 2? What is the chance of a result this high, if the truth is 2?
- (c) The authors give this chance as 0.019 in one place, and 0.039 in another, where they manage with fewer assumptions. Which assumption could make the difference? Which of the two would you put into the title?
- (d) How many pairs are needed for five times the error, if S remains 2.42?
- (e) What does 2.42 say about the v of Problem 18?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each mean is 2.42/4 = 0.605, from 245/4 = 61 pairs. Its error is $$\sqrt{(1 - 0.605^2)/61.25} = 0.1017$$. Four independent errors add up by squares: $$0.1017 \cdot \sqrt4 = 0.203$$. **That is the 0.20.** You have checked a printed error with nothing but the number of pairs.

(b) 0.42/0.20 = **2.1**, and beyond 2.1 the bell curve has **0.018**.

(c) The bell curve is an approximation. It assumes that the pairs are independent of each other, that 61 of them are enough, and that the settings were perfectly random. But whoever defends cards may say: my cards *remember* what happened before and adapt. The cautious calculation allows this and comes to 0.039. It is the one for the title, for here one wants to refute *all* theories of the form (2), also the clever ones. In the abstract stands 0.039.

(d) The error falls with the root of the number: $$0.203\sqrt{245/n} = 0.42/5$$ gives n = 245 · (0.203 · 5/0.42)², **about 1,430**.

(e) $$S = 2\sqrt2\,v$$, so v = 2.42/2.83 = **0.86**. That is above 0.707, and also above the 0.8 for the inequality with three directions.

**Check.** If S stood at 2√2, the four means would be 0.707, and the error 0.18. The measured value lies about two errors below it, and two errors above 2 ✓. *With 245 pairs one cannot say more.*

**Answer:** (a) 0.203. (b) 2.1 errors, 0.018. (c) Above all that the pairs are independent of what came before; 0.039. (d) About 1,430. (e) 0.86.

</details>

## Part 7: Far away from the particles

In these three problems there are no magnets. Each one begins by asking what you recognise.

**23.** Three vets judge the same 200 X-ray pictures of dogs' hips, each alone: *healthy* or *ill*. A report says: the first and the second differ in 18 pictures, the second and the third in 15, and the first and the third in 46.

- (a) Find two different reasons why this cannot be.
- (b) Which numbers are possible in place of the 46?
- (c) What could have happened, without anybody having lied?
- (d) If there are three judgements, *healthy*, *doubtful* and *ill*, which of your reasons is left?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The three vets are three directions, each picture is a card with three answers, and "differ" is the D of Problem 13.

(a) *First, the steps.* Where the first and the third differ, there must be a change between the first and the second or between the second and the third. So at most 18 + 15 = 33. *Second, counting.* For one picture the number of pairs that differ is 0 or 2, never 1 or 3. So the three numbers together must be **even**. But 18 + 15 + 46 = 79.

(b) At most 33, and at least 18 − 15 = 3, because the second and the third can undo only 15 of the 18. And it must be odd. So **3, 5, 7, …, 33**.

(c) The three comparisons do not come from the same 200 pictures. Perhaps one vet left out the blurred ones, and then different pictures were missing in each comparison. *That is Problem 20 once more.* Or somebody judged a second time after having seen a colleague's list. Then the card has been changed, and that is the waffle stall.

(d) The first one. It needs only "whoever is different at the end has changed on the way". The second one fails, since three different judgements give 3 differing pairs.

**Check.** 33 is reached if the 18 and the 15 are different pictures. In the 18 the first vet stands alone, and in the 15 the third one ✓.

**Answer:** (a) At most 33, and the sum must be even. (b) The odd numbers from 3 to 33. (c) Not the same pictures, or not judged independently. (d) Only the first.

</details>

**24.** Three ice cream parlours stand by the same lake. A consultant writes: "The daily takings of any two of them have the correlation −0.6. What one of them gains, the other two lose."

- (a) Prove that this cannot be. What is the lowest value that all three correlations can have together?
- (b) Now only *good day* or *bad day* is noted, and each parlour has as many good days as bad ones. What is the lowest value then?
- (c) Lay three arrows of length 1 in a plane so that each two have the dot product of (a). What do you see? Explain with it in one sentence what the difference is between (2) and (3).
- (d) How can a careful person with a good computer get −0.6 three times?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Three quantities, and only pairs are ever compared. *Do the three pairs fit together at all?*

(a) Bring the three takings to the mean 0 and the variance 1. The variance of their sum is

$$3 + 2 \cdot (r + r + r) = 3 + 6r$$

and a variance is never negative. So r ≥ **−½**. With −0.6 the variance would be −0.6.

(b) Good is +1, bad is −1. The sum of three such numbers is odd, so its square is at least 1. Hence 3 + 6r ≥ 1, and r ≥ **−⅓**. This is Problem 1 again: 1/3 of the pairs agree at least, and 2 · ⅓ − 1 = −⅓.

(c) They are 120° apart: **boat, moon and plum**. A correlation is the dot product of two arrows of length 1 ([lesson 12.2](/math/linear-algebra/dot-product-length-and-projection/)). In one sentence: *(3) allows everything that arrows can do, and (2) only what numbers ±1 can do, and at 120° this is −½ against −⅓.*

(d) By leaving out days. If the first parlour is closed on Mondays, the second on Tuesdays and the third on Wednesdays, each pair is calculated from different days. Each number is right for its days, and together they belong to no lake in the world. *Many programs do this without saying so when values are missing.*

**Check.** For n parlours n + n(n − 1)r ≥ 0, so r ≥ −1/(n − 1). For two it is −1, which is right ✓.

**Answer:** (a) The variance of the sum would be negative; −½. (b) −⅓. (c) 120° apart; arrows can do more than ±1. (d) If values are missing, each pair comes from different days.

</details>

**25.** Five cousins sit around a table, and everybody quarrels with both neighbours. For dinner they are to be put at two tables so that as many of the five quarrels as possible are separated.

- (a) How many can be separated?
- (b) Lay the cousins as arrows in a plane, so that neighbours are always 144° apart. Then throw a line through the centre at random. Those on one side go to the first table. How many quarrels are separated on average? And how many at least?
- (c) Now any number of people, with quarrels as they come, each person an arrow in space, and a plane at random. An arrangement of arrows gets points: for each quarrel (1 − cos θ)/2. The number of separated quarrels is on average the sum of θ/π. What fraction of the first is the second at least, even in the worst case?
- (d) Suppose a computer finds the arrangement with the most points. (It can do this quickly if each arrow may have as many coordinates as there are people. The share θ/π stays the same, because any two arrows lie in one plane.) Why does the random plane then separate on average at least 87.8 per cent of what is possible, although nobody knows how much is possible?
- (e) Where on this page have you seen the quotient of (c)?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two sides of a random plane: that is the sign of a · λ, and its card is Problem 7.

(a) **4.** Going once around the table one must be back on the same side, so the number of changes is even.

(b) Each pair is separated with the chance 144/180 = 0.8, so on average 5 · 0.8 = **4**. But more than 4 is impossible. So it is **always** exactly 4, however the line falls. *If the average is as large as the largest value, there is no scatter.*

{% include figure.html name="bl-cousins" caption="Five arrows, neighbours at the table joined by lines. Every line through the centre crosses exactly four of the five." %}

(c) Compare quarrel by quarrel. If each θ/π is at least q times the points of the same quarrel, then the sum is at least q times the sum of the points, however many people there are. So one looks for the smallest value of

$$q(\theta) = \frac{\theta/\pi}{(1 - \cos\theta)/2}$$

The derivative is zero where 1 − cos θ = θ sin θ. With Newton's method θ = 2.331, so **133.6°**, and q = **0.8786**.

(d) Take the best way to divide them, with M separated quarrels. It too is an arrangement of arrows: one table up, the other one down. It gets 1 point for each separated quarrel (θ = 180°) and 0 for the others, so M points. The arrangement with the most points has *at least* M. The random plane then gives at least 0.878 times these points on average, so at least 0.878 M. *One does not know M, but one knows something that is larger.*

(e) It is the share of equal results in (10), divided by that in (3). **The quotient says how far cards can lag behind arrows.** The same sentence stands behind an experiment with particles and behind one of the best known approximation methods in computer science.

**Check.** At θ = 90° and 180° q = 1. There (10) and (3) agree ✓.

**Answer:** (a) 4. (b) 4 on average and always. (c) 0.8786, at 133.6°. (d) The best division is itself an arrangement, so the best arrangement has at least as many points. (e) (10) against (3).

</details>

**26.** *The report.* Close everything except your notebook. Write down for somebody who does not know the paper: what is claimed, what is assumed, what you have proved and checked yourself, which slips the print has, how strong the result is, and what stays open. A page is enough. *This is what you have been practising since the first lesson of this stage.*

<details class="check" markdown="1">
<summary>Solution</summary>

Ours:

"**Claimed.** No theory in which the results of both measurements are settled by a common λ, and in which no result depends on the distant setting, can give the mean −a · b, not even nearly.

**Assumed.** The formula (2). In it are hidden two conditions: A does not know b and B does not know a, which the paper calls vital. And ρ depends on neither a nor b, which it takes up only on its last page. For an experiment there is a third one: the pairs that are counted are a fair sample.

**From outside.** The mean −a · b comes from quantum theory. I have checked it with three rules for matrices.

**Proved.** First, (15), if parallel magnets always give opposite results. For each single card it is an equation. Second, (22), without this condition: 4(ε + δ) is at least √2 − 1. I have found every step, and the four is right.

**Checked.** The three examples. The first one even works without rotation, if λ is spread differently.

**Slips.** Before (6) and in the third example "towards" is wrong for obtuse angles. In (9) B(a, b) must be B(b, λ). In (16) the bar over a · b is missing, and in (21) the integral sign. On page 199 stands ∝ in place of ρ, and before 21) a bracket is missing. The sentence before (15) consists of two halves.

**Strength.** Bell's directions give 0.104 for ε + δ, the best three directions 1/8. With a fourth direction ε is at least 0.207, and the simple theory (10) is wrong by only 0.211.

**Open.** Whether there is a theory between 0.207 and 0.211. Section V, the step to other systems, which I have only read. And which of the assumptions nature does not keep. The proof does not say it."

**Check.** Each sentence has a mark: claimed, assumed, from outside, proved, checked, open. No sentence is left over that only *sounds* right ✓.

**Answer:** Two assumptions in (2), one more in the experiment. (15) and (22) proved. Six slips and a torn sentence. ε at least 0.104, truly at least 0.207.

</details>

## What became of the paper

For years, almost nothing. In 1967 John Clauser came across it by chance. In 1969 Clauser, Michael Horne, Abner Shimony and Richard Holt replaced the second b by a fourth direction, as you did in Problem 19, because only then can real devices be used. Today both limits, theirs and (15), are called **Bell's inequality**. In 1972 Clauser and Stuart Freedman measured with pairs of photons a number that is at most 0.25 for all lists. They found 0.300 ± 0.008. (Most photons were lost, so the third assumption of the report was needed.)

In 1982 Alain Aspect, Jean Dalibard and Gérard Roger changed the settings while the light was on its way. That is what the last sentence of the paper asks for. In 2015 the groups in Delft and elsewhere closed both holes of Part 6 at the same time, that of the lost pairs and that of the time. In 2022 Aspect, Clauser and Anton Zeilinger received the Nobel Prize in physics. Bell had died in 1990.

What follows from it? *At least one of the sentences in your column "assumed" is false.* Which one, no experiment has told us, and those who know most about it do not agree. But one can work with it already. Suppose two devices violate the inequality of Problem 19, their settings were drawn by chance, and nothing has passed between them. Then their answers cannot all have stood on cards. (Some of them can: S = 2.42 also comes out if cards settle about every second pair.) So nobody can have known them all before, not even whoever built the devices, and one can calculate how much was new. In 2010 a group obtained in this way 42 new random bits, with a confidence of 99 per cent, from two atoms about a metre apart. *It took a month of measurements. In return the chance comes with a certificate.*

And the fair? Synne never told the visitors about the waffles. The show is said to be better than before.

## What to take from this page

- **Three questions and two answers: two must agree.** The smallest case contained the whole theorem.
- **What is settled beforehand adds up from step to step.** The quantum rule grows with the square.
- **An assumption can hide in what a bracket does not contain.** Ask of every function what it does not know.
- **Before you prove that something is impossible, look at everything that is possible.** One example kills a proof of impossibility.
- **An inequality that is kept shows nothing.** Look for the place where it hurts, and then for the place where it hurts most.
- **An exact proof often dies of the first small error.** So ask for the version with ε, and count how often ε is paid.
- **Write down the end you would like to have, and pay the difference.**
- **Then change one letter.** A term that you no longer need shows the way to a better theorem.
- **Change sides.** Lost rounds and lists that are printed too early break the proof without breaking a single line of it.
- **Three pairs need not fit together.** That is true of particles, of vets and of ice cream.

## Read the original

Six pages. You know every line now, and more than one line that is not there. Read it once more from beginning to end, without a pencil. Pay attention to the tone. Somebody has a result that will change physics, and writes: "The example considered above has the advantage that it requires little imagination to envisage the measurements involved actually being made."

## In code

Optional. Nothing depends on it.

The program is a fair with five couples. Each couple is a function that gets both pictures, `p` for Espen and `q` for Hedda. *Look at which of the two letters stands in whose answer.* In the first couple everything is honest. In the second one Hedda hears the waffles. In the third one some pictures are blurred. In the fourth one the card is an arrow. The last couple is a pair of particles, and there the program needs both directions at once, because no other way to calculate it exists. Below that it determines S of Problem 19 for the arrow and for the particles.

```python
"""A fair with five couples, and what their answers have in common."""
import math
import random

PICTURES = (0, 1, 2)      # boat, moon, plum: 0, 120 and 240 degrees


def card(coin):
    """Three answers agreed on beforehand; one picture stands alone."""
    lonely, answer = coin.choice(PICTURES), coin.choice((1, -1))
    return [-answer if k == lonely else answer for k in PICTURES], lonely


def cards(p, q, coin):
    c, _ = card(coin)
    return c[p], c[q]


def waffles(p, q, coin):
    c, _ = card(coin)
    cry = p                                    # Birger shouts p
    same = q == cry or coin.random() < 0.25
    return c[p], c[cry] if same else -c[cry]


def blurred(p, q, coin):
    c, lonely = card(coin)
    hidden = coin.choice([k for k in PICTURES if k != lonely])
    return c[p], None if q == hidden else c[q]


def arrow(p, q, coin):
    turn = coin.uniform(0, 2 * math.pi)        # the card is an arrow

    def says(k):
        return 1 if math.cos(turn - k * 2 * math.pi / 3) > 0 else -1
    return says(p), says(q)


def particles(p, q, coin):
    angle = (p - q) * 2 * math.pi / 3
    same = coin.random() < math.cos(angle / 2) ** 2
    first = coin.choice((1, -1))
    return first, first if same else -first


def fair(couple, rounds, coin):
    """Shares of equal answers, and the share of blurred rounds."""
    seen, equal, lost = [0, 0], [0, 0], 0
    for _ in range(rounds):
        p, q = coin.choice(PICTURES), coin.choice(PICTURES)
        first, second = couple(p, q, coin)
        if second is None:
            lost += 1
            continue
        seen[p != q] += 1
        equal[p != q] += first == second
    return equal[0] / seen[0], equal[1] / seen[1], lost / rounds


def four_means(particle, pairs, coin):
    """S of Problem 19, first magnet at 0 and 90, second at 45, 135."""
    mean = {}
    for a in (0, 90):
        for b in (45, 135):
            total, angle = 0, math.radians(b - a)
            for _ in range(pairs):
                if particle:
                    equal = coin.random() < math.sin(angle / 2) ** 2
                    total += 1 if equal else -1
                else:
                    turn = coin.uniform(0, 2 * math.pi)
                    up = math.cos(turn) > 0
                    total += -1 if up == (math.cos(turn - angle) > 0) else 1
            mean[a, b] = total / pairs
    return (abs(mean[0, 45] - mean[0, 135])
            + abs(mean[90, 45] + mean[90, 135]))


if __name__ == "__main__":
    coin = random.Random(1964)
    print("couple      same picture  different  blurred")
    for couple in (cards, waffles, blurred, arrow, particles):
        one, two, lost = fair(couple, 90_000, coin)
        print(f"{couple.__name__:10s}{one:14.3f}{two:11.3f}{lost:9.3f}")
    print(f"\nS, arrow as a card: {four_means(False, 50_000, coin):.2f}")
    print(f"S, particles:       {four_means(True, 50_000, coin):.2f}")
```

It prints:

```text
couple      same picture  different  blurred
cards              1.000      0.333    0.000
waffles            1.000      0.252    0.000
blurred            1.000      0.251    0.335
arrow              1.000      0.331    0.000
particles          1.000      0.252    0.000

S, arrow as a card: 1.99
S, particles:       2.82
```

Only the couples who cheat, and the particles, come below a third. (The 0.331 of the arrow is chance: with 60,000 rounds the scatter is 0.002.) And only the particles come above 2.

**Your turn.** Write a sixth couple, with only two different cries (Problem 2 (b)). First with the share 1/6, and then so that a quarter comes out. Can your function be written so that Hedda's line contains Espen's picture only within the cry?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def two_cries(p, q, coin):
    c, lonely = card(coin)
    special = coin.choice([k for k in PICTURES if k != lonely])
    cry = p == special                         # all that Birger says
    if cry and q != special:
        return c[p], -c[special]
    return c[p], c[q]


def quarter(p, q, coin):
    couple = cards if coin.random() < 0.5 else two_cries
    return couple(p, q, coin)


coin = random.Random(12)
for couple in (two_cries, quarter):
    one, two, lost = fair(couple, 90_000, coin)
    print(f"{couple.__name__:10s}{one:14.3f}{two:11.3f}{lost:9.3f}")
```

It prints, below the lines from above:

```text
two_cries          1.000      0.167    0.000
quarter            1.000      0.252    0.000
```

A single yes or no from tent to tent is enough. In Hedda's answer stands `cry`, and nowhere `p`.

</details>

## The shelf

This was the last paper that this track has chosen for you. Here are nine for the time after it. For each one there is **a number to hit**: when your own calculation gives it, you have understood the paper well enough. They begin with the easier ones. *We have hit all nine numbers ourselves, or found out why they cannot be hit.*

**0.3686.** Robert Metcalfe and David Boggs, "Ethernet: Distributed Packet Switching for Local Computer Networks", *Communications of the ACM* 19, 1976. 256 computers want to send tiny packets over the same cable at once. How much of the time is used? The formulas are on one page, and Table I has forty entries. We get 38 of them to the last digit. Find the other two. You need Stage 14.

**3.69.** Yaniv Leviathan, Matan Kalman and Yossi Matias, "Fast Inference from Transformers via Speculative Decoding", *Proceedings of the 40th International Conference on Machine Learning*, 2023. A small model guesses the next words, and a large one checks them all at once. How much faster does it get, and why is the result exactly the same as before? Table 1, for α = 0.8 and γ = 5. Stages 5 and 14.

**3.1 · 10¹⁵.** Niels Bohr, "On the Constitution of Atoms and Molecules", *Philosophical Magazine* 26, 1913, the first part. From the charge and the mass of the electron and one more constant follows the colour of glowing hydrogen. Calculate it with the values of 1913, then with those of today, and compare with the measured 3.290 · 10¹⁵. Mark each sentence with one of the six marks of the first lesson of this stage. Stages 3 and 10.

**0.334.** Dave Bayer and Persi Diaconis, "Trailing the Dovetail Shuffle to Its Lair", *The Annals of Applied Probability* 2, 1992. How often must one shuffle a deck of 52 cards? This number stands in Table 1 under seven shuffles. The heart is a formula with one binomial coefficient. Do it for three cards first. Stages 5 and 14.

**0.83 seconds of arc.** Albert Einstein, "On the Influence of Gravitation on the Propagation of Light", *Annalen der Physik* 35, 1911. By how much does the Sun bend the light of a star that passes close to it? The calculation is clean, and yet the answer is only half of what was measured later. Einstein doubled it himself, four years afterwards. Find out what had been assumed. Stages 10 and 16.

**4.14, and not 11.82.** Claude Shannon, "Prediction and Entropy of Printed English", *Bell System Technical Journal* 30, 1951. How much does a letter tell you? The first number is the entropy of single letters, and with any long English text you get close to it. The second one stands on page 53, together with the word of rank 8,727. *Neither the 11.82 nor the 8,727 will come out, however often you calculate.* Trust yourself. The formula in the paper is right, and what follows from it is another number. Stages 10 and 14.

**100 and 5.4.** Michael Mitzenmacher, "The Power of Two Choices in Randomized Load Balancing", *IEEE Transactions on Parallel and Distributed Systems* 12, 2001. Customers choose a queue at random. The servers are busy 99 per cent of the time, and on average a visit lasts 100 minutes, if serving takes one. Now everybody looks at *two* queues and takes the shorter one: 5.4 minutes. Stages 14 and 15.

**0.87856.** Michel Goemans and David Williamson, "Improved Approximation Algorithms for Maximum Cut and Satisfiability Problems Using Semidefinite Programming", *Journal of the ACM* 42, 1995. You already have the heart of it, from Problem 25. What is missing is how the computer finds the best arrows. Stages 12 and 13.

**1.03896.** Philippe Flajolet, Éric Fusy, Olivier Gandouet and Frédéric Meunier, "HyperLogLog: the analysis of a near-optimal cardinality estimation algorithm", *Conference on Analysis of Algorithms*, 2007. With 1.5 kilobytes one counts a billion different things, with an error of 2 per cent. It is the longest road on this shelf. The number is $$\sqrt{3\ln 2 - 1}$$, and to reach it you need the integrals of Stage 10, the residues of Stage 18 and patience.

## At the end of the track

You began with a sum that says "down 50 per cent, up 50 per cent, so nothing has changed", and with 250 missing at the end. You asked: *a fraction of what?* In the last problem you asked of a function which letter its bracket does not contain. It is the same question. In between lie twenty stages, and nearly all of them consist of it: what kind of thing is this, what does it depend on, and how do I find out whether it is true?

You will forget formulas. Everybody does, and it does not matter, for you know how one gets them back. What you should keep is something else. When a line says "it follows that", you now take a pencil. You put in the smallest case, you ask what would have to break if it were wrong, and if it does not come out, you do not think first that you are not good enough for it. *Sometimes it is the line.* You have found slips in Einstein and in Bell, in tables that thousands of people have quoted, and in this track there are certainly some too.

So take the next paper. One that nobody has chosen for you, from the field you care about. Open the notebook, make the four columns, and begin with the claim.
