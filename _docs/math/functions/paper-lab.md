---
title: "Paper Lab 3: A Line Through 24 Galaxies. Hubble 1929"
description: "In 1929 Edwin Hubble printed the distances and velocities of 24 galaxies and claimed that the two are proportional. You read his table, choose the family, fit its one number by hand in three ways, judge the fit by its residuals, use it backwards as he did, and see which half of his result survived."
kind: practice
level: Beginner
time: 3 h
math: true
prereqs:
  - /math/functions/mixed-practice/
next:
  - /math/exponentials-and-logarithms/
---

The first paper lab rebuilt numbers and the second rebuilt an argument. This one rebuilds a fit. The paper holds a table of measurements with a great deal of scatter, and a claim that a simple function lies under the scatter. Every tool is from this stage: what a function is, the choice of a family, a parameter fitted from the data, residuals, the function used backwards, and the question of how far it holds.

## The paper

- Edwin Hubble, "A Relation between Distance and Radial Velocity among Extra-Galactic Nebulae", Proceedings of the National Academy of Sciences, volume 15, number 3, 15 March 1929, pages 168 to 173.

The paper has six pages, two tables and one figure. This lab works with its Table 1 and reads most of its text. A sentence in quotation marks is Hubble's own. Everything else is this page's wording.

Three terms of 1929 need a translation.

- An **extra-galactic nebula** is what is now called a galaxy: a system of thousands of millions of stars, far outside our own.
- The **radial velocity** is the speed along the line of sight, read from a shift in the colours of the light. A plus sign means that the object moves away from us, and a minus sign that it approaches.
- A **parsec** is a unit of distance, about 3.26 light-years. Hubble gives distances in units of $$10^6$$ parsecs, which is a million parsecs.

## The question

By 1929 astronomers had measured the radial velocities of several dozen nebulae. Most of them move away from us, some at hundreds of kilometres a second. Their distances were far harder to find. Hubble himself had shown only a few years before that these objects lie outside our own system of stars at all.

Was there a rule in the velocities? People had suspected that the farther nebulae move faster, and had not been able to show it. Hubble opens with that. The "paradox" in his first line is a leftover: whoever worked out the sun's own motion from the velocities of the nebulae found several hundred kilometres a second of moving away that the sun did not explain, and not always the same amount.

> Explanations of this paradox have been sought in a correlation between apparent radial velocities and distances, but so far the results have not been convincing. The present paper is a re-examination of the question, based on only those nebular distances which are believed to be fairly reliable.

In the words of this stage: is the velocity a function of the distance, and of which family?

## Part 1: Read the table

This is Hubble's Table 1 without its columns of brightness. r is the distance in millions of parsecs and v the velocity in kilometres a second. The first two objects are the Small and the Large Magellanic Cloud, and the numbers are those of a catalogue of nebulae, the N.G.C. Number 224 is the great nebula in Andromeda.

| Object | r | v | Object | r | v |
| --- | --- | --- | --- | --- | --- |
| S. Mag. | 0.032 | +170 | 3627 | 0.9 | +650 |
| L. Mag. | 0.034 | +290 | 4826 | 0.9 | +150 |
| 6822 | 0.214 | −130 | 5236 | 0.9 | +500 |
| 598 | 0.263 | −70 | 1068 | 1.0 | +920 |
| 221 | 0.275 | −185 | 5055 | 1.1 | +450 |
| 224 | 0.275 | −220 | 7331 | 1.1 | +500 |
| 5457 | 0.45 | +200 | 4258 | 1.4 | +500 |
| 4736 | 0.5 | +290 | 4151 | 1.7 | +960 |
| 5194 | 0.5 | +270 | 4382 | 2.0 | +500 |
| 4449 | 0.63 | +200 | 4472 | 2.0 | +850 |
| 4214 | 0.8 | +300 | 4486 | 2.0 | +800 |
| 3031 | 0.9 | −30 | 4649 | 2.0 | +1090 |

Hubble says how he came by it:

> Radial velocities of 46 extra-galactic nebulae are now available, but individual distances are estimated for only 24.

And of the last four rows: "The last four objects appear to be in the Virgo Cluster." They are given the distance of the cluster.

**1.** (a) How many of the 24 nebulae approach us, and which approaches fastest? (b) Give the smallest and the largest distance in light-years. How many times as far as the nearest is the farthest? (c) Which of the two measurements was the harder one to get, the velocity or the distance? (d) The last four rows all have $$r = 2.0$$. What does that mean for the four distances as measurements?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Five have a minus sign: 6822, 598, 221, 224 and 3031. The fastest is 224, the Andromeda nebula, at 220 kilometres a second.

(b) The nearest is the Small Magellanic Cloud: 0.032 million parsecs are 32,000 parsecs, and $$32{,}000 \times 3.26 \approx 104{,}000$$ light-years. The farthest are the four in Virgo: $$2{,}000{,}000 \times 3.26 \approx 6.5$$ million light-years. The ratio is $$\frac{2.0}{0.032} = 62.5$$.

(c) The distance. Velocities existed for 46 nebulae and distances for 24 of them, about half.

(d) They are one measurement, the distance of the cluster, written down four times. If that one estimate is wrong, all four rows are wrong together and in the same direction. They look like four pieces of evidence about distance and are one.

