---
title: "The Anatomy of a Paper's Mathematics"
description: "Enid runs a swimming pool, and on the table lies a page that proves one lifeguard is enough. Every line of the proof is right, and Enid must not sign. This lesson is about finding out what a paper really says before you check a single calculation: where the claim is and what its words mean, which sentences are proved and which are only borrowed, measured, assumed or hoped, and what falls if one of them is wrong. You draw the map of a paper and see at a glance where it stands on nothing. With it you take apart a study about piano lessons, a theorem that is quoted more often than it is read, and a famous legend about spinach that was corrected by another legend. In the paper three authors from Kanpur find a quick and certain test for primes, and you see how nine pages are held up, and which stones could be taken away without any harm."
level: Advanced
time: 5 h
math: true
prereqs:
  - /math/reading-and-reasoning/definitions-theorems-proofs/
  - /math/probability-and-statistics/outcomes-events-and-the-rules-of-probability/
  - /math/discrete-mathematics/inverses-fermat-and-euler/
next:
  - /math/reading-papers/notation-you-have-never-seen/
---

## The problem

Enid runs a small swimming pool, 25 metres by 12.5. Two lifeguards are always on duty. A firm offers to do the job with one. "It has been proved," says the man at the door, and leaves this page on the table.

> **One lifeguard is enough. A geometric proof**
>
> **Abstract.** Many pools pay for two lifeguards at a time. We prove that for a pool of 25 m by 12.5 m one is enough.
>
> **1 Definitions.** A *pool* is a rectangle with sides a ≥ b. A lifeguard stands at a point P of the edge. A point X of the pool is *covered* if the lifeguard can get from P to X within the time T. A pool is *safe* if all its points are covered.
>
> **2 Assumptions.** The lifeguard swims in a straight line with the constant speed v, and starts at the moment of the accident. Following [1] we take v = 1.6 m/s. The pool rules [2] demand T = 20 s.
>
> **3 Result.** *Lemma 1.* The point of a pool that is farthest from P is a corner. *Proof.* Clear.
>
> *Lemma 2.* If P is the middle of a long side, the farthest corner has the distance $$\sqrt{a^2/4 + b^2}$$. *Proof.* Pythagoras.
>
> *Theorem.* If $$a^2/4 + b^2 \le (vT)^2$$, then the pool is safe with one lifeguard. *Proof.* Put the lifeguard in the middle of a long side. By the two lemmas no point is farther away than vT.
>
> *Corollary.* A pool of 25 m by 12.5 m is safe with one lifeguard.
>
> **4 Remark.** The lifeguard needs only 11 s to the farthest corner. This leaves enough time for a second accident.
>
> [1] Results of the regional championships, 100 m freestyle. [2] Rules for public pools.

The contract is to be signed tomorrow. Enid checks the calculation: $$\sqrt{156.25 + 156.25} = 17.7$$ metres, and 1.6 metres a second for 20 seconds are 32. It is right. Enid checks the proof. It is right as well.

- Is one lifeguard enough?
- If not: which sentence of the page is wrong?
- How does one find that out in one evening, without being a mathematician?

## Building the idea

### Step 1: Find the claim, and give it back its words

What does the page claim? It says it three times.

- *The title:* one lifeguard is enough.
- *The abstract:* for a pool of 25 m by 12.5 m one is enough.
- *The corollary:* such a pool is safe with one lifeguard.

These are three different sentences. The first speaks of all pools and has no "if" at all. The second has one. And the third contains a word that looks like everyday English and is not: *safe*. The page has made this word itself, in Section 1. "Safe" means that all points are covered. "Covered" means that the lifeguard can get there within the time T. So put the definitions in the place of the words, and the numbers in the place of the letters:

> If the lifeguard swims in a straight line at 1.6 metres a second and starts at the moment of the accident, then every point of the pool is reached within 20 seconds.

*That* is what has been proved. Read it to Enid. Nobody would argue with it, and nobody would sign a contract for it. It says nothing about seeing the accident, nothing about bringing anybody out of the water, nothing about two accidents. The word "enough" has done all the work, and it was never defined.

> **The higher up a sentence stands in a paper, the fewer ifs it has.** Do not begin with the title. Go down to the theorem, and put the definitions in the place of the words.

For this you need no mathematics. It takes ten minutes, and it settles more papers than any calculation.

{% include figure.html name="an-pool" caption="What the page proves. From the middle of a long side no point of the pool is farther away than 17.7 metres." %}

### Step 2: Make a dictionary

Before you read a proof, write down every sign and every made word. Four columns are enough: what kind of thing it is, its unit, and *who decides about it*.

| sign | what it is | unit | who decides |
| --- | --- | --- | --- |
| a, b | sides, a ≥ b | m | given |
| P | a point of the edge | – | the proof |
| X | any point | – | your enemy |
| v | a speed | m/s | measured [1] |
| T | a time | s | the rules [2] |

The last column is the one that people leave out, and it is the most useful. There are only four kinds of owner.

- *Given:* the sides of the pool. The claim must hold whatever they are.
- *Chosen:* the post P. Here the author may pick what suits best.
- *Any:* the point X. Here somebody else picks, and picks the worst for you. This is the "for all" of [lesson 2.4](/math/reading-and-reasoning/quantifiers/).
- *From outside:* v and T. Somebody has measured, prescribed or guessed them.

Whoever mixes up "chosen" and "any" reads the opposite of what is there. "There is a post from which all points are covered" is the theorem. "All points are covered from any post" says much more, and the theorem does not promise it. From a corner the farthest point is not 17.7 but 28 metres away. With the 32 metres of the page even that would do. With 20 metres the first sentence is still true, and the second is false.

### Step 3: Give each sentence a mark

Now go through the page with a pencil, and put a letter in the margin. There are only six kinds of sentence.

| mark | the sentence | signal words |
| --- | --- | --- |
| **D** | *defines* a word or sign | let, we call, denote |
| **A** | *assumes* something | suppose, we neglect, for simplicity |
| **C** | is *cited* from elsewhere | by [7], it is known, following |
| **M** | was *measured* or counted | we found, Table 2, in our runs |
| **P** | is *proved* here | hence, by Lemma 2, it follows |
| **S** | is only *said* | we believe, suggests, in practice |

A definition cannot be false. It can be useless, and it can be empty: whoever says "let r be the smallest number for which …" must show that there is such a number. An assumption can be wrong in your case. A citation is as good as what stands at its other end. A measurement holds for what was measured. A proof holds if its steps are right. And what is only said is worth as much as any opinion of people who know the field: often much, but it is not a result.

Do it for the page. The theorem, Lemma 2 and the corollary are P. The speed is C, and at the other end of it is a measurement. The two assumptions are A. And the remark at the end? "This leaves enough time for a second accident." There is no proof and no number. It is S. One may test it with the page's own numbers: 11.05 seconds to one far corner, and 25 metres on to the other make 26.7 seconds. *It is wrong.* And it is the sentence on the page that sells best.

Watch the word **clear** as well. Behind Lemma 1 stands "Clear", so nothing. That is not the same as "false". It is a proof that you are to do yourself. Here it takes two lines. The square of the distance is $$(x-p)^2 + (y-q)^2$$. If x runs from 0 to a, the first part is a parabola that opens upwards, so it is largest at one of the ends, x = 0 or x = a. The same holds for y. Largest in both means: a corner. ✓ How such gaps are filled is the subject of [lesson 20.3](/math/reading-papers/filling-the-gaps/).

### Step 4: Draw what stands on what

A paper is printed as a line, from the first word to the last. It is *built* like a house. So draw the house. Each result gets a box, and an arrow goes from what is used to what uses it. Put the claim on top.

{% include figure.html name="an-map" caption="The map of the page. The claim is on top. The boxes at the bottom have nothing below them: they are the ground. The remark stands beside it and holds nothing up." %}

