---
title: "Paper Lab 12: Linear Algebra. Legendre 1805, Eigenfaces 1991 and PageRank 1998"
description: "Three tables of numbers that changed something. In 1805 Adrien-Marie Legendre asked five towns between Dunkirk and Barcelona for the shape of the Earth and gave least squares its name. In 1991 Matthew Turk and Alex Pentland recognised faces with the eigenvectors of a matrix that was too large to write down. In 1998 four people at Stanford ranked the whole Web with one eigenvector. You repeat all three by hand, on numbers small enough for paper, and find what the authors did not say, a sign that turns the Earth into a lemon, eigenfaces with the wrong length, and a printed program that falls into its own trap."
kind: practice
level: Beginner
time: 10 h
math: true
prereqs:
  - /math/linear-algebra/mixed-practice/
next:
  - /math/multivariable-calculus/functions-of-several-variables/
---

Three papers, three centuries, and each of them is one matrix.

Legendre has four measured pieces of a line through France and wants two numbers that fit them all. There are none. So he looks for the two numbers that contradict the measurements least. Turk and Pentland have sixteen photographs and want to know in which few ways faces differ. Page, Brin, Motwani and Winograd have the links between millions of web pages and want to know which pages matter.

Behind the three questions stand three ideas of this stage: the foot of the right angle ([lesson 12.13](/math/linear-algebra/orthogonality-and-least-squares/)), the axes of a cloud of points ([lesson 12.15](/math/linear-algebra/the-singular-value-decomposition/)), and the state in which a chain comes to rest ([lesson 12.12](/math/linear-algebra/diagonalisation-and-matrix-powers/)).

It is also a lab about a danger. In each of the three papers the matrix gives an answer that is *exactly* right, and it is the answer to a slightly different question. The best ellipse is not the shape of the Earth. The direction in which photographs differ most is often the lamp. And the page that collects most rank may be a trap. *A matrix answers the question that you have put into it. Whether that was your question, it can't tell you.*

The three papers do not need each other. Legendre is Parts 1 to 4, the faces are Parts 5 to 8, the Web is Parts 9 to 12. Take one or two sittings for each. You need a pocket calculator with sine, cosine and logarithm.

## The papers

- Adrien-Marie Legendre, "Sur la Méthode des moindres quarrés", appendix to *Nouvelles méthodes pour la détermination des orbites des comètes*, Paris 1805, pages 72 to 80. In English: "On the method of least squares".
- Matthew Turk and Alex Pentland, "Eigenfaces for Recognition", Journal of Cognitive Neuroscience, volume 3, number 1, 1991, pages 71 to 86.
- Lawrence Page, Sergey Brin, Rajeev Motwani and Terry Winograd, "The PageRank Citation Ranking: Bringing Order to the Web", technical report of Stanford University. This lab uses the version that is dated January 29, 1998. It is mostly cited as report 1999-66, with the year 1999.

Legendre wrote in French. A sentence of his in quotation marks or in a quoted block is translated for this page from the print of 1805. Sentences from the two other papers are quoted word for word. The figures are drawn for this page.

You have met two of the three before. In [lesson 1.7](/math/algebra-refresher/systems-of-linear-equations/) you had to believe Legendre's two equations for a line, and in [lesson 5.1](/math/advanced-algebra/sum-and-product-notation/) you ranked three pages with the formula of another paper by Brin and Page. Now you see where the first come from, and what kind of thing the second is.

Three dictionaries, one for each paper. Legendre:

- **E, E′, E″, …** are errors, one for each measurement. (Not energies, and not a matrix.)
- **a, b, c, f** are known numbers, and they are different in each equation. **x, y, z** are the unknowns.
- **∫ab** is no integral. It is his sign for a sum over all measurements, ab + a′b′ + a″b″ + …. We write Σab.
- **L, L′** are latitudes, **S** is the length of a piece of the line, **D** the length of one degree in the middle, at 45°. **α** says how flat the Earth is.

Turk and Pentland:

- **Γ** is a photograph, written as one long column of grey values. **Ψ** is the average photograph, **Φ** = Γ − Ψ what is special about one of them.
- **M** is the number of photographs, **N²** the number of pixels in each.
- **u** is an eigenface, **ω** the amount of it in a photograph. **v** is an eigenvector of the small matrix, **μ** its eigenvalue.

Page and the others:

- **R(u)** is the rank of the page u, **N** with a small u the number of links on it.
- **B** with a small u is the set of pages that link *to* u, the "backlinks".
- **c** is a factor that keeps the total constant, **E** a "source of rank".

## The question

*Which numbers should you believe when the measurements contradict each other?* That was Legendre's question, and everybody who measures has it. Before 1805 people chose some of the measurements and calculated with those, or they took averages in clever groups, or they made the largest error as small as possible. There were several rules, and none that everybody could agree on.

*What makes one face different from another?* You could say: the nose, the eyes, the distance between them. Turk and Pentland refuse to say it. They let the photographs themselves decide what matters.

*Which of ten thousand pages about my word should I read first?* You could count how many others point to a page. But who are the others? A page is important when important pages point to it. That sounds like going round in a circle. It is an eigenvector.

## Part 1: The rule of 1805

This is how the appendix begins. In most questions in which measurements are to give a result, one is led to a system of equations of the form

$$E = a + bx + cy + fz + \text{etc.}$$

with as many equations as measurements. The unknowns should be chosen so that every E becomes zero or very small. With as many equations as unknowns, no problem. But mostly there are more equations. "In this situation", he writes, "there is necessarily something arbitrary in the distribution of the errors". Then comes the proposal:

> Of all the principles that can be proposed for this purpose, I think there is none more general, more exact, or easier to apply than the one which we have used in the preceding researches, and which consists in making the sum of the squares of the errors a minimum. By this means a kind of equilibrium is established among the errors, which prevents the extremes from prevailing and is very well suited to make known the state of the system that is nearest to the truth.

And the recipe takes him a few lines. If one looks for the minimum "by letting x alone vary", one gets the equation

$$\begin{aligned} 0 = {} & \sum ab + x\sum b^2 \\[4pt] & + y\sum bc + z\sum bf + \text{etc.} \end{aligned}$$

and one more of this kind for every other unknown.

**1.** Fill in what he leaves out.

- (a) Hold all unknowns still except x. In each equation put everything without x into one letter: E = r + bx. Write the sum of the squares as a parabola in x and find its lowest point. Show that this is his equation.
- (b) Write the condition with the errors themselves. What does it say about two arrows?
- (c) He lets *each* unknown vary alone. So you know: from the point that he finds you can't go down in the direction of x, nor of y, nor of z. Could it still go down *diagonally*? Change all unknowns at once, by δx, δy, δz, and find out.
- (d) For the case in which all errors can be made zero he says: change x, y, z by δx, δy, δz, and E², "which was zero, will become by this variation (aδx + bδy + cδz, etc.)²". There is a slip in these letters, and it stands in the print of 1805. Find it.
- (e) When do his equations have more than one solution?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (r + bx)² = r² + 2brx + b²x². Added over all equations:

$$\sum r^2 + 2x\sum br + x^2\sum b^2$$

This is a parabola that opens upwards, and its lowest point is at x = −Σbr/Σb² (lesson 1.8). So Σbr + xΣb² = 0. Now put back what r was, r = a + cy + fz: then Σbr = Σab + yΣbc + zΣbf. That is his equation.

(b) Σbr + xΣb² is the same as Σb(r + bx), and so

$$\sum bE = 0$$

Write all the errors into one arrow and all the numbers b into another. The dot product is zero. *The arrow of the errors stands at a right angle to the column of x.* The next equation says the same about the column of y, and so on. You know this from lesson 12.13. He has found the foot of the right angle without speaking of an angle.

(c) Each error changes from E to E + e, with e = bδx + cδy + fδz. The new sum is

$$\sum E^2 + 2\sum Ee + \sum e^2$$

The middle sum is 2(δx ΣbE + δy ΣcE + δz ΣfE), and all three sums are zero. So the new sum is the old one plus Σe², and that can't be negative. In *no* direction does it go down. (In other landscapes three directions need not be enough. Think of a saddle (lesson 12.14), for example z = xy. Along both axes it is flat, and between them it goes down. A sum of squares has no saddles, and that makes the argument safe.)

(d) a is the number *without* an unknown. It does not move. The change of E is bδx + cδy + fδz. He, or the printer, has begun one letter too early.

(e) When there is a change with all e = 0 that is not zero itself. Then the columns b, c, f are linearly dependent, and you can add this change without paying for it (lesson 12.9).

**Check.** One unknown and two equations, E = −3 + x and E′ = −5 + x. Here b = 1 twice, and the equation is 0 = −8 + 2x, so x = 4. The errors are 1 and −1. Their dot product with (1, 1) is 0 ✓.

**Answer:** (a) The vertex x = −Σbr/Σb² is his equation. (b) ΣbE = 0, the errors stand at a right angle to the column. (c) No, the sum grows by Σe². (d) It must be bδx + cδy + fδz. (e) When the columns are linearly dependent.

</details>

He sees at once that something old is hidden in this. If a single quantity x has been measured several times, with the results a′, a″, a‴, …, his rule gives (a′ + a″ + a‴ + …)/n. "The rule by which one takes the mean between the results of different observations is only a very simple consequence of our general method." And if a point in space has been measured several times, the rule gives the centre of gravity of the results. It is the place "around which all the results furnished by experiment arrange themselves".

## Part 2: What a degree is

Now the application. It was the most expensive measurement of its time.

In 1792 the French government sent two astronomers, Jean-Baptiste Delambre and Pierre Méchain, to measure the line from Dunkirk through Paris to Barcelona. The new unit of length was to be the ten-millionth part of the way from the pole to the equator. It took them seven years, through a revolution and a war. They measured the line in triangles, from church tower to church tower. And at five places they measured the latitude, from the height of stars.

One *degree* of the line is the way on which the pole star climbs by one degree. Or, without a star: the way on which the plumb line turns by one degree. On a ball every degree has the same length. But the Earth is flattened, and near the poles the ground is less curved. *Where the ground is flatter, you have to walk further until the plumb line has turned by one degree.* So the degrees get longer towards the north.