**Answer:** (a) Five, and 224 fastest at 220 km/s. (b) About 104,000 and 6.5 million light-years, a factor of 62.5. (c) The distance. (d) One estimate used four times.

</details>

{% include figure.html name="lab-hubble-points" caption="Hubble's Table 1 as 24 points. The velocities are as measured, without any correction." %}

**2.** (a) Is v a function of r in this table, in the sense of [lesson 3.1](/math/functions/what-a-function-is/)? Give the rows that decide it. (b) How far apart are the velocities at $$r = 0.9$$? (c) The title of the paper promises "a relation between distance and radial velocity". If the relation is not a function of the table, what can it be?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) No. A function gives exactly one output for each input. At $$r = 0.9$$ the table has four velocities: −30, +650, +150 and +500. At $$r = 2.0$$ it has four more, and at 0.275, 0.5 and 1.1 two each.

(b) From −30 to +650, which is 680 kilometres a second. That is more than the average velocity of the whole table.

(c) A function that gives the typical velocity at each distance, with every nebula scattered some way above or below it:

$$v = f(r) + \text{a residual}$$

The claim of a relation is then two claims. There is a simple f, and the residuals show no pattern of their own. This is the situation of Step 7 of [lesson 3.9](/math/functions/choosing-a-function/), with much larger residuals than Boyle had.

**Answer:** (a) No: four different velocities at 0.9, and four at 2.0. (b) 680 km/s. (c) A function for the typical velocity, plus a residual for each nebula.

</details>

## Part 2: Choose the family

Hubble states his choice in one clause:

> the velocities are assumed to vary directly with the distances

He calls the constant K, and says that it "represents the velocity at unit distance".

**3.** (a) Write the clause as a formula. Which family is it, and how many parameters has it? (b) What is K in the language of functions, and what is its unit? (c) What does the family say about a nebula that is twice as far as another? (d) Ask the first question of Step 2 of lesson 3.9: what should the output be at the input 0? Does the family agree?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) "Vary directly with" is the old phrase for "be proportional to": $$v = K\,r$$. A line through the origin, with the single parameter K.

(b) K is the slope of the line, and also the value of the function at $$r = 1$$, the "velocity at unit distance". Its unit is the unit of v divided by the unit of r: kilometres a second for each million parsecs.

(c) Twice the distance, twice the velocity. That is the fingerprint of a proportional rule, and of no other line.

(d) The distance 0 is here, where the observer is. An object at no distance from us does not move away from us, so the velocity should be 0. The family agrees: $$K \times 0 = 0$$. A line with an intercept would say that even our own neighbourhood recedes from us, at the speed of the intercept.

**Answer:** (a) $$v = K\,r$$, proportional, one parameter. (b) The slope, in km/s for each million parsecs. (c) It moves away twice as fast. (d) Zero, and the family gives zero.

</details>

A choice made by sense has to be tested on the data. The table is too scattered to test row by row, so average first.

**4.** Split the table into three groups by distance. *Near:* the 7 nebulae with r below 0.5. *Middle:* the 9 with r from 0.5 to 1.0. *Far:* the 8 with r above 1.0. (a) Find the average distance and the average velocity of each group. (b) Divide: what is $$\frac{\text{average } v}{\text{average } r}$$ for each group? (c) Which groups agree with a proportional rule, and which does not? (d) Hubble's analysis finds that the sun itself moves at about 280 kilometres a second through the nebulae. That motion is in every measured velocity: a nebula that lies ahead of us seems to approach by up to that much, and one behind us seems to recede. With K around 500, how large is $$K\,r$$ for the near group and for the far group? What does that say about (c)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *Near:* the distances add up to 1.543 and the velocities to $$170 + 290 - 130 - 70 - 185 - 220 + 200 = 55$$. The averages are $$\frac{1.543}{7} \approx 0.22$$ and $$\frac{55}{7} \approx 8$$.

*Middle:* the distances add up to 7.03 and the velocities to 3,250. The averages are $$\frac{7.03}{9} \approx 0.78$$ and $$\frac{3{,}250}{9} \approx 361$$.

*Far:* the distances add up to 13.3 and the velocities to 5,650. The averages are $$\frac{13.3}{8} \approx 1.66$$ and $$\frac{5{,}650}{8} \approx 706$$.

(b) Near: $$\frac{55}{1.543} \approx 36$$. Middle: $$\frac{3{,}250}{7.03} \approx 462$$. Far: $$\frac{5{,}650}{13.3} \approx 425$$.

(c) For a proportional rule the three quotients would be equal. The middle and the far group agree to within a tenth. The near group is far off.

(d) For the near group $$K\,r \approx 500 \times 0.22 = 110$$ kilometres a second. The sun's 280 is more than twice that, so in the near group our own motion drowns the effect that is looked for. For the far group $$K\,r \approx 500 \times 1.66 = 830$$, three times the sun's motion. A disturbance of a fixed size spoils the small values most. The near group is not evidence against the rule. It is the part of the table in which the rule cannot be seen.

**Check.** The three sums together must give the totals of the columns, which problem 6 needs: $$1.543 + 7.03 + 13.3 = 21.873$$ and $$55 + 3{,}250 + 5{,}650 = 8{,}955$$.

