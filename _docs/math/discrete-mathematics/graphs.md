---
title: "Graphs"
description: "At three in the morning Ilse starts the only snow plough of a mountain village. There are eleven narrow streets, and for eleven winters Ilse has looked for a route that takes no street twice. There is none, and you can see it by standing at one crossing and counting on your fingers. In this lesson you throw a map away until only points and lines are left, and then find out what they know: when a round trip exists, what it costs when it does not, how few lines hold everything together, and when two drawings show the same thing. You embroider a window with as few threads as possible, dig out water pipes, rescue a radio plan that looks perfect, and read off from a formula how many rings a molecule has. In the paper you read what a neural network can see in a graph, and which two graphs look alike to it for ever."
level: Advanced
time: 5 h
math: true
prereqs:
  - /math/reading-and-reasoning/contradiction-and-contrapositive/
  - /math/advanced-algebra/counting/
  - /math/discrete-mathematics/analysing-an-algorithm/
next:
  - /math/discrete-mathematics/counting-arguments/
---

## The problem

It has snowed all night. At three in the morning Ilse starts the only snow plough of a mountain village. The streets are narrow. One drive along a street, and it is clear from wall to wall.

{% include figure.html name="gr-village" caption="Eight crossings, eleven streets, lengths in metres. The plough stands in a shed at E." %}

All streets together are 3,500 metres long. Ilse's route has 4,750 metres. Four streets are driven a second time, over snow that is already gone, only to get to the next one. For eleven winters Ilse has tried other orders. There is always a street left over at the wrong end of the village.

- Is there a route without a wasted metre, and Ilse has only not found it yet?
- If there is none, *how can one know that*, since nobody can try them all?
- And how long is the best route there is?

## Building the idea

### Step 1: Throw the map away

What matters for the question? Not that the street from A to B has a bend. Not that the church stands at C. Not even, for the moment, how long the streets are. All that matters is *which crossings are joined to which*.

What is left is a number of points, and lines between some of them. This is called a **graph**. (It has nothing to do with the graph of a function. The word is the same, the thing is another.) A point is called a **node** or **vertex**, a line an **edge**. In this lesson we often say point and line. The number of line ends at a point is its **degree**: A has degree 2, B has degree 3, E has degree 4.

Once you have the word, you see graphs everywhere.

| point | line |
| --- | --- |
| crossing | street |
| atom | bond |
| person | knows |
| web page | link (an arrow) |
| exam | same day impossible |

Throwing away is the whole trick. Whatever you find out about the points and lines is then true for the streets, for the atoms and for the acquaintances at once.

### Step 2: In and out

Stand at crossing B, with your collar up, and watch the plough. It comes in by one street and goes out by another. Later it comes in again and goes out again. *Each visit uses up two streets.*

But B has three.

{% include figure.html name="gr-inout" caption="Two streets for the first visit. By the third one the plough comes in and cannot get out." %}

So if the plough only *passes* B, one street is always left over. There are two ways out. The route begins at B: then the first drive goes out without coming in. Or it ends at B: then the last drive comes in without going out.

> A point with an odd degree must be the beginning or the end of the route.

A route has one beginning and one end. So there can be two odd crossings at most, and if the plough has to come home, none. The village has four: B, D, F and H.

*So there is no route without a wasted metre.* Ilse has not been clumsy for eleven winters. And look at what kind of a proof this is. We have not looked at a single route. We looked at one crossing, and the argument holds for all routes at once, also for those that nobody will ever think of.

### Step 3: Count the ends

Is there a village with exactly three odd crossings? Go once round ours and add up the degrees, from A to H:

$$2 + 3 + 2 + 3 + 4 + 3 + 2 + 3 = 22$$

That is twice 11, and it is no accident. Each street has two ends, and at each crossing you have counted the ends that arrive there. In the sum each end is counted once.

> The degrees of all points add up to twice the number of lines.

So the sum is always even. And a sum in which one, three or five odd numbers stand is odd. Hence **the number of odd points is always even**: none, two, four. If you count three odd crossings on a map, you have miscounted (or a street runs over the edge of the map, and its other end is missing). That is a free check, and it takes ten seconds.

(You know this sum already. If everybody in a room shakes hands with everybody else, each of n people shakes n − 1 hands, and that is n(n − 1) ends for n(n − 1)/2 handshakes.)

### Step 4: Is "even" enough?

For a round trip all degrees *must* be even. But does the plough then get round for certain? That is another question, and it needs its own proof.

Assume that all degrees are even, and simply drive off. The only rule: never take a street twice. Where can you get stuck? When you come to a crossing that is not the start, you have used up an odd number of its street ends: two for each earlier visit, and now one. The number of all its ends is even. So at least one is still free, and you can go on. *You can only get stuck at the start.* And since the streets run out some time, you do get stuck there. You have driven a ring.

{% include figure.html name="gr-rings" caption="The first ring is driven and streets are left. A second ring begins at a crossing of the first, and is hooked in there." %}

If all streets are done, good. If not, take the ring away in your mind. It has taken an even number of ends from each crossing, so what is left is even everywhere again. And since the village hangs together, somewhere on the ring there is a crossing with a free street. Drive off from there, get stuck there, and *hook the second ring into the first*. The number of streets left can only fall, so in the end none is left.

> **When is there a round trip?** A graph that hangs together (the proper word is **connected**) has a round trip over every line exactly once if, and only if, all degrees are even. It has such a route from one point to another one exactly when these two are the only odd points.

(For the second sentence, think of an extra line between the two odd points. Now everything is even. Drive the round trip and leave the extra line out.)

Such a round trip is called an **Euler circuit**. Leonhard Euler wrote this about a walk over seven bridges, at a time when nobody had a word for graphs. He said both halves and proved the first. The second one, with the hooked-in rings, was proved by Carl Hierholzer more than a hundred years later.

### Step 5: If it does not work out, pay as little as possible

Ilse still has to clear the snow. Some street must be driven twice. To drive a street twice is the same as if there were *two* streets there. So the question is: which streets must be doubled so that all degrees become even, and so that it costs the fewest metres?

Double one street, and at both of its ends the degree goes up by 1. Double a whole chain of streets, say D to E and E to B. In the middle, at E, two are added, and nothing changes there. Only at the two outer ends does odd become even. So one needs chains that *join the odd crossings in pairs*. And each chain should be as short as possible.

Four odd crossings can be paired in three ways.

{% include figure.html name="gr-pairs" caption="Three ways to pair B, D, F and H, each with the shortest chains." %}

| pairs | metres driven twice |
| --- | --- |
| B with D, F with H | 600 + 200 = **800** |
| B with F, D with H | 650 + 600 = 1,250 |
| B with H, D with F | 550 + 750 = 1,300 |

The best is 800 metres, so 4,300 in all. Here is such a route:

E B A D E F C B E H F H G D E

Count with your finger: fourteen drives, the eleven streets and three of them again. Ilse's 4,750 metres were the second row. *From tomorrow each round is 450 metres shorter, and no Ilse in the world will ever find a shorter one.*

(Can a cleverer choice of doubled streets be cheaper than such chains? No. The doubled streets by themselves are a graph, too, and in it exactly B, D, F and H are odd. By Step 3 the number of odd points in each lump of it is even. So from B one can walk along doubled streets to another one of the four. Take this walk out, and the other two are the only odd ones left, so they are joined as well. Whatever is doubled, there are two chains in it that make up a pairing.)