{% include figure.html name="lab12-earth" caption="A quarter of a globe that is far too flat, with a plumb line at every ten degrees. Between two marks the plumb line turns by ten degrees each time. The pieces near the pole are longer than those near the equator." %}

If the axes of the ellipse are in the ratio 1 to 1 + α, with a small α, then the length of a degree at the latitude φ is very nearly

$$D\left(1 - \tfrac32\,\alpha\cos 2\varphi\right)$$

Take this as given. (You could derive it from the ellipse of lesson 5.12.) From it follows the formula that he calls "known":

$$\begin{aligned} S = {} & D\,(L' - L) \\[4pt] & - \tfrac32\,\alpha D\cdot\frac{180}{\pi}\sin(L'-L)\cos(L'+L) \end{aligned}$$

**2.** Read it before you use it.

- (a) Add up the degrees from the latitude L to the latitude L′ with an integral, and find his formula. Where does the 180/π come from?
- (b) From swinging pendulums and from some observations in the sky people had found α = 1/320. How much longer than D is a degree at the pole then? How much shorter at the equator? One D is about 111 kilometres.
- (c) At which latitude can you measure as well as you like and learn *nothing* about α?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The latitude is counted in degrees, and each degree brings its own length. So

$$S = \int_L^{L'} D\left(1 - \tfrac32\,\alpha\cos2\varphi\right)d\varphi$$

The first part is D(L′ − L). For the second you need an antiderivative of cos 2φ. If φ were an angle in radians, it would be ½ sin 2φ. In degrees every radian counts 180/π times, so it is (180/π) · ½ sin 2φ. Between the limits:

$$\frac{180}{\pi}\cdot\tfrac12\left(\sin2L' - \sin2L\right)$$

And ½(sin 2L′ − sin 2L) = sin(L′ − L) cos(L′ + L). Write 2L′ = (L′ + L) + (L′ − L) and 2L = (L′ + L) − (L′ − L) and expand both sines (lesson 6.8). Two terms cancel and two are equal.

(b) At the pole cos 2φ = cos 180° = −1, and the degree is longer by the share 3/2 · 1/320 = 0.0047. Of 111 kilometres that is 520 metres. At the equator cos 0° = 1, and it is shorter by as much.

(c) At 45°. There cos 90° = 0, and α drops out. That is why D is called the degree of the middle.

**Check.** L = 0° and L′ = 90°: sin 90° · cos 90° = 0, so S = 90D. The short degrees in the south and the long ones in the north make up for each other ✓.

**Answer:** (a) The integral of the lengths; 180/π turns radians into degrees. (b) 520 metres longer, 520 metres shorter. (c) At 45°.

</details>

Here is all that he has. The lengths are in *modules*, that is in measuring rods of two toises, almost four metres.

| place | latitude | arc to the next |
| --- | --- | ---: |
| Dunkirk | 51° 2′ 10.50″ | 62,472.59 |
| Panthéon | 48° 50′ 49.75″ | 76,145.74 |
| Evaux | 46° 10′ 42.50″ | 84,424.55 |
| Carcassonne | 43° 12′ 54.40″ | 52,749.48 |
| Montjuïc | 41° 21′ 44.80″ | |

(The Panthéon is the great dome of Paris, Evaux a small town in the middle of France. Montjuïc is the castle hill of Barcelona, and he writes Montjouy.)

**3.** Before you follow him, try the simple way. Divide the length of each arc by its degrees. You get four measured lengths of a degree. Plot them against cos(L + L′), and the formula says that they lie on a *line*.

- (a) Work out the length of a degree between Dunkirk and the Panthéon, and cos(L + L′).
- (b) The other three arcs have 28,533.1 with cos = −0.088, then 28,489.5 with 0.011, then 28,472.2 with 0.094. Do the degrees get longer towards the north? Is the difference as large as α = 1/320 says?
- (c) Fit the line y = p + qx with the equations of Problem 1. To keep the numbers small, let y be what a degree has more than 28,500.
- (d) What do p and q say about D and α?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) L′ − L = 2° 11′ 20.75″. That is 2 + 11/60 + 20.75/3600 = 2.189097 degrees. So a degree has 62,472.59/2.189097 = 28,538.1 modules. L + L′ = 99.883°, and its cosine is −0.172.

(b) Yes: 28,472, then 28,490, 28,533 and 28,538 from south to north. Between the first and the last the cosine changes by 0.266. With α = 1/320 the lengths should differ by 28,500 · 0.0047 · 0.266 = 36 modules. Measured are 66. That is almost double.

(c) The errors are E = −y + p + qx. The column of p is 1, 1, 1, 1, and the column of q is x.

| x | y | x² | xy |
| ---: | ---: | ---: | ---: |
| −0.172 | 38.1 | 0.029584 | −6.5532 |
| −0.088 | 33.1 | 0.007744 | −2.9128 |
| 0.011 | −10.5 | 0.000121 | −0.1155 |
| 0.094 | −27.8 | 0.008836 | −2.6132 |
| **−0.155** | **32.9** | **0.046285** | **−12.1947** |

So the two equations are

$$\begin{aligned} 4p - 0.155\,q &= 32.9 \\[4pt] -0.155\,p + 0.046285\,q &= -12.1947 \end{aligned}$$

The determinant is 4 · 0.046285 − 0.155² = 0.161115. Then q = (4 · (−12.1947) + 0.155 · 32.9)/0.161115 = −271.1, and p = (32.9 + 0.155 · (−271.1))/4 = −2.3.

(d) Divide his formula by L′ − L. For small angles (180/π) sin(L′ − L) is almost exactly L′ − L (lesson 6.14), so what remains is D − (3/2)αD · cos(L′ + L). That is a line in the cosine. So p + 28,500 is the degree in the middle, D = 28,497.7. And q = −(3/2)αD, so α = 271.1/(1.5 · 28,497.7) = 0.00634, or 1/158.

{% include figure.html name="lab12-degrees" caption="The four measured degrees over cos(L + L′), from Dunkirk (1) to Barcelona (4), with the best line. The dashed line has the slope that belongs to 1/320." %}

**Check.** At the four places the line gives 44.3, 21.6, −5.3 and −27.8. The errors E are 6.2, −11.5, 5.2 and 0.0, and their sum is almost 0 ✓.

**Answer:** (a) 28,538.1 modules, −0.172. (b) Yes, but almost twice as much: 66 against 36. (c) p = −2.3, q = −271.1. (d) D = 28,497.7 and α = 1/158.

</details>

So a schoolbook line gives an Earth that is twice as flat as the pendulum says. Is it a bad fit? Look at the picture again. The line lies well. But Legendre does not do it this way, and he has a good reason.

## Part 3: Who has made the mistake?

The line of Problem 3 takes the four *degrees* as the things that are uncertain. But nobody measured a degree. The lengths come from the triangles, and he takes them as good. What is uncertain is the latitude, five times, once for each place. Suppose the latitude of Paris is a little too large. Then the arc above Paris seems to have too few degrees and the arc below Paris too many. *One* error spoils two of the four points, in opposite directions. A line that treats the four points as strangers to each other knows nothing about this.

So he gives each of the five places its own error. E′, E″, E‴, $$E^{\text{iv}}$$ and $$E^{\text{v}}$$ are "the corrections to be added to the latitudes". And for D he writes

$$\frac1D = \frac{1 + C}{28{,}500}$$

with a very small number C, so that C and α are both small and the equations are linear in them:

$$\begin{aligned} & L' - L = \frac{S}{28{,}500} + C\cdot\frac{S}{28{,}500} \\[4pt] &\quad + \alpha\cdot\frac{270}{\pi}\sin(L'-L)\cos(L'+L) \end{aligned}$$

(For C he uses a letter that looks like a crooked β.) On the left the errors are added. All numbers are in degrees.

**4.** Set up the first equation yourself.

- (a) Put the arc from the Panthéon to Dunkirk into the formula, with the errors E′ for Dunkirk and E″ for the Panthéon. Find the three numbers in E′ − E″ = … + C(…) − α(…).
- (b) The three other arcs give the three lines below this list. Each contains the difference of two errors. Now he makes one of the errors, E‴, a new unknown. Why does he need that? Count equations and unknowns.
- (c) Write all five errors with the help of E‴.
- (d) The sum of the squares shall be as small as possible, first with respect to E‴. Which equation is that? What does it say about the five errors?

$$\begin{aligned} & E'' - E''' \\[2pt] &\quad = 0.003100 + 2.672\,C - 0.351\,\alpha \\[6pt] & E''' - E^{\text{iv}} \\[2pt] &\quad = -0.001096 + 2.962\,C + 0.047\,\alpha \\[6pt] & E^{\text{iv}} - E^{\text{v}} \\[2pt] &\quad = -0.001808 + 1.851\,C + 0.263\,\alpha \end{aligned}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) S/28,500 = 62,472.59/28,500 = 2.192021. The measured difference of the latitudes is 2.189097. For α: 270/π = 85.944, sin 2.1891° = 0.038198, cos 99.883° = −0.17164, and the product is −0.563. So

$$\begin{aligned} & 2.189097 + E' - E'' \\[4pt] &\quad = 2.192021 + 2.192\,C - 0.563\,\alpha \end{aligned}$$

$$E' - E'' = 0.002924 + 2.192\,C - 0.563\,\alpha$$

He has 0.002923. The last digit hangs on the rounding.

(b) He wants the sum of the *five* squares, and the four equations contain only differences. Whoever adds the same amount to all five latitudes changes nothing in the four equations. So the level of the errors is free, and somebody has to choose it. He lets the least squares choose. There are five errors and three unknowns, E‴, C and α.

(c) Go up from Evaux and down from Evaux:

$$\begin{aligned} E' &= E''' + 0.006023 + 4.864\,C - 0.914\,\alpha \\[4pt] E'' &= E''' + 0.003100 + 2.672\,C - 0.351\,\alpha \\[4pt] E''' &= E''' \\[4pt] E^{\text{iv}} &= E''' + 0.001096 - 2.962\,C - 0.047\,\alpha \\[4pt] E^{\text{v}} &= E''' + 0.002904 - 4.813\,C - 0.310\,\alpha \end{aligned}$$

(d) The column of E‴ is 1, 1, 1, 1, 1. A right angle to it means: *the five errors add up to zero.* So

$$0 = 5E''' + 0.013123 - 0.239\,C - 1.622\,\alpha$$

and E‴ = −0.002625 + 0.048 C + 0.324 α.

**Check.** 0.006023 = 0.002923 + 0.003100 ✓, and 4.864 = 2.192 + 2.672 ✓.

**Answer:** (a) 0.002923, 2.192, 0.563. (b) The four equations fix only differences; the common level is free. (c) As above. (d) The sum of all five errors is zero, E‴ = −0.002625 + 0.048 C + 0.324 α.

</details>

He puts E‴ into the five lines. Now each column has its own average taken away. You know this move from lesson 12.13: first take away the part along (1, 1, 1, 1, 1), then go on with the rest.

| error of | number | C | α |
| --- | ---: | ---: | ---: |
| Dunkirk | 0.003398 | 4.912 | −0.590 |
| Panthéon | 0.000475 | 2.720 | −0.027 |
| Evaux | −0.002625 | 0.048 | 0.324 |
| Carcassonne | −0.001529 | −2.914 | 0.277 |
| Montjuïc | 0.000279 | −4.765 | 0.014 |

**5.** Now finish it.

- (a) "One must multiply the first equation by 4.912, the coefficient of C; the second by 2.720; …" Do it. You get an equation 0 = … + C(…) − α(…).
- (b) Do the same with the column of α.
- (c) If you look for this text on the internet, you will find a modern copy that has been typed anew. There the second equation reads 0 = −0.003287 − C(3.830) − α(0.531). Without looking at a single number of the table: why can this not be right? What would come out for the Earth?
- (d) Solve the right pair. What are α, C and D?
- (e) Put α = 0.00675 and C = 0.0000778 into the table and turn the errors into seconds of arc (times 3,600). Test the result with your equation from Problem 4 (d).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The numbers: 0.016691 + 0.001292 − 0.000126 + 0.004456 − 0.001329 = 0.020984. The squares: 24.128 + 7.398 + 0.002 + 8.491 + 22.705 = 62.724. The mixed products: −2.898 − 0.073 + 0.016 − 0.807 − 0.067 = −3.829. So, with his last digits,

$$0 = 0.020983 + 62.726\,C - 3.830\,\alpha$$

(They differ from ours by one or two. He had more digits on his desk than on the page.)

(b) The numbers: −0.002005 − 0.000013 − 0.000851 − 0.000424 + 0.000004 = −0.003289. The mixed products are the same as before. The squares: 0.348 + 0.001 + 0.105 + 0.077 + 0.000 = 0.531. So

$$0 = -0.003287 - 3.830\,C + 0.531\,\alpha$$

(c) *The coefficient of α in the equation of α is a sum of squares.* It can't be negative, whatever the measurements are. The print of 1805 has the plus. With the minus you would get α = −0.0026: an Earth that is longer from pole to pole than across, a lemon. (Two generations before Legendre this was a serious opinion in Paris. An expedition to Lapland had settled it in the 1730s.)

(d) From the second equation α = (0.003287 + 3.830 C)/0.531 = 0.0061902 + 7.2128 C. Into the first:

$$\begin{aligned} 0 = {} & 0.020983 - 0.023708 \\[4pt] & + (62.726 - 27.625)\,C \end{aligned}$$

So C = 0.002725/35.101 = 0.0000776, and α = 0.0061902 + 0.00056 = 0.00675. That is 1/148. He has the same α and C = 0.0000778. The degree in the middle is D = 28,500/1.0000778 = 28,497.78 modules.

(e) For Dunkirk 0.003398 + 4.912 · 0.0000778 − 0.590 · 0.00675 = −0.000202 degrees, or −0.73″. In the same way 1.82″ for the Panthéon, −1.56″ for Evaux, 0.41″ for Carcassonne and 0.01″ for Montjuïc. (He has 1.83, −1.55, 0.42 and 0.03.) The sum of his five numbers: −0.73 + 1.83 − 1.55 + 0.42 + 0.03 = 0 ✓.

**Check.** The second test is the right angle to the column of C: −0.73 · 4.912 + 1.83 · 2.720 − 1.55 · 0.048 − 0.42 · 2.914 − 0.03 · 4.765 = −0.05. Compared with the single products, which go up to 5, that is zero ✓.

**Answer:** (a) 0 = 0.020983 + 62.726 C − 3.830 α. (b) 0 = −0.003287 − 3.830 C + 0.531 α. (c) A sum of squares is never negative; with the minus the Earth would be a lemon. (d) α = 0.00675 = 1/148, C = 0.0000778, D = 28,497.78. (e) −0.73″, 1.83″, −1.55″, 0.42″, 0.03″, with the sum 0.

</details>

"The largest of all does not reach 2″", he says, "and the mean, without regard to the signs, is only 0.91″."

Stop for a moment and admire this. Two seconds of arc: that is the width of a small coin at the distance of two kilometres. And from such measurements comes the shape of a planet.

## Part 4: The best fit and the wrong Earth

The fit is beautiful. And he does not believe it. The flattening 1/148 "agrees too little with the one that is known from other phenomena" to be accepted. So he does something that belongs in every textbook. He puts the *known* α = 1/320 into the table, lets only C be free, and looks at what the measurements say to that.

**6.** Do it, and then find out why the best answer is so bad.

- (a) With α = 1/320 the numbers of the table become 0.001554, 0.000391, −0.001612, −0.000663, 0.000323. Find C and D.
- (b) The errors are now 3.06″, 0.00″, −5.83″, −0.88″ and 3.62″. Compare the sum of the squares with the one of Problem 5. Which of the two solutions is the better one?
- (c) How much ground is a second of arc? Suppose that the latitude of Evaux is larger by δ than he thinks. Then the number for Evaux in the table goes down by 0.8 δ, and the four others go up by 0.2 δ (the average is taken away again). Show that α goes up by 1.1 δ. What does a single second do?
- (d) Why does so little do so much? Look at the axis of the figure in Problem 3, and think of where cos 2φ could lie on the whole Earth. What would you have measured?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) One unknown, one equation: 0 = ΣCk · number + 62.726 C. The sum is 4.912 · 0.001554 + 2.720 · 0.000391 − 0.048 · 0.001612 + 2.914 · 0.000663 − 4.765 · 0.000323 = 0.009012. So C = −0.0001437, and D = 28,500/(1 − 0.0001437) = 28,504.1. That agrees perfectly with the 28,504.10 that a comparison with Peru had given.