We call this the **map** of the paper. Look at the boxes without an arrow coming in. Nothing on the page supports them. They are the **ground**. Here it consists of six stones: two assumptions, two numbers from outside, Pythagoras, and Lemma 1, for which the page gives no proof. (You have given one, so this stone now stands on school geometry.)

*A proof does not make certainty. It carries certainty upwards, from the ground to the claim.* If the steps are right, the claim is as good as the ground. No better.

Now you can answer the question "What if this is wrong?" without any thinking. Take a stone away, and follow the arrows upwards. Everything that you reach has lost its support. Everything else still stands. If the speed is wrong, the corollary falls, and the theorem stays: it says "if" and is true for every v.

{% include viz.html type="function-plot" family="support" caption="The map of a paper. Take one box away and see what loses its support. The first map is Enid's page. The second is the paper at the end of this lesson." %}

*Try it:* take the boxes of Enid's page away one after the other. Which three bring down only the corollary? Which one brings down the most? What happens to the claim if you take away the remark? Then come back after the last section of this lesson and choose the second map. There you can take away a citation of a deep theorem, and the claim of the title does not even tremble.

### Step 5: Go down and knock on each stone

The map tells Enid where to look: not at the proof, but at six stones. For each one there is one question. *Is this true in my pool?*

- *"Starts at the moment of the accident."* No. Somebody has to notice it first. On a hot day, with sixty people in the water and the sun on it, ten seconds are quick.
- *"v = 1.6 m/s, following [1]."* Go to [1] and look: these are the best swimmers of the region, rested, in an empty lane. Enid lets a lifeguard swim across the full pool in shirt and shorts, and measures 0.9 metres a second.
- *"In a straight line."* On a full day, hardly.

Now the surprise. The theorem has not become useless. It was only fed with the wrong numbers. It says "if", so feed it with the right ones. Ten of the twenty seconds are gone, so T = 10, and vT = 9 metres. The far corner is 17.7 metres away, so the condition of the theorem is not met. Careful: the theorem says "if". It does not say what happens when the condition fails, and perhaps another post would do. One more line settles it. Two corners of the pool lie 25 metres apart. Whoever could reach both within 9 metres would join them by a way of at most 9 + 9 = 18 metres, and no way is shorter than the straight one. *One lifeguard is not enough, wherever the post stands.*

And two? Each takes one half of the pool, 12.5 metres of a long side. Then the farthest corner is at $$\sqrt{6.25^2 + 12.5^2} = 14$$ metres. That is too far as well. With one lifeguard for each half on *both* long sides it is $$\sqrt{6.25^2 + 6.25^2} = 8.8$$ metres. Four of them would do.

{% include figure.html name="an-four" caption="The same theorem with honest numbers. A circle of 9 metres is what one lifeguard can reach. It takes four." %}

(What does this model leave out? A lifeguard would run along the edge first and jump in where it is nearest, and running is quicker than swimming. So with two good runners it may work after all. That is a different theorem, and the page has not proved it.)

*A good theorem with bad ground is not a bad theorem. It is a tool that somebody has used wrongly.*

### Step 6: Read in rounds, not in a line

You have now read the page three times, and never from top to bottom. That is how to read any paper.

1. **Ten minutes.** Title, abstract, the pictures, the theorem or the main table, and the last section. At the end you can say in one sentence what is claimed, and whether you need it. *Most papers end here, and that is no failure.*
2. **An hour.** The dictionary, the marks, the map. No proof. At the end you know what the claim stands on, and which stones you doubt.
3. **As long as it takes.** Now go *down* from the claim, with pencil and paper. Read closely what holds up the part that you need, and leave the rest.

The first two rounds have a name. They are the **anatomy** of the paper: you learn where the bones are before you ask how the muscles work. The third round needs the next lessons.

One more thing about the order. Papers have two basic forms. In a **theoretical paper** the claim stands on proofs, and at the bottom are definitions, assumptions and citations. In an **empirical paper** the claim stands on numbers, and at the bottom are measurements and one more assumption, which carries you from the numbers up to the claim: that these people speak for others too, or that one thing is really the *cause* of the other. That last stone is often missing on the page. Example 1 is about the second kind.

## Where the formula comes from

There is one formula in this lesson, and it answers a practical question. *How much can I trust a claim, if I trust each stone almost?*

Let the ground have n stones. For each one you write down your **doubt**, as a chance: how likely is it that this stone is wrong, or wrong in your case? Call the doubts $$d_1, d_2, \dots, d_n$$. The proof carries the claim only if *all* stones are good. So its support is gone as soon as *at least one* is bad. How likely is that?

*From above.* At least one of several things happens with a chance of at most the sum of their chances. This is the union bound of [lesson 14.1](/math/probability-and-statistics/outcomes-events-and-the-rules-of-probability/). It needs nothing: the stones may hang together in any way.

*From below.* If the worst stone is bad, the support is already gone. So the chance is at least the largest of the doubts.

$$\begin{aligned} \max_i d_i &\le P(\text{support gone}) \\[4pt] &\le d_1 + d_2 + \dots + d_n \end{aligned}$$

**Doubts add up.** With ten stones of 3 per cent each you may have up to 30 per cent. That is why a long chain of safe steps can be a poor chain. And you see at once where to work: on the largest doubt. To halve one of 1 per cent, while another one is at 20, is a waste of an evening.

Both ends can really happen. If all stones hang on one thread, they are all good or all bad together, and the lower end is reached. If never two are bad at the same time, it is the upper end. If the stones are independent, the chance is $$1 - (1-d_1)(1-d_2)\cdots(1-d_n)$$, which lies in between. As long as the *sum* is small, it is close to the sum. (With 20 stones of 5 per cent it is not: the sum is 100 per cent, and the chance is 64.)

Read the middle once more, though. It says *support gone*, not *claim false*. A claim can be true although its proof is broken. People have proved true theorems with wrong proofs for centuries. **A hole in the proof returns you to where you were before you read the paper. It does not take you to the other side.**

The second rule is about the map. *If the arrows never run in a ring, every claim stands on ground.* Take any box, and go down along an arrow, and down again. You never come to the same box twice, for that would be a ring. There are only finitely many boxes. So the walk ends, and it can only end at a box with nothing below it. That is a ground stone. And if there *is* a ring? Then A is proved with B, and B with A. Each of the two is as good as the other, and neither is held up by anything. Problem 9 shows what comes of that in real life.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** I look for the claim as far down as possible and put the definitions in the place of the words. I ask of every sign who decides about it. Then I mark each sentence with one of six letters and draw what stands on what. What has nothing below it is the ground. The proof only carries, so I knock on the stones and not on the steps, beginning with the one that I doubt most. If one is bad, everything above it has lost its support, and nothing has become false. And doubts add up.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Do piano lessons help with mathematics?

A music school hangs this page in its window. Thea has a child of nine and a friend who says: "There you see it in black and white."

> **Learning the piano improves mathematics**
>
> **Methods.** We asked all 412 children of the fourth year at nine schools whether they had had piano lessons for at least a year. 103 had. All sat the same test, with 0 to 100 points.
>
> **Results.** With piano: 68 points on average (scatter 16). Without: 62 (scatter 18). The difference is 6 points (95 per cent interval: 2.3 to 9.7).
>
> **Discussion.** Music trains patience and memory [1]. It is natural to suppose that this helps with mathematics. Every school should offer piano lessons.

**Asked.** What does this page show, and what holds up its title?

**Plan.** First the claim in plain words. Then the marks. Then the map, and in it look for an arrow that has no stone under it. At the end write the sentence that the page may really say.

**Work.** *The claim.* "Learning the piano *improves* mathematics." The verb says: take a child, give it piano lessons, and it will do better *than the same child would have done without them*.

*The marks.*

