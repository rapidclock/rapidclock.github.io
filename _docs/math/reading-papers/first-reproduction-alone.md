---
title: "A First Reproduction Alone: Hopfield 1982"
description: "Nine people stand on a dark hill with lanterns. Nobody sees the picture that they form, each has only a small card, and still the picture repairs itself when the wind blows lanterns out. In 1982 John Hopfield asks how many pictures the same cards can hold, and answers with two numbers. This time you rebuild the paper yourself, and the page gives only hints. You find the quantity that can only fall, calculate the error of one lantern to the last printed digit, measure a figure with a ruler, and find out why the paper's own experiment gave 0.6 where its formula said 0.40."
kind: practice
level: Beginner
time: 12 h
math: true
prereqs:
  - /math/reading-papers/a-result-together/
  - /math/probability-and-statistics/variance-and-covariance/
  - /math/probability-and-statistics/the-normal-distribution-in-one-and-many-dimensions/
  - /math/probability-and-statistics/information-entropy-cross-entropy-and-divergence/
  - /math/discrete-mathematics/graphs/
next:
  - /math/reading-papers/second-reproduction-alone/
---

It is the shortest night of the year. On the hill above the village stand nine people in three rows of three. Each has a lantern with a cloth over it. Cloth off, light. Cloth on, dark. In the valley stands Ragna and sees only the lights: a large L, and a little later a large T.

Then the wind comes up. Two lanterns go out, somebody lights one that should be dark, and the L is gone. Ragna wants to shout, but the hill is too far away. On the hill nobody can see what the picture looks like. They only see who has a light and who has not.

But they have cards. Ansgar has written one for each of the nine. On each card stand a few names under *friends* and a few under *foes*, and below that a rule:

*From time to time, whenever you like, look around. Count the lights of your friends, and subtract the lights of your foes. If the result is above zero, light your lantern. If it is below zero, cover it. If it is zero, leave it as it is.*

One after another they look up, look around, and change something or nothing. After a minute Ragna sees the L again.

{% include figure.html name="hf-hill" caption="Left and middle: the two pictures on the hill. Right: the card of person d." %}

Nobody has called out what to do. Nobody has the picture. And a little later the same nine people with the same cards repair a T. *So where are the two pictures?* And how many could Ansgar put on the same cards, before they get mixed up?

## The paper

- J. J. Hopfield, "Neural networks and physical systems with emergent collective computational abilities", *Proceedings of the National Academy of Sciences of the USA*, volume 79, April 1982, pages 2554 to 2558.

Five pages, thirteen numbered equations, two figures. The people on the hill are nerve cells there, and the lights are cells that fire. The paper is one of the reasons why its author received the Nobel Prize in Physics in 2024, together with Geoffrey Hinton.

## How to work on this page

In the last two lessons the page did the first step together with you. Now it does not. Each problem gives you a passage of the paper and says what is to be found. Then you are alone with it. Below the problem there is a folded **hint**, sometimes two, and below that the solution.

1. **Work for a quarter of an hour before you open a hint.** Being stuck is part of the work. A hint that is read too early is only a shorter solution.
2. **After a hint, close it and go on alone.** It contains no result, only a question and the place where one can ask it.
3. **Keep a list of the hints.** Each begins with a question in bold letters. Write it down whenever you needed it. There are only seven different ones, and they come again and again. *In the next lesson there are no hints. Then you ask these seven questions yourself.*
4. **Compare with the solution only when you have a result, or a sentence that says what you are missing.**

The notebook has its four columns as always: *claimed, assumed, checked, open.* You need a pencil, a pocket calculator and a ruler. The experiments of the paper need thousands of lanterns. We have repeated them for you, and the program is at the end.

Take five sittings: Parts 1 and 2, Part 3, Part 4, Part 5, Parts 6 and 7.

## The question

A computer finds a stored text by its number: shelf 60, page 252. You find a memory in another way. Three notes, and you have the whole song. The paper explains this with a reference to a physics article:

> Suppose that an item stored in memory is "H. A. Kramers & G. H. Wannier Phys. Rev. 60, 252 (1941)." A general content-addressable memory would be capable of retrieving this entire memory item on the basis of sufficient partial information. The input "& Wannier, (1941)" might suffice. An ideal memory could deal with errors and retrieve this reference even from the input "Vannier, (1941)".

So a part of the content takes the place of the number, and that is called a **content-addressable memory**. The idea of the paper is a picture from physics. A marble in a bowl with several hollows rolls into the nearest hollow. If one could build a system whose hollows are the things to be remembered, then remembering would be nothing but rolling downhill. Any physical system, says the paper, that is

> dominated by a substantial number of locally stable states to which it is attracted can therefore be regarded as a general content-addressable memory.

A *state* is one possible picture of light and dark. On the hill there are $$2^9 = 512$$ of them.

## Part 1: The first round

**1.** Read these five sentences. A and B are from the abstract:

> (A) The collective properties of this model produce a content-addressable memory which correctly yields an entire memory from any subpart of sufficient size.

and

> (B) The collective properties are only weakly sensitive to details of the modeling or the failure of individual devices.

C stands in italics in the middle of the paper:

> (C) *About 0.15 N states can be simultaneously remembered before error in recall is severe.*

D and E come from the text:

> (D) Thus, the algorithm for altering $$V_i$$ causes E to be a monotonically decreasing function.

and

> (E) This robustness suggests that similar effects will obtain even when more neurobiological details are added.

The rest of the paper offers: a rule for changing the lights, a recipe for the cards, half a page of calculation with an error probability, one figure with counted errors, and about ten short reports of further computer experiments, most of them without a figure.

- (a) Give each sentence one of the marks of [lesson 20.1](/math/reading-papers/anatomy-of-a-paper/): P for proved, M for measured, S for only said. For A and C name the word that hides a decision.
- (b) In the paper stand the numbers P = 0.0091, $$e^{-0.91} \approx 0.40$$, 0.6, "a factor of 2", $$(2/\pi)^{1/2}$$, "approximately 85%", N(N/8) bits and 50 ± 5. Which of them should come out with a pencil, and which only by an experiment?
- (c) Two of these numbers are about the same thing and do not agree. Which?
- (d) So what do you want to have rebuilt at the end of this page? Write it down in two sentences.

<details class="check" markdown="1">
<summary>A hint</summary>

**What kind of thing is it?** Ask it of every number: is it calculated from other numbers, or was it counted? The words around it tell you: "should be", "experimental", "were tabulated". And ask it of every sentence: what would I have to do to prove it wrong?

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A: **M**. It is seen in the experiments. The decision hides in "*sufficient* size": how much is sufficient? B: **M**, and for one case calculated. C: **M**, supported by a calculation. The decision hides in "*severe*", and also in "remembered": without a single error, or nearly? D: **P**. It is the only sentence of the five that can be proved on paper, and there are two lines for it. E: **S**. The author says so with "suggests".

(b) With a pencil: **0.0091, 0.40, the factor 2, $$(2/\pi)^{1/2}$$, N(N/8) and 50 ± 5**. Only by an experiment: **0.6 and 85 per cent**. For N(N/8) one needs both, as you will see in Problem 17.

(c) **0.40 and 0.6.** The text says: "the probability that a state had no errors in its 100 bits should be about $$e^{-0.91} \approx 0.40$$. In the simulation of Fig. 2, the experimental number was 0.6." After that the paper goes on to something else. *Two numbers that should be equal and are not, without a word of explanation: that is the best place of the whole paper for a reader who wants to understand it.*

(d) For instance: "I want to calculate 0.0091 and 0.40 from the rule and the recipe alone. And I want to know why the experiment gave 0.6."

**Check.** Take one number away and look at what falls. Without 0.0091 there is no 0.40. Without the rule and the recipe there is no 0.0091. The 0.6 falls only if the figure is taken away ✓.

**Answer:** (a) M, M, M, P, S; "sufficient", "severe". (b) Pencil: 0.0091, 0.40, 2, √(2/π), N(N/8), 50 ± 5. Experiment: 0.6, 85 per cent. (c) 0.40 and 0.6. (d) The two calculated numbers, and the reason for the difference.

</details>

*Write in the notebook:* "open: 0.40 should be, 0.6 was."

**2.** Now the letters. The rule of the paper is equation (1). "For each neuron i there is a fixed threshold $$U_i$$. Each neuron i readjusts its state randomly in time but with a mean attempt rate W, setting"

$$\begin{aligned} & V_i \to 1 \text{ if } \textstyle\sum_{j \ne i} T_{ij}V_j > U_i \\[4pt] & V_i \to 0 \text{ if } \textstyle\sum_{j \ne i} T_{ij}V_j < U_i \end{aligned}$$

"Unless otherwise stated, we choose $$U_i = 0$$." The recipe for the cards is equation (2). To store the states $$V^s$$, with s = 1 to n, one sets

$$T_{ij} = \sum_s (2V_i^s - 1)(2V_j^s - 1)$$

"but with $$T_{ii} = 0$$". And from this follows equation (3), as it is printed:

$$\begin{aligned} & \sum_j T_{ij}V_j^{s'} \\[4pt] & = \sum_s (2V_i^s - 1)\Big[\sum_j V_j^{s'}(2V_j^s - 1)\Big] \\[4pt] & \equiv H_j^{s'} \end{aligned}$$

- (a) Make the dictionary for the hill: what are V, $$V_i$$, $$V^s$$, $$T_{ij}$$, $$U_i$$, W, N, n, s and s'? Which of them does Ansgar choose, which the people, and which the wind?
- (b) Which values has 2V − 1? Say in words when a stored picture adds +1 to $$T_{ij}$$, and when −1. What does this mean for the words "friend" and "foe"?
- (c) What does the rule say if the sum is exactly $$U_i$$? Can that happen here?
- (d) In equation (3) one letter is wrong. Which?
- (e) Ansgar stores a picture. Then a second hill stores its negative, with light and dark exchanged. What is the difference between the cards?

<details class="check" markdown="1">
<summary>A hint</summary>

**What kind of thing is it?** Ask it of each side of equation (3). On the left the sum runs over j. Which letters are still free when a sum has been carried out? A quantity must carry exactly these letters.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a)

| Sign | On the hill | Who decides |
| --- | --- | --- |
| $$V_i$$ | lantern i: 1 lit, 0 dark | rule and wind |
| V | the picture of the moment | rule and wind |
| $$V^s$$ | stored picture number s | Ansgar |
| $$T_{ij}$$ | entry for j on the card of i | Ansgar |
| $$U_i$$ | how much is enough | Ansgar: 0 |
| W | how often one looks around | the people |
| N, n | people; pictures | Ansgar |

s runs through the stored pictures, and s' is one particular picture that one looks at. N = 9 and n = 2 on the hill.

(b) 2V − 1 is **+1 for lit and −1 for dark**. The product of two such numbers is +1 if both are equal. So a picture adds **+1 if i and j are the same in it, and −1 if they are different**. A friend is somebody who mostly has the same as I have, a foe somebody who mostly has the opposite. The entry is the number of pictures in which we agree minus the number in which we differ.

(c) **Nothing.** The rule has ">" and "<", but no "=". And it can happen, since all $$T_{ij}$$ are whole numbers. We decide: then the lantern stays as it is. *This is the first entry in the list of what the paper does not say.*

