---
title: "Stage 19 Mixed Practice"
description: "Twenty-four problems from the whole stage on discrete mathematics, in no order and without labels, each with a complete solution. A cleaning robot that forgets two thirds of the floor, a flood warning for a thousand households, three buoys that never flash together, twelve drums of paint and one bad one, a puzzle that half of America could not solve, a doorman with a small memory, a party with five couples, the fifth card and two libraries that compare a thousand million bits with one postcard. Nobody says which lesson to take. You practise the question that comes first: what is being counted here, and what stays the same?"
kind: practice
level: Advanced
time: 5 h
math: true
prereqs:
  - /math/discrete-mathematics/counting-arguments/
next:
  - /math/discrete-mathematics/paper-lab/
---

In a lesson on remainders the problems are about remainders. Outside, a robot leaves stripes on the floor, an exam plan does not work out, or somebody asks whether two files are the same. Nothing about it says "take a dial". Discrete mathematics has few formulas and many disguises, so here the choosing is most of the work.

This page has twenty-four problems from all eight lessons, in no order.

## How to work

The four moves stay the same, in writing:

1. **Asked.** A number, a plan, a "yes, always", or a "no, never"?
2. **Plan.** Take the smallest case and do it by hand. Then go down this list:
   - **Something comes round.** Then only what is left over counts. How large is the dial?
   - **When do two of them meet?** Look at the gcd, and ask whether they meet at all.
   - **It should be undone.** Look for the partner. For powers it is on the dial of φ(n).
   - **The job falls into smaller jobs of the same kind.** Write T(n), and see which row costs most.
   - **How long does it take?** Choose one step and count it. If one round is dear and the next ones are cheap, ask who pays.
   - **Things that go together in pairs.** Points and lines. Count the ends.
   - **It has to exist.** What are the things, and what are the boxes?
   - **It seems to be impossible.** Look for something that no move changes.
3. **Work.** To say "at least seven" and "seven suffice" are two different proofs. Give both.
4. **Close.** Test the smallest case again. Then ask: *what did I take for granted about the world, and what happens if it is not so?*

Every solution opens with a line called **Recognise it**. It says what in the wording gives the method away. Read it even where you were right.

Do them in two sittings of twelve.

## Problems 1 to 12

**1.** *The shortest way.* For each of these there is a way that needs hardly any work. Say which, and give the result.

- (a) The greatest common divisor of 123,456 and 123,459.
- (b) Today is Thursday. Which day is it in 1,000 days?
- (c) The last digit of $$7^{222}$$.
- (d) The inverse of 8 on the dial of 63.
- (e) A job of the size n is split into 9 jobs of the size n/3, and the splitting and joining costs n². How does the cost grow?
- (f) Seven people are to form a group in which everybody knows exactly three others. Is that possible?
- (g) A graph has 100 points, no rings, and falls into 6 lumps. How many lines has it?
- (h) How many of the numbers from 1 to 600 are divisible neither by 4 nor by 6?
- (i) A bar of chocolate with 6 · 4 pieces is broken into single pieces. Each break divides one lump in a straight line. How many breaks are needed at least?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** In none of them does one have to calculate what the wording suggests. Ask each time what may be thrown away.

(a) A common divisor also divides the difference, which is 3. Both have a sum of digits that is a multiple of 3. So **3** (lesson 19.1).

(b) Throw away whole weeks: 1,000 = 142 · 7 + 6. Six days after Thursday, or one day before: **Wednesday** (lesson 19.2).

(c) The last digits of the powers of 7 are 7, 9, 3, 1, and then again. On the dial of 4, 222 stands at 2. So **9** (lesson 19.3).

(d) 8 · 8 = 64, which is 1 on this dial. So **8** undoes itself (lesson 19.3).

(e) From row to row the work is multiplied by 9/3² = 1. All rows are alike, and there are about $$\log_3 n$$ of them: **n² log n** (lesson 19.5).

(f) That would be 7 · 3 = 21 line ends, an odd number. **No** (lesson 19.7).

(g) A tree has one line fewer than points, and there are six trees: 100 − 6 = **94** (lesson 19.7).

(h) 600 − 150 − 100, and give back the multiples of 12 (not of 24): + 50. So **400** (lesson 19.8).

(i) Each break makes exactly one lump more, whatever you do. From 1 lump to 24 it takes **23** breaks, never more and never fewer. (This is how a number of lumps works in lesson 19.7, too.)

**Check.** (h) in one block of 12: only 4, 6, 8 and 12 fall out, so 8 of 12 remain, and 600 · 8/12 = 400 ✓.

**Answer:** (a) 3. (b) Wednesday. (c) 9. (d) 8. (e) n² log n. (f) No. (g) 94. (h) 400. (i) 23.

</details>

**2.** *Six dances on the dial.* Twelve people stand in a circle at the places 0 to 11. On a sign, everybody goes from place x to place f(x). The camera above sees only the ways, not the directions. Six such pictures:

{% include figure.html name="mp19-dances" caption="Six dances. A line joins the place where somebody starts to the place where they end. Whoever stays has a ring round the point. The place 0 is at the top, and the numbers go round clockwise." %}

These are the rules, in another order:

- A: x + 5
- B: x²
- C: 5x
- D: 2x
- E: −x
- F: 7x
- G: x + 7

Questions:

- (a) Seven rules and six pictures. Which picture belongs to which rule?
- (b) After which dances does everybody have a place alone? How do they get back in one step?
- (c) For x + 5 the dance is repeated again and again. After how many dances is everybody back home? For which k in "x + k" does it take exactly 4 dances?
- (d) In x² four people stay where they are. Why four?
- (e) In the dance 2x: where can you end up if it is repeated often?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Goes round" is a dial. Who stays, who swaps, and where nobody arrives tells the rule.

(a) Look first at 1. From the rule you know where it goes.

| picture | rule | sign |
| --- | --- | --- |
| 1 | C | 1 swaps with 5, four stay |
| 2 | E | mirror, 0 and 6 stay |
| 3 | A and G | all ways equally long |
| 4 | D | only even places are reached |
| 5 | F | odd ones go across |
| 6 | B | 0, 1, 4, 9 stay |

A and G share a picture. For x + 7 is x − 5: the same ways, walked the other way round.

(b) After A, C, E, F and G. There the factor has no divisor in common with 12 (or nothing is multiplied at all). A is undone by G and G by A. C, E and F undo themselves, since 5 · 5 = 25, 11 · 11 = 121 and 7 · 7 = 49 all stand at 1. In 2x and x² people tread on each other's feet: 0 and 6 both land at 0.

(c) x + 5: the ring has 12/gcd(5, 12) = 12 places, so after **12** dances. For exactly 4 dances 12/gcd(k, 12) must be 4, so gcd(k, 12) = 3: **k = 3 and k = 9**.

(d) x² = x must hold on the dial of 3 *and* on the dial of 4. On each of them only 0 and 1 do it. By the two addresses of lesson 19.3 that gives 2 · 2 = **4** combinations: 0, 1, 4 and 9.

(e) After two dances everybody stands at a multiple of 4: at 0, 4 or 8. And there 4 and 8 change places for ever. *A tail of at most two steps, and then a ring.* The factor 4 in 12 is used up after two doublings, and what remains is the doubling on the dial of 3.

**Check.** Count the ways in picture 4: 12 people start, 0 stays, and 4 and 8 swap on one line. So there are 11 − 1 = 10 different lines ✓.

**Answer:** (a) 1 C, 2 E, 3 A and G, 4 D, 5 F, 6 B. (b) A, C, E, F, G. (c) 12; k = 3 or 9. (d) Two choices on each of two dials. (e) At 0, or back and forth between 4 and 8.

</details>

**3.** *The robot that forgets two thirds.* Mads has bought a cheap cleaning robot. It has no map. It drives straight on at 45 degrees, and at a wall it is reflected like a ball. It cleans a strip 30 centimetres wide. The room is 8.4 by 6.0 metres. The robot starts in a corner, and when it runs into a corner, it switches itself off. Calculate with units of 10 centimetres: a floor of 84 by 60. Take the robot as a point that runs right up to the wall, and lay the strip half to its left and half to its right.

{% include figure.html name="mp19-robot" caption="The start of the journey. At each wall the robot is thrown back." %}

- (a) How long is the way until it runs into a corner, how many walls does it hit before that, and which corner is it?
- (b) At most what part of the floor is clean then?
- (c) Mads pushes a wardrobe aside, and now the room is 8.3 metres long. What changes?
- (d) What do you say to somebody who says "it bounces about at random, and so in the end it gets everywhere"?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Back and forth" in two directions at once: two movements that come round. *When do they meet?*

(a) Look at the two directions one by one. After t units to the side (and at the same time t units up) the robot is at a side wall whenever t is a multiple of 84, and at an upper or lower wall whenever t is a multiple of 60. It is in a corner when both hold: at the least common multiple, 84 · 60/12 = **420**. The way is 420 · √2 units, so **59.4 metres**.