**Answer:** (a) About (0.22, 8), (0.78, 361) and (1.66, 706). (b) 36, 462 and 425. (c) The middle and the far group agree, and the near one does not. (d) About 110 against 830 km/s: near by, the sun's own 280 km/s is larger than the effect.

</details>

## Part 3: Fit K

The family has one parameter. In lesson 3.9 one parameter was fitted with one point, and the paper of that lesson showed how that passes the error of the point on to everything. Here the errors are far larger.

**5.** (a) Fit K with a single nebula, three times: with 4826, with 1068 and with 3031. (b) Do the same with each of the two Magellanic Clouds. Why are these two values so large? (c) A student divides v by r for every row and averages the 24 quotients. The result is 812. Without the two Clouds the same method gives 257. What is wrong with the method?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$K = \frac{v}{r}$$. With 4826: $$\frac{150}{0.9} \approx 167$$. With 1068: $$\frac{920}{1.0} = 920$$. With 3031: $$\frac{-30}{0.9} \approx -33$$. Three nebulae, three answers, one of them negative.

(b) $$\frac{170}{0.032} \approx 5{,}312$$ and $$\frac{290}{0.034} \approx 8{,}529$$. The velocities are ordinary. The distances are tiny, and dividing by a number near 0 makes any quotient huge. It is the graph of $$\frac{1}{x}$$ near its vertical asymptote, from [lesson 3.7](/math/functions/rational-functions/). The few hundred kilometres a second of these two are not caused by their distance at all.

(c) The average of quotients gives every nebula the same vote, and the vote of a nebula with a tiny r is enormous. The two Clouds contribute $$5{,}312 + 8{,}529 = 13{,}841$$ of the total of $$24 \times 812 \approx 19{,}490$$, which is 71%. The method lets the two rows that carry the least information about K decide it. A result that falls from 812 to 257 when two rows are left out is not a measurement of anything.

**Answer:** (a) 167, 920 and −33. (b) About 5,312 and 8,529, because of the division by a very small distance. (c) The quotients of the nearest nebulae swamp the average.

</details>

**6.** A sturdier way: divide the sum of all the velocities by the sum of all the distances. (a) Find this K. (b) Through which point of the figure does the line $$v = K\,r$$ then pass, apart from the origin? (c) Show that this K is the one for which the residuals $$v - K\,r$$ of the 24 nebulae add up to zero. Write $$\sum v$$ for the sum of all the velocities and $$\sum r$$ for the sum of all the distances.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The sums are in the check of problem 4: $$K = \frac{8{,}955}{21.873} \approx 409$$.

(b) Divide the top and the bottom by 24: K is also the average velocity divided by the average distance. The line passes through the point of the averages, $$\left(\frac{21.873}{24},\ \frac{8{,}955}{24}\right) \approx (0.91,\ 373)$$.

(c) The sum of the residuals is $$\sum (v - K\,r) = \sum v - K \sum r$$, because K is the same in every term and can be taken out, as in [lesson 2.1](/math/reading-and-reasoning/reading-a-formula-aloud/). This is zero exactly when $$K = \dfrac{\sum v}{\sum r}$$.

**Check.** $$409 \times 21.873 \approx 8{,}946$$, which is 8,955 up to the rounding of K.

**Answer:** (a) $$K \approx 409$$. (b) Through the point of the averages, about (0.91, 373). (c) $$\sum v - K \sum r = 0$$ gives exactly this K.

</details>

Residuals that add up to zero can still be large: +400 and −400 cancel. The method that Hubble's "solutions" use, and that most fitting has used since, punishes each miss by its square, so that misses cannot cancel and large ones count most. It is called **least squares**, and for a family with one parameter it needs nothing beyond the parabola of [lesson 1.8](/math/algebra-refresher/quadratics/).

**7.** Work with the three group points of problem 4, rounded: $$(0.22,\ 8)$$, $$(0.78,\ 361)$$ and $$(1.66,\ 706)$$. For a slope K that you try, the miss at a point is $$v - K\,r$$, and $$S(K)$$ is the sum of the squares of the three misses. (a) Find $$S(300)$$, $$S(400)$$ and $$S(500)$$. (b) Multiply out and collect: show that $$S(K) = 3.4124\,K^2 - 2{,}910.6\,K + 628{,}821$$. Which family is S, as a function of K? (c) Find the K at which S is smallest. (d) Do (b) and (c) with letters, to get a formula for the best K from any set of points. (e) For all 24 nebulae $$\sum r^2 = 29.518$$ and $$\sum r\,v = 12{,}513.7$$. Find the least-squares K of the whole table.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For $$K = 300$$ the line gives 66, 234 and 498, and the misses are −58, 127 and 208. $$S(300) = 3{,}364 + 16{,}129 + 43{,}264 = 62{,}757$$.

For $$K = 400$$ the line gives 88, 312 and 664, and the misses are −80, 49 and 42. $$S(400) = 6{,}400 + 2{,}401 + 1{,}764 = 10{,}565$$.

For $$K = 500$$ the line gives 110, 390 and 830, and the misses are −102, −29 and −124. $$S(500) = 10{,}404 + 841 + 15{,}376 = 26{,}621$$.

(b) Each square is $$(v - K\,r)^2 = r^2 K^2 - 2\,r\,v\,K + v^2$$. Add the three:

- the squares of the distances: $$0.0484 + 0.6084 + 2.7556 = 3.4124$$
- the products: $$1.76 + 281.58 + 1{,}171.96 = 1{,}455.3$$, and twice that is 2,910.6
- the squares of the velocities: $$64 + 130{,}321 + 498{,}436 = 628{,}821$$

So $$S(K) = 3.4124\,K^2 - 2{,}910.6\,K + 628{,}821$$. As a function of K it is a quadratic, and its graph is a parabola that opens upwards.

(c) The lowest point of a parabola $$aK^2 + bK + c$$ is at $$K = -\frac{b}{2a}$$: $$K = \frac{2{,}910.6}{2 \times 3.4124} \approx 426.5$$.

(d) With letters, $$S(K) = \left(\sum r^2\right) K^2 - 2 \left(\sum r\,v\right) K + \sum v^2$$, and the lowest point is at

$$K = \frac{\sum r\,v}{\sum r^2}$$

(e) $$K = \frac{12{,}513.7}{29.518} \approx 424$$.

**Check.** (b) against (a): $$3.4124 \times 160{,}000 - 2{,}910.6 \times 400 + 628{,}821 = 545{,}984 - 1{,}164{,}240 + 628{,}821 = 10{,}565$$. (c) against (a): the lowest point lies between 400 and 500 and nearer to 400, where S was smaller. The three group points and the full table give nearly the same K, 426.5 and 424.

**Answer:** (a) 62,757, then 10,565, then 26,621. (b) A quadratic in K. (c) $$K \approx 426.5$$. (d) $$K = \frac{\sum rv}{\sum r^2}$$. (e) $$K \approx 424$$.

</details>

{% include figure.html name="lab-hubble-parabola" caption="Problem 7 as a graph. Every slope that you try has a total squared miss, and the best slope is the bottom of a parabola." %}

Fitting a parameter is finding the lowest point of a function of that parameter. Here the function is a parabola and algebra finds the bottom. In later stages the function has many parameters and no formula for its bottom, and calculus finds it. The idea does not change.

## Part 4: Compare with the paper

Hubble does not fit $$v = K\,r$$ to the raw velocities. His equation, one for each nebula, is this, in today's typography:

$$r\,K + X \cos\alpha \cos\delta + Y \sin\alpha \cos\delta + Z \sin\delta = v$$

The first term is the rule that you have fitted. The other three together are the part of the measured velocity that comes from the sun's own motion. The angles $$\alpha$$ and $$\delta$$ give the direction in which the nebula lies in the sky, and X, Y and Z are the sun's velocity, split into three directions. Sines and cosines are the subject of Stage 6. For this lab it is enough to see what the three terms depend on: the direction of the nebula, and not its distance.

He solves for the four unknowns K, X, Y and Z by least squares, twice. Once with the 24 nebulae one by one, and once with the nebulae combined "into 9 groups according to proximity in direction and in distance". His values of K:

| | 24 objects | 9 groups |
| --- | --- | --- |
| K, in km/s for each million parsecs | +465 ± 50 | +513 ± 60 |

His comment: "For such scanty material, so poorly distributed, the results are fairly definite." For the rest of the paper he uses a round number between the two, $$K = +500$$.

{% include figure.html name="lab-hubble-fit" caption="The raw table with the three group points of problem 4, the least-squares line of problem 7 and the line with Hubble's round value." %}

**8.** (a) Is your $$K = 424$$ inside the range $$465 \pm 50$$? Inside $$513 \pm 60$$? (b) How many parameters has Hubble's fit, and how many equations? In the words of lesson 3.9, how many points are left as tests? (c) Suppose that for a nebula at $$r = 0.275$$ the three terms of the sun's motion add up to −300. What velocity does the equation give with $$K = 500$$? Which rows of the table does that explain? (d) Read the equation as a function of r for nebulae that all lie in one direction. Which family is it, and what is its intercept?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$465 \pm 50$$ runs from 415 to 515, and 424 is inside. $$513 \pm 60$$ runs from 453 to 573, and 424 is outside, by 29.

(b) Four parameters, K, X, Y and Z, and 24 equations, one for each nebula. Four points would be used up by the fit, so 20 are left as tests. In the second solution there are 9 equations and 5 are left.

(c) $$500 \times 0.275 - 300 = 137.5 - 300 = -162.5$$ kilometres a second. The nebula takes part in the general motion away from us, and it is still measured as approaching, because we are moving towards it faster than it recedes. The rows 221 and 224 are at this distance, with −185 and −220.

(d) For one direction the three terms are one fixed number s. Then $$v = K\,r + s$$: a line with the slope K and the intercept s. Every direction has its own intercept, somewhere between minus and plus the sun's speed, and the same slope. The raw table mixes many such lines. That is a part of its scatter, and the part that Hubble's four-parameter fit removes.

**Answer:** (a) Inside the first range, outside the second. (b) 4 parameters and 24 equations, so 20 tests. (c) −162.5 km/s, which explains the minus signs of the near nebulae such as 221 and 224. (d) A line with the slope K and an intercept that depends on the direction.

</details>

Hubble explains why his two values differ:

> Differences between the two solutions are due largely to the four Virgo nebulae, which, being the most distant objects and all sharing the peculiar motion of the cluster, unduly influence the value of K and hence of Vo.

A "peculiar motion" is a motion of a nebula's own, on top of the rule. Vo is his letter for the speed of the sun.

**9.** (a) Find $$\sum r^2$$ and $$\sum r\,v$$ for the four Virgo nebulae alone. (b) Use the sums of problem 7(e) to find the least-squares K of the other 20 nebulae. (c) Which share of the whole $$\sum r^2$$ comes from these four rows of 24? Why do the farthest points weigh so much in the fit? (d) In which of Hubble's two solutions do the Virgo nebulae weigh less? Is the direction of the change in his K the same as in yours?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) All four have $$r = 2.0$$. $$\sum r^2 = 4 \times 4 = 16$$. $$\sum r\,v = 2 \times (500 + 850 + 800 + 1{,}090) = 2 \times 3{,}240 = 6{,}480$$.

(b) Take them out of the totals: $$\sum r^2 = 29.518 - 16 = 13.518$$ and $$\sum r\,v = 12{,}513.7 - 6{,}480 = 6{,}033.7$$. Then $$K = \frac{6{,}033.7}{13.518} \approx 446$$.

(c) $$\frac{16}{29.518} \approx 54\%$$. A sixth of the rows carries more than half of the weight. In $$K = \frac{\sum rv}{\sum r^2}$$ every row counts with the square of its distance. The reason is in the picture: a line through the origin is like a rod hinged at the origin, and a point far from the hinge turns it more than a point near by. Far points also say the most about a slope, as problem 4 showed. But here they are four copies of one distance estimate, and by Hubble's account they share one motion of their own.

(d) In the solution by 9 groups, where the four count as one group. There his K is higher, 513 against 465. Yours is higher without them too, 446 against 424. The direction agrees: by themselves the Virgo four give $$\frac{3{,}240}{8} = 405$$, below the rest, and pull K down in proportion to their weight.

**Check.** (b) the other way round: $$\frac{13.518 \times 446 + 16 \times 405}{29.518} \approx 424$$. The K of the whole table is the average of the two parts, weighted by their $$\sum r^2$$.

**Answer:** (a) 16 and 6,480. (b) $$K \approx 446$$. (c) 54%, because each row counts with $$r^2$$. (d) In the 9 groups. Yes: less weight on Virgo raises K in both.

</details>

## Part 5: The residuals

> The residuals for the two solutions given above average 150 and 110 km./sec. and should represent the average peculiar motions of the individual nebulae and of the groups, respectively.

**10.** Use your $$K = 424$$. (a) Find the residuals of 224, 3031, 1068, 5055, 4382 and 4649. (b) Over all 24 nebulae the sizes of the residuals average 178 kilometres a second, and 12 residuals are positive and 12 negative. Why is your average larger than Hubble's 150? (c) At the average distance of the table, 0.91, how large is $$K\,r$$? What does the comparison with 178 say about predicting one nebula, and about the trend? (d) In the order of the table, the signs of the residuals are

`+ + − − − − +   + + − − − + − + +   − + − + − + − +`

with the three groups set apart. Is there a pattern that speaks against a straight line?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Residual = measured − $$424\,r$$.

| Object | r | v | $$424\,r$$ | Residual |
| --- | --- | --- | --- | --- |
| 224 | 0.275 | −220 | 117 | −337 |
| 3031 | 0.9 | −30 | 382 | −412 |
| 1068 | 1.0 | +920 | 424 | +496 |
| 5055 | 1.1 | +450 | 466 | −16 |
| 4382 | 2.0 | +500 | 848 | −348 |
| 4649 | 2.0 | +1090 | 848 | +242 |

(b) Hubble's residuals are what is left after the rule and the sun's motion have both been taken out. Yours still hold the sun's motion, a different amount for every direction. More is left unexplained, so more is left over.

(c) $$424 \times 0.91 \approx 386$$ kilometres a second. A typical residual is nearly half of that. For one nebula the line is a poor forecast: 1068 moves at more than twice the predicted speed, and 3031 moves the other way. For the trend it is a different matter. The averages of problem 4 smooth the residuals out, and the middle and far groups lie close to one line through the origin.

(d) No. A curve under the data would show as two long runs. A line through the origin that is fitted to a curve that flattens lies below the points at first and above them far out: plus signs, then minus signs. For a curve that steepens it is the other way round. Here the signs change 14 times in 24 rows, and the middle and the far group are mixed throughout. The longest run, four minus signs in the near group, is the near nebulae that approach, which problem 8 traced to the sun's motion. Nothing here asks for a family other than a line. Hubble's judgement of his own, smaller, residuals is the same:

> The run of the residuals is about as smooth as can be expected, and in general the form of the solutions appears to be adequate.

**Check.** (a) The two extremes at the same distance: 4382 and 4649 are both in Virgo, at $$r = 2.0$$, and their residuals differ by $$242 + 348 = 590$$, which is the difference of their velocities, $$1{,}090 - 500$$.

**Answer:** (a) −337, −412, +496, −16, −348 and +242. (b) Yours still contain the sun's motion. (c) About 386 km/s, so the scatter is nearly half the effect: poor for one nebula, sound for the trend. (d) No pattern against a line.

</details>