- "We asked all 412 children …", "103 had": **M**.
- "68 points on average", "62": **M**.
- "The difference is 6 points (2.3 to 9.7)": **P** from the numbers above. It can be checked. The spread of the difference is $$\sqrt{16^2/103 + 18^2/309} = 1.88$$, and 6 ± 1.96 · 1.88 is 2.3 to 9.7 ✓ ([lesson 14.12](/math/probability-and-statistics/confidence-intervals-and-error-bars/)).
- "Music trains patience and memory [1]": **C**.
- "It is natural to suppose …": **S**. The authors say so themselves.
- "Every school should offer …": **S**.

*The map.* From below: the answers of 412 children, the test, the calculation. They carry this sentence: *children with piano lessons had 6 points more*. And on top is the title: *piano lessons give more points*. What carries the one up to the other?

{% include figure.html name="an-piano" caption="The map of the study. The box with the question mark is needed and is not on the page." %}

It needs a stone: "Apart from the piano, the two groups are alike." It is not on the page. Nobody has assumed it, nobody has checked it, and it is hardly true. Piano lessons cost money. They need a quiet room, and parents who drive.

*Could the missing stone make 6 points?* Calculate it. Suppose the piano does nothing at all. But children with a quiet room at home have 70 points on average, and children without one have 56. Of the piano children 80 per cent have such a room, of the others 40 per cent. Then

- with piano: 0.8 · 70 + 0.2 · 56 = 67.2,
- without piano: 0.4 · 70 + 0.6 · 56 = 61.6.

The difference is 5.6 points, *without any effect of the piano*. These numbers are invented. But they show that the missing stone is large enough to carry the whole result by itself.

**Close.** What the page has shown: "Among 412 children of nine schools, those with piano lessons had 6 points more in a mathematics test, on average (2.3 to 9.7)." That is an honest and interesting result. The title says something else. *Whether it is true, the page does not know.*

*How would one lay the stone?* Take 200 children and offer lessons to 100 of them, drawn by lot. Then the rooms and the parents are spread evenly over both groups, up to chance. That is why medicine draws lots. It is not a trick of the statisticians. It is the missing stone.

### Example 2: Your move. A theorem that is quoted more often than read

In 1997 David Wolpert and William Macready published "No Free Lunch Theorems for Optimization" (*IEEE Transactions on Evolutionary Computation*, volume 1, pages 67 to 82). It is one of the most quoted papers on searching with computers. Usually it is quoted like this: "It has been proved that no search method is better than any other." In the introduction the authors write:

> Roughly speaking, we show that for both static and time-dependent optimization problems, the average performance of any pair of algorithms across all possible problems is identical.

And in Section II, among the notation: "We restrict attention to combinatorial optimization in which the search space …, though perhaps quite large, is finite." A *problem* is any function f that gives each place of the search space a value. An *algorithm* is a rule that says which new place to look at next, after what has been seen so far. Only *new* places count.

- (a) Write the claim with all its ifs. What is wrong with the usual quotation?
- (b) Three places, and each has the value 0 or 1. How many problems are there? And with 100 places?
- (c) Rule A looks at places 1, 2, 3 in this order. Rule B begins with 2. If it sees a 0 there, it goes on to 3, otherwise to 1. The last place comes at the end. For each problem, count how many looks it takes until the first 1 is found. Compare the two rules.
- (d) Nia looks for the highest point of a hill in fog, by always walking uphill. "Useless," says a friend. "Proved in 1997." Which stone of the theorem is missing on this hill?

Give it ten honest minutes before you open the parts.

<details class="check" markdown="1">
<summary>Part (a): the claim with its ifs</summary>

"If the search space is finite, and if only looks at new places are counted, and if one takes the average over *all possible problems*, each counted equally, then any two rules do equally well."

No word of it is wrong. Three are missing: *averaged over all*. "No method is better than any other" sounds as if it were about the problem on your desk. The theorem says nothing about any single problem.

**Answer:** Equal only on average over all possible problems.

</details>

<details class="check" markdown="1">
<summary>Part (b): how many problems</summary>

Each place has one of two values, independently of the others: $$2^3 = 8$$ problems. With 100 places it is $$2^{100}$$, about $$1.3\cdot 10^{30}$$.

*Look at what kind of functions these are.* Nearly all of them are pure noise: a value at one place says nothing about the place next to it. A landscape with hills is an extremely rare exception among them.

**Answer:** 8; $$2^{100}$$.

</details>

<details class="check" markdown="1">
<summary>Part (c): both rules on all eight problems</summary>

Write a problem as three digits, the values at places 1, 2, 3.

| problem | rule A | rule B |
| --- | --- | --- |
| 000 | never | never |
| 001 | 3 | 2 |
| 010 | 2 | 1 |
| 011 | 2 | 1 |
| 100 | 1 | 3 |
| 101 | 1 | 2 |
| 110 | 1 | 1 |
| 111 | 1 | 1 |

On single problems they differ: on 001 rule B is quicker, on 100 rule A. Now collect. Rule A: four times 1, two times 2, once 3, once never. Rule B: 1 for 010, 011, 110, 111, so four times. 2 for 001 and 101. 3 for 100. Once never. *Exactly the same list.*

Why? Whatever a rule has seen so far, the next place is new. And among all problems that fit with what has been seen, half have a 1 there. So every look is like the toss of a fair coin, whatever the rule.

**Answer:** Different on single problems, the same list over all eight.

</details>

<details class="check" markdown="1">
<summary>Part (d): the hill</summary>

"Averaged over all possible problems, each counted equally." A hill is not any function. On a hill, neighbouring places have nearly the same height. That is a *property of the problem*, and walking uphill makes use of it. The theorem does not forbid this. It says where the success must come from: not from the rule alone, but from the fact that rule and problem fit together.

The authors say so themselves. An algorithm's average performance "is determined by how 'aligned' it is with the underlying probability distribution over optimization problems on which it is run".

**Answer:** That all functions are equally likely. A hill is smooth.

</details>

**Close.** The theorem is true, and the quotation is false. *Between them lie three words.* When somebody says "it has been proved that …", ask for the ifs. In a good paper they are there. They get lost on the way out.

### Example 3: Off the usual path. The spinach and the decimal point

You have surely heard that spinach is full of iron. And perhaps you have heard the correction: that is a legend. In the nineteenth century a chemist put the decimal point in the wrong place, and so the value became ten times too large.

Signe writes about it for the school newspaper and wants to do it properly. So Signe looks for sources, and finds plenty. A medical article of 1995 says so. Another one of 1981 says so. Many websites say so and name one of the two.

**The wrong turn.** Signe draws a map with the claim on top and three arrows into it, from three citations. *Three independent sources. That is solid ground.* And so the story is printed once more.

**What went wrong.** A citation is not a stone. It is a *pointer* to a stone. Signe counted the pointers. Follow them down, one by one, as the anthropologist Ole Bjørn Rekdal did in 2014 (in an essay called "Academic urban legends"). The later texts point to the article of 1981, in the Christmas number of the *British Medical Journal*. Its author, Terence Hamblin, wrote that "the original workers had put the decimal point in the wrong place and made a tenfold overestimate of its value." And there the path ends. *The article names no source.* Asked for it many years later, Hamblin could not remember where the story had come from.

{% include figure.html name="an-spinach" caption="Signe's map, and the same map after following the arrows down. Many voices, one source, and nothing below it." %}

Rekdal found something older: a lecture of 1972, by the nutritionist Arnold Bender. There it says that the fame of spinach "may well have grown from a misplaced decimal point". May well have. *It was a guess, and it was marked as a guess.* It was an S. On the way from one text to the next, the "may" was lost, and the S became an M.

**How to notice.** Three signs. All arrows from many texts end in the same place. The text at the end is not one in which somebody has measured or proved anything. And nobody quotes a number: *which* value was printed, and which would have been right?