With four odd crossings one can try all pairings. With twenty there are 654,729,075. For this, too, there is a fast method, but it is no longer one for the back of an envelope. The question itself was first studied in 1960 by Meigu Guan, for people who carry letters, and it is still called the **Chinese postman problem**.

{% include viz.html type="function-plot" family="plough" caption="A walk over all lines. Choose a map, a way of going and the starting point, and move the plough one line at a time. The points with a ring round them are odd." %}

*Try it:* take the village and drive until the plough is stuck. Try all eight starting points. The place where it gets stuck is an odd crossing each time. Then take the village with three streets doubled and start at point 1, which is A. The plough gets stuck again, with six lines left, but now at the *start*. Choose "hook rings in" and drive once more. At last take the house with a roof. From which points does it work?

### Step 6: The fewest lines that hold everything together

On the worst mornings there is no time for the whole village. First it only matters that the doctor can get from every crossing to every other one, no matter how far round. *How many of the eleven streets are enough?*

Think it from the other side. Nothing is cleared yet. There are eight crossings, each on its own: eight lumps. (The proper name for a lump is **connected component**.) Now clear one street after the other. For each there are only two possibilities.

- It joins two different lumps. Then there is *one lump fewer*.
- Both of its ends lie in the same lump. Then one could get there already. The street closes a *ring*, and the number of lumps stays.

From eight lumps to one it takes seven joining streets, whichever they are. So six are never enough, and seven are enough if none of them is wasted on a ring.

{% include figure.html name="gr-tree" caption="Seven streets hold the eight crossings together. Each of the other four, drawn thin, would close a ring." %}

A graph that hangs together and has no ring is called a **tree**. If it is part of a larger graph and touches all of its points, like the thick streets here, it is a **spanning tree** of that graph.

> A tree with n points has n − 1 lines. With fewer lines it falls apart, with more there is a ring.

And for every graph one can read off how many lines are more than needed: here 11 − 7 = 4. That is the number of blocks of houses, by the way: each of the four thin streets cuts off one more.

### Step 7: The same graph or not?

In the next valley there are two hamlets, each with six crossings and five streets. Two people have drawn them. The drawings look different, but a drawing is only a drawing. *Is it the same net of streets?*

Two graphs are the same, or **isomorphic**, if the points of one can be renamed so that exactly the same pairs are joined as in the other one. The two answers need different kinds of proof.

*To show that they are the same,* give the renaming. Everybody can check it line by line.

*To show that they are different,* it is not enough that you have found no renaming. (Ilse had found no route for eleven winters, either, and until Step 2 that meant nothing.) You need something that can be counted *without the names* and that comes out differently: the number of points, of lines, of lumps, of triangles, or the list of degrees.

{% include figure.html name="gr-twins" caption="Six points, five lines, degrees 3, 2, 2, 1, 1, 1 on both sides. Is it the same tree?" %}

Here all of these counts agree. That proves *nothing*. So look more closely. On both sides there is exactly one point with three lines. A renaming would have to send one to the other. On the left its neighbours have the degrees 1, 1, 2. On the right they have 1, 2, 2. So it does not work, and the trees are different.

Do not only ask each point how many neighbours it has. Ask what kind of neighbours they are. And then what kind of neighbours those have. How far does one get with this? That is exactly the question of the paper below.

## Where the formula comes from

**Twice the lines.** Make a table with one row for each point and one column for each line. Put a mark where the line ends at the point. Now count the marks in two ways. Row by row you get the degrees. Column by column you get 2 each time. It is the same heap of marks, so

$$d_1 + d_2 + \dots + d_n = 2m$$

where m is the number of lines. (A loop, a line from a point back to itself, has both ends there and counts 2.)

**Lumps, lines and rings.** Put the m lines down one after the other. Let r be the number of those that close a ring. The others, m − r, each make one lump fewer. We begin with n lumps and end with c. So m − r = n − c, and

$$r = m - n + c$$

On the right stand three numbers that have nothing to do with the order. So r does not depend on the order, either, although it is not at all the same lines that close a ring if you begin elsewhere. For a graph that hangs together c is 1. For a tree also r is 0, and that is m = n − 1.

**A tree has at least two ends.** A point of degree 1 is called a **leaf**. In a tree with n ≥ 2 points the degrees add up to 2(n − 1) = 2n − 2. If all points except one had degree 2 or more, the sum would be at least 2(n − 1) + 1. That is more than 2n − 2. So at least two points have degree 1. This is why one can always take a tree to pieces from the outside, leaf by leaf, and many proofs do just that.

**How many threads?** Suppose that a connected graph has 2k odd points, k at least 1, and you may set down anew. How many open routes does it take to cover each line once? *At least k,* because each odd point must be an end of a route, and each route has two ends. *And k are enough:* add k extra lines that join the odd points in pairs. Now everything is even, and there is a round trip. Take the k extra lines out again, and the ring falls into k pieces. (None of the pieces is empty, because no two extra lines meet at a point.)

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Every line has two ends. So the degrees add up to twice the lines, and odd points come in pairs. Whoever passes a point uses up two ends. So odd points can only be beginning or end, and if there are none, I walk until I am stuck, which can only be at the start, and hook in rings. Every new line joins two lumps or closes a ring. So n points need n − 1 lines, and everything beyond that is a ring.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A window with nine panes

Bea's embroidery machine is to stitch a window with nine panes on 300 bags. The pattern has 24 short lines.

{% include figure.html name="gr-window" caption="Sixteen crossings, 24 lines. At the crossings with an open ring an odd number of lines meets." %}

The machine stitches one line in 3 seconds. Each thread costs another 8 seconds for beginning and cutting off. The machine may also stitch over a line that is already there. Nobody sees that, but it takes 3 seconds again. How should it go?

**Asked.** The order with the least time.

**Plan.** The lines are a graph. Find the odd points. They say how many threads are needed at least. Then weigh a new thread against a line stitched twice.

**Work.** The four outer corners have degree 2, the four inner crossings have degree 4. The eight crossings in between, on the sides, have degree 3. So there are eight odd points. (An even number. Good.)

*Without any line twice.* Each odd point must be the end of a thread. A thread has two ends. So at least four threads are needed. Are four enough? The four long inner lines each lead from one odd point to another. The first thread begins at the left end of the upper one, goes once round the whole frame, and then crosses along this line. The other three threads are the other three lines. That is 12 + 3 lines and three times 3, together 24. So four are enough.

*With one line twice.* Stitch a line between two odd neighbours twice. Then these two are even, and one thread fewer is needed. On each side of the window two odd points stand next to each other. So with k threads one needs 4 − k lines twice.

| threads | lines twice | seconds |
| --- | --- | --- |
| 4 | 0 | 24 · 3 + 4 · 8 = 104 |
| 3 | 1 | 25 · 3 + 3 · 8 = 99 |
| 2 | 2 | 26 · 3 + 2 · 8 = 94 |
| 1 | 3 | 27 · 3 + 1 · 8 = **89** |

A round trip with one thread would need all four lines twice, 92 seconds. That is not worth it, because the thread need not come home.

**Close.** One thread, three lines twice, 89 seconds. Against the four threads this saves 15 seconds for each bag, and for 300 bags an hour and a quarter. Look at how the rows differ: each step down exchanges one new thread (8 seconds) for one short line (3 seconds). *So one need not calculate the table at all.* As long as a doubled line is cheaper than a new thread, double. If the lines took 10 seconds each, it would be the other way round, and the first row would win. The graph says what is possible. What is best is said by the prices.

### Example 2: Your move. Pipes in the frost