(b) 0.73² + 1.83² + 1.55² + 0.42² + 0.03² = 6.5, and 3.06² + 0 + 5.83² + 0.88² + 3.62² = 57.2. In the sense of least squares the first is nine times better. It is the best that there is. *And it is wrong.* Today we know the flattening: in his sense it is 1/297. The second solution is much nearer to the truth, although it fits worse.

(c) 360 · 60 · 60 seconds are 40,000 kilometres, so a second is 31 metres.

Where do 0.8 and 0.2 come from? In Problem 4 (c) all errors are counted from Evaux. If its latitude is larger by δ, the arc to the north has δ fewer degrees and the arc to the south δ more. Both times the numbers of the other places rise by δ against Evaux. The average of δ, δ, 0, δ, δ is 0.8 δ. Take it away, and 0.2 δ is left for the four and −0.8 δ for Evaux.

The changes of the two equations: Σ(number · C-column) changes by −δ · 0.048, because the column itself adds up to zero, and Σ(number · α-column) by −δ · 0.324. So the unknowns change by ΔC and Δα with

$$\begin{aligned} 62.726\,\Delta C - 3.830\,\Delta\alpha &= 0.048\,\delta \\[4pt] -3.830\,\Delta C + 0.531\,\Delta\alpha &= 0.324\,\delta \end{aligned}$$

The determinant is 18.64, and Δα = (62.726 · 0.324 + 3.830 · 0.048) δ/18.64 = 1.10 δ. One second is 0.000278 degrees, and α changes by 0.0003. That is *a tenth of the true α*, from 31 metres in a line of 1,075 kilometres.

(d) On the figure the points lie between −0.17 and 0.09. On the whole Earth cos 2φ runs from −1 at the poles to 1 at the equator. He looks at an eighth of the scale, and that in the middle, just where α has nearly no effect. *A slope that is read from a short piece is a weak slope.* You would measure one degree near the equator and one as far north as possible. The academy had done that already, seventy years before: one expedition went to Peru, one to Lapland.

**Check.** (c) by hand: with δ = 1″ the number for Evaux is −0.002625 − 0.000222 = −0.002847, and the others get 0.000056 more. The program at the end of this lab solves it anew and gives α = 0.00707 ✓.

**Answer:** (a) C = −0.000144, D = 28,504.1. (b) 6.5 against 57.2; the better fit is further from the truth. (c) 31 metres; α changes by 0.0003, a tenth of its true value. (d) All the points lie near 45°, where α is hardly visible; measure near the equator and near the pole.

</details>

{% include figure.html name="lab12-stations" caption="The errors of the five latitudes in seconds of arc: in the best fit, and with the flattening that was known from elsewhere. In the second row the largest error falls on Evaux." %}

What *are* these errors? Not carelessness, he writes. "The anomalies in the latitudes, which without any doubt must not be attributed to the observations, probably come from local attractions which act irregularly on the plumb line." A mountain, or heavy rock deep below, pulls the plumb line a little to the side. Then the zenith is wrong, and with it the latitude. He was right. Such deflections of several seconds are normal, and today they are mapped.

That is worse than bad luck. An error by chance gets smaller when you measure again. This one does not. *Méchain measured in Barcelona again and again, at two places, and the two would not agree. He blamed himself and kept it secret until he died.*

**7.** Legendre gives a piece of advice that has been followed ever since, with good and with bad results:

> If among these errors there are some that one judges too large to be admitted, then one will reject the equations which have produced these errors, as coming from experiments that are too defective.

- (a) Follow it. In the best fit, whose error is the largest? Without this place α comes out as 1/140. Has the advice helped?
- (b) Without Evaux it is 1/176, without Dunkirk 1/121. What do these three numbers tell you, more than the small errors do?
- (c) If you knew α = 1/320 for certain, which place would you suspect? Why is it another one?
- (d) Dunkirk lies at the end of the line, and its error in the fit is only 0.73″. Is that a sign that this latitude is good? Without Dunkirk the four others predict its latitude, and it is wrong by 5.5″.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The Panthéon, with 1.83″. Without it α = 1/140 instead of 1/148. That is even further from 1/297. The advice has made it worse.