**The right way.** Go down until you meet somebody who has done it. For iron that is a table with measurements. Fresh spinach has about 2.7 milligrams of iron in 100 grams, and 91.4 of these 100 grams are water. Now dry it. The iron stays, and the weight falls to 8.6 grams. So 100 grams of *dried* spinach have

$$\frac{2.7}{0.086} = 31\text{ milligrams.}$$

That is almost twelve times as much. There is the factor ten, without any slip of the pen: somebody reads a table for the dry powder and thinks of the leaf. It is a possible explanation, and some who have studied the matter think it more likely than the decimal point. *Is it proved? No.* So it gets the mark that it deserves: S.

**Close.** What Signe can write: "Fresh spinach has about 2.7 milligrams of iron in 100 grams. That is more than most vegetables have, and about a tenth of what the legend says. Where its fame comes from is not certain. The story of the decimal point has never been shown to be true." That is less funny. But it stands on ground.

A warning is due here. This page has told you a story with three names and four dates. You have it from us, and we have it from Rekdal. *That is a chain of pointers, too.* If it matters to you, go and look.

## What people get wrong

**1. They take the abstract for the result.** The abstract is written to win readers, and it has the fewest ifs. *How to notice:* you can say what the paper is about, but not under which conditions it holds.

**2. They read from the first line to the last.** After three pages they are stuck in a lemma, and do not know what it is for. *How to notice:* you are reading a proof and cannot say which claim needs it.

**3. They read a made word as an everyday word.** "Safe", "stable", "efficient", "significant", "complete": each of these has a meaning in the paper that may have little to do with the word. *How to notice:* you find yourself agreeing with the claim before you have looked up its words. (How it goes with "significant" is told in [lesson 14.13](/math/probability-and-statistics/hypothesis-tests-and-p-values/).)

**4. They count citations.** Ten papers that all point to the same one are one witness. *How to notice:* the numbers have many digits and agree to the last one. Independent measurements hardly ever do.

**5. They think "clear" means "skip".** It means: here is a gap, and the author thinks that you can fill it. Sometimes the author could not. *How to notice:* try to say in one sentence why it is clear. If that fails, it is not.

**6. They read the theorem backwards.** "If the pool is small enough, one lifeguard covers it" does not say what happens if it is larger. *How to notice:* you use the paper to conclude that something does *not* work. Look whether it says "if", "only if" or "exactly if" ([lesson 2.3](/math/reading-and-reasoning/statements/)).

**7. They throw away the claim with the proof.** A wrong assumption, a gap, a wrong citation: each takes the support away, and none shows that the claim is false. *How to notice:* you say "refuted" and mean "not shown". To refute a claim you need an example against it.

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more. Write your answer down before you open the solution.

### Warm-up

**1.** Give each sentence one of the six marks D, A, C, M, P, S.

- (a) "We call a road *calm* if fewer than 100 cars an hour use it."
- (b) "Friction is neglected."
- (c) "The mean of the 40 runs was 3.2 seconds."
- (d) "Hence the area is at most 12."
- (e) "It is well known that this sum grows without bound [4]."
- (f) "This explains why the method works so well in practice."
- (g) "Since the errors are independent, their variances add up to 5."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) **D.** Nobody can object to it. One can only ask whether it is useful.

(b) **A.** It sounds like a fact about the experiment and is a decision of the authors.

(c) **M.** It holds for these 40 runs.

(d) **P.** The word "hence" says that the reason stands just before. Go and look for it.

(e) **C.** "Well known" is a citation, here even with a number.

(f) **S.** "Explains" is a strong word for a sentence without a proof.

(g) *Two marks in one sentence.* "The errors are independent" is an **A**, and nobody has announced it. "Their variances add up" is a **P** from [lesson 14.5](/math/probability-and-statistics/variance-and-covariance/).

**Check.** Ask of each sentence: who would have to be asked if it were wrong? The authors' dictionary, their choice, another paper, the laboratory, the logic, or nobody.

**Answer:** D, A, M, P, C, S, and (g) is an A hidden in a P.

</details>

**2.** A text about networks defines: "A network is *thrifty* if it hangs together, but falls apart as soon as any one of its lines is removed. It is *clear* if between any two of its points there is exactly one route that uses no line twice." And it claims: "Every thrifty network is clear."

- (a) Write the claim without the two made words.
- (b) Test it on a small example.
- (c) Prove it.
- (d) Is the reverse also true? What are such networks called?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) "If a network hangs together, and falls apart as soon as any line is removed, then between any two points there is exactly one route that uses no line twice."

(b) Three points in a row, A–B–C. It hangs together, and without either line it does not. Between A and C there is one route. ✓ A triangle: remove a line, and it still hangs together. So it is not thrifty, and indeed there are two routes from A to B.

(c) There is at least one route, since the network hangs together. Suppose there were two different ones between some A and B. Then somewhere they part and later meet again, and between these places there is a ring. Take one line out of the ring. Everything still hangs together, for one can go round the other way. That contradicts "falls apart as soon as any line is removed".

(d) Yes. If there is exactly one route between any two points, the network hangs together. Remove the line A–B. It was the only route from A to B, so now there is none. Such networks are **trees** ([lesson 19.7](/math/discrete-mathematics/graphs/)).

**Check.** Four points in a ring: take out any line, and it still hangs together, so it is not thrifty. And between two neighbours there are two routes, so it is not clear either ✓. (That a tree with n points has n − 1 lines is another theorem. The claim does not say it.)

**Answer:** (a) See above. (b) A–B–C. (c) Two routes make a ring, and a ring has a line to spare. (d) Yes, trees.

</details>

**3.** In the introduction of a paper you read: "Theorem 5 follows from Lemmas 2 and 4. Lemma 4 uses Lemma 3 and assumption (B). Lemma 3 is proved in [7]. Lemma 2 uses Lemma 1, which is a simple identity, and assumption (A). Corollary 6 follows from Theorem 5 under assumption (C). Lemma 2 also gives Remark 7."

- (a) Draw the map. What is the ground?
- (b) Somebody finds a mistake in [7]. What falls?
- (c) In your case assumption (A) does not hold. What may you still use?
- (d) You need only Remark 7. What do you have to check?
- (e) Somebody proves Lemma 4 again, from Lemma 1 alone, without Lemma 3 and without (B). On which ground does Corollary 6 stand now?

<details class="check" markdown="1">
<summary>Solution</summary>

{% include figure.html name="an-seven" caption="The map from one paragraph of text." %}

(a) No arrow comes into (A), (B), (C), [7] and Lemma 1. Those five are the ground.

(b) Follow the arrows up from [7]: Lemma 3, Lemma 4, Theorem 5, Corollary 6. Still standing are Lemma 1, Lemma 2 and Remark 7.

(c) From (A) up: Lemma 2, Remark 7, Theorem 5, Corollary 6. Left are Lemma 1, Lemma 3 and Lemma 4.

(d) Go down from Remark 7: Lemma 2, then Lemma 1 and (A). *Three boxes out of eleven.*

(e) Go down from Corollary 6: (C), and by way of Theorem 5 and Lemmas 2 and 4 to (A) and Lemma 1. Lemma 3 and [7] are still in the paper, but this claim no longer rests on them.

**Check.** (b) and (c) together: everything that is hit by both, Theorem 5 and Corollary 6, needs both stones.

**Answer:** (a) (A), (B), (C), [7], Lemma 1. (b) Lemmas 3 and 4, Theorem 5, Corollary 6. (c) Lemmas 1, 3, 4. (d) Lemmas 1 and 2, and (A). (e) (A), (C), Lemma 1.

</details>

**4.** You have doubts about the map of Problem 3: 1 per cent about (A), 5 about (B), 2 about (C), 3 about [7], and none about Lemma 1.