Jorn runs a small campsite. From the well W thirteen pipes lead to eight taps, some directly, most of them from tap to tap. In winter every pipe that carries water has to be heated. The others are emptied.

{% include figure.html name="gr-camp" caption="The well, eight taps and thirteen pipes, lengths in metres." %}

- (a) How many pipes can be emptied at most, if every tap is still to get water?
- (b) Which ones should be heated, so that it is as few metres as possible? Try this rule: take the shortest pipe, then the next shortest, and so on, but leave out each one that closes a ring.
- (c) The rule never looks ahead. Why can one trust it all the same?
- (d) The insurance demands more: if any one of the heated pipes bursts, every tap must still get water. How many pipes are needed at least? Find a solution with that number.

<details class="check" markdown="1">
<summary>Part (a): how many can go</summary>

Nine points, the well and eight taps. To hold them together it takes 9 − 1 = 8 pipes. So at most 13 − 8 = 5 can be emptied. Whichever tree you leave, it is always five.

</details>

<details class="check" markdown="1">
<summary>Part (b): the shortest net</summary>

In the order of length: FG 20, AB 25, WA 30, CD 35, FH 38, CE 40. Until now each joins two lumps. Then WB 45: W and B already hang together by way of A, so it closes a ring. Leave it out. GH 48 closes a ring, too. BD 50 joins the lump W A B with the lump C D E. DE 55 and AC 60 close rings. EG 65 joins the rest. Now there are eight pipes, and it is finished.

20 + 25 + 30 + 35 + 38 + 40 + 50 + 65 = 303 metres.

{% include figure.html name="gr-camp-tree" caption="Eight pipes, 303 metres. Each of the other five would close a ring in which it is the longest." %}

</details>

<details class="check" markdown="1">
<summary>Part (c): why the rule may be trusted</summary>

Suppose that somebody has a net that costs less. Let e be the first pipe that the rule took and that is missing in that net. Put it in. That closes a ring. When the rule took e, it joined a lump with something outside. The ring goes out of this lump by way of e, so it must come back in by another pipe f.

At that moment f was still free: it had not been taken, and it had not been left out either, because it joins two different lumps. So the rule could have taken f and preferred e. Hence *f is not shorter than e.* Take f out and leave e in. The net still holds together, it has not become longer, and now it has every pipe that the rule took up to e, and e as well. (None of these was f, because f was still free.) Do the same with the next pipe of the rule that is missing, and so on, until nothing is different. So the other net was not cheaper after all.

</details>

<details class="check" markdown="1">
<summary>Part (d): one pipe may burst</summary>

In a tree every pipe is the only connection of something. So a tree will not do. If a tap has only one heated pipe, that pipe must not burst. So each of the nine points needs at least two. The degrees add up to at least 18, and that is at least 9 pipes.

With 9 pipes each point has exactly two, so it has to be one single ring through all nine. There is one: W A C E G H F D B and back to W. It has 30 + 60 + 40 + 65 + 48 + 38 + 70 + 50 + 45 = 446 metres.

</details>

**Answer:** (a) 5. (b) FG, AB, WA, CD, FH, CE, BD, EG, 303 metres. (c) Every net can be changed into this one without becoming longer. (d) 9 pipes, a ring of 446 metres.

**Close.** The rule of (b) is called Kruskal's algorithm. How a computer carries it out quickly is told in [Minimum Spanning Tree](/algorithms/graph/minimum-spanning-tree/). In (d) it was one pipe more, and half as many metres again: that is the price of being safe against one burst. A tree is the *cheapest* thing that hangs together and at the same time the *most delicate*. No line of it is superfluous, and that means that no line of it may fail. (In (d) we have found the net with the fewest *pipes*. Here it also has the fewest metres, but nothing in our argument says so. For large nets no fast method is known for this second question.)

### Example 3: Off the usual path. Everybody has three partners

In a wide valley there are twelve fire stations. If the telephone fails, they want to hear each other by radio. A radio set can hold three fixed partners. Messages are passed on from station to station. Tilde draws a plan with 18 connections, and each station has exactly three.

**The wrong turn.** Tilde thinks: "Storms bring masts down. Suppose that even two connections fail at the same time. Every station has three. So each of them still has at least one. *Nobody is cut off.*" The plan is approved.

In November one mast falls, one single connection. From then on five stations hear nothing from the other seven.

{% include figure.html name="gr-fire" caption="Eighteen connections, three at each station. One of them carries everything." %}

**What went wrong.** "Each station still has a partner" is true. But it is a statement about *one point at a time*. "All of them hang together" is a statement about *all groups*: whichever way you divide the stations into two heaps, at least one connection must lead from one heap to the other. The five have each other. None of them is without a partner, and still the five are cut off.

**How to notice.** Take a group and count its line ends. In a group of five there are 3 · 5 = 15 ends. Each connection inside uses two of them. So the number that leads out is *odd*: 1, 3, 5, and 1 is possible. In a group of six there are 18 ends. The number leading out is even. It can be 2. *It can also be 0.* A plan with two closed groups of six, each station with three partners, would have been just as correct by Tilde's rule, and it would have been in two pieces from the first day.

**The right way.** Do not count at the points, count at the cuts. Lay the twelve stations in a ring. That is 12 connections, two at each station. As the third partner each gets the station *opposite*, six further on.

{% include figure.html name="gr-fire-ring" caption="A ring and six lines across. Any two connections may fail." %}

Now let any two connections fail. If at most one of them belongs to the ring, what is left of the ring is still a chain through all twelve. If both belong to the ring, it falls into two arcs. The shorter one has at most six stations. The station opposite each of them is six further on, so it lies in the other arc. All of these lines across are still there. So the arcs hang together.

**Close.** The same number of radio sets, the same number of connections, three at each station. The first plan dies of one failure, the second survives any two. *A property that you can check at each single point does not become a property of the whole by itself.*

But there is a threshold. If each of the twelve had at least six partners, any plan would do. For suppose it fell into two lumps. The smaller one has at most six stations, so each of them has at most five partners in it. That contradicts six. With five partners each it can still go wrong: two groups of six, everybody with everybody.

## What people get wrong

**1. Mixing up "every line once" and "every point once".** For the snow plough you count degrees, and the answer is there. A round trip that visits every *point* once, like the ring of pipes in Example 2, sounds just as harmless. For this no quick test is known, although people have searched for one for generations. *How to notice:* ask what is to be used up, the streets or the crossings. A plough clears streets. A parcel van visits doors.

**2. Forgetting that the graph must hang together.** Two separate rings have even degrees everywhere, and no round trip. *How to notice:* before you count degrees, walk from one point to all the others.

**3. Reading something into the drawing.** Two lines that cross on paper do not meet, unless a point is drawn there. A bridge over a street is not a crossing. And a point in the middle of the picture is not in the middle of anything. *How to notice:* could you say the same with a list of pairs? If not, it comes from the drawing.

**4. "n − 1 lines, so it is a tree."** A triangle and a lonely point have four points and three lines. It takes two of the three: n − 1 lines, no ring, hangs together. Then the third follows. *How to notice:* r = m − n + c has *three* numbers on the right. Whoever says nothing about c has forgotten one.

**5. "All counts agree, so it is the same graph."** Counts can only show that two graphs are *different*. *How to notice:* ask for the renaming. Without it nobody has shown that they are the same.

**6. Counting each line twice.** "Forty people, and each of them knows five others, so there are 200 acquaintances." There are 100. *How to notice:* you have gone round the points and counted at each. Then you have counted ends. Divide by two.

