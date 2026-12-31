---
title: "Paper Lab 6: A Star and a Sentence. Bessel 1838 and Vaswani 2017"
description: "Friedrich Bessel found the first distance to a star in a wave a third of an arc second high, spread over a year of measurements. Vaswani and his co-authors wrote the place of a word in a sentence as points on turning circles. You rebuild a column of Bessel's table from the date with one sine wave, pull his parallax out of sixteen nights by hand, check his arithmetic and his caution, and prove what the second paper only says: that a shift along the sentence is a turn."
kind: practice
level: Intermediate
time: 6 h
math: true
prereqs:
  - /math/trigonometry/mixed-practice/
next:
  - /math/complex-numbers/
---

The first paper lab rebuilt numbers, the second an argument, the third a fit, the fourth read plots, and the fifth rebuilt tables. This one looks for a wave. In the first paper the wave is hidden: a star seems to swing once a year by a third of an arc second, under a steady drift fourteen times as large and under errors of measurement nearly half as large as the swing itself. In the second paper the waves are put there on purpose: 256 pairs of a sine and a cosine, to tell a model where in a sentence a word stands.

Both papers mark a place with an angle. Where the Earth is on its orbit is an angle. Where a word is in a sentence becomes an angle. And both rest on the same facts of this stage: a sine and a cosine of one angle make a point on a circle, a sum of the two is one wave with an amplitude and a phase, and for a small angle the sine is the angle.

Every tool is from this stage: radians and arc seconds from [lesson 6.1](/math/trigonometry/angles-and-radians/), the unit circle from [lesson 6.3](/math/trigonometry/the-unit-circle/), the angle sums of [lesson 6.8](/math/trigonometry/angle-sums/), the single wave of [lesson 6.11](/math/trigonometry/adding-waves/), the dot product of [lesson 6.12](/math/trigonometry/vectors-in-the-plane/), the ellipse with a clock of [lesson 6.13](/math/trigonometry/polar-coordinates-and-parametric-curves/), and the small angles of [lesson 6.14](/math/trigonometry/small-angles/).

The lab is long, because it holds two papers. Bessel's is Parts 1 to 8 and makes two sittings. The second paper is Parts 9 to 14.

## The papers

- Friedrich Wilhelm Bessel, "A letter from Professor Bessel to Sir J. Herschel, Bart., dated Konigsberg, Oct. 23, 1838", Monthly Notices of the Royal Astronomical Society, volume 4, number 17, 9 November 1838, pages 152 to 161.
- Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Łukasz Kaiser and Illia Polosukhin, "Attention Is All You Need", Advances in Neural Information Processing Systems 30, 2017. The copy read here is version 7 on arXiv, of August 2023.

Bessel's letter has ten pages, and six of them carry tables. He wrote it in German to John Herschel, who put it into English for the Society. The second paper has ten pages of text, and this lab reads one section of it closely, section 3.5, with the row of a table that belongs to it.

A sentence in quotation marks, or a quoted block, is the author's own. Everything else is this page's wording, and the figures on this page are drawn for this page. Where a number is not from the papers, the page says where it is from.

A few terms need a translation.

- An **arc second**, written ″, is a 3,600th of a degree, as in lesson 6.14. Bessel writes 0″·3136 where we write 0.3136″.
- A **fixed star** is a star, as opposed to a planet. Its **proper motion** is its own steady drift across the sky, in arc seconds a year.
- The **annual parallax** of a star is the angle under which the radius of the Earth's orbit would be seen from the star. Part 1 draws it.
- A **heliometer** is a telescope whose front lens is cut into two halves that slide along each other. Each half makes its own picture of the sky. The observer slides one half until the picture of one star lies on the other star, and reads the angle between the two stars off a fine screw.
- Bessel's **mean error** is the typical size of an error, what is called the standard error today. Stage 14 defines it. Here it is enough to read ±0″·0283 as "probably right to about three hundredths of an arc second".
- **Sensible** means large enough to be perceived, and **insensible** too small.
- In the second paper, a **token** is a word or a piece of a word, and its **position** is its place in the sentence: 0, 1, 2 and so on. The model turns every token into a list of 512 numbers. That list is a vector in the sense of lesson 6.12, with 512 components where the lesson had two. The paper calls 512 the **dimension** and writes it $$d_{\text{model}}$$.

## The question

Bessel's question was nearly three hundred years old when he took it up. It is as old as the book of Copernicus, of 1543. If the Earth goes round the Sun, a near star must seem to swing against the far ones once a year. Nobody had seen a star do it. How large is the swing, and how far is the star?

His difficulty was the size. One night's measurement was good to about an eighth of an arc second, the swing was not much larger, and the star was also drifting. The lab asks how a wave of that size is brought out of 85 nights, and how far its author trusted it.

The second paper's question is younger. Its model reads all the words of a sentence at once, so it cannot tell "dog bites man" from "man bites dog" unless each word carries its place with it. The authors write the place with sines and cosines, and they give a reason in one sentence. The lab asks what that sentence claims, proves the part of it that is mathematics, and looks at what the experiment says about the rest.

## Part 1: A third of an arc second

Hold a finger up at arm's length and look at it with one eye, then with the other. The finger jumps against the wall behind it. Move the finger closer and it jumps further. The size of the jump tells the distance.

The Earth gives us two eyes that are far apart. In half a year it moves from one side of its orbit to the other. A star that is near should jump against the stars that are far, to and fro, once a year. The mean distance of the Earth from the Sun is the unit of the whole lab. It is called the astronomical unit, AU, and it is 149.6 million km.

{% include figure.html name="lab6-triangle" caption="Not to scale. The angle p at the star is the annual parallax. If the picture were to scale, with the Earth's orbit as wide as this page, the star would be more than sixty kilometres away." %}

The triangle with the Sun, the Earth and the star has a right angle at the Sun when the Earth is at the side of its orbit. Its short side is 1 AU, and the side from the Sun to the star is the distance d. The angle p at the star is the annual parallax, and $$\tan p = \tfrac{1}{d}$$.

Bessel opens the letter with the news and with his reason for telling it in full:

> Having succeeded in obtaining a long-looked-for result, and presuming that it will interest so great and zealous an explorer of the heavens as yourself, I take the liberty of making a communication to you thereupon.

Eight pages later the result stands in two sentences:

> Assuming it 0″·3136, we find the distance of the star 61 Cygni from the sun 657700 mean distances of the earth from the sun: light employs 10·3 years to traverse this distance.

**1.** Work from the triangle.

- (a) How many radians is one arc second?
- (b) How far is a star with a parallax of exactly 1″, in AU?
- (c) Find the distance for Bessel's 0.3136″ and compare it with his 657700.
- (d) You will have replaced the tangent by the angle. How large is the error of that step here?
- (e) A coin is 20 mm wide. From how far away is it 0.3136″ wide?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A degree is $$\tfrac{\pi}{180}$$ rad, and an arc second is a 3,600th of it:

$$1'' = \frac{\pi}{180 \cdot 3600} = 4.84814 \cdot 10^{-6} \text{ rad}$$

(b) For a small angle in radians the tangent is the angle, so $$p = \tfrac{1}{d}$$ and $$d = \tfrac{1}{p}$$. With p = 4.84814 · 10⁻⁶ that is 206,265 AU. Astronomers made this distance a unit of its own and called it the parsec, from "parallax" and "second".

(c) The parallax is 0.3136 of an arc second, so the distance is the distance of (b) divided by 0.3136:

$$d = \frac{206\,265}{0.3136} = 657\,733 \text{ AU}$$

Bessel has 657700. He rounded to four digits, and four digits are all that 0.3136 can carry.

(d) By lesson 6.14 the tangent of a small angle x exceeds x by the share $$\tfrac{x^2}{3}$$. Here x = 0.3136 · 4.84814 · 10⁻⁶ = 1.5204 · 10⁻⁶, and the share is about 8 · 10⁻¹³. The step changes the distance by less than one part in a million million. It is the safest step in the whole paper.

(e) Width over distance is the angle, so the distance is the width over the angle: $$\tfrac{0.020}{1.5204 \cdot 10^{-6}} = 13\,154$$ m. The swing that Bessel was after is as wide as a small coin seen from 13 km.

**Check.** Do (c) the long way, with p in radians: $$0.3136 \cdot 4.84814 \cdot 10^{-6} = 1.5204 \cdot 10^{-6}$$, and $$\tfrac{1}{1.5204 \cdot 10^{-6}} = 657\,722$$. That is 657,700 to four digits again.

**Answer:** (a) 4.84814 · 10⁻⁶ rad. (b) 206,265 AU. (c) 657,733 AU, which is his 657700 after rounding. (d) A share of about 8 · 10⁻¹³. (e) About 13 km.

</details>

**2.** "Light employs 10·3 years to traverse this distance."

- (a) Light needs 499 s for 1 AU. How many years does it need for 657,700 AU? Take a year as 365.25 days.
- (b) Your answer and Bessel's differ in the third digit. Which time for 1 AU does his 10·3 years go with?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A year has $$365.25 \cdot 86\,400 = 31\,557\,600$$ s. The light needs

$$\begin{aligned} & 657\,700 \cdot 499 = 3.2819 \cdot 10^{8} \text{ s} \\[4pt] & \text{which is}\quad \frac{3.2819 \cdot 10^{8}}{3.15576 \cdot 10^{7}} = 10.40 \text{ years} \end{aligned}$$

(b) Turn it round. If the light needs 10.3 years for 657,700 AU, then for 1 AU it needs

$$\frac{10.3 \cdot 31\,557\,600}{657\,700} = 494 \text{ s}$$

That is 8 minutes and 14 seconds, where today's value is 8 minutes and 19 seconds. The letter does not name the value that Bessel used. A printed 10·3 can be rounded from anything between 10.25 and 10.35, so the sum allows 492 s to 497 s.

The accepted value of his day lies in that range. In 1809 Delambre had found 8 minutes 13.2 seconds, which is 493.2 s, from a hundred and fifty years of eclipses of Jupiter's moons. With it the light needs $$\tfrac{657\,700 \cdot 493.2}{31\,557\,600} = 10.28$$ years. That is very likely where the 10·3 comes from.

**Check.** The two answers must stand in the ratio of the two light times: $$\tfrac{10.40}{10.3} = 1.010$$ and $$\tfrac{499}{494} = 1.010$$.

**Answer:** (a) 10.40 years. (b) About 494 s for 1 AU, some 5 s less than the value of today. Delambre's 493.2 s, the value of the time, gives 10.28 years.

</details>

## Part 2: The star, its two neighbours and its drift

Why this star? Bessel gives three reasons in one sentence:

> After so many unsuccessful attempts to determine the parallax of a fixed star, I thought it worth while to try what might be accomplished by means of the accuracy which my great Fraunhofer Heliometer gives to the observations. I undertook to make this investigation upon the star 61 Cygni, which, by reason of its great proper motion, is perhaps the best of all; which affords the advantage of being a double star, and on that account may be observed with greater accuracy; and which is so near the pole that, with the exception of a small part of the year, it can always be observed at night at a sufficient distance from the horizon.

The first reason is a guess about distance. A car on a far road seems to creep, and a car on the near road rushes past, at the same speed. A star that drifts quickly across the sky is likely to be a near one. 61 Cygni drifts more than 5″ a year, which was the largest drift known.

He did not measure where the star is. He measured how far it is from two faint stars close by:

> I selected among the small stars which surround that double star, two between the 9th and 10th magnitudes; of which one (a) is nearly perpendicular to the line of direction of the double star; the other (b) nearly in this direction. I have measured with the heliometer the distances of these stars from the point which bisects the distance between the two stars of 61 Cygni; as I considered this kind of observation the most correct that could be obtained, I have commonly repeated the observations sixteen times every night.

The idea is the finger and the wall. The faint stars are the wall. If they are very far, they do not swing, and whatever bends the light on its way down through the air bends it nearly alike for stars that stand so close together. The letter gives their places for the beginning of 1838:

| star | distance | angle of position |
| --- | --- | --- |
| a | 461.617″ | 201° 29′ 24″ |
| b | 706.279″ | 109° 22′ 10″ |