Compare this with Boyle's table in lesson 3.9. His residuals were about 1% of the measured values, and here they are nearly half. Both men drew the same kind of conclusion, a family and its one constant. What a large scatter costs is confidence in the constant. Hubble's own two values differ by a tenth, and each carries a "±" of more than a tenth.

## Part 6: Use the fit backwards

A rule that turns distance into velocity can be turned round, and that is its great use. Velocities are quick to measure, and distances are not.

Hubble does it at once. His Table 2 is headed "Nebulae whose distances are estimated from radial velocities" and holds the 22 nebulae that have a velocity and no distance. It lists the measured velocity v and a part $$v_s$$ that belongs to the sun's motion in the direction of each. The printed distances are what the round value $$K = 500$$ gives.

**11.** (a) Write the distance as a function of v and $$v_s$$. Which idea of this stage is it? (b) Find the distances of three rows of Table 2 and compare them with the ones that Hubble prints.

| Object | v | $$v_s$$ | r as printed |
| --- | --- | --- | --- |
| 584 | +1800 | +75 | 3.45 |
| 936 | +1300 | +115 | 2.37 |
| 278 | +650 | −110 | 1.52 |

(c) For one row, 404, Hubble prints no distance. It has $$v = -25$$ and $$v_s = -65$$. What does your formula give? He writes that the row "can be excluded, since the observed velocity is so small that the peculiar motion must be large in comparison with the distance effect." Explain this with the residuals of Part 5. (d) A peculiar motion of 150 kilometres a second is typical. Which error in the distance does that cause? How large is it compared with the distances of 584 and of 1023, which is printed with $$r = 0.62$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The velocity that the rule has to explain is the measured one without the sun's part: $$v - v_s = K\,r$$. Solve for r:

$$r = \frac{v - v_s}{K} = \frac{v - v_s}{500}$$

It is the inverse function of the rule, from [lesson 3.5](/math/functions/inverse-functions/): the question "which distance gives this velocity?".

(b) 584: $$\frac{1{,}800 - 75}{500} = 3.45$$. 936: $$\frac{1{,}300 - 115}{500} = 2.37$$. 278: $$\frac{650 + 110}{500} = 1.52$$. All three agree with the print.

(c) $$\frac{-25 + 65}{500} = 0.08$$ million parsecs. But the 40 kilometres a second in the top are far smaller than a typical peculiar motion of 150. The nebula's true share of the rule could be anything from about −110 to +190, and the distance anything from below zero to 0.38. The formula gives a number, and the number means nothing.

(d) An error of 150 in the top is an error of $$\frac{150}{500} = 0.3$$ million parsecs in the distance, and it is the same 0.3 for every nebula, near or far. For 584 it is 0.3 in 3.45, about 9%. For 1023 it is 0.3 in 0.62, nearly half. Used backwards, the rule is good for far nebulae and useless for near ones.

**Check.** One more row by the same formula: 1023 has $$v = +300$$ and $$v_s = -10$$, and $$\frac{310}{500} = 0.62$$, as printed.

**Answer:** (a) $$r = \frac{v - v_s}{500}$$, the inverse function. (b) 3.45, 2.37 and 1.52, as printed. (c) 0.08, which is meaningless, because 40 km/s is less than a typical peculiar motion. (d) About 0.3 million parsecs for every nebula: 9% for 584 and nearly half for 1023.

</details>

**12.** While the paper was being written, a first velocity of a much fainter nebula came in: 7619. It was measured as +3779. Corrected for the sun's motion, Hubble writes, "this velocity is +3910, which, with K = 500, corresponds to a distance of 7.8 × 10⁶ parsecs", and adds:

> A preliminary distance, derived independently from the cluster of which this nebula appears to be a member, is of the order of 7 × 10⁶ parsecs.

(a) Check his distance. (b) How far outside the data of Table 1 is this nebula, in distance and in velocity? What is the name of such a use of a fit, and what did lesson 3.9 say about it? (c) What does the second, independent distance do for the rule? Which K would the two numbers 3,910 and 7 give? (d) For the 22 nebulae of Table 2 together, Hubble has an average distance from their brightness, 1.4, and their average velocity without the sun's part, 745. He reads off "a value for K of 530". Check it. Why is this a fairer test of the rule than Table 1 itself?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\frac{3{,}910}{500} = 7.82$$, which is 7.8 million parsecs.

(b) The largest distance of Table 1 is 2.0, so this is 3.9 times as far. The largest velocity is 1,090, and this is 3.6 times as fast. It is an extrapolation. Inside the data a fit is a summary, and outside it is a guess: a rule fitted up to 2.0 says nothing by itself about 7.8.

(c) It turns the guess into a test. The rule predicted 7.8 from the velocity. Another method, which does not use the velocity, finds about 7. A rule that was wrong at this distance, say a curve that flattens, would have been caught. The two numbers give $$K = \frac{3{,}910}{7} \approx 559$$, within 12% of 500 and at a distance at which nothing had been fitted.

(d) $$\frac{745}{1.4} \approx 532$$, which he rounds to 530. These 22 nebulae were not used to fit K. A fit always agrees fairly well with the points that made it. Points that were kept out and still agree are evidence, as the extra points were in Step 7 of lesson 3.9.