**7. Pairing the nearest odd points first.** Four odd points lie on one long road, at kilometre 0, 10, 19 and 29. The nearest two are 9 apart. If you pair them, the outer two are left, 29 apart: 38 kilometres. The other way it is 10 + 10 = 20. In Example 2 the greedy rule was right, and we have proved it. Here it is wrong. *How to notice:* the first choice decides what is left for the last. Then "always the best one now" needs a proof, or a second look.

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more.

### Warm-up

**1.** A graph has the points 1 to 8 and the lines 1–2, 1–3, 2–3, 3–4, 5–6, 6–7, 6–8.

- (a) Write down the degrees and check their sum.
- (b) How many lumps are there?
- (c) How many lines close a ring? Use the formula, then look.
- (d) Which are the leaves?
- (e) One more line is drawn. What can happen to the number of lumps and of rings?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From 1 to 8: 2, 2, 3, 1, 1, 3, 1, 1. The sum is 14, twice 7.

(b) Two: 1, 2, 3, 4 and 5, 6, 7, 8.

(c) r = m − n + c = 7 − 8 + 2 = 1. It is the triangle 1, 2, 3.

(d) The points of degree 1: 4, 5, 7, 8.

(e) If the line leads from one lump to the other, there is one lump and still one ring. If it stays within a lump, there are two lumps and two rings. In both cases r − c goes up by 1.

**Check.** Each lump by itself: the first has 4 points and 4 lines, so one ring. The second has 4 points and 3 lines, so it is a tree ✓.

**Answer:** (a) 2, 2, 3, 1, 1, 3, 1, 1, sum 14. (b) 2. (c) 1. (d) 4, 5, 7, 8. (e) Either one lump fewer or one ring more.

</details>

**2.** *The walk from which it all came.* In Königsberg a river flowed round an island, the Kneiphof. In Euler's time there were seven bridges: two from the Kneiphof to the northern bank, two to the southern bank, one to a second island, and from this one bridge to each bank. People asked whether one can go for a walk over each bridge exactly once.

{% include figure.html name="gr-bridges" caption="Four pieces of land, seven bridges." %}

- (a) Can it be done?
- (b) A rich citizen pays for one more bridge. Where should it stand, so that the walk becomes possible? Does the place matter?
- (c) How many new bridges are needed so that one can also end where one began?
- (d) Today two of the bridges to the Kneiphof are missing, one to each bank. Is there a walk over the five that are left? Where does it begin?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The points are the four pieces of land. The Kneiphof has 5 bridges, the northern bank 3, the southern bank 3, the second island 3. All four are odd. At most two may be. So it cannot be done.

(b) A bridge between any two of them makes these two even. The other two stay odd, and the walk leads from one to the other. The place does not matter.

(c) Two: they must join the four odd ones in pairs.

(d) The Kneiphof now has 3, each bank 2, the second island 3. Two are odd. So there is a walk, and it begins on one island and ends on the other.

**Check.** (d) K for the Kneiphof, N and S for the banks, L for the other island: K N L S K L. That is K–N, N–L, L–S, S–K, K–L, all five ✓.

**Answer:** (a) No, four odd points. (b) Between any two of the four. (c) 2. (d) Yes, from one island to the other.

</details>

**3.** Somebody tells you only the degrees. Is there such a graph, without loops and with at most one line between two points? If so, draw one. If not, say why.

- (a) 3, 3, 2, 2, 1
- (b) 4, 1, 1, 1, 1
- (c) 4, 4, 2, 1, 1
- (d) 3, 3, 2, 2, 2
- (e) 5, 3, 2, 1, 1

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The sum is 11, odd. No.

(b) A star: one point in the middle, four around it. Yes.

(c) The sum is 12. That is not forbidden. But there are five points, and whoever has 4 lines is joined to all the others. Two such points: then each of the other three has at least 2 lines. But two of them have only 1. No.

(d) The sum is 12, six lines. Take a ring of five and one line across. Yes.

(e) The sum is 12. But with five points nobody can have 5 neighbours. No.

**Check.** (d) Ring 1 2 3 4 5 and the line 1–3: degrees 3, 2, 3, 2, 2 ✓. An even sum is needed, but (c) and (e) show that it is not enough.

**Answer:** (a) No, odd sum. (b) Yes, a star. (c) No. (d) Yes, a ring with one line across. (e) No.

</details>

**4.** Trees.

- (a) A tree has 20 points. How many lines?
- (b) A graph with 20 points has no ring and consists of three lumps. How many lines?
- (c) A connected graph with 20 points has 23 lines. How many can be taken away at most, if one chooses well, so that it still hangs together?
- (d) In a family tree of languages each leaf is a language that is spoken today. At each inner point exactly three lines meet. There are 16 leaves. How many inner points are there, and how many lines?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 19.

(b) m = n − c = 17.

(c) r = 23 − 19 = 4. If one always takes a line that lies on a ring, one can take away four. Then it is a tree, and the next one makes it fall apart.

(d) Let i be the number of inner points. Then there are i + 16 points and i + 15 lines. The degrees: 3i + 16 = 2(i + 15), so i = 14. There are 29 lines.

**Check.** (d) with 3 leaves: 3i + 3 = 2(i + 2) gives i = 1, a star with three arms ✓. With each new leaf there is one more inner point. So always two fewer inner points than leaves.

**Answer:** (a) 19. (b) 17. (c) 4. (d) 14 inner points, 29 lines.

</details>

**5.** True or false? Give a reason or a counterexample.

- (a) There is a graph with seven points, each of degree 3.
- (b) If each point has degree 2, the graph is a ring.
- (c) If a line lies on a ring, one can take it away, and what hung together still hangs together.
- (d) A connected graph with as many lines as points has exactly one ring.
- (e) In every graph the number of *even* points is even.
- (f) In every connected graph there is a round trip that uses each line exactly twice.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. The sum would be 21.

(b) False. It can be several rings, for example two triangles.

(c) True. Whoever used this line goes the other way round the ring.

(d) True. r = m − n + 1 = 1. Take away a line of the ring, and a tree is left. In a tree there is exactly one way between two points, so the line closes exactly one ring.

(e) False. A row of three points has the degrees 1, 2, 1, and only one of them is even. The number of *odd* points is even. What is left over can be anything.

(f) True. Double every line. Then each degree is twice what it was, so even.

**Check.** (f) on a single line: go there and back ✓.

**Answer:** (a) F (b) F (c) T (d) T (e) F (f) T.

</details>

### In the wild

**6.** *What a formula gives away.* In most molecules of living things a carbon atom (C) has four bonds, nitrogen (N) three, oxygen (O) two, hydrogen (H) one. A double bond counts as two lines. Ulf gets formulas from a measuring device. It says how many atoms of each kind there are, but not how they hang together.

- (a) A molecule of n carbon atoms and hydrogen has no ring and no double bond. How many hydrogen atoms does it have?
- (b) Benzene is $$\mathrm{C_6H_6}$$. How many rings and additional bonds are there together?
- (c) Do the same for caffeine, $$\mathrm{C_8H_{10}N_4O_2}$$.
- (d) A report says $$\mathrm{C_7H_{13}}$$ for an ordinary liquid. Why does Ulf send it back?
- (e) Two bottles have the same formula $$\mathrm{C_6H_{12}}$$, and the liquids behave differently. What can Ulf say about them?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Atoms are points, bonds are lines, and the number of bonds of an atom is its degree. A molecule hangs together.

