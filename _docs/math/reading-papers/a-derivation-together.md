---
title: "A Derivation Reproduced Together: Einstein 1905"
description: "The fat in a drop of milk trembles, and it never stops. In May 1905 Albert Einstein, an expert at the patent office in Bern, sends off twelve pages from which it follows how far a ball must stagger in a minute, and that whoever measures it has counted the atoms. You rebuild the paper from the first line to the last: a pressure that nobody can measure, two streams that cancel, a crowd that moves with coins, and a root. You close three gaps that the paper calls easy, find a sign that is wrong and does no harm, and discover where a wrong number in the example comes from. Then you take the tables of Jean Perrin, find one entry that was worked out for the wrong liquid, and count the atoms yourself."
kind: practice
level: Beginner
time: 12 h
math: true
prereqs:
  - /math/reading-papers/testing-a-claim/
  - /math/probability-and-statistics/the-normal-distribution-in-one-and-many-dimensions/
  - /math/differential-equations/partial-differential-equations/
  - /math/vector-calculus/conservation-laws/
next:
  - /math/reading-papers/a-result-together/
---

Henni puts a drop of thinned milk under an old school microscope. Hundreds of tiny balls of fat float in the water, and not one of them is at rest. They tremble, they stagger a little to the left, a little back, a little up. Mirko looks through the tube and says: "They are alive."

They wait. After an hour the water has long been still. The balls stagger as before. After a night in the closed glass they stagger as before.

The botanist Robert Brown had the same thought in the summer of 1827, with tiny grains out of pollen. Then he did what one must do with a thought: he tried to break it. He held wood and hair and linen in a flame, crushed window glass and rocks, and among the rocks was "a fragment of the Sphinx". As soon as the powder was fine enough to float in water, it danced. *So it is not life.* But what is it? For almost eighty years nobody could say it with a number.

*What pushes the balls? How far does a push carry them? And can something so small and so stupid tell us anything that we want to know?*

It can. It tells us how many atoms there are.

{% include figure.html name="ei-grain" caption="One ball of fat, looked at every 30 seconds for 20 minutes. The straight lines are ours. Nobody saw what the ball did in between. (A calculated example with the size of Problem 19.)" %}

## The papers

- Albert Einstein, "Über die von der molekularkinetischen Theorie der Wärme geforderte Bewegung von in ruhenden Flüssigkeiten suspendierten Teilchen" (On the motion of particles suspended in liquids at rest that is demanded by the molecular-kinetic theory of heat), Annalen der Physik, fourth series, volume 17, 1905, pages 549 to 560. We read the German original, and the translations here are ours. This is the paper that we rebuild.
- Jean Perrin, "Mouvement brownien et réalité moléculaire", 1909, translated by Frederick Soddy as *Brownian Movement and Molecular Reality*, London 1910. And his book *Les Atomes*, 1913, translated by D. Ll. Hammick as *Atoms*, London 1916. From these two we take the measurements.

## How to work on this page

This is the first paper that you rebuild as a whole. So this page works differently from the labs. It does not explain the paper and then ask you something about it. *It gives you the lines of the paper, and you do the step.* Then you compare.

Four rules help.

1. **Cover the solution, and write something down before you look.** Even "I do not see how he gets from here to there" is something, if you say exactly where "here" and "there" are.
2. **Keep the notebook of the stage index.** Take one double page with four columns: *claimed, assumed, checked, open.* In Problem 21 you compare it with ours.
3. **Take the paper as it is, with its letters.** You will find that some of them are traps. That is normal.
4. **Never copy a number.** Every number in the paper that can be calculated, you calculate.

Take four sittings: Parts 1 and 2, Part 3, Parts 4 and 5, Parts 6 and 7. You need a pocket calculator with roots, logarithms and powers of ten. The physics that you need is on this page.

## The question

*What did people believe in 1905?* Chemists had calculated with atoms for a hundred years, and it had worked. But nobody had ever seen one. Some of the best scientists of the time said: atoms are a way to keep the books of chemistry, not things. Heat, they said, is described perfectly by the laws of thermodynamics, and these need no atoms.

The other side said: heat *is* the motion of molecules. The molecules of the water in Henni's glass are never at rest, they push each other all the time, and the hotter the water, the harder they push. This is the **molecular-kinetic theory of heat**.

The two sides agreed on everything that one could measure. That is the worst thing that can happen to a dispute. The paper looks for a place where they *must* differ. Its first paragraph:

> In this paper it is to be shown that, according to the molecular-kinetic theory of heat, bodies of microscopically visible size suspended in liquids must, as a result of the molecular motion of heat, perform motions of such a size that these motions can easily be detected with a microscope. It is possible that the motions to be treated here are identical with the so-called "Brownian molecular motion"; but the information about the latter that was within my reach is so inexact that I could form no judgement about it.

Read that again. The paper does not start from the trembling milk. The author is not even sure that it is the same thing. *It is what comes out.* Today the trembling is called **Brownian movement**, or Brownian motion.

## Part 1: The first round

Lesson 20.1 has shown how to begin: in rounds, and first with the claim and what stands on what. Here is the second paragraph of the paper:

> If the motion to be treated here can really be observed, together with the laws that are to be expected for it, then classical thermodynamics can no longer be regarded as exactly valid even for spaces that can be told apart with a microscope, and an exact determination of the true size of atoms is then possible. If conversely the prediction of this motion should prove to be wrong, a weighty argument would thereby be given against the molecular-kinetic conception of heat.

After that there are five sections.

- **§ 1** says that suspended balls exert a pressure on a wall which they cannot pass, exactly as dissolved molecules do. (**Suspended** means: floating in a liquid without dissolving in it.)
- **§ 2** derives this pressure from the theory of heat. A footnote says that one does not need this section to understand the results.
- **§ 3** calculates how quickly such balls spread through the liquid. For this it needs a law about the friction of a ball, which is quoted from the lectures of Gustav Kirchhoff.
- **§ 4** calculates how far a single ball gets if it moves without order, and how this depends on the quickness of the spreading.
- **§ 5** puts § 3 and § 4 together, puts in numbers, and turns the formula round.

**1.** Draw the map.

- (a) Make a box for each section and one for the law of friction. Draw an arrow from each box to the box that needs it.
- (b) The author himself says that § 2 may be left out. How is that possible, if § 3 needs the pressure?
- (c) The second paragraph has two sentences with "if". Suppose the motion is observed. Is the kinetic theory then proved? What *is* then certain?
- (d) Suppose the motion is not observed. What is then certain?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) § 5 stands on § 3 and § 4. § 3 stands on the pressure and on the law of friction. § 4 stands on an assumption that we shall look at closely: different moments of the motion know nothing of each other.

{% include figure.html name="ei-map" caption="The paper as a map. Each box stands on the boxes below it. The two boxes with a broken border are not derived in the paper." %}

(b) § 3 needs only the *result* of § 2, one line. Who believes § 1, or takes the line from somewhere else, can go on. This is a stone with a second support, and the author is honest enough to say so. For us it means that § 2 deserves less time than § 3 and § 4.

(c) **It is not proved.** "If the theory is true, there is a motion" does not say "if there is a motion, the theory is true". Something else could push the balls. But the text claims less, and rightly. Thermodynamics *forbids* the motion: in a liquid that is equally warm everywhere, nothing can be set in motion again and again without anything being used up. So if the motion is there, thermodynamics is no longer exactly valid. That is certain. And the more exactly the *laws* of the motion agree, not only the motion itself, the harder it is to believe in another cause. This is why the text says "together with the laws that are to be expected for it". That is Bayes' rule in a subordinate clause.

(d) Then the kinetic theory has made a false prediction, and one of the things it stands on is wrong. That is the safe direction of an "if". The author says "a weighty argument" and not "a refutation", because the prediction also stands on the law of friction and on the assumption of § 4.

**Check.** Take the box of the friction law away: § 3 falls, and § 5 with it, but § 4 stands. Take § 2 away: nothing falls as long as somebody else brings the pressure ✓.

**Answer:** (a) § 5 on § 3 and § 4; § 3 on the pressure and the friction; § 4 on independent steps. (b) Only its result is needed. (c) Not proved, but thermodynamics is then not exactly valid. (d) Something on the map is wrong.

</details>

Now the letters. Lesson 20.2 says: before you ask what a sign means, ask what kind of thing it is. And ask it here with special care, because this paper is more than a hundred years old.

**2.** Here is the result of the paper, the formula in § 5 for which everything is done:

$$\lambda_x = \sqrt t \cdot \sqrt{\frac{RT}{N}\,\frac1{3\pi kP}}$$

The text around it says: R is the constant of the gas law pV = RT for one gram-molecule. (A **gram-molecule**, today a **mole**, is as many grams of a substance as its molecular weight says, for instance 18 grams of water.) T is the absolute temperature. N is "the number of real molecules contained in one gram-molecule", k the coefficient of friction of the liquid, P the radius of the ball and t the time.

- (a) Three of these letters mean something else in almost every physics book of today. Which ones?
- (b) Fill in the dictionary: sign, what it is, unit in centimetres, grams and seconds, and who decides about it (a constant of nature, chosen by the experiment, or measured). In these units R = $$8.31 \cdot 10^7$$, a force has the unit g cm/s² and energy g cm²/s². The friction law says that a force K gives the ball the speed K/(6πkP).
- (c) Check with the units that $$\lambda_x$$ is a length.
- (d) Which of the letters does the author want to know in the end, and which must be known for it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) **k, P and N.** Today k is the constant of Boltzmann, R/N, and here it is the **viscosity**, how thick the liquid is. P or p is a pressure, and here P is a radius, while p really is the pressure, in § 1. And N is often just a number of things. Here it is one special number, which is called the **Avogadro number** today. Whoever reads this formula with the eyes of today sees two k and misses the whole point. In addition § 1 has the Greek letter ν (nu) for the number of balls in one cubic centimetre, which looks like a speed.

(b) The unit of k follows from the friction law. K/(6πkP) is in cm/s, so kP is (g cm/s²)/(cm/s) = g/s, and k is in g/(cm s).

| Sign | What it is | Unit |
| --- | --- | --- |
| R | gas constant | energy per degree |
| N | molecules in a mole | none |
| T | temperature | degree |
| k | viscosity | g/(cm s) |
| P | radius of the ball | cm |
| t | time | s |

R and N are given by nature. T, P and t are chosen by whoever makes the experiment, and with the liquid also k. And $$\lambda_x$$ is measured.

(c) RT/N is an energy, g cm²/s², and kP is g/s. The quotient is cm²/s. Times t it is cm², and the root is **cm** ✓. *Whoever remembers only one thing about this formula should remember this: the friction turns an energy into an area per second.*

(d) The author wants **N**. R has long been known, T, P and t are chosen, k is in the tables, and $$\lambda_x$$ is seen in the microscope. Everything else is in the hand, and the number of molecules in 18 grams of water comes out.

**Check.** Double the size of the ball. The formula gives a smaller $$\lambda_x$$, by the factor 1/√2. A larger ball trembles less ✓. In thicker liquid it trembles less ✓.

**Answer:** (a) k is the viscosity, P the radius, N the Avogadro number. (b) The table; k in g/(cm s). (c) cm. (d) N; for it R, T, k, P, t and $$\lambda_x$$ must be known.

</details>

## Part 2: A ball presses like a molecule

Dissolve sugar in water, and put a wall between it and pure water that lets the water through and not the sugar. Then the sugar presses on the wall. This is **osmotic pressure**. It bursts cherries in the rain. For thin solutions it has the same law as a gas:

$$p\,V^* = RTz$$

Here z is the number of gram-molecules of sugar, and $$V^*$$ is the volume that they may use. The star has no special meaning. It only says "a part of the whole volume V".