- (a) Between which two values does the chance lie that Corollary 6 has lost its support?
- (b) What is it if the doubts are independent?
- (c) You have one evening and can check one stone completely. Which one, and what is gained?
- (d) A long proof stands on 20 stones. How small must the average doubt be, so that the support holds with a chance of at least 95 per cent, however the stones hang together?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At least the largest, 5 per cent. At most the sum, 1 + 5 + 2 + 3 = 11 per cent.

(b) 1 − 0.99 · 0.95 · 0.98 · 0.97 = 1 − 0.894 = 0.106.

(c) (B). Then at most 6 per cent are left. Any other choice leaves at least 5 and at most 8 to 10.

(d) The sum must be at most 5 per cent, so 5/20 = 0.25 per cent on average. *One in four hundred.* Try to say of any sentence in the newspaper that you are so sure of it.

**Check.** (b) lies between the values of (a), close to the upper one, as it must for small doubts ✓.

**Answer:** (a) 5 to 11 per cent. (b) 10.6. (c) (B), then at most 6. (d) 0.25 per cent.

</details>

**5.** On the left is a theorem, on the right what a newspaper makes of it. What has been lost?

- (a) "If P is not equal to NP, there is no quick method for this problem." – "Mathematicians prove that there is no quick method."
- (b) "In chess, either one of the two sides can force a win, or both can force a draw." – "Chess is solved."
- (c) "From some length on, the new method needs fewer steps than the old one." – "The new method is faster."
- (d) "On average over all orders of the input, the program needs n · ln n steps." – "The program always needs n · ln n steps."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *The condition.* Whether P equals NP is not known. The theorem is an arrow, and one end of it hangs in the air.

(b) *"There is" is not "here it is".* The theorem says that one of three things is true. It does not say which, and nobody knows.

(c) *From which length on?* It may be 50 digits or more digits than there are atoms. As long as this number is not in the theorem, you do not know whether it concerns you. (In [Paper Lab 19](/math/discrete-mathematics/paper-lab/) it was 35 or 2,626, depending on how one works.)

(d) *The average over what?* Your input is not all orders. It may be the worst one, and it may come every day ([lesson 19.6](/math/discrete-mathematics/analysing-an-algorithm/)).

**Check.** Put the lost words back into the headline. All four become true, and none of them would be printed.

**Answer:** (a) The "if". (b) Which of the three. (c) From where on. (d) That it is an average.

</details>

### In the wild

**6.** Dagny looks after a school and buys 120 lamps for the corridors. The box says "Life: 25,000 hours". In the data sheet it says in small print: "L70B50 at 25 °C. L70B50 means: after this time at most 50 per cent of the lamps give less than 70 per cent of their first brightness. For each 10 °C more, halve the life." The lamps burn 10 hours a day, 200 days a year. In the closed fittings it gets 45 °C hot.

- (a) Which words are made words? Write the claim without them.
- (b) How many of the 120 lamps may be too dark after 25,000 hours without the maker having lied?
- (c) After how many years is that at 25 °C, and after how many in Dagny's corridors?
- (d) Dagny wants to know when 10 of the 120 lamps will be too dark. Does the sheet say it?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A data sheet is a paper. "Life" is a word with a definition, and 25 °C is an assumption.

(a) "Life" and "L70B50". Without them: "If the air around the lamp has 25 °C, then after 25,000 hours at most half of the lamps give less than 70 per cent of their first brightness." *Nobody would have understood that from the word "life".*

(b) Half of them, 60.

(c) 10 · 200 = 2,000 hours a year. At 25 °C that makes 25,000/2,000 = 12.5 years. At 45 °C, twice 10 degrees more, the life is halved twice: 6,250 hours, *a good 3 years*.

(d) No. It gives one point of a curve, the one at 50 per cent. When the first tenth is too dark, one has to ask. (There is a name for it as well: L70B10.)

**Check.** Halved twice is a quarter: 12.5/4 = 3.1 years ✓. The theorem of the maker is true, and so is Dagny's bill after three years. Between them lies one stone of the ground: 25 °C.

**Answer:** (a) Life, L70B50. (b) 60. (c) 12.5 years and 3.1 years. (d) No.

</details>

**7.** Joris is to plan a ticket shop. In the wiki of the firm it says: "Our server manages 10,000 requests a second (see Shop 2023)." There it says: "(see Load test)". There: "(see Kick-off slides)". On the slides: "10,000/s, source: Tom, 2019." And Tom remembers: "Yes, I measured that. On my own machine, with a page that only had to be read."

- (a) Draw the chain. How many independent sources are there?
- (b) Which marks has the number had on its way?
- (c) In the ticket shop 40 of 100 requests *write* something, and a write takes as long as nine reads. How many requests a second does Tom's measurement promise for the shop?
- (d) What else is still in the ground?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A chain of pointers, as with the spinach. This time there is a measurement at the end, but of something else.

(a) Wiki → Shop 2023 → Load test → slides → Tom's measurement. Four texts and *one* source.

(b) At the bottom an **M**, with conditions: one machine, only reading. On the slides the conditions are gone, and it is a **C**: "source: Tom". In the next three texts it is a C as well, for each only points to the one below. In the wiki it has become a property of "our server". *The number was not changed once. It has only lost its ifs.*

(c) Count in reads. 100 requests are 60 reads and 40 writes, so 60 + 40 · 9 = 420 reads. On average a request costs 4.2 reads. So 10,000/4.2 = 2,381 a second.

(d) That Tom's machine is as quick as the server of today. That a write really costs nine reads when many people write at once (they get in each other's way, so probably more). That the pages are of the same size.

**Check.** With no writes one gets 10,000 again, with only writes 1,111. 2,381 lies between ✓.

**Answer:** (a) One. (b) M, then C four times, said as if it held in general. (c) About 2,400. (d) The machine, the factor nine, the size.

</details>

**8.** Una buys a telephone contract: "Unlimited data*". And under the star: "After 20 GB in a month we limit the speed to 64 kbit/s." (1 GB is $$10^9$$ bytes, 1 byte is 8 bits, 1 kbit is 1,000 bits.)

- (a) On the tenth of the month the 20 GB are used up. Una wants to load a film of 5 GB. How long does it take?
- (b) How much can one load at most in a month of 30 days, if the telephone loads day and night, at first at any speed?
- (c) So what does the word "unlimited" mean? Write the claim of the contract without it.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The claim is at the top in large letters, the definition under a star.

(a) $$5\cdot 10^9\cdot 8 = 4\cdot 10^{10}$$ bits, divided by 64,000 bits a second: 625,000 seconds. A day has 86,400. That makes *7.2 days*.

(b) If the 20 GB are used up at once, almost the whole month is left at 64 kbit/s, that is 8,000 bytes a second. $$30\cdot 86{,}400\cdot 8{,}000 = 2.07\cdot 10^{10}$$ bytes, so 20.7 GB. Together about 41 GB.

(c) "You can load 20 GB quickly. After that you can go on loading, but so slowly that it cannot be more than another 21 GB in the month." *There is a limit, and it is 41 GB.* "Unlimited" means here: we do not switch it off.

**Check.** 5 GB are about a quarter of the 20.7 GB of (b), and 7.2 days are about a quarter of 30 ✓.

**Answer:** (a) 7.2 days. (b) About 41 GB. (c) It is never switched off, only slow.

</details>

**9.** In a valley Ugo rings the bell every morning, when the radio says seven o'clock. From the word to the first stroke it takes 2 seconds. In the studio of the small radio station Klara sets the clock every morning by the bell: at the first stroke to seven exactly. On the first morning, before the bell, the clock was still right.

- (a) Draw the map of "It is seven o'clock".
- (b) A visitor compares the bell and the radio for a week and finds that they never differ by more than 2 seconds. "So both are right." What do you say?
- (c) How wrong are both after 90 days, and after a year?
- (d) Klara gets a telephone that shows the exact time. How often must Klara look at it, so that the error never becomes larger than 10 seconds?
- (e) Where does such a thing happen in science?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Each is held up by the other. That is a ring.

