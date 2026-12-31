---
title: "Filling the Gaps"
description: "On the wall of a bicycle shop hangs a card with a formula for the length of a spoke. Above the formula stands 'it follows at once', and exactly on its most important sign there is an oil stain. Papers are full of such places: clearly, by symmetry, a short calculation shows. This lesson is about what to do there. You test the claim with numbers before you prove it, let every new sign tell you its tool, put a stone in the middle of the stream, and find out what the step has assumed without a word. You learn why no wind wheel takes more than 59 per cent of the wind, why nine people stand in a pharmacy that is fast enough, and you meet a gap that nobody could fill for more than a hundred years, because the sentence was false. In the paper two researchers show what a famous program for word meanings really calculates, and you fill in what stands behind 'after some simplification'."
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/reading-papers/anatomy-of-a-paper/
  - /math/trigonometry/any-triangle/
  - /math/differential-calculus/maxima-and-minima/
next:
  - /math/reading-papers/testing-a-claim/
---

## The problem

Bruna has taken over a bicycle shop. A customer wants a new wheel for tomorrow, and Bruna has to cut the spokes. A spoke that is two millimetres too long comes out on the other side of the rim and pierces the tube. One that is two millimetres too short does not hold in its nut. On the wall hangs a card that the former owner wrote, forty years ago.

> **Length of a spoke**
>
> R: from the middle of the wheel to the end of the spoke in the rim.
>
> r: from the middle of the hub to the hole in its flange.
>
> w: from the middle plane of the wheel to the flange.
>
> The wheel has n spokes, half of them on each side. Each one crosses k others of its own side, so it is turned by the angle α = 360° · k ÷ (n/2).
>
> *It follows at once* that L = √( R² + r² + w² ● 2Rr cos α ).

The black dot is a stain of oil. Below it is a plus or a minus. For Bruna's wheel the one gives 315 millimetres and the other 293.

- Which sign is it?
- And can one trust the rest of the card?
- What does "at once" mean here? Bruna does not see it at once.

You will read this sentence in every paper, in many forms: *clearly*, *it is easy to see*, *a short calculation shows*, *by symmetry*. The author has jumped over a stream and stands on the other side. The jump took the author an hour, long ago, or a minute, or it was never made. **You have to find your own way across.** This lesson shows how.

## Building the idea

### Step 1: Write down both banks

A gap has two banks. Copy the last line that you believe, and copy the line that is claimed. Nothing else, and on an empty sheet. Most people try to fill a gap while they look at the page, and the page pulls them on to the next sentence.

*This bank.* A wheel, a hub, a straight spoke between a hole here and a hole there. Four numbers are known: R, r, w and α.

*The other bank.* $$L = \sqrt{R^2 + r^2 + w^2 \;\bullet\; 2Rr\cos\alpha}$$

{% include figure.html name="fg-card" caption="What the letters on the card mean. On the left the wheel from the front: the spoke starts at the hub and is turned by the angle α before it reaches the rim. On the right the same spoke, seen so that its true length shows." %}

Now one question before any work: **what kind of step is it?** Is it a calculation, where the second line is the first one in another form? Is it an argument, where something is concluded? Or is it a definition or a measurement, where nothing is to be filled in? Here it is a calculation in geometry. So there must be a path of small steps, each of which has a name.

### Step 2: Test it before you prove it

Do not begin with the proof. First find out whether it is *worth* proving. That takes five minutes, and it saves the evening on which one tries to prove something false.

Look for cases in which you know the answer without the formula. Bruna finds three.

**No turn: α = 0.** The spoke runs straight outwards, from r to R. Seen from the front it has the length R − r. Then it also has to go across by w. So $$L^2 = (R - r)^2 + w^2 = R^2 + r^2 + w^2 - 2Rr$$. The cosine of 0 is 1. The card must give this, and so the sign is a **minus**.

**Half a turn: α = 180°.** Nobody builds this, but a formula does not know that. The spoke would start below the middle and end above it: R + r, and the cosine is −1. With the minus the card says $$R^2 + r^2 + w^2 + 2Rr$$ ✓.

**No hub: r = 0.** The spoke starts in the middle line. Then the turn cannot matter, and $$L^2 = R^2 + w^2$$ ✓. With r = 0 the angle drops out all by itself.

{% include figure.html name="fg-tests" caption="Three wheels for which one knows the answer. No turn, half a turn, and a hub without any width. The first one decides which sign stands below the oil." %}

Bruna can order now. The sign is found, and three cases speak for the card. *But they do not prove it.* All three are special. In each of them the triangle has gone flat, and it could be that the card is wrong exactly when it is not flat. A formula with $$\cos^3\alpha$$ in place of cos α would pass all three.

> **A test finds out which claims are dead. It cannot say that one is alive.**

Good places to test are always the same: put 0, put 1, put two things equal, let one thing grow without end, turn everything round. Then one case with ordinary numbers, measured or calculated by another way.

### Step 3: What is new on the other bank?

Now for the way across. Lay the two banks side by side and look for what is *new*. Every new sign had to come from somewhere, and mostly from one tool only.

On the card there are three new things.

| new | where it comes from |
| --- | --- |
| a root over a sum of squares | Pythagoras |
| w only as w², added | w stands at a right angle to the rest |
| 2Rr cos α, taken away | the law of cosines |

That is nearly the whole path, and Bruna has not calculated anything yet. This is how people with experience read "it follows at once". They do not see the proof. They see *which tool* it was, and that is why for them it is at once.

Here is a longer list of this kind. It is worth more than many proofs.

| suddenly there is … | try … |
| --- | --- |
| a minus between two squares | $$(a-b)(a+b)$$ |
| a bracket squared and a number left over | completing the square |
| $$1/(1-q)$$ | the sum of a geometric series |
| n! or a binomial number | counting, or the binomial theorem |
| a factor ½ with a pair i, j | each pair was counted twice |
| ln of a product, now a sum | the laws of logarithms |
| ≤ where = stood | the triangle inequality, or a term thrown away |
| an integral with a derivative moved | integration by parts |
| π in a sum or a chance | a circle, or a bell curve |
| ≈ where = stood | a series, cut off |
| an equation without the letter x | the derivative was set to 0 |

### Step 4: Put a stone in the middle

The stream is too wide for one jump. So look for a place in the middle: something that can be reached from here and from which one can reach the other side. *Give it a name.* That is the whole trick, and it is surprisingly strong.

To find it, walk **from both banks**. From this side: what can I calculate at all? From the other side: what would I need just before the last step?

*From the other side.* $$L^2 = w^2 + (\dots)$$. So just before the end there must have been a right triangle with the legs w and *something*. The square of this something is $$R^2 + r^2 - 2Rr\cos\alpha$$.

*From this side.* What is a length that belongs to the wheel seen from the front, where nobody sees w? The spoke as it looks from the front.

Both hands touch the same thing. Call it d: **the length of the spoke as seen from the front.** This is the stone.

$$\begin{aligned} d^2 &= R^2 + r^2 - 2Rr\cos\alpha \\[4pt] L^2 &= d^2 + w^2 \end{aligned}$$

{% include figure.html name="fg-banks" caption="The jump, and the same way with a stone in the middle. Each of the two short steps has a name of its own." %}

Two steps, and each one is a sentence that you know. The first is the law of cosines of [lesson 6.10](/math/trigonometry/any-triangle/), in the triangle with the sides R and r and the angle α between them. The second is Pythagoras, because the hub's flange lies w beside the middle plane, and "beside" means at a right angle.

**A gap is not closed by cleverness, but by the right thing in the middle.** Often it is a quantity that the author had, too, and did not mention because it does not appear in the result.

### Step 5: What did the step assume?

The two banks are joined. Now walk across once more, slowly, and ask at each stone: *what must be true so that this holds?* Here is what Bruna finds.

- The spoke is **straight**. A spoke that is bent around another one is a little longer.
- All ends in the rim lie **in the middle plane**. In many rims the holes sit two or three millimetres to the left and to the right in turns.
- The spoke starts in the **middle of its hole**. In truth its head hangs at the edge. The hole is 2.5 millimetres wide, so the length has to be taken 1.2 millimetres shorter.
- w is the same on both sides. At the back wheel it is not, for the gears need room.

None of this is a mistake in the proof. *The proof is right, and the wheel is a slightly different one.* The third point decides about Bruna's order. A proof that you have filled in yourself shows you such places. A formula that you have looked up does not.

And there is one more thing. The card has a *second* gap, and it is easy to miss because no signal word stands there. "Each one crosses k others, **so** it is turned by α = 360° · k ÷ (n/2)." Why? What do crossings have to do with an angle? The word "so" is the shortest of all. We will fill this gap below. It is the more beautiful one.

{% include viz.html type="function-plot" family="spokes" caption="A wheel with 32 spokes, one side of it, seen from the front. The strong line is one spoke. The thin ones lean the other way, and the dots are the places where it crosses some of them. On the right the triangle that gives the true length." %}

*Try it:* begin with k = 0. The spoke stands straight. Then count the dots for k = 1, 2, 3. Which length changes when you move the flange sideways, and which one does not? At k = 4 the spoke is turned by a quarter of a circle. Look at its first centimetres: it no longer starts outwards, and in practice it would lie across the heads of its neighbours.

### Step 6: Small words and what is behind them

The words with which authors announce a gap are not all the same. Each of them is a hint about what is missing.

| the page says | what is missing, mostly |
| --- | --- |
| clearly, obviously | one step that is true for a reason. Say the reason in five words |
| a short calculation shows | algebra, half a page. No idea is missing |
| after some simplification | the same, and there may be a shorter way |
| by symmetry | a swap that changes nothing. *Which* swap? |
| similarly, in the same way | the same proof with other letters. Does every line survive? |
| **without loss of generality** | the other cases can be turned into this one. How? |
| **it suffices to show** | "if this, then that". The arrow is missing |
| by continuity | something runs from below to above and must pass |
| for large n, for small x | a series was cut off. How large must n be? |
| by standard arguments | a proof from a textbook. You must know which |
| as the figure shows | one drawing. Does it look like that in all cases? |
| as is well known | a citation is missing |
| it is easy to see | nothing certain. Even the author may have believed it |