Until then it has crossed the room 420/84 = 5 times lengthwise and 420/60 = 7 times across. So it hits 4 + 6 = **10 walls** in between. Both numbers of crossings are odd, so it ends in the **opposite corner**.

{% include figure.html name="mp19-stripes" caption="The whole journey, in the right scale. The strip is 30 centimetres wide." %}

(b) A strip of 59.4 m · 0.3 m has 17.8 square metres. The room has 50.4. So at most **35 per cent**, and a bit less, since the ways cross. Between two parallel ways there are 2 · 12/√2 = 17 units: 1.7 metres, of which 30 centimetres are clean.

(c) Now the gcd of 83 and 60 is 1. The way is 83 · 60 = 4,980 units times √2, so **704 metres**. Neighbouring ways are 2/√2 = 1.4 units apart, 14 centimetres. The strip is wider than that. *So every spot is cleaned, most of them several times.* Ten centimetres of wardrobe have made the difference.

(d) It does not bounce at random. It bounces by a rule, and a rule can have a short ring. *An ugly number protects against that: a gcd of 1.* Many robots turn by a random angle at the wall, exactly for this reason. And real rooms help: a chair leg spoils every ring.

**Check.** For a square room the gcd is the whole side: the robot runs across once and lands in the corner. That is right ✓. And what was taken for granted? That the robot is a point. A real one is as wide as its strip and turns when its *edge* touches the wall. So its middle runs on a floor of 81 by 57. The gcd is 3 and no longer 12, the way is 218 metres long, and nearly nine tenths of the room become clean. *The rule is the same. But look which point it is that runs.*

**Answer:** (a) 59.4 m, ten walls, the opposite corner. (b) At most 35 per cent. (c) 704 m, and everything is clean. (d) A rule is not chance; what decides is the gcd.

</details>

**4.** *The river is rising.* In a valley 1,024 households have to be warned by telephone. Mara knows it first. A call takes one minute, and whoever knows it can make calls.

- (a) Show that it takes at least 10 minutes.
- (b) Give a plan in which it takes exactly 10 minutes, and in which everybody can work out whom to call without asking.
- (c) Household number 1 is not at home. How many households are never warned under your plan?
- (d) Each call fails with a chance of 5 per cent, and nobody notices. How many households are to be expected without a warning?
- (e) What would you change?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "At least" and "a plan": two proofs. What can double at best?

(a) In each minute everybody who knows can reach at most one other. So the number of those who know at most doubles: after t minutes at most $$2^t$$. For 1,024 = $$2^{10}$$ one needs **10 minutes**.

(b) Number the households from 0 (Mara) to 1,023. In minute 1 number 0 calls number 1. In minute 2 the numbers 0 and 1 call 2 and 3. In general, in minute t every number k that is smaller than $$2^{t-1}$$ calls **k + 2ᵗ⁻¹**. Everybody hears it exactly once, and there is nothing to discuss.

(c) Write the numbers in binary. Each household was called by the one whose number arises if the *first* one is struck off. If you go on striking, you come at the end to the last binary digit. For all odd numbers the path begins with 0, then 1. So with number 1 all odd numbers are lost: **512 households**, half the valley.

(d) A household is warned only if every call on its path succeeded. The path to k has as many calls as k has ones in binary. Each of the ten digits is a 0 (no call, factor 1) or a 1 (one call, factor 0.95). Over all 1,024 numbers the mean is therefore

$$\left(\frac{1 + 0.95}{2}\right)^{10} = 0.975^{10} = 0.776$$

So 22.4 per cent are missing, about **229 households**, although only 5 per cent of the calls fail. *A long chain adds up the small failures.*

(e) At least: whoever gets no answer takes over the calls of that household. For that everybody needs the list, not only their own numbers. Against failures that nobody notices a second chain helps, with a different numbering. If it fails independently, 0.224² = 5 per cent are missed by both. And one calls back at the end: silence is noticed only by somebody who expects an answer.

**Check.** With one digit: two households, one call, and on average (1 + 0.95)/2 = 0.975 of them know it ✓.

**Answer:** (a) At most doubling. (b) In minute t, k calls k + 2ᵗ⁻¹. (c) 512. (d) About 229. (e) Pass on the job, a second chain, call back.

</details>

**5.** *The mind reader.* Three tricks. For each one find the reason, and then the weak spot.

- (a) "Think of a number with three digits, and write it down twice, one after the other. Divide by 7. Then by 11. Then by 13." There is never a remainder, and in the end the number you thought of is there.
- (b) "Take any number with several digits. Shuffle the digits, and subtract the smaller number from the larger one. Strike out one digit of the result, but no zero, and tell me the others." The mind reader names the missing one.
- (c) "Think of a number with two digits, and tell me its fifth power." You type and say: 69,343,957. The mind reader says at once: 37.
- (d) Would (c) also work with cubes? With squares?
- (e) Why does the person in (b) insist on "but no zero"?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** It works for every number, so it cannot depend on the number. Look for the dial on which it disappears.

(a) To write abc twice is to multiply by **1,001**: 1,000 times the number plus once the number. And 1,001 = 7 · 11 · 13. You multiply and divide by the same thing.

(b) On the dial of 9 each power of ten stands at 1. So a number stands where the *sum of its digits* stands. Shuffling changes nothing about the sum. So the difference is a **multiple of 9**, and its digits also have a sum that is a multiple of 9. The missing digit fills up to the next one. If the others add up to 23, a 4 is missing.

(c) *The last digit.* On the dial of 10, x⁵ always stands where x stands: for x with no divisor in common with 10 this is Euler with φ(10) = 4, and for the others a look at 0, 2, 4, 5, 6, 8 shows it. So the number ends in **7**. *The first digit.* 30⁵ is 24.3 million, 40⁵ is 102.4 million. In between, so **3**. One only has to know nine powers by heart.

(d) *Cubes:* the last digits of 0³ to 9³ are 0, 1, 8, 7, 4, 5, 6, 3, 2, 9. All different, so **yes**, with a little table (2 and 8, 3 and 7 swap). It works because 3 has no divisor in common with φ(10) = 4. *Squares:* 0, 1, 4, 9, 6, 5, 6, 9, 4, 1. Only 0 and 5 stand alone, all others share their place with a second one, so **no**: 13² and 17² both end in 9.

(e) If a 0 or a 9 is struck out, the rest adds up to a multiple of 9 in both cases. The dial of 9 does not see the difference between 0 and 9. *So the rule is not politeness, it hides the hole in the method.*

**Check.** (b) with 5,274 and 2,457: the difference is 2,817, with the sum 18 ✓. Strike out the 8: 2 + 1 + 7 = 10, and 8 are missing to 18 ✓.

**Answer:** (a) 1,001 = 7 · 11 · 13. (b) Multiples of 9. (c) Last digit by the dial of 10, first digit by size. (d) Cubes yes, squares no. (e) 0 and 9 cannot be told apart.

</details>

**6.** *The two nearest trees.* Ruben has a list with the positions of 20,000 trees in a nature reserve. Two of them seem to be the same tree, measured twice. To find such pairs, Ruben looks for the two trees that are nearest to each other.

- (a) A program compares all pairs, ten million in a second. How long does it take? And how long for the three thousand million trees of a whole country?
- (b) A better idea: divide the map by a line into a left and a right half with equally many trees. Solve both halves. Let δ be the smaller of the two distances found. What may still have been missed, and where does it lie?
- (c) Trees that are left over for (b) stand in a strip of the width 2δ. Take one of them, and look at the square boxes with the side δ/2 above it. Show that among the trees in the strip that stand less than δ higher, there are at most 7 others.
- (d) So how many comparisons are needed at most, for n trees? What does that give for the country?
- (e) A colleague saves the strip: "Hardly ever do the two nearest trees stand on different sides of the line." What do you say?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** All pairs: n²/2. "Divide the map" is T(n) = 2T(n/2) + joining. The question is only what the joining costs.

(a) There are 20,000 · 19,999/2 = 2 · 10⁸ pairs: **20 seconds**. For 3 · 10⁹ trees there are 4.5 · 10¹⁸ pairs. That takes 4.5 · 10¹¹ seconds, **14,000 years**.

(b) A pair with one tree on the left and one on the right. If it is nearer than δ, both stand less than δ from the line. So everything still open lies in a **strip of the width 2δ**.

(c) Lay a rectangle over the strip, 2δ wide and δ high, with the tree on its lower edge. Divide it into 4 · 2 = **8 boxes** with the side δ/2. The diagonal of a box is δ/√2, so less than δ. A box lies on *one* side of the line, and two trees on the same side are at least δ apart. So there is at most one tree in each box. That makes at most 8 trees, and one is the tree itself. *At most 7 others.*

(d) Sort the strip by height, and compare each tree with the next 7. That is at most 7n comparisons for the joining, and there are $$\log_2 n$$ rows:

$$T(n) = 2\,T\!\left(\tfrac n2\right) + 7n \quad\Rightarrow\quad 7n\log_2 n$$

For the country that is 7 · 3 · 10⁹ · 31.5 = 6.6 · 10¹¹ comparisons, **18 hours** instead of 14,000 years. (The sorting is of the same size, if it is done once at the beginning.)

(e) "Hardly ever" is not never, and nobody will notice when it happens: the answer still looks like an answer. And it is not rare either. The sentence is about *one* line, but the halving goes on until each part holds a single tree. That takes about 20,000 lines, and **every** pair is separated by one of them, the nearest pair too. Look at (d): all comparisons that were counted there take place in strips. *Without the strips the program would be very fast, and would compare nothing.*

**Check.** Two trees: one comparison. The formula says 14, as an upper limit ✓. And why must δ be the smaller distance of *both* halves? Because of (c): only then can no box hold two trees, neither on the left nor on the right.

**Answer:** (a) 20 s; 14,000 years. (b) Pairs across the line, in a strip of 2δ. (c) Eight boxes with at most one tree each. (d) $$7n\log_2 n$$, about 18 hours. (e) Every pair is separated by some line, so it is found in a strip or not at all.

</details>

**7.** *Without a crossing.* Jule designs a flat circuit. Three chips each have to be joined to each of three sensors. All tracks lie on one side of the board, and two tracks must not cross. Chips and sensors may be placed anywhere, and the tracks may be bent in any way.

{% include figure.html name="mp19-board" caption="Three chips above, three sensors below, and nine tracks. With straight tracks nine pairs of tracks cross. How few can it be?" %}

- (a) Jule has tried for two hours. Prove that it cannot be done. *Hint: in lesson 19.7, Problem 10, you found n − m + F = 2.*
- (b) How few crossings are possible?
- (c) A board has two sides. How many tracks fit on one side at most, if n parts are to be joined in any way?
- (d) Twelve chips are to be joined each with each. How many layers are needed at least?
- (e) With nine chips the same calculation gives a number. Look into the solution for the surprise.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "It cannot be done, however one bends": look for a number that no bending changes. For a drawing without crossings that is n − m + F.

(a) Suppose there were such a drawing. n = 6 points, m = 9 lines, so F = 2 − 6 + 9 = **5 areas**. (The area outside the drawing is one of them. On the ball of lesson 19.7 it was a piece like the others. Try a triangle: 3 − 3 + 2 = 2.) Now count the sides of all areas. Each line borders on two areas (or twice on the same one), so there are 18 sides. On the other hand, each area has at least 4 sides: a ring goes chip, sensor, chip, sensor, and so it has an even length, and 2 is not possible. That gives at least 5 · 4 = 20 sides. **20 is not 18.** So there is no such drawing.

(b) **One.** Draw eight of the nine tracks without a crossing: a ring of six (chip, sensor, chip, …), one of the three missing tracks inside and one outside. The ninth crosses one of them.

{% include figure.html name="mp19-onecross" caption="The same nine tracks with a single crossing." %}

(c) Each area has at least 3 sides. So 3F ≤ 2m, and with F = 2 − n + m this gives **m ≤ 3n − 6** (for n from 3 on). And so many do fit: begin with a triangle, put each further part into one of the areas and join it to the three corners of that area. That is 3 tracks for 3 parts, and 3 more for each new part. If there are only connections between two kinds, as here, each area has at least 4, and m ≤ 2n − 4. In (a) that would be 8, and there are 9.

(d) 12 · 11/2 = 66 tracks, and at most 3 · 12 − 6 = 30 fit into a layer. 66/30 = 2.2, so **at least 3** layers. (Three suffice, but that needs a drawing.)

(e) For nine chips there are 36 tracks and 21 to a layer. 36/21 = 1.7, so the count says "at least 2". *In fact two layers are not enough.* That was shown in the early sixties, and not with a count. One needs three. A count that fits is not a plan.

**Check.** (c) for n = 4: at most 6 tracks, and four chips joined each with each have exactly 6. A triangle with a point inside does it ✓. For n = 5 it is 9, but each with each would be 10 ✓: impossible.

**Answer:** (a) 18 sides are not 20. (b) One. (c) 3n − 6. (d) At least 3. (e) The count says 2, the truth is 3.

</details>

**8.** *Three buoys.* Three buoys lie off a harbour. Each gives a short flash of light, and each has its own clock. Today, in seconds after midnight:

| buoy | first flash | then every |
| --- | --- | --- |
| A | 3 s | 12 s |
| B | 5 s | 15 s |
| C | 11 s | 20 s |

- (a) When do A and C flash at the same moment?
- (b) When do A and B? A sailor says: "Everything that repeats meets sometime. One just has to wait."
- (c) At which second would B have to begin so that all three flash together from time to time? How often?
- (d) The clock of B is slow: it flashes every 15.015 seconds. What becomes of (b)?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two things that come round, with different beginnings. *First ask whether they meet at all, and only then when.*

(a) 3 + 12i = 11 + 20j, so 12i − 20j = 8. The gcd of 12 and 20 is 4, and it divides 8. So yes. Go through the flashes of A and look at the dial of 20: 3, 15, 27 (at 7), 39 (at 19), **51 (at 11)** ✓. From then on after each least common multiple, **every 60 seconds**: 51, 111, 171, …

(b) 3 + 12i = 5 + 15j, so 12i − 15j = 2. The left side is always a multiple of 3, and 2 is not. **They never meet.** On the dial of 3, A is always at 0 and B always at 2. *Two rings meet exactly if their beginnings agree on the dial of the gcd.* Whatever the beginnings are, a meeting is certain only if the gcd is 1. Otherwise it depends: A and C have the gcd 4, and they do meet.

(c) B must agree with A on the dial of gcd(12, 15) = 3, so stand at 0. And with C on the dial of gcd(15, 20) = 5, so at 11, which is 1. A number up to 14 with both: **6**. And then all three do meet: at 51 all is right, since 51 = 6 + 3 · 15 ✓. After that every 60 seconds, the lcm of 12, 15 and 20.

(d) At present a flash of A comes at the nearest one second after a flash of B (or two seconds before one). B falls behind by 0.015 seconds in each round, that is 0.06 seconds in a minute. After 1/0.06 = **about 17 minutes** the gap of one second is closed, and they flash together: A at second 1,011, and B, in its 67th round, at 5 + 67 · 15.015 = 1,011.005. (Not *exactly* together. In thousandths of a second the gcd of 12,000 and 15,015 is 15, and 2,000 is no multiple of it. But a flash lasts longer than five thousandths of a second.) *"Never" was a statement about whole numbers.* For real clocks it holds until the error has eaten up the gap.

**Check.** (b) by list: A 3, 15, 27, 39, 51, 63, and B 5, 20, 35, 50, 65. After 60 seconds everything repeats, and there was no meeting ✓.

**Answer:** (a) At 51 s, then every 60 s. (b) Never. (c) At second 6; every 60 s. (d) After about 17 minutes they meet.

</details>

**9.** *The exam plan.* Noor plans the exams at a small school. If somebody takes two subjects, these must not be at the same time. The list of such pairs, for eight subjects A to H:

{% include figure.html name="mp19-exams" caption="Eight subjects. A line means that somebody takes both. Where two lines only cross, there is no subject." %}

- (a) How many time slots are needed at least? Someone says: "The largest group in which all pairs are joined has three subjects. So three slots are enough."
- (b) Give a plan with four slots.
- (c) In a graph every point has at most D lines. Show that D + 1 slots always suffice, whatever the graph looks like.
- (d) Noor's program goes through the subjects in the order of the list and gives each the first slot that is free. Next door, four subjects P, Q, R, S and four subjects p, q, r, s are joined like this: each capital letter with each small one, *except* with its own. The list says P, p, Q, q, R, r, S, s. How many slots does the program need, and how many are necessary?
- (e) One of the pairs in Noor's graph is there because of a single student. May one offer this student another date and get by with three slots?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Not at the same time" is a line. Slots are colours, and the ends of a line need two.

(a) Look at the ring A B C D E. It has five points, an odd number. So two colours are not enough for it (lesson 19.7, Problem 9), it needs three. And **F is joined to all five**, so it needs a fourth. So at least **four slots**. The group argument gives only a limit from below: "three are needed". It does not say that three suffice.

(b) For example: **A, C, H** in slot 1. **B, D, G** in slot 2. **E** in slot 3. **F** in slot 4. Go through the lines: none is inside a slot.

(c) Go through the points in any order, and give each the first colour that none of its neighbours has. At most D neighbours can block at most D colours. With **D + 1** there is always one left.

(d) P gets slot 1. The small p is not joined to P: slot 1. Q is joined to p: slot 2. q is joined to P, but not to Q: slot 2. R is joined to p and q, which have 1 and 2: slot 3. And so on: the program needs **four**. Necessary are **two**: all capitals in one, all small ones in the other. *The order of the list ruined it.* The rule "first free" is quick and always gives a valid plan, but not the best one.