Now replace the sugar by balls of fat. Classical thermodynamics says that the balls do not press at all. They are simply lumps that lie in the water. The kinetic theory sees it differently:

> According to this theory a dissolved molecule differs from a suspended body *only* by its size, and one does not see why a number of suspended bodies should not correspond to the same osmotic pressure as the same number of dissolved molecules.

So n balls count as z = n/N gram-molecules, and with ν = $$n/V^*$$

$$p = \frac{RT}{V^*}\,\frac nN = \frac{RT}N\,\nu$$

*This is the point where the paper leaves the ground of its time.* Everything after it is careful work. Here is the idea: a ball that you can see is simply a very large molecule.

**3.** Why had nobody noticed this pressure? Take T = 293 and today's N = $$6.02 \cdot 10^{23}$$.

- (a) Henni's drop holds about $$10^9$$ balls of fat in each cubic centimetre. How large is p? The unit is g/(cm s²), and one centimetre of water presses with 981 of them. How high is the column of water that p could hold?
- (b) A household solution of sugar has one gram-molecule (342 grams) in a litre. What does it press, in atmospheres of $$1.013 \cdot 10^6$$ units?
- (c) The balls have a diameter of 0.001 mm. How many would have to be in one cubic centimetre to hold one millimetre of water? How much space would they need?
- (d) So the claim cannot be tested directly. Is it worthless?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The energy RT/N comes first, because we shall need it again and again:

$$\frac{RT}N = \frac{8.31 \cdot 10^7 \cdot 293}{6.02 \cdot 10^{23}} = 4.04 \cdot 10^{-14}$$

So p = $$10^9 \cdot 4.04 \cdot 10^{-14} = 4.04 \cdot 10^{-5}$$. That holds $$4.04 \cdot 10^{-5}/981 = 4.1 \cdot 10^{-8}$$ cm of water. *That is about the width of one molecule.*

(b) A litre has 1,000 cm³, so $$z/V^*$$ is 0.001. p = $$0.001 \cdot 8.31 \cdot 10^7 \cdot 293 = 2.43 \cdot 10^7$$, and that is **24 atmospheres**. Sugar presses like water 240 metres deep, and the same law gives nothing for the balls. The only difference is the number. (342 grams in a litre is no longer thin. The true pressure is larger still, about 35 atmospheres. Problem 4 (d) says why.)

(c) One millimetre of water presses with 98.1. So ν = $$98.1/(4.04 \cdot 10^{-14}) = 2.4 \cdot 10^{15}$$. One ball has the volume $$\tfrac\pi6 \cdot (10^{-4})^3 = 5.2 \cdot 10^{-13}$$ cm³. All together they would need 1,270 cm³, and there is only one. **It is impossible.**

(d) It is not worthless. It cannot be seen where it stands, but something follows from it that can be seen. That is the most frequent fate of a good idea in a paper. *Ask for each claim: where could I see it? If not here, then further down?*

**Check.** Sugar has $$6 \cdot 10^{20}$$ molecules in a cubic centimetre, the milk $$10^9$$ balls. That is a factor $$6 \cdot 10^{11}$$, and $$2.43 \cdot 10^7/(4.04 \cdot 10^{-5}) = 6 \cdot 10^{11}$$ ✓.

**Answer:** (a) $$4.0 \cdot 10^{-5}$$, or $$4 \cdot 10^{-8}$$ cm of water. (b) 24 atmospheres. (c) $$2.4 \cdot 10^{15}$$, and they would not fit in. (d) No. It is a stone, and what stands on it can be tested.

</details>

§ 2 proves the pressure, and it uses two earlier papers of the author. We need only one thing from them. For a system that shares its heat with its surroundings there is a quantity F, the **free energy**. It says how much work can still be got out of the system. If a wall gives way and the volume $$V^*$$ grows a little, the pressure does work, and F falls by exactly that much:

$$p = -\frac{\partial F}{\partial V^*}$$

And F is calculated by counting, with lg for the natural logarithm:

$$F = -\frac{RT}N\,\lg B$$

B is a huge integral over all states that the system can be in. "All states" means: each place that each atom could be in, with each speed. A state counts for less, the more energy it needs. (Without this weight the integral over all speeds would be infinite.) The author says about it that "an exact calculation of F could hardly be thought of". And then comes the best trick of the section.

**4.** "We only need to know, however, how F depends on the size of the volume $$V^*$$."

- (a) One ball can be anywhere in $$V^*$$, and all places are equally good for it. The volume is halved. What becomes of the number of states of this ball?
- (b) There are n balls, and none cares about the others. What becomes of B?
- (c) So B = J · $$V^{*n}$$ with a J that knows nothing of $$V^*$$. Derive p. What becomes of the unknown J?
- (d) Which assumptions did you need in (a) and (b)? What would happen if the balls were so large that together they filled a tenth of the volume?
- (e) On page 552 the author names the small regions for the first ball, the second ball and so on: "$$dx'_1\,dy'_1\,dz'_2$$, $$dx'_2\,dy'_2\,dz'_2$$ … $$dx'_n\,dy'_n\,dz'_n$$". What is wrong? How do you know it for sure?
- (f) lg is an old sign, and today it often means the logarithm to base 10. How can you see from (c) that it must be the natural one?

{% include figure.html name="ei-press" caption="Seven balls have the whole box, or only its left half. Each ball loses half of its places. How many of the arrangements of all seven are left?" %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) **It is halved.** For each place on the left there was one on the right.

(b) Each ball has half as many places, whatever the others do. So the number of arrangements is multiplied by ½ n times: $$B \to B/2^n$$. In general B is proportional to $$V^{*n}$$. For the seven balls of the figure 1 of 128 arrangements is left.

(c) First the logarithm, then the derivative:

$$F = -\frac{RT}N\,\bigl(\lg J + n\,\lg V^*\bigr)$$

$$p = -\frac{\partial F}{\partial V^*} = \frac{RT}N\,\frac n{V^*} = \frac{RT}N\,\nu$$

J contains everything that we do not know: the water, the shape of the molecules, all their speeds. The logarithm turns it into a term of its own, and the derivative throws it away. *It is enormous, nobody can calculate it, and it does not matter.*

(d) All places are equally good: no force acts on the balls, and the liquid is the same everywhere. None cares about the others: they are far enough apart. And the size of the balls does not count. If they fill a tenth of the volume, a ball cannot be where another one is. It then has fewer places than $$V^*$$, the volume that it may really use is smaller, and the pressure is **larger** than the formula says. (The author has this in the text: "Let the total volume of the dissolved molecules or suspended bodies be small against $$V^*$$.")

(e) The first ball has the coordinates $$x_1$$, $$y_1$$ and $$z_1$$. So the third sign must be **$$dz'_1$$**. With $$dz'_2$$ the second ball would have two heights and the first one none. And two lines further on, when it is written in short, everything is as it should be. It is a misprint of one digit.

(f) The derivative of $$\ln V^*$$ is $$1/V^*$$. With base 10 it would be $$0.434/V^*$$, and p = 0.434 RTν/N. Then one mole of sugar would press less than half as much as the gas law of § 1 says. But § 2 was written to *derive* that law. The key line decides about the sign, as in lesson 20.2.

**Check.** From $$V^*$$ to $$V^*/2$$ the free energy rises by (RT/N) · n ln 2. It must be the work of pressing the balls together. The integral of p over the volume from $$V^*/2$$ to $$V^*$$ is (RT/N) · n · ln 2 ✓.

**Answer:** (a) Halved. (b) Divided by 2ⁿ. (c) p = RTν/N; J drops out. (d) No forces, the same everywhere, independent, small in total; with large balls p is larger. (e) $$dz'_1$$. (f) From the factor 1 in the gas law.

</details>

*Write in the notebook:* claimed, p = RTν/N for balls. Assumed: independent, no forces, few. Checked: the derivation, up to one stone that we took from the author, F = −(RT/N) ln B.

## Part 3: Two streams that cancel

How quickly do balls spread through a liquid? § 3 answers with the finest trick of the paper. *It calls in a force that is not there, uses it, and sends it away again.*

> Let suspended particles be distributed irregularly in a liquid. We want to examine their state of dynamic equilibrium under the assumption that a force K acts on the single particles, which depends on the place but not on the time.

You may think of the weight. The balls are a little heavier than the liquid and want to sink, and still they do not all lie at the bottom. The column of liquid has the cross-section 1 and reaches from x = 0 to x = l. The balls are at rest on the whole when a small shift would not lower the free energy, exactly as a ball in a bowl is at rest where a small shift does not lower its height.

The free energy has two parts, F = E − TS. E is the energy that the balls have because of the force K, as a lifted weight has energy. S is the **entropy**. (You met the word in lesson 16.2.) Here you need only one thing about it: −TS is the part of F that comes from counting places. In Problem 4 no force acted, so E did not depend on $$V^*$$, and the term with $$n\,\lg V^*$$ was all −TS. So $$S = \tfrac RN\,n\,\lg V^*$$, plus something that does not depend on $$V^*$$. And a δ in front of a letter means: its small change when the balls are shifted a little.

In the paper it reads

$$\delta F = \delta E - T\,\delta S = 0$$

$$\delta E = -\int_0^l K\nu\,\delta x\,dx$$

$$\begin{aligned} \delta S &= \int_0^l R\,\frac\nu N\,\frac{\partial\,\delta x}{\partial x}\,dx \\[4pt] &= -\frac RN\int_0^l \frac{\partial\nu}{\partial x}\,\delta x\,dx \end{aligned}$$

and "the condition of equilibrium that we looked for is therefore"

$$(1)\qquad -K\nu + \frac{RT}N\,\frac{\partial\nu}{\partial x} = 0$$

"or"

$$K\nu - \frac{\partial p}{\partial x} = 0$$

**5.** Four lines, and not one word of explanation. Rebuild them.

- (a) First go another way. Take a thin slice of the column from x to x + dx. Which force does K exert on all its balls? Which force does the pressure exert, from below and from above? When is the slice at rest?
- (b) Now the paper. δx is a small shift, and it may be different at each place. So δx is a *function* of x. How many balls does the slice contain, and what does K do when they are shifted? Explain the minus in δE.
- (c) Problem 4 says that n balls in the volume $$V^*$$ have the entropy (R/N) · n $$\ln V^*$$, plus something that does not matter here. By what factor does the shift stretch the slice? Derive the first form of δS.
- (d) What stands between the two forms of δS? What does the author keep silent about?
- (e) Then the integral signs disappear in (1). Why is that allowed?