(a) It is a tree. The degrees: 4n + h. The lines: n + h − 1. So 4n + h = 2(n + h − 1), and that gives h = 2n + 2.

(b) The degrees: 6 · 4 + 6 = 30, so 15 lines. For 12 atoms 11 would be enough. 15 − 11 = 4. (It is one ring and three double bonds.)

(c) The degrees: 32 + 10 + 12 + 4 = 58, so 29 lines. There are 24 atoms, 23 lines would be enough. That leaves 6. (In truth: two rings and four double bonds.)

(d) The degrees: 28 + 13 = 41. That is odd, and no graph has that. So a number is wrong.

(e) 24 + 12 = 36, so 18 lines on 18 points, one more than needed. *One ring or one double bond.* Which of the two, the formula does not say. The two liquids may differ in exactly that.

**Check.** (a) Methane $$\mathrm{CH_4}$$, propane $$\mathrm{C_3H_8}$$ ✓. And each hydrogen pair fewer than 2n + 2 makes one ring or one bond more: benzene has 6 in place of 14, four pairs fewer ✓.

**Answer:** (a) 2n + 2. (b) 4. (c) 6. (d) The sum of the degrees is odd. (e) Each has one ring or one double bond.

</details>

**7.** *Esme's trick.* A box of dominoes has 28 stones: each pair of the numbers 0 to 6 once, and seven doubles. The stones are laid in a chain, equal numbers touching. Esme lets a guest do this and goes out of the room. Before anybody has laid the first stone, Esme has written the two numbers at the ends of the chain on a slip of paper. It is always right.

- (a) Think of the numbers as points and the stones as lines. Which graph is it? Why do all 28 stones fit into one chain, and why are both ends then equal?
- (b) Esme has secretly put the stone with 2 and 5 into a pocket. What is on the slip of paper?
- (c) A guest wants to do the trick with the box in which all stones with a 0 are missing. How long is the longest chain now?
- (d) The large box has the numbers 0 to 9 and 55 stones. How long is the longest chain?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Each stone once, equal numbers touching: that is a walk over every line exactly once.

(a) Seven points, and each is joined to each other one. So each has degree 6. A double is a loop at one point, one puts it in when one comes by. All degrees are even, and everything hangs together. So there is a round trip, and a round trip ends where it began.

(b) If the line from 2 to 5 is missing, 2 and 5 are the only odd points. Every chain with all the other stones begins at one and ends at the other. So the slip says "2 and 5". It *must* come out like this, however the guest lays them.

(c) Six numbers, each joined to the five others. The degree is 5, so all six points are odd. At most two may stay odd. So at least two stones must be left out, and they must join four different numbers in pairs. There are 15 stones and 6 doubles, 21 in all. So the longest chain has 19.

(d) Ten numbers, each of degree 9, ten odd points. Four stones must be left out: 55 − 4 = 51.

**Check.** (b) A small box with 0, 1, 2 has the stones 0–1, 1–2, 0–2 and three doubles. Without 1–2 one can lay 1–1, 1–0, 0–0, 0–2, 2–2. The ends are 1 and 2 ✓.

**Answer:** (a) Everybody joined to everybody, all degrees 6. (b) 2 and 5. (c) 19. (d) 51.

</details>

**8.** *A lock without an Enter key.* The keypad at Rafi's garage opens as soon as the *last four* digits pressed are the right ones. There are 10,000 codes.

- (a) A thief presses one code after the other, two presses per second. How long does it take at most?
- (b) The thief notices that after 1234 a single press on 5 also tries out 2345. Now take each group of *three* digits as a point. From each point draw an arrow for each digit that can be pressed next. What is an arrow? How many arrows come in at a point, how many go out?
- (c) With arrows, a round trip exists if everything hangs together and *as many arrows come in as go out* at every point. Why? How many presses are now enough for all 10,000 codes? Could it be done with fewer?
- (d) Do it by hand for a lock with only the digits 0 and 1 and codes of three digits.
- (e) What should Rafi's next keypad have?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Every code once, and each follows from the one before: a walk over every line exactly once, now with arrows.

(a) 40,000 presses, 20,000 seconds, more than five and a half hours.

(b) From the point 123 the arrow "4" leads to the point 234. The arrow is the code 1234. So the arrows are the 10,000 codes. Ten go out of each point, one for each digit. Ten come in, one for each digit that can have stood in front.

(c) As in Step 4: whoever comes to a point has used one more arrow in than out there, unless it is the start. So there is still one that leads out. One gets stuck only at the start and hooks in rings. Everything hangs together, because from any three digits one gets to any other three with three presses. So there is a round trip over all 10,000 arrows. To get to the first point takes 3 presses, and then each press is a new code: 10,003 presses. It cannot be fewer, since each press after the third completes only one code. At two per second that is 1 hour 23 minutes, a quarter of (a).

(d) The points are 00, 01, 10, 11. For example 0001011100. It has 10 = 8 + 2 presses.

{% include figure.html name="gr-lock" caption="Four points, eight arrows, each arrow is a code with three digits." %}

(e) An Enter key would already help: then no press can serve two codes, and each code costs five presses of its own. But above all, a pause after a few wrong attempts. The number of presses is only a problem for the thief if each of them costs time.

**Check.** (d) Read off groups of three: 000, 001, 010, 101, 011, 111, 110, 100. All eight, none twice ✓.

**Answer:** (a) 20,000 seconds, more than 5½ hours. (b) An arrow is a code; ten in, ten out. (c) 10,003 presses, about 1 h 23 min, and not fewer. (d) For example 0001011100. (e) A pause after wrong attempts.

</details>

**9.** *Two tanks.* Finn has taken over nine kinds of fish, A to I, and two tanks. Some pairs fight: A–F, A–H, F–C, H–C, C–E, E–B, E–G, B–I, G–I, I–D.

- (a) Finn puts A into tank 1. What follows for the others? Share them out.
- (b) A dealer calls: D and A do not get along either. Show that now two tanks are not enough, whatever Finn does.
- (c) For which lists are two tanks enough? Find the rule.
- (d) Finn thinks of a third tank. Does the method of (a) work then, too?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Kinds are points, fights are lines. Each point gets one of two colours, and both ends of a line must be different.

(a) A in 1. So F and H in 2. So C in 1. So E in 2. So B and G in 1. So I in 2. So D in 1. Nothing was free to choose. Tank 1: A, B, C, D, G. Tank 2: E, F, H, I. Go through the ten pairs: each is separated.

(b) By (a) everything is forced once A is placed, and D ends up with A. If A goes into tank 2, everything is swapped, and D is again with A. In other words: A F C E B I D and back to A is a ring of *seven*. Along a ring the tanks must alternate, and with an odd number this does not work out.

(c) Two tanks are enough exactly when there is *no ring with an odd number of lines*. If there is one, it does not work. If there is none, start in each lump at one point and put the others in turn into the other tank, as in (a). Suppose that two neighbours came into the same tank in this way. Then the ways to them from the start both have an even number of lines, or both an odd number. Leave out the piece at the beginning that they share. What is left of the two ways has an even number of lines together, and with the line between the two neighbours it closes a ring. That ring is odd, and there was none.

(d) No. In (a) each step was forced: not in 1 means in 2. With three tanks "not in 1" leaves a choice, and a wrong choice may come out only much later. For three tanks no method is known that is always fast.

**Check.** The rings of the first list are A F C H and E B I G. Both have four lines ✓.

**Answer:** (a) A, B, C, D, G and E, F, H, I. (b) A ring of seven. (c) If there is no odd ring. (d) No, there is no longer one forced step after the other.