(e) That depends on the pair. *With A E gone:* the ring is open. A, C, E can take one slot and B, D the other, and F takes the third. G is joined to A, C and F, so it goes with B and D. H is joined to B, D and G, so it goes with A, C and E. **Yes, three slots.** *With G H gone:* the ring and F are still there, so **no**. *With A B gone:* one might think that the ring is broken. But A G C D E is a ring of five as well, and F is joined to all of them. **No** again. *It is not enough to break one reason. No other one may be left.* (If you tried another pair: C D, D E and F with A, C, D or E open the way as well. The other nine pairs of the sixteen do not.)

**Check.** (b) line by line: A B, B C, C D, D E, E A, F with five, G A, G F, G C, H B, H G, H D. In each the two slots differ ✓.

**Answer:** (a) Four. (b) ACH, BDG, E, F. (c) At most D colours are blocked. (d) Four instead of two. (e) With A E yes, with G H or A B no.

</details>

**10.** *One invitation, three locks.* Tomke sends the same short message, a number m, to three friends. Each of them has a public lock as in lesson 19.4: a number n and the exponent 3.

| friend | n | what is sent |
| --- | --- | --- |
| Ines | 55 | 36 |
| Falk | 46 | 29 |
| Bruno | 87 | 37 |

You hear all three numbers. You cannot take the numbers n apart (let us assume), and you do not know m.

- (a) What do you know about m³?
- (b) How large can m³ be at most, compared with 55 · 46 · 87 = 220,110?
- (c) Find m³ and then m, without opening a single lock.
- (d) With real locks n has more than 600 digits. Does the trick still work? What does it cost?
- (e) How do Tomke's friends protect themselves?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The same number, seen on three dials. *That is an address, and one can find the house.*

(a) m³ stands at 36 on the dial of 55, at 29 on that of 46 and at 37 on that of 87.

(b) A message must be smaller than each n, so m < 46. Hence m³ < 46³ = 97,336, and that is **smaller than 220,110**. No two of the three dials have a common divisor (if two had, Euclid would find it, and both locks would be open), so the address on all three determines a number up to 220,110 completely (lesson 19.3). *So it determines m³ itself, and not only a place on a dial.*

(c) Begin with two dials. Numbers at 37 on the dial of 87: 37, 124, 211, 298, … Look at them on the dial of 46: 37, 32, 27, 22, … Each step takes away 5. We need 29. So 37 − 5k ≡ 29, 5k ≡ 8. The inverse of 5 on the dial of 46 is 37 (185 = 4 · 46 + 1), so k ≡ 296, at 20. That gives 37 + 20 · 87 = 1,777, and from there on in steps of 87 · 46 = 4,002.

Now the dial of 55: 1,777 stands at 17, and 4,002 at 42, or −13. So 17 − 13j ≡ 36, 13j ≡ −19 ≡ 36. The inverse of 13 is 17 (221 = 4 · 55 + 1), so j ≡ 612, at 7. That gives 1,777 + 7 · 4,002 = **29,791**.

And 30³ = 27,000, 31³ = 29,791. So **m = 31**. No lock was opened, no n was taken apart.

(d) Yes. Everything here is division with remainder, Euclid and one cube root. For numbers with 600 digits a computer needs less than a second. *The lock is as good as before. It was used in a way for which it was not made.*