{% include figure.html name="ei-streams" caption="The balls in a column. The weight pulls them down, the crowd at the bottom pushes them up. In the slice both are equal." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The slice has the volume dx, so it contains ν dx balls, and K pulls on them with Kν dx. The pressure pushes with p(x) from the side of small x and with p(x + dx) from the other side. Together that is −∂p/∂x · dx. At rest the sum is zero: **Kν = ∂p/∂x**. That is the second form of (1), in two lines.

(b) The ν dx balls are shifted by δx in the direction of K. The force does the work Kν dx · δx. This work is taken from the stock of energy, as when a weight sinks. So the energy *falls* by it: δE = −∫Kν δx dx.

(c) The lower end of the slice moves by δx(x) and the upper end by δx(x + dx). The slice was dx long, and now it is

$$\begin{aligned} & dx + \delta x(x + dx) - \delta x(x) \\[4pt] & \quad = dx\,\Bigl(1 + \frac{\partial\,\delta x}{\partial x}\Bigr) \end{aligned}$$

Its volume grows by the small part ∂δx/∂x, so the logarithm of the volume grows by just this. The slice has ν dx balls, and each brings R/N times this growth. The sum over all slices is the first form.

(d) **Integration by parts** (lesson 10.6). It gives

$$\int_0^l \nu\,\frac{\partial\,\delta x}{\partial x}\,dx = \bigl[\nu\,\delta x\bigr]_0^l - \int_0^l \frac{\partial\nu}{\partial x}\,\delta x\,dx$$

The author does not mention the bracket. It is zero only if **δx = 0 at both ends**, that is, if nothing is pushed through the bottom and the lid. That is reasonable. But it is a condition, and it belongs in the notebook.

(e) Put both into δF:

$$\delta F = \int_0^l \Bigl(-K\nu + \frac{RT}N\,\frac{\partial\nu}{\partial x}\Bigr)\,\delta x\,dx = 0$$

One such integral may be zero although the bracket is not. But it must be zero for **every** shift δx. Suppose the bracket were positive at one place. Then choose a δx that is positive just there and zero elsewhere. The integral would be positive. So the bracket is zero everywhere. *The word "every" does the work.* In the text it stands five lines earlier, in the words "for an arbitrary virtual displacement".

**Check.** p = RTν/N, so ∂p/∂x = (RT/N) ∂ν/∂x, and the two forms of (1) are the same. The way over the slice and the way over the free energy meet ✓.

**Answer:** (a) Kν dx and −∂p/∂x · dx; equal and opposite. (b) ν dx balls; the work comes out of the energy. (c) 1 + ∂δx/∂x. (d) Integration by parts; δx must be 0 at the ends. (e) Because it holds for every δx.

</details>

You have two proofs of the same line now. Why does the author take the longer one? Probably because of § 2: he has just calculated a free energy, and he wants to show that the balls obey it. For a reader the slice is enough. *You may leave the road of the author if you arrive at the same line.*

Now the trick. The balls are at rest on the whole, but no single ball is at rest:

> We can regard the state of dynamic equilibrium that we have just considered as the superposition of two processes running in opposite directions, namely 1. a motion of the suspended substance under the action of the force K that acts on each single suspended particle, 2. a process of diffusion, which is to be regarded as a consequence of the disordered motions of the particles as a result of the molecular motion of heat.

**6.** Take a square of 1 cm² across the column and count how many balls pass through it in one second.

- (a) The force K gives each ball the speed K/(6πkP). How many balls per second does that make?
- (b) The spreading brings −D · ∂ν/∂x balls per second. This is how D is *defined*. Explain the minus.
- (c) Both cancel. The author numbers this equation (2). Use (1) and (2) to find D.
- (d) K and ν have dropped out. Test this with a case that you can calculate to the end: K = −G is a constant weight, with x upwards. Find ν(x) from (1), and then both streams at any height.
- (e) Henni's balls float freely, there is no K. Put K = 0 into (1) and (2) from the start. What do you get? What does the result for K = 0 then rest on?
- (f) Change the sides and try to break it. For a falling parachute the speed is not proportional to the force. Suppose a ball had the speed cK². What would D be? What is wrong with that?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) In one second all balls pass that were nearer than K/(6πkP) before. That is a block with cross-section 1 and this length, with ν balls per cubic centimetre: **νK/(6πkP)**.

(b) Balls spread from where there are many to where there are few. If ν grows with x, the stream goes against x.

(c) The equation (2) and the equation (1), each solved for the change of ν:

$$\frac{\nu K}{6\pi kP} = D\,\frac{\partial\nu}{\partial x}, \qquad K\nu = \frac{RT}N\,\frac{\partial\nu}{\partial x}$$

Divide the first by the second. On the left Kν goes, on the right ∂ν/∂x:

$$D = \frac{RT}N\,\frac1{6\pi kP}$$

(d) (1) says ∂ν/∂x = −(GN/RT) · ν. So $$\nu = \nu_0\,e^{-GNx/(RT)}$$, the law of the air above a mountain (lesson 16.6). Downwards go νG/(6πkP) balls per second. Upwards go D · (GN/RT) · ν, and with the D of (c) that is νG/(6πkP) too. **They are equal at every height.** At the bottom both are large and at the top both are small.

(e) (1) says that ν is the same everywhere, and (2) says the same. Together they say 0 = 0. **Nothing comes out.** The force is a probe. We put it in to make the two streams visible, and then we find that D does not depend on it. For K = 0 the result rests on one more assumption: *the disordered motion does not notice the force.* The ball that sinks is pushed around by the water just like the ball that floats. For small forces this is very plausible. The paper does not say it. Write it down.

(f) Then νcK² = D · ∂ν/∂x = D · KνN/(RT), and D = cK · RT/N. The spreading would depend on the force that we have only imagined. Without a force the balls would not spread at all, and with another force they would spread differently. That contradicts the meaning of D. So the assumption is wrong: **for very small forces the speed must be proportional to the force**, if the balls are to spread at all. The proportional law of friction is not just a convenient choice here. The argument demands it.

**Check.** The unit of D: RT/N is g cm²/s², and kP is g/s, so D is in cm²/s, an area per second ✓. This is what one needs for σ² = 2Dt.

**Answer:** (a) νK/(6πkP). (b) From many to few. (c) D = RT/(6πkPN). (d) $$\nu_0\,e^{-GNx/(RT)}$$; both are νG/(6πkP). (e) 0 = 0; that the disorder does not notice the force. (f) D = cKRT/N, which depends on an imagined force.

</details>

Stop for a moment at D = RT/(6πkPN). On the one side stands how much a ball *staggers*, and on the other how hard it is to *pull* it. These seem to be two different things. But both have the same cause: the pushes of the molecules. Whoever is pulled bumps into them, and whoever is at rest is bumped by them. *What brakes you also makes you tremble.* In lesson 16.6, Problem 10, we took this formula on trust. Now you have it.

**7.** Let D say something about real things. On 30 April 1905, eleven days before this paper arrived at the journal, the author had finished his dissertation. It uses the same formula, for sugar in water at 9.5 degrees (T = 282.5): D is "0.384, if the day is taken as unit of time", and "the viscosity of water at 9.5° is 0.0135".

- (a) Find D in cm² per second. Which product of two unknown quantities does the formula give?
- (b) With today's N: how large is a molecule of sugar?
- (c) What is D for one of Henni's balls with P = $$0.5 \cdot 10^{-4}$$ cm at T = 293, where water has k = 0.0100?
- (d) From lesson 15.10 you know σ² = 2Dt. How long does it take until σ is 1 cm, for the sugar and for the fat? And how long for 0.001 mm?
- (e) The friction law was derived for a ball in a liquid without any grain. A molecule of sugar is hardly larger than the molecules of water that it bumps into. What do you do with this?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A day has 86,400 seconds: D = $$4.44 \cdot 10^{-6}$$ cm²/s. The formula has N and P only as a product:

$$\begin{aligned} NP &= \frac{RT}{6\pi kD} \\[4pt] &= \frac{8.31 \cdot 10^7 \cdot 282.5}{6\pi \cdot 0.0135 \cdot 4.44 \cdot 10^{-6}} \\[4pt] &= 2.08 \cdot 10^{16} \end{aligned}$$

This is just the number that stands in the dissertation. *One equation, two unknowns.* The dissertation finds a second equation: dissolved sugar makes water thicker. The paper of May takes a ball whose P one can see, and then one equation is enough.

(b) P = $$2.08 \cdot 10^{16}/(6.02 \cdot 10^{23}) = 3.4 \cdot 10^{-8}$$ cm. **A third of a millionth of a millimetre.** That is the right size.

(c) With RT/N from Problem 3:

$$D = \frac{4.04 \cdot 10^{-14}}{6\pi \cdot 0.01 \cdot 0.5 \cdot 10^{-4}} = 4.3 \cdot 10^{-9}$$

A thousand times smaller than for sugar, mainly because the ball is 1,500 times as large.

(d) t = σ²/(2D).

| | σ = 1 cm | σ = 0.001 mm |
| --- | --- | --- |
| sugar | 31 hours | 0.001 s |
| fat | 3.7 years | 1.2 s |

(For the sugar cold water of 9.5 degrees.) This is why one stirs the coffee. And it is why the trembling can be seen at all: *over the width of a ball it is quick, and over the width of a glass it is hopelessly slow.*

(e) Write it into the last column: **open**. It is a stone from outside that is used beyond the place for which it was made. For the balls of fat it is safe, because a ball that is 1,500 times as large as a molecule sees the water as smooth. For sugar it is a bold guess, and that the size comes out right is a sign in its favour, not a proof. In the text the author himself doubts his numbers for sugar, but for another reason: the solution was too strong.

**Check.** The ratio of the two D: $$4.44 \cdot 10^{-6}/(4.3 \cdot 10^{-9}) = 1{,}030$$. From the formula: sizes 1,450, viscosities 0.0100 to 0.0135, temperatures 282.5 to 293. 1,450 · 0.741 · 0.964 = 1,036 ✓.

**Answer:** (a) $$4.44 \cdot 10^{-6}$$ cm²/s; NP = $$2.08 \cdot 10^{16}$$. (b) $$3.4 \cdot 10^{-8}$$ cm. (c) $$4.3 \cdot 10^{-9}$$ cm²/s. (d) Sugar 31 hours and 0.001 s, fat 3.7 years and 1.2 s. (e) Mark it as open.

</details>

## Part 4: The crowd and the coins

Up to here the balls were a crowd, and D said how the crowd spreads. § 4 looks at one ball. What does D say about *its* way?

> It must obviously be assumed that each single particle performs a motion which is independent of the motion of all other particles; the motions of one and the same particle in different time intervals will also have to be regarded as processes that are independent of each other, as long as we do not think of these time intervals as chosen too small.
>
> We introduce a time interval τ into the consideration, which is to be very small against the observable time intervals, but nevertheless so large that the motions which a particle performs in two successive time intervals τ are to be regarded as events independent of each other.

In the time τ each ball is shifted by some Δ, one to the left, one to the right, one far, one little. φ(Δ) says how frequent each Δ is. So the integral of φ over all Δ is 1. And left is as frequent as right: φ(Δ) = φ(−Δ). The paper asks for one more thing: φ is different from 0 only for very small Δ. Now let f(x, t) be the number of balls per centimetre at the place x at the time t. Then the text says:

> From the definition of the function φ(Δ) the number of particles results easily that are between two planes perpendicular to the X-axis with the abscissas x and x + dx at the time t + τ. One obtains:

$$\begin{aligned} & f(x, t+\tau)\,dx \\[4pt] & \quad = dx \cdot \int_{-\infty}^{+\infty} f(x + \Delta)\,\varphi(\Delta)\,d\Delta \end{aligned}$$

**8.** "Easily". Do it with coins. Eight balls lie at the place 0. Every second each ball throws a coin and goes one step to the right or one to the left. We always take the average.

- (a) Where are the balls after one, two and three seconds? How do you find each new heap from the old one? Compare with the formula. What are τ and φ here?
- (b) In the formula f has two numbers on the left and one on the right. What is missing?
- (c) Now a bent coin: right with ¾, left with ¼. Eight balls at 0. Where are they after one second? Calculate the same with the printed formula. What is wrong in it, and which line of the paper prevents any harm?
- (d) Where was it used that a ball does not remember its last step? Take balls that do: the first coin decides, and after that each ball always goes on in the same direction. Where are they after two seconds?
- (e) τ must be "very small" and still "so large". Say in your own words what the lower and the upper limit are good for.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) After one second 4 at −1 and 4 at 1. After two seconds 2, 4, 2 at −2, 0, 2. After three seconds 1, 3, 3, 1 at −3, −1, 1, 3. Each place collects what comes to it, half of the left neighbour and half of the right one:

$$f(x, t+1) = \tfrac12\,f(x-1, t) + \tfrac12\,f(x+1, t)$$

This is the formula of the paper with τ = 1 second and a φ that knows only two values, −1 and 1, each with the share ½. The integral becomes a sum of two terms.

{% include figure.html name="ei-heap" caption="Eight balls and three throws of the coin, on average. Each heap gives half of itself to the left and half to the right." %}