(b) The answer jumps between 1/121 and 1/176 when you leave out one of five places. So the measurements do not hold α fast. *Leave one out and look how far the answer moves* is an honest test, and a small sum of squares does not replace it.

(c) Evaux, with 5.83″. An error is a distance from a model. With another model another place looks guilty. "Too large" can therefore not be read off from the measurements alone. Whoever throws out a point needs a reason that lies outside the fit, for example a mountain near the town, and has to say that it was thrown out.

(d) No. A point at the end pulls the line towards itself, as you saw with the leverage in Problem 12 of lesson 12.13. Then its error is small *because* it has so much say. The honest number is 5.5″.

**Check.** Of the five errors only two are free: five measurements minus three unknowns. No wonder that they are small.

**Answer:** (a) The Panthéon; no, 1/140 is worse. (b) α is badly determined, between 1/121 and 1/176. (c) Evaux; an outlier is an outlier only for a model. (d) No, an end point has a large leverage; 5.5″ is the honest error.

</details>

So what became of the metre? The commission took Peru into the calculation and kept D = 28,504.1. If it had trusted "only the measurements carried out in France", Legendre says, the metre would have become shorter by a 4,500th part. Today's value of D is 28,509.4 modules. So the metre is too short by a fifth of a millimetre for its own definition. With the best fit alone it would have been twice as much. A number from outside, with a poorer fit, was the better choice.

## Part 5: A photograph is an arrow

Now to the faces. The first thought of the paper is one that you know from lesson 12.1. A photograph of 256 by 256 pixels is a list of 65,536 grey values, so it is an arrow in a space of 65,536 dimensions, and a crowd of people is a cloud of points there. The points do not lie just anywhere. "Images of faces, being similar in overall configuration, will not be randomly distributed in this huge image space". So look for the few directions in which the cloud is long:

> In mathematical terms, we wish to find the principal components of the distribution of faces, or the eigenvectors of the covariance matrix of the set of face images, treating an image as a point (or vector) in a very high dimensional space.

An eigenvector in this space has 65,536 numbers. So it is a picture itself, "a sort of ghostly face which we call an *eigenface*".

You will calculate two of them with pencil and paper. Our photographs have twelve pixels. The number in a pixel says how dark it is, from 0 for white to 10 for black.

{% include figure.html name="lab12-faces" caption="Three people on twelve pixels each. A dark pixel has a large number. The first row is the hair, the second has the eyes on both sides, the last has the mouth. Only the five pixels of the hair and the eyes differ." %}

| person | hair, 3 pixels | eyes, 2 pixels |
| --- | ---: | ---: |
| 1 | 7, 7, 7 | 5, 5 |
| 2 | 6, 6, 6 | 7, 7 |
| 3 | 5, 5, 5 | 3, 3 |

Person 2 wears dark glasses. The seven other pixels are the same for all three.

**8.** Prepare the three photographs.

- (a) Find the average photograph Ψ and the three differences Φ₁, Φ₂, Φ₃.
- (b) Add the three differences. What do you get, and why does it have to be so for any number of photographs?
- (c) The paper says: "there will be only M − 1, rather than N², meaningful eigenvectors". M is the number of photographs. Explain it, with the rank.
- (d) In the paper M = 16 and the pictures have 128 by 128 pixels. How many numbers does the matrix C = AAᵀ contain? How many does AᵀA contain? How often would you have to multiply to get AᵀA from the pictures?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Hair: (7 + 6 + 5)/3 = 6. Eyes: (5 + 7 + 3)/3 = 5. So, with the three hair pixels first and then the two eyes:

$$\begin{aligned} \Phi_1 &= (1, 1, 1, 0, 0) \\[4pt] \Phi_2 &= (0, 0, 0, 2, 2) \\[4pt] \Phi_3 &= (-1, -1, -1, -2, -2) \end{aligned}$$

The other seven pixels have the difference 0 everywhere, so we do not write them.

(b) The sum is zero. The deviations from an average always add up to zero.

(c) A has the columns Φ₁, Φ₂ and so on, M of them. Their sum is zero, so each is a combination of the others, and the rank of A is at most M − 1. Whatever AAᵀ puts out comes from A in the last step, so its rank can't be larger. So at most M − 1 eigenvalues are not zero. In all other directions the photographs do not differ, and an eigenvector there says nothing about them.

(d) 128 · 128 = 16,384 pixels. AAᵀ has 16,384² = 268 million numbers. AᵀA has 16² = 256, and because it is symmetric only 136 different ones. Each of these is a dot product with 16,384 multiplications, together 2.2 million.

**Check.** Our own case: three photographs, so at most two eigenfaces. Here A has the columns Φ₁ and Φ₂ and minus their sum, and its rank is 2 ✓.

**Answer:** (a) Ψ has hair 6 and eyes 5; the differences as above. (b) Zero, always. (c) The columns add up to zero, so the rank is at most M − 1. (d) 268 million; 256; 2.2 million multiplications.

</details>

## Part 6: The small matrix knows the large one

268 million numbers did not fit into a computer of 1991. The way out takes three lines in the paper. "Consider the eigenvectors **v**" of AᵀA, the *small* matrix:

$$A^{\mathsf T}A\,\mathbf v_i = \mu_i\,\mathbf v_i$$

"Premultiplying both sides by A, we have"

$$AA^{\mathsf T}A\,\mathbf v_i = \mu_i\,A\mathbf v_i$$

"from which we see that" the arrows A**v** "are the eigenvectors of C = AAᵀ". Then comes their equation (6), the recipe:

$$\mathbf u_l = \sum_{k=1}^{M}v_{lk}\,\Phi_k,\qquad l = 1, \dots, M$$

**9.** It is a beautiful argument. Read it as a careful reader.

- (a) Put brackets into the second equation so that one sees it. What has to be true of A**v** before you may call it an eigenvector? For which **v** does that fail?
- (b) The other direction is missing: could AAᵀ have an eigenvector with an eigenvalue that is not zero and that you do *not* find in this way?
- (c) How long is A**v** if **v** has the length 1? The paper demands of the eigenfaces that they be "orthonormal". Does equation (6) deliver that?
- (d) Their equation (3) says that C is $$\tfrac1M\sum\Phi_n\Phi_n^{\mathsf T}$$, and that this is AAᵀ, where A has the columns Φ₁, Φ₂ and so on. What is wrong? Does it matter?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (AAᵀ)(A**v**) = μ(A**v**). An eigenvector must not be the zero arrow. If μ is not zero, then A**v** can't be zero, because AᵀA**v** = μ**v** is not. But for μ = 0 it *is* zero: the square of its length is **v**ᵀAᵀA**v** = 0. There is at least one such **v**, with all entries equal, since the columns of A add up to zero. So in "l = 1, …, M" the last one gives an empty picture, and M − 1 is the most.

(b) No. Let AAᵀ**u** = μ**u** with μ ≠ 0. Then Aᵀ**u** is not zero, and (AᵀA)(Aᵀ**u**) = μ(Aᵀ**u**). So Aᵀ**u** is an eigenvector of the small matrix, and A times it is μ**u**, the old one again. *The eigenvalues that are not zero are the same on both sides.*

(c) The square of the length is **v**ᵀAᵀA**v** = μ**v**ᵀ**v** = μ. So A**v** has the length √μ and not 1. Equation (6) gives the right directions with the wrong lengths. You have to divide by √μ. The paper does not say so. In Problem 11 you see what happens if you believe the formula. The right angles are fine: if **v** and **w** belong to different eigenvalues, then (A**v**)ᵀ(A**w**) = **v**ᵀAᵀA**w** is a multiple of **v**ᵀ**w** = 0.

(d) The sum of all $$\Phi_n\Phi_n^{\mathsf T}$$ is AAᵀ, and the factor 1/M has been lost. To save the equation, every column of A would have to be divided by √M. The eigenvectors are the same with and without the factor. The eigenvalues are M times as large. For "which are the largest" that does not matter. For "how much variation is that" it does.

**Check.** (b) with numbers comes in the next problem: both matrices have 18 and 4.

**Answer:** (a) A**v** must not be zero; it is zero for μ = 0. (b) No, Aᵀ**u** leads back. (c) √μ; divide by it. (d) The 1/M is lost; it changes the eigenvalues and not the eigenvectors.

</details>

**10.** Now calculate the eigenfaces of our three people.

- (a) Find the small matrix AᵀA. Its entries are the dot products of the differences.
- (b) Find its eigenvalues. (One of them you know already.)
- (c) Find the eigenvectors, and from them the two eigenfaces, with the length 1.
- (d) Read the first eigenface as a picture. Is it "the hair" or "the eyes"?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Φ₁ · Φ₁ = 3, Φ₂ · Φ₂ = 8, Φ₁ · Φ₂ = 0, Φ₃ · Φ₃ = 3 + 8 = 11, Φ₁ · Φ₃ = −3 and Φ₂ · Φ₃ = −8:

$$A^{\mathsf T}A = \begin{pmatrix} 3 & 0 & -3 \\ 0 & 8 & -8 \\ -3 & -8 & 11 \end{pmatrix}$$

(b) Each row adds up to zero, so (1, 1, 1) has the eigenvalue 0. The trace is 22, so the two others add up to 22. Multiply out the determinant of AᵀA − λI (lesson 12.11). It is −λ(λ² − 22λ + 72). So λ² − 22λ + 72 = 0, and λ = 18 or λ = 4.

(c) For 18 the first row says −15a − 3c = 0, so c = −5a, and the second says −10b − 8c = 0, so b = 4a: **v** = (1, 4, −5). Then

$$\Phi_1 + 4\Phi_2 - 5\Phi_3 = (6, 6, 6, 18, 18)$$

That is six times (1, 1, 1, 3, 3), and this has the length √(3 + 18) = √21. For 4: −a − 3c = 0 and 4b − 8c = 0 give **v** = (−3, 2, 1), and −3Φ₁ + 2Φ₂ + Φ₃ = (−4, −4, −4, 2, 2). That is −2 times (2, 2, 2, −1, −1), with the length √14.