**Answer:** (a) 7.82. (b) 3.9 times the largest distance and 3.6 times the largest velocity: an extrapolation. (c) It tests the rule where it was not fitted, with $$K \approx 559$$. (d) 532, from nebulae that had no part in the fit. (Problem 14 comes back to what these two tests could not see.)

</details>

## Part 7: How far it holds

Hubble ends with move 5 of lesson 3.9, in his own words:

> it may be emphasized that the linear relation found in the present discussion is a first approximation representing a restricted range in distance.

The last two problems look at what became of the two halves of his result, the family and the number.

**13.** (a) K is a velocity divided by a distance. Which kind of quantity is $$\frac{1}{K}$$? (b) A million parsecs are $$3.086 \times 10^{19}$$ kilometres, and a year has $$3.156 \times 10^7$$ seconds. Convert $$\frac{1}{K}$$ for $$K = 500$$ into years. (c) Suppose that every nebula has always moved at the speed that it has now. How long ago was a nebula at the distance r here, with us? Why is the answer the same for every nebula, and for which family of rules only? (d) The Earth is about 4.5 thousand million years old. What does that say about your result of (b)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A distance divided by a velocity is a time, as in "time = distance over speed" from [lesson 1.10](/math/algebra-refresher/units-estimates-and-checks/).

(b) $$\frac{1}{K} = \frac{3.086 \times 10^{19} \text{ km}}{500 \text{ km/s}} = 6.17 \times 10^{16}$$ seconds. In years: $$\frac{6.17 \times 10^{16}}{3.156 \times 10^7} \approx 1.96 \times 10^9$$. About 2 thousand million years.

(c) At a steady speed v, the time to cover the distance r is $$\frac{r}{v}$$. With $$v = K\,r$$ this is $$\frac{r}{K\,r} = \frac{1}{K}$$: the r cancels. Every nebula, near or far, set out at the same moment. That happens only for a proportional rule. With an intercept, $$v = K\,r + c$$, the quotient $$\frac{r}{K r + c}$$ would depend on r, and there would be no common moment.

(d) A world whose nebulae were all in one place 2 thousand million years ago cannot hold a planet that is more than twice as old. The supposition of steady speeds is rough, but not rough enough to explain that. Something in the number was wrong.

**Check.** The units of (b): kilometres divided by kilometres a second leaves seconds. And a rough check in powers of ten: $$\frac{3 \times 10^{19}}{5 \times 10^2} = 6 \times 10^{16}$$.

**Answer:** (a) A time. (b) About 2 thousand million years. (c) $$\frac{r}{v} = \frac{1}{K}$$ for every nebula, and only if v is proportional to r. (d) The time is shorter than the age of the Earth, so the value of K cannot be right.

</details>

The velocities were sound. The distances were not. In the 1950s the stars that had served as yardsticks turned out to be much brighter than had been assumed, and therefore much farther away. More corrections followed. Today the distances of these nebulae are put, on average, at about seven times Hubble's values. The factor is not the same for all: it is not quite 3 for Andromeda, about 8 for the Virgo cluster, and more than 10 for a few others. Measurements of K give about 70.

**14.** (a) Suppose that every distance in Table 1 is multiplied by 7 and the velocities stay. What happens to the picture of the 24 points? Use the language of [lesson 3.3](/math/functions/transformations/). (b) What happens to a proportional rule $$v = 500\,r$$ under this change? Give the new K. (c) What becomes of the time of problem 13? (d) Which of Hubble's two claims survived the change, the family or the parameter? Why could it survive?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Every point moves to 7 times its distance from the vertical axis, at the same height. The picture is stretched by the factor 7 along the r-axis.

(b) Call the new distance R, with $$R = 7r$$, so $$r = \frac{R}{7}$$. Then $$v = 500 \cdot \frac{R}{7} \approx 71\,R$$. The rule is still proportional, and the new K is $$\frac{500}{7} \approx 71$$. A stretch along the x-axis turns a line through the origin into a flatter line through the origin.

(c) $$\frac{1}{K}$$ becomes 7 times as long: about $$7 \times 1.96 \approx 13.7$$ thousand million years, three times the age of the Earth. The contradiction of problem 13 is gone.

(d) The family survived, and the parameter did not. A mistake in the unit of the ruler multiplies every distance by the same factor, and the fingerprint of a proportional rule, "twice as far, twice as fast", does not depend on the unit. The value of K does. Hubble's distances were wrong by one common factor only roughly, and the differences are a part of the scatter in his table. But all of them were too small, and the common part of the mistake changes K and not the family, so his table could show the right family with the wrong number.

*Why did the two tests of problem 12 not catch the mistake?* They were independent of the velocities, and they were not independent of the ruler. The distance of the cluster and the average distance of the 22 nebulae were estimated from brightness, and how bright a nebula really is had been learned from the nebulae of Table 1. A ruler that is too short by some factor makes all these distances too short by the same factor. So the tests could confirm "twice as far, twice as fast", and they could not see that the unit was wrong. Before you trust a test, ask what it has in common with the thing that it tests.

**Answer:** (a) A stretch by 7 along the r-axis. (b) Still proportional, with $$K \approx 71$$. (c) About 13.7 thousand million years. (d) The family, because a common factor in the distances changes the slope of a proportional rule and not its kind.