(b) **The time.** On the right it must say f(x + Δ, t). Three lines further on the author writes it correctly.

(c) Two are at −1 and six at 1. The printed formula says for the place 1: Δ = 1 with the share ¾ looks at x + Δ = 2, where nobody was. Δ = −1 with the share ¼ looks at 0, where eight were. That makes ¼ · 8 = 2. It should be 6. **The sign is wrong.** Who is at x now and has made the step Δ was at x − Δ before. So it must be **f(x − Δ, t)**. The harm is prevented by **φ(Δ) = φ(−Δ)**: if left is as frequent as right, one may put −Δ for Δ, and the two integrals are the same. *The gap is closed, but not by the reason in the text.*

(d) The share ½ was applied to *all* balls at x − 1, no matter how they got there. That is independence. Balls that remember are at −2 and 2 after two seconds, four at each place, and nobody is at 0. After t seconds they are t away, not about √t. **The whole root in the result comes from forgetting.**

(e) The *lower* limit: a ball that has just been pushed to the right goes on to the right for a moment. τ must be longer than this memory. The *upper* limit: in the time τ the crowd must change only a little, or else we could not put derivatives in the place of differences, as the next step does. Is there room between the two? The paper only assumes it. In Problem 13 you will calculate it.

**Check.** 1 + 3 + 3 + 1 = 8 ✓, and in (c) 2 + 6 = 8 ✓.

**Answer:** (a) 4, 4; then 2, 4, 2; then 1, 3, 3, 1; τ = 1, φ = ½ at ±1. (b) The t. (c) 2 at −1 and 6 at 1; it must be x − Δ; φ is even. (d) In taking the same share for all; 4 at −2 and 4 at 2. (e) Longer than the memory, shorter than any change of the crowd.

</details>

Now the step from coins to a law. "Now, as τ is very small, we can put"

$$f(x, t+\tau) = f(x, t) + \tau\,\frac{\partial f}{\partial t}$$

"Furthermore we develop f(x + Δ, t) in powers of Δ." The author puts both into the equation, removes what vanishes, and arrives at

$$(1)\qquad \frac{\partial f}{\partial t} = D\,\frac{\partial^2 f}{\partial x^2}$$

"This is the well-known differential equation of diffusion, and one recognises that D is the coefficient of diffusion." (There is already an equation (1) in § 3. Both are quoted later. In your notes call them 1 and 1′.)

**9.** Fill it in.

- (a) Write down the right side up to the second derivative. Which integrals appear? What becomes of each, and why?
- (b) How must D be defined so that the law comes out? What is D for a coin that moves each ball by δ in every time τ?
- (c) "One recognises that D is the coefficient of diffusion." But D has been defined twice: in Problem 6 by a stream, and here by a mean square. Same letter, two definitions. Close this gap.
- (d) The next term that has been left out contains Δ⁴ and the fourth derivative. How large is it for the coins, compared with the term that was kept? Take the middle of a bell with the mean square σ² = t · δ²/τ. There $$f_{xx} = -f/\sigma^2$$ and $$f_{xxxx} = 3f/\sigma^4$$. After how many throws is it smaller than 1 per cent?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With f and its derivatives taken at (x, t), they do not depend on Δ and go in front of the integrals:

$$\begin{aligned} f + \tau f_t = {} & f \int\varphi\,d\Delta + f_x \int \Delta\,\varphi\,d\Delta \\[4pt] & {} + f_{xx} \int \frac{\Delta^2}2\,\varphi\,d\Delta + \dots \end{aligned}$$

The first integral is 1, for each ball must land somewhere. So f stands on both sides and goes. The second is **0**, because to each Δ there is an equally frequent −Δ. The third stays. What comes after it is dropped. That is allowed because only very small Δ occur, and then Δ⁴ is much smaller still than Δ². (Part (d) says how much.) *What survives is the first thing that symmetry cannot kill.*

(b) Divide by τ. Then

$$D = \frac1\tau \int \frac{\Delta^2}2\,\varphi(\Delta)\,d\Delta$$

**Half the mean square of a step, divided by the time of a step.** For the coin the mean square is δ², so D = δ²/(2τ).

(c) The stream of Problem 6 is q = −D ∂ν/∂x. Whatever goes into a slice and does not come out again stays there. That is the balance of lesson 16.6: ∂ν/∂t = −∂q/∂x. Together

$$\frac{\partial\nu}{\partial t} = D\,\frac{\partial^2\nu}{\partial x^2}$$

It is the same equation, with the D of the stream. Both describe the same crowd. If the two D were different, the crowd would spread with two speeds at once. So **they are equal**. *"One recognises" stands for a law of conservation.*

(d) The term with Δ⁴ is $$\tfrac{\delta^4}{24} f_{xxxx}$$, and the kept one is $$\tfrac{\delta^2}2 f_{xx}$$. In the middle the ratio of their sizes is

$$\frac{\delta^4/24 \cdot 3/\sigma^4}{\delta^2/2 \cdot 1/\sigma^2} = \frac{\delta^2}{4\sigma^2} = \frac\tau{4t}$$

After n = t/τ throws it is 1/(4n). It is smaller than 1 per cent **after 25 throws**. (On the left side a term of the same kind was dropped.) This is what "τ very small against the observable times" means with numbers. The condition is easy to fulfil.

**Check.** After 100 throws the chance of being at 0 again is 0.07959. The bell says 1/√(50π) = 0.07979. They differ by a quarter of a per cent, and 1/(4 · 100) is as much ✓. (That it is *exactly* the same is luck. In the bell the small errors of all hundred steps have come together, those of the left side too. What the check shows is the size.)

**Answer:** (a) 1, 0, and half the mean square. (b) Half the mean square of a step over τ; δ²/(2τ). (c) Through ∂ν/∂t = −∂q/∂x. (d) 1/(4n); after 25 throws.

</details>

Then all balls start at the same point, and the text says: "The problem … is now mathematically completely determined; its solution is"

$$f(x, t) = \frac n{\sqrt{4\pi D}}\,\frac{e^{-\frac{x^2}{4Dt}}}{\sqrt t}$$

> The frequency distribution of the changes of place that have taken place in an arbitrary time t is therefore the same as that of accidental errors, which was to be suspected. What matters, however, is how the constant in the exponent is connected with the coefficient of diffusion.

You know this bell. Lesson 15.10 has put it into the equation, and it fits. What we need is one number from it, "the root of the arithmetic mean of the squares of the displacements": $$\lambda_x = \sqrt{2Dt}$$.

**10.** Find $$\lambda_x$$ in three ways.

- (a) *From the bell.* Compare the exponent with that of the normal distribution. Check that the total is n.
- (b) *Without the bell.* Multiply the equation of diffusion by x² and integrate over all x. What does the left side say, and what does the right side become?
- (c) *Without the equation.* The way of a ball in the time t consists of t/τ steps. Use the definition of D from Problem 9 and one rule about independent numbers.
- (d) "Which was to be suspected." What had the author suspected, and which theorem says it?
- (e) "One can easily show that the root of the mean of the squares of the *total displacements* of the particles has the value $$\lambda_x\sqrt3$$." Show it. What does Henni see in the microscope, which shows only what lies flat in front of the lens?
- (f) Which of the three ways would you explain to Mirko? What does it not give?