(d) On the left one sums over j. Then j is used up, and i and s' are free. So it must be $$H_i^{s'}$$, with **i instead of j**. Equation (4) of the paper has it right: $$\langle H_i^{s'}\rangle$$. (Strictly, the sum in the bracket must also leave out j = i, because $$T_{ii} = 0$$. For N = 100 this is one term of a hundred.)

(e) **None.** In the negative all signs of 2V − 1 are turned, and in a product of two of them the signs cancel. The cards cannot know whether you meant the picture or its negative. Keep this. It comes back in Problem 19.

**Check.** The dictionary must turn equation (1) into the text on the card. $$\sum T_{ij}V_j$$ counts only lit lanterns, friends with plus and foes with minus, and compares with zero ✓.

**Answer:** (a) The table. (b) +1 and −1; friend: mostly equal. (c) Nothing is said; we leave the lantern as it is. (d) $$H_i^{s'}$$. (e) No difference.

</details>

*Write in the notebook:* "assumed: at equality nothing changes. Misprint in (3): i, not j. T cannot tell a picture from its negative."

## Part 2: Nine lanterns

With nine people everything can be seen. The places are named a, b, c in the back row, d, e, f in the middle, and g, h, i in front. In the L the people a, d, g, h, i have light. In the T it is a, b, c, e, h.

**3.** Write the cards.

- (a) Make a table with a line for each person and the signs 2V − 1 for both pictures. Sort the nine people by their pair of signs. Which $$T_{ij}$$ can occur at all?
- (b) Write out the cards of a, d and f. Describe the whole hill in two sentences, so that nobody needs a table with 81 entries.
- (c) Is the L at rest? For each person calculate $$H_i = \sum T_{ij}V_j$$ while the L is standing. Then do the same for the T, with as little work as possible.
- (d) Equation (4) of the paper says that $$H_i$$ is about $$(2V_i - 1)\,N/2$$. What would that be here? How good is it?

<details class="check" markdown="1">
<summary>A hint</summary>

**What happens in the smallest case?** Take only two people and only two pictures. There are four possibilities for the pair of signs of one person. Put them side by side and see which pairs are friends, which are foes and which do not care about each other.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a)

| Signs in L, T | People |
| --- | --- |
| + + | a, h |
| − − | f |
| + − | d, g, i |
| − + | b, c, e |

The product is +1 twice for the same pair of signs, −1 twice for exactly opposite pairs, and in all other cases once +1 and once −1. So $$T_{ij}$$ is **2, −2 or 0**.

(b) Card of a: friend h, foe f. Card of d: friends g and i, foes b, c and e. Card of f: no friends, foes a and h. (Each counts double, which does not matter for a comparison with zero.)

The hill falls into **two groups that know nothing of each other**: a and h against f, and d, g, i against b, c, e. *Within a side all are friends, and between the two sides of a group all are foes.*

{% include figure.html name="hf-groups" caption="The two groups. Full lines join friends, dashed lines join the two sides of foes." %}

(c) In the L: a, h, d, g, i are lit.

| Person | $$H_i$$ | should be |
| --- | --- | --- |
| a, h | 2 · 1 = 2 | lit |
| f | −2 · 2 = −4 | dark |
| d, g, i | 2 · 2 = 4 | lit |
| b, c, e | −2 · 3 = −6 | dark |

Every sign is right, so nobody changes anything. **The L is at rest.** For the T only the sides of the second group change their parts, and both have three people. So the same numbers come out again, and **the T is at rest too**.

(d) N/2 = 4.5, so +4.5 for the lit ones and −4.5 for the dark ones. The true values are 2, 2, 4, 4, 4 and −4, −6, −6, −6. The size is right on average: (2 + 2 + 4 + 4 + 4 + 4 + 6 + 6 + 6)/9 = 4.2. *But each single one has its own deviation, and one of them could have been so large that the sign turns.* This is what the whole paper is about.

**Check.** The entries of a card come in pairs: if j stands on the card of i, then i stands on that of j. d has b as a foe, and b has d ✓. That is $$T_{ij} = T_{ji}$$, and it will be needed soon.

**Answer:** (a) Groups a h, f, d g i, b c e; T is 2, −2 or 0. (b) Two groups, each with two hostile sides. (c) All signs are right; both pictures are at rest. (d) ±4.5; right on average, with deviations up to 2.5.

</details>

**4.** Now the wind.

- (a) The L stands. The wind blows out the lanterns of a and g. Show that the L comes back, no matter in which order the people look around.
- (b) The wind blows out g and i, and by mistake e lights a lantern. So a, d, e, h are lit. How many lanterns are different from the L, and how many from the T? What can happen now? What does it depend on?
- (c) Find *all* states of the hill that are at rest. How many of the 512 are there? Which of them did Ansgar want?
- (d) The paper writes: "The flow is not entirely deterministic, and the system responds to an ambiguous starting state by a statistical choice between the memory states it most resembles." Where have you just seen this?

<details class="check" markdown="1">
<summary>A hint</summary>

**What happens in the smallest case?** The two groups do not know each other. So look at each alone. In a group only two numbers count: how many are lit on the one side, and how many on the other. For which pairs of numbers does nobody want to change anything?

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Lit are d, h, i. In the first group: a sees one friend and no foe, +2, and lights. h sees nobody, 0, and stays lit. f sees h, −2, and stays dark. In the second group: g sees two friends, +4, and lights. d and i each see one friend, +2, and stay. b, c, e see two foes, −4, and stay dark. So **everybody who is right stays right, and everybody who is wrong becomes right**, at the first look. And whoever has lit up in the meantime only helps: the new light is a friend for its own side and a foe for the other side, so it pushes every sum further in the right direction. That is why the order does not matter.

(b) From the L: g, i, e are different, so **3**. From the T: b, c, d are different, also **3**. In the first group everything is right. In the second one d is lit on one side and e on the other. d sees no friends and one foe, −2. e also −2. g, i, b, c see one friend and one foe, 0, and stay dark.

So nothing happens until d or e looks around. **If d is first,** d covers the light. Then e has no foes any more, b and c light up, and the T is there. **If e is first,** the L comes back. *One person who happens to look up a second earlier decides over the whole picture.* This was the accident at the beginning of the page. Ragna was lucky to see the L again.

{% include figure.html name="hf-choice" caption="The state between the two pictures. If d looks first, it becomes the T. If e looks first, it becomes the L." %}

(c) In a group let x be lit on one side and y on the other. If both x and y are at least 1, then somebody is unhappy: a lit person sees x − 1 friends and y foes, and wants to stay only if x − 1 ≥ y. Both sides cannot say this at once. If y = 0 and x ≥ 1, all friends light up until the side is full. If x = y = 0, everybody sees 0 and stays.

So each group has three states of rest: the one side, the other side, or all dark. Together **3 · 3 = 9**:

| First group | Second group | Picture |
| --- | --- | --- |
| a h | d g i | L |
| a h | b c e | T |
| f | b c e | negative of L |
| f | d g i | negative of T |
| one side | dark | half a picture (2) |
| dark | one side | half a picture (2) |
| dark | dark | all dark |

Ansgar wanted two. The negatives come free of charge, as Problem 2 (e) promised. And there are five that nobody has ordered. The paper has a name for such states: "stable states of no obvious meaning".

(d) In (b). The state had three lanterns against each picture. *It was ambiguous, and the order of the looks made the choice.*

**Check.** All dark is at rest, but nothing leads back to it: one light in a group is enough, and the whole side lights up ✓. So it will hardly ever be reached. The paper says of this state that it "very seldom occurs".

**Answer:** (a) At the first look all errors vanish, in any order. (b) 3 and 3; L or T, depending on whether e or d looks first. (c) Nine; two wanted, two negatives, five others. (d) In (b).

</details>

*Write in the notebook:* "checked: with 9 people and 2 pictures the memory works. 9 states of rest, only 2 of them ordered."

**5.** The paper defines a number for every state of the hill. For $$T_{ij} = T_{ji}$$, equations (7) and (8):

$$E = -\tfrac12\sum_{i \ne j} T_{ij}V_iV_j$$

$$\Delta E = -\Delta V_i\sum_{j \ne i} T_{ij}V_j$$

Then follow two sentences: "Thus, the algorithm for altering $$V_i$$ causes E to be a monotonically decreasing function. State changes will continue until a least (local) E is reached."

- (a) Say in words what E counts on the hill. Calculate it for the L, the T, their two negatives, all dark, and for the state a, d, e, h of Problem 4 (b).
- (b) Get the second equation from the first. Where do you need $$T_{ij} = T_{ji}$$? What becomes of the ½?
- (c) Why does E fall with every change? By how much at least, if all entries of the cards are whole numbers?
- (d) "State changes will continue until …" A number can fall for ever without arriving anywhere, like 1, ½, ⅓, ¼ and so on. Why can that not happen here? How many changes are possible at most if the hill starts with a, d, e, h?
- (e) Follow E on the way from a, d, e, h to the T, change by change.

<details class="check" markdown="1">
<summary>First hint</summary>

**What only goes one way?** Collect all terms of E in which one particular $$V_i$$ occurs. Everything else stays as it is when only person i changes something.

</details>

<details class="check" markdown="1">
<summary>Second hint</summary>

**What only goes one way?** For (c) look at two cases. The sum is above zero: which change can the rule make then, and which sign has $$\Delta V_i$$? The sum is below zero: the same.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A term is different from 0 only if i and j are *both lit*. Each pair occurs twice, as i, j and as j, i, and the ½ takes this back. So E = −(sum of $$T_{ij}$$ over all lit pairs). On the hill: **−2 for each lit pair of friends, +2 for each lit pair of foes.** E is the quarrel on the hill.

L: a h is one pair, d g i are three. E = −8. T: the same, −8. The negative b c e f: three pairs, −6. The negative d f g i: −6. All dark: 0. And a, d, e, h: a h gives −2, d e gives +2, together 0.

(b) $$V_i$$ occurs in the terms i, j and in the terms j, i:

$$-\tfrac12V_i\sum_j T_{ij}V_j - \tfrac12V_i\sum_j T_{ji}V_j$$

With $$T_{ij} = T_{ji}$$ both halves are equal and make $$-V_i\sum_j T_{ij}V_j$$. The sum does not contain $$V_i$$. So if $$V_i$$ changes by $$\Delta V_i$$, E changes by $$-\Delta V_i$$ times the sum. **The symmetry makes one whole out of two halves.** This is the only place where it is used, and in Problem 6 it breaks exactly there.

(c) If the sum is above zero, the rule can only light: $$\Delta V_i = +1$$, and ΔE = −sum < 0. If it is below zero, the rule can only cover: $$\Delta V_i = -1$$, and ΔE = +sum < 0. In both cases **E falls by the size of the sum**. A whole number that is not zero has at least the size 1. So E falls by at least 1.

(d) *This is the gap in the text, and it closes in one of two ways.* First: the hill has only 512 states, and because E falls, no state can come back. Second, with a number: E is a whole number, falls by at least 1 each time, and cannot go below its smallest value. On our hill all sums are even, so E falls by at least 2. The smallest value is −8. From 0 there are **at most 4 changes**. For real numbers $$T_{ij}$$ the first reason still works.

(e) d covers: the sum was −2, so E = −2. b lights: friends c (dark) and e (lit), foes d, g, i all dark, sum 2, so E = −4. c lights: friends b and e, sum 4, so **E = −8**. Three changes.

{% include figure.html name="hf-energy" caption="The two ways down from the ambiguous state. Each step is one person who changes something." %}

**Check.** Directly for the state a, b, e, h: two pairs of friends, a h and b e, so −4 ✓.

**Answer:** (a) The sum of T over lit pairs, with a minus: −8, −8, −6, −6, 0, 0. (b) Two equal halves, thanks to the symmetry. (c) By the size of the sum, at least 1. (d) Finitely many states, none twice; at most 4. (e) 0, −2, −4, −8.

</details>

*Write in the notebook:* "checked: E falls, so it ends. Needs: symmetric cards, one person at a time."

**6.** *Take away what the proof needs, and see whether the claim falls.* Each time there are only two people.

- (a) Follower and contrarian. Person 1 has $$T_{12} = 1$$ and $$U_1 = \tfrac12$$. Person 2 has $$T_{21} = -1$$ and $$U_2 = -\tfrac12$$. What does each of them want? Both are lit. What happens, if they look around one after the other?
- (b) Two friends: $$T_{12} = T_{21} = 1$$ and $$U_1 = U_2 = \tfrac12$$. One is lit, the other is dark. What happens if they look one after the other? And if both always look at the same moment?
- (c) Which step of Problem 5 fails in (a), and which in (b)?
- (d) The paper defines E for U = 0. Find a term for the thresholds, so that E also falls for symmetric cards with any $$U_i$$.
- (e) For $$T_{ij} \ne T_{ji}$$ the paper writes that the change of the energy "can be split into two terms, one of which is always negative. The second is identical if $$T_{ij}$$ is symmetric and is 'stochastic' with mean 0 if $$T_{ij}$$ and $$T_{ji}$$ are randomly chosen." Write down the two terms. What follows for a hill with random cards that are not symmetric?

<details class="check" markdown="1">
<summary>A hint</summary>

**What happens in the smallest case?** Two people have only four states. Draw four dots and an arrow for each possible look. For (d): what must be added to E, so that the change gives not the sum itself, but the sum minus $$U_i$$?

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Person 1 lights if $$V_2 > \tfrac12$$, so **if 2 is lit**. Person 2 lights if $$-V_1 > -\tfrac12$$, so **if 1 is dark**. Both are lit: 2 covers. Then 1 covers. Then 2 lights. Then 1 lights. And everything begins again. **It never ends**, whoever looks first, because in each of the four states exactly one of the two is unhappy.

(b) One after the other: if the dark one looks first, both are lit, and that is a state of rest. If the lit one looks first, both are dark, also at rest. At the same moment: each takes over what the other *had*. **They swap for ever.**

(c) In (a) the two halves of $$V_i$$ are not equal, and do not make one whole. In (b) more than one V changes at once, and ΔE is not the sum of two separate changes: each of them would be an improvement alone. *That is why the paper insists on "randomly and asynchronously".*

(d) $$E = -\tfrac12\sum T_{ij}V_iV_j + \sum_i U_iV_i$$. Then $$\Delta E = -\Delta V_i\,(H_i - U_i)$$, with $$H_i$$ for the sum, and the rule makes this negative just as before.

(e)

$$\begin{aligned} \Delta E = & -\tfrac12\Delta V_i\sum_j T_{ij}V_j \\[4pt] & - \tfrac12\Delta V_i\sum_j T_{ji}V_j \end{aligned}$$

The first term contains the sum that the rule looks at, so it is **always negative**. The second contains the entries of the *others* for i. The rule does not know them. If they have nothing to do with the card of i, the second term is sometimes positive, sometimes negative, and 0 on average. **So E falls on average, but not every time.** The hill does roll downhill, only somebody keeps shaking it. The paper says so too: it behaves like a symmetric hill "corresponding to a finite temperature". And it found that such hills mostly come to rest, sometimes jump to and fro between two states, and sometimes wander about near one state.

**Check.** For (b) with (d): E = −1 + ½ + ½ = 0 for both lit, 0 for both dark, ½ for one lit. So rest is at 0, and swapping stays at ½ for ever ✓.

**Answer:** (a) 1 imitates, 2 contradicts; a circle of four states. (b) One after the other: rest; at once: endless swapping. (c) The symmetry; one change at a time. (d) + Σ U V. (e) The term with $$T_{ij}$$ is negative, that with $$T_{ji}$$ has mean 0; E falls on average.

</details>

## Part 3: A hundred lanterns

Now the hill gets larger: N = 100 people. And Ansgar does not choose letters, but lets a coin decide for each lantern of each picture. The paper does the same, because well coded messages look like coin throws. The question is no longer whether *this* L is at rest. It is with what probability one lantern of one picture gets the wrong command.

**7.** "The mean value of the bracketed term in Eq. 3 is 0 unless s = s', for which the mean is N/2." The bracket is the part of equation (3) that we call $$m_s$$ from now on:

$$m_s = \sum_j V_j^{s'}(2V_j^s - 1)$$

The picture s' is standing on the hill, and it has K lights.

- (a) Say in words what $$m_s$$ counts. What is it for s = s'? How large is K typically, and by how much does it vary?
- (b) What is the mean of $$m_s$$ for another picture s? Between which values can it lie?
- (c) Now exactly, with $$T_{ii} = 0$$: show that a person who should be dark sees

$$H_i = -K + \sum_{s \ne s'} (2V_i^s - 1)\,m_s$$

and that for a person who should be lit −K is replaced by K − n.

- (d) Test both formulas with the L of nine people, for the persons a, d, f and b.
- (e) Elsewhere the paper says: "For N = 100, a pair of random memories should be separated by 50 ± 5 Hamming units." (The **Hamming distance** is the number of places in which two pictures differ.) Where does this come from?

<details class="check" markdown="1">
<summary>A hint</summary>

**What kind of thing is it?** In $$m_s$$ only the lit lanterns of the standing picture count. Each gives +1 or −1. When? For (c) remember that person i must not count their own lantern, and ask how much that lantern would have added, in the picture s' and in each of the others.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Look only at the lanterns that are lit now. $$m_s$$ is the number of those that are lit in picture s as well, minus the number of those that are dark there. It says how well the picture s agrees with the light on the hill. We call it the **overlap**. For s = s' all lit ones agree, so it is K. K is a number of heads in 100 throws: mean 50, standard deviation $$\sqrt{100 \cdot \tfrac14} = 5$$.

(b) Each of the K lit lanterns is +1 or −1 in picture s, by a coin. The mean is **0**, and $$m_s$$ lies between −K and K.

(c) Put the order of the sums as in equation (3): first over j, then over s. If person i should be dark, then $$V_i^{s'} = 0$$, and it makes no difference whether j = i is left out. The picture s' itself gives (−1) · K, the others their sign times $$m_s$$. That is the formula.

If person i should be lit, then i is one of the K lit ones, and one must take i's own lantern out of each bracket. In the picture s' this is 1: K − 1. In each of the other n − 1 pictures this lantern has given (2V − 1) · (2V − 1) = 1 as well. So together K − 1 − (n − 1) = **K − n**.

(d) K = 5, n = 2. The overlap of the T with the standing L: a +1, d −1, g −1, h +1, i −1, so m = −1. a: 5 − 2 + (+1)(−1) = 2 ✓. d: 3 + (−1)(−1) = 4 ✓. f: −5 + (−1)(−1) = −4 ✓. b: −5 + (+1)(−1) = −6 ✓. All as in Problem 3.

(e) Two random pictures differ at each place with chance ½. The number of differences has mean 100 · ½ = 50 and standard deviation 5. The paper's "±" means **one standard deviation**.

**Check.** The formula for the lit ones seems to have lost n. But in a lit person the sign $$2V_i^s - 1$$ is itself a part of $$m_s$$, so the product has the mean +1 and not 0. Over n − 1 pictures this gives the n − 1 back, and on average K − 1 remains ✓.

**Answer:** (a) Agreement minus disagreement among the lit lanterns; K = 50 ± 5. (b) 0; from −K to K. (c) As shown. (d) 2, 4, −4, −6. (e) Coin throws: 50, with standard deviation 5.

</details>

*Write in the notebook:* "signal ±N/2 from the picture itself, noise from the overlaps with the n − 1 others."

**8.** "The s ≠ s' summation in Eq. 2 contributes no mean, but has a rms noise of $${[(n-1)N/2]^{1/2}} \equiv \sigma$$." ("rms" is short for root mean square. Here it is the standard deviation, because the mean is 0.)

- (a) Find this number. For which quantity are you calculating the variance, and of how many independent coins does it consist?
- (b) How large is σ for N = 100 and n = 5, 10, 15?
- (c) In the sentence an equation is named wrongly. Which one is meant?
- (d) How do signal and noise grow, if N is doubled, and if n is doubled? What does the whole thing depend on for large N and n?
- (e) "For nN large, this noise is approximately Gaussian." Which theorem stands behind this? How many summands are there for n = 10?

<details class="check" markdown="1">
<summary>A hint</summary>

**What is the mean, and what is the scatter?** First one overlap $$m_s$$ alone: K coins, each +1 or −1. Then n − 1 of them, each with a sign in front. Does a sign change a variance?

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The quantity is $${\sum_{s \ne s'} (2V_i^s - 1)\,m_s}$$, the disturbance by the other pictures. One $$m_s$$ is a sum of K independent signs. Each sign has mean 0 and variance 1. So the variance is K, about N/2. A sign in front does not change it. The n − 1 pictures are independent of each other, so their variances add up:

$$\sigma^2 = (n-1)\,\frac N2$$

These are (n − 1)K coins with ±1. (Lesson 14.5 has both rules.)

(b) $$\sqrt{4 \cdot 50} = 14.1$$, $$\sqrt{9 \cdot 50} = 21.2$$ and $$\sqrt{14 \cdot 50} = 26.5$$. The signal is 50 each time.

(c) Equation (2) is the recipe for the cards. It has no picture s' at all. **Equation (3)** is meant.

(d) The signal N/2 doubles with N and does not notice n. The noise grows only with the root of N, and with the root of n. The ratio, called the **signal-to-noise ratio**, is

$$\frac{N/2}\sigma = \sqrt{\frac N{2(n-1)}}$$

So for large numbers it depends only on **n/N, the number of pictures per person**. This explains why the paper gives its result as "0.15 N" and not as a fixed number.

(e) The central limit theorem, lesson 14.10. The summands are 9 · 50 = **450 signs**. That looks like very many. Remember this number, for in Problem 11 we shall doubt it.

**Check.** We have stored 10 random pictures 6,000 times and looked at the six million commands. Counted in the right direction, their mean is 49.5 and their standard deviation 21.6 ✓. The little that is too much comes from K, which varies too.

**Answer:** (a) (n − 1)K signs, each with variance 1. (b) 14.1, 21.2, 26.5. (c) Eq. 3. (d) √(N/(2(n − 1))); it depends on n/N. (e) Central limit theorem; 450.

</details>

**9.** Now the number of the paper, equation (10). "The probability of an error in a single particular bit of a particular memory will be"

$$P = \frac1{\sqrt{2\pi\sigma^2}}\int_{N/2}^\infty e^{-x^2/2\sigma^2}\,dx$$

"For the case n = 10, N = 100, P = 0.0091, the probability that a state had no errors in its 100 bits should be about $$e^{-0.91} \approx 0.40$$."

- (a) Which event is this integral? Turn it into an area under the bell curve with standard deviation 1.
- (b) Calculate P for n = 5, 10 and 15. Use the table. Do you get exactly 0.0091?
- (c) How does 0.40 come about? Which two steps are hidden in "should be about"? What has been assumed about the 100 lanterns?
- (d) Fill in the same line for n = 5 and n = 15: how many wrong lanterns does one expect, and what is the chance of none?
- (e) What does 0.0091 say in plain words? Somebody says: "One per cent error, so 99 per cent of the pictures are remembered." What do you answer?

| z | area beyond z | z | area beyond z |
| --- | --- | --- | --- |
| 1.8 | 0.0359 | 2.5 | 0.0062 |
| 1.9 | 0.0287 | 2.7 | 0.0035 |
| 2.0 | 0.0228 | 3.0 | 0.00135 |
| 2.2 | 0.0139 | 3.3 | 0.00048 |
| 2.3 | 0.0107 | 3.5 | 0.00023 |
| 2.4 | 0.0082 | 3.6 | 0.00016 |

<details class="check" markdown="1">
<summary>A hint</summary>

**What is the mean, and what is the scatter?** The command for a lantern is ±50 plus noise. It is wrong if the noise is larger than 50 and points in the wrong direction. By how many standard deviations is that?

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A person who should be dark has $$H_i = -N/2 + \text{noise}$$. The command is wrong if the noise is above N/2. (For a lit person it is the mirror image.) With x = σu it becomes the area beyond

$$z = \frac{N/2}\sigma = \sqrt{\frac N{2(n-1)}}$$

{% include figure.html name="hf-bell" caption="The noise for 5, 10 and 15 pictures. The command is wrong only to the right of 50." %}

(b)

| n | σ | z | P |
| --- | --- | --- | --- |
| 5 | 14.1 | 3.54 | 0.0002 |
| 10 | 21.2 | 2.36 | 0.0092 |
| 15 | 26.5 | 1.89 | 0.029 |

For n = 10 the table gives 0.0107 − 0.57 · 0.0025 = 0.0093 between 2.3 and 2.4. A machine gives **0.00921** for z = 2.3570 and **0.00914** for z = 2.36. So the author has probably rounded z to 2.36 and looked it up. *You have reproduced 0.0091, and you even have a good guess how it was made.*

(c) First: no error at 100 places has the chance $$(1-P)^{100}$$, **if the 100 lanterns are independent of each other**. Second: $$(1-P)^{100} \approx e^{-100P}$$ for small P (lesson 11.5). The numbers are 0.396 and 0.398, so the second step is harmless. The first has not been justified with a single word.

(d)

| n | mean wrong | none |
| --- | --- | --- |
| 5 | 0.02 | 0.98 |
| 10 | 0.92 | 0.40 |
| 15 | 2.9 | 0.05 |

For n = 5 this agrees with the text: "the assigned memory states are almost always stable".

(e) It says: of all lanterns of all pictures, about one in 110 gets a wrong command. A picture has 100 lanterns, so on average almost one per picture. *A picture is only as good as its worst lantern.* Not 99 per cent are without error, but, if the assumption in (c) is right, 40.

**Check.** For n = 10 the mean of the wrong lanterns, 0.92, and the chance of none belong together: $$e^{-0.92} = 0.40$$ ✓ (Poisson, lesson 14.3).

**Answer:** (a) The area beyond z = √(N/(2(n − 1))). (b) 0.0002, 0.0092, 0.029; the author took z = 2.36. (c) Independence, then the exponential. (d) 0.02 and 0.98; 2.9 and 0.05. (e) One wrong command in 110, so almost one per picture.

</details>

*Write in the notebook:* "checked: 0.0091 and 0.40. Assumed: the 100 lanterns err independently of each other. No reason given."

Before you go on, let the wind blow over a hundred lanterns. The first picture is an H, so that you see what happens. The others are random.

{% include viz.html type="function-plot" family="lanterns" caption="A hill with a hundred people. Rings mark the lanterns that are wrong at the moment. On the right the number of wrong lanterns after each round, in which everybody has looked once." %}

*Try it:* begin with 5 pictures and 25 lanterns changed by the wind, and let the rounds go by one at a time. Then set the wind to 0 and raise the number of pictures. With 10 all stays quiet. With 15 nobody has touched the lanterns either, the H stands there without an error, and still it falls apart. Watch how it happens: first 2 lanterns are wrong, then 5, then 10, then 20. *Whoever has a wrong command pulls others along.*

## Part 4: Six instead of four

**10.** Figure 2 of the paper shows what came out in the experiment. A picture was put on the hill, everybody looked again and again until nothing changed any more, and then the wrong lanterns were counted.

{% include figure.html name="hf-print" caption="Two of the three panels of Figure 2, redrawn by us from the print, with the number of wrong lanterns to the right." %}

We have laid a ruler on an enlarged print. These are the heights of the bars, in millimetres. All other bars are empty.

| Wrong lanterns | n = 10 | n = 15 |
| --- | --- | --- |
| 0 | 26.0 | 19.1 |
| 1 | 3.5 | 3.2 |
| 2 | 1.6 | 5.7 |
| 3 | 0.8 | 3.2 |
| 5 | 0.4 | 1.7 |
| 6 | 0 | 1.5 |
| 10 to 19 | 0.5 | 7.3 |
| 20 to 29 | 1.4 | 19.2 |
| 30 to 39 | 2.1 | 14.4 |
| 40 to 49 | 2.5 | 3.3 |
| more than 49 | 2.1 | 0 |

- (a) The two panels have different scales. Find the probabilities without using the numbers on the axis. What is the chance of no error for n = 10, and does it agree with the text?
- (b) In the panel for n = 10 the label 0.5 stands at a height of 21.2 mm and the label 0.2 at 11.2 mm. What do you say?
- (c) How many pictures did the author try? Hint of the page, free of charge: for n = 10 each hill holds ten pictures, and each picture is one trial. Look at the smallest bars.
- (d) P in Problem 9 speaks only of the *first look*. The experiment waited until the end. Why may one still compare the chance of *no* error? Is the difference between 0.40 and your number just bad luck?
- (e) "For n = 15, about half of the nominally remembered states evolved to stable states with less than 5 errors, but the rest evolved to states quite different from the starting points." What does the figure say? And what would you have expected from Problem 9, where 2.9 wrong lanterns came out?

<details class="check" markdown="1">
<summary>First hint</summary>

**What must it add up to?** Every picture ends somewhere. So all bars of a panel together are 1. This gives you the scale, and nobody can have drawn it wrongly.

</details>

<details class="check" markdown="1">
<summary>Second hint</summary>

**What must it add up to?** If M pictures were tried, every bar is a whole number of M-ths, and the whole numbers add up to M. For n = 10 try M = 10, 20, 30 and so on.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The bars for n = 10 add up to 40.9 mm, those for n = 15 to 78.6 mm. So the chance of no error is 26.0/40.9 = **0.64** for n = 10 and 19.1/78.6 = 0.24 for n = 15. The text says "0.6" ✓.

(b) With 40.9 mm for 1, the height 21.2 mm means 0.52, and that fits to 0.5. (The labels stand a little too high everywhere.) But 11.2 mm is **0.27** and not 0.2. The label is in the wrong place. It should stand 3 mm lower. *Who reads the small bars with this label gets all of them too small.* The sum of the bars is the better ruler.

(c) 100 times the shares for n = 10: 63.6, 8.6, 3.9, 2.0, 1.0, 1.2, 3.4, 5.1, 6.1, 5.1. These are whole numbers, as well as one can measure: 64, 9, 4, 2, 1, 1, 3, 5, 6, 5, and they add up to **100**. So it was probably ten hills with ten pictures each. (Only probably. One picture is a step of 0.4 mm here, and 110 or 140 pictures fit the ruler just as well. The *shares* are the same in each case.) For n = 15 one picture is a step of 1.7 mm, and the case is clear. With 45: 10.9, 1.8, 3.3, 1.8, 1.0, 0.9, 4.2, 11.0, 8.2, 1.9, so 11, 2, 3, 2, 1, 1, 4, 11, 8, 2, together **45**. That is three hills with fifteen pictures. The paper does not mention these numbers anywhere. We have measured them, and the 100 goes into the notebook with a question mark.

(d) Whoever has no wrong command at the first look, has none later, because nothing changes. And whoever has one leaves the picture, loses energy, and *can never come back* (Problem 5). So "no error at the end" and "no error at the first look" are the same event.

If the 100 pictures were independent and the chance 0.40, the scatter would be $$\sqrt{0.4 \cdot 0.6/100} = 0.049$$. The 64 lies almost five of these above. Ten pictures on the same cards are not quite independent, which makes the scatter larger. In our repetition ten hills scatter by 0.07. Even so it would be 3.4 of them. **This is hardly bad luck.** We have repeated the experiment with 60,000 pictures, and the result was **0.605**. *So the paper's experiment is right, and the paper's formula is not.*

(e) Less than 5 errors: 11 + 2 + 3 + 2 = 18 of 45, so **0.40**. "About half" is a friendly reading, but with 45 pictures 0.40 has an error of chance of at least 0.07. From Problem 9 one would expect 2.9 wrong lanterns, and then less than 5 would be the rule: with the Poisson law 83 per cent. In truth 25 of the 45, more than half, end ten or more lanterns away, and most of these 20 or 30. **The first wrong lanterns pull others along.** The formula knows only the first look. In our repetition with n = 15 there are 2.9 wrong commands at the start. After one round 6 lanterns are wrong, after two rounds 13, after three 18, and at the end 28.

**Check.** Add up your own whole numbers for n = 10: 64 + 9 + 4 + 2 + 1 = 80 with few errors, 1 + 3 + 5 + 6 + 5 = 20 with ten or more ✓.

**Answer:** (a) 0.64, which fits "0.6"; 0.24 for n = 15. (b) The label 0.2 stands at 0.27. (c) 100 and 45. (d) Because E falls, a left picture never returns; not bad luck. (e) 0.40; the formula would have promised 83 per cent, because it does not know that errors pull others along.

</details>

Here is our repetition next to the print, in per cent. We have taken 60,000 pictures with n = 10 and 37,500 with n = 15.

| Wrong | n = 10, print | ours | n = 15, print | ours |
| --- | --- | --- | --- | --- |
| 0 | 64 | 60.5 | 24 | 15 |
| 1 to 9 | 16 | 14.4 | 20 | 17 |
| 10 to 39 | 9 | 14.4 | 51 | 35 |
| 40 or more | 11 | 10.7 | 4 | 34 |

For n = 10 everything fits. For n = 15 the last line does not: 2 of 45 pictures in the print, a third of all pictures here. In our repetition three hills together show so few only 3 times in 1,000. We do not know the reason. If one stops us after three rounds instead of waiting for the end, only 8 per cent are that far away. So perhaps the computer of 1981 was stopped too early. *This is a guess, and it goes into the column "open".*

**11.** *Why 0.6?* You have three assumptions on your list: the noise is a bell curve, K is 50, and the 100 lanterns err independently. Look at the last one.

- (a) Write down the noise for two different lanterns i and i' of the same picture. Which parts are different, and which are the same?
- (b) Now hold one picture fixed. Its nine overlaps $$m_s$$ are then nine fixed numbers. How large is the scatter of the noise from lantern to lantern in this picture? Call it the picture's own σ.
- (c) We have taken 100,000 pictures with n = 10 and sorted them by their own σ into three equal heaps. This is what we have counted at the first look, first the share of pictures without a wrong command, then the mean number of wrong commands:

| Heap | own σ | none wrong | mean |
| --- | --- | --- | --- |
| calm | 15.4 | 93% | 0.08 |
| middle | 20.4 | 64% | 0.55 |
| stormy | 26.3 | 24% | 1.95 |

Calculate P and $$e^{-100P}$$ for each heap, and take the mean of the three. What do you get instead of 0.40?

- (d) Take the mean of your three values of 100P and put it into $$e^{-x}$$. Why must the mean of the three chances be larger than that? Which lesson says so? Does the same reason also prove that it must be larger than 0.40?
- (e) Explain it to Ragna without a formula, with a dough that has on average one raisin in each roll.

<details class="check" markdown="1">
<summary>First hint</summary>

**What do they share?** Look at equation (3) once more. Which part of the noise carries the letter i, and which part does not?

</details>

<details class="check" markdown="1">
<summary>Second hint</summary>

**What is the mean, and what is the scatter?** In (b) the overlaps are now fixed numbers, and only the signs in front of them are coins. What is the variance of ±3 ± 7 ± 5?

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a)

$$\begin{aligned} & \text{noise}_i = \sum_{s \ne s'} (2V_i^s - 1)\,m_s \\[4pt] & \text{noise}_{i'} = \sum_{s \ne s'} (2V_{i'}^s - 1)\,m_s \end{aligned}$$

The signs in front are different, and they are independent coins. **But the nine overlaps are the same nine numbers for all hundred lanterns.** They carry no i. If another picture happens to agree well with the standing one, then *everybody* on the hill hears it loudly.

(b) The signs are coins with variance 1, so the variances $$m_s^2$$ add up:

$$\sigma_{\text{own}} = \sqrt{\textstyle\sum_{s \ne s'} m_s^2}$$

On average over all pictures $$m_s^2$$ is N/2, and then this is the σ of the paper. But a single picture has only nine overlaps, and a sum of nine squares varies a lot.

(c) The calm heap: z = 50/15.4 = 3.25, P = 0.0006, $$e^{-0.06}$$ = 0.94. The middle one: z = 2.45, P = 0.0071, $$e^{-0.71}$$ = 0.49. The stormy one: z = 1.90, P = 0.0286, $$e^{-2.86}$$ = 0.06. The mean is (0.94 + 0.49 + 0.06)/3 = **0.50**.

So half of the way from 0.40 to 0.60 is explained by this alone. The other half comes in Problem 12.

(d) The three values of 100P are 0.06, 0.71 and 2.86. Their mean is 1.21, and $$e^{-1.21} = 0.30$$. The chance of no error, as a function of the number of wrong lanterns that one expects, is $$e^{-x}$$, a curve bent upwards. The mean of the values on such a curve is larger than the value at the mean: 0.50 against 0.30. **Jensen's inequality, lesson 9.10.** Whenever a chance of "no error" is calculated from a mean *number of errors* while this number itself varies, the true chance is *larger*.

For the 0.40 this reason is not enough. It was calculated from a mean σ, and that is something else. P grows faster and faster with σ, so the stormy heap lifts the mean number of errors from 0.92 to 1.21. This pushes the chance of none down, the lumps push it up, and here the lumps win. *That is no law.* With n = 5 the three heaps have the σ 8.4, 13.0 and 18.9, and the same calculation gives 0.89, less than the 0.98 at the mean σ.

(e) If the raisins are stirred in well, each roll gets one on average, some two or three, and 37 of 100 none. If the raisins stick together in lumps, some rolls get five, and *more* rolls get none. The number of raisins is the same. **Errors that come in lumps spare more pictures, and hit the others harder.** On a calm hill nearly everything is remembered, on a stormy one nearly nothing.

{% include figure.html name="hf-lumps" caption="Wrong commands per picture for 10 pictures. Dots: what independent lanterns would give. Bars: what we have counted." %}

**Check.** The means of the table are (0.08 + 0.55 + 1.95)/3 = 0.86, and the shares (93 + 64 + 24)/3 = 60 per cent. With 0.86 independent errors it would be $$e^{-0.86} = 0.42$$. *So the number of errors is about as the paper says, and only their distribution over the pictures is different* ✓.

**Answer:** (a) Different signs, the same nine overlaps. (b) √Σm². (c) 0.94, 0.49, 0.06; mean 0.50. (d) Jensen: $$e^{-x}$$ is bent upwards. (e) Lumps: same number, more rolls without any.

</details>

*Write in the notebook:* "0.40 is wrong because the 100 lanterns share nine numbers. Errors come in lumps."

**12.** *The other half.* Let K = 50 lanterns be lit, and take two pictures as they lie in such heaps, a calm one and a stormy one. Their nine overlaps are

- the first: 4, −6, 2, 8, −4, 0, 6, −2, 6,
- the second: −12, 10, 4, −8, 14, 6, −10, 2, 8.

- (a) What is the largest noise that anybody on the first hill can get? Can there be a wrong command at all? (Use the exact formulas of Problem 7 (c).) What does the bell curve say?
- (b) Make a rule out of it: under which condition is a picture safe *for certain*?
- (c) On the second hill, how many of the $$2^9 = 512$$ rows of signs give a noise above 50? Count them. Compare with the bell curve.
- (d) In Problem 8 we have counted 450 summands and trusted the central limit theorem. What was wrong with that?
- (e) Can you now say in which direction 0.50 must be corrected?

<details class="check" markdown="1">
<summary>A hint</summary>

**What happens in the smallest case?** The largest noise arises when all nine signs point in the same direction. For (c) begin with this largest value, and ask how much you may lose. Turning the sign of an overlap costs twice its size.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The sizes add up to 4 + 6 + 2 + 8 + 4 + 0 + 6 + 2 + 6 = 38. **More than 38 is impossible.** A person who should be dark sees at most −50 + 38 = −12, still below zero. A person who should be lit sees at least K − n − 38 = 40 − 38 = 2, still above zero. So **nobody can get a wrong command**, whatever the coins have said. The bell curve with this picture's own σ, √212 = 14.6, gives z = 3.4 and P = 0.0003. It allows a small error where there can be none.

(b) A picture is safe for certain if

$$\sum_{s \ne s'} \lvert m_s\rvert < K - n$$

This is no estimate. It is a proof for one hill. In our 100,000 pictures the condition held for 23 of 100, and *not a single one* of these 23,000 had a wrong command.

(c) All signs in the right direction give 74. The noise is above 50 if the turned overlaps together have a size below 12, because 74 − 2 · 12 = 50. Since all are even: at most 10. From the sizes 12, 10, 4, 8, 14, 6, 10, 2, 8 one can take: nothing; one of 2, 4, 6, 8, 8, 10, 10; or two of them, 2 + 4, 2 + 6, 2 + 8, 2 + 8, 4 + 6. That is 1 + 7 + 5 = **13 rows**. The chance is 13/512 = **0.025**. The bell curve with σ = √724 = 26.9 gives z = 1.86 and 0.032.

{% include figure.html name="hf-nine" caption="All 512 sums that the nine overlaps of the second picture can give. Only 13 of them are above 50. The curve is the bell with the same scatter." %}

(d) The 450 signs are independent, if one takes *all possible pictures* together. But for the lanterns of one picture only nine coins are thrown, one for each other picture. And nine summands make a bell only in the middle. **In the tail they fall short, because there is a largest value.** The central limit theorem speaks about the middle, and P lives in the tail (lesson 14.9).

(e) **Upwards.** On calm hills an impossible error is counted, on stormy hills the error is too large. Without these two mistakes 0.50 rises, and the counted value is 0.605. So both halves are found.

**Check.** For the first hill the exact formula for a lit person needs K − n, not K. With 50 one would have more room than there really is: 12 instead of 2. The strict condition decides correctly ✓.

**Answer:** (a) 38; no wrong command is possible; the bell says 0.0003. (b) If the sizes of all overlaps add up to less than K − n. (c) 13 of 512, so 0.025, against 0.032. (d) For one picture only nine coins count, and in the tail nine are not enough. (e) Upwards.

</details>

*Write in the notebook:* "checked: 0.6 is right. Reason: nine shared overlaps (0.40 to 0.50), and nine coins are no bell in the tail (0.50 to 0.60)."

**13.** *A claim about all large N.* The paper writes: "The experimental results of half the memories being well retained at n = 0.15 N and the rest badly retained is expected to be true for all large N."

- (a) Let n = N/10, so ten pictures for 100 people, a hundred for 1,000, a thousand for 10,000. Calculate z, P, the expected number of wrong commands per picture, and the chance of none.
- (b) What does "remembered" mean, then, if it is to hold for all large N?
- (c) Now demand that the chance of none stays at 0.40, so that about 0.92 wrong commands per picture are allowed. For which z does P become 0.92/N? For N = 1,000 it is z = 3.11, and for N = 10,000 it is z = 3.74. How many pictures can be stored? What share of N is that?
- (d) In 1987 four authors proved that for "most" pictures to come back *exactly*, one may store about N/(2 ln N) pictures, if one uses the better rule from the next part, which is worth a factor of 2. Does this fit to your numbers?

<details class="check" markdown="1">
<summary>A hint</summary>

**What changes if I turn one screw?** The screw is N, with n/N fixed. Which of the numbers depends only on n/N, and which also on N itself? A picture with ten thousand lanterns has ten thousand chances to go wrong.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a)

| N | P | wrong | none |
| --- | --- | --- | --- |
| 100 | 0.0092 | 0.92 | 0.40 |
| 1,000 | 0.0123 | 12 | 0.000005 |
| 10,000 | 0.0126 | 126 | 0 |

z hardly changes, from 2.36 to 2.25 and 2.24, since it depends only on n/N. But the number of lanterns grows, and with it the number of errors. **For a large hill no picture is without error.** (The lumps of Problem 11 do not save it: with many overlaps all pictures have nearly the same own σ.)

(b) "Nearly": only a small *share* of the lanterns is wrong, for instance about 1 per cent. In the sense "exactly recallable", as the paper says for n = 5, the sentence cannot be true for all large N. **The same word had two meanings, and with N = 100 one could not see the difference.**

And is it true in the sense "nearly"? The table cannot tell you, because it knows only the first look, and wrong lanterns pull others along (Problem 10). So we have let hills with 1,000 people come to rest, with the rule of this part. With 60 pictures on the cards, 94 per cent of them end with less than 5 per cent of the lanterns wrong. With 100 pictures it is only 9 per cent of them. And with 150 pictures, so n = 0.15 N, it was *not a single one* of the 2,000 that we tried. **With this rule 0.15 N does not hold for large hills in the sense "nearly" either.** The border lies lower, and the end of the page says where.

(c) From z = √(N/(2(n − 1))) follows n = 1 + N/(2z²). For 1,000: 1 + 1,000/19.3 = **53**, that is 5.3 per cent. For 10,000: 1 + 10,000/28 = **358**, 3.6 per cent. For 100 it was 10 per cent. *The hill remembers more and more pictures, but each person contributes less and less.*

(d) For the rule of the paper it would be half of that, N/(4 ln N). For N = 10,000 with ln N = 9.21 this is **271**, against our 358. For 1,000 it is 36 against 53. The right size, and both fall in the same way. The formula is a limit for very large N, and it demands that the number of errors goes to 0 and does not stay at 0.92. So it must be smaller ✓. Where does the logarithm come from? The tail falls about like $$e^{-z^2/2}$$, and this must be about 1/N, so z² is about 2 ln N.

**Check.** Put n = 358 back in: z = √(10,000/714) = 3.74 ✓.

**Answer:** (a) The table: 0.92, 12, 126 errors. (b) Nearly, up to a small share. (c) 53 and 358, so 5.3 and 3.6 per cent. (d) Yes: 36 and 271, the same size and the same fall.

</details>

*Write in the notebook:* "0.15 N for all large N: not 'exactly', and with this rule not 'nearly' either. Always ask what 'remembered' means, and whether it means the first look or the end."

## Part 5: Turning the screws

The second half of the paper consists of short reports: we changed this, and then that happened. Each contains a factor. With your signal and your noise you can calculate every one of them in a few lines. From now on you get less help.

**14.** *A better rule.* "The information storage at a given level of accuracy can be increased by a factor of 2 by a judicious choice of individual neuron thresholds." This is equivalent, says the paper, to using signs $$\mu_i = \pm1$$ in place of $$V_i = 0$$ or 1, with the same cards and with the threshold 0.

- (a) On the hill with signs a dark lantern counts as −1 and no longer as 0. Calculate signal, noise and z.
- (b) Where is the factor of 2? How many pictures may be stored if P is to stay as for n = 10 in the old rule?
- (c) Which thresholds $$U_i$$ make the old rule equal to the new one? So what must be written on each card in addition?
- (d) Calculate P and the chance of no error for n = 10, 15 and 19. In our repetition we counted 0.965, 0.72 and 0.46.
- (e) For n = 19 the formula says 0.40 and the count 0.46. With the old rule and n = 10 it was 0.40 and 0.605, though z is the same. Why is the formula better now?

<details class="check" markdown="1">
<summary>A hint</summary>

**What changes if I turn one screw?** Go through Problems 7 and 8 once more and change only what must be changed. How many lanterns speak now? For (c) write μ = 2V − 1 into the new rule and bring everything without V to the other side. For (e): **what do they share?**

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Now all N lanterns speak, not only the K lit ones. Signal: N − 1, about **N**. Noise: (n − 1)N signs, so $$\sigma = \sqrt{(n-1)N}$$. And

$$z = \sqrt{\frac N{n-1}}$$

The signal has doubled, and the noise has grown only by √2.

(b) Before it was √(N/(2(n − 1))). For the same z, n − 1 may be **twice as large**. For n = 10 it was 9, now it may be 18, so **n = 19**.

(c) $$\sum_j T_{ij}(2V_j - 1) > 0$$ means $$\sum_j T_{ij}V_j > \tfrac12\sum_j T_{ij}$$. So

$$U_i = \tfrac12\sum_j T_{ij}$$

Each card needs **one more number: half the sum of all its entries.** That is the "judicious choice". It says how much light one would see on average if the hill were lit at random.

(d)

| n | z | P | none | counted |
| --- | --- | --- | --- | --- |
| 10 | 3.33 | 0.0004 | 0.96 | 0.965 |
| 15 | 2.67 | 0.0038 | 0.69 | 0.72 |
| 19 | 2.36 | 0.0092 | 0.40 | 0.46 |

(e) The hundred lanterns now share **18 overlaps instead of nine**. A sum of 18 squares varies less, compared with its mean, than a sum of nine. So there are fewer calm and fewer stormy pictures, and 18 coins make a better bell. *This is a test of our explanation from Part 4: it had to come out like this, and it does.* For large N and n the formula of the paper becomes right.

**Check.** On average a card has as many plus as minus entries, so $$U_i$$ is 0 on average. The thresholds only remove an accident of each single card ✓.

**Answer:** (a) N, √((n − 1)N), z = √(N/(n − 1)). (b) n − 1 doubles; n = 19. (c) Half the sum of the card. (d) 0.96, 0.69, 0.40. (e) 18 shared numbers instead of nine, so fewer lumps.

</details>

**15.** *Coarse cards.* "The model was studied by using a 'clipped' $$T_{ij}$$, replacing $$T_{ij}$$ in Eq. 3 by ±1, the algebraic sign of $$T_{ij}$$." So each card only says friend or foe, without a number. "The signal-to-noise ratio … is reduced by a factor of $$(2/\pi)^{1/2}$$ compared with the unclipped case. For a fixed error probability, the number of memories must be reduced by 2/π."

- (a) One picture s' has contributed ±1 to an entry, and the other n − 1 together a random number R with mean 0 and variance n − 1. How likely is it that the sign of the entry agrees with the contribution of s'? Treat R as a bell curve and assume that n is large.
- (b) Calculate signal, noise and their ratio for the clipped cards. Do you find $$\sqrt{2/\pi}$$?
- (c) "Experimentally, for N = 100, n = 9, the level of errors was similar to that for the ordinary algorithm at n = 12." What does the formula say?
- (d) With nine pictures an entry could be any odd number from −9 to 9, and now it is only a sign. Why does so little get lost?

<details class="check" markdown="1">
<summary>First hint</summary>

**What happens in the smallest case?** Look at a single entry. The picture says +1. The sign comes out wrong only if R is below −1. How much of the bell lies between −1 and 0, if the bell is wide?

</details>

<details class="check" markdown="1">
<summary>Second hint</summary>

**What is the mean, and what is the scatter?** If something is right with the chance ½ + δ and wrong with ½ − δ, the mean of ±1 is 2δ. This is what one entry contributes to the signal.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let the contribution be +1. The entry is positive if R > −1. That is one half plus the area between −1 and 0. The bell with variance n − 1 has the height $$1/\sqrt{2\pi(n-1)}$$ in the middle, and the strip is 1 wide. So the chance is

$$\tfrac12 + \delta, \quad \delta \approx \frac1{\sqrt{2\pi(n-1)}}$$

For n = 10 this is 0.63. *Each single entry hardly knows the picture.* The hundred together do.

(b) Signal: the N/2 lit lanterns each contribute 2δ on average, together Nδ. Noise: each contributes ±1, variance about 1, together √(N/2). The ratio:

$$\frac{N\delta}{\sqrt{N/2}} = \sqrt{2N}\,\delta = \sqrt{\frac N{\pi(n-1)}}$$

Before it was √(N/(2(n − 1))). The quotient of the two is $$\sqrt{2/\pi} = 0.80$$ ✓. And because z depends on the root of n − 1, n − 1 must fall to the share 2/π = 0.64.

(c) From n − 1 = 11 one would have to go down to 7, so to **n = 8**. The other way round: clipped n = 9 belongs to 1 + 8/0.64 = 13.6. In our repetition clipped cards with n = 9 were like whole cards with n = 13. The paper says 12. *"Similar" is an honest word here*, and with few hills nobody can tell 12 from 13.

(d) An entry consists almost only of noise from the other pictures. A number that is mostly noise need not be written down precisely. The noise from rounding is small beside the noise that is there anyway.

**Check.** For n = 2 the formula in (a) would give δ = 0.40, and in truth the entry is 2, 0 or −2: with one half the sign is right, with the other half there is no sign at all. The formula is for large n ✓. And for even n an entry can be 0. The paper does not say what its sign is then.

**Answer:** (a) ½ + 1/√(2π(n − 1)). (b) Yes: √(N/(π(n − 1))) against √(N/(2(n − 1))). (c) n = 8 instead of 9, or 13.6 instead of 12. (d) The entries are mostly noise.

</details>

**16.** *Torn cards.* "Simulations were carried out with only one ij connection: if $$T_{ij} \ne 0$$, $$T_{ji} = 0$$. The probability of making errors increased, but the algorithm continued to generate stable minima. A Gaussian noise description of the error rate shows that the signal-to-noise ratio for given n and N should be decreased by the factor $$1/\sqrt2$$ … This same analysis shows that the system generally fails in a 'soft' fashion, with signal-to-noise ratio and error rate increasing slowly as more synapses fail."

- (a) Of each pair of entries one is deleted, by a coin. Find the factor.
- (b) Now let a share f of all entries be lost at random. Which factor is it then?
- (c) With n = 5 everything is safe on the whole hill: P = 0.0002. What is P with one-way cards? In our repetition it was 0.0067.
- (d) How large may f become with n = 5 until the hill is as bad as an undamaged one with n = 10?
- (e) In the last sentence of the quotation a word is wrong. Which?
- (f) Which proof from Part 2 is no longer valid for one-way cards? What does the paper say about that?

<details class="check" markdown="1">
<summary>A hint</summary>

**What changes if I turn one screw?** Each entry is still there with the chance 1 − f. How do signal and noise change if one simply takes fewer lanterns into the sum?

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Every person sees only half of the lit lanterns, about N/4. The signal is halved. The noise consists of half as many signs, so it falls to 1/√2. The ratio: ½ divided by 1/√2 is **1/√2** ✓.

(b) Signal times (1 − f), noise times √(1 − f), ratio times **√(1 − f)**.

(c) z = 3.54/√2 = 2.5, so **P = 0.0062**. The count was 0.0067 ✓. Thirty times more errors than before, and still less than one per picture.

(d) z² is N(1 − f)/(2(n − 1)). For n = 5 and f it must be as large as for n = 10 without loss: (1 − f)/4 = 1/9, so 1 − f = 4/9. **Five of nine entries may be lost, 56 per cent.**

(e) "Signal-to-noise ratio and error rate *increasing*": the error rate increases, but **the signal-to-noise ratio decreases**, as the sentence before says. A slip of the pen. Everybody who only skims agrees with a nod.

(f) The proof that E falls (Problem 5) needs $$T_{ij} = T_{ji}$$. Without it one only knows that E falls *on average* (Problem 6). "The algorithm continued to generate stable minima" is therefore an **observation**, and no theorem.

**Check.** f = ½ in (b) gives (a) ✓. And f = 1 gives z = 0 and P = ½: without cards everybody guesses ✓.

**Answer:** (a) ½ against 1/√2. (b) √(1 − f). (c) 0.0062. (d) 56 per cent. (e) The signal-to-noise ratio decreases. (f) The falling energy; it is only observed.

</details>

*Write in the notebook:* "checked: factors 2, √(2/π), 1/√2, all with signal and noise alone. Slip: ratio 'increasing'."

**17.** *How much is in the cards?* With the rule of Problem 14 and clipped cards, "both analysis and modeling showed that the maximal information stored for N = 100 occurred at about n = 13. Some errors were present, and the Shannon information stored corresponded to about N(N/8) bits." Before that the paper says: "Only N(N/2) bits of information can possibly be stored in this symmetric matrix."

- (a) Where does N(N/2) come from?
- (b) Calculate P for n = 13 with both changes together.
- (c) A lantern that is wrong with the chance P tells you only 1 − h(P) bits, with $$h(P) = -P\log_2P - (1-P)\log_2(1-P)$$ (lesson 14.16). How many bits do the 13 pictures hold? Compare with N(N/8).
- (d) Is there really a maximum at 13? Do the same for n = 15 and n = 20. What do you conclude about the word "analysis"?

<details class="check" markdown="1">
<summary>A hint</summary>

**What must it add up to?** Count the entries that can be chosen freely. For (d) remember what Problem 10 (e) taught about the first look and the end.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) There are N(N − 1)/2 pairs, and each has one sign, so one bit: 4,950. For large N this is N · N/2.

(b)

$$z = \sqrt{\frac{100}{12}} \cdot \sqrt{\frac2\pi} = 2.303$$

and **P = 0.0106**.

(c) h(0.0106) = 0.0106 · 6.56 + 0.9894 · 0.0154 = 0.085. So each lantern holds 0.915 bits, and all 1,300 together **1,190 bits**. N(N/8) = 1,250. It fits "about" ✓. That is a quarter of what the signs could hold at most.

(d) For n = 15: z = 2.132, P = 0.0165, h = 0.121, together 1,318 bits. For n = 20: z = 1.830, P = 0.0336, h = 0.212, together 1,576 bits. **It keeps rising.** So at the first look there is no maximum at 13.

But the first look is not the end. We have let the hills come to rest and counted the bits of each picture: 863 for n = 9, 997 for 11, **1,012 for 13, 1,048 for 15** and 937 for 17. *There is the maximum, flat, somewhere between 13 and 15.* Beyond 15 the avalanches cost more than the additional pictures bring. (We have taken only odd n. With an even n an entry can be 0, and the paper does not say which sign it gets then.) So "modeling" is confirmed. Which "analysis" shows a maximum at 13, the paper does not say, and we have not found one that does with our tools. This belongs into the column "open".

**Check.** At P = ½ a lantern tells nothing: h = 1 ✓. At P = 0 it tells one bit ✓.

**Answer:** (a) One sign for each pair. (b) 0.0106. (c) 1,190 bits, against 1,250. (d) Not at the first look: 1,318 and 1,576; only after the hill has come to rest.

</details>

## Part 6: Where does a start end?

**18.** Now nobody puts a picture on the hill. The paper takes N = 30 people and n = 5 pictures and lets a coin light the lanterns. "Therefore, the matrices had 10 nominal stable states. Approximately 85% of the trials ended in assigned memories, and 10% ended in stable states of no obvious meaning." The missing 5% "landed in stable states very near assigned memories". Then it changes known pictures a little: "For distance ≤ 5, the nearest state was reached more than 90% of the time. Beyond that distance, the probability fell off smoothly, dropping to a level of 0.2 (2 times random chance) for a distance of 12."

- (a) Why 10 and not 5? What is "random chance"?
- (b) How many of the $$2^{30}$$ states have at most distance 5 from a given picture? What share of all states is that for ten pictures?
- (c) How far away is a random start from the nearest of the ten? One calculates that it is at most 10 with the chance 0.41 and at most 11 with the chance 0.67. What does this say about the 85 per cent and the 0.2? Do they contradict each other?
- (d) We have repeated it with 600 different hills. On average 58 per cent of the random starts ended in one of the ten pictures with the rule of Problem 14, and 45 per cent with the old rule. But the hills differ very much: with the first of these rules one hill in 20 has less than 23 per cent, and one in 20 more than 83 per cent. What do you say about the 85 per cent of the paper?

<details class="check" markdown="1">
<summary>A hint</summary>

**What kind of thing is it?** "The nearest state was reached" and "ended in one of the ten" are two different events. For (b) you choose the places at which the state differs: none, one, two and so on up to five.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Five pictures and their five negatives (Problem 2 (e)). Whoever ends in one of ten without any reason hits a certain one with the chance **0.1**. That is "random chance", and 0.2 is twice that.

(b)

$$\sum_{k=0}^5 \binom{30}k = 174{,}437$$

Of the $$2^{30} = 1{,}073{,}741{,}824$$ states, ten such balls are **0.16 per cent**. *The region in which the memory works well is tiny.* Space with many dimensions is almost everywhere far away from everything.

(c) A typical random start is **about 11 lanterns away** from the nearest picture. At this distance the nearest one attracts it only with a chance of 0.2 to 0.3. The 85 per cent mean *any* of the ten. So there is no contradiction: from far away one mostly does end in one of the pictures, but it is hardly foreseeable in which.

(d) That it can be right for *one* hill or a few, and is **not typical**. The paper says "the matrices", so there were several, but not how many. As with Figure 2, the number of trials is missing. A trial here is a *hill*, not a start. A thousand starts on the same hill are one hill. *Our reproduction: not confirmed. On average it is much less.* Have we only counted more strictly? No. With the rule of Problem 14 another 18 per cent stopped at most 3 lanterns beside one of the ten. That makes 76 or 77 together, and in the paper 85 and 5 make 90.

**Check.** 1 + 30 + 435 + 4,060 + 27,405 + 142,506 = 174,437 ✓.

**Answer:** (a) The negatives count too; 1/10. (b) 174,437; 0.16 per cent. (c) Different events, no contradiction. (d) Possible for some hills, not on average.

</details>

**19.** *Which rule was it?* In Problem 18 we had to try two rules, because the paper has two, and does not always say which one it is using. Sometimes a sentence gives it away. "From the (inessential) symmetry of the algorithm, if (101110…) is an assigned stable state, (010001…) is also stable."

- (a) Prove this sentence for the rule with signs.
- (b) Try to prove it for the rule with 0 and 1. Where does it get stuck?
- (c) Six people, three pictures: 010101, 101001 and 111101. Show with the rule with 0 and 1 that the first picture is at rest, and that person 5 wants to leave its negative.
- (d) "The state 00000… is always stable. For a threshold of 0, this stable state is much higher in energy than the stored memory states and very seldom occurs." Which rule is this?
- (e) How do you write this into a report, without accusing anybody of anything?

<details class="check" markdown="1">
<summary>A hint</summary>

**What changes if I turn one screw?** Exchange light and dark everywhere. In the rule with signs all μ change their sign. What happens to the sum? In the other rule V becomes 1 − V. What happens there?

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

(a) If all signs are turned, then $$\sum_j T_{ij}\mu_j$$ turns its sign too, and so does $$\mu_i$$. "The command agrees with the lantern" remains true for everybody. So **with every state at rest, its negative is at rest.** Always, exactly.

(b)

$$\sum_j T_{ij}(1 - V_j) = \sum_j T_{ij} - H_i$$

One would need the sign of $$-H_i$$. But the sum of the whole card stands in the way. If it is large, the sign can stay the same. **The statement is certain only while the sum of the card is smaller in size than $$H_i$$.** (With the thresholds of Problem 14 (c) exactly this sum is removed.)

(c) The signs of person 5 are −, −, − in the three pictures. The entries on the card are minus the sum of the signs of the others: for person 1 −(−1 + 1 + 1) = −1, for 2, 3 and 4 also −1, for person 6 −3. In the first picture 2, 4 and 6 are lit, and person 5 sees −1 − 1 − 3 = −5: dark, right. The others see −1, 4, −1, 4 and 2 (persons 1, 2, 3, 4, 6), all with the right sign. **At rest.** In the negative 1, 3 and 5 are lit, and person 5 sees −1 − 1 = −2 and **covers the light**, although the negative wants it lit.

(d) The rule with **0 and 1**: if all are dark, everybody sees 0, and nothing changes. With signs, all dark would mean that everybody sees minus the sum of the card, and that can be anything.

(e) For instance: "The paper uses two update rules. The passage on random starts rests on a symmetry that is exact only for the rule with signs, the passage on the state 00000 on one that holds only for the rule with 0 and 1. The text does not name the rule in either place. We have tried both and report both." **One says what stands there, what follows from it, and what one has done.**

**Check.** The sum of the card of person 5 is −1 · 4 − 3 = −7, and −7 = −5 + (−2) ✓, just as (b) says.

**Answer:** (a) Both sides turn their sign. (b) At the sum of the card. (c) −5 is right, −2 is wrong for a lit lantern. (d) 0 and 1. (e) Name both rules, try both, report both.

</details>

*Write in the notebook:* "open: rule for the random starts, number of hills. 85 per cent not confirmed."

## Part 7: Down from the hill

Three cases from other places. Nobody says what they have to do with the paper.

**20.** In a class of 24 everybody uses one of two chat programs, the blue one or the green one. Friendships are mutual, and there are 60 pairs of friends. Every evening one pupil looks at what most of their friends use, and changes to that. (With a tie nothing changes.)

- (a) Will the changing ever stop?
- (b) After how many changes at the latest?
- (c) Will all use the same program in the end?
- (d) What if all 24 look and change on the same evening?
- (e) Three pupils: Ivo wants the same as Runa, Runa wants the same as Carsten, and Carsten wants the opposite of Ivo. What now?

<details class="check" markdown="1">
<summary>A hint</summary>

**What only goes one way?** Do not count the pupils. Count the pairs.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Everybody looks only at a few others, the relation is mutual, and one person changes at a time. That is the hill. So look for the quantity that can only fall. Here it is **the number of pairs of friends who use different programs**, the mixed pairs.

(a) Whoever changes had more friends in the other program than in the present one. After the change these many pairs agree, and the fewer others are mixed. So the number of mixed pairs falls by at least 1. It is a whole number and never below 0. **Yes, it stops**, whoever looks when.

(b) At the beginning at most all 60 pairs are mixed. So after **at most 60 changes**. In fact earlier.

(c) **No.** Two circles of friends with few friendships between them can stay blue and green for ever. Each is content within itself. *A state of rest need not be the best one.* The paper calls it "a least (local) E".

(d) Then the proof is gone. In the smallest case, two friends with different programs, **both change every evening for ever.**

(e) Admiration is not mutual. Carsten wants the opposite of Ivo, Ivo follows Runa, Runa follows Carsten. If all three were content, Ivo = Runa = Carsten, and Carsten would be the opposite of Ivo. This is impossible, so somebody is always discontented, and **it never stops**.

**Check.** A change with a tie would leave the number equal, and then two people could change to and fro for ever. That is why the bracket in the text is needed ✓.

**Answer:** (a) Yes. (b) At most 60. (c) Not necessarily. (d) It can go on for ever. (e) It never comes to rest.

</details>

**21.** On a railway line 40 trains run a day. Over a year 2.5 per cent of them are cancelled, so on average one a day. A newspaper calculates: "With one cancellation a day on average, 37 per cent of the days should be without any. The railway reports 60 per cent. The numbers have been polished."

- (a) How did the newspaper get 37 per cent? What has it assumed?
- (b) Find a harmless explanation, and make a small model with two kinds of days that gives both numbers.
- (c) You need two particular trains in a row, so that the second is a reserve for the first. How often are both cancelled, according to the newspaper's way of calculating, and how often in your model?
- (d) What should one ask the railway before one writes such an article?

<details class="check" markdown="1">
<summary>A hint</summary>

**What do they share?** Forty trains on the same day.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A mean is given, a chance of "none" is calculated from it, and the count is higher. This is 0.40 and 0.6 again.

(a) $$e^{-1} = 0.37$$, or $$(1 - 0.025)^{40} = 0.36$$. Assumed is that **each train is cancelled independently of the others**.

(b) All trains of one day share the same weather, the same line, the same staff. In a storm or during a strike many are cancelled at once. For instance: 80 per cent quiet days with 0.3 cancellations on average, 20 per cent bad days with 3.8. The mean is 0.8 · 0.3 + 0.2 · 3.8 = **1.0**, and the share without any is

$$\begin{aligned} & 0.8\,e^{-0.3} + 0.2\,e^{-3.8} \\[4pt] & = 0.593 + 0.004 = 0.60 \end{aligned}$$

Both numbers fit, and nobody has cheated.

(c) The newspaper: 0.025² = 0.0006, once in 1,600 days. In the model a train is cancelled with the chance 0.3/40 = 0.0075 on quiet days and 3.8/40 = 0.095 on bad ones. Both: 0.8 · 0.0075² + 0.2 · 0.095² = **0.0019**, about once in 540 days. **Three times as often.** *A reserve that is hit by the same storm is only half a reserve.* This holds for two pumps on the same cable and two copies of a file on the same disk as well.

(d) For the number of cancellations *on each day*, not for the sum of the year. In a list of 365 numbers one sees the lumps at once.

**Check.** The share of all cancellations that fall on bad days is 0.76/1.0, so three quarters on a fifth of the days ✓.

**Answer:** (a) $$e^{-1}$$, with independent trains. (b) For instance 80 per cent of the days with 0.3 and 20 per cent with 3.8. (c) 0.0006 against 0.0019. (d) The numbers of the single days.

</details>

**22.** *Is the hill a good memory?* Somebody who builds computers looks over your shoulder and says: "I would simply write a list of the ten pictures and compare."

- (a) How many bits does a list of 10 pictures with 100 lanterns need? How many entries stand on the cards for the same purpose, and about how many bits is that, if an entry can take the eleven even values from −10 to 10?
- (b) The wind has changed 25 lanterns. The list compares the hill with every stored picture and takes the nearest. How likely is it that a certain wrong picture is as near as the right one?
- (c) How many pictures could the list hold, so that with 25 changed lanterns it is wrong only once in a hundred times?
- (d) So what does the hill have that the list does not have? Look at the last sentences of the paper: "Implementation of a similar model by using integrated circuits would lead to chips which are much less sensitive to element failure and soft-failure than are normal circuits. Such chips would be wasteful of gates …"
- (e) Which claim of the paper has your calculation refuted?

<details class="check" markdown="1">
<summary>A hint</summary>

**What is the mean, and what is the scatter?** You know the distance from the right picture exactly. The distance from a wrong one is a number of coins.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Before one admires a new thing, one compares it with the simplest old one. (Lesson 20.4: does it matter?)

(a) The list: **1,000 bits**. The cards: 4,950 entries, each with $$\log_2 11 = 3.5$$ bits, about **17,000 bits**. Seventeen times as much for the same ten pictures.

(b) From the right one the distance is 25. From a wrong one it is 50 ± 5, since the wrong one is random. 25 is five standard deviations below. The chance is about **3 in 10 million**.

(c) With M pictures the chance that one of them is as near is about M · 3 · 10⁻⁷. For 0.01 that is **about 30,000 pictures**. The hill manages ten with some trouble.

(d) The list needs somebody who holds it, reads the whole hill and compares one after another. If this somebody fails, everything is gone. On the hill **nobody holds the picture**. Everybody does the same small thing, all at the same time and at their own pace. With five pictures half of all entries may be torn off the cards, and it still works (Problem 16). The author wanted to know how *nerve cells* could do it, and they have no list and no reader. And the paper is honest about the price: "wasteful of gates".

(e) **None.** Nowhere does the paper say that this memory is economical. It says that it arises by itself from simple parts, that it forgives errors, and that it fails softly. *Your calculation refutes only a claim that somebody might make in the name of the paper.*

**Check.** (b) counted exactly, as the sum of the binomial coefficients up to 25 divided by $$2^{100}$$: 2.8 · 10⁻⁷ ✓.

**Answer:** (a) 1,000 against about 17,000 bits. (b) 3 in 10 million. (c) About 30,000. (d) No reader, no centre, soft failure. (e) None.

</details>

**23.** *The report.* Write it now, in ten sentences at most: what you wanted to rebuild, what you had to assume, what came out, what does not agree, what is open. Then list the places where the print has a slip. Do it from your notebook and without looking back. Only then compare.

<details class="check" markdown="1">
<summary>A hint</summary>

**What kind of thing is it?** Go through your notebook, and ask of each line whether it is claimed, assumed, checked or open. A report has these four parts and nothing else.

</details>

<details class="check" markdown="1">
<summary>Solution</summary>

Ours:

"We have rebuilt Hopfield's calculation of 1982 for a network of 100 units with two states. For symmetric connections and one change at a time the energy falls with every change, so the network always comes to rest; this is proved. From the storage rule we get P = 0.0092 for ten stored states, against the printed 0.0091, which arises if z is rounded to 2.36. The chance of a state without an error, 0.40, follows from it only if the units err independently. The experiment of the paper gave 0.6 (64 of 100, as we have measured in Figure 2), and our repetition with 60,000 states gave 0.605. The units are not independent: all of them share the nine overlaps with the other states, and this explains the difference. The factors 2, √(2/π) and 1/√2 have been confirmed, and N(N/8) bits as well, but the maximum at n = 13 only by experiment. For 15 stored states a third of ours ended with 40 or more errors, in the figure 2 of 45. The 85 per cent of random starts that end in a stored state were not confirmed (58 or 45 per cent, depending on the rule). The paper does not give the number of networks, the rule for equality, and in several places not which of its two rules was used."

The slips: in equation (3) the index must be i. "In Eq. 2" must be "in Eq. 3". The label 0.2 in the middle panel of Figure 2 stands at 0.27. The signal-to-noise ratio does not increase but decreases when connections fail.

**Check.** Read your own report and mark each sentence with P, M or S. A sentence with S has no place in a report ✓.

**Answer:** Reproduced: 0.0091, the falling energy, three factors, 0.6. Not derivable as printed: 0.40. Not confirmed: 85 per cent. Open: Figure 2 for n = 15.

</details>

## The seven questions

There were 27 hints on this page, and only seven questions. This is the list that goes with you into the next lesson.

| Question | Helped with |
| --- | --- |
| What kind of thing is it? | index in (3), overlaps, events |
| What happens in the smallest case? | cards, rest, a single entry |
| What is the mean, and what is the scatter? | σ, P, √(2/π), the list |
| What do they share? | 0.40 against 0.6, trains |
| What only goes one way? | energy, chat programs |
| What must it add up to? | Figure 2, bits |
| What changes if I turn one screw? | large N, factors, two rules |

Look at your own list. Which of them did you need most often? *That is the one you do not yet ask by yourself.* Write it on the first page of the notebook, large.

## What became of the paper

Such a hill is called a **Hopfield network** today. The paper brought physicists and brain researchers to the same table. The hill is the same thing as a magnet whose small needles pull at each other, some to the same side and some to the opposite one. For such magnets there were methods, and three years later Daniel Amit, Hanoch Gutfreund and Haim Sompolinsky applied them. Their result, for the rule with signs and very many people: up to 0.138 N random pictures, each comes back with very few wrong lanterns. Just above that number everything collapses at once. So the avalanche that you have seen with 15 pictures is no accident. And the 0.15 of the paper? For the rule with signs it was close. But Figure 2 was made with the rule with 0 and 1, and by the factor 2 of Problem 14 the border of that rule is only about half as high, near 0.07 N. A hundred lanterns were too few to show it.

In 1987 Robert McEliece, Edward Posner, Eugene Rodemich and Santosh Venkatesh asked for pictures without a *single* error, and got the N/(2 ln N) of Problem 13. Both results are right. They answer different questions, because "remembered" has two meanings.

Geoffrey Hinton and Terrence Sejnowski let the hill shake on purpose, as in Problem 6 (e), and taught it to learn its cards from examples. That is one of the roads that lead to the learning by [backward derivatives](/math/differential-calculus/paper-lab/) of 1986, which you know from the lab of Stage 9.

And in 2020 a group around Hubert Ramsauer and Sepp Hochreiter changed the energy a little, so that a near picture counts very much more than a distant one. Such a hill can store far more pictures than it has people. When they wrote down what one look around then calculates, a formula stood there that everybody in the field knew: [attention](/ai/transformers/attention/), the heart of today's language models.

## What to take from this page

- **Two numbers that should be equal and are not: that is where to dig.** The paper goes on after half a sentence. You have learned the most there.
- **"Should be about" hides assumptions.** Write down each one, and ask of each whether it is true.
- **A chance of "none" that is calculated from a mean is too small as soon as something is shared.** This holds for lanterns, trains and power cuts.
- **The bell is good in the middle.** In the tail with few summands it promises what cannot happen.
- **A falling quantity proves an end.** Look for it wherever many change something after each other and each looks only at the neighbours.
- **Then take away what the proof needs.** Whoever has seen it break knows what it was good for.
- **All bars of a panel together are 1.** This ruler lies in every figure, and nobody can print it wrongly.
- **The number of trials can stand in the smallest bar.** And ask what a trial is: a start, a picture or a hill.
- **A word that is used for two things hides a contradiction.** "Remembered" was exact for n = 5 and approximate for "all large N".
- **Compare a new thing with the simplest old one,** and then with what the author really claims. These are two different comparisons.

## Read the original

Five pages, and now you know most of them. Read them in one go, with a pencil. You will meet all the numbers of this page, and you will notice how much is said in half a sentence.

Three reports on the last two pages we have left out, so that something remains for you alone. How do old memories fade, if no entry of a card may grow beyond 3? What happens if two pictures are very similar, 30, 20 or 10 lanterns apart? And how does an overloaded hill, with 500 pictures for 100 people, still notice that it has seen a picture before? For the last one a pencil is enough. Calculate how many people want to change something at the first look, once for a stored picture and once for a strange one. (With the formula of the paper you get 38 and 50.) *That is your own small reproduction, without a hint and without a solution.*

## In code

Optional. Nothing later depends on it.

The program builds hills, puts each picture on them and waits until all is quiet. It does not write any cards. It uses Problem 7: what a person sees can be calculated from the overlaps alone, and there are only n of them. So a hill with 100 people needs ten numbers instead of 4,950. *That nine numbers rule a hundred lanterns is not only the explanation for 0.6. It also makes the program fast.*

```python
"""Hopfield's hill of lanterns (1982), repeated with a coin."""
import math
import random


def pictures(people, many, coin):
    """Random pictures as rows of signs: +1 lit, -1 dark."""
    return [[coin.choice((-1, 1)) for _ in range(people)] for _ in range(many)]


def overlaps(stored, lights):
    """For each picture: lit lanterns that agree minus those that do not."""
    lit = [j for j, light in enumerate(lights) if light]
    return [sum(row[j] for j in lit) for row in stored]


def settle(stored, lights, coin, rounds=200):
    """Everybody looks, in random order, until a whole round is quiet.

    Nobody needs the cards: what person i sees is made of the overlaps.
    Only the light of i must be taken out again, once per picture.
    """
    lights, m = list(lights), overlaps(stored, lights)
    people = list(range(len(lights)))
    for _ in range(rounds):
        coin.shuffle(people)
        quiet = True
        for i in people:
            h = sum(row[i] * o for row, o in zip(stored, m))
            h -= len(stored) * lights[i]
            new = 1 if h > 0 else 0 if h < 0 else lights[i]
            if new != lights[i]:
                step, quiet = new - lights[i], False
                m = [o + step * row[i] for row, o in zip(stored, m)]
                lights[i] = new
        if quiet:
            break
    return lights


def tail(z):
    """Area under the bell curve beyond z."""
    return 0.5 * math.erfc(z / math.sqrt(2))


def wrong_at_the_end(people, many, hills, coin):
    """Put every picture on its hill, wait, count the wrong lanterns."""
    counts = []
    for _ in range(hills):
        stored = pictures(people, many, coin)
        for row in stored:
            wanted = [(sign + 1) // 2 for sign in row]
            end = settle(stored, wanted, coin)
            counts.append(sum(a != b for a, b in zip(wanted, end)))
    return counts


if __name__ == "__main__":
    coin = random.Random(1982)
    print("100 people. Share of pictures by number of wrong lanterns:")
    print("pictures   formula: none     none   1-9  10-39   40+")
    for many, hills in ((5, 60), (10, 200), (15, 100)):
        p = tail(math.sqrt(100 / (2 * (many - 1))))
        c = wrong_at_the_end(100, many, hills, coin)
        limits = ((0, 0), (1, 9), (10, 39), (40, 100))
        shares = [sum(a <= x <= b for x in c) / len(c) for a, b in limits]
        cells = "  ".join(f"{share:5.2f}" for share in shares)
        print(f"{many:8d}   {(1 - p) ** 100:13.2f}    {cells}")
```

It prints:

```text
100 people. Share of pictures by number of wrong lanterns:
pictures   formula: none     none   1-9  10-39   40+
       5            0.98     1.00   0.00   0.00   0.00
      10            0.40     0.60   0.15   0.14   0.11
      15            0.05     0.15   0.17   0.36   0.32
```

With 200 hills the shares are uncertain by about 2 in the last digit, and for 15 pictures a little more.

**Your turn.** Repeat the table of Problem 11. Write a function that takes one picture of a hill and gives back its own σ and the number of people with a wrong command at the first look. Collect 3,000 pictures, sort them by their own σ and split them into three heaps. Then write next to it what the formula of the paper says for each heap.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def first_look(stored, k, people=100):
    """Own sigma of picture k and its number of wrong commands."""
    lights = [(sign + 1) // 2 for sign in stored[k]]
    m = overlaps(stored, lights)
    own = math.sqrt(sum(o * o for s, o in enumerate(m) if s != k))
    wrong = 0
    for i in range(people):
        h = sum(row[i] * o for row, o in zip(stored, m))
        h -= len(stored) * lights[i]
        wrong += h * stored[k][i] < 0
    return own, wrong


coin, seen = random.Random(7), []
for _ in range(300):
    hill = pictures(100, 10, coin)
    seen += [first_look(hill, k) for k in range(10)]
seen.sort()
print("heap     own sigma   none   wrong   formula: none")
for name, heap in zip(("calm", "middle", "stormy"),
                      (seen[:1000], seen[1000:2000], seen[2000:])):
    own = math.sqrt(sum(o * o for o, _ in heap) / len(heap))
    none = sum(w == 0 for _, w in heap) / len(heap)
    mean = sum(w for _, w in heap) / len(heap)
    guess = math.exp(-100 * tail(50 / own))
    print(f"{name:8s} {own:9.1f} {none:6.2f} {mean:7.2f} {guess:15.2f}")
```

It prints, below the lines from above:

```text
heap     own sigma   none   wrong   formula: none
calm          15.7   0.94    0.08            0.93
middle        20.7   0.62    0.63            0.45
stormy        26.7   0.22    2.13            0.05
```

The formula is good for the calm heap and too strict for the other two. There the largest value of Problem 12 is missing in the bell.

</details>