</details>

**10.** *Twelve, always twelve.* Amara sews footballs. A net of seams lies on a ball. Let it have n corners, m seams and F pieces of leather, and let it hang together.

- (a) Begin with a tree in the net: it has n − 1 seams, and the ball is still in one piece. Add the other seams one at a time. What does each do? Show that n − m + F = 2.
- (b) A football has pieces with five and with six corners, and at each corner three seams meet. Show that there are exactly twelve pieces with five corners, no matter how many with six.
- (c) The usual ball has twenty pieces with six corners. How many corners and seams does it have? A seam is 4.5 cm long. How long are all of them?
- (d) Amara would like to sew all of it with one thread, without cutting. A seam may be gone over twice. Is it possible?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Lines that close rings, only now a ring on a ball cuts something off.

(a) A tree has no ring, so it separates nothing: one piece. Each further seam closes a ring within the net, and a ring on a ball divides the piece in which it is drawn into two. So each gives one piece more. There are m − (n − 1) of them: F = 1 + m − n + 1. That is n − m + F = 2.

(b) Let p be the number of pieces with five corners, h with six. Go round the pieces and count seams: 5p + 6h. Each lies between two pieces, so 2m = 5p + 6h. Go round the pieces and count corners. Each corner belongs to three pieces, so 3n = 5p + 6h. And F = p + h. Take the formula six times:

$$\begin{aligned} 12 &= 6n - 6m + 6F \\[4pt] &= (2 - 3)(5p + 6h) + 6p + 6h \\[4pt] &= p \end{aligned}$$

(c) 5 · 12 + 6 · 20 = 180. So 60 corners and 90 seams, 4.05 metres.

(d) Yes. All 60 corners are odd, so with each seam only once Amara would need at least 30 threads. But if every seam is sewn twice, all degrees are even (Problem 5(f)). With fewer seams twice it works too: it is enough to double 30 seams that join the corners in pairs.

**Check.** (a) A cube has 8 corners, 12 edges, 6 faces: 8 − 12 + 6 = 2 ✓. (c) 60 − 90 + 32 = 2 ✓.

**Answer:** (a) Each cuts one piece into two. (b) p = 12. (c) 60 corners, 90 seams, 4.05 m. (d) Yes, if some seams are sewn twice.

</details>

### Stretch

**11.** *How far apart?* In Gael's machine room each computer has 4 sockets, and a message is passed on from one to the next.

- (a) How many computers can one computer reach in at most 3 steps, at the very most?
- (b) With 3 sockets and 2 steps, how many computers can there be at most? Find a net that reaches this number.
- (c) Gael has 1,000 computers with 4 sockets. At least how many steps must be allowed between the farthest two? How many are there if Gael lays a carpet of 25 times 40, each joined to its four neighbours and the borders joined to the opposite ones? And in a ring?
- (d) Suppose that each person on Earth knows 150 others, and that there are 8 billion people. At least how many steps lie between the farthest two? Why is this no proof that it really is so few?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Itself, 4 neighbours, and from each of these at most 3 new ones, since one socket leads back: 1 + 4 + 12 + 36 = 53.

(b) 1 + 3 + 6 = 10. And there is a net with 10: a ring of five outside, a star of five inside, and a line from each point outside to one inside.

{% include figure.html name="gr-ten" caption="Ten points, three lines at each, and never more than two steps." %}

(c) In k steps one reaches at most $$1 + 4(1 + 3 + \dots + 3^{k-1}) = 2 \cdot 3^k - 1$$. For k = 5 that is 485, too few. For k = 6 it is 1,457. So at least 6. In the carpet one goes at most 12 one way and 20 the other, 32 steps. In a ring 500. So there is a lot of room for better plans between 6 and 32.

(d) At most 1 + 150 + 150 · 149 + 150 · 149² + 150 · 149³, about 500 million, in four steps. So at least five steps. But it is only a bound from below. The acquaintances of my acquaintances are for the most part acquaintances of mine, too, and are counted many times here. And whether it hangs together at all is not known by counting. (That it is really few steps was found out by measuring.)

**Check.** (b) In the picture: from an outer point one reaches 3 at once, and from there 2 more each, 1 + 3 + 6 ✓. All ten starting points give 10.

**Answer:** (a) 53. (b) 10. (c) At least 6; carpet 32; ring 500. (d) At least 5; it is only a bound from below.

</details>

**12.** *How many trees?* The points 1 to n are given. How many different trees are there on them? Here is a trick. Take the leaf with the smallest number, *write down its neighbour*, and take the leaf away. Repeat this until only two points are left.

- (a) Do it for the tree with the lines 1–3, 2–3, 3–4, 4–5.
- (b) How often does a point stand in the list, compared with its degree? From this, find the tree on 5 points with the list 4, 1, 1.
- (c) So each list of n − 2 numbers belongs to exactly one tree. How many trees are there on 4 points? On the eight crossings of Ilse's village, if streets could be built anywhere?
- (d) In a family tree one point is the founder. Compare with the numbers $$1, 1, \tfrac32, \tfrac83$$ of [lesson 18.7](/math/complex-analysis/residues/), Problem 13.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Smallest leaf 1, neighbour 3. Smallest leaf 2, neighbour 3. Now 3 is a leaf, neighbour 4. Left are 4 and 5. The list: 3, 3, 4.

(b) A point is written down each time a neighbour is taken away. In the end it goes itself, or it is one of the last two, and then one line is still there. So it stands there *degree minus 1* times. In 4, 1, 1 the point 1 has degree 3, 4 has degree 2, and 2, 3, 5 are leaves. The smallest leaf is 2, and it hangs on 4. Now 4 is a leaf. The smallest leaf is 3, it hangs on 1. The next is 4, it hangs on 1. Left are 1 and 5. So 2–4, 3–1, 4–1, 1–5.

(c) For each of the n − 2 places in the list there are n possibilities: $$n^{n-2}$$. For four points 16. For eight $$8^6 = 262{,}144$$.

(d) Each of the n points can be the founder: $$n \cdot n^{n-2} = n^{n-1}$$. The list of lesson 18.7 carries this number divided by n!, the number of ways to hand out n names. (That is not the number of trees without names. It would be whole, and 3/2 is not.) Divided by n! one gets $$1, \tfrac22, \tfrac96, \tfrac{64}{24}$$, and that is $$1, 1, \tfrac32, \tfrac83$$.

**Check.** (c) For 3 points: three trees, one for each middle ✓. For 4: a row can be named in 4!/2 = 12 ways, a star in 4, together 16 ✓.

**Answer:** (a) 3, 3, 4. (b) Degree minus 1; 2–4, 1–3, 1–4, 1–5. (c) 16 and 262,144. (d) $$n^{n-1}/n!$$, the same numbers.

</details>

**13.** *A row of winners.* At Inigo's badminton evening everybody plays against everybody once, and there is no draw. At the end all are to stand in a row for a photograph so that *each has beaten the next one*.

- (a) Five people: A beat B and C. B beat C and D. C beat D and E. D beat E and A. E beat A and B. Put them in one after the other in the order C, A, E, B, D: each goes in at a place where it fits.
- (b) Show that a new person always fits in somewhere, for any number of people and any results.
- (c) Is the person at the front the best?
- (d) Eight people are put into the row one after the other, as in (b). Look for the place of each new person cleverly and not from the front. At how many of the 28 results does one then look, at most?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) C. A has beaten C: A C. E has beaten A: E A C. B has beaten C and has lost to A: E A B C. D has beaten E: D E A B C.