The more an author stresses how simple something is, the more worthwhile it is to look. That is not malice. What one has thought through ten years ago feels simple. *Therefore it says nothing about you if you do not see it.*

And how much must you fill in? Not everything. If you filled in every step of every paper, you would never finish one. Here is a rule that works:

> **You may leave a gap open if you can say in five words what joins its banks.**

"Law of cosines, then Pythagoras." Those are five words, and Bruna could stop there. If the five words do not come, then the gap is a real one. Then fill it, at least at the places on which the result stands.

### Step 7: When it does not close

It will happen. You have both banks, you have tested, you have looked for a middle stone, and there is no way across. Then ask these questions, in this order. The most frequent reason comes first.

1. **Did I read it properly?** An index, a bar, a small letter. Is the sign the one that I think it is? That was [lesson 20.2](/math/reading-papers/notation-you-have-never-seen/).
2. **Is a condition missing?** Perhaps it holds only for positive x, for large n, for independent things. Search two pages back for "throughout we assume".
3. **Is it a misprint?** Try the claim with numbers. If it is nearly true, by a factor of 2 or by a sign, then change it until it is true and see whether the rest of the paper goes with your version or with the printed one.
4. **Do I lack a tool?** Then somebody is cited, or a word stands there that you can look up. That is not a defeat. It is a reading list.
5. **Is it false?** That is rare, but it happens to good people. In Example 3 it lasted for more than a hundred years.

And set a limit. After an honest half hour write in the margin: *not closed. Between line 3 and line 4. I would need: …* Then read on **as if it were true**, and note what rests on it. On the map of [lesson 20.1](/math/reading-papers/anatomy-of-a-paper/) this is a stone with a question mark. Often the gap closes by itself ten pages later. And if not, you know *exactly* what you do not know, and that is a question that one can ask another person. "I do not understand the paper" is not one.

## Where the formula comes from

We fill both gaps of the card completely, so that nothing is left between the lines.

**The first gap: the length.** Look at the wheel from the front. The hole in the hub lies r from the middle, the end in the rim lies R from the middle, and the angle between the two directions is α. By the law of cosines the distance seen from the front is

$$d^2 = R^2 + r^2 - 2Rr\cos\alpha$$

Now the third direction. The hole in the hub lies w to the side of the middle plane, the end in the rim lies in it. "To the side" is at a right angle to everything that one sees from the front. So d and w are the legs of a right triangle, and the spoke is its long side:

$$L^2 = d^2 + w^2 = R^2 + r^2 + w^2 - 2Rr\cos\alpha$$

The card is right, with a minus below the oil. $$\square$$

**The second gap: the crossings.** One side of the wheel has n/2 spokes, and they start from n/2 holes at equal distances around the hub. Number these places 0, 1, 2, … around the circle. One place is the angle δ = 360° ÷ (n/2). In the rim there are just as many places for this side, and we number them in the same way, with the same directions.

Every second spoke leans forwards. It starts at the place i on the hub and ends k places *further on*, at i + k. The ones in between lean backwards: from j on the hub to j − k on the rim. So every spoke is turned by k places, and that is the angle

$$\alpha = k\,\delta = 360^\circ\cdot\frac{k}{n/2}$$

That is the formula on the card. But the card says something else: that each spoke *crosses k others*. Is this k the same number?

Take the spoke that starts at 0 and leans forwards, to k. Let another one start at j and lean backwards, to j − k. Now comes the idea. **Look at the line from the middle in the direction j/2, exactly between the two starting places.** Hold a mirror to it. The mirror sends the direction a to j − a. So it sends 0 to j, and it sends k to j − k. *The second spoke is the mirror image of the first one.*

{% include figure.html name="fg-mirror" caption="The spoke from 0 to 3 and one that starts at 1 and leans the other way. The line at 1/2 is a mirror between them. The first spoke passes the mirror, so its image passes there too, and that is the crossing." %}

When do a line and its mirror image meet? Exactly where the line reaches the mirror, for a point on the mirror is its own image. A spoke that does not reach the mirror stays on its side, and its image stays on the other.

The first spoke runs through all directions from 0 to k and through no others. So it reaches the mirror exactly if the direction j/2 is one of them. (The other half of the mirror points backwards, and a spoke that is turned by less than half a circle does not get there.)

$$0 < \frac j2 < k \qquad\text{and that is}\qquad 0 < j < 2k$$

The spokes that lean backwards sit at the places in between, so j is odd. The odd numbers between 0 and 2k are 1, 3, 5, …, 2k − 1. **There are exactly k of them.** And two spokes that lean the same way are turned copies of each other. They do not meet as long as each one runs outwards all the way. For then a spoke has only one point at each distance from the middle, and the point of its copy at the same distance is turned on by a fixed angle. So the two are never at the same place. $$\square$$

So the k of the crossings and the k of the turn are the same number, and a mechanic can *count* the angle: stand in front of the wheel, follow one spoke with the finger and count the others that it passes.

**Bruna's order.** The wheel has 32 spokes and is to be crossed three times. The former owner has measured R = 301, r = 29 and w = 35 millimetres.

$$\begin{aligned} \alpha &= 360^\circ\cdot\tfrac{3}{16} = 67.5^\circ \\[4pt] \cos\alpha &= 0.3827 \\[4pt] d^2 &= 90{,}601 + 841 - 6{,}681 = 84{,}761 \\[4pt] L^2 &= 84{,}761 + 1{,}225 = 85{,}986 \\[4pt] L &= 293.2 \end{aligned}$$

Less 1.2 for the edge of the hole, that is **292 millimetres**. On the side of the gears w is only 20, which gives 291.8 and so 290.6. *The wide side needs spokes that are longer by about one and a half millimetres.* And with the plus Bruna would have ordered 315, and every spoke would have come out of the rim by two centimetres.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** I copy both banks: the last line that I believe and the line that is claimed. I test the claim with 0, with 1, with equal things and with one ordinary case, and only then do I look for the way. What is new on the other side? Every new sign tells me its tool. If the jump is too wide, I walk from both ends and give a name to the thing where they meet. When it is closed, I go across once more and ask what it took for granted. If it does not close, I look for a misread sign, a missing condition, a misprint, a missing tool, and last of all for a false sentence. Then I write in the margin what I would need, and read on.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The leaflet about the wind wheel

Zdenka has a farm on a windy hill. A company offers a wind wheel with blades two metres long. "At a wind of 8 metres per second it delivers 3 kilowatts," says the leaflet. In a book on wind power Zdenka finds this:

> Far in front of the wheel the air has the speed v, far behind it the speed u. *Clearly* it passes through the wheel with the speed ½(v + u). *Therefore* the wheel takes the power
>
> $$P = \tfrac14\,\varrho A\,(v+u)(v^2-u^2).$$
>
> *A short calculation shows* that this is never more than 16/27 of the power $$\tfrac12\varrho Av^3$$ that the wind carries through the same circle.

ϱ is the density of the air, 1.2 kilograms per cubic metre, and A is the area of the circle that the blades sweep.

**Asked.** Is all this true? And can the leaflet be true?

**Plan.** There are three signal words and so three gaps. Take them one by one: both banks, test, what is new, the stone in the middle. At the end put in the numbers of the leaflet.

**Work.** *First gap: "clearly".* On this bank there are two speeds, v and u. On the other bank a third one, the speed at the wheel. Call it s. The claim is that s is exactly in the middle.

Test it: with u = v the wheel takes nothing away, and the air runs through it with v. The mean is v ✓. But why exactly the *mean*, for every other u? It could be any value in between. This is not clear at all.

What is new? A factor ½ and a sum v + u. *Where have you seen both together?* In $$\tfrac12(v^2 - u^2) = \tfrac12(v+u)(v-u)$$, and a half with a square of a speed is energy of motion. So the stone in the middle is probably the energy that the wheel takes, and perhaps it can be calculated in *two* ways.

Let m be the mass of the air that passes through the wheel each second.

- *By energy.* Each second the air comes with $$\tfrac12mv^2$$ and leaves with $$\tfrac12mu^2$$. The wheel takes the difference, $$\tfrac12m(v^2-u^2)$$.
- *By force.* Each second the air loses the momentum m(v − u). This is the force between air and wheel. The air at the wheel moves with s, and a force times the speed of the thing it acts on is a power: m(v − u) · s.

Both are the same power:

$$\begin{aligned} m\,(v-u)\,s &= \tfrac12\,m\,(v^2-u^2) \\[4pt] &= \tfrac12\,m\,(v-u)(v+u) \end{aligned}$$

Divide by m(v − u), which is not 0 as long as the wheel takes anything. What is left is s = ½(v + u) ✓. *"Clearly" was the only real idea of the whole passage.*

{% include figure.html name="fg-wind" caption="The air that will pass through the wheel. It becomes slower, and since no air is lost, the tube becomes wider. Half of the slowing happens in front of the wheel and half behind it." %}

*Second gap: "therefore".* How much air passes each second? A column with the area A and the length s, so m = ϱAs. Put m and s in:

$$\begin{aligned} P &= \tfrac12\,\varrho A\cdot\tfrac12(v+u)\cdot(v^2-u^2) \\[4pt] &= \tfrac14\,\varrho A\,(v+u)(v^2-u^2) \end{aligned}$$

That was one insertion. Five words: *mass is density times volume.*

*Third gap: "a short calculation".* What is new here is 16/27 and the word *never*. "Never more than" is a maximum. And 27 is 3 · 3 · 3. So we suspect, even before we begin, that something is best at **one third**. Divide by the power of the wind and call the ratio of the speeds x = u/v:

$$\frac{P}{\tfrac12\varrho Av^3} = \tfrac12(1+x)(1-x^2)$$

x lies between 0 and 1. At the ends the value is ½ and 0, and both ends can be understood. With x = 1 all the air runs through and keeps its energy. With x = 0 the wheel takes everything from the air that comes through, but it stands in the way so much that only half of the air comes through, for then s is ½v. *Whoever takes more from the air lets less of it in.* So the best place lies in between. There, multiply out and take the derivative:

$$\begin{aligned} f(x) &= \tfrac12\bigl(1 + x - x^2 - x^3\bigr) \\[4pt] f'(x) &= \tfrac12\bigl(1 - 2x - 3x^2\bigr) \\[4pt] &= \tfrac12\,(1+x)(1-3x) \end{aligned}$$

It is zero at x = ⅓, and there $$f = \tfrac12\cdot\tfrac43\cdot\tfrac89 = \tfrac{16}{27} = 0.593$$. That is more than at both ends, so it is the maximum ✓.

*The leaflet.* The circle has the area $$\pi\cdot2^2 = 12.57$$ square metres.

$$\begin{aligned} \tfrac12\varrho Av^3 &= \tfrac12\cdot1.2\cdot12.57\cdot8^3 = 3{,}860\text{ W} \\[4pt] \tfrac{16}{27}\cdot3{,}860 &= 2{,}288\text{ W} \end{aligned}$$

**Close.** The leaflet promises 3,000 watts, and no wheel of this size can take more than 2,288 from a wind of 8 metres per second, however good it is. *The leaflet is false, and Zdenka knows that without having seen the wheel.* The limit is called **Betz's law**, after Albert Betz, who published it around 1920. Frederick Lanchester had found it in England some years before.

Now look at the three signal words again. "Clearly" hid the idea. "Therefore" hid one line. "A short calculation" hid half a page without any idea. **The size of the word says nothing about the size of the gap.** And what did we assume? That all the air in the tube is slowed down equally and none slips between the blades, that nothing is lost to heat and whirls, and that the wheel stands alone. Losses make it only worse. But a wheel in a *funnel* catches the wind of the larger opening, and then A is the area of the funnel. If the leaflet had shown a funnel, Zdenka would have to calculate again.

### Example 2: Your move. Nine people in the pharmacy

Veit works in a small pharmacy with one counter. People complain about the waiting. An expert has written one page.

> Eighteen people come per hour, one by one and by chance. One person serves, twenty per hour on the average. Let $$p_n$$ be the share of the time in which n people are in the shop. *In the long run* $$18\,p_n = 20\,p_{n+1}$$. *It follows* that the shop is empty for a tenth of the time and that nine people are in it on the average. *Therefore* everybody stays for half an hour.

"Nonsense," says the owner. "Serving somebody takes three minutes, and we are faster than people come."

- (a) Fill the first gap: why is $$18\,p_n = 20\,p_{n+1}$$ in the long run? Think of the moments at which the number in the shop goes from n to n + 1, and of those at which it goes back.
- (b) Why is the shop empty for a tenth of the time?
- (c) Where do the nine people come from?
- (d) Fill in "therefore". Then find a second way to the half hour, which would convince the owner.
- (e) What did the page assume without a word? What happens with 19 people per hour, and what with 20?

Give it ten honest minutes before you open the parts.

<details class="check" markdown="1">
<summary>Part (a): the first gap</summary>

*Both banks.* Here: people come and go. There: an equation between two shares of time. *What is new?* The two sides belong to different numbers, n and n + 1. So it is about the *border* between them.

Watch for a long time, T hours. Look only at the steps from n to n + 1 and at the steps back.

{% include figure.html name="fg-line" caption="The number of people in the shop. Each border is crossed upwards and downwards by turns, so the two counts can differ by one at most." %}

After a step up over this border the next step over it must be one down. So the two counts differ by one at most, however long you watch. That is the stone in the middle.

- *Up:* only while n people are there, which is for $$p_nT$$ hours. In each of these hours 18 come. That makes $$18\,p_nT$$ steps.
- *Down:* only while n + 1 are there, for $$p_{n+1}T$$ hours, and 20 per hour are finished. That makes $$20\,p_{n+1}T$$ steps.

Divide by T. The difference of at most one, divided by T, goes to 0.

**Answer:** Over each border there are as many steps up as down.

</details>

<details class="check" markdown="1">
<summary>Part (b): a tenth of the time</summary>

From (a) follows $$p_{n+1} = 0.9\,p_n$$. So each share is nine tenths of the one before: $$p_n = 0.9^n\,p_0$$.

All shares together make 1, and that is a geometric series ([lesson 5.4](/math/advanced-algebra/infinite-geometric-series/)):

$$\begin{aligned} 1 &= p_0\,(1 + 0.9 + 0.9^2 + \dots) \\[4pt] &= \frac{p_0}{1 - 0.9} = 10\,p_0 \end{aligned}$$

**Answer:** $$p_0 = 0.1$$. In words: whoever serves has work for 18/20 of the time and nothing to do for the rest.

</details>

<details class="check" markdown="1">
<summary>Part (c): nine people</summary>

The average is $$0\,p_0 + 1\,p_1 + 2\,p_2 + 3\,p_3 + \dots$$. Another way to add the same: count each person in the shop once. The first person is there if there is *at least one*, the second if there are *at least two*, and so on. So the average is the sum of the chances for "at least m".

And at least m people are there for $$0.9^m$$ of the time, for the geometric series that begins at m is $$0.1\cdot0.9^m/(1-0.9)$$. So

$$\begin{aligned} L &= 0.9 + 0.9^2 + 0.9^3 + \dots \\[4pt] &= \frac{0.9}{1 - 0.9} = 9 \end{aligned}$$

**Answer:** Nine is what you get from 0.9 divided by the free tenth. *The small number below is what counts, and not the speed.*

</details>

<details class="check" markdown="1">
<summary>Part (d): half an hour, twice</summary>

*"Therefore"* is Little's law of [lesson 10.12](/math/integral-calculus/averages-and-accumulated-quantities/): number inside = arrivals per hour times stay. So 9 = 18 · W, and W = ½ hour.

*For the owner.* Whoever comes in meets nine people on the average. Each of them takes three minutes, and so do you: 10 · 3 = 30 minutes ✓. (Two things are silent here. A newcomer finds the average number, because people come *by chance* and not by a timetable. And the one at the counter needs three *more* minutes on the average, although they have already been there for a while. Part (e) says when that is so.)

**Answer:** 9/18 of an hour. The owner is right about the three minutes and wrong about the conclusion. *Being served takes three minutes, waiting for it takes twenty-seven.*

</details>

<details class="check" markdown="1">
<summary>Part (e): what the page did not say</summary>

*"18 per hour" also while many are waiting.* Nobody turns round at the door. In truth some do, and then the line is shorter.

*"20 per hour" at any moment.* The page counts as if the service were just as likely to end in the next minute whether it has just begun or has already lasted ten minutes. That is a service with very uneven lengths. If each one took *exactly* three minutes, five people would be there on the average instead of nine, and they would stay for a good 16 minutes. (That needs another calculation. A small simulation shows it, too.)

*"In the long run".* With 19 people per hour the ratio is 0.95. Then the average is 0.95/0.05 = 19 people, and everybody stays for an hour. **One more customer per hour, and the waiting doubles.** With 20 the ratio is 1. The geometric series has no sum, there is no balance, and the line grows and grows, though slowly.

**Answer:** Nobody leaves, uneven service, fewer arrivals than services. The last one is a condition without which the claim is false.

</details>

**Close.** The page was right, and it had four gaps in its last three sentences. None of them was deep. But only somebody who has filled them can answer the owner, and only they know which screws there are. The stay is 1/(20 − 18) of an hour, so what counts is the *difference*. Twenty-two services per hour in place of twenty would halve it. More even service would halve it almost, too. *Telling people to come a little less often* would do the same. The number nine alone says nothing about all that.

### Example 3: Off the usual path. Three columns out of marble

Ida is a stonemason. In the yard lie blocks of marble that have a triangle as their cross-section. Three round columns are to be cut out of each block, and together they should hold as much marble as possible. In an old book Ida reads:

> The three columns are largest when their circles touch each other and each circle touches two sides of the triangle. It is clear that otherwise marble would be wasted between them. If all sides of the triangle have the length a, each circle has the radius $$r = \tfrac{a}{4}(\sqrt3 - 1)$$.

**The wrong turn.** Ida wants to be careful and fills the gap. How does one get r? Along one side lie, one behind the other: from the corner to the point where the first circle touches, then from there to the point of the second circle, then on to the other corner. The middle piece is 2r. The circle in the corner sits on the line that halves the angle of 60 degrees, so each outer piece is r divided by tan 30°, that is √3 · r.

$$\begin{aligned} a &= 2\sqrt3\,r + 2r \\[4pt] r &= \frac{a}{2(\sqrt3+1)} = \frac a4\,(\sqrt3-1) \end{aligned}$$

It fits exactly. Ida puts in a = 60 centimetres, gets 10.98, draws it with the compass, and the circles touch. The book is right. Ida saws. The three circles cover 1,136 square centimetres of 1,559, and that is 73 per cent.

**What went wrong.** Ida filled *a* gap, but not *the* gap. It is now proved that circles which touch in this way have this radius. That they are the **largest** has not been proved. For that there is only the sentence with "it is clear". Ida has checked what can be calculated and has believed what cannot.

**How to notice.** Two signs.

- *Largest* is a word about **all** the other ways. A proof of it must speak about the others. Here no rival appears at all.
- The reason proves nothing. "Otherwise marble would be wasted between them." But marble is wasted in any case, here 27 per cent. A reason that would fit the opposite just as well is no reason.

**The right way.** If a gap with the word "best" does not close, then build *one* rival, as different as possible. Not a proof, only an attempt to win.