$$\begin{aligned} \mathbf u_1 &= \tfrac{1}{\sqrt{21}}\,(1, 1, 1, 3, 3) \\[4pt] \mathbf u_2 &= \tfrac{1}{\sqrt{14}}\,(2, 2, 2, -1, -1) \end{aligned}$$

(d) Neither. The first is "everything darker, the eyes three times as much as the hair". The second is "hair darker *and* eyes lighter". The eigenfaces are mixtures. The authors warn of this at the start: such features "may or may not be directly related to our intuitive notion of face features such as the eyes, nose, lips, and hair".

{% include figure.html name="lab12-eigenfaces" caption="The two eigenfaces of the three people. A plus means darker than average, a minus lighter. Neither of them is a feature that you would have named." %}

**Check.** u₁ · u₂ is 2 + 2 + 2 − 3 − 3 = 0 ✓. And for the first the square of the length of A**v** must be μ times that of **v**: 6² · 21 = 756 and 18 · 42 = 756 ✓.

**Answer:** (a) The matrix above. (b) 18, 4 and 0. (c) (1, 1, 1, 3, 3)/√21 and (2, 2, 2, −1, −1)/√14. (d) Neither, a mixture of both.

</details>

## Part 7: Two numbers instead of twelve

Now every photograph gets an address in "face space". First take the average away, then ask for the shadow on each eigenface:

$$\omega_k = \mathbf u_k^{\mathsf T}\left(\Gamma - \Psi\right)$$

And the way back is Φ = ω₁**u**₁ + ω₂**u**₂ + …, at least for everything that lies in the space of the eigenfaces.

**11.** Find the addresses of our three people.

- (a) Calculate ω₁ and ω₂ for each of them.
- (b) Build person 1 again from the two numbers.
- (c) Someone has written a program straight from equation (6) and has forgotten the lengths. The program uses A**v** with **v** of length 1, so it uses √18 **u**₁ and √4 **u**₂. What does it build from person 1? How would you have noticed?
- (d) Keep only the first eigenface. What is left of each person? Who is recognised worst? The eigenvalues 18 and 4 say something about this. What?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For Φ₁ = (1, 1, 1, 0, 0) the dot products are 3/√21 and 6/√14, and so on:

| person | ω₁ | ω₂ | ω₁² + ω₂² |
| --- | ---: | ---: | ---: |
| 1 | 3/√21 = 0.655 | 6/√14 = 1.604 | 3 |
| 2 | 12/√21 = 2.619 | −4/√14 = −1.069 | 8 |
| 3 | −15/√21 = −3.273 | −2/√14 = −0.535 | 11 |

(b) (3/21)(1, 1, 1, 3, 3) + (6/14)(2, 2, 2, −1, −1). Hair: 1/7 + 6/7 = 1. Eyes: 3/7 − 3/7 = 0 ✓.

(c) Each eigenface comes in twice, once in the weight and once in the building. So the first part is 18 times too large and the second 4 times. Hair: 18/7 + 24/7 = 6. Eyes: 54/7 − 12/7 = 6. Instead of (1, 1, 1, 0, 0) the program builds (6, 6, 6, 6, 6). *How to notice:* take a photograph from the training set and use all eigenfaces. It must come back exactly. If it does not, the program is wrong, whatever the other results look like.

(d) Person 1 becomes (0.14, 0.14, 0.14, 0.43, 0.43), person 2 (0.57, 0.57, 0.57, 1.71, 1.71), person 3 (−0.71, −0.71, −0.71, −2.14, −2.14). Person 1 suffers most. Of their 3 units only 0.43 are left.

The eigenvalue is the sum of the squares of the weights: 0.655² + 2.619² + 3.273² = 18, and 1.604² + 1.069² + 0.535² = 4. All photographs together have 22 units of difference, and the first eigenface keeps 18 of them, 82 per cent. That is the best that one direction can do (lesson 12.15). But it is the best *for all together*. A single person can get lost in it.

**Check.** For each person ω₁² + ω₂² is the square of the length of Φ: 3, 8, 11, the diagonal of AᵀA ✓.

**Answer:** (a) See the table. (b) (1, 1, 1, 0, 0). (c) (6, 6, 6, 6, 6); a training photograph has to come back exactly. (d) Person 1 keeps 0.43 of 3; the eigenvalue is the total that a direction keeps, over all people.

</details>

A new photograph is compared by its address. The nearest known person is found in "face space". But the authors see a gap: "many images (most of them looking nothing like a face) will project onto a given pattern vector". So they measure a second distance, how far the photograph itself lies from face space. With $$\Phi_f$$ for the foot of the right angle:

$$\epsilon^2 = \lVert\Phi - \Phi_f\rVert^2$$

They want to calculate it quickly, at every place in a large picture, and transform it. This is their equation (10):

$$\begin{aligned} \epsilon^2 &= (\Phi - \Phi_f)^{\mathsf T}(\Phi - \Phi_f) \\[4pt] &= \Phi^{\mathsf T}\Phi - \Phi^{\mathsf T}\Phi_f + \Phi_f^{\mathsf T}(\Phi - \Phi_f) \\[4pt] &= \Phi^{\mathsf T}\Phi - \Phi_f^{\mathsf T}\Phi_f \end{aligned}$$

**12.** Follow the lines with a pencil.

- (a) Multiply out the first line yourself. Which sign in the second line is wrong? Why is the third line right all the same?
- (b) The last formula of this passage, their equation (15), is meant to be the square of the length of Φ minus the sum of all ω². But it ends in $$+\sum[\Gamma\otimes\mathbf u_i - \Psi\otimes\mathbf u_i]$$. The circle with the cross is their sign for a dot product at each place of the picture, so each bracket is one ω. Two things are wrong. Which? Test the printed form with person 2.
- (c) Invent a photograph that gets exactly the address of person 1 and looks like nobody. How large is its ε²?
- (d) A fourth person comes in, with the hair and the eyes of person 1, and with a full beard: five of the lower pixels are darker by 4. What does the system say, if everything with ε² above 30 counts as "not a face"?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Multiplied out:

$$\Phi^{\mathsf T}\Phi - \Phi^{\mathsf T}\Phi_f - \Phi_f^{\mathsf T}(\Phi - \Phi_f)$$

The last sign must be a minus. But $$\Phi_f$$ stands at a right angle to $$\Phi - \Phi_f$$, that is what "foot" means. So this term is zero, and it does not matter whether zero is added or subtracted. For the same reason $$\Phi^{\mathsf T}\Phi_f = \Phi_f^{\mathsf T}\Phi_f$$.

(b) The sum must be *subtracted*, and every bracket has to be *squared*. For person 2 the right formula gives 8 − 2.619² − 1.069² = 0. The printed one gives 8 + 2.619 − 1.069 = 9.55. A training photograph far away from its own face space: that can't be. (It is a slip of the pen. A few lines higher, in equation (12), the minus and the squares are there. They got lost when the formula was written out.)

(c) Take the differences (1, 1, 1, 0, 0) in the hair and the eyes, and do in the seven other pixels whatever you like. Both eigenfaces are zero there and see nothing of it. If you make all seven darker by 5, then ε² = 7 · 25 = 175. The nose is gone, the mouth nearly black, and the address is that of person 1.

(d) ε² = 5 · 4² = 80. "Not a face". Nobody in the training set has a beard, so the direction "beard" is not in face space. *The system knows only the differences that it has been shown.* What it has never seen it does not call "unknown person". It calls it "no person".

**Check.** (c) and (d) follow one rule: ε² is what the eigenfaces do not see. Adding a known direction does not change it. Adding an unknown one changes nothing else.

**Answer:** (a) The sign before the last term must be a minus; this term is zero. (b) Minus instead of plus, and squares; 9.55 instead of 0. (c) Any change in the seven other pixels, for example ε² = 175. (d) ε² = 80, "not a face".

</details>

## Part 8: What the first eigenface really sees

The method takes the direction in which the *photographs* differ most. Nobody has said that this must be the difference between *people*.

**13.** A cloudy day. The same three people come in again, and on every photograph every pixel is darker by the same number k.

- (a) What does this do to ω₁ and ω₂? Which of the two eigenfaces is it more like?
- (b) k = 2, and person 3 stands before the camera. Who is it, says the system? How far is this photograph from face space?
- (c) Repair it with one line of calculation before the eigenfaces.
- (d) Why is this repair not enough for a real lamp?
- (e) In the experiments, with the threshold wide open, the system was right in "approximately 96%" of the cases when the light was changed, in 85% when the head was tilted, and in 64% when its size changed. To make no wrong classification at all, it had to call 19%, 39% and 60% of the pictures "unknown". What is going on with the size?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The change is k · (1, 1, 1, 1, 1) on the five pixels. The dot products are k · 9/√21 = 1.96k and k · 4/√14 = 1.07k. Both eigenfaces answer, the first one almost twice as strongly. "Everything darker" is nearly what it is.

(b) Person 3 has hair 5 and eyes 3, now 7 and 5. *These are the numbers of person 1.* The address is exactly the same, distance zero. The system says "person 1" and could not be more certain. The seven other pixels are darker by 2 as well, so ε² = 7 · 4 = 28. With a threshold of 30, as in the last problem, no alarm.

(c) Take from every photograph *its own* average before you do anything else. A constant k then drops out completely. Do not mix up the two averages. The paper takes away Ψ, the average *photograph*, and that does not touch k. It also speaks of a "centered and normalized" face image, but it says "centered" of a head that is in the middle of the picture.

(d) A real lamp stands somewhere. One half of the face gets lighter, the other one lies in the shade, and the shadow of the nose moves. That is not the same number in every pixel. Six years later three authors showed how much harm it does. They write that the eigenface method keeps "unwanted variations due to lighting and facial expression". Some people threw away the first three eigenfaces for this reason and hoped that these were the lamp. That can help, and it throws away a part of the faces too.

(e) The method compares pixel with pixel. If the head becomes larger, the eye lies where the cheek was before, and the numbers in the pixels have nothing to do with each other any more. A larger head is the same person for you. For the arrow it is quite another point. Light changes the numbers a little everywhere, size mixes them up. (Even so, with three people out of five called "unknown", the machine is honest and useless.)

**Check.** (b) with the weights: −3.2733 + 3.9279 = 0.6546 and −0.5345 + 2.1381 = 1.6036, the address of person 1 ✓.