{% include figure.html name="an-bell" caption="A ring has no ground. One arrow from outside is enough to give it some." %}

(a) The bell stands on the radio, and the radio stands on the bell. Nothing comes in from outside.

(b) *Agreement counts for something only if the two could have disagreed.* These two cannot. If both were three hours late, they would agree just as well.

(c) Each morning the clock of the studio is set to seven at a moment when it is 2 seconds past seven by its own measure. So it loses 2 seconds a day. After 90 days it is 180 seconds, *3 minutes*. After a year 730 seconds, about *12 minutes*. (If the clock itself runs exactly. It hardly matters, because it is set anew every day.)

(d) After five days the error is 10 seconds. So every fifth day at the latest.

(e) Two instruments that were adjusted to each other. A number that paper A takes from paper B, and B from an earlier version of A. A model that was fitted to the data on which it is afterwards tested.

**Check.** One arrow from outside is enough: from the telephone to Klara. The bell then becomes right by itself.

**Answer:** (a) A ring. (b) They cannot disagree. (c) 3 and 12 minutes. (d) Every 5 days. (e) Mutual adjustment, mutual citation, testing on the same data.

</details>

**10.** Henrike runs a concert hall for 600 people. The certificate says: "The hall is empty in 2 minutes and 1 second. Calculation: four doors, each 1.2 m wide. Through each metre of width 1.3 people pass a second. The longest way to a door is 30 m, at 1.2 m a second." The rule demands at most 3 minutes.

- (a) Repeat the calculation. Which assumption is used and not mentioned?
- (b) One door cannot be used. Is the rule still kept?
- (c) People leave by the door through which they came in. 60 per cent came through the main door. How long does it take?
- (d) What share may go to the main door at most?
- (e) What would you tell Henrike to do?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The calculation is right. So look for a stone that is not on the page.

(a) All doors together let 4 · 1.2 · 1.3 = 6.24 people through in a second. 600/6.24 = 96 seconds. The way takes 30/1.2 = 25 seconds. Together 121 seconds ✓. *The hidden stone:* the people share themselves evenly among the doors. Dividing 600 by all the doors together says exactly this.

(b) With three doors 600/4.68 = 128 seconds, together 153. *Kept*, if they share evenly among the three. And a second stone moves: whoever sat beside the closed door now has a longer way than 30 m. There is room for that. 180 − 128 = 52 seconds are left for walking, enough for 62 m.

(c) 360 people at one door with 1.56 a second: 231 seconds, together 256. That is *more than four minutes*. During this time the other doors have long been free.

(d) Let the share be s. 600s/1.56 + 25 ≤ 180 gives s ≤ 155 · 1.56/600 = 0.403. At most 40 per cent.

(e) Not a fifth door. *Make the assumption true.* Open the other doors at the end of every concert, light the signs, place somebody at each door. Then people know them.

**Check.** An even share is 25 per cent. With s = 0.25 the formula gives 96 + 25 seconds, as in (a) ✓.

**Answer:** (a) 121 s; an even share. (b) Yes, 153 s. (c) 256 s. (d) 40 per cent. (e) Get people used to the other doors.

</details>

### Stretch

**11.** A map has finitely many boxes, and its arrows never run in a ring.

- (a) Prove: the boxes can be numbered so that every arrow goes from a smaller number to a larger one.
- (b) Prove the reverse: if there is such a numbering, there is no ring.
- (c) What does (a) say about how a paper can be printed? In which order was it probably *found*?
- (d) Is there always only one such numbering? How many are there for the map of Problem 3, if one looks only at Lemma 1, (A), Lemma 2 and Remark 7?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Without a ring there is a box with nothing below it (go down until it ends). Give it the number 1, and take it out together with its arrows. What is left has no ring either. So it has such a box again, which gets the number 2. And so on until nothing is left. Take any arrow, from X to Y. As long as X is there, Y has something below it and cannot be taken out. So Y was taken out later than X, and has the larger number. ✓ (This is [induction](/math/advanced-algebra/induction/) over the number of boxes.)

(b) Along a ring the numbers would have to grow with every arrow, and at the end be back at the beginning. That is impossible.

(c) Every paper without a ring can be printed so that each thing comes before it is used. That is why it reads from the ground to the claim. *Most were probably found the other way round* (that is an S): somebody wanted the claim, asked what would be enough for it, and went down. So reading downwards is not against the grain of the paper. It is the grain.

(d) No. Lemma 1 and (A) come before Lemma 2, and Lemma 2 before Remark 7. Only the first two can change places, so there are 2 numberings.

**Check.** For (d): of the 24 orders of four boxes only those are allowed in which Lemma 2 is third and the remark last. That leaves 2 ✓.

**Answer:** (a) Take out a box with nothing below it, again and again. (b) The numbers cannot grow in a ring. (c) Printed upwards, found downwards. (d) No; 2.

</details>

**12.** "Let p be a prime number greater than 3. Then $$p^2 - 1$$ is divisible by 24."

- (a) Try it for p = 5, 7, 11.
- (b) Prove it. Mark each place where an assumption is used.
- (c) *Where is it used that p is a prime?* Write down the theorem that has really been proved.
- (d) Try it for 25 and 35.
- (e) Is the reverse of the theorem of (c) true?
- (f) In the same way: for which numbers n is $$n^4 - 1$$ divisible by 240?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 24, 48, 120. ✓

(b) $$p^2 - 1 = (p-1)(p+1)$$. *p is odd* (used!). So both factors are even, and they are neighbours among the even numbers, so one of them is divisible by 4. The product is divisible by 8. And *p is not divisible by 3* (used!). Of three numbers in a row, p − 1, p, p + 1, one is divisible by 3. It is not p, so it is one of the two factors. The product is divisible by 8 and by 3, so by 24, because 8 and 3 have no common divisor.

(c) Nowhere. It was used only that p is odd and not divisible by 3. A prime greater than 3 has both properties, but it has many others that nobody needed. The theorem says: *If n is divisible neither by 2 nor by 3, then n² − 1 is divisible by 24.*

(d) 624 = 26 · 24 ✓, and 1,224 = 51 · 24 ✓. Neither is a prime.

(e) Yes. If n were even, n² − 1 would be odd, and not divisible by 24. If n were divisible by 3, n² − 1 would leave the remainder 2 on division by 3. So it says "exactly if".

(f) 240 = 16 · 3 · 5. $$n^4 - 1 = (n^2-1)(n^2+1)$$. If n is divisible neither by 2 nor by 3, the first factor is divisible by 24 and the second is even: together 48. If n is not divisible by 5 either, then $$n^4$$ stands at 1 on the dial of 5 ([Fermat](/math/discrete-mathematics/inverses-fermat-and-euler/)). So: for all n that have no divisor in common with 30. For all others it is false, as in (e).

**Check.** n = 7: 2,400 = 10 · 240 ✓.

**Answer:** (c) If n is not divisible by 2 or 3. (d) 26 · 24 and 51 · 24. (e) Yes. (f) Exactly those without a common divisor with 30.

*An assumption that is not used is the best find in a proof.* Leave it out, and you have a stronger theorem for nothing.

</details>

**13.** Sometimes a claim stands firmly although a stone under it is unknown.

- (a) A paper proves: "If the conjecture C is true, then T." Another one proves: "If C is false, then T." What about T? What is its ground?
- (b) Are there two irrational numbers x and y for which $$x^y$$ is rational? Look at $$z = \sqrt2^{\sqrt2}$$, and at $$z^{\sqrt2}$$. You do not know whether z is rational.
- (c) On a bar of chocolate with at least two pieces two people play. In turn they pick a piece, and take away the whole rectangle of which it is the bottom left corner: the piece itself and all that lies not further left and not further down. Whoever takes the piece at the bottom left loses. Prove that the first player can always win.
- (d) What do you *not* know after (b) and (c)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) T is true. C is either true or false, and in both cases T follows. The ground consists of the grounds of the two proofs, and *C is not part of it*. It does not matter whether anybody will ever settle C.