*The same triangle.* Put the largest circle in the middle, so that it touches all three sides. It has the radius $$a/(2\sqrt3) = 17.32$$. Put two small ones into two of the corners. Each has a third of the radius, 5.77.

$$\pi\,\bigl(17.32^2 + 2\cdot5.77^2\bigr) = 1{,}152$$

That is 73.9 per cent. *The rival wins*, by a hair. The sentence that was so clear is false.

*And now an extreme shape,* because at the extremes differences become large. A long thin triangle, 20 wide and 100 high. The touching circles have the radii 8.3, 4.8 and 4.8, together 357 square centimetres. Three circles in a row, each as large as possible, have 9.05, 7.41 and 6.07, together **546**. That is half as much again.

{% include figure.html name="fg-marble" caption="Above: the three touching circles, and a rival that is a little better. Below: a long thin triangle, where the rival wins by half as much again." %}

**Close.** This is not an invented story. Gian Francesco Malfatti set the problem in 1803, with marble and columns, and took it for granted that the touching circles are the best. Many mathematicians wrote about how to draw these circles. Only in 1930 did two of them notice that already in the triangle with equal sides another arrangement is better. In the 1960s calculations showed that the touching circles are not the best in *any* triangle, and the proof of that came later still. All of them had filled the gap that could be calculated. **When you cannot close a gap, change sides for a quarter of an hour, and try to break the claim.**

## What people get wrong

- **Proving before testing.** You calculate for an hour, and the claim was a misprint. *How to notice:* there is no number on your sheet yet.
- **Testing where the doubt cannot be seen.** With r = 0 the card is right for a plus and for a minus. *How to notice:* in your test the thing that you doubt has dropped out.
- **A stone that stands on the other bank.** You prove the claim by something that uses the claim. *How to notice:* ask each stone where it comes from. If the answer is "from the result", it does not carry.
- **Filling the gap that can be calculated and stepping over the other one.** That was Ida. *How to notice:* look for *best*, *every*, *only*, *never*. Such words need an argument about everything else.
- **"Similarly" read as "the same".** The second proof is the first one with other letters, except at one line, and there it breaks. *How to notice:* you have not written down the line that uses what is special about the first case.
- **Being ashamed.** The page says "clearly", you do not see it, and you read on without telling anybody. *How to notice:* you cannot say in five words what joins the two lines, and there is no mark in the margin.
- **Filling everything.** You have worked on page 2 for a week. *How to notice:* you could not say what the paper claims. Go back to the map, and fill only what the result stands on.

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more. Write your answer down before you open the solution.

### Warm-up

**1.** A book says: "Let $$x + \tfrac1x = 3$$. Then $$x^3 + \tfrac1{x^3} = 18$$ and $$x^4 + \tfrac1{x^4} = 47$$." It does not say why.

- (a) Fill the first gap without calculating x. What do you get when you raise the first line to the third power?
- (b) The second gap is too wide for one step. Which stone lies in the middle?
- (c) Test both with a number: one solution of the first line is $$x = \tfrac12(3+\sqrt5)$$.
- (d) Go one step further: what is $$x^5 + \tfrac1{x^5}$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Raise both sides to the third power (lesson 5.8). In the middle one x cancels each time.

$$\begin{aligned} 27 &= x^3 + 3x + \frac3x + \frac1{x^3} \\[4pt] &= x^3 + \frac1{x^3} + 3\Bigl(x + \frac1x\Bigr) \end{aligned}$$

The bracket is 3 again. So $$x^3 + \tfrac1{x^3} = 27 - 9 = 18$$.

(b) A fourth power is the square of a square. The stone is $$x^2 + \tfrac1{x^2} = 3^2 - 2 = 7$$. Once more: $$7^2 - 2 = 47$$.

(c) x = 2.61803 and 1/x = 0.38197. Third powers: 17.94427 + 0.05573 = 18. Fourth powers: 46.97871 + 0.02129 = 47.

(d) *What makes a fifth power?* A second times a third. $$7\cdot18 = x^5 + x + \tfrac1x + \tfrac1{x^5}$$, so the result is 126 − 3 = 123.

**Check.** The number 1/x becomes tiny in high powers. So $$x^5$$ alone must be almost 123: $$2.61803^5 = 122.99$$ ✓.

**Answer:** (a) 27 − 9. (b) $$x^2 + 1/x^2 = 7$$. (c) Both are right. (d) **123**.

</details>

**2.** Every line jumps from one form to another. Say in each case what is *new* on the right, and name the tool in at most five words. You need not prove anything.

- (a) $$x^2 - 6x + 2 \;\to\; (x-3)^2 - 7$$
- (b) $$1 + q + \dots + q^{n-1} \;\to\; \tfrac{1-q^n}{1-q}$$
- (c) $$\int_0^\infty xe^{-x}\,dx \;\to\; \int_0^\infty e^{-x}\,dx$$
- (d) $$\ln n! \;\to\; \ln 1 + \ln 2 + \dots + \ln n$$
- (e) $$\lvert x - z\rvert \;\to\; {\le}\; \lvert x-y\rvert + \lvert y-z\rvert$$
- (f) $$\sum_{i<j} x_ix_j \;\to\; \tfrac12\sum_{i\ne j}x_ix_j$$
- (g) One of the six holds only under a condition that is not written there. Which one?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) New: a square with a number left over. *Completing the square.* Half of −6 gives the −3, and 9 has to be taken back: 2 − 9 = −7.

(b) New: a fraction with 1 − q below. *Sum of a geometric series.*

(c) New: the x is gone. The derivative has moved from one factor to the other. *Integration by parts.* The edge term $$-xe^{-x}$$ is 0 at both ends, and nobody has mentioned that.

(d) New: a sum where a product stood. *Logarithm of a product.*

(e) New: a letter y that occurs twice with opposite signs, and a ≤. *Insert zero, then triangle inequality.* That is −y + y. This stone is one of the most used in all proofs.

(f) New: a factor ½ and all pairs. *Every pair is counted twice.*

(g) Line (b). For q = 1 the right side is 0/0. The left side is then n.

**Check.** One number each is enough for a test: (a) x = 0 gives 2 and 9 − 7 ✓. (b) q = 2, n = 3 gives 7 and −7/−1 ✓. (f) For the numbers 1, 2, 3: 2 + 3 + 6 = 11 and ½ · 22 ✓.

**Answer:** Square, geometric series, parts, logarithm, zero and triangle, counted twice. The condition q ≠ 1 is missing in (b).

</details>

**3.** Test before you prove. Two of these four claims are false. Find them with special cases, and say for the false ones how one could repair them.

- (a) $$V = \tfrac{\pi h}3(R^2 + Rr + r^2)$$ is the volume of a bucket with the height h and the radii R above and r below.
- (b) $$F = \sqrt{s(s-a)(s-b)(s-c)}$$ is the area of a triangle with the sides a, b, c, if s is half of the perimeter.
- (c) $$\tfrac1{1\cdot2} + \tfrac1{2\cdot3} + \dots + \tfrac1{n(n+1)} = \tfrac n{n+2}$$.
- (d) One pipe fills a tub in a minutes, another one in b minutes. Both together need $$\tfrac14(a+b)$$ minutes.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *Two equal things:* r = R is a cylinder, and the formula gives πhR² ✓. *A zero:* r = 0 is a cone, and it gives ⅓πhR² ✓. Nothing speaks against it. (It is true.)

(b) *Flat:* for a + b = c the area must be 0. Then s = c, and the last factor becomes 0 ✓. The same for the two other sides ✓. *One ordinary case:* 3, 4, 5 has a right angle and the area 6. The formula, with s = 6: √(6 · 3 · 2 · 1) = √36 = 6 ✓. (It is true, and it is very old. It bears the name of Heron.)

(c) *n = 1:* on the left ½, on the right ⅓. **False.** Repair: calculate a few cases. n = 1, 2, 3 give ½, ⅔, ¾. So it should be n/(n + 1).

(d) *Two equal pipes:* half of the time, a/2 ✓. That looks good. *An extreme:* let the second pipe only drip, so that b is huge. Then both together need almost a. The formula grows without end. **False.** Repair: add the *speeds*, 1/a + 1/b. So it is ab/(a + b).

**Check.** The repaired (d) with a = b gives a²/2a = a/2 ✓, and for a huge b it goes to a ✓. The repaired (c) is a sum in which almost everything cancels, because 1/(n(n+1)) = 1/n − 1/(n+1).

**Answer:** (c) and (d) are false. In (d) the first test passed. *Two equal things is the most comfortable test, and it sees the least.*

</details>

**4.** "Without loss of generality" is a promise: the other cases can be turned into this one. Decide in each case whether the promise holds, and name the swap.

- (a) For all numbers a and b the larger one is $$\tfrac12(a + b + \lvert a-b\rvert)$$. *W.l.o.g. let a ≥ b.*
- (b) For all positive a and b we have $$a^3b \ge ab^3$$. *W.l.o.g. let a ≥ b.*
- (c) In every triangle the square of the perimeter is at least $$12\sqrt3$$ times the area. *W.l.o.g. let the longest side be 1.*
- (d) We look for the zeros of $$ax^2 + bx + c$$ with a ≠ 0. *W.l.o.g. let a = 1.*
- (e) We look for the smallest value of $$ax^2 + bx + c$$ with a > 0. *W.l.o.g. let a = 1, for we can divide by a.*

<details class="check" markdown="1">
<summary>Solution</summary>

(a) **Holds.** Swap a and b. "The larger one" does not change, a + b does not change, and $$\lvert a-b\rvert$$ does not change. So the claim for (b, a) is the same claim.

(b) **Does not hold.** Swap a and b, and the claim turns round into its opposite. With a = 1 and b = 2 it says 2 ≥ 8. The proof for a ≥ b is correct, but the claim is false.

(c) **Holds.** Enlarge the triangle by a factor s. The square of the perimeter grows by s², and so does the area. So the claim is true for the enlarged one exactly if it is true for the first one. Choose s so that the longest side becomes 1.