**Answer:** (a) ω₁ grows by 1.96k, ω₂ by 1.07k; the first. (b) Person 1, with distance 0; ε² = 28. (c) Subtract each photograph's own average. (d) A lamp from one side is not a constant. (e) Pixels are compared by their place, and a new size moves everything to another place.

</details>

{% include figure.html name="lab12-space" caption="Face space with the addresses of the three people. When it gets darker, all addresses move along the arrows. After two steps person 3 stands exactly on the place of person 1." %}

One more sentence deserves a stop. It stands far behind the formulas, under "Other issues": "In the experiments …, the background was a significant part of the image used to classify the faces." The pictures show a head *and* the room behind it. A pixel of the wall counts as much as a pixel of the nose. The authors saw this themselves. In the next paragraph they multiply each picture by a window that lets everything fade towards the edges. *Ask of every success with pictures what else was in the picture.*

## Part 9: The rank of a page

Now the Web. The idea stands in one sentence of the paper: "a page has high rank if the sum of the ranks of its backlinks is high". A page divides its rank equally among the pages it links to. Written as a formula, with c for the moment set to 1:

$$R(u) = c\sum_{v\in B_u}\frac{R(v)}{N_v}$$

Here is a web of four pages about a lake. *Weather* links only to *Camping*. *Boats* links to *Weather* and *Fishing*. *Fishing* links to *Weather*. *Camping* links to all three others.

{% include figure.html name="lab12-web" caption="Four pages about a lake. An arrow is a link." %}

**14.** Rank them.

- (a) First count the backlinks. Who comes first, who last?
- (b) Write the table S whose columns say where the rank of a page goes, in the order W, B, F, C. What do you know about the sum of each column?
- (c) Solve R = SR. Which page is a surprise?
- (d) The paper defines its matrix like this: A has the entry $$1/N_u$$ in row u and column v if there is a link from u to v. Then: "If we treat R as a vector over web pages, then we have R = cAR." Compare with your table. Take the first row of A and say what it would do.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Weather has three, Fishing two, Boats and Camping one each.

(b) Columns "from", rows "to", as in lesson 12.12:

$$S = \begin{pmatrix} 0 & \frac12 & 1 & \frac13 \\ 0 & 0 & 0 & \frac13 \\ 0 & \frac12 & 0 & \frac13 \\ 1 & 0 & 0 & 0 \end{pmatrix}$$

Each column adds up to 1. Every page gives away all that it has.

(c) The last row says C = W. The second says B = C/3 = W/3. The third F = B/2 + C/3 = W/6 + W/3 = W/2. The first row is a test: B/2 + F + C/3 = W/6 + W/2 + W/3 = W ✓. So the ranks are as 6 : 2 : 3 : 6, and with the sum 1

$$R = \left(\tfrac{6}{17}, \tfrac{2}{17}, \tfrac{3}{17}, \tfrac{6}{17}\right)$$

The surprise is Camping. It has a single backlink and stands at the top, together with Weather. This one link comes from the most important page, and Weather has no other link with which it would have to share. That is the point of the paper. Such a link, they write, "may be just one link but it is a very important one".

(d) The first row of A belongs to Weather and has a 1 at Camping. So AR would say W = C, and in the second row B = (W + F)/2. That is *who links to whom*, read the wrong way round: a page would become important by linking to important pages. Their A is our S with rows and columns exchanged. The formula with the sum sign is right, and the one with the matrix should have Aᵀ. Every second paper has the other convention. *Test it with one page before you believe a matrix.*

**Check.** 6 + 2 + 3 + 6 = 17 ✓.

**Answer:** (a) Weather first with 3, Boats and Camping last with 1. (b) The matrix above; each column has the sum 1. (c) 6/17, 2/17, 3/17, 6/17; Camping. (d) It is Aᵀ that is needed; with A a page is honoured for its own links.

</details>

**15.** Two more sentences follow: "So R is an eigenvector of A with eigenvalue c." And before that: "Note that c < 1 because there are a number of pages with no forward links and their weight is lost from the system".

- (a) Correct the first sentence, from R = cAᵀR.
- (b) Three pages: P links to Q and to D, Q links to P, and D links to nothing (D stands for *dangling*). Find the largest eigenvalue of the table, and from it c. Is c smaller than 1?
- (c) Say in words why the second sentence has it backwards.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) R = cAᵀR means AᵀR = (1/c)R. The eigenvalue is 1/c.

(b) Let λ be the eigenvalue. Then λP = Q, λQ = P/2 and λD = P/2. The first two give λ² = ½, so λ = 0.707. (The third only says what D gets.) And c = 1/λ = √2 = 1.41. It is *larger* than 1.

(c) At a page without links the rank vanishes. After each round there is less of it, here only 71 per cent. To keep the total constant you have to *multiply by more than 1*. Weight is lost, so it must be replaced.

**Check.** P = 1, Q = 0.707, D = 0.707: together 2.414. After a round: P gets 0.707, Q and D get 0.5 each, together 1.707. The quotient is 0.707 ✓.

**Answer:** (a) The eigenvalue is 1/c. (b) λ = 0.707, c = 1.41, larger than 1. (c) What gets lost has to be put back, so c must be above 1.

</details>

Neither slip did any harm to the search engine. A program that only divides by the total in every round never needs to know what c is. But somebody who builds a second program from this page needs it.

## Part 10: The trap

"There is a small problem with this simplified ranking function", the paper says. Two pages may point to each other and to nothing else. If a third page points to one of them, "this loop will accumulate rank but never distribute any rank". They call it a *rank sink*. Here is one.

{% include figure.html name="lab12-sink" caption="Pages A and B link to each other, and so do C and D. A also has a link to C. Nothing leads back from the right pair to the left one." %}

**16.** Let the rank flow.

- (a) Begin with ¼ on every page and calculate four rounds. What do you see?
- (b) How does it end? How long does it take until the pair A and B has lost half of its rank?
- (c) Begin with everything on A: (1, 0, 0, 0). Calculate six rounds. What is different at the end?
- (d) Explain (c) with an eigenvalue.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The rules are: A gets all of B. B gets half of A. C gets half of A and all of D. D gets all of C.

| round | A | B | C | D |
| ---: | ---: | ---: | ---: | ---: |
| 0 | ¼ | ¼ | ¼ | ¼ |
| 1 | ¼ | ⅛ | ⅜ | ¼ |
| 2 | ⅛ | ⅛ | ⅜ | ⅜ |
| 3 | ⅛ | 1/16 | 7/16 | ⅜ |
| 4 | 1/16 | 1/16 | 7/16 | 7/16 |

(b) After every two rounds A and B have half of what they had. In the end they have nothing, and C and D have ½ each. The whole rank of the web sits in a loop that nobody but A has ever recommended.

(c) (0, ½, ½, 0), (½, 0, 0, ½), (0, ¼, ¾, 0), (¼, 0, 0, ¾), (0, ⅛, ⅞, 0), (⅛, 0, 0, ⅞). The loop fills up again. But now the rank *jumps to and fro* between C and D, and it never comes to rest. "Iterate until it converges" would run for ever.

(d) On the pair C, D the table swaps the two numbers. A swap has the eigenvalue 1 with the arrow (1, 1), and −1 with (1, −1). A part with the eigenvalue −1 changes its sign in each round and does not get smaller. In (a) you did not see it, because the start was too even. (The pair A, B has the eigenvalues ±√½ = ±0.707, and 0.707² = ½ is the halving in two rounds.)

**Check.** In every line of the table the sum is 1 ✓. Nothing is lost. It is only in the wrong place.

**Answer:** (a) See the table. (b) C and D get everything; the left pair loses half in two rounds. (c) The rank jumps between C and D for ever. (d) The loop has the eigenvalue −1.

</details>

## Part 11: A little rank for everybody

The remedy is their Definition 1. Every page gets something from a source E:

$$R'(u) = c\sum_{v\in B_u}\frac{R'(v)}{N_v} + c\,E(u)$$

"such that c is maximized" and the total of R′ is 1. They have a picture for it. A "random surfer" clicks from link to link, but periodically "gets bored" and jumps to a random page.

**17.** Take a web in which every page has links, and call the total of all E(u) e. In the paper e = 0.15.

- (a) Add the formula over all pages. What must c be?
- (b) So the surfer follows a link with the chance c and jumps with the chance 1 − c. Many people have read "15 per cent of the time" out of e = 0.15. What is it really?
- (c) Solve the web with the trap, with c = 20/23 and the jump shared equally among the four pages.
- (d) Has the trap been emptied?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) On the left stands 1. On the right c · 1 (every page gives away exactly what it has) and c · e. So 1 = c(1 + e), and

$$c = \frac{1}{1 + e} = \frac{1}{1.15} = \frac{20}{23} = 0.870$$

(b) 1 − c = 0.15/1.15 = 0.130. That is 13 per cent. In the source of 1998 that you read in lesson 5.1 the number 0.15 stands for something else, for the jump itself. Two papers of the same people, two meanings of the same number.

(c) Each page gets t = (3/23)/4 = 3/92 = 0.0326 from the source. With s = 20/23:

$$\begin{aligned} A &= sB + t & B &= \tfrac12sA + t \\[4pt] C &= s\left(\tfrac12A + D\right) + t & D &= sC + t \end{aligned}$$

The left pair: A = ½s²A + st + t, so A = 0.06096/0.62193 = 0.0980 and B = 0.4348 · 0.0980 + 0.0326 = 0.0752. The right pair: C = ½sA + s²C + st + t, so C = (0.04262 + 0.06096)/0.24386 = 0.4248 and D = 0.8696 · 0.4248 + 0.0326 = 0.4020.

(d) No, only tamed. A and B now have something, 17 per cent together. But the loop still holds 83 per cent, although it is only half of the pages. *The source makes sure that there is an answer, and only one. It does not make the answer fair.*

**Check.** 0.0980 + 0.0752 + 0.4248 + 0.4020 = 1.0000 ✓.

**Answer:** (a) c = 1/(1 + e) = 0.870. (b) 13 per cent. (c) 0.098, 0.075, 0.425, 0.402. (d) No, 83 per cent sit in the loop.

</details>

Then comes the program, in six lines. S is "almost any vector", for example E, and A is the table of links:

$$\begin{aligned} & R_0 \leftarrow S \\[4pt] & \text{loop:} \\[4pt] & \quad R_{i+1} \leftarrow AR_i \\[4pt] & \quad d \leftarrow \lVert R_i\rVert_1 - \lVert R_{i+1}\rVert_1 \\[4pt] & \quad R_{i+1} \leftarrow R_{i+1} + dE \\[4pt] & \quad \delta \leftarrow \lVert R_{i+1} - R_i\rVert_1 \\[4pt] & \text{while } \delta > \epsilon \end{aligned}$$

The bars with the small 1 mean: add up the absolute values. "Note that the d factor increases the rate of convergence and maintains" the total.

**18.** Run it on paper before you type it.

- (a) Take the web with the trap and ¼ on every page, and go through the loop twice. (Read A as the table that carries the rank from page to page.) What is d?
- (b) So what does this program calculate for a web in which every page has a link?
- (c) When is d not zero? Section 2.7 says of pages without links: "we simply remove them from the system until all the PageRanks are calculated". Put the two together.
- (d) Repair the program with one letter.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) After the third line R = (¼, ⅛, ⅜, ¼) with the total 1. So d = 1 − 1 = 0, and nothing is added. In the second round again.

(b) The simple rank of Part 9, with the trap and with the jumping to and fro. E never comes in. The program falls into the hole that the page before has just covered. (Under the program the paper says: "The use of d may have a small impact on the influence of E." In the printed form the influence is gone altogether.)

(c) Only if rank gets lost, and it gets lost only at pages without links. Then d returns what was lost, shared out like E. But these pages have been removed first. So d is zero, or nearly so, and the source is dry. *Each of the two pages in the paper is right for itself. Together they do not work.*

(d) R ← cAR in the third line instead of R ← AR, with c = 0.87. Now the total falls by 13 per cent in each round, d = 0.13, and the fifth line shares it out like E. (E must have the total 1 for that. In Section 6 it has 0.15. With that the total would not be maintained.) The real program must have done something of this kind, because its results show a source at work.

**Check.** One round with c, from ¼ on each page: c · (¼, ⅛, ⅜, ¼) has the total 0.870. d = 0.130, and every page gets 0.0326. The new A is 0.2174 + 0.0326 = 0.25, and B is 0.1087 + 0.0326 = 0.141. From here the numbers go to those of Problem 17.

**Answer:** (a) d = 0, twice. (b) The simple rank, trap included. (c) Only with pages that have no links, and these were removed. (d) R ← cAR.

</details>

How long does it run? For the whole Web that decides everything, since one round took six minutes. In the paper it took 52 rounds for 322 million links and 45 rounds for half of them. From this the authors draw a far-reaching conclusion:

> One of the interesting ramifications of the fact that the PageRank calculation converges rapidly is that the web is an expander-like graph.

(An expander is a net in which every group of pages has many neighbours outside, so that a walk forgets quickly where it began.)

Their Figure 5 shows the calculation for all links. For every round it gives the *total difference* between the new ranks and the old ones. Five points of it, read with a ruler, in thousands:

| round | 10 | 20 | 30 | 40 | 50 |
| --- | ---: | ---: | ---: | ---: | ---: |
| difference | 1,270 | 63 | 5.5 | 0.66 | 0.10 |

**19.** Is this conclusion right?

- (a) Take two different rankings of the same web, both with the total 1, and let one round with c work on both. Show that the sum of the absolute differences between them gets smaller by at least 13 per cent, *for every web in which every page has a link*. What happens to the source?
- (b) So how large can an eigenvalue of the whole calculation be, apart from the 1? How many rounds does it take at most until the difference has one zero more behind the decimal point? Where in your answer is the number of pages?
- (c) What does the quick convergence say about the Web, then?
- (d) Take the numbers of the table. By which factor does the difference shrink per round, in each stretch of ten? Where does this seem to lead?
- (e) The pages have the average rank 1, so with twice as many pages everything begins twice as high. How many more rounds does it take then to come down to the same total difference, say 100? Compare with the figure of the paper: the smaller run reaches 100 in its last round, round 45. The larger one passes 100 in round 50 and stops two rounds later, near 70.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let z be the difference of the two rankings. Its entries add up to zero. Both get the same from the source, so in the difference *the source cancels*. What is left is c times the links:

$$z_{\text{new}} = c\,S\,z$$

And S does not enlarge the sum of the absolute values: a page with the difference 0.3 hands out pieces that add up to 0.3, and where positive and negative pieces meet they can only cancel. So the sum becomes c times the old one at most. That is a loss of at least 13 per cent.

(b) An eigenvector with an eigenvalue λ other than 1 has the sum zero (the total does not change, so it must be equal to λ times itself). Then it is such a difference, and λ is at most c = 0.87 in size. For one zero more, 0.87ⁿ = 0.1, so n = ln 10/ln 1.15 = 16.5 rounds. The number of pages does not occur. *That is why the method works for the whole Web.*

(c) Very little. Every web behaves like this, even one that falls into two halves with no link between them, and such a web is the opposite of an expander. The quick convergence comes from the bored surfer, whom the authors have put in themselves. *Before you conclude something from a result, ask whether it would have come out in any case.*

(d) The tenth root of the quotient: (63/1,270)⁰·¹ = 0.74, then 0.78, 0.81 and 0.83. In the last rounds of the figure it is 0.84. It climbs slowly and must stay below 0.87. Here you see the second eigenvalue of the calculation (the factor c included), or nearly so: at the beginning the small eigenvalues die out, and at the end only the largest of them are left.

{% include figure.html name="lab12-rounds" caption="The total difference between two rounds, read from Figure 5 of the paper for 322 million links. The scale on the left is logarithmic. The dashed line falls by 13 per cent in each round, and the points may not fall more slowly than that. The second point lies higher than the first." %}

(e) Twice as high costs ln 2/ln 1.15 = 5 rounds at most. In the figure the two curves pass 100 at about round 45 and round 50. (The 52 rounds of the text are not a contradiction. The larger run was simply allowed to go a little further down.) So the famous "roughly linear in log n" comes from the place where the program stops, not from the Web.

**Check.** 0.87 · 0.87 · … sixteen and a half times: 16.5 · ln 0.8696 = −2.306, and ln 0.1 = −2.303 ✓.

**Answer:** (a) The source cancels, and links alone never enlarge the sum. (b) At most 0.87; 16.5 rounds per digit, for every number of pages. (c) Almost nothing; the source guarantees it for every web. (d) 0.74, 0.78, 0.81, 0.83, on the way to at most 0.87. (e) At most 5 rounds, and it was 5.

</details>

One point in this figure does not fit. The second one, for round 4, lies *higher* than the first. By (a) this can't happen while one and the same calculation is running. So the program must have changed something in the first rounds. The paper does not say what. You would not have seen it without the proof.

## Part 12: Can you cheat?

The ranking was to be safe from people who want to be on top. "For a page to get a high PageRank, it must convince an important page, or a lot of non-important pages to link to it."

**20.** Somebody owns a page T that nobody knows. In one night a program makes m new pages for them. Each has one link, to T. And T links to all of them. The source is equal for all pages, and the whole web has n pages.

- (a) Let y be the rank of one new page. Set up two equations for T and y, with t = (1 − c)/n, and solve them for T.
- (b) The average page has the rank 1/n. How many times the average does T have with m = 1,000 and c = 20/23? What did it cost?
- (c) Suppose now that the source gives everything to *one* page that you trust, and nothing to the others. What does T have now? What if one honest page gives it the rank b (after the factor c)?
- (d) The paper says that such personal rankings are "virtually immune to manipulation by commercial interests". Is that right? And for the equal source?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) T = c · m · y + t, and y = c · T/m + t. Put the second into the first: T = c²T + cmt + t. So

$$T = \frac{(1 + cm)\,t}{1 - c^2} = \frac{1 + cm}{1 + c}\cdot\frac1n$$

because 1 − c² = (1 − c)(1 + c) and t = (1 − c)/n.

(b) (1 + 0.8696 · 1000)/1.8696 = 466 times the average. It cost one night and no honest link. Every new page brings its small gift from the source, and T collects them. Each new page is worth almost half an average page.

(c) Now t = 0. Then T = c²T, and that is only possible with T = 0. *A farm without a source grows nothing.* With the b from outside, T = c²T + b, so T = b/(1 − c²) = 4.1 b. By sending its rank only to its own pages, T keeps it circling and has four times of what came in. But it is four times something honest.

(d) For the personal ranking the sentence holds, up to this factor 4. For the equal source it does not, and with that the authors "performed most experiments". They had seen the danger on their first page: "With a simple program, huge numbers of pages can be created easily". That is what happened. *A measure that decides about money will be worked on by people who want the money.*

**Check.** With m = 1 the formula gives (1 + c)/(1 + c) = 1 times the average. That is right: two pages that link to each other and to nobody else are equal, and nothing comes in and nothing goes out ✓.

**Answer:** (a) T = (1 + cm)/(1 + c) · 1/n. (b) 466 times the average, for nothing. (c) 0; with b from outside 4.1 b. (d) Right for the personal source, wrong for the equal one.

</details>

## What became of the three papers

**The method of 1805** was a standard tool of the astronomers in France, Italy and Prussia within ten years. In 1809 Carl Friedrich Gauss wrote that he had known the principle since 1795, and Legendre, who had published it first, never forgave him. Gauss gave a *reason* for the squares, and it is the bell curve. You will meet it in Stage 14. And in Stage 13 the equations of Problem 1 come out in one line. The metre of 1799 stayed as it was, a fifth of a millimetre too short. Today the speed of light defines it, and nobody has to walk to Barcelona.

**The eigenfaces** were not the first machine for faces (the paper itself names one of 1973), but for years they were the method with which every new one had to compare itself. In 1997 came the reply that you read about in Problem 13. It looks for directions in which *people* differ and not photographs. Today networks with many layers do this work. The question of Problem 12 (d) has stayed. In 2018 Joy Buolamwini and Timnit Gebru tested three commercial systems that were to tell women from men. For men with light skin at most 0.8 per cent of the answers were wrong, for women with dark skin up to 34.7 per cent. The collections with which such systems were tested contained mostly light faces. A system knows only the differences that it has been shown.