(b) $$z^{\sqrt2} = \sqrt2^{\,\sqrt2\cdot\sqrt2} = \sqrt2^{\,2} = 2$$. If z is rational, take x = y = √2. If z is irrational, take x = z and y = √2, and get 2. *In both cases there are such numbers.*

(c) The game ends, and there is no draw. So one of the two can force a win. Suppose it is the second player. Then the second player has a good answer to every first move, also if the first player takes only the piece at the top right. But whatever this answer is, *the first player could have made that move at once*: the piece at the top right belongs to every such rectangle. Then the first player would sit in the place of the winner. Contradiction. So it is the first player.

(d) In (b): which of the two pairs is the right one. (Today one knows: z is irrational. But that is a much deeper theorem, and the proof does not need it.) In (c): *how* to win. For large bars nobody knows a simple rule.

**Check.** (c) for a bar of 2 × 2: take the top right piece. Two single pieces are left beside the bad one, and whatever the other one takes, you take the last of them ✓.

**Answer:** (a) True; C is not needed. (b) Yes. (c) Steal the answer. (d) Which one, and how.

</details>

## In a paper

Manindra Agrawal, Neeraj Kayal and Nitin Saxena, "PRIMES is in P", *Annals of Mathematics*, volume 160, 2004, pages 781 to 793. We read a preprint of the authors with nine pages.

**The task.** Is a given number prime? In [lesson 19.3](/math/discrete-mathematics/inverses-fermat-and-euler/) you met a quick test that may lie, and in [Paper Lab 19](/math/discrete-mathematics/paper-lab/) one that lies with a chance of at most one half. You can also try all divisors. That never lies, and for a number with 100 digits it takes longer than the world has existed. *Is there a test that is quick and never lies?* In August 2002 a professor in Kanpur and two students who had just finished their bachelor's degree put a paper on the internet that says yes.

You could not judge the last proof in it without a book on algebra. That does not matter. *You are going to do the first two rounds,* and at the end you will know more about this paper than most people who quote it.

**The claim.** The whole abstract is one sentence:

> We present an unconditional deterministic polynomial-time algorithm that determines whether an input number is prime or composite.

Three hard words. Each of them has an address, and you find the addresses in the introduction. It lists what was there before.

{% include figure.html name="an-words" caption="Each word of the abstract answers an older paper that lacked exactly this." %}

- Miller, 1975 (printed in 1976): quick and certain, "assuming the Extended Riemann Hypothesis". So with a condition. Hence *unconditional*.
- Solovay and Strassen, and Rabin: quick and without a condition, but with random choices. Hence *deterministic*.
- Adleman, Pomerance and Rumely, 1983: certain, without chance and without a condition, but the number of steps grows a little faster than any power of the number of digits. Hence *polynomial-time*.

*A good abstract is a list of answers to the introduction.* When you meet an adjective in a claim, ask whom it contradicts.

**Count along.** The algorithm has six lines. Here they are in our words. The input is a whole number n greater than 1, and log means the logarithm to base 2.

1. If n is a power $$a^b$$ with b > 1, answer "composite".
2. Find the smallest r for which the ring of n on the dial of r is longer than $$\log^2 n$$.
3. If some a ≤ r has a common divisor with n that is not 1 and not n, answer "composite".
4. If n ≤ r, answer "prime".
5. For a = 1 to $$\ell = \lfloor\sqrt{\varphi(r)}\,\log n\rfloor$$: if $$(X+a)^n \neq X^n + a$$, answer "composite". Here one calculates with polynomials in X, with coefficients on the dial of n, and $$X^r$$ counts as 1.
6. Answer "prime".

The *dictionary* you can fill in from Stage 19. The "ring" of n on the dial of r is the order $$o_r(n)$$ of lesson 19.3, the smallest k with $$n^k$$ at 1. φ is Euler's function. The little sign $$O^{\sim}$$, which appears everywhere in the paper, is defined in its Section 3: like O, but factors like log log n are swept under the carpet.

The *map* can be read off without understanding a single proof. One only has to look which lemma is named in which proof.

{% include figure.html name="an-aks" caption="The map of the paper. The claim of the title stands on the two theorems in the upper row. The right-hand part only concerns how quick the test is exactly." %}

**Work it.** Five steps. Do each one before you open it.

- (a) The heart is Lemma 2.1: if a and n have no common divisor, then n is prime *exactly if* $$(X+a)^n \equiv X^n + a$$ with coefficients on the dial of n. Test it for n = 7 and n = 9 with a = 1. Why is this lemma alone not yet a quick test?
- (b) Go through the algorithm for n = 31. (On the dial of 29, 31 stands at 2, and the ring of 2 there has the length 28. No smaller r will do.)
- (c) At step 4 there is a footnote: "Lemma 4.3 shows that r ≤ ⌈log⁵ n⌉, so Step 4 is relevant only when n ≤ 5,690,034." Check the number.
- (d) Lemma 5.2 is a deep theorem of Fouvry from 1985, cited and not proved. Suppose it were wrong. What falls? What happens to the title?
- (e) Before the paper comes to Lemma 5.2 it says: if a certain conjecture about "Sophie Germain primes" is true, the test needs only $$O^{\sim}(\log^6 n)$$ steps. And in the last section there is another conjecture, with which it would be $$O^{\sim}(\log^3 n)$$. Which mark do these two numbers get?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The coefficients of $$(X+1)^7$$ are 1, 7, 21, 35, 35, 21, 7, 1. On the dial of 7 only the two ones are left ✓. For n = 9 they are 1, 9, 36, *84*, 126, 126, *84*, 36, 9, 1, and 84 = 9 · 9 + 3 stands at 3. So 9 is caught ✓. *But for a number with 100 digits one would have to look at 10¹⁰⁰ coefficients.* That is why step 5 lets $$X^r$$ count as 1. Then there are only r coefficients. The price: now some composite numbers might get through, and the rest of the paper shows that none does if r is chosen well and one tries enough values of a. "Chosen well" is step 2: the ring of n on the dial of r must be long.

(b) $$\log^2 31 = 4.954^2 = 24.5$$, and the ring of length 28 is longer. So r = 29. Step 1: 31 is not a power. Step 3: no a ≤ 29 has a common divisor with 31. Step 4: 31 ≤ 29 is false. Step 5: φ(29) = 28, and $$\ell = \lfloor 5.29\cdot 4.954\rfloor = 26$$. For each a from 1 to 26 one has to raise a polynomial with 29 coefficients to the 31st power. Step 6: "prime". *To try the divisors 2, 3 and 5 is quicker by far.* For small numbers the algorithm is absurd.

(c) $$\log 5{,}690{,}034 = 22.44$$, and the fifth power of it is 5,690,033.6, rounded up 5,690,034 ✓. For the next number, 5,690,035, it is 5,690,033.9, and the rounded value is one too small. *The footnote is right to the last digit.* Somebody has really calculated it. A detail like this says something about the care of the authors.

(d) Follow the arrows up from Lemma 5.2. Only Theorem 5.3 falls: that $$O^{\sim}(\log^{15/2} n)$$ steps are enough. The algorithm still never lies (Theorem 4.1), and it is still polynomial (Theorem 5.1, with $$\log^{21/2} n$$). *The title stands.* The authors knew this very well. They thank Hendrik Lenstra because his remark has made the proof independent of this deep theorem. In the first version it was needed for the claim itself.