(d) **Holds.** Divide by a. A zero stays a zero.

(e) **Does not hold**, not with this swap. Divide by a and the values change. The *place* of the lowest point stays, but its *height* does not. For $$2x^2 + 4$$ it is 4, for $$x^2 + 2$$ it is 2.

Another swap keeps the promise. Stretch the x-axis, that is put $$x = y/\sqrt a$$. Then

$$ax^2 + bx + c = y^2 + \tfrac{b}{\sqrt a}\,y + c$$

Both sides take the same values, so they have the same smallest one, and $$2x^2 + 4$$ becomes $$y^2 + 4$$. *So do not ask only whether there is a swap. Ask which one is meant.*

**Check.** The question is always the same: *what do I do with the other cases, and does the claim survive it?* In (d) and (e) it is the same operation. What survives depends on what is asked.

**Answer:** Yes, no, yes, yes, no.

</details>

**5.** Many papers say: "C is a constant that may change from line to line." Here is such a place.

> The program needs $$T(n) = 3n + 40\sqrt n + 7$$ steps. So $$T(n) \le Cn + C\sqrt n \le Cn$$.

- (a) As it stands, the last step is false for every positive C. Give each C a number of its own, so that all is true for every n ≥ 1.
- (b) What is the smallest C for which T(n) ≤ Cn for every n ≥ 1?
- (c) And if we only care about n ≥ 10,000?
- (d) Now this: "Let T(1) = 1 and T(n) = T(n − 1) + 1. *Claim:* T(n) ≤ C for all n. *Proof by induction:* T(n) = T(n − 1) + 1 ≤ C + 1 ≤ C." The claim is false, for T(n) = n. Where is the gap that cannot be filled?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$7 \le 7n$$, so $$T(n) \le 10n + 40\sqrt n \le 40n + 40\sqrt n$$. That is the first line with $$C_1 = 40$$. And $$\sqrt n \le n$$ for n ≥ 1. So it is at most $$80n$$, and $$C_2 = 80$$.

(b) Divide by n: $$3 + 40/\sqrt n + 7/n$$. This falls as n grows, so it is largest at n = 1: 3 + 40 + 7 = 50. *The proof gave 80, and 50 is enough.* Such proofs do not care about that, and the reader should know it.

(c) At n = 10,000: 3 + 0.4 + 0.0007 = 3.4007.

(d) In (a) there were **two** lines, and so two constants. Here there is one line for *every n*, and in each of them C becomes larger by 1. After n steps it is C + n. "May change from line to line" allows finitely many changes that do not depend on n. In an induction C has to be the *same* on both sides.

**Check.** Test the induction with C = 5: T(5) = 5 ≤ 5 ✓, T(6) = 6 ≤ 6, but not ≤ 5 ✗.

**Answer:** (a) 40 and 80. (b) **50**. (c) 3.4007. (d) C + 1 ≤ C. The constant grows with n, so it is none.

</details>

### In the wild

**6.** Once a month Petra repairs things in the community centre, free of charge. On Saturday five people come at the same time. Their things need 40, 10, 25, 5 and 15 minutes, in this order. Everybody waits until their own thing is finished. In a guide for such meetings Petra reads: "*Clearly* the short repairs must come first, if people are to wait as little as possible on the average."

- (a) How long does a person wait on the average in the order in which they came, and how long with the short ones first?
- (b) Fill in "clearly". Look at two *neighbours* in the line, of which the longer one comes first, and swap them. Who waits longer now, who waits less?
- (c) You now know: every order that is not sorted can be improved. Why does it follow that the sorted one is the best? Compare it with this: "Every whole number except 1 can be made larger by squaring it. So 1 is the largest whole number."
- (d) The thing with 25 minutes belongs to a family of three, who all wait. What is the best order now?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "As little as possible" is a claim about all 120 orders. A proof must say something about each of them. A swap of neighbours is the smallest change, and it is enough.

(a) As they came they are finished after 40, 50, 75, 80 and 95 minutes. The sum is 340, on the average 68. Sorted, 5, 10, 15, 25, 40, they are finished after 5, 15, 30, 55 and 95. The sum is 200, on the average **40 minutes**.

(b) Let a come directly before b, with a > b. After the swap the b is finished earlier by a minutes, and the a later by b minutes. For everybody else nothing changes, because the two together take as long as before. So the sum falls by a − b. It really becomes smaller. (This is called an **exchange argument**, and it is behind many rules for the best order.)

(c) First a small gap in "you now know". Does every line that is not sorted have two *neighbours* in the wrong order? Yes: if each one were at most as long as the next, the times would rise from the first to the last, and the line would be sorted. Now the main question. *Because there is a best one.* There are only 120 orders, and among finitely many numbers one is the smallest. This best order cannot be improved. So it is not among the unsorted ones, and only the sorted one is left. For the whole numbers the same argument fails at exactly this place: *there is no largest one.* From "every other one can be improved" nothing follows until you know that a best one exists. (That was problem 11 in [lesson 2.7](/math/reading-and-reasoning/contradiction-and-contrapositive/).)

(d) Swap neighbours again, a before b, with $$g_a$$ and $$g_b$$ people. The people of b gain a minutes each, the people of a lose b minutes each. The swap helps if $$a\,g_b > b\,g_a$$, that is $$a/g_a > b/g_b$$. So sort by **minutes per person**: 5, 25/3 = 8.3, 10, 15, 40.

**Check.** All seven people together wait 5 + 3 · 30 + 40 + 55 + 95 = 285 minutes. With the family in fourth place it would be 5 + 15 + 30 + 3 · 55 + 95 = 310 ✓.

**Answer:** (a) 68 and 40 minutes. (b) The sum falls by a − b. (c) Because among finitely many orders one is the best. (d) 5, 25, 10, 15, 40.

</details>

**7.** On market days Gesa sells strawberries in baskets. A basket costs Gesa 2.10 euros and is sold for 3.60. What is left in the evening is given away. In a course for market sellers there was one line: "It follows at once that the right amount is the one that is enough on $$\tfrac{3.60-2.10}{3.60}$$ of all days." That is 42 per cent. Gesa finds this absurd: "Then I am sold out on more than half of the days!" Here is how many baskets people wanted on the last twenty market days:

12, 14, 15, 17, 18, 18, 20, 21, 22, 23, 24, 25, 26, 28, 30, 31, 33, 36, 40, 47

- (a) Test the line at two extremes: a basket that costs almost nothing, and one that costs almost 3.60.
- (b) Fill the gap. Do not write down the whole profit. Ask only about *one more basket*.
- (c) How many baskets should Gesa bring, if the future is like these twenty days? The average is 25.
- (d) A jam maker offers 1.40 for each basket that is left. What changes?
- (e) What does the calculation leave out?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The best amount is where one step more no longer pays. That is a derivative set to zero, only for whole baskets.

(a) If a basket costs almost nothing, the fraction is almost 1: bring so many that you never run out ✓. If it costs almost 3.60, it is almost 0: each basket left over eats up the profit of many others (at a cost of 3.50 that of 35 others), so bring very few ✓.

(b) Gesa has q − 1 baskets in the car and thinks about one more. It costs 2.10 in any case. It brings 3.60 if at least q are wanted, and otherwise nothing. So it pays exactly as long as

$$3.60\cdot P(\text{at least } q \text{ wanted}) > 2.10$$

The chance must be above 2.10/3.60 = 0.583. So one stops where on 58 per cent of the days the last basket is sold, and on **42 per cent there is enough for everybody** ✓. *One more basket* was the stone in the middle.

(c) At least 22 were wanted on 12 of the 20 days: 0.60, that is above 0.583, and the twenty-second basket pays. At least 23 were wanted on 11 days: 0.55. It does not pay. So 22 baskets, and that is *fewer* than the average. (And the 42 per cent? 21 baskets are enough on 8 of the 20 days, 40 per cent, and 22 on 9 days, 45 per cent. With whole baskets one takes the smallest amount that reaches the 42.)

(d) An unsold basket now loses only 2.10 − 1.40 = 0.70, and one that is missing still costs 1.50 of profit. One more pays as long as the chance is above 0.70/(0.70 + 1.50) = 0.318. At least 28 were wanted on 7 days (0.35), at least 29 on 6 (0.30). So 28 baskets.

(e) Customers who find nothing twice go elsewhere. That is a cost, too, and it speaks for more. And twenty days are few. The numbers do not know what the weather will be.

**Check.** The profit on the twenty days, on the average: with 22 baskets 25.62 euros, with 21 it is 25.56 and with 23 it is 25.50 ✓.

**Answer:** (a) All and almost none ✓. (b) The last basket must bring as much as it costs. (c) **22**. (d) 28. (e) Annoyed customers, and only twenty days.

</details>

**8.** Tjark has a stick of dry spaghetti and a book of puzzles. "A stick is broken at two places that are chosen by chance. The chance that the three pieces can form a triangle is ¼. *Proof.* They cannot exactly if one piece is longer than half of the stick. For the first piece this has the chance ¼. *By symmetry* it is the same for the other two. So the chance is 1 − ¾."

- (a) Why does the triangle fail exactly then?
- (b) Where does the first ¼ come from?
- (c) "By symmetry": for the last piece this is easy, for you can turn the stick round. But the middle piece has two broken ends and the others have only one. Is it really the same for the middle one?
- (d) Why may one add the three chances?
- (e) On the next day Tjark breaks the stick once, by chance, and then breaks the *longer* piece once, by chance. "By symmetry it is ¼ again." Is it?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "By symmetry" is a claim about a swap that changes nothing. The question is always *which* swap.

(a) Three pieces form a triangle if each one is shorter than the two others together. The two others together are the rest of the stick. So each one must be shorter than half.

(b) The first piece is longer than half if *both* breaks lie in the right half: ½ · ½ = ¼.