**PageRank** was the heart of a small search engine at a university, and the search engine became the company Google. The idea was older than its authors knew. In 1949 the sociologist John Seeley ranked children by which other children chose them, and saw that the choice of a popular child must count for more. In 1976 Gabriel Pinski and Francis Narin did the same with scientific journals. Today a search engine uses a great many other signals, for the reason of Problem 20.

## What to take from this lab

- **Ask who can make the mistake.** Legendre gives the errors to the five latitudes and not to the four degrees. The same measurements, another place for the errors, another result.
- **A small sum of squares is no proof.** 6.5 was wrong and 57 was nearly right. Leave one point out and see how far the answer moves.
- **A slope from a short piece is weak.** Look for the measurement at the far end.
- **An outlier is an outlier for a model.** Before you throw it out, find a reason outside the fit.
- **Sums of squares have a sign.** A minus on the diagonal of the normal equations is a misprint, whatever the numbers are.
- **AᵀA and AAᵀ share the eigenvalues that are not zero.** Take the smaller matrix, and then divide A**v** by √μ.
- **Send something through that must come back exactly.** A training photograph finds the forgotten length in a minute.
- **The largest variation is not the most interesting one.** Ask what else was different when the pictures were taken.
- **Test the direction of a matrix with one page.** Rows or columns "from"? Papers disagree, sometimes within one page.
- **Run a printed program by hand once.** Two rounds with a pencil show that E never comes in.
- **Would it have come out in any case?** The convergence proves nothing about the Web, because the method guarantees it.

## Read the original

Legendre's nine pages are free on the internet, as a scan of the book of 1805. With the dictionary above you can follow every formula, even without French. If you find a version that has been typed again, check the signs. The scan of the book has them right.

"Eigenfaces for Recognition" is easy to read, and you know the difficult part already. Look at the photographs on page 74 and at the eigenfaces beside them, and then at the flower on page 78 that is turned into a face. Carry your corrections with you: the length in equation (6), the sign in (10), the missing squares in (13), and the squares and the sign in (15).

The PageRank report is the one for a long evening. Sections 1 to 4 you have rebuilt. Go on with Section 6, where the authors rank the Web from the point of view of one computer scientist, and with the table of the fifteen top pages of July 1996. Hardly one of them still exists.

## In code

Optional. Nothing later depends on it.

The program repeats all three papers. It fits the five latitudes, leaves out one place after the other and moves Evaux by a second. It finds the eigenfaces from the small matrix. Then it lets the printed program and the repaired one run on the web with the trap.

```python
"""The shape of the Earth, three small faces, and a web with a trap."""
import math

PLACES = ("Dunkirk", "Pantheon", "Evaux", "Carcassonne", "Montjuic")
LATITUDES = ((51, 2, 10.5), (48, 50, 49.75), (46, 10, 42.5),
             (43, 12, 54.4), (41, 21, 44.8))
ARCS = (62472.59, 76145.74, 84424.55, 52749.48)          # in modules


def dot(u, v):
    return math.fsum(a * b for a, b in zip(u, v))


def solve(rows, right):
    """Gauss with exchange of rows."""
    m = [list(r) + [b] for r, b in zip(rows, right)]
    n = len(m)
    for k in range(n):
        best = max(range(k, n), key=lambda i: abs(m[i][k]))
        m[k], m[best] = m[best], m[k]
        for i in range(n):
            if i != k:
                f = m[i][k] / m[k][k]
                m[i] = [a - f * b for a, b in zip(m[i], m[k])]
    return [m[k][n] / m[k][k] for k in range(n)]


def least_squares(columns, numbers):
    """Legendre's equations: 0 = sum of column times error."""
    rows = [[dot(p, q) for q in columns] for p in columns]
    return solve(rows, [-dot(p, numbers) for p in columns])


def earth(without=None, shift=0.0):
    """Flattening alpha, the degree at 45, and the five errors in seconds."""
    lat = [d + m / 60 + s / 3600 for d, m, s in LATITUDES]
    lat[2] += shift / 3600                               # move Evaux
    number, c, alpha = [0.0], [0.0], [0.0]
    for i, arc in enumerate(ARCS):                       # from north to south
        apart, total = lat[i] - lat[i + 1], lat[i] + lat[i + 1]
        bend = math.sin(math.radians(apart)) * math.cos(math.radians(total))
        number.append(number[-1] - (arc / 28500 - apart))
        c.append(c[-1] - arc / 28500)
        alpha.append(alpha[-1] - 270 / math.pi * bend)
    columns = [[1.0] * 5, c, alpha]
    keep = [i for i in range(5) if i != without]
    level, x, a = least_squares([[col[i] for i in keep] for col in columns],
                                [number[i] for i in keep])
    errors = [3600 * (number[i] + level + x * c[i] + a * alpha[i])
              for i in range(5)]
    return a, 28500 / (1 + x), errors


def eigenfaces(faces):
    """The largest two, from the small matrix, by repeated multiplication."""
    small = [[dot(p, q) for q in faces] for p in faces]
    found = []
    for start in ((1.0, 2.0, 4.0), (4.0, 1.0, 2.0)):
        v = list(start)
        for _ in range(200):
            v = [dot(row, v) for row in small]
            for _, w in found:                           # stay perpendicular
                part = dot(v, w)
                v = [a - part * b for a, b in zip(v, w)]
            size = math.sqrt(dot(v, v))
            v = [a / size for a in v]
        found.append((size, v))
    return [(mu, [dot(v, pixel) / math.sqrt(mu) for pixel in zip(*faces)])
            for mu, v in found]


def one_round(links, rank, c):
    """Rank flows along the links. What is missing comes from the source."""
    new = dict.fromkeys(links, 0.0)
    for page, targets in links.items():
        for target in targets:
            new[target] += c * rank[page] / len(targets)
    missing = sum(rank.values()) - sum(new.values())     # the d of the paper
    return {page: r + missing / len(new) for page, r in new.items()}


def run(links, c, rounds):
    rank = dict.fromkeys(links, 1 / len(links))
    for _ in range(rounds):
        rank = one_round(links, rank, c)
    return rank


TRAP = {"A": "BC", "B": "A", "C": "D", "D": "C"}
FACES = ([1, 1, 1, 0, 0], [0, 0, 0, 2, 2], [-1, -1, -1, -2, -2])

if __name__ == "__main__":
    a, degree, errors = earth()
    print("all five places: flattening 1/%.0f, D = %.2f" % (1 / a, degree))
    for name, error in zip(PLACES, errors):
        print("   %-12s %6.2f seconds" % (name, error))
    for i, name in enumerate(PLACES):
        a, _, errors = earth(without=i)
        print("without %-12s 1/%.0f, and there it is wrong by %5.2f seconds"
              % (name, 1 / a, errors[i]))
    print("Evaux one second further north: alpha = %.5f" % earth(shift=1)[0])
    print()
    for mu, face in eigenfaces(FACES):
        print("eigenvalue %4.1f  " % mu, *("%6.3f" % p for p in face))
    print()
    print("rounds   as printed: A to D        with the factor c = 20/23")
    for rounds in (1, 2, 4, 20, 100):
        plain = run(TRAP, 1, rounds).values()
        fixed = run(TRAP, 20 / 23, rounds).values()
        print("%5d " % rounds + "".join("%7.3f" % r for r in plain)
              + "   " + "".join("%7.3f" % r for r in fixed))
```

It prints:

```text
all five places: flattening 1/148, D = 28497.77
   Dunkirk       -0.73 seconds
   Pantheon       1.84 seconds
   Evaux         -1.55 seconds
   Carcassonne    0.42 seconds
   Montjuic       0.02 seconds
without Dunkirk      1/121, and there it is wrong by -5.54 seconds
without Pantheon     1/140, and there it is wrong by  2.98 seconds
without Evaux        1/176, and there it is wrong by -3.52 seconds
without Carcassonne  1/147, and there it is wrong by  0.67 seconds
without Montjuic     1/149, and there it is wrong by  0.11 seconds
Evaux one second further north: alpha = 0.00707

eigenvalue 18.0   -0.218 -0.218 -0.218 -0.655 -0.655
eigenvalue  4.0    0.535  0.535  0.535 -0.267 -0.267

rounds   as printed: A to D        with the factor c = 20/23
    1   0.250  0.125  0.375  0.250     0.250  0.141  0.359  0.250
    2   0.125  0.125  0.375  0.375     0.155  0.141  0.359  0.345
    4   0.062  0.062  0.438  0.438     0.120  0.100  0.400  0.380
   20   0.000  0.000  0.500  0.500     0.098  0.075  0.425  0.402
  100   0.000  0.000  0.500  0.500     0.098  0.075  0.425  0.402
```

The eigenfaces come out with all signs turned round. That is the same direction, and an eigenvector may do that.

**Your turn.** The web of the four pages about the lake has no trap. Add it to the program and compare the two loops there, both from an equal start. Then find out how many rounds each needs until the total difference falls below one millionth. Which is faster, and why?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
LAKE = {"Weather": ["Camping"], "Boats": ["Weather", "Fishing"],
        "Fishing": ["Weather"], "Camping": ["Weather", "Boats", "Fishing"]}


def rounds_needed(links, c, limit=1e-6, most=10000):
    rank = dict.fromkeys(links, 1 / len(links))
    for n in range(1, most + 1):
        new = one_round(links, rank, c)
        if sum(abs(new[p] - rank[p]) for p in links) < limit:
            return n
        rank = new
    return None


for c in (1, 20 / 23):
    ranks = run(LAKE, c, 200)
    print("c = %.3f " % c, "  ".join("%s %.4f" % p for p in ranks.items()))
    print("   rounds needed:", rounds_needed(LAKE, c))
```

It prints:

```text
c = 1.000  Weather 0.3529  Boats 0.1176  Fishing 0.1765  Camping 0.3529
   rounds needed: 33
c = 0.870  Weather 0.3483  Boats 0.1299  Fishing 0.1863  Camping 0.3355
   rounds needed: 25
```

The simple loop gives 6/17, 2/17, 3/17 and 6/17, as in Problem 14. The loop with the source lifts the weak pages a little, and now Weather stands alone at the top. It is also faster. The second eigenvalue of this web has the size 0.655, and the source makes 0.87 times that out of it, 0.570. For a web with a trap the difference is much larger: there the simple loop may never end.

</details>