(b) Let v be new. If v has beaten the first one, v goes to the front. If v has lost to everybody, v goes to the end. Otherwise go along the row from the front, as long as v has lost. At some place it changes: v has lost to one and beaten the next. There v goes in between. This is the same thought as in the [intermediate value theorem](/math/limits-and-continuity/continuity-and-the-intermediate-value-theorem/): whoever begins on one side and ends on the other must cross somewhere.

(c) No. In (a) everybody has won twice. By turning the row, C D E A B or any other, each of the five can stand at the front. A row of winners exists always. *That* is why it says nothing.

(d) Look for the change by halving: ask in the middle of the row. If v has lost there, go on behind it, otherwise in front. One of the two halves must hold a change. For a row of k people there are k + 1 places, and that takes 1, 2, 2, 3, 3, 3, 3 looks for k = 1 to 7. Together 17 of 28.

**Check.** (a) D beat E, E beat A, A beat B, B beat C ✓. (c) C beat D, D beat E, E beat A, A beat B ✓.

**Answer:** (a) D E A B C. (b) Somewhere it changes from "lost" to "beaten". (c) No. (d) 17.

</details>

## In a paper

Keyulu Xu, Weihua Hu, Jure Leskovec and Stefanie Jegelka, *How Powerful are Graph Neural Networks?*, International Conference on Learning Representations, 2019.

**The task.** A program is to look at a molecule and say whether it is harmful. Or it looks at a discussion on the internet, who has answered whom, and says from which forum it comes. Both are graphs. For this there are *graph neural networks*. Each point carries a row of numbers. In each round it collects the rows of its neighbours, mixes them with its own, and gets a new row. After k rounds a point knows something about its surroundings up to k steps away. At the end the rows of all points are put together, and from this comes the answer.

Everybody was building such networks. But, write the authors, "There is little theoretical understanding of the properties and limitations of GNNs". So they ask: *which graphs can such a network not tell apart, no matter how long it is trained?*

**The idea.** They compare the network with a test from 1968 in which nothing is learned at all, that of Weisfeiler and Lehman. It is our Step 7, repeated. At first all points have the same colour. In each round every point gets a new colour. It depends on two things: its old colour, and the *bag* of the colours of its neighbours. In a bag the order does not matter, but it matters how often something is in it. (In the paper it is called a **multiset**.) Whatever is different gets a different colour. After each round one compares the two graphs. If one of them has other colours than the other, or not equally often, they are different graphs. If that never happens, the test does not know.

Then there are two results. *First,* no network of this kind can tell apart what the test does not tell apart. For if two points have the same colour, they have seen the same in every round, and so the network has calculated the same numbers for them. *Second,* a network is as good as the test if it never confuses two different bags.

So everything depends on one small step: how does the network make one number out of a bag of numbers? Three ways are usual: the sum, the mean, the largest one.

**Count along.** Let there be two kinds of neighbours, g and r, with the numbers 1 and 3. Three points have these bags around them:

| bag | sum | mean | largest |
| --- | --- | --- | --- |
| g r | 4 | 2 | 3 |
| g r r | 7 | 7/3 | 3 |
| g g r r | 8 | 2 | 3 |

The largest one sees only *what* is there. The mean sees in what proportions. Only the sum has three different values. And this has nothing to do with the choice of 1 and 3: the first and the last bag have the same mean for *all* numbers.

**Work it.**

- (a) Carry out the test for the two trees of Step 7. After which round are they told apart?
- (b) Now a ring of six points against two rings of three. What does the test say?
- (c) The sum confuses bags too if the numbers are badly chosen: with 1 and 3 the bag g g g has the same sum as r. The authors choose better numbers. If a bag has fewer than N things in it, the kinds get $$\tfrac1N, \tfrac1{N^2}, \tfrac1{N^3}$$ and so on. Take N = 10. Which sum has the bag a a b c c c? Which bag has the sum 0.305? Why can no two bags have the same sum, and what goes wrong with ten things?
- (d) For the *mean* the authors take $$\tfrac1{N^2}, \tfrac1{N^4}, \tfrac1{N^6}$$, and say no word about the square. Is it needed? Take N = 5 without the square, that is a = 1/5, b = 1/25, c = 1/125, and calculate the means of a c c and a b b c. Then with the square.
- (e) Many networks calculate max(0, w · x) for each neighbour and add up. Compare the bags 1 1 1 1 1 and 2 3, for any w. What does it help to calculate max(0, x − 1) instead?
- (f) In two of the nine collections the graphs are discussions, and all points begin with the *same* number. In one there are two classes to guess, in the other five, each equally frequent. In the big table all networks that work with means get the same two results: 50.0 ± 0.0 and 20.0 ± 0.0. Explain these numbers.

{% include figure.html name="gr-six" caption="Part (b): six points and six lines on both sides. Every point has two neighbours." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) In the first round each point sees only how many neighbours it has. The colours are the degrees: 3, 2, 2, 1, 1, 1 on both sides. In the second round the point with degree 3 sees 1, 1, 2 on the left and 1, 2, 2 on the right. That gives a new colour on one side which does not occur on the other. Told apart after round 2.

(b) At first all have the same colour. Each point sees two neighbours of this colour. So all have the same colour again. And so on for ever. *The test never tells them apart*, although a child sees that one of them is in two pieces. Neither can any network of this kind.

(c) 0.1 + 0.1 + 0.01 + 0.003 = 0.213. The bag with 0.305 is a a a c c c c c. The digits *are* the counts. As long as no count reaches 10, nothing is carried over, and one reads the bag off from the number. With ten things c c c c c c c c c c gives 0.010, just like b.

(d) a c c: the sum is 27/125, the mean 9/125. a b b c: the sum is 25/125 + 10/125 + 1/125 = 36/125, the mean 9/125. *The same.* But the proportions are not the same: in one bag a is a third, in the other a quarter. So without the square it goes wrong. With it: $$a = \tfrac{625}{15625}$$, $$b = \tfrac{25}{15625}$$, $$c = \tfrac{1}{15625}$$. The means are 209/15,625 and 169/15,625, different.

*Why the square is always enough.* Two different proportions are fractions with denominators below N. So they differ by at least $$\tfrac{1}{(N-1)^2}$$. Look at the first kind in which the two bags differ. All later kinds together can make up for at most

$$\frac{1}{N^2} + \frac{1}{N^4} + \dots = \frac{1}{N^2 - 1}$$

of what stands there, and that is less. So the difference cannot be cancelled.

(e) If w is positive, max(0, w · x) = w · x, and both sums are 5w. If it is negative or 0, both are 0. The two bags are always confused. With max(0, x − 1) one gets 0 + 0 + 0 + 0 + 0 = 0 and 1 + 2 = 3. A shift and a bend are enough to tell them apart.

(f) The mean of equal numbers is that number. So after each round all points still have the same number, in every graph. In these two collections the authors also put the points together at the end with a mean. So *every* graph gives the same number, and the network must give the same answer to all. With two equally frequent classes half of it is right, with five a fifth. And because it is so in each part of the data, the scatter is 0.0.

**Check.** (d) 209 · 3 = 627 = 625 + 2 and 169 · 4 = 676 = 625 + 50 + 1 ✓. For N = 5 the estimate says 1/16 against 1/24 ✓.

**Answer:** (a) After round 2. (b) It never tells them apart. (c) 0.213; a a a c c c c c; the digits are the counts. (d) Without the square both means are 9/125. (e) 5w or 0 for both; with a shift 0 and 3. (f) All graphs look the same to these networks, so they can only guess.