(c) Yes, but it takes an idea. **Bend the stick into a ring**, and glue the ends. Choose *three* places on the ring by chance and cut. The first cut only opens the ring into a stick, and the two others are breaks by chance on it. On the ring the three places are all of the same kind, and so are the three pieces between them. No piece is "the middle one". So all three have the same chances ✓.

(d) Because no two pieces can both be longer than half. Such chances may be added.

(e) No. The longer piece has a length L between ½ and 1, and every value is equally likely. The second break must leave both parts below ½. That is a stretch of the length 1 − L in the middle of a piece of the length L. The chance is (1 − L)/L, and on the average

$$\begin{aligned} 2\int_{1/2}^1\Bigl(\frac1L - 1\Bigr)dL &= 2\ln2 - 1 \\[4pt] &= 0.386 \end{aligned}$$

Where does the symmetry break? The two breaks are no longer of the same kind. The second one knows where the first one was.

**Check.** 0.386 is more than 0.25, and it should be: whoever breaks the longer piece takes away the main reason for failing. In 400,000 breaks with a computer the shares were 0.249 and 0.385 ✓.

**Answer:** (b) Both breaks in the right half. (c) Yes, seen on a ring. (e) No, it is **2 ln 2 − 1 = 0.386**.

</details>

**9.** Hauke and Malin inherit a field. It is a triangle with sides of 300, 400 and 500 metres, and all round it stands an old hedge. They want to divide the field by *one straight line*, so that both get the same area *and* the same length of hedge. The surveyor says: "*By continuity* there is such a line." And leaves.

{% include figure.html name="fg-field" caption="The field. The dashed line divides the area into halves, but not the hedge. When it is turned, both lengths change." %}

- (a) Choose a direction. Why is there exactly one line with this direction that divides the area into halves?
- (b) Walk along this line and call f the length of hedge on your left minus the length on your right. Now turn slowly by 180 degrees and always use the line that halves the area. What is f at the end, compared with the beginning?
- (c) Finish the proof. Which property of f do you need? What if the field had bays?
- (d) Find the line. It cuts off a corner. Let p and q be the lengths along the two sides, measured from this corner. Which two equations hold? Try all three corners.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "By continuity" nearly always means the theorem of [lesson 8.7](/math/limits-and-continuity/continuity-and-the-intermediate-value-theorem/): something runs from below zero to above zero, so it passes zero. The work lies in finding this something.

(a) Push the line from one side of the field to the other. The area behind it grows from 0 to the whole, without a jump and without a rest. So it is one half exactly once.

(b) After 180 degrees it is the *same line*, only you walk along it the other way. Left and right have changed places. So f is now **minus** what it was.

(c) If f is 0 at the beginning, we are done. Otherwise it has one sign at the beginning and the other at the end. As f changes *without a jump*, it is 0 somewhere in between. There both have the same hedge, and the same area anyway. For a field without bays there is no jump. With bays the line can lie along a whole piece of the hedge at one moment, and in the next moment this piece is on the other side. Then f may jump over the zero.

(d) The hedge is 1,200 metres long, the area is ½ · 300 · 400 = 60,000 square metres. So

$$p + q = 600 \qquad \tfrac12\,p\,q\,\sin\gamma = 30{,}000$$

with the angle γ in the corner.

- *The right angle*, sin γ = 1: pq = 60,000 gives 473 and 127. One of the sides would have to be 473 long. There are only 300 and 400. ✗
- *Between 400 and 500*, sin γ = 3/5: pq = 100,000. But two numbers with the sum 600 have a product of at most 90,000. ✗
- *Between 300 and 500*, sin γ = 4/5: pq = 75,000. Then p and q are $$300 \pm \sqrt{15{,}000}$$, so 177.5 and 422.5 ✓. Both fit.

So go **177.5 metres** along the side of 300 and **422.5** along the side of 500.

**Check.** ½ · 177.5 · 422.5 · 0.8 = 29,998 ✓, and the rest of the hedge is 122.5 + 400 + 77.5 = 600 ✓.

**Answer:** (b) −f. (c) f must not jump. (d) From the corner between 300 and 500: 177.5 and 422.5 metres. It is the only such line.

</details>

**10.** Jesper builds a bridge of planks over a ditch, 4 metres wide. A small cart is to cross it. Its two axles are 2 metres apart, and each one presses on the planks with 1,000 newtons. In a leaflet Jesper reads: "Planks are bent most when the load stands in the middle. *So it suffices* to check the middle position."

How strongly the wood is bent at a place is measured like this: *force of the left support times the distance from it*, as long as no other load lies between them. The planks hold up to 1,100 newton metres.

- (a) First only one load of 1,000 newtons, at the distance x from the left. The left support then carries 1,000 · (4 − x)/4. Show that for one load the leaflet is right.
- (b) Now the cart, with its middle exactly on the middle of the bridge. What does the left support carry, and how strongly is the wood bent under the first axle?
- (c) Let the first axle stand at x, between 0 and 2. Find the bending under it, and its largest value.
- (d) Where did the leaflet's argument break? What does the symmetry of the bridge really say about the middle position?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "It suffices" is an arrow: *if it holds in the middle, then it holds everywhere.* That needs a reason, and the reason was made for one load.

(a) Under the load the bending is $$M = 1{,}000\cdot\tfrac{x(4-x)}4 = 250\,x(4-x)$$. The product of two numbers with the fixed sum 4 is largest if both are 2. That is the middle, and M = 1,000 newton metres ✓.

(b) The axles stand at 1 and at 3. By symmetry each support carries 1,000 newtons. Under the first axle: 1,000 · 1 = **1,000** newton metres. That is below 1,100, and the leaflet says: safe.

(c) The two axles stand at x and x + 2. The left support carries

$$\begin{aligned} &1{,}000\cdot\tfrac{4-x}4 + 1{,}000\cdot\tfrac{2-x}4 \\[4pt] &= 500\,(3-x) \end{aligned}$$

So under the first axle M = 500 x(3 − x). It is largest at x = 1.5, and there it is 500 · 2.25 = **1,125** newton metres. *The planks do not hold.* It happens when the cart stands half a metre beyond the middle.

(d) With one load, "the load in the middle" and "the place with the strongest bending in the middle" are the same thing. With two axles the strongest bending is under *one* of them, and that one is not in the middle. The symmetry says only this: a position and its mirror image are equally bad. So the middle is a *special* position. **It can be the worst, and it can just as well be a valley between two worst ones.** Here it is a valley: x = 1.5 is bad, its mirror image x = 0.5 is just as bad for the second axle, and x = 1 in between is better.

**Check.** At x = 1 the formula in (c) gives 500 · 1 · 2 = 1,000, as in (b) ✓. At x = 0 the first axle stands on the support: 0 ✓.

**Answer:** (a) 1,000 at x = 2. (b) 1,000. (c) **1,125** at x = 1.5, more than the wood can bear. (d) Symmetry finds candidates. It does not say whether they are peaks or valleys.

</details>

### Stretch

**11.** A book proves with Euclid that there are infinitely many primes (lesson 2.7). Then it says: "*In the same way* one shows that infinitely many primes leave the remainder 3 on division by 4."

- (a) Do it. Suppose that $$p_1, \dots, p_k$$ are all of them, and look at $$N = 4\,p_1p_2\cdots p_k - 1$$. Which remainder does N leave, and what does that say about its prime divisors?
- (b) Test it with 3, 7 and 11.
- (c) "And in the same way for the remainder 1." Try $$N = 4\,p_1\cdots p_k + 1$$, and start with the list that has only the 5. What happens? Which line of (a) does not survive?
- (d) Repair it. Take $$N = (2\,p_1\cdots p_k)^2 + 1$$, and show: an odd prime p that divides $$m^2 + 1$$ leaves the remainder 1 on division by 4. Fermat's theorem from lesson 19.3 helps.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) N is one less than a multiple of 4, so it leaves the remainder 3. It is odd, so all its prime divisors are odd and leave 1 or 3. If they *all* left 1, their product would leave 1 as well, for 1 · 1 = 1. But N leaves 3. So at least one prime divisor leaves the remainder **3**. It is not on the list, because each number on the list divides N + 1 and so does not divide N. The list was not complete.

(b) 4 · 231 − 1 = 923 = 13 · 71. The 13 leaves 1, the 71 leaves 3 ✓, and 71 is new.

(c) 4 · 5 + 1 = 21 = 3 · 7. The number leaves the remainder 1, but *neither* divisor does. What broke is the line "if all left 1, the product would leave 1", turned round. We would need: if all left 3, the product could not leave 1. But 3 · 3 = 9 leaves 1. *Threes can hide in pairs, and ones cannot.*

(d) p divides m² + 1, so $$m^2$$ leaves the same remainder as −1 on division by p. Raise this to the power (p − 1)/2:

$$m^{p-1} \equiv (-1)^{(p-1)/2} \pmod p$$

By Fermat the left side is 1, for p does not divide m. So the power of −1 must be 1 as well, because for an odd p the numbers 1 and −1 are different. So (p − 1)/2 is even, and p − 1 is a multiple of 4 ✓. Now N is odd and larger than 1. Each of its prime divisors leaves the remainder 1 and is not on the list. The proof is repaired.

**Check.** The list with only the 5: 10² + 1 = 101, a prime, and it leaves 1 ✓. With 5 and 13: 130² + 1 = 16,901, also a prime that leaves 1 ✓.

**Answer:** (a) One prime divisor leaves 3 and is new. (c) 21 = 3 · 7, because 3 · 3 leaves 1. (d) With a square instead. *"In the same way" was true once and false once, and nothing on the page tells which.*

</details>

**12.** From a book on light: "A body without dents turns in the air, every direction being equally likely. The sun stands straight above. *Then its shadow on the ground has on the average a quarter of its surface.* For a small flat piece has a shadow of half its area on the average, and every point of the shadow is covered twice."