(e) Both numbers are **S**. (The step from the conjecture to the number is argued in the paper. So the sentence *with* its "if" is a P. The number without the "if" is not.) The first stands on a conjecture that nobody has proved. And about the second, the paper itself reports that Lenstra and Pomerance have given "a heuristic argument that suggests that the above conjecture is false". An honest paper prints that. But whoever writes "the authors show a test with $$\log^3 n$$ steps" has not read the page to its end.

**Check.** (b) with a computer: all 26 tests are passed. And for 91 = 7 · 13 already a = 1 fails ✓. (Step 3 would have found the 7 long before.)

**Answer:** (a) 7 passes, 9 is caught at 84; too many coefficients. (b) r = 29, 26 polynomials, "prime". (c) Exactly right. (d) Only the better exponent; the title stands. (e) S and S.

</details>

**What came out.** The question was old: Gauss had called it one of the most important of arithmetic in 1801. The answer went round the world in a week. Three things are worth knowing. The proof was checked by many people within days, because it is short and its map is so clear. In practice hardly anybody uses the algorithm: the tests with chance are much quicker, and a chance of error of $$2^{-100}$$ is smaller than the chance that the computer makes a mistake. And the paper did not break any code. To know *that* a number is composite does not mean to know its factors.

**Read closely.** Three things.

*First, two kinds of "easy".* The paper says "It is easy to see that $$o_r(n)$$ divides φ(r)", "It is trivial to see that the problem is in the class co-NP", "The following is trivial", "It is straightforward to calculate". Try each. The first is a lesson of Stage 19. The second has a word that you have not met. A question is in co-NP if every answer "no" has a short proof that anybody can check quickly. For "n is not a prime" a divisor of n is such a proof. The third is a proof in three lines, and it stands there. *An author who uses "trivial" and then still gives the proof is a friend.*

*Second, what the thanks tell.* Read the acknowledgments of this paper. The proof of Lemma 4.7 has an improvement by Lenstra, that of Lemma 4.8 comes from Kalai, Sahai and Sudan, and three people "and students of Deutsche Schuleracademie" are thanked "for pointing out an error in the proof of Lemma 4.3". So a course of school pupils had read the paper with a pencil, found a mistake, and written to the authors. *You are now in the position to do the same.*

*Third, what the paper is not sure of.* It says so everywhere, in small words: "This seems very likely", "However, some variant of the conjecture may still be true". Mark these with S while you read. They are not a weakness. They are the doors to the next paper, and more than one doctoral thesis has begun at such a sentence.

**Four things for a reader.**

- Look for an older paper behind each adjective of a claim.
- Read off the map before you read a proof. It costs a quarter of an hour, and afterwards you know which half of the paper you may leave out.
- Check a number that nobody would check. It tells you with whom you are dealing.
- Read the thanks and the footnotes. That is where people say what was difficult.

## In code

Optional. Nothing later depends on it.

The program keeps a map as a table: for each box the list of the boxes on which it stands. It puts the boxes in an order in which they can be printed, finds the ground of a claim, and says what falls if one box is taken away. The numbers are doubts, and the last lines give the two ends for each claim. The first map is Enid's page, the second is the paper from Kanpur.

```python
"""The map of a paper: order, ground, and what falls with a stone."""

POOL = {
    "corollary": ["theorem", "speed", "time"],
    "theorem": ["straight", "at once", "lemma 1", "lemma 2"],
    "lemma 2": ["Pythagoras"],
}
KANPUR = {
    "title": ["never lies", "polynomial"],
    "never lies": ["lemma 2.1", "lemma 4.9"],
    "lemma 4.9": ["lemma 4.7", "lemma 4.8"],
    "lemma 4.7": ["finite fields", "lemmas 4.5-6"],
    "lemma 4.8": ["lemmas 4.5-6"],
    "polynomial": ["lemma 4.3"],
    "lemma 4.3": ["lcm bound"],
    "exponent 7.5": ["Fouvry"],
}


def boxes(paper):
    found = list(paper)
    for below in paper.values():
        found += [b for b in below if b not in found]
    return found


def order(paper):
    """An order in which each box comes after all that it uses."""
    left, done = boxes(paper), []
    while left:
        ready = [b for b in left
                 if all(u in done for u in paper.get(b, []))]
        done += ready
        left = [b for b in left if b not in ready]
    return done


def ground(paper, claim):
    """The boxes below the claim that stand on nothing."""
    if claim not in paper:
        return {claim}
    return set().union(*(ground(paper, b) for b in paper[claim]))


def falls(paper, stone):
    """All that loses its support if the stone is taken away."""
    return [b for b in order(paper)
            if b != stone and stone in reach(paper, b)]


def reach(paper, box):
    below = set(paper.get(box, []))
    return below.union(*(reach(paper, b) for b in below))


if __name__ == "__main__":
    print("ground of the corollary:")
    print("  " + ", ".join(sorted(ground(POOL, "corollary"))))
    for stone in ("speed", "lemma 1"):
        print(f"without {stone}: " + ", ".join(falls(POOL, stone)))
    print("ground of the title:")
    print("  " + ", ".join(sorted(ground(KANPUR, "title"))))
    for stone in ("Fouvry", "lcm bound", "lemmas 4.5-6"):
        print(f"without {stone}: " + ", ".join(falls(KANPUR, stone)))
    doubts = {"at once": 0.90, "speed": 0.50, "straight": 0.30,
              "time": 0.00, "lemma 1": 0.00, "Pythagoras": 0.00}
    print("doubts about the ground, from below and from above")
    for claim in ("lemma 2", "theorem", "corollary"):
        d = [doubts[s] for s in ground(POOL, claim)]
        print(f"  {claim:10s} {max(d):4.0%} {min(1, sum(d)):6.0%}")
```

It prints:

```text
ground of the corollary:
  Pythagoras, at once, lemma 1, speed, straight, time
without speed: corollary
without lemma 1: theorem, corollary
ground of the title:
  finite fields, lcm bound, lemma 2.1, lemmas 4.5-6
without Fouvry: exponent 7.5
without lcm bound: lemma 4.3, polynomial, title
without lemmas 4.5-6: lemma 4.7, lemma 4.8, lemma 4.9, never lies, title
doubts about the ground, from below and from above
  lemma 2      0%     0%
  theorem     90%   100%
  corollary   90%   100%
```

If you take away the citation of Fouvry's theorem, one box falls with it. If you take away the bound for the least common multiple, which the paper takes from a note of four pages in the *American Mathematical Monthly*, the running time falls, and with it the title.

**Your turn.** The function that finds an order never ends if there is a ring. Write one that finds the ring and prints it. Try it with the bell and the radio of Problem 9, and then with a third, larger map.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def ring(paper):
    """Take out what stands on nothing. In what is left, walk down."""
    left = boxes(paper)
    while True:
        ready = [b for b in left
                 if not any(u in left for u in paper.get(b, []))]
        if not ready:
            break
        left = [b for b in left if b not in ready]
    if not left:
        return None
    path = left[:1]
    while path.count(path[-1]) == 1:
        path.append(next(u for u in paper[path[-1]] if u in left))
    return path[path.index(path[-1]):]


VALLEY = {"bell": ["radio"], "radio": ["bell"]}
MODEL = {
    "forecast": ["model"],
    "model": ["physics", "constants"],
    "physics": ["textbook"],
    "constants": ["fit"],
    "fit": ["data", "corrected data"],
    "corrected data": ["model"],
}
for name, paper in (("valley", VALLEY), ("model", MODEL), ("pool", POOL)):
    found = ring(paper)
    print(f"{name}:", " on ".join(found) if found else "no ring")
```

It prints, below the lines from above:

```text
valley: bell on radio on bell
model: model on constants on fit on corrected data on model
pool: no ring
```

First the program takes out all boxes that stand on nothing, again and again, as in Problem 11. If something is left at the end, each of its boxes stands on another one that is left. So from any of them one can go down for ever, and since there are only finitely many, one must come to a box where one has been before. What lies between the two visits is the ring.

</details>