</details>

Measurements now reach thousands of times farther than Table 1. Over that range the straight line does bend in the end, as the last sentence of the paper allowed for, and how it bends was one of the discoveries of the 1990s.

## What to take from this lab

- **A relation in data need not be a function of the table.** Four nebulae at one distance had four velocities. The claim is a function for the trend, and residuals without a pattern.
- **Sense chooses the family, and the data test it.** "No distance, no velocity" asks for a line through the origin. The group averages agreed where the effect was larger than the disturbance.
- **How you fit is a decision.** Single points gave −33, 167 and 920. Averaged quotients gave 812. The sums gave 409, and least squares 424, or 446 without Virgo. Hubble's own solutions gave 465 and 513. A parameter from scattered data comes with a range, never as one exact number.
- **Fitting is finding the bottom of a function of the parameter.** For one parameter and squared misses it was a parabola, and $$-\frac{b}{2a}$$ found the bottom.
- **Far points turn the line most.** That is useful, and it is a risk when the far points share an error.
- **Used backwards, a rule passes its scatter on.** The same 150 kilometres a second made a distance of 3.45 good to a tenth and a distance of 0.08 meaningless.
- **A family can survive a wrong parameter.** The line through the origin stood. The 500 became about 70.

## Read the original

The paper is six pages, and with this lab you can read nearly all of it. Two things in it belong to later stages. The columns of Table 1 that were left out here hold magnitudes, the astronomers' measure of brightness, which is a logarithmic scale and is at home in Stage 4. And the terms with sines and cosines in the "equations of condition" turn the direction of a nebula into a share of the sun's motion, which is the trigonometry of Stage 6.

Read the last two paragraphs with particular care. Hubble writes that it is "premature to discuss in detail the obvious consequences of the present results", and says in one sentence what the relation might mean. A paper that reports a fit and is careful about what the fit means is a model of how to write about one.

## In code

Optional. Nothing later depends on it.

The whole of Parts 3 to 5 in a few lines.

```python
TABLE = [
    ("S. Mag.", 0.032, 170), ("L. Mag.", 0.034, 290), ("6822", 0.214, -130),
    ("598", 0.263, -70), ("221", 0.275, -185), ("224", 0.275, -220),
    ("5457", 0.45, 200), ("4736", 0.5, 290), ("5194", 0.5, 270),
    ("4449", 0.63, 200), ("4214", 0.8, 300), ("3031", 0.9, -30),
    ("3627", 0.9, 650), ("4826", 0.9, 150), ("5236", 0.9, 500),
    ("1068", 1.0, 920), ("5055", 1.1, 450), ("7331", 1.1, 500),
    ("4258", 1.4, 500), ("4151", 1.7, 960), ("4382", 2.0, 500),
    ("4472", 2.0, 850), ("4486", 2.0, 800), ("4649", 2.0, 1090),
]


def slope_by_sums(rows):
    """The K for which the misses add up to zero."""
    return sum(v for _, _, v in rows) / sum(r for _, r, _ in rows)


def slope_by_squares(rows):
    """The K for which the squares of the misses add up to the least."""
    return sum(r * v for _, r, v in rows) / sum(r * r for _, r, _ in rows)


def misses(rows, k):
    """Measured velocity minus k times the distance, for each row."""
    return [v - k * r for _, r, v in rows]


if __name__ == "__main__":
    print(round(slope_by_sums(TABLE)), round(slope_by_squares(TABLE)))
    print(round(slope_by_squares(TABLE[:20])))
    for k in (424, 500):
        m = misses(TABLE, k)
        size = sum(abs(x) for x in m) / len(m)
        print(k, round(size), sum(x > 0 for x in m), sum(x < 0 for x in m))
```

It prints `409 424`, then `446`, then `424 178 12 12` and `500 196 9 15`. The first two lines are problems 6, 7 and 9. The last two say that on the raw table your 424 leaves smaller misses than Hubble's round 500, and spreads them evenly above and below the line. That is no reproach to him: his 500 belongs to velocities from which the sun's motion has been removed.

Task: Hubble also tried a rule with an intercept and reports: "A constant term, introduced into the equations, was found to be small and negative." Try it on the raw table. For each constant c from −200 to 200 in steps of 10, take c away from every velocity, fit K by least squares and add up the squared misses. Which c gives the smallest total, with which K? How much smaller is the total than without a constant?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def total(rows, c):
    """The least total of squared misses for v = K r + c, and its K."""
    shifted = [(name, r, v - c) for name, r, v in rows]
    k = slope_by_squares(shifted)
    return sum(x * x for x in misses(shifted, k)), k


if __name__ == "__main__":
    best = min(range(-200, 201, 10), key=lambda c: total(TABLE, c)[0])
    print(best, round(total(TABLE, best)[1]))
    print(round(total(TABLE, 0)[0]), round(total(TABLE, best)[0]))
```

It prints `-40 454` and then `1206403 1193447`. The best constant on the raw table is −40 kilometres a second, with a slope of 454: small and negative, as Hubble found for his own equations. And it hardly helps. The total of the squared misses falls by about 1%. A second parameter that improves a fit by 1% has not earned its place, and the sense of problem 3 spoke against it from the start. Hubble's conclusion is the same: the constant term can be dropped.

</details>