- (a) Fill in "half its area". When a piece with the area a is turned by the angle θ against the ground, its shadow is a · $$\lvert\cos\theta\rvert$$. Why is the average of $$\lvert\cos\theta\rvert$$ exactly ½, and not for example 2/π? Think of the slices of a ball in [lesson 10.11](/math/integral-calculus/areas-volumes-and-lengths/), which all have the same amount of skin.
- (b) Fill in "covered twice". Where do you need that there are no dents?
- (c) Put both together.
- (d) Test it: a ball, and a cube with the edge 1. What are the smallest and the largest shadow of the cube?
- (e) A grown person has about 1.8 square metres of skin. Is the average shadow 0.45?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) "Every direction equally likely" means: the arrow that stands at a right angle on the piece points to a place on a sphere, and every place has the same chance. θ is the angle between this arrow and the vertical, so cos θ is the *height* of the place on a sphere with the radius 1. Belts of equal height have equal areas on a sphere. So *every height between −1 and 1 is equally likely*, and the size of the height is on the average ½ ✓. The value 2/π would come out if every *angle* were equally likely. That is something else: around the poles there is little room.

(b) Take a ray of the sun that hits the body. Without dents it enters once and leaves once. So it passes the surface exactly twice, and the point below it gets the shadow of two pieces. (Rays that only touch the edge do not count. Together they make a line without an area.) With a dent a ray could enter and leave twice.

(c) Add the shadows of all small pieces. On the average that is ½ of the whole surface. In this sum the shadow of the body has been counted twice. So 2 · shadow = ½ · surface, and shadow = ¼ · surface ✓.

(d) *Ball:* the shadow is always πR², and a quarter of 4πR² is πR² ✓. *Cube:* 6/4 = 1.5. The smallest shadow is 1, when a face lies flat. The largest is √3 = 1.73, when the cube stands on a corner ✓.

(e) Less. A person has dents: between the arms and the body, between the legs. There a ray passes through skin four or six times, so the sum counts some places more than twice.

**Check.** A sheet of paper is a body with almost no thickness. Its surface is front *and* back, 2a. A quarter is a/2, and that is what (a) says for one flat piece ✓.

**Answer:** (a) All heights are equally likely. (b) In once, out once. (c) ½ = 2 · ¼. (d) πR² and **1.5**, between 1 and 1.73. (e) No, less than 0.45.

</details>

**13.** Here is a proof that something false is true.

> **Claim.** In every triangle ABC the sides AB and AC are equal.
>
> **Proof.** Draw the line that halves the angle at A, and the line that stands at a right angle on the middle of BC. They meet in a point P. From P go at right angles to AB and to AC, to the points E and F. (1) *By symmetry* AE = AF and PE = PF. (2) PB = PC, for P lies above the middle of BC. (3) So the right-angled triangles PEB and PFC are equal, and EB = FC. (4) *As the figure shows,* AB = AE + EB and AC = AF + FC. So AB = AC.

{% include figure.html name="fg-false" caption="The figure that belongs to the proof. It is wrong." %}

- (a) Check the lines (1), (2) and (3). Which ones are true?
- (b) Take AB = 5, AC = 8, BC = 6. Then the claim is certainly false. Call AE = AF = s and EB = FC = t. Which two equations with 5 and 8 are possible, and what are s and t?
- (c) So where do E and F really lie? Draw it.
- (d) How could you have found the gap without knowing the solution?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) All three are true. (1) The line that halves the angle is a mirror. It swaps the directions of AB and AC, so it swaps the two perpendiculars. (2) P lies on the mirror between B and C. (3) Both triangles have a right angle, equally long longest sides and one more equal side. By Pythagoras the third sides are equal too.

(b) s + t = 5 and s + t = 8 cannot both hold. So one of the two is a *difference*. With

$$s - t = 5 \qquad s + t = 8$$

we get s = 6.5 and t = 1.5. In words: s is half of the sum of the two sides, t is half of their difference.

(c) AE = 6.5 is longer than AB = 5. So **E lies outside the side, beyond B**. F lies on AC, 6.5 from A. And P does not lie inside the triangle but below BC.

{% include figure.html name="fg-true" caption="The true position for the sides 5, 8 and 6. One foot falls outside the triangle." %}

(d) Line (4) speaks of a figure. A figure is *one* case, and here it is drawn by hand. Test with an extreme triangle: AB very short, AC very long. Draw it with care, and the foot E lies far beyond B. Or ask of each line whether it uses more than the words say. "AB = AE + EB" says silently: *E lies between A and B.*

**Check.** 6.5 − 1.5 = 5 ✓ and 6.5 + 1.5 = 8 ✓. If AB = AC, then t = 0, and both feet lie in B and C. Then the claim is true.

**Answer:** (a) (1) to (3) are true. (b) **s = 6.5 and t = 1.5**. (c) E lies outside, F inside. (d) By a second figure. *The gap was hidden in the drawing, and there one looks last.*

</details>

## In a paper

Omer Levy and Yoav Goldberg, "Neural Word Embedding as Implicit Matrix Factorization", *Advances in Neural Information Processing Systems* 27, 2014, pages 2177 to 2185.

**The task.** In 2013 a small program called word2vec made a stir. It reads a large amount of text and gives each word a list of a few hundred numbers. Words with similar meanings get similar lists. Everybody used it, and hardly anybody could say in one sentence *what it calculates*. The two authors ask exactly that. Their answer is a formula of one line, and the way to it takes half a page. That half page has four gaps, and all of them can be closed with what you know.

**The idea.** The program plays a game. It is shown a pair of words, for example *tea* and *cup*, and has to guess: did these two stand near each other in the text, or did somebody make the pair up? For every true pair, k made-up ones are thrown in, and for these the second word is drawn from a hat that holds all second words of the text.

Each word w has a list $$\vec w$$, each neighbour c a list $$\vec c$$. The guess "true" gets the chance

$$\sigma(\vec w\cdot\vec c) = \frac1{1+e^{-\vec w\cdot\vec c}}$$

The paper writes #(w, c) for the number of times that the pair occurs, #(w) and #(c) for the number of times that w and c occur in pairs, and $$\lvert D\rvert$$ for the number of all pairs. The program tries to make this as large as possible. It is formula (2) of the paper:

$$\begin{aligned} \ell = \sum_w\sum_c\ &\#(w,c)\,\bigl(\log\sigma(\vec w\cdot\vec c) \\[4pt] &+ k\,\mathbb E_{c_N}[\log\sigma(-\vec w\cdot\vec c_N)]\bigr) \end{aligned}$$

And the answer, formula (7): when ℓ is largest, then