The angle of position is the direction on the sky, counted from north through east. So 90° is due east, 180° is due south, and star a lies a little west of south.

{% include figure.html name="lab6-field" caption="The patch of sky, with north up and east to the left, as a map of the sky is drawn. The two stars of 61 Cygni are shown as one mark. The arrow is the drift of 61 Cygni in a hundred years." %}

The drift is in the measurements, and it has to come out before any swing can be seen:

> The following tables contain all my measures of distance, freed from the effects of refraction and aberration, and reduced to the beginning of 1838. In these reductions, the annual variations employed of both distances are = +4″·3915 and −2″·825; which I have deduced (on the supposition that the stars a and b have no proper motions) from the mean motions of both stars of 61 Cygni, which M. Argelander had lately found by comparison of my determination (from Bradley's observations) for 1755, with his own for 1830.

So the distance to star a grows by 4.3915″ every year, and the distance to star b shrinks by 2.825″. The next problem reads the star's motion out of these two numbers.

**3.** Use components towards east and towards north, in arc seconds a year.

- (a) What is the angle between the directions to star a and to star b? Use the angles of position to a hundredth of a degree: 201.49° and 109.37°.
- (b) A direction with the angle of position P has the unit vector $$(\sin P,\; \cos P)$$, east first. Write the unit vectors towards a and towards b.
- (c) 61 Cygni moves by (E, N) in a year. Its distance from a far point grows by as much as it moves away from that point. Turn the two rates of the letter into two equations for E and N, and solve them.
- (d) How far does the star move in a year? Bessel writes later in the letter that the proper motion "amounts to 5″·123 of a great circle". Compare.
- (e) What does Pythagoras give from the two rates alone, and why is it close?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 201.49° − 109.37° = 92.12°. The two directions are nearly at a right angle. That is what "nearly perpendicular" and "nearly in this direction" in the letter amount to.

(b) Towards a: $$(\sin 201.49°,\; \cos 201.49°) = (-0.3663,\; -0.9305)$$. Towards b: $$(\sin 109.37°,\; \cos 109.37°) = (0.9434,\; -0.3317)$$.

(c) The part of the motion that points towards a is the dot product of (E, N) with the unit vector towards a, by lesson 6.12. The distance to a grows by 4.3915, so that part is −4.3915: the star moves away from a. The distance to b shrinks by 2.825, so the part towards b is +2.825.

$$\begin{aligned} -0.3663\,E - 0.9305\,N &= -4.3915 \\[4pt] 0.9434\,E - 0.3317\,N &= 2.825 \end{aligned}$$

Multiply the first equation by 0.3317 and the second by 0.9305, and subtract the first from the second. N drops out:

$$\begin{aligned} & (0.8778 + 0.1215)\,E = 2.6287 + 1.4567 \\[4pt] & \text{so}\quad E = \frac{4.0854}{0.9993} = 4.088 \end{aligned}$$

Put E into the second equation: $$N = \tfrac{0.9434 \cdot 4.088 - 2.825}{0.3317} = \tfrac{1.0316}{0.3317} = 3.110$$.

The star moves 4.09″ to the east and 3.11″ to the north each year.

(d) $$\sqrt{4.088^2 + 3.110^2} = \sqrt{16.712 + 9.672} = \sqrt{26.384} = 5.137$$. Bessel's 5.123″ is 0.3% less. The two rates in the letter were made from the motions of both stars of the pair, and the letter does not give those, so a difference in the third digit is all that can be expected.

(e) $$\sqrt{4.3915^2 + 2.825^2} = \sqrt{19.285 + 7.981} = 5.222$$. That would be exact if the two directions stood at a right angle, because then the two rates would be the two components of the motion. They stand at 92.12°, and the answer is off by 1.7%.

**Check.** Put E and N into the first equation: $$-0.3663 \cdot 4.088 - 0.9305 \cdot 3.110 = -1.4974 - 2.8939 = -4.391$$.

A measurement of today can be set beside it. The catalogue of the Gaia satellite gives the drift of the pair as about 4.1″ east and 3.2″ north a year. Two numbers in a letter of 1838 hold it to a tenth of an arc second.

**Answer:** (a) 92.12°. (b) (−0.3663, −0.9305) and (0.9434, −0.3317). (c) E = 4.088 and N = 3.110. (d) 5.137″ a year, against his 5.123″. (e) 5.222″, close because the directions are nearly perpendicular.

</details>

## Part 3: The model and its table

Before the tables, Bessel says what every number in them should be:

> In what follows, let us denote the true variations of the distances by +4″·3915 + α′ and −2″·825 + β′, the mean distances for the beginning of 1835 by α and β; the time, reckoned from this beginning, by t; the difference of the constants of the annual parallax of 61 Cygni, and of the comparison-stars a and b, by α″ and β″; and, lastly, the coefficients of the parallax depending on the place of the earth by a. Then the expressions of the distances at the beginning of 1838 are—
>
> For the star a = α + tα′ + aα″
>
> For the star b = β + tβ′ + aβ″

The print has "1835" where 1838 is meant. The tables and the results all say 1838. The letter a also does two jobs here, as the name of a star and as a coefficient. This page keeps to star a and renames the four letters:

$$D = D_0 + c\,t + p\,f$$

- D is a distance in his table, with the assumed drift of 4.3915″ a year already taken out.
- $$D_0$$, his α, is the distance at the beginning of 1838.
- t is the time in years from the beginning of 1838.
- c, his α′, is what is left of the drift. If Argelander's motion is exactly right, c is 0.
- p, his α″, is the parallax of 61 Cygni less the parallax of star a. If star a is far enough, p is the parallax of 61 Cygni.
- f, his coefficient a, says how much of the parallax shows in this distance on this night. It lies between −1 and 1, and it depends on "the place of the earth". Part 4 builds it.

Three numbers are unknown: $$D_0$$, c and p. Every night gives one equation for them, and there are 85 nights.

> These expressions, as they were at the time of each observation, I have written against the observations; we can, therefore, by inspection, perceive how the observations agree with the theory.

Here are thirteen of his 85 rows for star a. The first row stands in the letter as "462·050" and "α − 0·369 α′ + 0·635 α″".

| no. | date | D | t | f |
| --- | --- | --- | --- | --- |
| 1 | 1837 Aug. 18 | 462.050 | −0.369 | +0.635 |
| 14 | Oct. 1 | 461.614 | −0.249 | +0.012 |
| 21 | Dec. 31 | 461.306 | −0.001 | −0.897 |
| 22 | 1838 Jan. 8 | 461.168 | +0.023 | −0.886 |
| 23 | Jan. 10 | 461.226 | +0.028 | −0.881 |
| 24 | Jan. 14 | 461.175 | +0.044 | −0.855 |
| 25 | Jan. 17 | 461.485 | +0.047 | −0.852 |
| 26 | Jan. 20 | 461.112 | +0.056 | −0.837 |
| 29 | Feb. 10 | 461.048 | +0.113 | −0.665 |
| 30 | May 3 | 461.675 | +0.337 | +0.514 |
| 49 | June 30 | 462.168 | +0.496 | +0.929 |
| 62 | Aug. 29 | 461.812 | +0.660 | +0.500 |
| 85 | Oct. 1 | 461.436 | +0.750 | +0.016 |

Between row 29 and row 30 lie twelve weeks without a measurement. The letter does not say why. In those months the star stands low in the evening sky of Königsberg, and Bessel wanted it "at a sufficient distance from the horizon".

**4.** Read the table before you trust it.

- (a) Check with rows 1 and 85 that t counts years.
- (b) One day is 0.00274 of a year. In one of the rows 22 to 26 the date and t do not agree. Which row is it, and which day does its t go with?
- (c) The f of that row gives a second opinion. From 10 January to 17 January f rises from −0.881 to −0.852. Take the rise as even. Which day does −0.855 go with?
- (d) Suppose the measurement was made on the 14th and the two numbers were worked out for another day. Use p = 0.369 and c = −0.0543 from Bessel's result to say how much that could matter.
- (e) The table holds distances "reduced to the beginning of 1838". Undo it for rows 1 and 85: what were the distances on those two nights, and by how much had the distance grown between them?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From 18 August 1837 to 18 August 1838 are 365 days, and to 1 October it is 44 more: 409 days, which is $$\tfrac{409}{365.25} = 1.120$$ years. The table has $$0.750 - (-0.369) = 1.119$$. So t counts years, and its zero lies at the turn of the year.

(b) Compare the days between the dates with the days that t says. Divide a step of t by 0.00274 to get days.

| rows | days by the dates | step of t | days by t |
| --- | --- | --- | --- |
| 22 to 23 | 2 | 0.005 | 1.8 |
| 23 to 24 | 4 | 0.016 | 5.8 |
| 24 to 25 | 3 | 0.003 | 1.1 |
| 25 to 26 | 3 | 0.009 | 3.3 |
| 23 to 25 | 7 | 0.019 | 6.9 |

A step of t is two rounded numbers apart, so it can be off by 0.001, which is a third of a day. Rows 22, 23, 25 and 26 agree with their dates within that. Row 24 does not. Its t lies six days after 10 January and one day before 17 January. That is 16 January, where the table says "Jan. 14".

(c) The rise is 0.029 in seven days, or 0.00414 a day. On 14 January that gives $$-0.881 + 4 \cdot 0.00414 = -0.864$$, and on 16 January $$-0.881 + 6 \cdot 0.00414 = -0.856$$. The table has −0.855. The coefficient also says the 16th.

So t and f agree with each other and disagree with the date. Either the date is a slip of the pen or of the printer, or the two numbers were worked out for the wrong day. The letter cannot settle it.

(d) The two days change f by 0.009 and t by 0.0055. In the model that moves the expected distance by

$$\begin{aligned} &p \cdot 0.009 = 0.369 \cdot 0.009 = 0.0033'' \\[4pt] &\text{and}\quad c \cdot 0.0055 = 0.0003'' \end{aligned}$$

One night's measure is uncertain by 0.13″, as Part 6 will show. The slip is forty times smaller. It cannot have changed the result in any digit that Bessel prints. That is worth knowing before you worry about a misprint: put it through the model and see what it does.

(e) Bessel subtracted 4.3915 · t from each night's distance. Add it back.

$$\begin{aligned} \text{row 1:}\quad &462.050 + 4.3915 \cdot (-0.369) \\[4pt] &= 462.050 - 1.620 = 460.430 \\[4pt] \text{row 85:}\quad &461.436 + 4.3915 \cdot 0.750 \\[4pt] &= 461.436 + 3.294 = 464.730 \end{aligned}$$

In those 409 days the distance to star a grew by 4.300″. The swing that Bessel is after is about 0.7″ from winter to summer, and it rides on this drift. In the raw distances nobody could see it. In the table, with the drift taken out, the winter rows lie near 461.2 and the summer rows near 462.0.

**Check.** The drift by the rate alone: $$4.3915 \cdot 1.119 = 4.914$$. The two distances differ by 4.300. The difference of 0.614 is what the table shows directly: $$462.050 - 461.436 = 0.614$$. The first night of the table was a high one.

**Answer:** (a) 409 days are 1.120 years, and t grows by 1.119. (b) Row 24: its t goes with 16 January. (c) −0.855 also goes with 16 January. (d) At most 0.003″, against 0.13″ for one night. (e) 460.430″ and 464.730″, which are 4.300″ apart.

</details>

## Part 4: Why the coefficient is a wave

The column f was not measured. Bessel worked it out for every night, from the date, and the letter does not show how. This part rebuilds the column. All of it is trigonometry of this stage.

### What the star seems to do in a year

Seen from the star, the Earth goes round the Sun once a year on a circle with a radius of 1 AU, and that radius is seen under the angle p. Seen from the Earth, it is the star that seems to go round, against the far stars, on the same path. When you step to the left, a lamp post in front of far hills steps to the right. So the star always seems pushed to the side of the sky where the Sun stands, because the Earth is on the other side of the Sun.

The path is not a circle, because the star does not look at the orbit from straight above. The orbit lies in a plane, the plane of the ecliptic, and 61 Cygni stands 51.86° above that plane. Hold a round plate at eye level and you see a line. Look straight down on it and you see a circle. In between you see an ellipse. Its long axis keeps the full width of the plate. Its short axis is the width times the sine of the angle between your line of sight and the plate, because of a radius that points towards you only the part across the line of sight shows.

Draw a small map of the sky around the place where the star would stand if the Earth stood still. The axis e points along the ecliptic, the way the Sun moves through the year. The axis n points at right angles to it, to the north pole of the ecliptic. Both are in arc seconds. Then the star is at

$$e = p\,R \sin u \qquad\qquad n = -p\,R \sin 51.86° \cos u$$

Here R is the distance of the Earth from the Sun in AU, which stays between 0.983 and 1.017. The clock u is an angle: the place of the Sun along the ecliptic, called its longitude L, less the longitude of the star, 334.3°. So u = L − 334.3°, and u grows by 360° in a year.

This is the ellipse with a clock of lesson 6.13. Test it at two moments. At u = 0° the Sun stands in the longitude of the star, 51.86° below it on the ecliptic. The star is pushed towards the Sun: e is 0 and n is negative. A quarter of a year later, at u = 90°, the Sun stands a quarter turn further along the ecliptic. The star is pushed that way by the full p: n is 0 and e is p R.

{% include figure.html name="lab6-ellipse" caption="The yearly path of 61 Cygni against the far stars, for a parallax of 0.3136″. The map is turned as in the figure of Part 2, so e points to the left. The dates are those of 1838. The thin line through the middle is the direction to star a, and the marked point is the place on the path that lies farthest from star a." %}

**5.** Take R = 1 and Bessel's p = 0.3136″.

- (a) Where is the star in the map at u = 0°, 90°, 180° and 270°?
- (b) How wide and how high is the yearly path, in arc seconds?
- (c) What path would a star at the north pole of the ecliptic draw? And a star on the ecliptic?
- (d) The longitude of the Sun is 0° at the March equinox, about 21 March, and grows by nearly 1° a day. About when is u = 0°?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\sin 51.86° = 0.7865$$, so $$n = -0.7865\,p \cos u$$, and $$0.7865 \cdot 0.3136 = 0.2466$$.

| u | e | n |
| --- | --- | --- |
| 0° | 0 | −0.2466″ |
| 90° | 0.3136″ | 0 |
| 180° | 0 | 0.2466″ |
| 270° | −0.3136″ | 0 |

(b) The path is $$2 \cdot 0.3136 = 0.6272''$$ wide along the ecliptic and $$2 \cdot 0.2466 = 0.4932''$$ high. It is an ellipse with the half axes p and 0.7865 p.

(c) At the pole the angle is 90° and its sine is 1: the path is a circle of radius p. On the ecliptic the angle is 0° and n is always 0: the star slides to and fro on a line of length 2p. The long axis is the same for every star at that distance. Only the short axis knows where the star stands.

(d) u = 0° means L = 334.3°, which is 25.7° short of a full turn. At nearly 1° a day that is 26 days before 21 March: about 23 February. The Sun's place worked out for 1838 gives 22 February.

**Check.** On the path, $$\left(\tfrac{e}{p}\right)^2 + \left(\tfrac{n}{0.7865\,p}\right)^2 = \sin^2 u + \cos^2 u = 1$$, which is the equation of an ellipse with these half axes.

**Answer:** (a) (0, −0.2466), (0.3136, 0), (0, 0.2466), (−0.3136, 0), in arc seconds. (b) 0.627″ by 0.493″. (c) A circle of radius p, and a line of length 2p. (d) About 22 or 23 February.

</details>

### What the heliometer sees of it

Bessel did not measure where the star is in this map. He measured how far it is from star a. A step of the star straight away from star a makes the distance longer by the whole step. A step across does next to nothing: by Pythagoras, 0.3″ across a distance of 461.6″ lengthens it by $$\tfrac{0.3^2}{2 \cdot 461.6} = 0.0001''$$.

So the distance to star a feels one component of the star's step, the one along the line to star a. A component along a direction is a dot product with a unit vector, as in lesson 6.12.

In this map star a lies in the direction 228.556°, counted from the axis n towards the axis e. The angle of position in Part 2 was 201.49°, counted from the north pole of the sky. At the place of 61 Cygni the two norths stand 27.066° apart, and that makes the difference. This angle, the 51.86° and the 334.3° all follow from the star's place in the sky. The rules for that are trigonometry on a sphere, which this track does not teach. Take the three numbers as given. They are computed for this page from the star's place in 1838.

The unit vector towards star a, with e first, is

$$\begin{aligned} g &= (\sin 228.556°,\; \cos 228.556°) \\[4pt] &= (-0.7496,\; -0.6619) \end{aligned}$$

**6.** Build the coefficient.

- (a) The distance to star a grows by as much as the star steps away from star a. Write that growth as $$p \cdot f$$ and find f in the form $$R\,(A \sin u + B \cos u)$$.
- (b) Fold the two terms into one wave, $$f = R \cdot C \sin(u - \varphi)$$, with the recipe of lesson 6.11.
- (c) For which longitude of the Sun is f largest? The Sun reaches 90° at the June solstice, on 21 June, and moves 0.95° a day at that time of year. On which day is f largest?
- (d) C is less than 1. What decides it, and between which two values must it lie for this star?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The step of the star is $$p R\,(\sin u,\; -0.7865 \cos u)$$. Its component towards star a is the dot product with g. The distance grows by the component away from star a, which is the negative of that:

$$\begin{aligned} &p\,f = -p R\,\bigl[(\sin u)(-0.7496) \\[4pt] &\qquad {} + (-0.7865 \cos u)(-0.6619)\bigr] \end{aligned}$$

With $$0.7865 \cdot 0.6619 = 0.5206$$ this is

$$f = R\,(0.7496 \sin u - 0.5206 \cos u)$$

So A = 0.7496 and B = −0.5206.

(b) The amplitude is the length of the arrow (A, B):

$$\begin{aligned} C &= \sqrt{0.7496^2 + 0.5206^2} \\[4pt] &= \sqrt{0.5619 + 0.2710} = \sqrt{0.8329} \\[4pt] &= 0.9126 \end{aligned}$$

Expand $$C \sin(u - \varphi) = C \cos\varphi \sin u - C \sin\varphi \cos u$$ and compare: $$C\cos\varphi = 0.7496$$ and $$C \sin\varphi = 0.5206$$. Both are positive, so φ lies in the first quadrant, and

$$\tan\varphi = \frac{0.5206}{0.7496} = 0.6945 \qquad\text{so}\qquad \varphi = 34.78°$$

The coefficient is one sine wave, with the Earth's distance as a slowly changing factor:

$$f = 0.9126\,R\,\sin(u - 34.78°)$$

(c) The sine is largest when $$u - 34.78° = 90°$$, so u = 124.78° and L = 124.78° + 334.3° − 360° = 99.08°. That is 9.08° past the solstice, which takes $$\tfrac{9.08}{0.95} = 9.6$$ days: the night of 30 June or of 1 July.

Bessel's table has +0.928 on 29 June, +0.929 on 30 June and +0.928 on 1 July. It is the largest entry of his 85.

(d) C is the largest component that the ellipse has along the line to star a. If star a lay along the long axis of the ellipse, the whole of p would show and C would be 1. If it lay along the short axis, C would be 0.7865. Star a lies between the two, and C = 0.9126 lies between 0.7865 and 1.

That is also why two neighbours are better than one. Star b lies in another direction, nearly at a right angle to star a, and its coefficient is another wave with its own C and its own φ. The same parallax has to come out of both.

**Check.** Put u = 124.78° into the two terms of (a): $$0.7496 \cdot \sin 124.78° - 0.5206 \cdot \cos 124.78° = 0.6157 + 0.2970 = 0.9127$$, which is C up to rounding.

**Answer:** (a) $$f = R\,(0.7496 \sin u - 0.5206 \cos u)$$. (b) $$f = 0.9126\,R \sin(u - 34.78°)$$. (c) At L = 99.08°, on 30 June or 1 July, where his table has its largest entry. (d) The direction to star a, and C must lie between 0.7865 and 1.

</details>

{% include figure.html name="lab6-wave" caption="The dots are the 85 coefficients that Bessel printed for star a, at their dates. The curve is the one wave of problem 6, with the Sun's place worked out for every day. Nothing in the curve was fitted to the dots." %}

**7.** The table gives the longitude L of the Sun and the distance R of the Earth from the Sun for seven of Bessel's nights. They are computed for this page, for nine in the evening. Work out f for at least three of the nights and compare with his column.

| no. | date | L | R | his f |
| --- | --- | --- | --- | --- |
| 1 | 18 Aug. 1837 | 145.6° | 1.0116 | +0.635 |
| 14 | 1 Oct. 1837 | 188.5° | 1.0002 | +0.012 |
| 21 | 31 Dec. 1837 | 280.1° | 0.9833 | −0.897 |
| 29 | 10 Feb. 1838 | 321.7° | 0.9874 | −0.665 |
| 30 | 3 May 1838 | 42.9° | 1.0089 | +0.514 |
| 49 | 30 June 1838 | 98.5° | 1.0167 | +0.929 |
| 62 | 29 Aug. 1838 | 156.0° | 1.0092 | +0.500 |

<details class="check" markdown="1">
<summary>Solution</summary>

For each night u = L − 334.3°, with 360° added where that is negative, and then $$f = 0.9126\,R\,\sin(u - 34.78°)$$.

Row 1 in full: u = 145.6° − 334.3° + 360° = 171.3°. Then u − 34.78° = 136.52°, and its sine is 0.6881. So $$f = 0.9126 \cdot 1.0116 \cdot 0.6881 = 0.635$$.

| no. | u | u − 34.78° | sine | f | his f |
| --- | --- | --- | --- | --- | --- |
| 1 | 171.3° | 136.52° | 0.6881 | 0.635 | +0.635 |
| 14 | 214.2° | 179.42° | 0.0101 | 0.009 | +0.012 |
| 21 | 305.8° | 271.02° | −0.9998 | −0.897 | −0.897 |
| 29 | 347.4° | 312.62° | −0.7359 | −0.663 | −0.665 |
| 30 | 68.6° | 33.82° | 0.5566 | 0.512 | +0.514 |
| 49 | 124.2° | 89.42° | 0.9999 | 0.928 | +0.929 |
| 62 | 181.7° | 146.92° | 0.5458 | 0.503 | +0.500 |

Every entry comes out within 0.003 of his. Done for all 85 nights, the wave stays within 0.008 of his column, with one exception: row 24, the one with the doubtful date. Its printed f lies 0.011 from the wave if the date is right, and 0.002 if the day was the 16th.

Where the small differences come from can be said. Where the wave is steep, in spring and in autumn, a quarter of a day moves f by 0.004, and the letter does not give the hour of a measurement. Rows 14 and 62 are such nights.

**Check.** The sign needs no calculator. In row 21, u − 34.78° is close to 270°, where the sine is −1: f must be close to −0.9126 · 0.9833. In row 14 it is close to 180°: f must be close to 0.

**Answer:** 0.635, 0.009, −0.897, −0.663, 0.512, 0.928 and 0.503. His column has 0.635, 0.012, −0.897, −0.665, 0.514, 0.929 and 0.500.

</details>

**8.** The largest entry of the column is +0.929, on 30 June. The lowest is −0.897, on 30 and 31 December. A sine wave goes as far down as up.

- (a) What makes the top larger than the bottom?
- (b) Test your answer with numbers. The Earth is farthest from the Sun early in July, at R = 1.0167, and nearest early in January, at R = 0.9833.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The factor R. The step of the star is the Earth's distance from the Sun, seen from the star. When the Earth is farther from the Sun, the step is larger. The wave of problem 6 has the amplitude 0.9126 R, and R is not the same in summer as in winter.

(b) At the top $$0.9126 \cdot 1.0167 = 0.928$$, and at the bottom $$0.9126 \cdot 0.9833 = 0.897$$. The table has 0.929 and 0.897.

As a ratio: $$\tfrac{0.929}{0.897} = 1.036$$ in his column, and $$\tfrac{1.0167}{0.9833} = 1.034$$ for the Earth.

The orbit of the Earth is very nearly a circle. But the Sun does not stand at its centre. It stands in one focus of the ellipse, a little to the side, and so the distance changes by 1.7% to either side of its mean. The second decimal of Bessel's column shows it. There is a coincidence in it too. The wave for star a has its top and its bottom within a few days of the dates on which the Earth is farthest and nearest. For another neighbour the top would fall in another month, and the two ends of the wave would differ less.

**Check.** Halfway between, R is 1 and the amplitude is 0.9126. The mean of his two extremes is $$\tfrac{0.929 + 0.897}{2} = 0.913$$.

**Answer:** (a) The Earth's distance from the Sun, which is a factor of the wave. (b) 0.928 and 0.897 by the wave, against his 0.929 and 0.897.

</details>

## Part 5: Getting the wave out by hand

Now the model has no secrets. D₀ and c make a straight line in time. On top of it rides p times a wave that is known for every night. If p is 0, the measures scatter about the line and do not care about the season. If p is not 0, they lie above the line in summer and below it in winter.

Bessel looked for just that. He printed, for every night, the error that is left when the parallax is left out:

> I have also added a third column, which contains the errors that arise when we assume the parallaxes α″ and β″ in the first formula as vanishing. This column also shews immediately what differences were still to be explained by the annual parallax. It shews, in fact, that these differences are commonly positive or negative, according as the coefficient of the annual parallax, which the foregoing tables give, is positive or negative.

His "commonly" can be counted. On 60 of the 85 nights the coefficient is larger than 0.3 in size, and on 57 of those 60 the error of his third column has the sign of the coefficient. That count is made for this page from his table.

{% include figure.html name="lab6-measures" caption="The 85 distances of the table, each less 461″, at their dates. The curve is the model with Bessel's three numbers. The two groups of eight nights that problem 9 uses are drawn as rings." %}

You can get the size of the wave with a pencil. Take a group of nights at the bottom of the wave and a group at the top.

| no. | date | D | f | | no. | date | D | f |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 19 | 1 Dec. | 461.321 | −0.779 | | 44 | 22 June | 461.658 | +0.919 |
| 20 | 30 Dec. | 461.233 | −0.897 | | 45 | 26 June | 461.886 | +0.926 |
| 21 | 31 Dec. | 461.306 | −0.897 | | 46 | 27 June | 461.940 | +0.928 |
| 22 | 8 Jan. | 461.168 | −0.886 | | 47 | 28 June | 462.111 | +0.928 |
| 23 | 10 Jan. | 461.226 | −0.881 | | 48 | 29 June | 462.132 | +0.928 |
| 24 | 14 Jan. | 461.175 | −0.855 | | 49 | 30 June | 462.168 | +0.929 |
| 25 | 17 Jan. | 461.485 | −0.852 | | 50 | 1 July | 461.790 | +0.928 |
| 26 | 20 Jan. | 461.112 | −0.837 | | 51 | 8 July | 461.778 | +0.921 |

**9.** Use the sixteen nights.

- (a) Before any arithmetic: what do the two columns of distances show "by inspection"?
- (b) Find the mean of D and the mean of f for the winter group and for the summer group.
- (c) Suppose first that c is 0. Then the model says that the two means of D differ by p times the difference of the two means of f. Find p.
- (d) The mean of t is 0.014 for the winter group and 0.493 for the summer group. Put Bessel's c = −0.0543 into the model and find p again.
- (e) Bessel's result from all 85 nights is p = 0.3690 with a mean error of 0.0283. Is yours in agreement with it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Every summer night lies above every winter night. The largest winter distance is 461.485 and the smallest summer distance is 461.658. If the season meant nothing, sixteen nights would not sort themselves like that.

(b) Add the parts after 461.

Winter: 0.321 + 0.233 + 0.306 + 0.168 + 0.226 + 0.175 + 0.485 + 0.112 = 2.026, so the mean of D is 461 + 0.2533. The eight values of f add up to −6.884, with the mean −0.8605.

Summer: 0.658 + 0.886 + 0.940 + 1.111 + 1.132 + 1.168 + 0.790 + 0.778 = 7.463, so the mean of D is 461 + 0.9329. The eight values of f add up to 7.407, with the mean 0.9259.

(c) Write the model for the two means and subtract. D₀ drops out:

$$\begin{aligned} & 0.9329 - 0.2533 = p\,\bigl(0.9259 - (-0.8605)\bigr) \\[4pt] & \text{so}\quad p = \frac{0.6796}{1.7864} = 0.380 \end{aligned}$$

(d) Now the term c t stays. The two groups lie 0.493 − 0.014 = 0.479 years apart, and in that time the drift that was left in the table changes D by −0.0543 · 0.479 = −0.0260.

$$\begin{aligned} &0.6796 = -0.0260 + 1.7864\,p \\[4pt] &\text{so}\quad p = \frac{0.7056}{1.7864} = 0.395 \end{aligned}$$

(e) Bessel has 0.3690 ± 0.0283. Sixteen nights give 0.380 or 0.395, and both lie within one mean error of his value.

How sure is the answer from sixteen nights? Stage 14 has two rules for it, used here as facts. The mean of 8 nights is uncertain by one night's error divided by $$\sqrt 8$$, and the error of a difference of two independent values is the root of the sum of the squares of their errors. With 0.1327 for one night:

$$\begin{aligned} \text{one group:}\quad & \frac{0.1327}{\sqrt 8} = 0.0469 \\[4pt] \text{the difference:}\quad & \sqrt{0.0469^2 + 0.0469^2} = 0.0663 \\[4pt] \text{so for } p\text{:}\quad & \frac{0.0663}{1.7864} = 0.037 \end{aligned}$$

So the pencil gives p = 0.395 ± 0.037 from sixteen nights, if Bessel's c is taken as known, and all 85 nights give 0.369 ± 0.028. Sixteen nights at the two ends of the wave tell about as much about p as the other 69 together, because there the coefficient is largest in size. That is why the pencil gets so far. The other nights are needed all the same. They sharpen p, and they alone can give the two numbers that the pencil had to borrow or to cancel, D₀ and c.

Compare (c) with (d) for that. The answer moved by 0.015 when c was put in. Bessel's own mean error for c is 0.0398, nearly as large as c itself, so the drift that is left in the table is not well known, and p feels it. This is why he measured for more than a year. A second August lets the drift be told apart from the wave, because a year later the wave is back where it was and the drift is not.

**Check.** Put p = 0.395 and c = −0.0543 back. From winter to summer the wave adds $$0.395 \cdot 1.7864 = 0.7056$$ and the drift takes away 0.0260. That leaves 0.6796, which is the difference of the two means.

**Answer:** (a) All eight summer distances are larger than all eight winter distances. (b) Winter: 461.2533 and −0.8605. Summer: 461.9329 and 0.9259. (c) p = 0.380. (d) p = 0.395. (e) Yes: both are within one mean error of 0.3690.

</details>

## Part 6: The result and its error

Bessel did not take two groups. He took all 85 nights and looked for the three numbers D₀, c and p that leave the smallest sum of squared errors. That is the method of least squares, the one that the [third lab](/math/functions/paper-lab/) met with one unknown. With three unknowns it leads to three linear equations in three unknowns, and their coefficients are sums over all the nights. He did this by hand, for 85 nights of star a and 98 of star b. The code at the end of this page does it in a blink and lands beside his numbers.

> If we consider this parallax as vanishing, the sum of the squares of the remaining differences of the eighty-five observations of the star a can be diminished only to 4·4487; that of the ninety-eight observations of the star b to 4·7108. If, however, we determine α″ and β″, so that the observations may be represented as exactly as possible, we can reduce these sums to 1·4448 and 2·4469. By this means we obtain the mean error of an observation of the star a = ±0″·1327, of the star b = ±0″·1605.

His results, in this page's letters:

| | star a | mean error | star b | mean error |
| --- | --- | --- | --- | --- |
| distance at the beginning of 1838 | 461.6094″ | | 706.2909″ | |
| correction c of the yearly change | −0.0543″ | 0.0398″ | +0.2426″ | 0.0434″ |
| parallax p | 0.3690″ | 0.0283″ | 0.2605″ | 0.0278″ |

**10.** Check the mean errors.

- (a) A mean error of one observation is the root of the sum of squares divided by a count. Try the counts 85, 84, 83 and 82 for star a. Which one did Bessel use, and what is it for star b?
- (b) Why that count?
- (c) By what factor does the parallax shrink the sum of squares for star a? Which share of the sum does the wave explain?
- (d) The final value, which problem 11 looks at, is 0.3136″ with a mean error of 0.0202″. Bessel calls that error "not 1/15 of its value". Check it.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\sqrt{\tfrac{1.4448}{85}} = 0.1304$$, then 0.1311 with 84, 0.1319 with 83, and with 82

$$\sqrt{\frac{1.4448}{82}} = \sqrt{0.017620} = 0.1327$$

He divided by 82, which is 85 − 3. For star b the count is 98 − 3 = 95, and $$\sqrt{\tfrac{2.4469}{95}} = \sqrt{0.025757} = 0.1605$$. Both agree with the letter to the last digit.

(b) Three numbers were fitted. With three numbers to choose, the model can be made to pass through any three nights exactly. Three nights alone would leave errors of zero and would say nothing about how good a night is. Only the nights beyond the first three test the model, and there are 82 of those. Each fitted number uses up one observation. [Lesson 2.1](/math/reading-and-reasoning/reading-a-formula-aloud/) left open why a sheet divides by n − 1 and not by n: there one number was fitted, the mean. Stage 14 makes the argument exact.

(c) $$\tfrac{4.4487}{1.4448} = 3.08$$. The sum falls to a third. The wave explains $$\tfrac{4.4487 - 1.4448}{4.4487} = 0.675$$ of it, about two thirds. One more number in the model, and two thirds of the scatter are gone.

(d) $$\tfrac{0.0202}{0.3136} = 0.0644$$, and $$\tfrac{1}{15} = 0.0667$$. The error is a little less than a fifteenth, as he says. Turned round, the parallax is 15.5 of its mean errors away from zero.

**Check.** The four roots must fall as the count grows, and they do: 0.1327, 0.1319, 0.1311, 0.1304.

**Answer:** (a) 82 for star a and 95 for star b, the number of nights less 3. (b) Three numbers were fitted, and each uses up one observation. (c) By 3.08. The wave explains 67.5% of the sum. (d) 0.0644, a little less than 1/15.

</details>

The two stars do not give the same parallax. Bessel sees it and does not hide it:

> The observations seem also to indicate, that the difference of the parallaxes of 61 and b is smaller than that of 61 and a; which must be the case, indeed, if b itself have a sensible parallax greater than a. The difference of the computed values of α″ and β″, in fact, exceeds the limits of the probable uncertainty of the observations; but it is to be observed that the probability of equal values of α″ and β″ is not so small that we should be inclined to consider the difference of the two as proved by the observations.

He then computes everything a second time, with one parallax for both stars:

> I have, therefore, deduced a second result from the observations, which rests on the supposition that the parallaxes of a and b are insensible; or that α″ and β″ are equal.

That second calculation gives 0.3136″ with the mean error 0.0202″.

**11.** Weigh the two stars against each other.

- (a) How far apart are the two values of p? Use the rule of problem 9 for the error of a difference, and say how many mean errors the difference is.
- (b) Read the first quotation again. Which two explanations does Bessel offer, and which does he choose?
- (c) Stage 14 has a rule for joining two independent values of one quantity: give each the weight 1 over the square of its mean error, and take the weighted mean. The mean error of the result is 1 over the root of the sum of the weights. Apply it, and compare with 0.3136 and 0.0202.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The difference is 0.3690 − 0.2605 = 0.1085. Its mean error is

$$\begin{aligned} &\sqrt{0.0283^2 + 0.0278^2} \\[4pt] &\quad = \sqrt{0.000801 + 0.000773} = \sqrt{0.001574} \\[4pt] &\quad = 0.0397 \end{aligned}$$

So the two values lie $$\tfrac{0.1085}{0.0397} = 2.7$$ mean errors apart.

(b) The first explanation is physical: star b may be so near that it has a parallax of its own, and the heliometer measures only the difference. The second is chance: the two values may be equal and the measures happen to fall this way. He says that the difference "exceeds the limits of the probable uncertainty", and still he will not call it "proved". He goes on with equal values, and he says that this is a supposition.

That is a careful sentence. A difference of 2.7 mean errors is rare by chance, about once in a hundred and fifty tries, as Stage 14 will show. It is also what one gets rather easily when an error is at work that is not chance. Part 8 comes back to this.

(c) The weights are $$\tfrac{1}{0.0283^2} = 1248.6$$ and $$\tfrac{1}{0.0278^2} = 1293.9$$, and their sum is 2542.5.

$$\begin{aligned} p &= \frac{1248.6 \cdot 0.3690 + 1293.9 \cdot 0.2605}{2542.5} \\[4pt] &= \frac{460.73 + 337.06}{2542.5} \\[4pt] &= 0.3138 \end{aligned}$$

Its mean error is $$\tfrac{1}{\sqrt{2542.5}} = 0.0198$$.

Bessel has 0.3136 ± 0.0202. The short rule lands within 0.0002 of his value and within 0.0004 of his error. It is not exactly his calculation. He fitted all 183 nights again with one p, and the other four numbers moved a little as well. His error is also a little larger, because it now carries the disagreement of the two stars.

**Check.** The two weights are nearly equal, so the result must lie near the plain mean, $$\tfrac{0.3690 + 0.2605}{2} = 0.31475$$, a little towards the value with the larger weight, 0.2605. It does.

**Answer:** (a) 0.1085 ± 0.0397, which is 2.7 mean errors. (b) A parallax of star b, or chance. He does not decide, and assumes equal values. (c) 0.3138 ± 0.0198, against his 0.3136 ± 0.0202.

</details>

## Part 7: What follows from the distance

With a distance, angles on the sky turn into lengths. Bessel draws two conclusions at once. The first is about the speed of the star:

> As the annual proper motion of α Cygni amounts to 5″·123 of a great circle, the relative motion of this star and the sun must be considerably more than sixteen semidiameters of the earth's orbit, and the star must have a constant aberration of more than 52″.

The print has "α Cygni" here. It means 61 Cygni. The same slip stands on the first page of the letter and again on page 156.

**12.** Turn the drift into a speed.

- (a) How many AU does the star move in a year? Why does Bessel say "more than"?
- (b) Give the speed in km/s, with 149.6 million km for 1 AU. Compare it with the Earth's speed on its orbit.
- (c) Aberration is the small angle by which a moving star is seen away from where it is: its speed across the line of sight divided by the speed of light, 299,792 km/s, in radians. Find it in arc seconds and compare with his "more than 52″".

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At the distance of the star, 1 AU is seen under 0.3136″. So 5.123″ is

$$\frac{5.123}{0.3136} = 16.34 \text{ AU a year}$$

A semidiameter of the Earth's orbit is 1 AU, so this is his "more than sixteen semidiameters". It is "more than" because the drift on the sky shows only the motion across the line of sight. Whatever the star does towards us or away from us comes on top and cannot be seen in a position.

(b) A year has 31,557,600 s.

$$\frac{16.34 \cdot 149.6 \cdot 10^{6}}{31\,557\,600} = 77.5 \text{ km/s}$$

The Earth goes round a circle of $$2\pi$$ AU in a year: $$\tfrac{2\pi \cdot 149.6 \cdot 10^{6}}{31\,557\,600} = 29.8$$ km/s. The star crosses our line of sight 2.6 times as fast as the Earth runs round the Sun.

(c) $$\tfrac{77.5}{299\,792} = 2.585 \cdot 10^{-4}$$ rad. One radian is 206,265″, so the angle is $$2.585 \cdot 10^{-4} \cdot 206\,265 = 53.3''$$.

His "more than 52″" does not quite say that. With Delambre's 493.2 s of problem 2, light runs $$\tfrac{31\,557\,600}{493.2} = 63\,985$$ AU in a year, and the angle becomes $$\tfrac{16.34}{63\,985} \cdot 206\,265 = 52.7''$$. With today's speed of light he would have written "more than 53″". So the 10·3 years and the 52″ point to the same value for the time of light.

The aberration is called constant because the star's motion does not change: the star is always seen 53″ behind where it is by now, and no measurement can show that.

**Check.** The Earth's own speed gives an aberration of $$\tfrac{29.8}{299\,792} \cdot 206\,265 = 20.5''$$, the well-known constant that Bessel had to remove from every night. The star's must be 2.6 times that: 2.6 · 20.5 = 53.3.

**Answer:** (a) 16.34 AU a year, a lower limit because only the motion across the line of sight shows. (b) 77.5 km/s, which is 2.6 times the Earth's 29.8 km/s. (c) 53.3″, or 52.7″ with the light time of his day.

</details>

The second conclusion is about the two stars of 61 Cygni themselves. They circle each other, and others had measured how the line between them turns. Bessel does not trust those measures far:

> I consider them sufficient only to shew that the annual angular motion is somewhere about ⅔ of a degree; and that the distance, at the beginning of this century, had a minimum of about 15″. We are enabled hence to conclude that the time of a revolution is more than 540 years, and that the semi-major axis of the orbit is seen under an angle of more than 15″. If, however, we proceed from these numbers, which are merely limits, we find the sum of the masses of both stars less than half the sun's mass. But this point, which is deserving of attention, cannot be established until the observations shall be sufficient to determine the elements accurately.

The tool is Kepler's third law, in the form that Newton gave it. If two bodies circle each other in T years on an orbit whose half long axis is a AU, the sum of their masses is $$\tfrac{a^3}{T^2}$$ times the mass of the Sun. The Earth is the test: a = 1 and T = 1 give 1. Take the law as given.

**13.** Follow him, and then look at the logic.

- (a) Where does 540 years come from?
- (b) How many AU is an angle of 15″ at the distance of the star?
- (c) Find the sum of the masses with these two numbers.
- (d) Both numbers are lower limits: T is "more than 540" and the angle is "more than 15″". Does it follow that the mass is "less than half the sun's mass"? Try T = 700 with 15″, and then T = 540 with 20″.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At ⅔ of a degree a year, a full turn takes $$\tfrac{360}{2/3} = 540$$ years.

(b) $$\tfrac{15}{0.3136} = 47.83$$ AU.

(c) $$47.83^3 = 109\,421$$ and $$540^2 = 291\,600$$, so the sum of the masses is

$$\frac{109\,421}{291\,600} = 0.375 \text{ Sun masses}$$

That is his "less than half".

(d) It does not follow. A longer T makes the mass smaller: with T = 700 it is $$\tfrac{109\,421}{490\,000} = 0.223$$. But a larger axis makes the mass larger, and it enters with the third power: 20″ is $$\tfrac{20}{0.3136} = 63.78$$ AU, and $$\tfrac{63.78^3}{291\,600} = \tfrac{259\,450}{291\,600} = 0.890$$.

To put a ceiling on a fraction you need a ceiling on the top and a floor under the bottom. Bessel has a floor under the bottom, T, and also only a floor under the top, a. The two limits pull in opposite directions, and nothing is bounded.

He nearly says so himself. The numbers "are merely limits", and the point "cannot be established" yet. But "less than half" stands in the letter, and it turned out wrong. Orbits fitted to the measures of two more centuries give about 700 years and about 87 AU, and then

$$\frac{87^3}{700^2} = \frac{658\,503}{490\,000} = 1.34 \text{ Sun masses}$$

The two stars together weigh a little more than the Sun.

**Check.** The law with the Earth's numbers gives 1. With Jupiter's, a = 5.20 AU and T = 11.86 years: $$\tfrac{5.20^3}{11.86^2} = \tfrac{140.6}{140.7} = 1.00$$. The Sun with Jupiter weighs as much as the Sun, to three digits.

**Answer:** (a) 360° divided by ⅔° a year. (b) 47.83 AU. (c) 0.375 Sun masses. (d) No. A larger T lowers the mass (0.223) and a larger axis raises it (0.890), so two lower limits bound nothing.

</details>

## Part 8: How right was he

Bessel ends the letter with the reason for all its detail:

> Had I merely communicated to you the result, I could not have expected that you would attribute to it that certainty which, according to my own judgment, it possesses.

Today the answer is known hundreds of times better than he could measure it. Mark Reid and Karl Menten went through his numbers again in 2020 ("The First Stellar Parallaxes Revisited", Astronomische Nachrichten). They quote the value of the Gaia satellite for 61 Cygni: 0.28615″, with an error of 0.00006″.

**14.** Measure Bessel against Gaia.

- (a) How far is the star by Gaia's value, in AU and in light years? A light year is 63,241 AU. By how many percent did Bessel put the star too near?
- (b) How many of his own mean errors lies each of his three values from the truth: 0.3136 ± 0.0202 for both stars, 0.3690 ± 0.0283 for star a, 0.2605 ± 0.0278 for star b?
- (c) In 1840, with the nights of a further year and more, Bessel gave a new value: 0.3483″ − 0.0533″ · k. The number k stands for an error in his correction for the temperature of the screw. He could not fix it and expected it to be small. Take k = 0. More nights should make a result better. Did they?
- (d) Which k makes the formula of 1840 give the true value?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac{206\,265}{0.28615} = 720\,828$$ AU, which is $$\tfrac{720\,828}{63\,241} = 11.40$$ light years. Bessel's 657,700 AU are 10.40 light years. His parallax is too large by the factor $$\tfrac{0.3136}{0.28615} = 1.096$$, so his distance is too small by nearly 9%.

(b) Divide the distance from the truth by the mean error.

$$\begin{aligned} \text{both stars:}\quad & \frac{0.3136 - 0.28615}{0.0202} = 1.36 \\[4pt] \text{star a:}\quad & \frac{0.3690 - 0.28615}{0.0283} = 2.93 \\[4pt] \text{star b:}\quad & \frac{0.2605 - 0.28615}{0.0278} = -0.92 \end{aligned}$$

The value he published is 1.4 of its mean errors too large. That is an ordinary miss: a result is off by more than one mean error about one time in three. Star b alone is within one mean error. Star a alone is nearly three mean errors off, which chance does about once in three hundred tries.

(c) $$\tfrac{0.3483}{0.28615} = 1.217$$. With k = 0 the later value is 22% too large, where the first was 10% too large. More nights made it worse.

A mean error says how much the nights scatter. It says nothing about an error that pushes every night of a season the same way, and more nights do not average such an error away. The screw of the heliometer changes with the temperature. Bessel knew that and corrected for it. But winter and summer are just the two seasons that the parallax compares, and a wave with a period of one year that comes from the instrument looks like a wave with a period of one year that comes from the star.

(d) The formula must give 0.28615:

$$k = \frac{0.3483 - 0.28615}{0.0533} = \frac{0.06215}{0.0533} = 1.17$$

Reid and Menten find the same 1.17, where Bessel had expected a small number. Their conclusion:

> Thus, in hindsight, it appears that temperature corrections were larger than Bessel anticipated, and this can explain his small overestimate of the parallax of 61 Cygni.

They also note that John Herschel, who translated the letter, was concerned about the temperature at the time.

So the disagreement of 2.7 mean errors between star a and star b in problem 11 was a warning, and Bessel was right not to explain it away. Most likely, neither of his two explanations was the true one. The neighbours' own parallaxes are 0.0024″ and 0.0020″ by Gaia, far too small to matter. And he found the right suspect himself within two years, and wrote it into his result as a letter k.

**Check.** In light years the two distances must stand in the same ratio as the parallaxes, turned round: $$\tfrac{11.40}{10.40} = 1.096$$.

**Answer:** (a) 720,828 AU or 11.40 light years. He put the star 9% too near. (b) 1.36, 2.93 and −0.92 mean errors. (c) No: 0.3483″ is 22% too large, because the error was not one of chance. (d) k = 1.17.

</details>

## Part 9: A sentence has no order

The second paper is from another world, and it needs the same lessons. Its abstract says what is new:

> We propose a new simple network architecture, the Transformer, based solely on attention mechanisms, dispensing with recurrence and convolutions entirely.

Earlier models for language read a sentence one word after the other, and so the order of the words was built into the reading. That is the "recurrence". The Transformer looks at all the words at once. For each word it mixes in the others, each with a weight, and the weights come from dot products:

> We compute the dot products of the query with all keys, divide each by √dk, and apply a softmax function to obtain the weights on the values.

The query and the keys are vectors made from the words. Softmax is a function that turns a list of numbers into positive weights that add up to 1. For this lab one fact is enough: a dot product of two vectors does not know where in the sentence the two words stood. Shuffle the words, and every word gets the same mix as before. "Dog bites man" and "man bites dog" are the same to such a model. The authors say so, and say what they do about it:

> Since our model contains no recurrence and no convolution, in order for the model to make use of the order of the sequence, we must inject some information about the relative or absolute position of the tokens in the sequence. To this end, we add "positional encodings" to the input embeddings at the bottoms of the encoder and decoder stacks. The positional encodings have the same dimension dmodel as the embeddings, so that the two can be summed.

An embedding is the vector of 512 numbers that stands for a token. So each position gets a vector of 512 numbers of its own, and that vector is added to the token's vector, component by component. The recipe for the position's vector follows:

> In this work, we use sine and cosine functions of different frequencies:

$$\begin{aligned} PE_{(pos,\,2i)} &= \sin\!\left(pos / 10000^{2i/d_{\text{model}}}\right) \\[4pt] PE_{(pos,\,2i+1)} &= \cos\!\left(pos / 10000^{2i/d_{\text{model}}}\right) \end{aligned}$$

> where pos is the position and i is the dimension. That is, each dimension of the positional encoding corresponds to a sinusoid.

Read it aloud, as in lesson 2.1. PE is a table of numbers. It has one row for each position and $$d_{\text{model}}$$ columns, numbered from 0. The columns come in pairs. Column 2i and column 2i + 1 hold the sine and the cosine of the same angle, and that angle is the position times a rate:

$$\omega_i = \frac{1}{10000^{2i/d_{\text{model}}}} \qquad\qquad \text{angle} = \omega_i \cdot pos$$

The paper calls i "the dimension". It numbers the pairs, and it runs from 0 to $$\tfrac{d_{\text{model}}}{2} - 1$$, which is 255 in the paper's model. The rate $$\omega_i$$ is an angular frequency in the sense of lesson 6.4, in radians for each step along the sentence.

A sine and a cosine of one angle are a point on the unit circle. With the sine first, the point is the tip of a clock hand in the plain sense. At position 0 the pair is (0, 1), and the hand points to twelve. With every step along the sentence the hand turns clockwise by $$\omega_i$$ radians. So the encoding of a position is a row of clocks, each with one hand, and every clock runs at its own speed.

This lab uses a toy with $$d_{\text{model}} = 8$$. It has four clocks, and its numbers can be done by hand. The paper's model has 512 columns and 256 clocks.

{% include figure.html name="lab6-hands" caption="The four clocks of the toy at position 10. The thin hand is position 0. The first hand has turned by 10 radians, which is more than one and a half turns. The last has turned by a hundredth of a radian." %}

**15.** Build the toy.

- (a) Find the four rates $$\omega_0$$ to $$\omega_3$$ for $$d_{\text{model}} = 8$$.
- (b) Write the encodings of positions 0, 1 and 10, to four decimals.
- (c) A calculator in degree mode gives 0.0175 for the first entry of position 1. Nothing in that number looks wrong. How does the formula say which unit is meant? The paper also states that the shortest wavelength of the encoding is 2π positions. Test both units against that.
- (d) Why not use the number pos itself as the encoding, in one extra column? Name one thing that the sines and cosines do better.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With $$d_{\text{model}} = 8$$ the exponent is $$\tfrac{2i}{8} = \tfrac{i}{4}$$, and $$10000^{1/4} = 10$$. So $$\omega_i = 10^{-i}$$: the rates are 1, 0.1, 0.01 and 0.001 radians a step. Each clock runs ten times slower than the one before.

(b) Position 0: every angle is 0, so every pair is (sin 0, cos 0) = (0, 1).

Position 1: the angles are 1, 0.1, 0.01 and 0.001 rad. Position 10: the angles are 10, 1, 0.1 and 0.01 rad.

| pos | pair 0 | pair 1 | pair 2 | pair 3 |
| --- | --- | --- | --- | --- |
| 0 | 0, 1 | 0, 1 | 0, 1 | 0, 1 |
| 1 | 0.8415, 0.5403 | 0.0998, 0.9950 | 0.0100, 1.0000 | 0.0010, 1.0000 |
| 10 | −0.5440, −0.8391 | 0.8415, 0.5403 | 0.0998, 0.9950 | 0.0100, 1.0000 |

Look along the diagonals. Pair 1 at position 10 is pair 0 at position 1, because 10 · 0.1 = 1. In this toy a slower clock shows at position 10 what the faster one showed at position 1.

(c) The formula has no degree sign, and an angle without a unit is in radians, as lesson 6.1 fixed. With degrees the fastest hand would need 360 positions for a full turn. The paper says that the shortest wavelength is 2π, about 6.28 positions. A hand that turns by 1 radian a step is back after 6.28 steps. One that turns by 1° is not.

(d) The number pos grows without limit. At position 1,000 it would be a thousand times larger than at position 1, and it would be added to a token's vector whose numbers stay in a fixed range. Every sine and cosine stays between −1 and 1, at every position. Parts 11 and 12 show two more things that a plain number cannot do.

**Check.** Each pair must lie on the unit circle. For pair 0 at position 10: $$0.5440^2 + 0.8391^2 = 0.2959 + 0.7041 = 1.0000$$.

**Answer:** (a) 1, 0.1, 0.01 and 0.001 rad a step. (b) See the table. (c) No unit means radians, and only then is the fastest hand back after 2π = 6.28 positions. (d) pos grows without limit, and the sines and cosines stay between −1 and 1.

</details>

## Part 10: Wavelengths

> The wavelengths form a geometric progression from 2π to 10000 · 2π.

A wavelength here is the number of positions after which a clock shows the same time again. For a model with 512 columns the paper says:

> The dimensionality of input and output is dmodel = 512

**16.** Test the sentence about the wavelengths.

- (a) Write the wavelength of clock i with the period formula of lesson 6.4.
- (b) Show that the wavelengths form a geometric progression, and find its ratio for $$d_{\text{model}} = 512$$. Use $$\ln 10000 = 9.2103$$.
- (c) Find the first and the last wavelength for $$d_{\text{model}} = 512$$. The last clock has i = 255. Compare with the sentence.
- (d) Do the same for the toy.
- (e) A sentence has 100 tokens. How far has the fastest clock of the paper's model turned at its end, and how far the slowest?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The hand is back when the angle has grown by 2π: $$\omega_i \cdot \lambda_i = 2\pi$$. So

$$\lambda_i = \frac{2\pi}{\omega_i} = 2\pi \cdot 10000^{2i/d_{\text{model}}}$$

(b) From one clock to the next, i grows by 1 and the exponent by $$\tfrac{2}{d_{\text{model}}}$$. So each wavelength is the one before times the fixed number $$10000^{2/d_{\text{model}}}$$. A fixed ratio is what makes a progression geometric. For 512 columns the ratio is

$$10000^{1/256} = e^{\,9.2103/256} = e^{\,0.035978} = 1.03663$$

Each clock takes 3.66% longer for a full turn than the one before.

(c) The first wavelength, for i = 0, is 2π = 6.283 positions. For the last, i = 255, the exponent is $$\tfrac{510}{512}$$, which is one step short of 1:

$$\begin{aligned} & 10000^{510/512} = \frac{10000}{1.03663} = 9646.6 \\[4pt] & \text{so}\quad \lambda_{255} = 2\pi \cdot 9646.6 = 60\,611 \end{aligned}$$

The sentence says "to 10000 · 2π", which is 62,832. That would be clock number 256, and the model has only the clocks 0 to 255. The sentence is right up to one step of the progression, which is 3.66%.

(d) The toy's wavelengths are 2π times 1, 10, 100 and 1,000: 6.283, 62.83, 628.3 and 6,283 positions. Its ratio is 10. The sentence would promise 62,832 for the last one, ten times too much. With four clocks the missing step is a factor of 10. With 256 clocks it is a few percent, and the sentence is a fair summary.

(e) The fastest clock turns by 1 radian a step: 100 radians, which is $$\tfrac{100}{6.283} = 15.9$$ turns. The slowest turns by $$\tfrac{1}{9646.6}$$ radian a step: 0.01037 radians in all, which is 0.59°.

A watch does the same with three hands. The second hand tells two moments apart that are close, and it repeats every minute. The hour hand does not repeat all morning, and it cannot tell two close moments apart. The 256 clocks are a watch with 256 hands, and the rates are spread evenly on a logarithmic scale between the fastest and the slowest, as on the log scales of [lesson 4.7](/math/exponentials-and-logarithms/log-scales/).

**Check.** 256 steps of the ratio must give the whole factor: $$1.03663^{256} = e^{\,256 \cdot 0.035978} = e^{\,9.2104} = 10\,000$$.

**Answer:** (a) $$\lambda_i = 2\pi \cdot 10000^{2i/d_{\text{model}}}$$. (b) The ratio is 1.03663. (c) From 6.283 to 60,611 positions, where the sentence says 62,832. (d) From 6.283 to 6,283, where the sentence would say 62,832. (e) 15.9 turns, and 0.59°.

</details>

## Part 11: Shifting is turning

Now the reason that the authors give for their choice:

> We chose this function because we hypothesized it would allow the model to easily learn to attend by relative positions, since for any fixed offset k, PEpos+k can be represented as a linear function of PEpos.

The sentence has two halves. The second half, after "since", is mathematics, and it can be proved. A linear function means here: every number in the encoding of position pos + k is a fixed multiple of one number of the encoding of pos plus a fixed multiple of another. Fixed means that the multipliers may depend on the offset k and on the clock. They may not depend on pos.

**17.** Prove the second half, one clock at a time.

- (a) Take one clock with the rate ω, and write s = sin(ω · pos) and c = cos(ω · pos) for its pair at position pos. Express the pair at position pos + k by s and c.
- (b) Test it on the fastest clock of the toy: go from position 1 to position 3. Use sin 1 = 0.84147, cos 1 = 0.54030, sin 2 = 0.90930 and cos 2 = −0.41615.
- (c) Say in one sentence what a shift by k does to a clock.
- (d) Would the sines alone do, without the cosines? Try to express sin(ω(pos + k)) by s alone, and look at the two angles ω · pos = 0.5 and ω · pos = π − 0.5.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The angle at pos + k is ω · pos + ω k. The angle sums of lesson 6.8 give

$$\begin{aligned} \sin(\omega\,pos + \omega k) &= s \cos \omega k + c \sin \omega k \\[4pt] \cos(\omega\,pos + \omega k) &= c \cos \omega k - s \sin \omega k \end{aligned}$$

Each new number is a multiple of s plus a multiple of c. The multipliers are cos ωk and sin ωk, with one minus sign. They hold k and the rate of the clock, and they do not hold pos. That is the linear function of the paper, and it is true for every clock, so it is true for the whole encoding.

(b) Here ω = 1, pos = 1 and k = 2, so s = 0.84147, c = 0.54030, cos ωk = −0.41615 and sin ωk = 0.90930.

$$\begin{aligned} \text{new sine:}\quad &0.84147 \cdot (-0.41615) \\[4pt] &\quad {} + 0.54030 \cdot 0.90930 \\[4pt] &= -0.35018 + 0.49129 \\[4pt] &= 0.1411 \\[4pt] \text{new cosine:}\quad &0.54030 \cdot (-0.41615) \\[4pt] &\quad {} - 0.84147 \cdot 0.90930 \\[4pt] &= -0.22485 - 0.76515 \\[4pt] &= -0.9900 \end{aligned}$$

The table of problem 15 can be extended by a calculator: sin 3 = 0.1411 and cos 3 = −0.9900.

(c) A shift by k turns the hand of each clock by the fixed angle ω k. The two lines of (a) are the turning rule of lesson 6.8, with which the photo editor turned its pixels. Here the point is the tip of a hand.

So a relative position, "three tokens further on", is the same operation wherever in the sentence it is applied: turn clock 0 by 3 radians, clock 1 by 3 ⁄ 1.03663 radians, and so on. That is what the authors hoped the model would find easy to learn.

(d) The first line of (a) needs c. From s alone you know only $$c = \pm\sqrt{1 - s^2}$$, and the sign is lost. The angles 0.5 and π − 0.5 have the same sine, 0.4794, and their cosines are 0.8776 and −0.8776. After a shift the two hands are at different places, and the sine alone could not have said which. It is the trap of lesson 6.6: a sine has two angles in every turn. The pair of a sine and a cosine is a point, and a point can be turned.

{% include figure.html name="lab6-turn" caption="The fastest clock of the toy. The hand at position 1 and the hand at position 3 are 2 radians apart. Any two positions that are two steps apart show the same turn on this clock." %}

**Check.** The new pair must again lie on the unit circle: $$0.1411^2 + 0.9900^2 = 0.0199 + 0.9801 = 1.0000$$.

**Answer:** (a) The new sine is s cos ωk + c sin ωk, and the new cosine is c cos ωk − s sin ωk. (b) 0.1411 and −0.9900, which are sin 3 and cos 3. (c) It turns each hand by the angle ω k. (d) No: the sine alone does not fix the hand, because two angles share it.

</details>

Stage 12 will write the four multipliers of one clock as a table of two rows and two columns and call it a rotation matrix. Stage 7 packs a pair into one complex number, and then the turn is a single multiplication.

## Part 12: What a dot product sees

The model compares vectors by their dot products. What does a dot product see of two positions?

**18.** Take two positions m and n, and call their offset k = m − n.

- (a) Work out the dot product of the two pairs of one clock, and then of the two whole encodings.
- (b) What is the length of an encoding? Give it for the toy and for the paper's model.
- (c) For the toy, find the dot product for the offsets 1, 2 and 3, and the angle between the two encodings.
- (d) The toy's dot products for the offsets 4 to 7 are 2.267, 3.160, 3.784 and 3.516. What happens at the offset 6, and why?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For one clock the dot product of the two pairs is

$$\begin{aligned} &\sin \omega m \,\sin \omega n + \cos \omega m \,\cos \omega n \\[4pt] &\quad = \cos(\omega m - \omega n) = \cos \omega k \end{aligned}$$

by the difference formula for the cosine in lesson 6.8. The dot product of the whole encodings is the sum over the clocks:

$$PE_m \cdot PE_n = \sum_i \cos \omega_i k$$

It holds only the offset k. Where in the sentence the two positions lie has dropped out.

(b) Put k = 0. Every cosine is 1, so the dot product of an encoding with itself is the number of clocks, $$\tfrac{d_{\text{model}}}{2}$$. The length is the root of that: $$\sqrt 4 = 2$$ for the toy and $$\sqrt{256} = 16$$ for the paper's model. Every position has the same length.

(c) The cosines of k, 0.1 k, 0.01 k and 0.001 k:

| k | clock 0 | clock 1 | clock 2 | clock 3 | sum | angle |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 0.5403 | 0.9950 | 1.0000 | 1.0000 | 3.535 | 27.9° |
| 2 | −0.4161 | 0.9801 | 0.9998 | 1.0000 | 2.564 | 50.1° |
| 3 | −0.9900 | 0.9553 | 0.9996 | 1.0000 | 1.965 | 60.6° |

For the angle, divide by the two lengths, 2 · 2 = 4, and take the arccosine: $$\arccos \tfrac{3.535}{4} = \arccos 0.884 = 27.9°$$, then $$\arccos 0.641 = 50.1°$$ and $$\arccos 0.491 = 60.6°$$.

Positions that are further apart point in more different directions. So far that is what one would want.

(d) At the offset 6 the dot product is back up at 3.784, higher than at the offset 1. The fastest clock has a wavelength of 6.28 positions. After six steps its hand is nearly back, cos 6 = 0.9602, and the three slow clocks have hardly moved. To the toy, a token six places away looks nearer than the token next door.

Four clocks are too few. In the paper's model the 256 clocks come round at 256 different offsets, and the bumps wash out. The table gives the dot product divided by 256, which is the cosine of the angle between the two encodings. It is computed for this page, and the code at the end prints it.

| offset | 1 | 2 | 3 | 5 | 10 | 20 | 50 | 100 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cosine | 0.9731 | 0.9052 | 0.8271 | 0.7406 | 0.6789 | 0.6155 | 0.5121 | 0.4373 |

It falls with every step up to the offset 43, and after that it goes on falling with small ripples.

{% include figure.html name="lab6-dot" caption="The dot product of two position encodings, as a share of its largest value, against the offset between the positions. Dots joined by a thin line: the toy with four clocks. Smooth curve: the paper's model with 256 clocks." %}

**Check.** At the offset 0 the sum must be the number of clocks: 1 + 1 + 1 + 1 = 4. And no sum can be larger than that, because no cosine is larger than 1.

**Answer:** (a) cos ωk for one clock, and the sum of cos ωᵢk over all clocks for the encodings. (b) The root of half the dimension: 2 and 16. (c) 3.535, 2.564 and 1.965, with the angles 27.9°, 50.1° and 60.6°. (d) The dot product rises again, to 3.784, because the fastest clock has nearly made a full turn.

</details>

## Part 13: Slow hands are rulers

The slow clocks hardly move over a sentence. Lesson 6.14 says what a sine does when its angle is small.

**19.** Use the small-angle rules.

- (a) The slowest clock of the toy has the rate 0.001. Up to which position is its sine within 1% of the angle itself? What does the sine column of that clock hold for all those positions?
- (b) The same question for the slowest clock of the paper's model, with the rate 1 ⁄ 9646.6.
- (c) How far apart are the encodings of two neighbouring positions in the toy? For one clock the distance of the two points is a chord. Find the square of the distance for each of the four clocks, add, and take the root.
- (d) In the paper's model the dot product of two neighbours is 256 · 0.97306. Use the law of cosines to find their distance, and compare it with the length of an encoding.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For a small angle x the sine falls short of x by the share $$\tfrac{x^2}{6}$$. That share is 1% when $$x^2 = 0.06$$, so x = 0.245. With x = 0.001 · pos that is position 245.

For the positions 0 to 245 the sine column of the slowest clock is 0.001 · pos, to within 1%. It holds the position itself, as a ruler would, in units of a thousandth. The cosine column next to it stays between 1 and $$1 - \tfrac{0.245^2}{2} = 0.970$$.

(b) x = 0.245 is reached at pos = 0.245 · 9646.6 = 2,363. For any sentence of ordinary length the slowest clock of the paper's model is a ruler.

(c) Two points on the unit circle that are the angle ω apart have the distance $$2 \sin \tfrac{\omega}{2}$$, the chord of lesson 6.14. Its square is $$4 \sin^2 \tfrac{\omega}{2} = 2 - 2\cos\omega$$, by the half-angle formula of lesson 6.8.

| clock | ω | 2 − 2 cos ω |
| --- | --- | --- |
| 0 | 1 | 0.9194 |
| 1 | 0.1 | 0.009992 |
| 2 | 0.01 | 0.0001 |
| 3 | 0.001 | 0.000001 |

The squares add, by Pythagoras in eight dimensions: 0.9194 + 0.009992 + 0.0001 + 0.000001 = 0.9295. The distance is $$\sqrt{0.9295} = 0.964$$.

The fastest clock alone gives $$\sqrt{0.9194} = 0.959$$. Nearly all of the distance between neighbours comes from the fastest clock. For the slow clocks the chord is the angle, so its square is ω²: 0.01, 0.0001 and 0.000001, which is what the table shows.

(d) The law of cosines in the form of lesson 6.12, with two sides of length 16 and the dot product between them:

$$\begin{aligned} \text{distance}^2 &= 256 + 256 - 2 \cdot 256 \cdot 0.97306 \\[4pt] &= 512 \cdot 0.02694 \\[4pt] &= 13.79 \end{aligned}$$

The distance is $$\sqrt{13.79} = 3.71$$, against a length of 16. Neighbours are close together, and still clearly apart: the angle between them is $$\arccos 0.97306 = 13.3°$$.

So the clocks share the work. The fast ones tell neighbours apart and repeat soon. The slow ones do not repeat and measure how far along the sentence a token is.

**Check.** At x = 0.245 the calculator gives sin 0.245 = 0.24256, and $$\tfrac{0.24256}{0.245} = 0.990$$: 1% short, as the rule said.

**Answer:** (a) Up to position 245, and the column holds 0.001 · pos. (b) Up to position 2,363. (c) 0.964, of which the fastest clock alone gives 0.959. (d) 3.71, against a length of 16.

</details>

## Part 14: What the experiment says

Problem 17 proved the second half of the authors' sentence. The first half is of another kind. Here it is again, with the sentences that close the section:

> We chose this function because we hypothesized it would allow the model to easily learn to attend by relative positions, since for any fixed offset k, PEpos+k can be represented as a linear function of PEpos.
>
> We also experimented with using learned positional embeddings [9] instead, and found that the two versions produced nearly identical results (see Table 3 row (E)). We chose the sinusoidal version because it may allow the model to extrapolate to sequence lengths longer than the ones encountered during training.

Learned positional embeddings are the plain alternative. Each position gets a vector of 512 free numbers, and training sets them, as it sets everything else in the model. The table of the paper has the comparison in one row. BLEU is a score for the quality of a translation, and higher is better. Perplexity measures how surprised the model is by the right next word, and lower is better. Both are measured on English-to-German translation.

| | perplexity | BLEU |
| --- | --- | --- |
| base model, with sines and cosines | 4.92 | 25.8 |
| row (E), "positional embedding instead of sinusoids" | 4.92 | 25.7 |

> In row (E) we replace our sinusoidal positional encoding with learned positional embeddings [9], and observe nearly identical results to the base model.

**20.** Sort what section 3.5 says.

- (a) The section makes three statements about the sines and cosines: a shift is a linear function, the model can easily learn to attend by relative positions, and the model can handle sentences longer than those it was trained on. Which words of the authors tell you how sure each one is?
- (b) What does row (E) test, and what is its result?
- (c) Which of the three statements does row (E) support?
- (d) By the paper's own evidence, what is left as a reason to choose the sines and cosines?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The first stands after "since" and "can be represented": it is stated as a fact, and problem 17 proved it. The second stands after "we hypothesized": it is a guess about what training will do. The third stands after "it may allow": it is a hope.

(b) Row (E) swaps the sines and cosines for learned vectors and measures the quality of the translation. Nothing changes that could be told from noise: the perplexity is 4.92 in both rows, and the score is 25.7 against 25.8.

(c) None of them. The first needs no experiment. For the second, the experiment would have to show that the model with sines learns to attend by relative position more easily, and what it shows is that a model without them translates just as well. For the third, the test would be sentences longer than any in training, and the paper reports no such test.

(d) Two practical points, and little else. The sines and cosines exist for every position, however far, and a learned table ends where the training sentences end. They also cost no free numbers. Whether the model makes use of the turning is left open by the paper.

That is not a fault of the paper. Its subject is the architecture, and this section is half a page of it. The authors mark the three statements with three different words, and a reader who keeps the words apart knows what was shown.

Set this beside Bessel. He had a difference of 2.7 mean errors and would not call it "proved". These authors had an idea that they liked and wrote "hypothesized" and "may". In both papers the careful words carry information.

**Check.** Count what the argument rests on: one identity from lesson 6.8, and one row of one table.

**Answer:** (a) "since … can be represented" marks a fact, "we hypothesized" a guess, and "may allow" a hope. (b) Whether learned positions translate worse: they do not, 25.7 against 25.8 with equal perplexity. (c) None. (d) They are defined for every position and need no training.

</details>

## What became of the two papers

Bessel's distance was the first that convinced. Two other astronomers were measuring parallaxes in the same years: Thomas Henderson for α Centauri, from observations made at the Cape, and Wilhelm von Struve for Vega. Struve's story repeats Part 8. His first value for Vega, in 1837, was 0.125″. With more nights he changed it to 0.261″. The value of today is 0.130″. Reid and Menten go through all three cases.

The distance of problem 1(b), 206,265 AU, became the astronomers' unit of length. It is the parsec: the distance at which the parallax is one arc second. 61 Cygni stands at $$\tfrac{1}{0.28615} = 3.49$$ parsecs.

The method has not changed. The Gaia satellite has measured the parallaxes of more than a billion stars, and for each of them it fits what Bessel fitted: a place, a steady drift, and a yearly wave whose shape is known from the place of the star and whose size is the parallax. The fit is by least squares. The difference is in the size of one night's error and in the number of nights.

The second paper changed its field within a few years. The Transformer is the architecture of today's large language models. The sines and cosines of section 3.5 did not stay the standard, and the paper's own row (E) had said why they need not: learned positions do as well. Many later models used those.

The idea of Part 11 had a second life. In 2021 Jianlin Su and co-authors proposed, in "RoFormer: Enhanced Transformer with Rotary Position Embedding", not to add a row of clocks to a token's vector at all. They turn the numbers of its query and of its key, pair by pair, by the angle $$\omega_i \cdot pos$$. Then the dot product of a query and a key still depends on the two tokens, but of their positions it sees only the offset, as in problem 18, and the model does not have to learn it. The [Stage 7 lab](/math/complex-numbers/paper-lab/) reads that paper. By then a pair of numbers is one complex number, and a turn is a multiplication.

## What to take from this lab

- **A place can be an angle.** The Earth's place on its orbit is the angle u, and a token's place in a sentence is 256 angles. Once a place is an angle, everything this stage knows about sines and cosines applies to it.
- **A sine plus a cosine of the same angle is one wave.** A whole column of Bessel's table is $$0.9126\,R \sin(u - 34.78°)$$. The amplitude and the phase hold the geometry: how the ellipse is seen, and where the neighbour stands.
- **A component is a dot product.** The heliometer feels the part of the star's step that points along the line to star a. Two rates of change along two directions gave the star's whole motion. The dot product of two encodings is a sum of cosines of the offset.
- **Take out what you know before you look for what you do not.** The drift was fourteen times the wave. The wave could only be seen in a table from which the drift had been removed.
- **A wave and a slope can look alike.** Over half a year a sine falls like a straight line. Only a full period tells the two apart, and so Bessel measured for more than a year.
- **A mean error measures scatter.** It says nothing about an error that pushes a whole season one way. More nights made Bessel's value worse, and Struve's too. A disagreement between two independent results, such as star a against star b, is the place where such an error shows.
- **Two lower limits do not bound a fraction.** For a ceiling on a quotient you need a ceiling on the top and a floor under the bottom.
- **Shifting is turning.** Adding k to an angle turns a point on a circle by a fixed amount, and the angle sums write the turn as fixed multiples of the old sine and cosine. The sine alone could not be turned, because it does not fix the point.
- **Small angles turn clocks into rulers.** A hand that has turned by less than a quarter of a radian shows its angle in its sine, to 1%.
- **Read the words around a claim.** "Proved", "the probability is not so small", "we hypothesized", "may allow": the authors of both papers say how sure they are, and it pays to hear it.

## Read the original

Bessel's letter is in volume 4 of the Monthly Notices of the Royal Astronomical Society, in the number of 9 November 1838, on pages 152 to 161. Libraries have scanned the volume, and it is free to read. It is ten pages, and you have now worked through its argument from end to end.

The first two pages tell how the attempt began and how the heliometer measures. Then come the tables of the measures, as in Part 3, with 85 rows for star a and 98 for star b. Page 157 has the results of Part 6. From page 158 on, the letter lists three errors for every night: column I from the first calculation, column II from the calculation with one parallax for both stars, and column III with the parallax left out. Run your eye down column III next to the dates. It is negative through the winter and positive through the summer, and that is the discovery in one column. The last two pages have the conclusions of Part 7.

Three slips of the print are worth knowing before you start: "1835" for 1838 where the letters are defined, "α Cygni" for 61 Cygni in three places, and the date of row 24 of star a.

"Attention Is All You Need" is free to read on arXiv, as number 1706.03762. Section 3.5 is half a page, and you have read every sentence of it. Sections 3.1 to 3.4 describe the attention itself. They need the matrices of Stage 12 and a function called softmax, and they are worth a first try now, because the dot product of lesson 6.12 is at their centre. One oddity of version 7: the abstract and Table 2 give a score of 41.8 for English-to-French, and section 6.1 gives 41.0.

Reid and Menten, "The First Stellar Parallaxes Revisited", Astronomische Nachrichten, 2020, is also free on arXiv, as number 2009.11913. After this lab you can read all of its section on Bessel.

## In code

Optional. Nothing later depends on it.

The program holds all 85 nights of star a, as they stand in the letter. It fits the three numbers of the model by least squares and prints them beside Bessel's. Then it builds the position encodings of the paper for 512 columns and prints the dot products of problem 18, from two different starting positions.

```python
"""Bessel's 85 nights of star a, fitted again, and the clocks of a position."""
import math

# One night is three whole numbers, in thousandths: the distance less 461
# arc seconds, the time t in years from the start of 1838, the coefficient f.
NIGHTS = """
1050 -369  635   619 -367  624   693 -364  611   726 -342  513   940 -337  487
 912 -323  414   841 -312  363   597 -309  349   633 -304  321   779 -296  270
 502 -279  184   814 -271  138   591 -268  123   614 -249   12   760 -246   -3
 708 -208 -222   512 -175 -398   395 -107 -699   321  -83 -779   233   -3 -897
 306   -1 -897   168   23 -886   226   28 -881   175   44 -855   485   47 -852
 112   56 -837   491   88 -751   620   99 -715    48  113 -665   675  337  514
 880  340  529   811  345  553   686  361  623   915  372  661  1015  375  680
 813  380  701   902  386  721   840  389  730   978  392  740   879  416  817
1100  419  825   867  446  885   951  449  889   658  474  919   886  485  926
 940  488  928  1111  490  928  1132  493  928  1168  496  929   790  499  928
 778  518  921   927  524  917   631  534  910   851  543  892   973  575  825
 817  592  778   803  611  713   579  636  615   833  638  604   707  649  556
 770  652  543   812  660  500   822  674  432   691  679  405   911  685  377
 774  687  363   832  698  304   599  701  289   579  704  273   620  707  259
 748  709  244   552  712  229   443  715  214   519  720  183   695  723  168
 744  726  153   638  728  138   505  731  122   778  734  106   631  737   90
 540  739   75   515  742   59   675  745   43   684  748   27   436  750   16
"""


def nights():
    """The table as a list of (distance less 461, t, f)."""
    numbers = [int(word) / 1000 for word in NIGHTS.split()]
    return [tuple(numbers[i:i + 3]) for i in range(0, len(numbers), 3)]


def solve(matrix, right):
    """Solve a few linear equations by elimination."""
    size = len(right)
    table = [[*matrix[i], right[i]] for i in range(size)]
    for i in range(size):
        pivot = table[i][i]
        table[i] = [x / pivot for x in table[i]]
        for j in range(size):
            if j != i:
                factor = table[j][i]
                table[j] = [x - factor * y for x, y in zip(table[j], table[i])]
    return [row[size] for row in table]


def fit(data, parallax=True):
    """Least squares for D = D0 + c t + p f. Without parallax: D = D0 + c t."""
    terms = [(1.0, t, f) if parallax else (1.0, t) for _, t, f in data]
    size = len(terms[0])
    matrix = [[sum(row[i] * row[j] for row in terms) for j in range(size)]
              for i in range(size)]
    right = [sum(row[i] * night[0] for row, night in zip(terms, data))
             for i in range(size)]
    found = solve(matrix, right)
    left_over = [night[0] - sum(x * y for x, y in zip(found, row))
                 for row, night in zip(terms, data)]
    return found, sum(e * e for e in left_over)


def encoding(pos, size):
    """The paper's position encoding: a sine and a cosine for each clock."""
    out = []
    for i in range(size // 2):
        angle = pos / 10000 ** (2 * i / size)
        out += [math.sin(angle), math.cos(angle)]
    return out


def dot(a, b):
    """Dot product of two lists of the same length."""
    return sum(x * y for x, y in zip(a, b))


if __name__ == "__main__":
    data = nights()
    (d0, c, p), squares = fit(data)
    error = math.sqrt(squares / (len(data) - 3))
    print(f"Star a, {len(data)} nights")
    print(f"  D0 = {461 + d0:.4f}   c = {c:+.4f}   p = {p:.4f}")
    print(f"  sum of squares {squares:.4f}   mean error of a night {error:.4f}")
    print("  the letter has 461.6094, -0.0543, 0.3690, 1.4448 and 0.1327")
    print()
    print("Positions with 512 columns: dot product / 256")
    print("  offset   from position 7   from position 300")
    for k in (1, 2, 3, 5, 10, 20, 50, 100):
        near = dot(encoding(7, 512), encoding(7 + k, 512)) / 256
        far = dot(encoding(300, 512), encoding(300 + k, 512)) / 256
        print(f"  {k:6d}   {near:15.4f}   {far:17.4f}")
```

```text
Star a, 85 nights
  D0 = 461.6091   c = -0.0539   p = 0.3687
  sum of squares 1.4435   mean error of a night 0.1327
  the letter has 461.6094, -0.0543, 0.3690, 1.4448 and 0.1327

Positions with 512 columns: dot product / 256
  offset   from position 7   from position 300
       1            0.9731              0.9731
       2            0.9052              0.9052
       3            0.8271              0.8271
       5            0.7406              0.7406
      10            0.6789              0.6789
      20            0.6155              0.6155
      50            0.5121              0.5121
     100            0.4373              0.4373
```

Read three things from this.

The fit lands on Bessel's numbers to three decimals: 0.3687 against his 0.3690 for the parallax, and the same mean error of a night to all four decimals. He did by hand, for 85 nights and three unknowns, what the function `fit` does. Reid and Menten fitted the table again as well, and they write:

> Clearly Bessel was able to perform the extremely laborious calculations for a least-squares fit of ∼100 measurements manually without error.

The table of 85 rows on this page was typed from the scan of the letter, and the fit is also a test of the typing. One digit of row 53 is hard to read in the scan, 461.631 or 461.681. Bessel's own column of errors settles it: only 461.631 gives his error for that night.

The two columns of dot products are equal to the last digit. The first pair of positions starts at 7 and the second at 300. Only the offset counts, as problem 18 proved, and here it is for 256 clocks.

**Your turn.** Two fits, both with the function `fit`. First fit all 85 nights without the parallax term and print the sum of squares. Bessel gives 4·4487. Then fit the full model to the first 29 nights only, which end on 10 February 1838. Bessel could have written his letter then. What would he have found?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
if __name__ == "__main__":
    data = nights()
    (d0, c), squares = fit(data, parallax=False)
    print("No parallax, 85 nights")
    print(f"  D0 = {461 + d0:.4f}   c = {c:+.4f}")
    print(f"  sum of squares {squares:.4f}")
    first = data[:29]
    (d0, c, p), squares = fit(first)
    error = math.sqrt(squares / (len(first) - 3))
    print("With parallax, the first 29 nights only")
    print(f"  D0 = {461 + d0:.4f}   c = {c:+.4f}   p = {p:.4f}")
    print(f"  mean error of a night {error:.4f}")
```

```text
No parallax, 85 nights
  D0 = 461.6607   c = +0.1125
  sum of squares 4.4432
With parallax, the first 29 nights only
  D0 = 461.5455   c = -0.3290   p = 0.2831
  mean error of a night 0.1544
```

Without the parallax the sum of squares is 4.4432, against Bessel's 4·4487. With it the sum was 1.4435, so the wave takes away two thirds, as in problem 10.

The first 29 nights give a parallax of 0.283″ and a drift correction of −0.329″ a year, six times the −0.054 of the full table. Neither number can be trusted. From August to February the coefficient f falls from +0.635 to −0.897 and has only just turned. Over that half year it runs nearly in step with the time t, and the fit cannot tell a star that swings from a star whose drift was taken out a little wrong. It can trade one for the other. Worked out in the same way as Bessel's 0.0283, the mean error of this parallax is 0.165″, more than half of the value itself. In February 1838 there was nothing to announce.

That the 0.283″ lies close to the true 0.286″ is luck, and its mean error says so.

By October the wave had gone up through the spring, over its top on 30 June, and down again to where it had been a year before. A drift cannot do that. So the letter is dated 23 October.

</details>