</details>

**What came out.** The authors build a network that adds up, and choose the calculation so that it never confuses two bags. It is as good as the test of 1968, and no network of this kind is better. In their experiments it is able "to almost perfectly fit all the training sets". The networks with means or largest values often are not. On new data it is as good as the others or better, but by much less. The question in the title has an exact answer, then. *Exactly as powerful as counting colours, and no more.*

**Read closely.** Three things.

*First, a wrong word.* On page 7 it is about the bags g r and g r r. "In contrast, the sum aggregator still works because", it says, and then comes the reason: $$\tfrac12(h_g + h_r)$$ and $$\tfrac13(h_g + h_r + h_r)$$ "are in general not equivalent". But these are *means*. The caption of the figure for it says "Max fails". So the mean does not fail here, and this formula shows why. The sum works too, for another reason. The formula is right, the word in front of it is wrong. Whoever reads only the words learns nothing false, and does not notice anything. Whoever reads the formula aloud stumbles.

*Second, the most powerful among whom?* The network is "provably the most expressive among the class of GNNs". That is a statement about a class, and the class has a ceiling. The authors say that the test works well "in general, with a few exceptions". Here is one.

{% include figure.html name="gr-molecules" caption="Ten carbon atoms and eleven bonds each. No network of this kind can tell them apart." %}

On the left two rings of six share a side. On the right two rings of five are joined by a bond. Both substances exist, and both are in every catalogue of chemicals. The test sees the same colours in every round (our program confirms it). So whatever such a network has learned about one of them, it says about the other.

*Third, how were the numbers in the table obtained?* The network is trained for many rounds, and somebody must say when to stop. The authors took the round "with the best cross-validation accuracy averaged over the 10 folds". So the moment to stop was chosen with the same graphs for which the accuracy is then reported. This makes the number a little too good. They say so openly, and give the reason: one collection has only 188 graphs, and a tenth of it, for testing, is 18 or 19. There a single graph is worth more than five percentage points. *So look at the table with this in mind:* for this collection it says 89.4 for one network and 90.0 for another, and that is one molecule of the 188.

**Four things for a reader.**

- If a sentence gives a formula as its reason, put in two small numbers and see *what* the formula calculates.
- "An example of such f is", it says, and then comes a formula without a reason. Change something in it. What breaks shows you what it is for.
- Read "the most powerful" with the question "among which?". Then look for something that nobody in this class can do.
- If a theory says that something *cannot* be learned, there must be a place in the table where the result is as good as guessing. It is nice when it is there.

## In code

Optional. Nothing later depends on it.

The first part finds Ilse's route: walk until you are stuck, and hang a ring in. The second part is the test of Weisfeiler and Lehman. A colour here is simply a text that contains the old colour and the sorted colours of the neighbours.

```python
from collections import Counter


def neighbours(streets):
    """For each point, the points at the other ends of its lines."""
    near = {}
    for a, b in streets:
        near.setdefault(a, []).append(b)
        near.setdefault(b, []).append(a)
    return near


def route(streets, start):
    """One walk over every line. Whoever is stuck hangs a ring in."""
    near = {a: list(b) for a, b in neighbours(streets).items()}
    trail, done = [start], []
    while trail:
        here = trail[-1]
        if near[here]:
            there = near[here].pop(0)
            near[there].remove(here)
            trail.append(there)
        else:
            done.append(trail.pop())
    return done[::-1]


def colours(streets, rounds):
    """Weisfeiler and Lehman: a new colour from the colours around."""
    near = neighbours(streets)
    colour = {a: "o" for a in near}
    for _ in range(rounds):
        colour = {a: "(" + colour[a] + "".join(sorted(
            colour[b] for b in near[a])) + ")" for a in near}
    return sorted(colour.values())


def first_difference(one, two):
    """The first round after which the two bags of colours differ."""
    for rounds in range(1, 13):
        if colours(one, rounds) != colours(two, rounds):
            return rounds
    return None


if __name__ == "__main__":
    village = {"AB": 400, "BC": 350, "AD": 300, "BE": 250, "CF": 350,
               "DE": 350, "EF": 400, "DG": 250, "EH": 300, "FH": 200,
               "GH": 350}
    ends = Counter("".join(village))
    print("odd crossings:", *[c for c in ends if ends[c] % 2])
    twice = ["DE", "BE", "FH"]
    walk = route([*village, *twice], "E")
    print("route:", " ".join(walk))
    print("metres:", sum(village.values()) + sum(village[s] for s in twice))
    pairs = {
        "two trees": (["ab", "ac", "ad", "de", "ef"],
                      ["ab", "ac", "cd", "ae", "ef"]),
        "six and three-three": (["ab", "bc", "cd", "de", "ef", "fa"],
                                ["ab", "bc", "ca", "de", "ef", "fd"]),
        "two molecules": (["ab", "bc", "cd", "de", "ef", "fa", "eg",
                           "gh", "hi", "ij", "jf"],
                          ["ab", "bc", "cd", "de", "ea", "fg", "gh",
                           "hi", "ij", "jf", "af"]),
    }
    for name, (one, two) in pairs.items():
        print(f"{name}: told apart after round", first_difference(one, two))
```

It prints:

```text
odd crossings: B D F H
route: E B A D E F C B E H F H G D E
metres: 4300
two trees: told apart after round 2
six and three-three: told apart after round None
two molecules: told apart after round None
```

The last line is about the two molecules. "None" means: not in twelve rounds. And never, either. From the second round on there are three colours in each molecule, and no later round makes a fourth one. When nothing splits any more, nothing new can come.

**Your turn.** How often does the test fail? Go through all graphs with 4, 5 and 6 points. Count each one only once, no matter how its points are named. Then count how many different bags of colours there are.

<details class="check" markdown="1">
<summary>Solution</summary>

Two graphs are the same if one can be turned into the other by renaming. All renamings can be put together from exchanges of two neighbouring numbers, as with the children in the last lesson. So we begin with one graph, exchange, exchange again, and collect everything that comes out.

```python
# Goes below the program above.
from itertools import combinations


def swapped(streets, x, y):
    """The same graph after two points have exchanged their names."""
    new = {x: y, y: x}
    return frozenset(frozenset(new.get(p, p) for p in s) for s in streets)


for n in (4, 5, 6):
    pairs_of = [frozenset(p) for p in combinations(range(n), 2)]
    seen, kinds = set(), []
    for bits in range(2 ** len(pairs_of)):
        graph = frozenset(p for k, p in enumerate(pairs_of) if bits >> k & 1)
        if graph in seen:
            continue
        kinds.append(graph)
        seen.add(graph)
        waiting = [graph]
        while waiting:
            g = waiting.pop()
            for x in range(n - 1):
                other = swapped(g, x, x + 1)
                if other not in seen:
                    seen.add(other)
                    waiting.append(other)
    bags = Counter(tuple(colours([tuple(p) for p in g], n)) for g in kinds)
    print(f"{n} points: {len(kinds)} graphs, {len(bags)} told apart")
```

It prints, below the lines from above:

```text
4 points: 11 graphs, 11 told apart
5 points: 34 graphs, 34 told apart
6 points: 156 graphs, 152 told apart
```

With up to five points the test makes no mistake. With six there are 156 graphs, and it confuses four pairs. One of them is the ring of six and the two rings of three. So the failure is rare, and it is not far away either: it begins with six points.

</details>