{% include figure.html name="ei-routes" caption="Three ways from the staggering ball to the root. The way on the right is the shortest." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The normal distribution has the exponent −x²/(2σ²). So 2σ² = 4Dt, and **σ² = 2Dt**. The factor in front of it must be 1/√(2πσ²) = 1/√(4πDt) for the total to be 1. It is there, times n ✓.

(b) On the left stands the growth of the mean square, times n. On the right integrate by parts twice. The bell is zero far out, so nothing is left at the ends:

$$\begin{aligned} \frac d{dt}\int x^2 f\,dx &= D \int x^2 f_{xx}\,dx \\[4pt] &= -2D \int x f_x\,dx \\[4pt] &= 2D \int f\,dx = 2Dn \end{aligned}$$

**The mean square grows by 2D in each second**, and it starts at 0. So it is 2Dt. The shape was never used.

(c) For independent numbers with the mean 0 the mean squares add (lesson 14.5). One step has the mean square 2Dτ, by the definition of D. There are t/τ steps. t/τ · 2Dτ = **2Dt**. That is all.

(d) That the shape is the bell, because many small independent accidents add up. It is the **central limit theorem** (lesson 14.10). Therefore it does not matter what φ looks like. The author says so between the lines: the bell is no surprise, but the *constant* is new.

(e) Pythagoras: the square of the total shift is x² + y² + z². The three directions are equal, so the mean is $$3\lambda_x^2$$, and the root is $$\lambda_x\sqrt3$$. Henni sees x and y. The mean square is $$2\lambda_x^2$$, and the root **is $$\lambda_x\sqrt2$$ there**.

(f) The third one. It needs coins and Pythagoras, or coins and the rule for variances. It does not give the shape of the crowd, so it cannot say how frequent a very long way is. And it does not connect D with the stream of § 3. *That* was the reason why the author needed the differential equation.

**Check.** The coins of Problem 8: after three throws 1, 3, 3, 1 at −3, −1, 1, 3. The mean square is (9 + 3 + 3 + 9)/8 = 3. And 2Dt with D = ½ and t = 3 is 3 ✓.

**Answer:** (a) 2σ² = 4Dt. (b) The mean square grows by 2D per second. (c) t/τ times 2Dτ. (d) The bell, by the central limit theorem. (e) $$3\lambda_x^2$$; in the microscope $$\lambda_x\sqrt2$$. (f) The third; it does not give the shape.

</details>

*Write in the notebook:* claimed, $$\lambda_x = \sqrt{2Dt}$$. Assumed: independent steps, left as frequent as right. Checked: three ways. Open: how small τ may be.

## Part 5: One second, eight tenths of a micron

§ 5 puts D from § 3 into $$\lambda_x = \sqrt{2Dt}$$ from § 4. That is the formula of Problem 2. Then come the only numbers of the whole paper:

> We want to calculate how large $$\lambda_x$$ is for one second, if N is put equal to $$6 \cdot 10^{23}$$ according to the results of the kinetic theory of gases; let water of 17° C be chosen as the liquid (k = $$1.35 \cdot 10^{-2}$$), and let the diameter of the particles be 0.001 mm. One obtains $$\lambda_x = 8 \cdot 10^{-5}$$ cm = 0.8 micron. The mean displacement in 1 minute would therefore be about 6 micron.

(A **micron** is a thousandth of a millimetre, $$10^{-4}$$ cm. Today it is written µm.)

**11.** Never copy a number.

- (a) Calculate $$\lambda_x$$ for one second. 17° C is T = 290.
- (b) What comes out if one overlooks the word "diameter"? How would you have noticed that?
- (c) How does the author get from 0.8 to 6?
- (d) Somebody wants to see the displacement twice as large. What can they change, and by how much?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The radius is P = $$0.5 \cdot 10^{-4}$$ cm.

$$\begin{aligned} \frac{RT}N &= \frac{8.31 \cdot 10^7 \cdot 290}{6 \cdot 10^{23}} \\[4pt] &= 4.02 \cdot 10^{-14} \\[4pt] 3\pi kP &= 3\pi \cdot 0.0135 \cdot 0.5 \cdot 10^{-4} \\[4pt] &= 6.36 \cdot 10^{-6} \\[4pt] \lambda_x^2 &= 6.31 \cdot 10^{-9} \end{aligned}$$

So $$\lambda_x = 7.9 \cdot 10^{-5}$$ cm = **0.79 µm**. The paper rounds to 0.8 ✓.

(b) With P = $$10^{-4}$$ one gets 0.79/√2 = 0.56 µm. The paper has 0.8, and the ratio is exactly √2. *If your result differs from the printed one by a simple factor like √2, 2 or π, do not look for a mistake in the arithmetic. Look for a word.*

(c) 0.8 · √60 = 6.2, "about 6". Not 0.8 · 60 = 48. In a minute the ball gets eight times as far as in a second, not sixty times.

(d) Wait **four times** as long, or take balls with **a quarter** of the radius, or a liquid that is four times as thin. Twice the temperature would not do it, and it would boil the water.

**Check.** λ² for one minute: $$60 \cdot 6.31 \cdot 10^{-9} = 3.8 \cdot 10^{-7}$$, root $$6.2 \cdot 10^{-4}$$ cm = 6.2 µm ✓.

**Answer:** (a) 0.79 µm. (b) 0.56 µm; the factor √2. (c) 0.8 · √60 = 6.2. (d) Four times the time, or a quarter of the radius or of the viscosity.

</details>

The result can be reproduced. But a reproduction also asks whether the numbers that go in are right. R and N you know. The viscosity k of water is in every collection of tables:

| °C | 5 | 9.5 | 17 | 20 |
| --- | --- | --- | --- | --- |
| k | 0.0152 | 0.0132 | 0.0108 | 0.0100 |

**12.** Look up what was put in.

- (a) To which temperature does k = 0.0135 belong?
- (b) Where may this number come from? You have met it on this page.
- (c) What should $$\lambda_x$$ be for water of 17 degrees?
- (d) Does it matter? For the paper? And for somebody who uses the formula to find N?
- (e) The formula has √T. By how much does $$\lambda_x$$ grow through this root when the water is warmed from 9.5 to 17 degrees? By how much does it grow altogether?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Between 5 and 9.5 degrees, close to the second: **about 9 degrees**.

(b) **From the dissertation.** There it says "the viscosity of water at 9.5° is 0.0135", in the calculation for the sugar (Problem 7). It was finished eleven days before the paper arrived at the journal. It looks as if the author had taken the number over and written another temperature beside it. This is our guess. The paper does not say where the number comes from. But the table above shows that it does not belong to 17 degrees, and Perrin, too, will take 0.011 for 17 degrees.

(c) $$\lambda_x$$ goes with 1/√k. So 0.795 · √(0.0135/0.0108) = 0.795 · 1.118 = **0.89 µm**.

(d) For the paper it does not matter. It wants to show that the motion can be seen, and 0.8 or 0.9 is the same for that. But N = t RT/(3πkP λ²) contains k without a root. Whoever puts in 0.0135 for 0.0108 gets **an N that is 20 per cent too small**. *The same slip can be harmless in one sentence and fatal in the next one.*

(e) Through the root of T: √(290/282.5) = 1.013, so 1.3 per cent. Altogether, with the k of the table, also √(0.0132/0.0108) = 1.106, together 1.12: **12 per cent**. Nine tenths of the effect come from the thinner water. *A formula does not show everything that depends on T. It hides in the k.*

**Check.** 0.89 µm in one second gives √60 · 0.89 = 6.9 µm in a minute. "About 6" would then have been "about 7".

**Answer:** (a) About 9°. (b) Probably from the dissertation. (c) 0.89 µm. (d) Not for the paper; N would be 20 per cent too small. (e) 1.3 per cent and 12 per cent.

</details>

Now a question that had led everybody astray for years. *How fast is such a ball?*

{% include viz.html type="function-plot" family="wander" caption="One and the same way, for two minutes. You choose how often somebody looks." %}

*Try it:* look every 30 seconds first. Then look more often, step by step. The way never becomes smoother. It becomes longer and longer, and so the ball seems to become faster and faster. Compare the last two numbers below the picture: the speed runs away, and the mean square divided by the time only sways a little around one value. Then take a smaller ball. At last ask yourself which of the two numbers you would write into a table.

**13.** Many had measured the speed of the balls: way divided by time. Perrin gives a list, "Wiener, Ramsay, Exner, Zsigmondy and myself". They had found some micron per second. Take the ball of the paper, with $$\lambda_x$$ = 0.8 µm in one second.

- (a) What do people find for the speed $$\lambda_x/t$$ if they look every minute, every second, and in a film with 25 pictures a second?
- (b) What would somebody find who looks a hundred times more often still?
- (c) The kinetic theory knows the true speed. Each molecule has on average the energy ½mu² = ½RT/N in each direction, and a ball is only a large molecule. The ball weighs $$5.2 \cdot 10^{-13}$$ grams. Find u. How much faster is that than in the film?
- (d) The water brakes the ball with the force 6πkP · u. In what time does it lose its speed? Compare with the "very small" and "so large" for τ in § 4.
- (e) What should be measured then, and why?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\lambda_x/t$$ = 0.8/√t. For a minute 6.2/60 = **0.10 µm/s**, for a second **0.8**, for the film 0.16 µm in 0.04 s, **4 µm/s**.

(b) Ten times as much, **40 µm/s**. Perrin writes that this speed "varies absurdly in magnitude and direction without in the least tending toward a limit when the time of observation is decreased". And he adds that one cannot help recalling "those continuous functions which do not allow of derivation". He means curves without a jump that have a corner at *every* place, so that nowhere there is a derivative in the sense of Stage 9. They were invented as monsters. In a drop of milk every ball seems to draw one. (It only seems so. Part (d) shows where the wildness ends.)

(c) u = √(RT/(Nm)) = $$\sqrt{4.02 \cdot 10^{-14}/(5.2 \cdot 10^{-13})}$$ = **0.28 cm/s**, or 2,800 µm/s. That is 700 times as fast as in the film. Energy goes with the square. So in the film the ball would have half a million times too little energy. (Perrin gives 100,000 for the measurements of his time.) It looked as if the kinetic theory was completely wrong. *A correct theory seemed to be refuted by careful measurements of the wrong quantity.*

(d) The speed fades like $$e^{-t/\tau_0}$$ with

$$\tau_0 = \frac m{6\pi kP} = \frac{5.2 \cdot 10^{-13}}{1.27 \cdot 10^{-5}} = 4 \cdot 10^{-8} \text{ s}$$

**After a tenth of a millionth of a second the ball has forgotten where it was going.** So there is a great deal of room for τ. Take a hundred-thousandth of a second. That is 240 memories long, and one second has 100,000 of them. The assumption of § 4 is safe. This closes the point that we had left open. (And it answers (b): the measured speed grows until somebody looks about ten million times a second. Then a look is as short as the memory, and one finds the 0.28 cm/s of (c). In 1905 nobody could look so often.)

(e) **The mean square of the displacement, divided by the time.** It is 2D, and for every t that is longer than the memory it is the same. This is the real discovery of the paper: not only a number, but *which quantity has one*.

**Check.** During the memory the ball flies $$u\,\tau_0 = 1.1 \cdot 10^{-8}$$ cm, about a tenth of a millionth of a millimetre. Such steps, 25 million of them in a second, add up to $$1.1 \cdot 10^{-8} \cdot \sqrt{2.5 \cdot 10^7} = 5.6 \cdot 10^{-5}$$ cm. That is the right size: 0.8 µm divided by √2 ✓.

**Answer:** (a) 0.10, 0.8 and 4 µm/s. (b) 40 µm/s, and no end. (c) 0.28 cm/s, 700 times as fast. (d) $$4 \cdot 10^{-8}$$ s, so there is room for τ. (e) The mean square over the time.

</details>

At the end the author turns the formula round

$$N = \frac t{\lambda_x^2} \cdot \frac{RT}{3\pi kP}$$

and closes with a sentence that is not often found in a paper on physics: "May a researcher soon succeed in deciding the question raised here, which is important for the theory of heat!"

## Part 6: The researcher

It took three years. Jean Perrin in Paris had learned to make balls of a yellow resin, gamboge, that were all of the same size. In 1908 he and his students began to follow them under the microscope. One of them called every 30 seconds, and the other marked where the ball was. You will now go through their tables with a pencil, as in lesson 20.4. *A confirmed theory is no reason to believe a table.*

The first table shows 500 displacements in 30 seconds. The balls had the radius 0.367 µm. All displacements are moved so that they start at the same point. "The extremities of the vectors obtained in this way should distribute themselves about that origin as the shots fired at a target distribute themselves about the bull's-eye."

Perrin calls the mean square of these *plane* distances e². He found e = 7.84 µm. The rings have the width e/4.

| Ring | P | Calculated | Found |
| --- | --- | --- | --- |
| 1 | 0.063 | 32 | 34 |
| 2 | 0.167 | 83 | 78 |
| 3 | 0.214 | 107 | 106 |
| 4 | 0.210 | 105 | 103 |
| 5 | 0.150 | 75 | 75 |
| 6 | 0.100 | 50 | 49 |
| 7 | 0.054 | 27 | 30 |
| 8 | 0.028 | 14 | 17 |
| 9 | 0.014 | 7 | 9 |

{% include figure.html name="ei-target" caption="Five hundred ends of ways, all moved to one starting point. The rings have the width e/4. (Not Perrin's dots: these are drawn by chance, with the law of Problem 14.)" %}

**14.** Where do the numbers for the rings come from?

- (a) x and y each follow the bell with the mean square $$\lambda_x^2$$. Show: the share of displacements that are longer than r is $$e^{-r^2/e^2}$$. (In the exponent of the second e stands Perrin's e.) How is e² connected with $$\lambda_x^2$$?
- (b) Calculate the shares of the rings 1, 4 and 9, and the share outside of all rings. Compare with the column P.
- (c) Add up the column P. How can one see without any calculation that something is not right there?
- (d) Does the *found* column agree with the true law? How large may the differences be?
- (e) The mean *distance* d follows from the law too: d = e · √π/2. (You find it with the integral of $$e^{-r^2/e^2}$$ from lesson 13.13.) Perrin writes that d is "very nearly equal to" 8/9 of e, and, about another series with 360 displacements: "I found d/e equal to .886 instead of .894 required by the theory." What do you say?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The two bells are multiplied, because x and y are independent. The exponents add to −(x² + y²)/(2λ²) = −r²/(2λ²). A thin ring at r has the area 2πr dr. So the share beyond r is

$$\int_r^\infty \frac s{\lambda_x^2}\,e^{-s^2/(2\lambda_x^2)}\,ds = e^{-r^2/(2\lambda_x^2)}$$

And e², the mean of x² + y², is **2λ²**. This gives $$e^{-r^2/e^2}$$.

(b) The ring j reaches from (j − 1)e/4 to je/4. Its share is $$e^{-(j-1)^2/16} - e^{-j^2/16}$$.

| Ring | Law | Perrin's P |
| --- | --- | --- |
| 1 | 0.061 | 0.063 |
| 4 | 0.202 | 0.210 |
| 9 | 0.012 | 0.014 |
| outside | 0.006 | 0 |

(c) The column adds up to exactly **1.000**. But the bell never ends. Some displacements must lie outside the ninth ring, on average 3 of 500, and in Perrin's own picture at least one dot does lie out there. So a column of nine rings that adds up to 1 cannot be the law. How it was made we do not know. Rounding alone cannot explain it: the fourth ring has 105 instead of 101, and the fifth 75 instead of 79. (Add up the column *found* as well. It gives 501, for 500 displacements of which at least one lies outside. So there is a small slip in the counting too.)

(d) The law gives, for 500 displacements:

| Ring | Law | Found |
| --- | --- | --- |
| 1 | 30 | 34 |
| 2 | 80 | 78 |
| 3 | 105 | 106 |
| 4 | 101 | 103 |
| 5 | 79 | 75 |
| 6 | 52 | 49 |
| 7 | 29 | 30 |
| 8 | 14 | 17 |
| 9 | 6 | 9 |

A count scatters by about its own root: 30 by 5 or 6, 100 by 10. All differences but the last are smaller than that, and 9 instead of 6 is nothing special either. **The balls obey the law, as well as 500 balls can.** The column "calculated" has no such excuse. A count may scatter by its root. A calculated number should hit the law exactly, and this column misses it by up to 4.

(e) √π/2 = 0.8862. **The theory demands .886**, and .894 would be the measured number. The two seem to be exchanged. (8/9 = 0.889 is only an approximation, and not a very good one.) For 360 displacements d/e scatters by about 0.007, so .894 is a good measurement. (The program at the end of the page finds the scatter 0.3/√n for d²/e², as a share. For d/e it is half of that, 0.8 per cent of 0.886.)

**Check.** The mean of r² with this law: the integral of the share beyond r, times 2r, is $$\int_0^\infty 2r\,e^{-r^2/e^2}\,dr = e^2$$ ✓.

**Answer:** (a) e² = 2λ². (b) 0.061, 0.202, 0.012, and 0.006 outside. (c) It is exactly 1, although some must be outside. (d) Yes, within the root of each count. (e) The theory gives .886; the two numbers seem to be exchanged.

</details>

Now the moment for which all of this was done.

**15.** The 500 displacements were seen in water of about 20 degrees (T = 293, k = 0.0100), in t = 30 s, with P = $$0.367 \cdot 10^{-4}$$ cm.

- (a) Find $$\lambda_x^2$$ from e = 7.84 µm, and then N.
- (b) How many molecules are in a glass of water of 180 grams? What does one weigh? How wide is it, if each has a small cube for itself?
- (c) Perrin's P may be wrong by 3 per cent, k by 3 per cent and e by 2 per cent. By how much may N be wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\lambda_x^2 = 7.84^2/2 = 30.7$$ µm², and that is $$3.07 \cdot 10^{-7}$$ cm². Then

$$\begin{aligned} RT &= 8.31 \cdot 10^7 \cdot 293 = 2.435 \cdot 10^{10} \\[4pt] 3\pi kP &= 3\pi \cdot 0.01 \cdot 0.367 \cdot 10^{-4} \\[4pt] &= 3.459 \cdot 10^{-6} \\[4pt] N &= \frac{30}{3.07 \cdot 10^{-7}} \cdot \frac{2.435 \cdot 10^{10}}{3.459 \cdot 10^{-6}} \\[4pt] &= 6.9 \cdot 10^{23} \end{aligned}$$

Perrin has $$6.88 \cdot 10^{23}$$ for this series. **You have counted the atoms**, with a ruler, a clock and a thermometer.

(b) 180 grams are 10 gram-molecules, so $$6.9 \cdot 10^{24}$$ molecules. One weighs $$18/(6.9 \cdot 10^{23}) = 2.6 \cdot 10^{-23}$$ grams. One gram of water takes up 1 cm³, so each has $$2.6 \cdot 10^{-23}$$ cm³, a cube with an edge of **$$3 \cdot 10^{-8}$$ cm**.

(c) P and k stand in the formula as they are, e² has the power 2. The errors know nothing of each other, so their squares add (lesson 14.5): √(3² + 3² + 4²) = √34, about **6 per cent**. Compared with today's 6.02 the result is 14 per cent too large. That is more than twice the usual error. So probably one of the errors was larger than we have assumed here. We come back to this in Problem 18.

**Check.** The size of the sugar molecule in Problem 7 was $$3.4 \cdot 10^{-8}$$ cm for the radius. Sugar is heavier than water by a factor 19 (342 to 18), so it should be about 2.7 times as wide. $$3 \cdot 10^{-8} \cdot 2.7 = 8 \cdot 10^{-8}$$ cm wide, and the radius gives 7. Two ways, one size ✓.

**Answer:** (a) $$6.9 \cdot 10^{23}$$. (b) $$6.9 \cdot 10^{24}$$; $$2.6 \cdot 10^{-23}$$ g; $$3 \cdot 10^{-8}$$ cm. (c) About 6 per cent.

</details>

The next table is older, from 1909. Perrin's student Chaudesaigues followed 50 balls with the radius 0.212 µm for two minutes each. In the first series the water had the viscosity 0.011, in the second 0.012. ξ² is what we call $$\lambda_x^2$$, here in µm², and N is given in units of $$10^{22}$$. In the copy that we have read, one digit has not been printed. It is marked with a □.

| t in s | d in µm | ξ² | N |
| --- | --- | --- | --- |
| 30 | 8.9 | 50.2 | 66 |
| 60 | 13.4 | 113.5 | 59 |
| 90 | 14.2 | 1□8 | 78 |
| 120 | 15.2 | 144 | 89 |

*First series, mean of N: 73.*

| t in s | d in µm | ξ² | N |
| --- | --- | --- | --- |
| 30 | 8.4 | 45 | 68 |
| 60 | 11.6 | 86.5 | 70.5 |
| 90 | 14.8 | 140 | 71 |
| 120 | 17.5 | 195 | 62 |

*Second series, mean of N: 68.*

d is the mean plane distance. About ξ² the text says that one must "measure these segments one by one, … calculate their squares, and … take the half of the mean of these squares".

**16.** The numbers of one page must fit together.

- (a) By Problem 14 the *law* connects d and ξ². Show that ξ² = 2d²/π. Calculate it for all eight lines and compare.
- (b) Which digit is missing?
- (c) Suppose ξ² was really measured as the text says. With 50 to 200 displacements, ξ² and 2d²/π differ by about 2 to 4 per cent, by chance. What do you conclude? Is it bad?
- (d) N = t RT/(3πkP ξ²). So N · ξ²/t must be the same number in all lines of a series. And between the two series? Test it. One N stands out. Where does it probably come from?
- (e) Does the slip matter?
- (f) And the main thing: does ξ² grow like t?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) d = e√π/2 and e² = 2ξ². So d² = πe²/4 = πξ²/2, and **ξ² = 2d²/π**.

| t | First | 2d²/π | Second | 2d²/π |
| --- | --- | --- | --- | --- |
| 30 | 50.2 | 50.4 | 45 | 44.9 |
| 60 | 113.5 | 114.3 | 86.5 | 85.7 |
| 90 | 1□8 | 128.4 | 140 | 139.4 |
| 120 | 144 | 147.1 | 195 | 195.0 |

(b) **A 2.** It is 128. (Careful: who fills in the digit with the law may not use this line as a witness *for* the law in (c). But there is a second way. In the first line N · ξ²/t is 66 · 50.2/30 = 110. If it is the same here, ξ² is 110 · 90/78 = 127. So it is the 2 without the law too, and the line may stay among the witnesses.)

(c) Seven of eight pairs agree to within 1 per cent. Chance would leave 2 to 4 per cent between them. *Numbers can also fit too well.* So ξ² was probably calculated from d by the law, or d from ξ², and not both of them measured. In the words of lesson 20.4: **one is a child of the other.** That is not bad for N, because the law has been tested elsewhere. But then the two columns together are no evidence for the law. The text says something else, and this is only our conclusion from the numbers. (The last pair of the first series does not fit. 144 is perhaps a slip of the pen for 147. The N of this line speaks for it, a little: in (d) it gives 107 with 144, but 109 with 147, and the other lines have 110 to 112.) You can check the "2 to 4 per cent" with the program at the end.

(d) N · ξ²/t, line by line:

| t | First | Second |
| --- | --- | --- |
| 30 | 110 | 102 |
| 60 | 112 | 102 |
| 90 | 111 | **110** |
| 120 | 107 | 101 |

The thicker water of the second series must give a smaller number, in the ratio 0.011/0.012: 111 · 11/12 = 102 ✓. **The 71 in the second series does not fit.** It has the number of the *first* series: 111 · 90/140 = 71. So this line was probably calculated with the viscosity 0.011 instead of 0.012. The right one is 101.5 · 90/140 = **65**. Note that you needed no constant of nature for this, and no temperature. The table has given itself away.

(e) The mean of the second series becomes (68 + 70.5 + 65 + 62)/4 = 66.4 instead of 68. **That is 2 per cent and it does not matter here.** But you know now how such a thing is found.

(f) ξ² per 30 seconds: in the second series 45, 43, 47, 49. **Very well.** In the first 50, 57, 43, 36. Is this still "the same"? For n displacements a mean square scatters by about 1/√n (Problem 20). Over 30 s there are 200, so 7 per cent. Over 120 s there are only 50, so 14 per cent. The expected value is 45 · 12/11 = 49. The deviations are 2, 16, −13 and −27 per cent, two of them not quite twice as large as the usual scatter. It can happen, but alone the first series would convince nobody.

**Check.** The mean 73 of the first series: (66 + 59 + 78 + 89)/4 = 73 ✓. The mean 68 of the second: (68 + 70.5 + 71 + 62)/4 = 67.9 ✓. So the 71 is no misprint. It was used.

**Answer:** (a) Within 1 per cent, except the last of the first series. (b) 2. (c) One column was calculated from the other. (d) 71 fits the first series; it should be 65. (e) Hardly: 66.4 instead of 68. (f) Yes in the second series, roughly in the first.

</details>

**17.** In his book *Atoms* Perrin gives a table with shares along *one* direction: how many of the 30-second displacements of the first series lie between 0 and 1.7 µm along the x-axis, between 1.7 and 3.4, and so on, to both sides together. The footnote says that out of 𝔑 displacements

$$\mathfrak N \int_{x_1}^{x_2} \frac1{\sqrt{2\pi}} \cdot \frac1X\,e^{-\frac{x^2}{X^2}}\,dx$$

should lie between $$x_1$$ and $$x_2$$, where X² is the mean square. The table begins:

| Between | Found | Calculated |
| --- | --- | --- |
| 0 and 1.7 | 38 | 48 |
| 1.7 and 3.4 | 44 | 43 |
| 3.4 and 5.1 | 33 | 40 |
| 5.1 and 6.8 | 33 | 30 |
| 6.8 and 8.5 | 35 | 23 |

The whole column "found" adds up to 221, and "calculated" to 223.

- (a) Let the footnote run over all x from −∞ to ∞. How many of 221 displacements does it place? What is wrong with it?
- (b) Was the table calculated with the wrong formula? Decide it with one number.
- (c) Perrin does not name his X. The printed column fits best with X = 6.2 µm. With this and the right formula one finds 47.8, 44.3, 38.2, 30.5 and 22.6. Which entry of "calculated" does not follow the row?
- (d) 35 were found where 23 were expected. Is the law broken there?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The integral of $$e^{-x^2/X^2}$$ over all x is X√π. Times 1/(√(2π) X) that is **1/√2 = 0.707**. Of 221 displacements it would place only 156, and 65 would be nowhere. The exponent must be **−x²/(2X²)**. Then the total is 1. The factor 1/√(2π) in front belongs to this exponent and not to the other one. *A 2 is missing.* In Soddy's translation of the paper of 1909 the exponent has its 2.

(b) No. The column adds up to 223 and not to about 156. **The table was made with the right formula, and only the footnote is wrong.** This is the usual case: people calculate correctly and then copy the formula wrongly. The other case exists too, so one has to look.

(c) **40**, where 38 is expected. A bell falls slowly at first and then faster, until its steepest place at x = X. The right row has the steps 3.5, 6.1, 7.7, 7.9. The printed one has 5, 3, 10, 7. A bell does not do this. It is a small slip in the third entry.

*And did the 6.2 make you wonder?* By Problem 16 the first series has ξ² = 50.2, so X should be √50.2 = 7.1. Then the column would begin with 42 and 40 and not with 48 and 43. Also, 50 balls make 4 · 50 = 200 displacements of 30 seconds in two minutes, and here there are 221. So the two tables do not quite belong together. **We do not know why.** For the shape of the bell it does not matter, because the shape is the same for every X.

(d) 23 scatters by about √23 = 4.8. The difference is 12, so 2.5 times as much. For one band chosen in advance this happens about once in 80 times. But there are ten bands, and you have chosen the worst one *after* looking. One in eight tables will have such a band. **It is no reason to doubt the law**, and a reason to look at the second series: there are 16 where 21 were expected.

**Check.** With X = 6.2: the first band is 221 · 2 · (Φ(1.7/6.2) − ½) = 221 · 0.216 = 47.8 ✓.

**Answer:** (a) 156, since the integral is 1/√2; the 2 in the exponent is missing. (b) No, its sum is 223. (c) 40 should be 38. (d) No: the worst of ten bands may lie 2.5 times the usual scatter away.

</details>

And now the table that ended the dispute. Seven kinds of balls:

| Series | Radius | Mass | k | Number | N |
| --- | --- | --- | --- | --- | --- |
| I | 0.50 | 600 | 1 | 100 | 80 |
| II | 0.212 | 48 | 1 | 900 | 69.5 |
| III | 0.212 | 48 | 4 to 5 | 400 | 55 |
| IV | 0.52 | 650 | 1 | 1,000 | 72.5 |
| V | 5.50 | 750,000 | 1.2 | 100 | 78 |
| VI | 0.385 | 290 | 125 | 100 | 64 |
| VII | 0.367 | 246 | 1 | 1,500 | 68.8 |

(Radius in µm, mass in $$10^{-15}$$ grams, k compared with water, number of displacements, N in units of $$10^{22}$$. III is in sugar solution, "temperature only roughly known". VI is in glycerine.) Perrin concludes: "This remarkable agreement proves the rigorous accuracy of Einstein's formula and in a striking manner confirms the molecular theory."

**18.** Does it?

- (a) Take the series I to VI apart: what was changed from one to the other, and by how much? What would a wrong formula have done, for instance one with P² instead of P?
- (b) The usual scatter of N from n displacements is N/√n. Which series deviates more from 69 than chance allows? What does its description say?
- (c) Today N is 60.2. How far is series VII away, measured in its usual scatter? And the mean of all, which is 68.9 for 4,100 displacements?
- (d) So what does the table prove, and what does it not prove? Which of the quantities in N could be the culprit?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The mass goes from 48 to 750,000, a factor of more than **15,000**. The radius goes from 0.212 to 5.5, a factor 26. The viscosity goes from 1 to 125. The result stays between 55 and 80. With P² in the formula series V would give an N that is 26 times smaller than series II. *It is not the agreement of similar cases that convinces, but the agreement of cases that have nothing in common.*

(b) The scatter in the order of the table: 8, 2.3, 2.8, 2.3, 7.8, 6.4, 1.8. The deviations from 69 are 11, 0.5, −14, 3.5, 9, −5 and −0.2. **Series III is off by five times its scatter.** All others are within two. And the description says it: the temperature was only roughly known. The viscosity of a strong sugar solution changes strongly with the temperature, and k goes into N directly.

{% include figure.html name="ei-seven" caption="The seven values of N with their usual scatter. The solid line is the mean, the broken line the value of today." %}

(c) 68.8 − 60.2 = 8.6, and the scatter is 1.8. That is **almost five times** the scatter. For the mean of all it is N/√4,100 = 1.1, so the distance is **eight times** the scatter. This is not chance.

(d) The table supports the *form* of the law: how the motion depends on the radius and on the viscosity, and that the *mass* does not matter. The mass does not stand in the formula at all, and 15,000 times as much of it changes nothing. (The time is not in this table. You tested it in Problem 16.) And one and the same N stands behind all seven series. It does **not** prove that this N is 68.9 ± 1.1. Something was wrong in the same direction in all series, by 14 per cent. More displacements do not help against this. R and T are well known. If e were too small, N would be too large. But errors in marking make e too *large*, as Perrin himself remarks. The radius and the viscosity remain. Suppose the balls were 14 per cent larger than Perrin believed. Then this table would fit. But in lesson 16.6 he had counted the atoms with the same balls in another way, and found 70.5. There the *weight* of the ball goes in, and with it P³. With balls that are 14 per cent larger that N would fall to 70.5/1.14³ = 48, far too low. So the radius alone cannot be the reason. Two errors together would do. With balls that are 5.4 per cent larger the N of the other way becomes $$70.5/1.054^3 = 60.2$$. For our table the viscosity must then be 8.6 per cent larger, since 1.054 · 1.086 = 1.14. But for series VII Perrin had put the glass and the lens into a bath of water, just to know the temperature and with it the viscosity. So this is not easy to believe either. **We do not know.** *But two ways that need the same measurement can be played off against each other.*

**Check.** The weighted mean: (80 · 100 + 69.5 · 900 + 55 · 400 + 72.5 · 1,000 + 78 · 100 + 64 · 100 + 68.8 · 1,500)/4,100 = 282,450/4,100 = 68.9 ✓.

**Answer:** (a) Mass 15,000-fold, radius 26-fold, viscosity 125-fold; P² would change N 26-fold. (b) Series III; its temperature was hardly known. (c) Almost 5 times, and 8 times. (d) The form of the law, not the exact N; the radius or the viscosity, but not the radius alone.

</details>

## Part 7: Without the paper

You have followed a paper line by line. Whether you have understood it shows when it is closed and something new comes along.

Now Henni wants to measure N as well, and films the drop of milk through the tube with a telephone. A little glass ruler with hundredths of a millimetre, filmed in the same way, gives the scale. Henni chooses balls of fat with the radius P = $$0.60 \cdot 10^{-4}$$ cm. The room has 20 degrees, so T = 293 and k = 0.0100. Mirko goes through the film picture by picture and marks where the balls are. From 400 displacements for each time they calculate the mean square along the x-axis:

| t in s | 1 | 2 | 4 | 8 |
| --- | --- | --- | --- | --- |
| $$\overline{x^2}$$ in µm² | 0.86 | 1.53 | 3.05 | 5.78 |

**19.** Count the atoms in the milk.

- (a) First calculate RT/(3πkP). Then find N from each of the four columns alone. What do you notice?
- (b) Mirko never hits the middle of a ball exactly. Each mark is off by a small random error, along x with the mean square ε². What does this do to a measured displacement? What does it do to the mean square?
- (c) So the points should lie on a line that does not go through 0. Take the first and the last column. Find D, N and ε.
- (d) Perrin wrote about such errors of dotting that they have "the same effect on the readings as if a second Brownian movement were superimposed upon that which it is desired to observe", and that they make N smaller. Is he right? Is it really a *second Brownian movement*?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** One formula, four values of t. If the four results drift in one direction, chance is possible (each of them scatters by about 7 per cent), but look first for something that the formula does not contain.

(a) RT/(3πkP) = $$2.435 \cdot 10^{10}/(5.65 \cdot 10^{-6}) = 4.31 \cdot 10^{15}$$. Then N = t/λ² times this number, with λ² in cm²:

| t in s | 1 | 2 | 4 | 8 |
| --- | --- | --- | --- | --- |
| N in $$10^{23}$$ | 5.0 | 5.6 | 5.6 | 6.0 |

**The longer the time, the larger N.** The number of atoms in a mole cannot depend on how long Henni films.

(b) A displacement is "end minus start". Measured is (end + error) − (start + error′). The two errors are independent of the way and of each other, so the mean squares add: **2Dt + 2ε²**. The second part is the same for each t. For short times it weighs much, for long times hardly at all.

(c) The slope is (5.78 − 0.86)/7 = 0.703 µm² per second. That is 2D, so D = 0.35 µm²/s. N = $$4.31 \cdot 10^{15}/(0.703 \cdot 10^{-8})$$ = **$$6.1 \cdot 10^{23}$$**. At t = 0 the line has 0.86 − 0.70 = 0.16 = 2ε². So ε = **0.28 µm**, not even a quarter of the width of a ball. Mirko has a good eye.

{% include figure.html name="ei-line" caption="The four mean squares. The line does not begin at 0. What is left at t = 0 is not the movement of the balls." %}

(d) He is right that N becomes smaller: the mean square stands in the denominator, and it is too large. But the picture is not quite right. A second Brownian movement would grow with the time. It would change the slope, and then nobody could ever separate the two. **The error of marking does not grow. This is what gives it away.** *Do not measure at one value of t. Measure at several, and look at the line.*

**Check.** The two points in the middle: 0.157 + 0.703 · 2 = 1.56 (measured 1.53) and 0.157 + 0.703 · 4 = 2.97 (measured 3.05) ✓. Both within the scatter of a few per cent.

**Answer:** (a) 5.0, 5.6, 5.6 and $$6.0 \cdot 10^{23}$$, growing with t. (b) It adds 2ε². (c) D = 0.35 µm²/s, N = $$6.1 \cdot 10^{23}$$, ε = 0.28 µm. (d) Yes, N becomes too small; but the error does not grow with t.

</details>

**20.** Mirko wants to repeat the measurement at one single time t and do it better. "How many displacements do we need? And how long shall we wait each time?" This time they measure x and y.

- (a) Along one direction the mean square of n displacements has the usual relative error √(2/n), and with two directions √(1/n). Where does the 2 come from? How many displacements do they need for 5 per cent?
- (b) The error of marking, 2ε² = 0.157 µm², should make up less than 2 per cent of 2Dt = 0.703 t. How long must t be at least?
- (c) The water in the drop is never quite at rest, because the lamp warms one side. All balls drift together along x with 0.025 µm per second. What does this add to the mean square along x? How long may t be at most if this, too, should stay below 2 per cent?
- (d) On another day the drift is 0.05 µm per second. What now?
- (e) They choose t = 15 s, and there are always 20 balls in the picture. How long does the film have to be?
- (f) The radius is known to ±0.05 µm and the temperature to ±1 degree, which changes k by 2.4 per cent. Which error is the largest? What does Mirko gain with 4,000 displacements?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Three disturbances: one gets smaller with n, one smaller with t, one larger with t. And some do not care about either.

(a) For the bell the mean of x⁴ is 3σ⁴, so x² has the variance 3σ⁴ − σ⁴ = 2σ⁴ (lesson 14.8). For the mean of n values it is 2σ⁴/n, relative to σ² the error is √(2/n). x and y are independent, so that is like 2n values along one direction: √(1/n). For 5 per cent: n = 1/0.05² = **400**.

(b) 0.157/(0.703 t) < 0.02, so t > **11 seconds**.

(c) A drift v moves each ball by vt, and that adds (vt)². It grows with t², while 2Dt grows only with t. For each long wait the drift wins. v² t²/(0.703 t) < 0.02 gives t < 0.02 · 0.703/0.025² = **22 seconds**. So between 11 and 22 seconds there is a window.

(d) Twice the drift, a quarter of the time: at most 5.6 seconds. That is below the 11 of (b). **The window is closed.** No choice of t helps. But the drift is the *same* for all balls, and the trembling is not. So: calculate the mean shift of all balls in the picture and subtract it from each. (But then divide the sum of the squares by one less than the number of balls, with 20 balls by 19. Their mean shift also contains a twentieth of their own trembling, and you have taken that away too. Without this N comes out 5 per cent too large. It is the n − 1 of lesson 14.11.) *What all have in common is not Brownian movement.* (Or put a lid on the drop and wait until the lamp has warmed everything evenly.)

(e) 400 displacements are 20 per ball, each 15 seconds long: 300 seconds, **5 minutes**.

(f) The radius: 0.05/0.60 = **8.3 per cent**, and N goes with 1/P. The viscosity 2.4 per cent, the counting 5 per cent. Together √(69 + 6 + 25) = 10 per cent. With 4,000 displacements the 5 becomes 1.6, and together it is 8.8. **Ten times the work for one per cent.** Mirko should measure the radius better. This was Perrin's difficulty too: with 1,500 displacements the counting was good to 3 per cent, and the result was 14 per cent off.

**Check.** At t = 15 s: the marks make 0.157/10.5 = 1.5 per cent and the drift 0.14/10.5 = 1.3 per cent. Both are below 2 ✓.

**Answer:** (a) From the fourth power of the bell; 400. (b) 11 s. (c) (vt)²; at most 22 s. (d) No t fits; subtract the common shift. (e) 5 minutes. (f) The radius; from 10 to 8.8 per cent.

</details>

Now the most important exercise of this page. It takes an hour, and nobody can do it for you.

**21.** Put this page and the paper away. Take an empty sheet.

- (a) Write the whole way from "a ball presses like a molecule" to $$\lambda_x$$ on this one sheet. Every line must follow from the one before, with at most five words in between. Where you are stuck, make a mark and go on.
- (b) Beside it write the list of all assumptions that you need.
- (c) Only then compare.

<details class="check" markdown="1">
<summary>Our sheet</summary>

(a) *The pressure.* n independent balls in V have Vⁿ times as many states. F = −(RT/N) n ln V + something without V, so p = −∂F/∂V:

$$p = \frac{RT}N\,\nu$$

*At rest under a force K.* A slice is pulled by Kν dx and pushed back by dp:

$$K\nu = \frac{RT}N\,\nu_x$$

*Two streams.* Pulled down with the speed K/(6πkP), spread upwards with D:

$$\frac{\nu K}{6\pi kP} = D\,\nu_x$$

*Divide.* K and ν drop out:

$$D = \frac{RT}N\,\frac1{6\pi kP}$$

*Steps.* Independent steps Δ in the time τ, left as frequent as right. The crowd after τ is a mean over the crowd before. Taylor, and the odd terms vanish:

$$f_t = \frac{\overline{\Delta^2}}{2\tau}\,f_{xx}$$

*Compare.* The stream $$-D\nu_x$$ and "nothing gets lost" give $$\nu_t = D\nu_{xx}$$. So

$$\overline{\Delta^2} = 2D\tau$$

*Add up.* t/τ independent steps, the mean squares add:

$$\lambda_x^2 = 2Dt = \frac{RT}N\,\frac t{3\pi kP}$$

(b) Our notebook, with the place where each thing was used:

| Assumed | Where |
| --- | --- |
| balls do not disturb each other | 4, 8 |
| no force on them, or a small one | 4, 6 |
| nothing leaves through the ends | 5 |
| friction 6πkP, ball much larger than a molecule | 6, 7 |
| the disorder does not notice K | 6 |
| no memory after the time τ | 8, 13 |
| left as frequent as right | 8, 9 |
| τ very small against t | 9 |
| in the time τ only small steps | 9 |

| Open | Where |
| --- | --- |
| friction law for a molecule | 7 |
| F = −(RT/N) ln B, taken on trust | 4 |
| why N comes out 14 per cent too large | 18 |

(c) Yours will look different, and that is good. Look at three things. Did you have the step "compare"? It is the joint between § 3 and § 4, and the paper hides it in the words "one recognises". Did you write down the assumption about the memory? The √t hangs on it. And did you mark where you were stuck? *These marks are worth more than the rest of the sheet. They show what you will ask of the next paper.*

**Answer:** (a) and (b) The sheet above. (c) Compare the joint between § 3 and § 4, the memory, and your own marks.

</details>

## What became of the paper

Two others had been on the same track. William Sutherland in Melbourne published the formula for D in the same year 1905. And already in 1900 Louis Bachelier in Paris had written down the staggering crowd, in a thesis about the prices at the stock exchange. The equation that prices options today descends from it.

In 1906 Marian Smoluchowski in Lwów came to the same law by following the collisions one by one, but with a wrong factor of 64/27 in front. Paul Langevin found in 1908 that a correct application of Smoluchowski's method gives exactly Einstein's formula, and added a proof of half a page that is "infinitely more simple". It begins with Newton's law for one ball. A wrong factor in a derivation and a correct one side by side: *that is what experiments and second derivations are for.*

The author of our paper had a slip of his own. Perrin's N did not agree with the one from the dissertation about sugar, and a student of Perrin found that the law of the dissertation about thick liquids did not fit his measurements. Einstein went through his calculation, found nothing, and in December 1910 asked Ludwig Hopf to check it again. Hopf found an error in a derivative. The corrected dissertation gives $$6.56 \cdot 10^{23}$$. So dots under a microscope uncovered a mistake in a calculation about sugar. *That can only happen if there really is one N.*

In 1909 Wilhelm Ostwald, for years the most famous opponent of atoms, declared that he was convinced. Perrin received the Nobel Prize in 1926. And since 2019 N is no longer measured at all. It has been fixed at exactly $$6.02214076 \cdot 10^{23}$$, and today it defines the mole.

The equation went on. It is used wherever something staggers that forgets its steps: heat, smells, neutrons, prices, genes in a population. And machines that draw pictures today do it by letting a picture dissolve in coin throws and then learning the way back, as in the paper of [lesson 14.8](/math/probability-and-statistics/the-normal-distribution-in-one-and-many-dimensions/).

## What to take from this page

- **First the map, then the lines.** You knew after ten minutes that § 2 could wait and that everything hangs on § 3 and § 4.
- **Old letters mean new things.** k was not Boltzmann's constant, and P was not the pressure.
- **A claim that cannot be seen may carry one that can.** Nobody will ever measure the pressure of the fat in the milk.
- **"Easily" and "one recognises" are doors.** Behind the first was a wrong sign that does no harm. Behind the second was a law of conservation.
- **Take away what does not matter with a derivative.** The enormous J vanished because it did not depend on V.
- **Bring in a force to get rid of it.** And then ask what the result rests on without it.
- **Look for a second way.** The third way to $$\lambda_x$$ is one line long and shows which assumption does the work.
- **Ask which quantity has a value.** "Way divided by time" had none, because it depended on how often one looked, and years were lost over it.
- **Check what goes in, not only what comes out.** The 0.8 was calculated correctly, from the viscosity of colder water.
- **Let the numbers of a table test each other.** Without a single constant of nature you found the line that had been calculated for the wrong liquid.
- **More data do not help against an error that all data share.**

## Read the original

Read it now, from beginning to end. It takes half an hour, and it is the best reward for the work. In German it is in the *Annalen der Physik* of 1905. The English translation by A. D. Cowper appeared in 1926 in the little book *Investigations on the Theory of the Brownian Movement*, together with the dissertation and three later papers. Notice how few words it needs, and at how many places you now stop and nod.

In § 2 take your time with the second half. The integral over all states is the entrance to statistical mechanics, and you have only looked through the keyhole.

Then read Perrin, *Atoms*, chapters 3 and 4. It is one of the finest books about an experiment. Look out for the drawing of three staggering balls. It is already in the paper of 1909, and there Perrin says about it that if the positions were marked from second to second, each straight piece "would be replaced by a polygonal contour of 30 sides, relatively as complicated as the drawing here reproduced, and so on".

## In code

Optional. Nothing later depends on it.

The program lets 2,000 balls stagger, with steps that have nothing to do with a bell: each step is −1, 0 or 1 with the same chance. It prints the mean square after different times, and the shares in the bands of the bell. Then it takes Perrin's 500 displacements, calculates the rings, and counts the atoms.

```python
import math
import random

random.seed(1905)


def stagger(balls, times):
    """Balls that take a step of -1, 0 or 1 each second. Places at the times."""
    places, seen, now = [0] * balls, {}, 0
    for t in times:
        for _ in range(t - now):
            steps = random.choices((-1, 0, 1), k=balls)
            places = [x + s for x, s in zip(places, steps)]
        now = t
        seen[t] = places
    return seen


def bell(a, b, square):
    """Share of the bell with this mean square between a and b on both sides."""
    root = math.sqrt(2 * square)
    return math.erf(b / root) - math.erf(a / root)


def atoms(square, t, radius, k, temperature):
    """N from the mean square along one direction, in cm, g and s."""
    return t / square * 8.31e7 * temperature / (3 * math.pi * k * radius)


FOUND = [34, 78, 106, 103, 75, 49, 30, 17, 9]

if __name__ == "__main__":
    seen = stagger(2000, [25, 100, 400])
    print("time  mean square  2/3 t")
    for t, places in seen.items():
        mean = sum(x * x for x in places) / len(places)
        print(f"{t:4d}{mean:13.1f}{2 * t / 3:7.1f}")

    print("\nafter 400   found   bell")
    for a, b in ((0, 9.5), (9.5, 19.5), (19.5, 29.5), (29.5, 400)):
        part = sum(a <= abs(x) < b for x in seen[400]) / 2000
        name = f"{math.ceil(a)} to {int(b)}"
        print(f"{name:9s}{part:8.3f}{bell(a, b, 800 / 3):7.3f}")

    print("\nring  law  found")
    for j, n in enumerate(FOUND):
        law = math.exp(-j * j / 16) - math.exp(-((j + 1) ** 2) / 16)
        print(f"{j + 1:4d}{500 * law:5.0f}{n:7d}")

    square = 7.84**2 / 2 * 1e-8
    print(f"\nN = {atoms(square, 30, 0.367e-4, 0.01, 293):.2e}")
```

It prints:

```text
time  mean square  2/3 t
  25         17.0   16.7
 100         67.7   66.7
 400        273.6  266.7

after 400   found   bell
0 to 9      0.434  0.439
10 to 19    0.330  0.328
20 to 29    0.161  0.162
30 to 400   0.075  0.071

ring  law  found
   1   30     34
   2   80     78
   3  105    106
   4  101    103
   5   79     75
   6   52     49
   7   29     30
   8   14     17
   9    6      9

N = 6.87e+23
```

The mean square of one step is ⅔, and after t steps it is about ⅔ t, whatever the time. The shares are those of the bell, although no step knows anything of a bell.

**Your turn.** In Problem 16 the page claims: with 50 to 200 displacements, the measured ξ² and the value 2d²/π, calculated from the mean distance, differ by 2 to 4 per cent. Check this. Draw displacements with x and y from the bell, calculate both numbers, and look how much they differ. How often do they agree to within 1 per cent? What does it mean that seven of Perrin's eight pairs do?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def two_ways(n):
    """Draw n plane displacements. How much do the two values differ?"""
    square = distance = 0.0
    for _ in range(n):
        x, y = random.gauss(0, 1), random.gauss(0, 1)
        square += (x * x + y * y) / (2 * n)
        distance += math.hypot(x, y) / n
    return 2 * distance**2 / math.pi / square - 1


print("\n   n   usual difference   within 1 per cent")
near = {}
for n in (200, 100, 50):
    gaps = [two_ways(n) for _ in range(2000)]
    usual = math.sqrt(sum(g * g for g in gaps) / len(gaps))
    near[n] = sum(abs(g) < 0.01 for g in gaps) / len(gaps)
    print(f"{n:4d}{100 * usual:14.1f} %{near[n]:19.2f}")

pairs = [near[n] for n in (200, 100, 50, 50)] * 2
every = math.prod(pairs)
chance = every + sum(every / p * (1 - p) for p in pairs)
print(f"seven or eight of the eight: once in {1 / chance:,.0f} tables")
```

It prints, below the lines from above:

```text
   n   usual difference   within 1 per cent
 200           2.2 %               0.35
 100           3.1 %               0.26
  50           4.2 %               0.17
seven or eight of the eight: once in 4,631 tables
```

The usual difference is 0.3/√n, so 2 per cent for 200 displacements and 4 for 50. *One* pair that agrees to within 1 per cent is nothing special: it happens in 35, 26 or 17 of 100 cases. But *seven* such pairs in one table of eight would be a rare guest, about once in 5,000 tables. (The program counts every table in which at least seven of the eight agree, no matter which. Whoever counts only *those* seven that did agree gets once in 24,000. That is choosing after looking, as in Problem 17.) (We have taken 200 displacements for 30 seconds, 100 for 60 and 50 for the longer times. They are not quite independent, so the number is only rough.) The two columns were not measured separately.

</details>