$$\vec w\cdot\vec c = \log\frac{\#(w,c)\cdot\lvert D\rvert}{\#(w)\cdot\#(c)} - \log k$$

The logarithm is a relative of an old friend. It is called the **pointwise mutual information**, PMI for short. It asks how much more often two words stand together than chance would bring them together. In [lesson 14.16](/math/probability-and-statistics/information-entropy-cross-entropy-and-divergence/) you compared a table with the one that would hold if the two things had nothing to do with each other. For each field you took the logarithm of "real share divided by expected share", and the mean of these logarithms was the mutual information. The PMI is this logarithm for *one* field. *A network that hardly anybody understood calculates a quantity that people have used for words since 1990.*

**Count along.** A tiny text has twenty pairs, two words and three neighbours.

| word | cup | hot | wet | all |
| --- | --- | --- | --- | --- |
| **tea** | 6 | 3 | 1 | 10 |
| **rain** | 0 | 1 | 9 | 10 |
| **all** | 6 | 4 | 10 | 20 |

*Tea* and *cup* occur together 6 times. By chance alone one would expect 10 · 6/20 = 3. So the ratio is 2, and for k = 1 the program should arrive at log 2 = 0.693. For *tea* and *wet*: seen once, expected 5 times, and log ⅕ = −1.609.

**Work it.** Five steps. Do each one before you open it.

- (a) *From (2) to (3).* In the paper the second half suddenly begins with $$\sum_w \#(w)\,(\dots)$$. Where did the sum over c go?
- (b) *From (3) and (4) to (5).* "Combining equations 3 and 4 reveals the local objective for a specific (w, c) pair." Write $$x = \vec w\cdot\vec c$$, A for the number of times a pair was seen, and B = k · #(w) · #(c)/$$\lvert D\rvert$$. Show that this pair contributes $$A\log\sigma(x) + B\log\sigma(-x)$$. What is B in words?
- (c) "We compare the derivative to zero, and *after some simplification*, arrive at" the quadratic equation $$e^{2x} - \bigl(\tfrac AB - 1\bigr)e^x - \tfrac AB = 0$$. Fill this in. Then look for a shorter way that needs no quadratic equation.
- (d) Is it really a *maximum*? And what happens for *rain* and *cup*, which never stood together?
- (e) In a later section the authors put a simpler table in place of the best one: they take every negative number and write a 0. They call it SPPMI. Table 1 says how much ℓ gets worse by that, for k = 1: 0.00009 per cent. Calculate it for the tiny text.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Both banks: here a double sum over w and c, there only over w. What is new: #(w) in place of #(w, c). *The bracket behind it does not depend on c.* The expectation has its own letter, $$c_N$$, and that one is used up inside. So for a fixed w the bracket is a common factor, and $$\sum_c\#(w,c) = \#(w)$$, for each occurrence of w has some neighbour. Five words: *the average ignores the c.*

(b) (3) has two parts. In the first one the pair (w, c) occurs once, with the factor #(w, c) = A. In the second one the expectation is written out. It is a sum over all neighbours $$c_N$$, each with the share $$\#(c_N)/\lvert D\rvert$$. Our c is one of them. So our x occurs there with the factor $$k\cdot\#(w)\cdot\#(c)/\lvert D\rvert = B$$ ✓. In words: **A is how often the pair was seen, and B is how often it was made up**, on the average.

(c) First the derivative of log σ(x). By the chain rule it is σ′/σ, and σ′ = σ(1 − σ) from lesson 9.6. So it is 1 − σ(x), and that is σ(−x). For log σ(−x) it is −σ(x). So the derivative is zero when

$$A\,\sigma(-x) = B\,\sigma(x)$$

*The way of the paper:* write both as fractions with $$e^x$$ and multiply everything out.

$$\begin{aligned} \frac A{1+e^x} &= \frac B{1+e^{-x}} \\[4pt] A + Ae^{-x} &= B + Be^x \end{aligned}$$

Times $$e^x$$ and divided by B, this is the quadratic equation ✓. Its solutions are $$e^x = -1$$, which cannot be, and $$e^x = A/B$$.

*The shorter way:* σ(x) divided by σ(−x) is $$e^x$$, for $$\tfrac{1+e^x}{1+e^{-x}} = e^x$$. So $$e^x = A/B$$ stands there at once. *The false solution −1 was made by the multiplying.*

*And a way without any derivative.* The program sees this pair A + B times, and A of them are true. The best thing it can say is the share of the true ones, A/(A + B). So $$\sigma(x) = \tfrac A{A+B}$$, and that is $$x = \log\tfrac AB$$. **This is the stone in the middle that the page does not mention, and with it one sees the result before calculating.** Then log(A/B) = PMI − log k, because k stands in B ✓.

(d) The slope is Aσ(−x) − Bσ(x). As x grows, the first part falls and the second one grows. So the slope falls all the time, and there is only one place with slope 0, and it is a **maximum** ✓. But for this A must be above 0. For *rain* and *cup* A = 0, and the slope is −3σ(x): *always negative*. The further x goes down, the better, and there is no best value. The formula says the same: log 0. So formula (7) holds for pairs that were seen. For the others the program would run and run, if one let it.

{% include figure.html name="fg-hills" caption="What one pair contributes, for three pairs of the tiny text. Two hills with a top, and one that rises to the left without an end." %}

(e) With k = 1. At the best place a pair contributes $$A\log\tfrac A{A+B} + B\log\tfrac B{A+B}$$. At x = 0 it is −(A + B) · log 2.

| pair | A | B | best | with 0 |
| --- | --- | --- | --- | --- |
| tea, cup | 6 | 3 | −5.73 | the same |
| tea, hot | 3 | 2 | −3.37 | the same |
| tea, wet | 1 | 5 | −2.70 | −4.16 |
| rain, cup | 0 | 3 | 0 | −2.08 |
| rain, hot | 1 | 2 | −1.91 | −2.08 |
| rain, wet | 9 | 5 | −9.12 | the same |

Together −22.83 and −26.54. That is worse by 3.70, or **16 per cent**. *Not 0.00009.*

</details>

**What came out.** The authors had a proof *and* a use for it. If one knows what the network is heading for, then one can write the table down directly, without a network. On two of the usual tests for the meaning of words the simple table was better than the network, and also on one of two tests with puzzles of the kind "man is to woman as king is to …". On the other one the network stayed ahead.

**Read closely.** Three things.

*The condition stands in half a sentence.* "For sufficiently large dimensionality d (i.e. allowing for a perfect reconstruction of M)," each product may be chosen freely. That is the assumption on which all rests. If the lists are too short, the products hang together, and then one cannot make each pair the best it could be. In practice the lists are short, a hundred to a thousand numbers for 189,533 words. So (7) says where the network *would like to go*, and not where it arrives. Table 1 shows it: with a thousand numbers ℓ is still 7.40 per cent away from the best.

*A slip.* In the line above (6) stands $$\#w\cdot\#(c)$$, once without brackets. It means #(w). You would not lose a minute over it, because (6) has it right.

*A gap that we could not close.* 0.00009 per cent is very little. Where a pair was never seen, the best value is −∞ and costs nothing, while a 0 costs log 2 each time. Let u be the share of the made-up pairs that never occur in the text. Then the 0 costs at least $$k\cdot u\cdot\lvert D\rvert\log2$$, and the whole best ℓ is at most $$(k+1)\,\lvert D\rvert\log2$$ in size, for that is what x = 0 everywhere would give. So the deviation is at least

$$\frac{k}{k+1}\,u$$

For k = 1 the printed number would mean that u is below 0.0000018. *Fewer than two made-up pairs in a million would be new.* But the paper itself builds on the opposite: that such a pair "is likely to result in an unobserved (w, c) pair". We tried it with a novel, *Pride and Prejudice* by Jane Austen, with two neighbours on each side and all of its words. The deviation was 37 per cent for k = 1 and 321 per cent for k = 15, where the table says 0.00002. A novel is not an encyclopedia of 1.5 billion words. And a footnote of the paper says that ℓ was not calculated in full but estimated, from 10 million seen pairs drawn by chance and one made-up pair for each of them. That does not close the gap. It only turns u into a share of these 10 million, and fewer than twenty of them would be new. What the paper does not say is which number the best table has for a pair that was never seen: −∞, as the formula wants, or a 0, as in a table where only the filled fields are stored. So we do what Step 7 says and write in the margin: *not closed; we would need the rule for unseen pairs in the best ℓ.* Formula (7) does not rest on this. The sentence that the simple table is "a near-perfect approximation of the optimal solution" does.

**Four things for a reader.**

- Give short names to long things. With A and B a page of brackets became one line.
- "After some simplification" can hide a detour. The authors print the way that they went, not the shortest one.
- Ask of every maximum: is there one at all, for *all* values that can occur? The 0 in the table is the case to try.
- Close the gaps on which the claim rests. For the others a note in the margin is enough, if it says exactly what is missing.

## In code

Optional. Nothing later depends on it.

Step 2 as a program. It gets two banks, throws a thousand cases by chance at them, and reports the first one in which they differ. The true length of a spoke is calculated in another way, as the distance of two points in space.

```python
"""Test a step before you prove it: put numbers into both banks."""
import math
import random


def fails(near, far, draw, tries=1000):
    """The first case in which the two banks differ, or None."""
    random.seed(1)
    for number in range(1, tries + 1):
        case = draw()
        if not math.isclose(near(*case), far(*case),
                            rel_tol=1e-9, abs_tol=1e-9):
            return number, case
    return None


def spoke(R, r, w, turn):
    """The true length: the distance of two points in space."""
    hole = (r * math.cos(turn), r * math.sin(turn), w)
    return math.dist((R, 0, 0), hole)


def card(sign):
    """The formula on the card, with one of the two signs."""
    def length(R, r, w, turn):
        return math.sqrt(R * R + r * r + w * w
                         + sign * 2 * R * r * math.cos(turn))
    return length


def wheel():
    """An ordinary wheel, chosen by chance."""
    return (random.uniform(200, 320), random.uniform(10, 60),
            random.uniform(10, 50), random.uniform(0, math.pi))


def flat_wheel():
    """The same without any hub: r = 0."""
    R, r, w, turn = wheel()
    return R, 0.0, w, turn


def whole():
    return (random.randint(1, 50),)


def small_sum(n):
    return sum(1 / (j * (j + 1)) for j in range(1, n + 1))


CLAIMS = (
    ("card with plus, r = 0", spoke, card(+1), flat_wheel),
    ("card with plus", spoke, card(+1), wheel),
    ("card with minus", spoke, card(-1), wheel),
    ("sum = n / (n + 2)", small_sum, lambda n: n / (n + 2), whole),
    ("sum = n / (n + 1)", small_sum, lambda n: n / (n + 1), whole),
)


def main():
    print("claim                    in 1,000 cases")
    for name, near, far, draw in CLAIMS:
        found = fails(near, far, draw)
        if found is None:
            print(f"{name:<24} stands")
        else:
            number, case = found
            shown = ", ".join(f"{x:.4g}" for x in case)
            print(f"{name:<24} fails at case {number}: {shown}")


if __name__ == "__main__":
    main()
```

It prints:

```text
claim                    in 1,000 cases
card with plus, r = 0    stands
card with plus           fails at case 1: 216.1, 52.37, 40.55, 0.8013
card with minus          stands
sum = n / (n + 2)        fails at case 1: 9
sum = n / (n + 1)        stands
```

Look at the first line. The *wrong* card passes a thousand tests, because in all of them r was 0. A thousand tests of the wrong kind are worth nothing. And "stands" does not mean "proved". It only means: now it is worth looking for the way.

**Your turn.** Let the program of the paper climb. For a pair with A = seen and B = expected, begin at x = 0 and go uphill in small steps, 0.1 times the slope $$A\,\sigma(-x) - B\,\sigma(x)$$. Compare the place after 100 and after 10,000 steps with log(A/B). Take the pairs (6, 3), (3, 2), (1, 5) and (0, 3).

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def sigma(x):
    return 1 / (1 + math.exp(-x))


def climb(seen, expected, steps):
    """Walk uphill on seen*log(sigma(x)) + expected*log(sigma(-x))."""
    x = 0.0
    for _ in range(steps):
        x += 0.1 * (seen * sigma(-x) - expected * sigma(x))
    return x


print("seen  expected   100 steps  10,000 steps  log(seen/expected)")
for seen, expected in ((6, 3), (3, 2), (1, 5), (0, 3)):
    known = f"{math.log(seen / expected):.3f}" if seen else "none"
    print(f"{seen:>4}{expected:>10}{climb(seen, expected, 100):>12.3f}"
          f"{climb(seen, expected, 10000):>14.3f}{known:>20}")
```

It prints, below the lines from above:

```text
seen  expected   100 steps  10,000 steps  log(seen/expected)
   6         3       0.693         0.693               0.693
   3         2       0.405         0.405               0.405
   1         5      -1.609        -1.609              -1.609
   0         3      -3.335        -8.004                none
```

Three pairs arrive after a hundred steps and stay. The fourth one never arrives. It has no top to reach, and it walks more and more slowly: ten times as many steps bring it only about 2.3 further, and that is log 10. If you stop the program, you see a number like −8.0 that looks like a result. *It is only the place where it stood when you stopped it.*

</details>