(e) Never send the bare message. **Put random digits in front of it**, different ones for each friend. Then three *different* numbers are locked, and the address leads nowhere. (Lesson 19.4 needed the same remedy for the choir's votes.) A larger exponent, such as 65,537, makes it harder too, since then so many copies would be needed.

**Check.** 29,791 = 541 · 55 + 36 = 647 · 46 + 29 = 342 · 87 + 37 ✓.

**Answer:** (a) Its places on three dials. (b) Smaller than their product. (c) 29,791 and 31. (d) Yes, quickly. (e) Random digits in front of each message.

</details>

**11.** *Twelve drums.* In Tarik's store there are twelve drums of paint. One was filled wrongly. It is a little lighter or a little heavier than the others, and nobody knows which. There is only a beam balance: left side down, right side down, or level.

- (a) Show that two weighings cannot be enough, and that three might be.
- (b) Why would it be a mistake to begin with six against six? And with three against three?
- (c) Here is a plan with three weighings that are fixed beforehand:

| weighing | left | right |
| --- | --- | --- |
| 1 | 1 2 3 4 | 5 6 7 8 |
| 2 | 4 10 11 12 | 1 2 7 8 |
| 3 | 2 7 9 12 | 3 6 8 10 |

Tarik sees: left down, right down, level. Which drum is it, and is it heavier or lighter? And what does "level, left down, left down" mean?

- (d) Explain why the plan never leaves a doubt.
- (e) With 13 drums there are 26 cases, and three weighings have 27 results. Does it work?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** How many cases, and how many answers? *A question can only separate as many cases as it has answers.*

(a) 12 drums, heavier or lighter: **24 cases**. A weighing has 3 results, two weighings have 9, three have 27. 9 is less than 24, so two are not enough. 27 is enough for the count, but that is not yet a plan.

(b) *Six against six:* it is never level. So one of the three answers is thrown away. After "left down" there remain 12 cases, and two weighings separate only 9. *Three against three:* if it is level, six drums remain and all is open, 12 cases, again more than 9. Four against four gives 8, 8 and 8. **An even division into cases is what makes a good question.**

(c) Drum 1 stood on the left, then on the right, then on neither side. If it is *heavier*, one sees left, right, level. **Drum 1, heavier.** (If it were lighter, one would see right, left, level.) "Level, left, left": in the first weighing on neither side, then twice on the left. That is **drum 12, heavier**.

(d) Each drum has its own track through the three weighings, for example 1: left, right, away. The plan is good if no two drums have the same track and no two have *opposite* tracks (for then "one heavier" and "the other lighter" would look the same). And no drum may be away three times. Last, each weighing needs equally many drums on both sides, otherwise the balance tips for the wrong reason. For these twelve all of it is so.

(e) **No**, although 26 ≤ 27. In the first weighing put k drums on each side. If it tips, 2k cases remain, and that must be at most 9: k is at most 4. If it is level, 13 − 2k drums remain, with 2(13 − 2k) cases, at most 9: 13 − 2k ≤ 4, so k is at least 5. *Both cannot be.* The number of all cases fitted, but it cannot be divided so evenly. (With one more drum that is known to be good it works.)

**Check.** The tracks of the plan: 1 LR–, 2 LRL, 3 L–R, 4 LL–, 5 R––, 6 R–R, 7 RRL, 8 RRR, 9 ––L, 10 –LR, 11 –L–, 12 –LL. No two are equal or opposite ✓.

**Answer:** (a) 24 cases against 9 and 27. (b) Too many cases are left. (c) Drum 1 heavier; drum 12 heavier. (d) Tracks neither equal nor opposite. (e) No.

</details>

**12.** *The view to the west.* Enno photographs a street from east to west in the evening light. Eleven houses stand in a row. From the west, with their numbers of storeys:

{% include figure.html name="mp19-houses" caption="Eleven houses, west on the left. Which house takes the evening sun from which?" %}

For every house Enno wants to know: *which is the nearest higher house to the west of it?* (That one takes the sun first.)

- (a) Do it for the eleven houses by eye.
- (b) The simple way: for each house go to the west, one by one, until a higher one comes. How many comparisons can that be for n houses in the worst case? What does such a street look like?
- (c) A better way: go from west to east and keep a pile of numbers of houses. For each new house, first take from the top of the pile all houses that are not higher than the new one. What then lies on top is the answer. Then put the new house on the pile. Why is that right?
- (d) At one house up to n − 1 others may be taken away. So is it n² again?
- (e) How many comparisons does the pile need for the eleven houses?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A loop in a loop looks like n². But when the inner one takes something away for ever, ask who pays.

(a) The storeys are 9, 4, 7, 3, 5, 6, 2, 8, 5, 11, 6. The nearest higher house to the west:

| house | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| higher | none | 1 | 1 | 3 | 3 | 3 |

| house | 7 | 8 | 9 | 10 | 11 |
| --- | --- | --- | --- | --- | --- |
| higher | 6 | 1 | 8 | none | 10 |

(b) If each house is higher than all before it, one goes to the end every time: 0 + 1 + 2 + … + (n − 1) = **n(n − 1)/2**. That is a street that rises from west to east. (One in which all houses are equally high costs just as much: an equal house is not a higher one.)

(c) A house that is not higher than the new one can never again be the answer for anybody further east: the new one stands nearer to them and is at least as high. *So one may forget it for ever.* What remains on the pile are houses that become lower from bottom to top. The first one that is higher than the new one is the nearest higher one, since everything between was thrown away because something nearer covers it.

(d) No. **Each house is put on the pile once, and taken away at most once.** Each comparison either takes a house away (at most n in all) or ends the search (at most once for each house). So there are at most **2n comparisons**, however they are spread. A single house may be dear, but then many others have saved for it (lesson 19.6).

(e) Count along: 0, 1, 2, 1, 2, 2, 1, 4, 1, 3, 1. Together **18**, and 2n would be 22.

**Check.** For house 8 with 8 storeys the pile holds 1, 3, 6, 7. It takes away 7, 6 and 3 and stops at 1: four comparisons ✓.

**Answer:** (a) See the tables. (b) n(n − 1)/2, in a rising street. (c) What is covered is never needed again. (d) At most 2n. (e) 18.

</details>

## Problems 13 to 24

**13.** *True, false, or it depends.* Give a reason for each, or an example against it.

- (a) If a and b have no common divisor, and b and c have none, then a and c have none.
- (b) On the dial of n: if a² = b², then a = b or a = −b.
- (c) A program with $$100\,n\log_2 n$$ steps is faster than one with n² steps.
- (d) A secret number with 40 binary digits is half as safe as one with 80.
- (e) A graph with n points and n − 1 lines has no ring.
- (f) Among any five whole numbers there are three whose sum is a multiple of 3.
- (g) If each two of three conditions "x stands at r on the dial of m" can be met together, all three can.
- (h) If a step costs a constant amount on average (amortised), no single step takes long.
- (i) It pays to divide a job into two halves.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Sentences with "always" inside. Try the smallest odd case first: 1, 2, a number that is not prime, a graph that falls apart.

(a) **False.** 2, 3 and 4: 2 and 4 have the common divisor 2.

(b) **It depends.** a² − b² = (a − b)(a + b) must be a multiple of n. If n is prime, it divides one of the two factors, and the sentence is true. On the dial of 15 it is false: 1² = 1 and 4² = 16 stand at the same place. One factor swallows the 3, the other the 5.

(c) **It depends** on n. $$n^2 < 100\,n\log_2 n$$ holds as long as $$n < 100\log_2 n$$, that is up to about n = 996. *Below a thousand the "worse" program wins.*

(d) **False.** 80 digits have $$2^{40}$$ times as many possibilities. It is a million million times safer against trying out, not twice.

(e) **False**, if it does not hang together. A triangle and a single point: 4 points, 3 lines, one ring. If it hangs together, it is true.

(f) **True.** Look at the places on the dial of 3. If three numbers stand at the same place, take these: 3r is a multiple of 3. If not, each place has at most two of the five, so all three places are occupied (2 + 2 = 4 is less than 5). Then take one of each: 0 + 1 + 2 = 3 ✓.

(g) **True for dials**, although it is wrong for conditions in general. (Of "the coin shows heads", "the die shows six" and "exactly one of the two is so" any two go together, but not all three.) For the dials: take each of them apart into its prime powers. The dials of 12, 10 and 8, for example, say something about the place on the dials of 4, 2 and 8. The one with 8 asks the most: whoever knows the place there knows the places on the dials of 4 and 2. And the other two agree with it, because each two of the conditions can be met together. So for each prime *one* condition is left, here on the dials of 8, 3 and 5. These have no common divisor in pairs, and by lesson 19.3 there is an x for every address.

(h) **False.** Most steps are cheap, and now and then one is very dear. In lesson 19.6 it was the kilometre in which all six wheels of the odometer turn. In a program it is the moment when a list has filled its place and is copied, whole, to a larger one. For a video that must not jerk the average is no consolation.

(i) **It depends.** If the job costs n², two halves cost n²/2. If it costs n, two halves cost just as much, and the dividing comes on top. It pays if the work grows faster than the size, or if two people do it at the same time.

**Check.** (c) for n = 996: $$100\cdot\log_2 996 = 996$$ ✓.

**Answer:** (a) False. (b) True for primes. (c) From about n = 1,000 on. (d) False. (e) True if it hangs together. (f) True. (g) True. (h) False. (i) Depends on how the work grows.

</details>

**14.** *A birthday every four years.* Siri was born on 29 February 2004. It was a Sunday.

- (a) On which day of the week is the next 29 February after it? And in general, how does the day move from one 29 February to the next?
- (b) In which year does Siri celebrate on a Sunday again for the first time?
- (c) The year 2100 is not a leap year. Which day of the week is 29 February in 2096, and which in 2104?
- (d) The calendar repeats after 400 years, with 97 leap years in it. Show without counting that the seven days of the week *cannot* all be equally frequent for 29 February.
- (e) Is it a whole number of weeks from one 1 January to that 400 years later?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Weekdays are the dial of 7. Throw away whole weeks.

(a) Four years with one leap day have 4 · 365 + 1 = 1,461 days, and 1,461 = 208 · 7 + 5. So the day moves on by **5**, or back by 2. From Sunday to **Friday** (2008), then Wednesday, Monday, Saturday, Thursday, Tuesday.

(b) 5 and 7 have no common divisor, so the ring has seven steps: after 7 · 4 = 28 years, in **2032**. Siri will be 28 then and have had seven real birthdays.

(c) From 2032 to 2096 there are 16 steps: 16 · 5 = 80, on the dial of 7 that is 3. Three days after Sunday: **Wednesday**. From 2096 to 2104 there are eight years with only *one* leap day, 8 · 365 + 1 = 2,921 = 417 · 7 + 2. So **Friday**. From here on the ring of 28 years runs again, only shifted.

(d) 97 is not a multiple of 7. So the boxes *cannot* be equally full: some day has at least 14 (97/7 = 13.86, rounded up), and some day at most 13. (In fact there are 15 Mondays, 15 Wednesdays, 14 Fridays, 14 Saturdays and 13 each of the others.)

(e) 400 · 365 + 97 = 146,097 days, and 146,097 = 20,871 · 7. **Yes, exactly.** If it were not so, the pattern would only come back after 2,800 years, and (d) would be false: all days would be equally frequent. *It is an accident of the calendar that makes it unfair.*

**Check.** From (a): 2004 Sunday, and 2024 is five steps later: 25, at 4, so Thursday. The calendar says that 29 February 2024 was a Thursday ✓.

**Answer:** (a) Friday; five days on. (b) 2032. (c) Wednesday and Friday. (d) 97 is not a multiple of 7. (e) Yes, 20,871 weeks.

</details>

**15.** *The puzzle that cannot be solved.* At the beginning of 1880 half of America was sliding fifteen little blocks about in a flat box. They have the numbers 1 to 15, and one place is empty. A block next to the gap may be pushed into it. The most famous task: only 14 and 15 are swapped, and everything is to be put in order. Many people swore that they had done it once and could not remember how.

{% include figure.html name="mp19-slide" caption="On the left the famous task. In the middle and on the right two smaller puzzles, with eight blocks." %}

Read the blocks like a text, row by row, and leave out the gap. Count the *turned pairs*: pairs in which a larger number stands before a smaller one.

- (a) What does a push to the side do to the number of turned pairs? What does a push up or down do, in the box with four columns?
- (b) So which quantity never changes from even to odd? Prove that the famous task cannot be solved.
- (c) In the small box with three columns the rule is even simpler. Which one is it?
- (d) One of the two small puzzles can be solved. Which?
- (e) From the ordered small puzzle one can reach exactly half of all arrangements. How many are these?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "It cannot be done, however long one tries": *look for something that no move changes.*

(a) To the side: the order of the text stays the same, since only the gap moves. **No change.** Up or down: the block jumps over the **three** blocks between the old and the new place. With each of them it makes a turned pair or undoes one. So the number changes by an odd number: 3, 1, −1 or −3.

(b) With each push up or down the *row of the gap* changes by 1 as well. So both change from even to odd or back at the same time, and the sum

$$\text{turned pairs} + \text{row of the gap}$$

**stays even or stays odd for ever.** In the ordered box there are 0 turned pairs, and the gap is in row 4: even. With 14 and 15 swapped there is one turned pair, and the gap is in row 4: 5, odd. *No sequence of moves leads from odd to even.* All who swore remembered wrongly.

(c) With three columns a block jumps over **two** others when it is pushed up or down. That changes the number by 2, 0 or −2. So **the number of turned pairs alone stays even or stays odd**.

(d) *Middle:* 8 1 3 4 2 7 6 5. The 8 stands before 7 smaller ones, 3 before one (2), 4 before one (2), 7 before two, 6 before one: 7 + 1 + 1 + 2 + 1 = 12. *Even: it is not forbidden.* And it can indeed be done, in 14 moves. *Right:* 2 8 1 4 3 7 6 5: 1 + 6 + 0 + 1 + 0 + 2 + 1 = 11. **Odd, so impossible.**

(e) 9!/2 = **181,440**. (The parity only shows "at most half". That all these can really be reached is a second proof, given in 1879. A computer goes through them in a second and finds that 31 moves are always enough.)

**Check.** Swapping two neighbouring blocks in a text changes the turned pairs by exactly 1. So if you take two neighbours out of an unsolvable puzzle and swap them, it becomes solvable ✓. (The other way round, that is how one plays a trick on somebody.)

**Answer:** (a) Nothing; an odd number. (b) Turned pairs plus row of the gap: 4 against 5. (c) The turned pairs alone. (d) The middle one. (e) 181,440.

</details>

**16.** *Six lines from a notebook.* Which of these lines are right? Find the slip in each of the others, and give the right result.

1. "On the dial of 12: 5x = 10, so x = 2, and there is no other solution."
2. "On the dial of 12: 4x = 8, so x = 2, and there is no other solution."
3. "On the dial of 7: 100 stands at 2, so $$2^{100} = 2^2 = 4$$."
4. "T(n) = 2T(n/2) + n², and there are $$\log_2 n$$ rows. So the cost grows like n² log n."
5. "In a group of 25 people, some month has the birthdays of at least three."
6. "Of 100 people 60 read the first newspaper, 50 the second, 40 the third; 30 read the first two, 20 the first and the third, 10 the second and the third; 5 read all three. So 100 − 150 + 60 = 10 people read none."

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Each line sounds like a rule from the stage. Ask for the condition: *may one divide here, which dial does the exponent live on, which row pays, was everything given back?*

1. **Right.** 5 has no divisor in common with 12, so it has a partner (5 itself): x = 5 · 10 = 50, at 2. One solution.

2. **Slip.** 4 and 12 have the common divisor 4. Divide everything by it, *the dial as well*: x = 2 on the dial of 3. So x = **2, 5, 8 and 11**.

3. **Slip.** The exponent does not live on the dial of 7, but on the dial of 6 (Fermat). 100 stands at 4 there: $$2^4 = 16$$, at **2**.

4. **Slip.** The rows do not all cost the same. From row to row the work is multiplied by 2/2² = ½. So the top row counts, and the sum is at most 2n²: **n²**.

5. **Right.** 25/12 = 2.08, rounded up 3.

6. **Slip.** The five who read all three were taken away three times and given back three times. They still stand among the "none". Take them away: 100 − 150 + 60 − 5 = **5**.

**Check.** (6) by areas: exactly one newspaper is read by 15 + 15 + 15, exactly two by 25 + 15 + 5, three by 5. Together 95 ✓.

**Answer:** 1 and 5 are right. The others: 2, 5, 8, 11; 2; n²; 5.

</details>

**17.** *Eight teams.* Falk plans the season for eight teams. Each plays once against each other one. A team plays at most once at a weekend.

- (a) How many weekends are needed at least?
- (b) Give the teams the numbers 0 to 7. For 0 to 6 the rule is: at weekend r, i plays against j if i + j stands at r on the dial of 7. And team 7? Show that this gives a complete plan.
- (c) Write down weekend 3.
- (d) Falk would like every team to play at home and away in turn, H A H A H A H or the other way round. Show that this is possible for at most two of the eight teams.
- (e) What do you do with nine teams?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Pairs, and everybody with everybody: count the games. And for a plan look for a symmetry: a dial.

(a) There are 8 · 7/2 = 28 games, at most 4 at a weekend: **at least 7**.

(b) Take team i, between 0 and 6. At weekend r its opponent is j = r − i on the dial of 7. That is exactly one number. Only once is it i itself: when 2i stands at r. *Then i plays against team 7.* Since 2 has a partner on the dial of 7 (the 4), there is exactly one such i for every r. So every team has exactly one game each weekend, and team 7 has a different opponent every time. Two teams i and j meet only at the weekend i + j, so exactly once ✓.

(c) i + j at 3: **0–3, 1–2, 4–6** (10 stands at 3), and 5 with 5 (10 again), so **5–7**.

(d) If two teams have the *same* pattern, they are always both at home or always both away. Then they can never play against each other. But they have to. So all eight patterns must be different. The strict alternation has only **two** patterns, H A H A … and A H A H …. So at most two teams can have it. *Each of the other six has at least once two games of the same kind in a row.* (With the dial plan six such places are really enough.)

(e) Add a tenth team that does not exist. Whoever is to play against it has the weekend off. That makes **nine weekends**, and everybody rests once. In fewer it cannot be done: 36 games, and with nine teams only 4 at a weekend.

**Check.** Games at weekend 0: 1–6, 2–5, 3–4, 0–7. All eight are there ✓.

**Answer:** (a) 7. (b) The one with 2i = r plays against 7. (c) 0–3, 1–2, 4–6, 5–7. (d) Only two patterns alternate, and no two teams may have the same one. (e) A free place, nine weekends.

</details>

**18.** *The doorman with the small memory.* A club has 1,000 members. The doorman must decide quickly whether somebody is a member, but has only a strip with 10,000 fields, each of them empty or marked. For each member 7 fields were chosen by a fixed rule that looks like chance, from the name, and marked. If somebody comes, the doorman looks at the 7 fields that belong to the name. Are all marked: "come in". Is one empty: "no".

- (a) Can a member be turned away by mistake? Can a stranger get in?
- (b) How likely is it that a given field is still empty after all 1,000 members?
- (c) How likely is it that a stranger gets in?
- (d) Why not 1 field for each name, or 12? Which number is the best?
- (e) In the next year there are 2,000 members, and nobody has thought of the strip. What happens?
- (f) A complete list of names needs perhaps 100 bits for each name. The strip needs 10. Show that *no* method with an error of 1 per cent can get by with fewer than 6.6 bits for each member.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "How likely is it that none of 7,000 marks hits this field" is a power. And "no method" is a counting argument.

(a) A member never: **their fields were marked, and nobody wipes them**. A stranger can get in if all 7 fields happen to be marked by others.

(b) 7,000 marks, each misses the field with the chance 1 − 1/10,000:

$$\left(1-\tfrac{1}{10{,}000}\right)^{7{,}000} \approx e^{-0.7} = 0.497$$

*About half of the fields are empty.*

(c) A field is marked with the chance 0.503. All seven: 0.503⁷ = 0.0082. **Less than one stranger in a hundred.**

(d) With k fields for each name the chance is $$(1 - e^{-k/10})^k$$. For k = 1 it is 0.095: one field alone says too little. For k = 12 it is 0.0136: the strip fills up with marks. In between lies the best value. Call the empty part p = $$e^{-k/10}$$. Then k = −10 ln p, and the logarithm of the chance is k · ln(1 − p) = −10 · ln p · ln(1 − p). Here p and 1 − p may change places, and nothing changes. So the best value lies in the middle, when *half of the strip is marked*: $$e^{-k/10} = \tfrac12$$, so k = 10 ln 2 = 6.93. So **7**. (Compare the neighbours: for 6, 7 and 8 fields the chance is 0.0084, 0.0082 and 0.0085.)

(e) Now 14,000 marks: a field is empty with the chance $$e^{-1.4} = 0.247$$, and a stranger gets in with 0.753⁷ = **0.138**. Every seventh. *Nobody sees an error message.* Members still get in, and so everything seems to be in order. Such a strip must know how many names it was made for.

(f) Think of a gigantic number U of all possible names. A strip in a fixed state lets in at most U/100 strangers (and the members). So it is suitable only for groups of 1,000 people who are *all* among those it lets in. Of all groups of 1,000 this is a part of about (1/100)¹⁰⁰⁰. So at least $$100^{1000}$$ different states are needed, so that every group finds a suitable one. The number of bits is its logarithm: $$1{,}000\cdot\log_2 100 = 6{,}644$$, **6.6 for each member**. The strip needs 9.6 for one per cent. *So it is close to the best there can be, and the count proves it.*

**Check.** (c) at k = 7 and (d): $$\left(\tfrac12\right)^{6.93} = 0.0082$$ ✓.

**Answer:** (a) No; yes. (b) 0.497. (c) 0.0082. (d) 7, when half is marked. (e) 0.138, unnoticed. (f) At least 100¹⁰⁰⁰ states.

</details>

(The strip was described by Burton Bloom in 1970 and is called a **Bloom filter**. Browsers and databases use it to ask the slow memory less often.)

**19.** *The backup.* Carla's camera produces 1 gigabyte of pictures every day. In the night everything is saved. There are three plans:

- *Everything:* each night a complete copy of all pictures so far, in one piece.
- *Only the new:* each night only the pictures of the day, as a piece of its own.
- *Joining:* each night the new day becomes a piece. As long as there are two pieces of the same size, they are copied together into one.

Questions, for a year with 365 nights:

- (a) How much is written in all under the first plan?
- (b) Under the second plan: how much is written, and how many pieces are there in the end? Why is that not good either?
- (c) Under the third plan: which pieces are there after 365 nights? What does that have to do with the binary number of 365?
- (d) Let W(n) be the gigabytes written up to night n. Show that W(2n) = 2W(n) + 2n for n = 1, 2, 4, 8, …. What is W(256)? How does it grow?
- (e) What is the worst night, and how much is written on average?
- (f) A piece turns out to be damaged. Under which plan is that worst?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "As long as there are two of the same size" is the counter of lesson 19.6: a carry. And two halves joined to one is lesson 19.5.

(a) 1 + 2 + … + 365 = 365 · 366/2 = **66,795 gigabytes**. That is 183 times as much as there is.

(b) **365 gigabytes in 365 pieces.** To get everything back one must find, open and join 365 pieces, and to look for one picture one has to search them all.

(c) Two pieces of 1 become a 2, two of 2 a 4, and so on. This is adding 1 in the binary system, with carries. 365 = 256 + 64 + 32 + 8 + 4 + 1, in binary 101101101. So there are **six pieces**: 256, 64, 32, 8, 4 and 1.

(d) After n nights (n a power of two) there is one piece of size n. In the next n nights the same happens once more with new pictures, W(n) again. In the end two pieces of the size n are joined, and 2n gigabytes are written. With W(1) = 1:

$$W(n) = n\,(1 + \log_2 n)$$

W(256) = 256 · 9 = **2,304**. *Each picture is copied at most once for each doubling of its piece*, and there are only $$\log_2 n$$ of these. After 365 nights take the six pieces of (c), each with its own W: 256 · 9 + 64 · 7 + 32 · 6 + 8 · 4 + 4 · 3 + 1 = 2,989.

(e) Night 256: the new day, and then pieces of 2, 4, 8, … up to 256 are written: 1 + 2 + 4 + … + 256 = **511**. On average 2,989/365 = **8.2 gigabytes a night**. *Who cannot bear such a night must join the large pieces in small steps, over many nights.*

(f) Under the first plan a damaged piece does no harm if the older ones were kept: most of it is there many times. Under the second one day is gone. Under the third, if the old pieces are deleted after joining, up to **256 days** may be gone at once. *What was saved in copying was taken from the safety.* So one keeps a second copy somewhere else, whatever the plan is.

**Check.** W(4) by hand: 1; 1 + 2; 1; 1 + 2 + 4. Together 12, and the formula says 4 · 3 = 12 ✓.

**Answer:** (a) 66,795. (b) 365, in 365 pieces. (c) 256, 64, 32, 8, 4, 1. (d) 2,304, like n log n. (e) 511; 8.2. (f) The third, if only one copy exists.

</details>

**20.** *Five couples.* Ulla and Yannis have invited four other couples. At the beginning some people shake hands, but nobody shakes hands with their own partner (or with themselves). Later Ulla asks all nine others how many hands they have shaken, and gets **nine different answers**.

- (a) Which answers are these?
- (b) Who is the partner of the person who has shaken 8 hands?
- (c) How many hands did Yannis shake?
- (d) How many did Ulla shake?
- (e) Is it possible that all *ten* have different numbers?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** People and "has shaken hands" is a graph, and nine different numbers fill nine boxes. *When boxes are just full, one knows everything.*

(a) At most 8 hands are possible (ten people without oneself and the partner). So the answers lie between 0 and 8. That is nine boxes for nine different answers: **0, 1, 2, …, 8**, each once.

(b) Whoever shook 8 hands shook hands with *all* who were allowed, so with everybody except their partner. All those have at least 1. But somebody has 0. That can only be **the partner**. So 8 and 0 are a couple.

(c) Send this couple home. Everybody else has shaken hands with the 8 and not with the 0, so everybody loses exactly 1. There remain four couples, and Ulla would now hear 0, 1, …, 6. That is the same puzzle, smaller. So 7 and 1 are a couple, then 6 and 2, 5 and 3. Yannis is left over, with **4 hands**.

(d) Ulla too has lost exactly one in each round and has 0 at the end: four rounds, so **4 hands**. Ulla has the same number as Yannis. But nobody asked Ulla, and so it did not come up.

(e) **No.** In (d) you see it here, and Example 3 of lesson 19.8 says it for all groups: two always have the same number.

**Check.** Add the ends: 0 + 1 + … + 8 = 36, and Ulla's 4 make 40. An even number, 20 handshakes ✓.

**Answer:** (a) 0 to 8. (b) The one with 0. (c) 4. (d) 4. (e) No.

</details>

**21.** *Necklaces.* Six beads are threaded on a ring, each in one of three colours. Two necklaces are the same if one can be turned into the other. (They lie on the table and are not turned over.)

- (a) How many rows of six beads are there? Why is it wrong to divide this number by 6?
- (b) Make a table: one row for each of the 6 turns (by 0, 1, …, 5 beads), one column for each row of beads, and a cross if the turn does not change it. How many crosses has the row for each turn?
- (c) Count the crosses by columns: show that each *necklace* contributes exactly 6 crosses in all. So how many necklaces are there?
- (d) Now p beads, where p is prime, and k colours. What does the calculation give? What do you learn about $$k^p - k$$?
- (e) How many necklaces are there with 12 beads in two colours?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "The same if turned" makes groups of different size. A table with crosses, counted twice, puts that right.

(a) 3⁶ = 729, and 729/6 is not even a whole number. *Most* necklaces arise from six rows. But one with a repeating pattern arises from fewer: all red from only one, and red blue red blue red blue from two.

(b) A turn by d beads does not change a row if bead i has the same colour as bead i + d, i + 2d and so on. That is a walk on the dial of 6 with steps of d, and it falls into gcd(d, 6) rings. Each ring has one colour, so there are $$3^{\gcd(d,6)}$$ crosses:

| turn | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| rings | 6 | 1 | 2 | 3 | 2 | 1 |
| crosses | 729 | 3 | 9 | 27 | 9 | 3 |

(c) Take a necklace that arises from s different rows. Each of these rows comes back after s turns, so 6/s of the six turns leave it alone. That is s · 6/s = **6 crosses**, whatever s is. So the number of necklaces is the number of all crosses, divided by 6:

$$\frac{729 + 3 + 9 + 27 + 9 + 3}{6} = \frac{780}{6} = 130$$

(d) If p is prime, every turn except the one by 0 has gcd 1, so k crosses. The number is $$\frac{k^p + (p-1)\,k}{p} = \frac{k^p - k}{p} + k$$. A number of necklaces is a whole number. So **p divides $$k^p - k$$**. *That is Fermat's theorem from lesson 19.3, and it was proved by threading beads.*

(e) With gcd(d, 12) for d = 0 to 11: 12, 1, 2, 3, 4, 1, 6, 1, 4, 3, 2, 1. So

$$\begin{aligned} &2^{12} + 2^6 + 2\cdot2^4 \\[4pt] &+ 2\cdot2^3 + 2\cdot2^2 + 4\cdot2 = 4{,}224 \end{aligned}$$

crosses, and 4,224/12 = **352**.

**Check.** Two beads, two colours: (4 + 2)/2 = 3 necklaces: both red, both blue, mixed ✓.

**Answer:** (a) 729; repeating patterns arise from fewer rows. (b) 729, 3, 9, 27, 9, 3. (c) 130. (d) p divides kᵖ − k. (e) 352.

</details>

**22.** *The fifth card.* Somebody from the audience draws five cards from a pack of 52. Lior's assistant looks at them, gives one back to the person and lays the other four in a row on the table, face up. Lior, who was outside, comes in, looks at the four cards and names the fifth.

There are no secret signs. The message lies only in *which* card is hidden and in the *order* of the other four.

- (a) The assistant first looks for two cards of the same suit. Are there always two?
- (b) One of the two is hidden, and the other is laid first. The values 1 to 13 (ace, 2, …, king) stand on a dial of 13. Show that one can always choose so that the hidden card is at most 6 steps further on than the first.
- (c) How do the other three cards say a number from 1 to 6?
- (d) The five cards are 3 of hearts, jack of hearts, 7 of spades, king of clubs, 2 of diamonds. What does the assistant do? (Order of size: by value, and with equal value clubs, diamonds, hearts, spades.)
- (e) How large could the pack be at most, so that the trick is still possible with a cleverer system? *Hint: how many groups of five are there, and how many rows of four?*

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Always" is a question for boxes. "Say a number without words" is a question of how many messages there are.

(a) Four suits, five cards: **yes** (lesson 19.8).

(b) Two values on the dial of 13. From one to the other it is d steps clockwise, from the other to the one it is 13 − d. The two together are 13, so **one of them is at most 6**. Lay the card from which it is the short way, and hide the other one.

(c) Three different cards can be laid in 3! = **6 orders**. Agree on: low, middle, high = 1; low, high, middle = 2; middle, low, high = 3; middle, high, low = 4; high, low, middle = 5; high, middle, low = 6.

(d) Hearts occurs twice: 3 and jack (11). From 3 to 11 it is 8 steps, from 11 to 3 it is 5 steps (12, 13, 1, 2, 3). So **the jack is laid first and the 3 is hidden**. The number to be said is 5: high, low, middle. The other three in order of size: 2 of diamonds, 7 of spades, king of clubs. So on the table lie: **jack of hearts, king of clubs, 2 of diamonds, 7 of spades**.

(e) A pack with n cards has $$\tbinom n5$$ groups of five and n(n − 1)(n − 2)(n − 3) rows of four. Each row can stand for only one group. So there must be at least as many rows as groups:

$$\begin{aligned} &\frac{n(n-1)(n-2)(n-3)(n-4)}{120} \\[4pt] &\le n(n-1)(n-2)(n-3) \end{aligned}$$

That is n − 4 ≤ 120, so **n ≤ 124**. The count says only that more is impossible. That it really can be done with 124 cards is known, but the system is harder to learn. *With 52 cards there is a lot of room, and Lior uses it to have an easy life.*

**Check.** Lior sees the jack of hearts, then high, low, middle = 5. Jack plus 5 on the dial of 13: 16, at 3. The 3 of hearts ✓.

**Answer:** (a) Yes. (b) d or 13 − d is at most 6. (c) By their 3! orders. (d) Jack of hearts, king of clubs, 2 of diamonds, 7 of spades. (e) 124.

</details>

**23.** *A key while the coffee runs.* A new router makes itself a pair of keys as in lesson 19.4. For this it needs two prime numbers with 1,024 binary digits each. It takes a random odd number of this length and tests it. If it is not prime, it takes the next random one.

- (a) Near x, about one number in ln x is prime. How many odd numbers have to be tested on average until one is prime?
- (b) A test calculates one power on the dial of the number, with an exponent of 1,024 binary digits. How many multiplications is that with repeated squaring?
- (c) Each number consists of 16 blocks with 64 digits. A multiplication together with the remainder costs about 2 · 16² = 512 small steps, and the chip does 3 · 10⁹ of them in a second. How long does it take for both primes?
- (d) Most numbers can be thrown out more cheaply: first test the primes from 3 to 97 by division. Of all odd numbers, 24 per cent survive. What does that bring, and why is it 24?
- (e) Next year the primes are to have 2,048 digits. By what factor does the time grow?
- (f) A hundred thousand routers of this kind are switched on at the factory, and each begins with the same "random" number. What happens?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "How long?" with three questions inside: how many attempts, how many steps in an attempt, how dear is a step. Multiply.

(a) $$\ln 2^{1024} = 1{,}024\cdot0.693 = 710$$. So one number in 710 is prime, and since the even ones are left out, one in **355**. On average that makes 355 attempts (waiting for the first success, lesson 14.4).

(b) 1,024 squarings, and a further multiplication for each digit 1, in about half of the places: about **1,536**.

(c) 355 · 1,536 · 512 = 2.8 · 10⁸ steps for one prime. For two: 5.6 · 10⁸, so **0.19 seconds**.

(d) A number survives if it is not divisible by 3, 5, 7, …, 97. By inclusion and exclusion that is the product $$\tfrac23\cdot\tfrac45\cdot\tfrac67\cdots\tfrac{96}{97} = 0.24$$. A prime always survives. So instead of 355 only 85 dear tests are needed: **four times as fast**. *Cheap questions first.*

(e) Twice as many attempts, twice as many multiplications, and each costs four times as much (32 blocks, 32² instead of 16²). So 2 · 2 · 4 = **16 times**, about 3 seconds without the trick of (d). On a small chip in a router that is noticeable.

(f) **All find the same first prime.** There are about 10³⁰⁵ primes of this length, and by chance two devices would never have the same. But a count holds only if the choice is really random. If the second prime is the same as well, all have the *same key*, and each owner can read what is sent to all the others. If it is different (since in the meantime something has happened), two keys have exactly one prime in common, and the gcd takes both apart in much less than a thousandth of a second. That is what the paper of lesson 19.4 found, in tens of thousands of devices.

**Check.** (a) for small numbers: up to 1,000 there are 168 primes, one in 6. Near 1,000 it should be one in ln 1,000 = 6.9 ✓.

**Answer:** (a) 355. (b) About 1,536. (c) 0.19 s. (d) Four times as fast; the product of the 1 − 1/p. (e) 16. (f) The same prime everywhere, and all keys can be broken.

</details>

**24.** *Are the two copies equal?* A library in Lisbon and one in Oslo each have a copy of the same archive, with 10⁹ bits. Are they still equal, bit by bit? The line is slow and dear. To send the whole archive is out of the question.

Read each archive as one gigantic number in binary: A and B, both smaller than $$2^{n}$$ with n = 10⁹. Lisbon draws a prime p by lot from all primes below $$2^{64}$$, calculates where A stands on the dial of p, and sends both numbers. Oslo looks where B stands.

- (a) How many bits go over the line? What do you know for sure if the two places are different? What if they are equal?
- (b) Show that a number D between 1 and $$2^n$$ has at most n different prime divisors.
- (c) Up to x there are about x/ln x primes. How likely is it that different archives look equal?
- (d) How does one calculate where A stands on the dial of p, without ever doing a calculation with a number of 10⁹ digits?
- (e) A thrifty colleague suggests always using the same p. Then only one number has to be sent. Why is that a different thing?
- (f) The places differ. How do the two find the *first* bit that is different, and what does it cost?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A long thing is to be represented by a short one. *There are more archives than fingerprints, so collisions exist. The only question is who chooses.*

(a) Two numbers of 64 bits: **128 bits**. If the places differ, **the archives are different for sure**: equal numbers have equal remainders. If they are equal, then either A = B, or p divides the difference D = A − B by bad luck.

(b) Each prime divisor is at least 2, and their product divides D. If there were more than n, the product would be larger than $$2^n$$. So there are **at most n**.

(c) Only the prime divisors of D deceive. There are at most 10⁹ of them, among

$$\frac{2^{64}}{64\cdot0.693} = 4.2\cdot10^{17}$$

primes. So the chance is at most 10⁹/(4.2 · 10¹⁷) = **2.4 · 10⁻⁹**. *And this holds for every pair of archives*, whatever they look like. To make it smaller, draw a second prime: then it is the square of that.

(d) Read the bits from the left, and keep only the place. For each new bit: **double it, add the bit, throw away full turns.** That is one short step for each bit, and one needs room for a single number. It is the calculation of the IBAN in lesson 19.2.

(e) With a fixed p there are pairs of different archives that *always* look equal, for example A and A + p. If a fault or a person produces just such a pair, it is never noticed, however often one tests. If p is drawn *afterwards*, no pair is bad for more than a tiny part of the draws. *The chance lies in our draw and not in the archives.* About them we need not know anything.

(f) **Halve.** Compare the first halves in the same way. If they are different, the first difference is there, otherwise it is in the second half. Then halve again. The length falls from 10⁹ to 1 in $$\log_2 10^9 = 30$$ steps:

$$T(n) = T\!\left(\tfrac n2\right) + 128 \text{ bits}$$

so 30 · 128 = **3,840 bits**, about five hundred letters. (Oslo answers with one bit each time, "equal" or "different". That makes 30 more.) That would fit on a postcard.

**Check.** (b) for D = 30 < 2⁵: three prime divisors, 2, 3 and 5, and at most five are allowed ✓.

**Answer:** (a) 128; different for sure, equal very probably. (b) Their product would be too large. (c) At most 2.4 · 10⁻⁹. (d) Double, add, reduce. (e) Then the bad pairs are fixed for ever. (f) By halving, 3,840 bits.

</details>

## After the twenty-four

Look at the list in "How to work" again. Hardly any of these problems needed a long calculation, none a slope, and only the doorman a limit. What they needed was the right question at the beginning, and it was nearly always one of two. *What may I forget?* The whole weeks, the shape of the tracks, the houses that are covered. And: *what can no move change?* The number of lumps, the parity of the turned pairs, the place on the dial of the gcd.

Then look at what went wrong for you, and sort it.

- **You took a count that fits for a plan.** Twenty-six cases and twenty-seven answers, nine chips and two layers, a group of three and three slots. (Problems 7, 9 and 11.)
- **You waited for a meeting that never comes,** or did not see that it comes far too soon. (Problems 8 and 3.)
- **You divided where one must not divide,** or left the exponent on the wrong dial. (Problems 13 and 16.)
- **You multiplied the loops** without asking who pays. (Problems 12 and 19.)
- **You counted a thing several times** and did not give it back. (Problems 16 and 21.)
- **You trusted the average.** A single night with 511 gigabytes, one bad step in a video. (Problems 13 and 19.)
- **You forgot who chooses.** A fixed rule against a person who knows it, a random number that is not random. (Problems 10, 23 and 24.)
- **You did not ask what happens without a message.** A strip that is too full, a call that nobody answered, a strip along a line that somebody saved. (Problems 4, 6 and 18.)

One thing runs through all of it. *In whole numbers, small things have large effects.* Ten centimetres of wardrobe decide whether a floor is clean, one swapped pair whether a puzzle can be solved, one common prime whether a lock holds. That is why one cannot round here, and why a proof is worth so much. In the lab three papers live from this. Two of them invent the public lock, and in the third a student of twenty-three finds that everybody has multiplied in too complicated a way for four thousand years.
