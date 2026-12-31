---
title: "Maxwell's Equations"
description: "An electric toothbrush stands on a lump of plastic, and in the morning it is full. Nothing metal has touched it. What came through the plastic? The answer is in four sentences, which together say nearly all that is known about electricity, magnetism, radio and light. You have all the tools to read them: two ways of counting, across a skin and along a rim. In this lesson you learn to read the four in both of their forms, for a whole region and for a single place, and to go from one to the other. You find the missing piece that turns them into light. Then you work out how many volts a ball can hold, why two good meters at the same two points disagree, how a bank card lives without a battery, and why the energy for a heater does not come out of its wire. In the paper the four sentences are cut into little squares, so that a computer can follow a wave."
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/vector-calculus/the-integral-theorems/
  - /math/vector-calculus/conservation-laws/
  - /math/linear-algebra/lines-planes-and-the-cross-product/
next:
  - /math/vector-calculus/mixed-practice/
---

## The problem

An electric toothbrush stands on its charger. The charger is a lump of plastic with a plastic peg on top. The brush has a hole in its bottom that fits over the peg. Look for the place where the electricity goes over. You will find none. There is no metal tongue and no contact, only plastic against plastic. And yet the battery is full in the morning.

Noor wants to know how. Noor bends a piece of wire into a ring that just fits over the peg, and joins its two ends to a meter. The meter shows 0.3 volts. With ten rounds of wire it shows 3 volts, and a small lamp between the ends begins to glow.

{% include figure.html name="ww-brush" caption="The charger with its peg, and what Noor puts over it. No wire of the ring touches the charger, and there is no battery in the ring." %}

Now think of lesson 16.2, and you will find this very strange. A volt is a piece of work: what is done on one unit of charge on its way. A battery is like a pump that lifts the charge up, and in the wire it runs down again. On such a field of heights every round trip gives zero. But in Noor's ring there is no pump. The wire is the same everywhere, there is no upper end and no lower end. And still a charge that goes round once has gained, and it gains the same again in the next round.

So here are the questions.

- What pushes the charge round in the ring, if it is not a height?
- How does it get through the plastic?
- Why must the brush stand *on* the peg? Why does it not charge on the shelf beside it?

The answer needs four sentences. They say what makes electric and magnetic fields, and they are called **Maxwell's equations**. The motor in your lift, the picture on your screen, the radio in your phone and the light of the stars obey them. They look frightening in books. But you already own every single part of them. *Each of the four is a count: either across a closed skin, or along a rim.*

## Building the idea

### Step 1: Two fields, and how you feel them

You can see neither of the two fields. You can only put something there and watch what happens to it.

Put a small charge somewhere and let it rest. If something pushes it, there is an **electric field**. The arrow **E** at this place is the push for each unit of charge, in newtons per coulomb. Now move the charge one metre along the push. The work is newtons times metres, per coulomb, and that is what one calls volts. So the unit of **E** is also *volts per metre*. Remember: a total of **E** along a way is a number of volts.

Now let the charge move. Perhaps there is a second push, which was not there when it rested. Then there is a **magnetic field**, the arrow **B**. Its push is odd: it is *across* the way of the charge and also across **B**. That is what the cross product of lesson 12.3 was made for. For a charge q with the velocity **v**, both together are

$$\mathbf F = q\,\big(\mathbf E + \mathbf v\times\mathbf B\big)$$

The unit of **B** is the tesla. The Earth has about 0.00005 tesla at its surface, a magnet on the fridge some thousandths, and the tube of a hospital scanner 1.5.

{% include figure.html name="ww-push" caption="The same charge in an electric and in a magnetic field. Above, the push goes along the arrows. Below, the magnetic field points away from you, into the page. It does not push the charge forwards but sideways, so the way bends into a circle." %}

By lesson 16.2 a push counts only along the way. The magnetic push is always across the way. So it does no work, whatever the charge does. *A magnetic field can turn a flying charge, but it can never make it faster.* Keep this in mind. If a charge gains energy in a ring that is at rest, then some **E** must have done it. (A ring that moves is another matter. It comes in Problem 5.)

### Step 2: The first sentence. Charges are where E begins

Around a small charge Q the field points straight away from it, and it gets weaker with the square of the distance. Charles-Augustin de Coulomb measured this in 1785 with two small balls and a thin thread:

$$E = \frac{Q}{4\pi\varepsilon_0\,r^2} \qquad \varepsilon_0 = 8.854\cdot 10^{-12}$$

The number ε₀ (say "epsilon nought") has to be measured. It says how hard charges push each other. Its unit is coulombs per volt and metre. Why does one write such an awkward formula, with a 4π in it?

Because of what happens when you *count across*. Take a ball with the radius r round the charge. Its skin has the area 4πr², and the field goes through it at right angles. Strength times area is

$$\frac{Q}{4\pi\varepsilon_0\,r^2}\cdot 4\pi r^2 = \frac{Q}{\varepsilon_0}$$

*The r has dropped out.* You know this from the spring in Step 7 of lesson 16.4. And there you saw more: the ball may be bent into any other closed skin, and as long as the charge is inside, the count stays the same. If the charge is outside, as much goes in as comes out, and the count is 0. Several charges together simply add up. So for every closed skin, whatever its shape:

$$\iint_{\text{skin}} \mathbf E\cdot d\mathbf A = \frac{Q_{\text{inside}}}{\varepsilon_0} \tag{1}$$

That is the first sentence. In words: **count the arrows of E that go out of a closed skin, and you know how much charge is inside.** (Nothing really flows. "Flow" is only our word for the count.) A negative charge counts as negative: there the arrows end.

{% include figure.html name="ww-skins" caption="Two charges and three closed skins, seen in a cut. Through the first the count is that of the charge +3. The second holds both charges, and only +2 is left. Through the third the arrows go in and out again, and the count is 0. That does not mean that there is no field." %}

Try it where Coulomb's formula would be a nuisance. A large flat metal plate carries σ coulombs on each square metre, and a second plate opposite carries −σ. What is the field in between? The charges sit on the inner faces, for they attract each other. By symmetry the arrows go straight across from one plate to the other, and outside there is none. Take a flat box like a pill box, with one lid inside the metal, where there is no field, and the other lid in the gap. (Why is there none in the metal? The charges in it can move. A field would push them on, until their own field had cancelled it. Only then are they at rest.) Nothing goes through its side wall. Through the lid in the gap goes E times its area A. Inside sits the charge σA. So E · A = σA/ε₀, and

$$E = \frac{\sigma}{\varepsilon_0}$$

{% include figure.html name="ww-plates" caption="Two charged plates in a cut. The dashed box is the closed skin. Only its lower lid is crossed by arrows." %}

With one millionth of a coulomb on each square metre that is 113,000 volts per metre. *The field is the same everywhere in the gap, near to the plate and far from it.* You will need this formula in Step 6.

### Step 3: From a region to a place, and back

Sentence (1) speaks about a whole region. Often you want to know what happens at *one place*. You made this step in the last lesson, and it is always the same.

By lesson 16.5 the count across a skin is the integral of the divergence over the inside. And the charge inside is the integral of the charge per volume, for which one writes ρ:

$$\iiint \nabla\cdot\mathbf E\;dV = \iiint \frac{\rho}{\varepsilon_0}\,dV$$

This holds for every region, however small. So it holds at each place without the integrals:

$$\nabla\cdot\mathbf E = \frac{\rho}{\varepsilon_0} \tag{1'}$$

Papers write ∇ · for the divergence and ∇ × for the curl, as in lesson 16.3, and so does this lesson. (1) and (1′) are the same sentence. From the place to the region you go back by adding up over all places.

For the second way of counting, along a rim, there is the same bridge. The total along a rim is the flow of the *curl* through the surface that the rim holds. Here is the whole dictionary:

| the count | on a region | at a place |
| --- | --- | --- |
| out of a skin | total across | ∇ · |
| round a rim | total along | ∇ × |

*To shrink, divide:* the total across a small skin by its volume, the total along a small rim by its area. *To grow, add up.* More is not needed, and you can now translate all of the other sentences as soon as you have understood them in one form.

At an empty place ρ = 0, and (1′) says that the divergence is 0. That does not mean that there is no field. The arrows go through, and none of them begins or ends there.

### Step 4: The second sentence. B begins nowhere

Take a bar magnet. The arrows of **B** come out at one end, the north pole, and go in at the other. So the north pole looks like a charge. Break the magnet in the middle, to have a north pole for yourself. You get two magnets, each with *two* poles. Break it again and again, down to the single atoms. You never hold a north pole alone.

If you follow the arrows, you see why. They do not begin at the north pole. They come through the magnet from the other end. A closed skin round the north pole cuts the magnet, and through the cut as much goes in as comes out through the air.

{% include figure.html name="ww-magnet" caption="A bar magnet in a cut. The lines of B are closed. The dashed skin round the north pole is crossed by eight lines on their way out. The same eight come in through the magnet." %}

Nobody has ever found a place where an arrow of **B** begins. So for every closed skin, and at every place:

$$\iint_{\text{skin}} \mathbf B\cdot d\mathbf A = 0 \qquad\qquad \nabla\cdot\mathbf B = 0 \tag{2}$$

This looks like the most boring one of the four. But it gives a word a meaning. In a moment we shall speak of "the **B** through a ring". A ring is only a rim. Which surface should be stretched over it, a flat one or a bulging one? By sentence (2) it does not matter. Two surfaces with the same rim make up a closed skin, and out of it comes nothing. So the same **B** goes through both. *Only because B begins nowhere, a ring has a number: the B that goes through it.* This number is called the **magnetic flux** Φ of the ring. Its unit is tesla times square metre.

### Step 5: The third sentence. A changing B makes an E that goes round

In 1831 Michael Faraday wound two separate coils on one ring of iron. He sent a current through the first and hoped to find one in the second. Nothing came. But he saw something else. At the moment when he switched the first current *on*, the needle at the second coil jumped, and at the moment when he switched it *off*, it jumped to the other side. It is not the magnetism that pushes. *It is its change.*

As a count along a rim:

$$\oint_{\text{rim}} \mathbf E\cdot d\mathbf r = -\frac{d}{dt}\iint_{\text{surface}} \mathbf B\cdot d\mathbf A \tag{3}$$

In words: **go once round a rim and add up E along the way. You get as many volts as the B through the rim falls per second.**

Now to the brush. In the lump, under the plastic, a coil is wound round a rod of magnetic material that reaches up into the peg. The current in it swings back and forth 80,000 times a second, and with it the field in the rod, let us say between 0.012 tesla upwards and 0.012 tesla downwards. The rod has a cross-section of half a square centimetre. So the flux through Noor's ring is

$$\begin{aligned} \Phi(t) &= 0.012\cdot 0.00005\cdot\sin(\omega t) \\[4pt] &= 6\cdot 10^{-7}\,\sin(\omega t) \end{aligned}$$

with ω = 2π · 80,000 = 503,000. The derivative brings the factor ω down, and at its largest it is

$$6\cdot 10^{-7}\cdot 503{,}000 = 0.30 \text{ volts}$$

*There are Noor's 0.3 volts.* With ten rounds the rim goes ten times round the peg, each round gains the same, and it is 3 volts. In the brush sits a coil with some twenty rounds. Its 6 volts fill the battery. No charge has come through the plastic. **B** does not care about plastic, and beside the peg, on the shelf, hardly any **B** goes through the coil. That was the third question.

Four things about sentence (3) are worth a moment.

*There is no height any more.* The total round the ring is not 0. So by lesson 16.2 this **E** is not the slope of anything. An **E** that comes from charges has a height. An **E** that comes from a changing **B** has none. Example 3 shows what that does to a meter.

*The wire is not needed.* The arrows of **E** run round the peg in the empty air as well. The wire only gives them charges to push.

*The sign.* The minus belongs to the right-hand rule of lesson 16.5: if the thumb points along **B**, the fingers show the direction in which you go round. Let **B** grow. Then the total is negative, so the charges are pushed the other way round, and their current makes a **B** of its own *against* the growth. With a plus the current would help the change that made it. It would grow and grow, and energy would come from nothing.

*At one place.* Divide by the area of a small rim:

$$\nabla\times\mathbf E = -\frac{\partial\mathbf B}{\partial t} \tag{3'}$$

{% include figure.html name="ww-ring" caption="The peg from above. Its field points towards you and grows. Round it, in the air, the arrows of E run with the clock. They have no beginning and no end." %}

### Step 6: The fourth sentence, and a hole in it

What makes **B** go round? In 1820 Hans Christian Ørsted saw a compass needle turn beside a wire. A current does it. In Example 3 of lesson 16.2 you had the law for the clamp meter: the total of **B** round a loop is the current through it, times a fixed number,

$$\oint_{\text{rim}} \mathbf B\cdot d\mathbf r = \mu_0\,I \qquad \mu_0 = 0.000001257$$

Here μ₀ ("mu nought") says how strong the magnetic field of a current is. Its unit is tesla times metre per ampere. That was for a long time the fourth sentence. But in Problem 9 of the last lesson you found a hole in it. Two metal plates face each other, and 3 milliamperes flow through the wire to the left one. Lay a rim round this wire. Stretch a flat surface over the rim: 3 milliamperes go through it. Now stretch another one over the same rim, like a bag that passes between the plates. *No current goes through the bag.* The left side of the law is the same number for both. The right side is 3 milliamperes for one and 0 for the other.

{% include figure.html name="ww-bag" caption="One rim with two surfaces, in a cut. The flat one is crossed by the wire. The bag goes through the gap, where no charge moves. But there the field E grows." %}

Look into the gap. No charge moves there. But something *changes*: the plates are filling up, and so the field **E** between them grows. How much of **E** goes through the bag? Count with sentence (1). The flat surface and the bag together make up a closed skin, and inside sits the left plate with its charge Q. All the arrows that begin there come out through the bag. (A few stray ones at the edge of the plates go out through the flat surface instead. They count there in just the same way, so nothing is lost.) So

$$\big(\mathbf E\text{ through the bag}\big) = \frac{Q}{\varepsilon_0}$$

Now ask how fast this grows, and multiply by ε₀:

$$\varepsilon_0\,\frac{d}{dt}\big(\mathbf E\text{ through the bag}\big) = \frac{dQ}{dt} = 3\text{ mA}$$

*It is exactly the current that was missing.* What the wire brings to the plate as moving charge goes on in the gap as a growing field. James Clerk Maxwell saw this around 1861 and put the new piece into the law:

$$\begin{aligned} \oint_{\text{rim}} \mathbf B\cdot d\mathbf r = {}&\mu_0\,I \\[4pt] &{}+ \mu_0\varepsilon_0\,\frac{d}{dt}\iint_{\text{surface}} \mathbf E\cdot d\mathbf A \end{aligned} \tag{4}$$

In words: **B goes round a current, and it goes round a growing E as well.** With **J** for the current per area, it says at one place

$$\nabla\times\mathbf B = \mu_0\,\mathbf J + \mu_0\varepsilon_0\,\frac{\partial\mathbf E}{\partial t} \tag{4'}$$

Is it right now for *every* pair of surfaces, and not only for this bag? Take the divergence of both sides. The divergence of a curl is always 0. On the right use sentence (1′), and divide by μ₀:

$$0 = \nabla\cdot\mathbf J + \varepsilon_0\,\nabla\cdot\frac{\partial\mathbf E}{\partial t} = \nabla\cdot\mathbf J + \frac{\partial\rho}{\partial t}$$

You know this line. *It is the budget of the charge, the continuity equation of the last lesson.* The mended law cannot contradict itself, exactly because charge is kept. The old law would have asked for ∇ · **J** = 0: charge may never pile up anywhere.

Why had nobody noticed? In a copper wire with the current of the wall socket the new piece is about 5 parts in a hundred thousand million million of the current. No meter will ever see that. But where there is no wire, the new piece is all there is.

### Step 7: The four on one page

{% include figure.html name="ww-four" caption="The four sentences as pictures. Above, the counts across a closed skin: E begins at charges, B begins nowhere. Below, the counts along a rim: E goes round a changing B, and B goes round a current and round a changing E." %}

For a region:

$$\begin{aligned} \iint_{\text{skin}} \mathbf E\cdot d\mathbf A &= \frac{Q}{\varepsilon_0} \\[6pt] \iint_{\text{skin}} \mathbf B\cdot d\mathbf A &= 0 \\[6pt] \oint_{\text{rim}} \mathbf E\cdot d\mathbf r &= -\frac{d}{dt}\iint \mathbf B\cdot d\mathbf A \\[6pt] \oint_{\text{rim}} \mathbf B\cdot d\mathbf r &= \mu_0 I + \mu_0\varepsilon_0\frac{d}{dt}\iint \mathbf E\cdot d\mathbf A \end{aligned}$$

At a place:

$$\begin{aligned} \nabla\cdot\mathbf E &= \frac{\rho}{\varepsilon_0} &\ \ \nabla\times\mathbf E &= -\frac{\partial\mathbf B}{\partial t} \\[10pt] \nabla\cdot\mathbf B &= 0 &\ \ \nabla\times\mathbf B &= \mu_0\mathbf J + \mu_0\varepsilon_0\frac{\partial\mathbf E}{\partial t} \end{aligned}$$

Do not learn this by heart. Learn to *ask* for it. There are two fields, and there are two questions to each: how much comes out of a skin, and how much goes round a rim? Two times two are four. The left side always says what the field does, and the right side says who is to blame.

It is just as useful to see what the four do *not* say.

- They do not say what the fields do to a charge. That is the formula of Step 1.
- They do not say how a material answers. In a metal, for instance, the current follows the field, **J** = s**E**, with a number s for the metal. That is a rule of the flow, as in the last lesson, and it must be measured for each material.

And read them once for a world in which nothing changes. Then both terms with d/dt fall away, and the four break apart into two pairs that know nothing of each other. The pair for **E** says: the curl is 0, so there is a height, **E** = −∇V, and −∇²V = ρ/ε₀. That is the Poisson equation of the last lesson. In empty space it is ∇²V = 0. *In Problem 9 of lesson 13.7 you had to take this on trust. Here is the reason: no charge, no beginnings.* As long as nothing changes, electricity and magnetism are two separate subjects. Only the two terms with d/dt tie them together.

### Step 8: Two fields that carry each other

Now switch everything off: no charges and no currents, only empty space. Two sentences are left with something on the right. A changing **B** makes an **E** that goes round, and a changing **E** makes a **B** that goes round. Could the two keep each other alive, far away from everything?

Try the simplest thing one can think of. A wall of field flies to the right with the speed v. In front of the wall there is nothing. Behind it there is everywhere the same **E**, pointing upwards, and the same **B**, pointing towards you. Is that allowed?

{% include figure.html name="ww-front" caption="A front runs to the right. Behind it E points upwards, and B points towards you (the dots). The upright frame stands still, and the front is just passing through it. In each second a strip of the length v is added in which there is a B." %}

*Sentence (3)* for the upright frame with the height h. Only its left side stands in the field, so the total round the frame is E · h. And the **B** through it? In each second the front goes v metres further, and a strip with the area h · v is filled with **B**. So the flux changes by B · h · v per second:

$$E\,h = B\,h\,v \qquad\text{so}\qquad E = v\,B$$

*Sentence (4)* for a frame that lies flat, with the width w. Now **B** points along its left side, and **E** goes through it. No current. In the same way

$$B\,w = \mu_0\varepsilon_0\,E\,w\,v \qquad\text{so}\qquad B = \mu_0\varepsilon_0\,v\,E$$

(The signs fit, too. That is the reason why **B** must point towards you and not away.) Two equations for one front. Put the second into the first: E = μ₀ε₀ v² E. If there is a field at all, then

$$v = \frac{1}{\sqrt{\mu_0\,\varepsilon_0}}$$

Take a calculator. 8.854 · 10⁻¹² times 1.2566 · 10⁻⁶ is 1.1126 · 10⁻¹⁷. The root of it is 3.3356 · 10⁻⁹. And one over that is

$$v = 299{,}800{,}000 \text{ metres per second}$$

(The units fit. By sentence (3) a tesla is a volt second per square metre, and a coulomb is an ampere second. So in μ₀ε₀ volts and amperes drop out, and seconds² per metre² are left.)

Stop here for a moment. ε₀ was found with charged balls and plates on a table. μ₀ was found with wires. Nobody who measured them was thinking of lamps or stars. *And out of the two comes the speed of light.* Such a front can live only at this one speed. If it stood still, both fields would have to be 0. It needs no matter to run in, and no charge to hold on to. That is what light is, and radio, and the glow of a stove.

Two more things can be read off. In the front B = E/c is a tiny number, since c is so large. And both arrows stand across the way. Could **E** point along the way, too? Then arrows would end at the front, in empty space, and sentence (1) forbids it.

{% include viz.html type="function-plot" family="leapfrog" caption="A line in empty space. Above it the field E, below it the field B (as c times B, so that both have the same size). In each step first B is changed by the differences of E, and then E by the differences of B. Choose how it starts, and let the steps run." %}

*Try it:* begin with start 1, a hill of **E** that has its matching **B**. It runs to the right and keeps its form. Then take start 2, the same hill of **E** without any **B**. It cannot stay. It falls apart into two halves that run off in both directions, and each has now a **B** of its own. At the right end stands a sheet of metal. Watch what comes back from it: **E** upside down, **B** not. The last slider says how far light gets in one step, measured in cells. Up to 1 all is well. A little more than 1, and the calculation bursts. You will see why in the paper.

## Where the formula comes from

**What mathematics can prove here, and what it cannot.** No calculation can show that the four sentences are true. They are results of experiments. Mathematics has three other jobs. It turns one form into the other. It shows that the four do not contradict each other. And it draws conclusions that nobody has seen before, such as the front in Step 8.

**From a rim to a place.** Take sentence (3) for any surface with its rim. The rim stands still, so the derivative may go inside the integral, as in lesson 10.14. By the curl theorem of lesson 16.5 the left side is the flow of ∇ × **E** through the surface. Bring all to one side:

$$\iint \left(\nabla\times\mathbf E + \frac{\partial\mathbf B}{\partial t}\right)\cdot d\mathbf A = 0$$

This holds for *every* surface. Choose a very small flat disc, at right angles to the x-axis. Then only the x-part of the bracket counts, and it must be 0. (If it were 0.3 somewhere, it would still be more than 0.2 on a small enough disc, as in the last lesson.) Turn the disc, and the y-part and the z-part follow. So the bracket is **0**, and that is (3′). For the way back add up (3′) over a surface.

**Once true, always true.** Take the divergence of (3′). The divergence of a curl is 0. What is left is

$$0 = -\frac{\partial}{\partial t}\big(\nabla\cdot\mathbf B\big)$$

So at each place ∇ · **B** never changes. If it is 0 once, it is 0 for ever. In the same way (4′), together with the budget of the charge, gives

$$\begin{aligned} \frac{\partial}{\partial t}\big(\varepsilon_0\nabla\cdot\mathbf E - \rho\big) &= -\nabla\cdot\mathbf J - \frac{\partial\rho}{\partial t} \\[4pt] &= 0 \end{aligned}$$

*The first two sentences only judge the start. The last two say how it goes on.* If you calculate a field step by step, you need (3′) and (4′), and a start that obeys (1′) and (2). The paper below lives on this.

**Back to Coulomb.** Let one charge Q rest alone in empty space. Does its formula follow from sentence (1)? Not from (1) alone. You also need that the picture looks the same from all sides. Then the arrows must point straight away from the charge, and they must be equally long everywhere on a ball round it. Now, and only now, the count is E times 4πr², and E = Q/(4πε₀r²) follows. *Sentence (1) gives one number for a whole skin. To get the field at a place from it, you have to know its form already.*

**Who found it.** Coulomb measured the push between charges in 1785. Ørsted saw the needle turn in 1820, and within a few years André-Marie Ampère knew the laws of currents and their fields. Faraday found sentence (3) in 1831. He had hardly learned any mathematics, and he *drew* the fields, as lines. Maxwell turned his drawings into equations between 1855 and 1865 and added the missing piece. With him there were twenty equations, one for each component and each quantity. The short form with two fields and four lines is from 1884 and 1885, by Oliver Heaviside, a former telegraph operator who had taught himself. In 1887 and 1888 Heinrich Hertz made the first waves with sparks, a few metres long, and found that they behave like light. Maxwell had died in 1879.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Two fields, two questions: how much out of a skin, how much round a rim? E out of a skin: the charge inside, over ε₀. B out of a skin: nothing, since a broken magnet has two poles again. E round a rim: minus the rate of the **B** through it, the brush on its peg. B round a rim: the current through it, and in the gap between two plates the growing **E** takes its place. To go to one place, put ∇ · for the skin and ∇ × for the rim. To test the last one, take its divergence: the budget of the charge must come out.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: How many volts can a ball hold?

In a science museum a hollow metal ball with a radius of 15 centimetres stands on a pillar. A rubber belt carries charge up into it, more and more. Whoever puts a hand on it soon has hair that stands on end. After a while there is a crack, and a long spark jumps over to the wall.

Air can hold about 3 million volts per metre. If the field is stronger somewhere, the air there becomes a conductor.

**Asked.** How much charge can the ball hold? How many volts does it have then, against the ground far away? And what is the field inside the ball?

**Plan.** The charges push each other away, so they sit evenly on the outside. The picture is the same from all sides, and so sentence (1) gives the field. For the count take the recipe of lesson 16.4: describe the skin, take the arrows across it, look at the side, add up. For the volts add up the field along a way.

**Work.** *Outside.* The skin is a ball with the radius r, larger than 15 centimetres. The arrows go through it at right angles, and all are equally long. So E · 4πr² = Q/ε₀, as if the whole charge sat in the middle:

$$E(r) = \frac{Q}{4\pi\varepsilon_0\,r^2}$$

It is strongest directly at the ball, at r = R. There it may be 3 million. So

$$\begin{aligned} Q &= 4\pi\varepsilon_0\,R^2 E \\[4pt] &= 1.1126\cdot 10^{-10}\cdot 0.0225\cdot 3\cdot 10^{6} \\[4pt] &= 7.5\cdot 10^{-6} \end{aligned}$$

Seven and a half millionths of a coulomb. A pocket lamp uses that much in a few hundred-thousandths of a second. The amount is tiny.

*The volts.* Walk from far away to the ball, against the push. The height that you gain is

$$V = \int_R^\infty \frac{Q}{4\pi\varepsilon_0\,r^2}\,dr = \frac{Q}{4\pi\varepsilon_0\,R}$$

Compare it with E at the surface. The only difference is one factor R. So

$$\begin{aligned} V &= E\cdot R = 3{,}000{,}000\cdot 0.15 \\[4pt] &= 450{,}000 \text{ volts} \end{aligned}$$

*Inside.* Take a ball with a radius smaller than R as the skin. No charge is inside. The picture is still the same from all sides. So the count is E times the area, it is 0, and there is no field at all. *Neither in the metal nor in the hollow of the ball.*

{% include figure.html name="ww-ball" caption="The field (above) and the height in volts (below) along a line through the ball. Inside there is no field, and the height is the same everywhere. Outside the field falls with 1/r², and the height with 1/r." %}

The short formula V = E · R is worth more than the example. Read it the other way round, E = V/R. *For the same number of volts the field is stronger where the radius is smaller.* The tip of a needle has perhaps a radius of 0.1 millimetres. It reaches the 3 million at V = 3,000,000 · 0.0001 = 300 volts. So a charged thing loses its charge at its points first. That is why the metal parts of a power station are thick, round and smooth, and why a needle in the museum's ball would spoil the whole show.

**Close.** The ball holds 7.5 millionths of a coulomb and has 450,000 volts. Inside there is nothing. Test the units: volts per metre times metre are volts ✓. And the energy? The first charges were easy to bring up and the last ones hard, so on the average each was lifted by half of the volts: ½ · 0.0000075 · 450,000 = 1.7 joules. That is what a heavy apple brings with it when it falls from a table. *Many volts are not much energy, if there is little charge.*

### Example 2: Your move. The cable that keeps its secret

The cable to a television set has a thin copper wire in its middle, with a radius of a = 0.3 mm. Round it is plastic, and round the plastic a tube of fine copper braid, with the radius b = 1.9 mm. The signal goes out along the wire and comes back along the braid. A hundred such cables may lie side by side, and none of them hears what the others say. Two ordinary wires side by side cannot do that.

{% include figure.html name="ww-coax" caption="The cable in a cut. The wire carries the charge +λ on each metre, and the braid −λ. The dashed circle is the skin, seen from its end. At the same time it is the rim for the magnetic field." %}

**Asked.** What are the two fields between wire and braid, and outside of the braid? And why is "75 ohms" printed on the cable?

**Plan.** Everything is the same all round and all along the cable. So for **E** take as the skin a can of the length 1 metre with the radius r, and for **B** take as the rim a circle with the radius r. Then let a front run along the cable, as in Step 8.

- (a) On each metre of the wire sits the charge λ. Find E at the distance r, between wire and braid.
- (b) On each metre of the braid sits −λ. Find E outside.
- (c) The current I flows out in the wire and back in the braid. Find B between the two, and outside.
- (d) How many volts are there between wire and braid? Where is E strongest, and how strong is it for 1 volt?
- (e) In a front that runs with the speed c you have E = cB. Which current belongs to 1 volt? In plastic light is slower by a factor of 1.5, and then the ratio of volts to amperes is also smaller by this factor. Compare with the print.

<details class="check" markdown="1">
<summary>Part (a): E between wire and braid</summary>

The arrows point straight out from the wire. They do not go through the two lids of the can. They go only through its side, which has the area 2πr · 1, and there they are at right angles to it and equally long. So E · 2πr = λ/ε₀.

**Answer:** E = λ/(2πε₀ r). It falls with 1/r and not with 1/r², because the skin grows only in one direction.

</details>

<details class="check" markdown="1">
<summary>Part (b): E outside</summary>

Now the can is larger than the braid. Inside sit λ and −λ, together 0. The picture is still the same all round, so E · 2πr = 0.

**Answer:** E = 0. The arrows that begin on the wire end on the braid, all of them.

</details>

<details class="check" markdown="1">
<summary>Part (c): B between and outside</summary>

The rim is a circle round the wire. By symmetry B runs along it and is equally strong everywhere on it, so the total is B · 2πr. Between wire and braid the current I goes through the circle. Outside, I goes through it one way and I the other way, together 0.

**Answer:** B = μ₀I/(2πr) between, and 0 outside. *Two different sentences, and both say the same: nothing gets out.*

</details>

<details class="check" markdown="1">
<summary>Part (d): the volts</summary>

Add up E from the wire to the braid:

$$V = \int_a^b \frac{\lambda}{2\pi\varepsilon_0\,r}\,dr = \frac{\lambda}{2\pi\varepsilon_0}\,\ln\frac ba$$

Here b/a = 6.33, and the logarithm is 1.846. In E = λ/(2πε₀r) replace the part with λ by V/ln(b/a). Then E = V/(r · 1.846). It is strongest at the wire, at r = 0.0003.

**Answer:** V = 1.846 λ/(2πε₀). For 1 volt the field at the wire is 1/(0.0003 · 1.846) = 1,810 volts per metre. (This is the formula that was simply given to you for the aerial cable in lesson 16.2.)

</details>

<details class="check" markdown="1">
<summary>Part (e): the 75 ohms</summary>

Set E = cB. The factor 2πr drops out on both sides: λ/ε₀ = c μ₀ I. With μ₀ε₀ = 1/c² this is I = cλ. (That could have been seen at once. The charge λ sits on each metre, and in one second c metres run by.) Now divide volts by amperes, and λ drops out as well:

$$\frac VI = \frac{\ln(b/a)}{2\pi\varepsilon_0\,c} = \frac{1.846}{0.016678} = 110.7$$

In plastic it is 110.7/1.5 = 73.8.

**Answer:** 9 milliamperes for 1 volt in air, and with plastic V/I = 74 ohms. *That is the 75 on the print.* It is no resistance that makes heat. It says how much current must run along with one volt, so that E and B fit together. It depends only on b/a and on the plastic, and not on the length.

</details>

**Close.** The cable keeps its secret because every skin and every rim round it holds as much plus as minus. This works only as long as the current really comes back along the braid. If the braid is broken at a plug and the current finds another way home, the circle round the cable counts something, and the cable begins to talk and to listen. *That is where one looks first when a picture is disturbed.*

### Example 3: Off the usual path. Two good meters disagree

An iron rod goes through a ring of wire, as the peg goes through Noor's. The field in the rod grows steadily for a while, so that the total of **E** round the ring is 1 volt. Two resistors are built into the ring, 100 ohms on the left and 900 ohms on the right. Between them are two points, A below and B above.

Kim connects one meter to A and B, with its wires on the left side of the rod. Robin connects another one to *the same two points*, with its wires on the right side. Kim reads 0.1 volts. Robin reads 0.9 volts.

{% include figure.html name="ww-meters" caption="The ring round the rod (in the middle, seen from its end), with two resistors. Both meters are connected to the points A and B. One is led past the rod on the left, and the other one on the right." %}

**Asked.** Which of the two meters is broken?

**The wrong turn.** "Both hang on the same two points," says Kim. "A voltage is a difference of heights, the height at B less the height at A. That is *one* number. So one of us has a bad meter." They exchange the meters. Now Robin's meter, on the left, shows 0.1, and Kim's, on the right, shows 0.9.

**What went wrong.** The sentence "a voltage is a difference of heights" is true as long as there are heights. But round the ring **E** adds up to 1 volt and not to 0. So this **E** has no height, neither at A nor at B, and there is nothing whose difference one could take.

**How to notice.** The number stayed at the *place* when the instruments were exchanged. So the instruments are fine. And before every measurement with a meter ask: *is there a changing B inside one of the loops that my wires make with the circuit?* If there is, "the voltage between two points" is not complete. You must also say on which way.

**The right way.** A meter shows the total of **E** along its own way from A to B. First the current. It is 1 volt over 1,000 ohms, that is 1 milliampere, the same everywhere in the ring. It needs 0.1 volts for the 100 ohms and 0.9 for the 900 ohms. In the wire itself it needs nearly nothing.

Now look at the loop that Kim's wires make with the left part of the ring. The rod is *not* inside. So the total round this loop is 0, and the way through the meter gives as much as the way through the left resistor: 0.1 volts. In the same way Robin's loop is without the rod too, and the meter shows as much as the right resistor: 0.9 volts.

Are the directions right? Let the current run up on the left and down on the right. From A to B on the left you go with it: +0.1. From A to B on the right you go against it: −0.9. The difference is

$$0.1 - (-0.9) = 1.0 \text{ volts}$$

which is just the total round the ring ✓. If Kim had looked at the sign on the meter, it would have been clear at once that the two do not measure the same thing.

**Close.** Neither is broken. Each measures its own way, and between the two ways stands the rod. You meet this at home as a humming loudspeaker. Two devices hang on the wall sockets, and a signal cable joins them. Cables and house wiring make a loop of perhaps two square metres, and in it the field of the house wiring swings 50 times a second, say by one millionth of a tesla. That makes 314 · 0.000001 · 2 = 0.0006 volts, which you hear as a hum. *The cure is not a better cable but a smaller loop.* Lay the wires close together, or twist them.

## What people get wrong

**"The count is 0, so there is no field."** A skin beside a charge has the count 0, and there is a field everywhere on it. *How to notice:* a count is a sum with signs. From a sum of 0 it does not follow that the parts are 0. The conclusion is allowed only if the symmetry says that all parts are equal, as in the hollow ball.

**Getting the field out of sentence (1) where there is no symmetry.** For a charged cube, sentence (1) is true. But E · A = Q/ε₀ is not, because on its skin the field is not equally strong everywhere and not at right angles to it. *How to notice:* before you write E · A, say aloud why E must be the same everywhere on this skin. If you find no reason, you may not pull it out of the integral.

**"The stronger the magnet, the more volts."** The strongest magnet of the world lies in a ring of wire and gives nothing, year after year. It is the *rate* that counts. *How to notice:* look at the units. Tesla times square metre is not yet volts. A "per second" is missing.

**Looking for the E where the B changes.** Outside of the peg there is hardly any **B**, and it does not change. So "there is no **E**"? But Noor's ring lies just there. (3′) speaks of the *curl* of **E** and not of **E**. It is the same as with the wire in lesson 16.2: outside, the curl is 0 everywhere, and still each loop round the peg gives 0.3 volts. *How to notice:* ask what is inside your rim, and not what is on it.

**Forgetting what lies outside.** On the right side of (1) and (4) stand only the charge and the current *inside*. But **E** and **B** on the left are the fields of everything, inside and outside. The things outside change the field at each place of the skin. They only do not change the sum. *How to notice:* think of a second wire beside the loop. The arrows on the near side get longer, and those on the far side get shorter.

**"Something flows between the plates after all."** Books call the new piece of sentence (4) the **displacement current**. In empty space nothing is displaced, and no charge moves. *How to notice:* put a counter for charges into the gap. It stays at 0, while the magnetic field round the gap is the same as round the wire.

## Your turn

Thirteen problems. For all of them use ε₀ = 8.854 · 10⁻¹², μ₀ = 1.2566 · 10⁻⁶ and c = 2.998 · 10⁸. Before you calculate, ask each time: is it a count across a skin or along a rim? And what stands on the right side?

### Warm-up

**1.** *Who is to blame?* Name the sentence, (1) to (4), that explains it best, and say in a few words what stands on its right side.

- (a) You rub a balloon on a pullover, and it lifts the hairs of your arm.
- (b) A compass needle under the cable of a tram trembles when the tram starts.
- (c) A toy magnet breaks when it falls on the floor. Now there are two smaller magnets, and each one attracts at both ends.
- (d) In a bicycle lamp a magnet turns in front of a coil. The lamp shines only while you ride.
- (e) A probe far out in the empty space between the planets sends a picture to the Earth.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Sentence (1). The balloon has taken charge from the pullover, and arrows of **E** begin or end on it.

(b) Sentence (4), the old part. A current flows, and **B** goes round it.

(c) Sentence (2). There are no beginnings of **B**, so no piece can be a north pole only.

(d) Sentence (3). The flux through the coil changes, so there are volts round it. If the magnet stands still, there are none.

(e) Sentences (3) and (4) together, with the new part. There is no charge and no current on the way. Only the two terms with d/dt are left.

**Check.** In (d) and (e) something changes in time, in (a), (b) and (c) nothing has to. Only the two sentences for the rim have a d/dt ✓.

**Answer:** (a) (1), the charge inside. (b) (4), the current. (c) (2), nothing. (d) (3), the rate of the flux. (e) (3) and (4), the two rates.

</details>

**2.** True or false? Give a reason or a counterexample.

- (a) If there is no charge inside a closed skin, then **E** = **0** everywhere on it.
- (b) If **E** = **0** everywhere on a closed skin, then the charges inside add up to 0.
- (c) A ring of wire rests in a field **B** that is very strong but never changes. Then the total of **E** round it is 0.
- (d) At the moment when **B** = **0** at some place, the curl of **E** is **0** there.
- (e) If a current flows inside a closed skin, more of **B** can go out than in.
- (f) Two plates are being charged. In the gap between them there is no magnetic field, because no current flows there.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. A charge beside the skin makes a field on it. Only the sum is 0.

(b) True. Then the left side of (1) is 0, so the right side is. (There may be charges, but as much plus as minus.)

(c) True. The flux is constant, however large, and its rate is 0.

(d) False. The rate counts and not the value. In Noor's peg the volts are largest just when **B** passes through 0.

(e) False. Sentence (2) has no exception. The lines round a current are closed.

(f) False. The growing **E** takes the place of the current, and **B** goes round it.

**Check.** Take Noor's ring for (c) and (d). In a steady field it shows nothing, however strong the field is. And its meter stands highest at the moment when the field turns round ✓.

**Answer:** (a) False. (b) True. (c) True. (d) False. (e) False. (f) False.

</details>

**3.** *Read the blame off the field.* A field is given, in volts per metre or in tesla, with x, y, z in metres. Find out what must be there to make it.

- (a) **E** = (200x, 0, 0), and nothing changes. What is the charge per cubic metre?
- (b) **B** = (−0.3y, 0.3x, 0), and nothing changes. What is the current per square metre?
- (c) **E** = (0, 0.02x, 0). What does **B** do?
- (d) **B** = (0.1x, 0.1y, −0.2z). Can this field exist? If so, does it need a current?
- (e) **B** = (0.1x, 0.1y, 0.1z). Can this one exist?
- (f) **E** = (yz, xz, xy). Does it need a charge at this place? Does it need a changing **B**?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ∇ · **E** = 200, so ρ = 200ε₀ = 1.77 · 10⁻⁹ coulombs per cubic metre, everywhere the same.

(b) The curl has only a z-part, 0.3 + 0.3 = 0.6. So **J** points along z and is 0.6/μ₀ = 477,000 amperes per square metre. That sounds like a lot, but it is only half an ampere per square millimetre, a modest value for a wire. *It is the field inside a thick wire.*

(c) The z-part of the curl is 0.02. By (3′) the z-part of **B** falls by 0.02 tesla per second, everywhere.

(d) ∇ · **B** = 0.1 + 0.1 − 0.2 = 0, so it can exist. Its curl is **0**, so no current flows at these places. The currents that make it are outside.

(e) ∇ · **B** = 0.3. That is forbidden by (2). *No arrangement of coils will ever make it.*

(f) The divergence is 0, no charge here. The curl is (x − x, y − y, z − z) = **0**, so nothing has to change. It has the height V = −xyz.

**Check.** (f) −∇V = (yz, xz, xy) ✓. (b) Count along a circle with the radius r: 0.3r · 2πr = 0.6πr². And μ₀ times the current through it: 0.6 · πr² ✓.

**Answer:** (a) 1.77 · 10⁻⁹ C/m³. (b) 477,000 A/m² along z. (c) Its z-part falls by 0.02 T per second. (d) Yes, and no current here. (e) No. (f) Neither.

</details>

**4.** *Put the wave in.* A wave of light runs to the right:

$$\begin{aligned} \mathbf E &= \big(0,\ 0,\ E_0\sin(kx - \omega t)\big) \\[4pt] \mathbf B &= \big(0,\ -B_0\sin(kx - \omega t),\ 0\big) \end{aligned}$$

There are no charges and no currents.

- (a) Do (1′) and (2) hold?
- (b) Put both into (3′). What does it demand of k, ω, E₀ and B₀?
- (c) The same with (4′).
- (d) How fast does the wave run? Which E₀ belongs to B₀?
- (e) A radio station sends 100 million swings a second. How long is one wave?
- (f) Somebody proposes a wave with **E** = (E₀ sin(kx − ωt), 0, 0). Which sentence says no?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The z-part of **E** does not depend on z, and the y-part of **B** does not depend on y. Both divergences are 0 ✓.

(b) The curl of **E** has only a y-part, minus the derivative of the z-part by x, that is −kE₀ cos(kx − ωt). The rate of the y-part of **B** is +ωB₀ cos(kx − ωt), and with the minus of (3′) it is −ωB₀ cos(kx − ωt). So kE₀ = ωB₀.

(c) The curl of **B** has only a z-part, −kB₀ cos(kx − ωt). On the right stands μ₀ε₀ times the rate of the z-part of **E**, −μ₀ε₀ωE₀ cos(kx − ωt). So kB₀ = μ₀ε₀ωE₀.

(d) The speed is ω/k. Multiply the two demands: k²E₀B₀ = μ₀ε₀ω²E₀B₀. So ω/k = 1/√(μ₀ε₀) = c, the speed of the front in Step 8. And then E₀ = cB₀.

(e) In one second the wave goes 299.8 million metres and swings 100 million times. One wave is 3.0 metres long. (The rod of an aerial for it has a quarter of that, 75 centimetres.)

(f) Its divergence is kE₀ cos(kx − ωt), which is not 0. Sentence (1) would need charges in the empty space. *Light swings across its way because arrows cannot begin in empty space.*

**Check.** The units of (b): k is one over metres and E₀ volts per metre. ωB₀ is tesla per second. Volts are tesla times square metres per second ✓.

**Answer:** (a) Yes. (b) kE₀ = ωB₀. (c) kB₀ = μ₀ε₀ωE₀. (d) c, and E₀ = cB₀. (e) 3.0 metres. (f) Sentence (1).

</details>

**5.** *A coil that turns.* Now the field stands still and the ring moves. A flat coil with 100 rounds and an area of 0.02 square metres turns 50 times a second in a steady field of 0.1 tesla.

- (a) At the time 0 the field goes straight through the coil. Write down the flux through all rounds together at the time t.
- (b) How many volts are there at the most?
- (c) How does the coil stand when there are most volts? And when there are none?
- (d) The field changes at no place. So by (3′) the curl of **E** is **0**, and there is no **E** that goes round. What pushes the charges then?
- (e) The coil turns twice as fast. What happens to the volts?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) After the time t the coil has turned by ωt with ω = 2π · 50 = 314. Its shadow across the field is smaller by the factor cos ωt. So Φ = 100 · 0.1 · 0.02 · cos(314t) = 0.2 cos(314t).

(b) The rate is −0.2 · 314 · sin(314t). The largest value is 62.8 volts.

(c) Most volts come when the sine is 1 and the cosine is 0. Then the coil stands edge on, and *no field goes through it at all*. None come when the field goes straight through it.

(d) The charges move with the wire, and on moving charges **B** pushes with **v** × **B**. That is the second part of the formula in Step 1. It is not one of the four sentences. (And **B** still does no work, as Step 1 said. A charge that runs along the moving wire is pushed forwards along the wire and, by the same **B**, backwards against the turning. What it gains in the one it costs in the other, and whoever turns the coil pays for it.) That both ways lead to the same number is a small wonder, and Problem 12 looks at it.

(e) They double, since the factor ω doubles. And they swing 100 times a second instead of 50.

**Check.** With (d): let the coil have the sides s and h, turning about the middle of s. The two sides h move with the speed ωs/2. When the coil stands edge on, they cut straight across the field. The push along each is (ωs/2) · B · h, together ωBsh = ω · B · area. For 100 rounds 314 · 0.1 · 0.02 · 100 = 62.8 ✓.

**Answer:** (a) 0.2 cos(314t). (b) 62.8 volts. (c) Most when edge on, none when straight across. (d) **v** × **B**. (e) They double.

</details>

### In the wild

**6.** *The charge of the Earth.* On a fine day, far from any thunderstorm, there is an electric field over open ground everywhere on the Earth. It points *down*. At the ground it has 130 volts per metre. A balloon finds only 35 volts per metre at a height of one kilometre.

- (a) Does the ground carry plus or minus? How much on each square metre?
- (b) The Earth has 5.1 · 10¹⁴ square metres. How much charge is that in all?
- (c) How much charge is in the air, over one square metre, between the ground and one kilometre? Compare it with (a).
- (d) Air conducts a very little. Through each square metre 2 · 10⁻¹² amperes flow down to the ground. How long would the charge of the ground last at this rate? What follows from that?
- (e) Between the soles of your feet and your head there are about 230 volts, as in a wall socket. Why do you notice nothing?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Fields on both sides of a layer are known, and the charge in it is wanted: count across a flat box.

(a) Arrows that point down end on the ground, so it carries minus. Take a flat box with one lid in the ground, where there is no field, and one lid just above it. Out of the upper lid goes −130 for each square metre. So σ = −130ε₀ = −1.15 · 10⁻⁹ coulombs per square metre.

(b) 1.15 · 10⁻⁹ · 5.1 · 10¹⁴ = 587,000 coulombs, minus.

(c) Now the box stands on the ground and reaches up to one kilometre. At the bottom the arrows go *out* of the box, for they point down: +130. At the top they come in: −35. The sum is 95, so the charge is 95ε₀ = 8.4 · 10⁻¹⁰ coulombs, plus. *That is 73 per cent of what sits on the ground.* The minus of the Earth is wrapped in a thin blanket of plus, and most of it lies in the lowest kilometre.

(d) 1.15 · 10⁻⁹/(2 · 10⁻¹²) = 575 seconds, *not even ten minutes*. (As the charge gets less, the current gets less too. So after this time a bit more than a third would be left, and after an hour hardly anything.) But the field is there every day. So something must charge the Earth again and again. It is the thunderstorms. At each moment there are many of them somewhere on the Earth, and they bring minus down.

(e) Your body conducts far better than air. So it has the same height from head to foot, and the field has to bend round it. The arrows end on your hair instead of on the ground. For a moment a tiny charge moves, and after that only what the air delivers, some millionths of a millionth of an ampere.

{% include figure.html name="ww-earth" caption="A cut through the lowest kilometre. The dashed box stands on the ground. Out at the bottom go 130, in at the top come 35. The difference is what is inside." %}

**Check.** By (1′) the charge in the air is also ε₀ times the slope of the field: 95 volts per metre on 1,000 metres, 0.095 · 8.854 · 10⁻¹² = 8.4 · 10⁻¹³ per cubic metre, times 1,000 metres ✓.

**Answer:** (a) Minus, 1.15 · 10⁻⁹ C/m². (b) 587,000 coulombs. (c) 8.4 · 10⁻¹⁰ C/m², plus, 73 per cent. (d) About ten minutes, so it is constantly refilled. (e) The body is a conductor, and the air delivers nearly nothing.

</details>

**7.** *The card without a battery.* You hold your bank card over the terminal, and the chip in it calculates and answers. There is no battery in the card, only a coil of 4 rounds along its edge, with an area of 28 square centimetres. In the terminal sits another coil with a radius of R = 5 centimetres. Its field swings 13.56 million times a second. For the chip to wake up, the field in the card must swing by at least 1.9 millionths of a tesla to each side.

- (a) How many volts does the card get from this weakest field?
- (b) In the toothbrush it took 0.012 tesla, more than 6,000 times as much. How can the card do with so little?
- (c) In the middle of the terminal's coil the field is 9.5 millionths of a tesla. At the distance z straight in front of it it is weaker by the factor $$(1 + z^2/R^2)^{-3/2}$$, the curve of the single ring from lesson 9.10. How far away does the card still work?
- (d) A stranger stands one metre behind you with such a terminal in the bag. How much too weak is its field?
- (e) The card lies flat on a sheet of metal, and it is dead. Why?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A swinging **B** through a coil: sentence (3), as in the brush. Rounds times area times B times ω.

(a) ω = 2π · 13,560,000 = 85.2 million. So the largest value is 4 · 0.0028 · 0.0000019 · 85,200,000 = 1.8 volts.

(b) It is the rate that counts. The field swings 170 times faster than in the brush. And one round of the card has 56 times the area of Noor's ring. Together that is a factor of 9,500, and it makes up for the weak field. *A fast field may be weak.*

(c) The field may fall by the factor 1.9/9.5 = 1/5. So

$$\left(1 + \frac{z^2}{R^2}\right)^{3/2} = 5$$

and 1 + z²/R² = $$5^{2/3}$$ = 2.924. That gives z/R = √1.924 = 1.387 and z = 6.9 centimetres.

(d) At z = 100 the ratio is z/R = 20. The factor is $$401^{-3/2}$$ = 1/8,030. The field there is 9.5 · 10⁻⁶/8,030 = 1.2 · 10⁻⁹ tesla. That is 1,600 times too weak. *Far away the field of a ring falls with the third power of the distance.*

(e) The swinging **B** makes an **E** that goes round in the metal, too. There it drives a current. By the minus sign of (3) the **B** of this current works against the change. Since the metal is a very good conductor, it cancels nearly everything that would go through it. Just above the sheet **B** can only run along it and not into it, and so none goes through the coil of the card. (Phones and cases therefore put a thin sheet of a magnetic material in between.)

**Check.** Put z = 6.9 in: 1 + 1.904 = 2.904, times its root 1.704 is 4.95 ✓. The bank card needs its few centimetres, and anybody who has held one over a terminal knows them.

**Answer:** (a) 1.8 volts. (b) 170 times faster and 56 times the area. (c) 6.9 centimetres. (d) 1,600 times. (e) Ring currents in the metal keep B out.

</details>

**8.** *The switch that counts.* In the fuse box of a house sits a switch that saves lives. Inside, *both* wires to the bathroom, there and back, go through a small ring of iron. A thin coil with 200 rounds is wound on the ring. If something comes out of this coil, the switch opens within a fraction of a second.

- (a) A hair dryer runs with 8 amperes. What is the total of **B** along the iron ring?
- (b) Somebody touches the live wire. 0.03 amperes flow through the body into the ground and not back through the switch. What is the total now?
- (c) The ring is 6 centimetres long, once round. In iron the field is 50,000 times stronger than it would be in air. How strong is **B** in the ring? Its cross-section is 0.4 square centimetres, and the current swings 50 times a second. How many volts does the coil give?
- (d) Somebody grips both wires at once, one in each hand, and stands on a rubber mat. What does the switch do?
- (e) After some work on the wiring the switch opens each time as soon as a lamp goes on, although everything is insulated well. What has the electrician done?
- (f) An electric car leaks 0.03 amperes too, but as a steady current that does not swing. Does the switch see it?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The ring of iron is a rim, and what goes through it is counted with its sign: sentence (4), the clamp of lesson 16.2. The coil on it then uses sentence (3).

(a) 8 amperes go through one way and 8 the other way. The sum is 0, and so is the total. *The switch does not see what the hair dryer needs.*

(b) What comes back is 0.03 amperes less than what goes out. The total is μ₀ · 0.03 = 3.8 · 10⁻⁸.

(c) Divide by the way of 0.06 metres: 6.3 · 10⁻⁷ tesla in air, and in iron 50,000 times that, 0.031 tesla. The flux through one round is 0.031 · 0.00004, and all 200 rounds with ω = 314 give

$$200\cdot 0.031\cdot 0.00004\cdot 314 = 0.08 \text{ volts}$$

That is enough to release a small catch.

(d) *Nothing.* The current goes out through one wire, through both hands and the heart, and back through the other wire. For the ring the sum is 0. The person looks like a lamp. That is why one hand belongs in the pocket when somebody works at wires, and why the switch is no reason to be careless.

(e) The way back of this lamp has been joined to the return wire of *another* circuit. So its current goes out through the ring and comes home beside it. The ring counts it as lost.

(f) No. The steady current makes a steady **B** in the iron. The count along the rim is right, but its rate is 0, and sentence (3) gives nothing. Worse still, the iron may be so full of this field that it no longer answers to a real accident. Houses in which cars are charged need another kind of switch.

{% include figure.html name="ww-switch" caption="The iron ring with both wires. On the left all is well, 8 there and 8 back. On the right a part goes home through a person." %}

**Check.** (b) and the clamp meter: there it was "the current times 0.000001257", and 0.03 · 0.000001257 = 3.8 · 10⁻⁸ ✓.

**Answer:** (a) 0. (b) 3.8 · 10⁻⁸ tesla metres. (c) 0.031 tesla, 0.08 volts. (d) It does nothing. (e) The return wire goes past the ring. (f) No, nothing changes.

</details>

**9.** *The rod that was squeezed flat.* In 1905 J. A. Pollock and S. Barraclough in Sydney wrote about a piece of a lightning conductor. It was a copper *tube*, and after a stroke of lightning it was crushed, as if a giant had gripped it. Take a tube with a radius of 9 millimetres and a current of 100,000 amperes that runs down evenly in its wall.

- (a) How strong is **B** just outside of the tube, and how strong inside, in the hollow?
- (b) In which direction does this field push the moving charges in the wall?
- (c) In the wall the field rises from the inner value to the outer one, so on the average the charges feel half of the outer value. How hard is each square metre of the wall pushed?
- (d) Do the same for a thin tube with a radius of 1 millimetre and 10 amperes, about as much as in a wire at home. By what factor does the push grow if the current per centimetre of the skin grows a thousandfold?
- (e) Would the tube be blown up instead of crushed, if the lightning went the other way?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A long straight thing that looks the same all round: sentence (4) gives **B**. The push comes from **v** × **B**.

(a) Outside: B · 2πr = μ₀I, so B = 1.2566 · 10⁻⁶ · 100,000/(2π · 0.009) = 2.22 tesla. Inside: a circle in the hollow has no current in it. So B = 0.

(b) The field runs round the tube, and the current runs along it. The push is across both. So it can only point inwards or outwards. Two wires with currents in the same direction attract each other, and the wall is made of nothing but such wires. *It points inwards.*

(c) On one metre round the skin flow K = 100,000/(2π · 0.009) = 1,768,000 amperes. A piece of current of the length 1 metre feels the push current times field. So each square metre is pushed with

$$1{,}768{,}000\cdot\frac{2.22}{2} = 1.96 \text{ million newtons}$$

That is about 20 kilograms on each square centimetre, 20 times the pressure of the air. And the copper is hot and soft at this moment.

(d) K = 10/(2π · 0.001) = 1,592 amperes per metre, B = 0.0020 tesla, and the push is 1.6 newtons per square metre. Nobody notices that. The push is μ₀K²/2. *It goes with the square*, so a thousand times K makes a million times the push.

(e) No. If the current turns round, **B** turns round as well, and in **v** × **B** two changes of sign cancel. The push always points inwards. It is as with K², which has no sign.

{% include figure.html name="ww-rod" caption="The tube in a cut. The current goes away from you. Outside, B runs round it with the clock. The push on the wall points inwards everywhere." %}

**Check.** (d): K is 1,768,000/1,592 = 1,110 times larger, and 1,110² = 1.23 million. The two pushes have the ratio 1.96 million/1.6 = 1.23 million ✓.

**Answer:** (a) 2.22 tesla and 0. (b) Inwards. (c) 1.96 million newtons per square metre. (d) 1.6 newtons, and a million times. (e) No, always inwards.

</details>

**10.** *A message for a submarine.* A submarine 200 metres under the sea cannot hear any radio station. Until 2004 the navy of the United States ran a transmitter for it with only 76 swings a second. In sea water the current follows the field, **J** = s**E** with s = 4 (amperes per square metre for each volt per metre).

- (a) In sea water ε₀ has to be replaced by 81ε₀. Compare the new piece of (4′) with the current, for 76 swings a second. Can you leave it out?
- (b) Let z be the depth, and let **E** = (0, E(z, t), 0). Show that $$E_{zz} = \mu_0 s\,E_t$$ follows from (3′) and (4′).
- (c) You know this equation from the summer that goes down into the ground (lesson 13.2, Problem 8). There a wave with the amplitude $$e^{-z/L}$$ came out, with $$L = \sqrt{2k/\omega}$$. Find L for 76 swings and for 20,000 swings a second.
- (d) A good receiver still hears a signal that has become 100,000 times weaker. How deep may the submarine be in the two cases?
- (e) What is the price of such a slow transmitter?
- (f) The same formula holds in the copper of a power station, with s = 5.8 · 10⁷ and 50 swings. Find L. Why are the thick rods there made hollow?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A field that makes a current, which makes a field that works against it: (3′) and (4′) together, with a rule for the material.

(a) If E swings with ω, its rate is ω times as large. So the new piece over the current is 81ε₀ω/s = 81 · 8.854 · 10⁻¹² · 478/4 = 8.6 · 10⁻⁸. Leave it out.

(b) E depends only on z. The curl of **E** then has only an x-part, $$-E_z$$. So by (3′) the x-part of **B** has the rate $$E_z$$. The y-part of the curl of **B** is the derivative of its x-part by z. So (4′) says: the derivative of this x-part by z is μ₀sE. Take the rate of this last line, and use the one before:

$$\mu_0 s\,E_t = \frac{\partial}{\partial z}\,(E_z) = E_{zz}$$

*It is the diffusion equation.* In a conductor a field does not fly. It seeps.

(c) Here k = 1/(μ₀s) = 199,000 square metres per second. For 76 swings ω = 478, and L = √(398,000/478) = 28.9 metres. For 20,000 swings ω = 126,000 and L = 1.78 metres.

(d) $$e^{-z/L}$$ = 1/100,000 at z = L · ln 100,000 = 11.5 L. That is 332 metres and 20 metres.

(e) With 76 swings a second one can say very little in a second. The system sent only short codes, a call to come up and listen to a normal station. And in the air one wave is 300,000/76 = 3,900 kilometres long, so the aerial was a line of many kilometres through the woods.

(f) k = 1/(μ₀ · 5.8 · 10⁷) = 0.0137, and L = √(0.0274/314) = 0.0093 metres. The current flows only in the outer 9 millimetres or so. Copper that lies deeper inside a thick rod carries almost nothing. So one leaves it out.

{% include figure.html name="ww-sea" caption="How the signal gets weaker with the depth: with 20,000 swings a second (the short curve) and with 76 (the long one). The dashed line shows the submarine." %}

**Check.** L goes with one over the root of the number of swings: √(20,000/76) = 16.2, and 28.9/1.78 = 16.2 ✓.

**Answer:** (a) 8.6 · 10⁻⁸, yes. (b) The diffusion equation. (c) 28.9 and 1.78 metres. (d) 332 and 20 metres. (e) Few words and a huge aerial. (f) 9.3 millimetres; the inside carries nothing.

</details>

### Stretch

**11.** *How does the energy get into a heater?* The fields hold energy: ε₀E²/2 + B²/(2μ₀) joules in each cubic metre. If this is a stock, there must be a budget for it, with a flow.

- (a) Show by the product rule that

$$\nabla\cdot(\mathbf E\times\mathbf B) = \mathbf B\cdot(\nabla\times\mathbf E) - \mathbf E\cdot(\nabla\times\mathbf B)$$

It is enough to follow two of the terms.

- (b) Replace the two curls by (3′) and (4′), and divide by μ₀. Bring the result into the form of the last lesson: rate of the stock plus divergence of the flow equals source. What is the flow? What is the source?
- (c) The wire of a heater is 5 metres long and has a radius of 0.2 millimetres. At 230 volts it takes 4.35 amperes. How strong are **E** and **B** at its surface, and which directions do they have?
- (d) Find the flow of (b) at the surface of the wire, its direction, and its total for the whole surface.
- (e) Sunlight brings 1,000 watts to each square metre. In a wave the mean of the flow is $$\tfrac12\varepsilon_0 c\,E_0^2$$. How strong are its two fields?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The x-part of **E** × **B** is $$E_2B_3 - E_3B_2$$. Its derivative by x contains $$B_3\,(E_2)_x$$, where **E** is differentiated, and $$E_2\,(B_3)_x$$, where **B** is. The first is one of the two parts of $$B_3$$ times the third component of ∇ × **E**, with the right sign. The second belongs to $$E_2$$ times the second component of ∇ × **B**, which is $$(B_1)_z - (B_3)_x$$. There it has a minus, and so it needs the minus in front ✓. The other ten terms follow in the same way.

(b) On the right stands $$-\mathbf B\cdot\mathbf B_t - \mu_0\mathbf E\cdot\mathbf J - \mu_0\varepsilon_0\,\mathbf E\cdot\mathbf E_t$$. Now **B** · **B**ₜ is the rate of B²/2. Divide by μ₀ and bring the rates to the left:

$$\begin{aligned} \frac{\partial}{\partial t}\left(\frac{\varepsilon_0E^2}{2} + \frac{B^2}{2\mu_0}\right) &+ \nabla\cdot\frac{\mathbf E\times\mathbf B}{\mu_0} \\[6pt] &= -\mathbf E\cdot\mathbf J \end{aligned}$$

The flow is **S** = **E** × **B**/μ₀. The source is −**E** · **J**, a loss: it is what the field spends on the charges, and in the wire this becomes heat.

(c) E runs along the wire: 230/5 = 46 volts per metre. B runs round it: μ₀I/(2πr) = 1.2566 · 10⁻⁶ · 4.35/(2π · 0.0002) = 0.00435 tesla.

(d) S = 46 · 0.00435/(1.2566 · 10⁻⁶) = 159,200 watts per square metre. It is across **E** and across **B**, so it is at right angles to the surface, and the right hand says: inwards. The surface has 2π · 0.0002 · 5 = 0.006283 square metres. Together that is 1,000 watts, and 230 · 4.35 = 1,000 as well ✓. *All of the heat comes into the wire from the side, out of the air round it.* The energy does not travel inside the copper from the power station to you. It travels in the field beside the wires, and the wires show it the way.

(e) $$E_0^2$$ = 2,000/(8.854 · 10⁻¹² · 2.998 · 10⁸) = 753,000, so E₀ = 868 volts per metre. And B₀ = E₀/c = 2.9 millionths of a tesla.

**Check.** With letters: S times the surface is (V/ℓ) · (μ₀I/(2πr)) · 2πrℓ/μ₀ = VI, for every wire. The length ℓ and the radius have dropped out ✓.

**Answer:** (b) Flow **E** × **B**/μ₀, source −**E** · **J**. (c) 46 V/m along the wire, 0.00435 T round it. (d) 159,200 W/m² inwards, in all 1,000 watts. (e) 868 V/m and 2.9 · 10⁻⁶ T.

</details>

**12.** *Two explanations, one number.* All over a table a field points straight up, and it gets stronger to the right: B = 0.2 + 3x tesla. (Above and below the table it leans a little to the side, otherwise its curl would not be **0**. For a ring that stays on the table this does not matter.) A flat rectangular ring lies on the table, 4 centimetres wide in the x-direction and 5 centimetres long.

- (a) The ring moves to the right with 2 metres per second. The magnet stands still. Find the push per charge, vB, in the two long sides, and with it the total round the ring.
- (b) Calculate the same number as the rate of the flux through the ring.
- (c) Now the ring stands still, and the magnet is moved to the *left* with 2 metres per second. Then **v** × **B** gives nothing, for the charges are at rest. Which sentence makes the volts now? How many are there?
- (d) Take a rectangle of any width a and any length ℓ, in a field B(x) of any form. Show that the two ways in (a) and (b) always agree.
- (e) In (a) one says "a magnetic push", in (c) "an electric field". But whether the ring moves or the magnet is only a question of who looks. What do you think of that?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) In a side at the place x the push along it is vB(x), and it has the same direction in both long sides. Going round, you take one with it and the other against it. So the total is (B on the right − B on the left) · v · 0.05. The difference of B on 0.04 metres is 3 · 0.04 = 0.12. The total is 0.12 · 2 · 0.05 = 0.012 volts. The short sides give nothing, because there the push is across the wire.

(b) If the ring moves on by v each second, then B gets stronger at each of its places by 3 · 2 = 6 tesla per second. The area is 0.002 square metres. The rate of the flux is 0.012 ✓.

(c) Sentence (3). At each place of the resting ring **B** now grows by 6 tesla per second. So an **E** runs round, and its total is 6 · 0.002 = 0.012 volts. *The same number.*

(d) Let the left side be at x. The flux is ℓ times the integral of B from x to x + a. Its derivative by x is ℓ(B(x + a) − B(x)), by the fundamental theorem. With dx/dt = v the rate is ℓv(B(x + a) − B(x)). That is exactly the total of the pushes in (a).

(e) Two explanations that have nothing to do with each other give the same number each time. That cannot be chance. Albert Einstein began the paper of 1905 on relativity with just this magnet and this conductor. The way out: **E** and **B** are not two things. They are two sides of one thing, and how much of each you see depends on how you move. *A coincidence in the formulas is worth more attention than a contradiction.*

**Check.** (d) with the numbers: 0.05 · 2 · (0.12) = 0.012 ✓. In an even field, B(x + a) = B(x), and there are no volts, however fast the ring moves. The flux does not change either ✓.

**Answer:** (a) 0.012 volts. (b) 0.012. (c) Sentence (3), 0.012. (d) Both are ℓv(B(x + a) − B(x)). (e) **E** and **B** belong together.

</details>

**13.** *What if there were a north pole alone?* No one has found one. But many have looked, and to look for something one has to know what it would do. Suppose there are magnetic charges. Let **m** be their amount per volume and **M** their current per area, in units such that ∇ · **B** = m.

- (a) Now sentence (3′) contradicts itself. Show it.
- (b) Mend it, as Maxwell mended the other one.
- (c) A single pole with the charge g flies through a ring of wire and on, far away. Add up the total of **E** round the ring over the whole time. What comes out?
- (d) What comes out for an ordinary small magnet that flies through?
- (e) Theory says that g must be a multiple of h/e. Here h = 6.626 · 10⁻³⁴ is Planck's constant and e = 1.602 · 10⁻¹⁹ the charge of the electron. How large is it? A ring made of a wire without any resistance keeps a current for ever. What would one see there?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Take the divergence of (3′). On the left stands 0. On the right stands minus the rate of ∇ · **B**, that is $$-m_t$$. So the magnetic charge could never move, for wherever it came or went, m would change.

(b) What moves must have a budget: $$m_t + \nabla\cdot\mathbf M = 0$$. So put the current in:

$$\nabla\times\mathbf E = -\frac{\partial\mathbf B}{\partial t} - \mathbf M$$

Its divergence is $$-m_t - \nabla\cdot\mathbf M = 0$$ ✓. *It is the same step as in Step 6, with the roles exchanged.*

(c) The total of **E** round the ring is minus the rate of the flux, minus the magnetic current through the ring. Add up over time. The flux is 0 before, and 0 again when the pole is far away. The magnetic current adds up to g. So the result is −g, *and not 0*.

(d) There is no magnetic current. The flux is 0 before and 0 afterwards. The volts in one direction while the magnet comes, and in the other while it leaves, cancel. The result is 0.

(e) h/e = 4.14 · 10⁻¹⁵ volt seconds. In a wire without resistance **E** must be 0 at all times. So the ring has to answer with a current of its own, whose flux makes up for g. After the pole has gone, this current stays. *One would see a step that never goes back.* A magnet gives only a bump.

On Sunday, 14 February 1982, early in the afternoon, such a ring in Stanford, built by Blas Cabrera, showed one single step, and it had the right height. In all the years since then, with larger rings, it has never happened again. So the second sentence still has a 0 on its right side.

**Check.** With several rounds each one counts g once, so 4 rounds see 4g. Cabrera's ring had 4 rounds ✓.

**Answer:** (a) $$0 = -m_t$$. (b) −**M** on the right side. (c) −g. (d) 0. (e) 4.14 · 10⁻¹⁵ volt seconds, a step in the current that stays.

</details>

## In a paper

Kane S. Yee, "Numerical Solution of Initial Boundary Value Problems Involving Maxwell's Equations in Isotropic Media", *IEEE Transactions on Antennas and Propagation* 14, May 1966. Five and a half pages.

**The task.** Yee begins with a sigh: "Solutions to the time-dependent Maxwell's equations in general form are unknown except for a few special cases." A front in empty space is one of these cases. But how does a wave go round the corner of a metal block? How much of it does an aircraft throw back? For such questions there are no formulas. Yee wants a computer to follow the wave. The equations have to be cut into small steps, and the question is how.

**The idea.** Fill the space with small cubes. Now comes the stroke of genius, and you can understand it better than most readers of 1966. *Put the arrows of E on the edges of the cubes, and the arrows of B on their faces.* Look at one face. Its four edges are its rim. So the total of **E** round the rim is a sum of four numbers, and by sentence (3) it says how the **B** through the face changes. And look at one edge. The four faces that meet there stand round it like a rim, too. So the total of their **B** says by sentence (4) how the **E** on the edge changes. *Each cube is a little machine for counting along rims.*

{% include figure.html name="ww-cell" caption="One cube of the net. E sits on the edges and B on the faces. The four thick edges are the rim of the front face, and their sum changes the B in its middle." %}

In time the two take turns, like children who jump over each other's backs. First all **B** are changed by means of the **E**, then all **E** by means of the new **B**. So Yee never needs a value that is not there yet.

**Count along.** Take only one direction. Then **E** has one number on each mark, and the other field has one number between two marks. Yee calls it H. It is B/μ₀, and to have both of the same size, we write H for 376.7 times that. (With this number, his Z, E = cB becomes E = H.) Let light go the part r of a cell in one step. Then Yee's equations (14a) and (14c) read

$$\begin{aligned} E_{\text{new}}(i) &= E(i) \\[2pt] &\quad + r\,\big[H(i + \tfrac12) - H(i - \tfrac12)\big] \\[8pt] H_{\text{new}}(i + \tfrac12) &= H(i + \tfrac12) \\[2pt] &\quad + r\,\big[E(i + 1) - E(i)\big] \end{aligned}$$

Let r = 1. A single hill of the height 1 stands on mark 5 and wants to run to the left. H is always half a step ahead, so its 1 is already at 4½. All other numbers are 0.

| | 3 | 3½ | 4 | 4½ | 5 | 5½ |
| --- | --- | --- | --- | --- | --- | --- |
| before | 0 | 0 | 0 | 1 | 1 | 0 |
| E new | 0 | | 1 | | 0 | |
| H new | | 1 | | 0 | | 0 |

E(4) = 0 + (1 − 0) = 1, and E(5) = 1 + (0 − 1) = 0. Then H(3½) = 0 + (1 − 0) = 1, and H(4½) = 1 + (0 − 1) = 0. *All of it has moved by exactly one cell to the left, without any error.*

**Work it.**

- (a) Now take r = ½ and the same start. Do two steps. After them the hill should be on mark 4. What do you find?
- (b) What is the worst that can happen? The wildest pattern on a line is +1, −1, +1, −1, … on neighbouring marks. Let x be the size of this zigzag. Show that from one step to the next $$x_{\text{new}} = (2 - 4r^2)\,x - x_{\text{old}}$$. In a plane, with a zigzag in both directions, 8r² takes the place of 4r², and in space 12r².
- (c) Call this number s, so 4r², 8r² or 12r². Begin with 1 and then 1 − s/2. Follow the zigzag for a few steps: on a line with r = 1, in a plane with r = 1, and in a plane with r = ½.
- (d) For which s does the zigzag stay small? Up to which r may one go on a line, in a plane and in space?
- (e) Yee nowhere uses ∇ · **B** = 0. Why can he be sure that it still holds after a thousand steps?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) First step: E(4) = ½(1 − 0) = ½ and E(5) = 1 + ½(0 − 1) = ½. H(3½) = ½ · ½ = ¼, H(4½) = 1 + ½(½ − ½) = 1, H(5½) = ½(0 − ½) = −¼.

Second step: E(3) = ½ · ¼ = ⅛, E(4) = ½ + ½(1 − ¼) = ⅞, E(5) = ½ + ½(−¼ − 1) = −⅛ and E(6) = ½(0 + ¼) = ⅛.

The top has arrived on mark 4, but only with ⅞. A little is already in front of it, and behind it there is a small dent and a small hump. The sum is still 1.

(b) Put the second equation into the first one. The change of the change of E is

$$\begin{aligned} &E_{\text{new}} - 2E + E_{\text{old}} \\[4pt] &\quad = r^2\,\big[E(i+1) - 2E(i) + E(i-1)\big] \end{aligned}$$

It is the wave equation in steps. For the zigzag both neighbours of a +x are −x, so the bracket is −4x. That gives $$x_{\text{new}} - 2x + x_{\text{old}} = -4r^2x$$. In a plane there are four neighbours and in space six, and the bracket is −8x and −12x.

(c) On a line with r = 1, s = 4: 1, −1, 1, −1, … It stays. In a plane with r = 1, s = 8 and the new one is −6 times the last less the one before: 1, −3, 17, −99, 577. *It explodes.* In a plane with r = ½, s = 2: 1, 0, −1, 0, 1. It stays.

(d) Try $$x = q^n$$, as with every such rule: q² − (2 − s)q + 1 = 0. The product of the two roots is 1. If 2 − s lies between −2 and 2, they are complex and both have the length 1, so nothing grows. If s is larger than 4, both are real, and one of them is longer than 1. So one needs s ≤ 4. (The border s = 4 itself is a special case: both roots are −1. The start 1, −1 of (c) stays, but the start 1, 1 goes on with −3, 5, −7 and grows slowly. Whoever wants to be safe keeps a little below.) That is r ≤ 1 on a line, r ≤ 1/√2 = 0.707 in a plane, and r ≤ 1/√3 = 0.577 in space.

(e) Count **B** out of one cube. In one step the **B** on each face is changed by the total of **E** round its rim. Add up over the six faces. Each edge belongs to two faces and is walked once in each direction. So the changes add up to 0, *exactly*, and not only nearly. It is the proof of lesson 16.5, built from twelve edges.

</details>

{% include figure.html name="ww-pulse" caption="Yee's hill after 0, 35 and 95 steps with r = ½, worked out anew with his formulas. It gets a tail of small waves. Below, with r = 1 and after 35 steps, it is as good as new." %}

**What came out.** Yee sent a hill of half a sine wave, 8 cells wide, against a metal square of 32 by 32 cells, on a net of 80 by 97 cells, with r = ½. His pictures show how a part is thrown back with its sign reversed, how a part runs past, and how some of it bends into the shadow. At the corner there is an exact formula for comparison, and he finds: "The agreement with the graphs on Fig. 6 appears to be good, even for this coarse grid spacing." For years hardly anybody took notice. The computers were too small. Today it is one of the usual ways to design the aerial of a telephone, a shape for radar or a tiny lens.

**Read closely.** Three things.

*First*, the most important sentence of the paper for anyone who wants to use it. Yee writes that stability requires, his (7),

$$\sqrt{(\Delta x)^2 + (\Delta y)^2 + (\Delta z)^2} > c\,\Delta t$$

For cubes this is r < √3 = 1.73. You have just found 0.577, *three times less*. In a plane it would be 1.41, and with r = 1, which it allows, you saw 1, −3, 17, −99. Is (7) false? As logic it is not: a calculation that stays quiet does obey it. But it is not enough, and everybody reads it as permission. The right border was given by Dong-Hoa Lam in 1969 and by Allen Taflove and Morris Brodwin in 1975. Yee's own pictures are fine, because he took r = ½. *That is below the true border in a plane, 0.707, and even below the one in space.*

*Second*, read the formulas as sentences, and you find what the printer or the author has let slip. In (6), the step for **D** = ε₀**E**, the current stands with a plus. In (2d), from which it is made, it has a minus. With a plus a current would feed the field that drives it. And in (13c) the new $$E_y$$ is only r times a difference of H. The old value $$E_y$$ is missing on the right side. A field that forgets what it was. You do not need to look up a better edition for this. You know what the line must say.

*Third*, the start, his (16a). The hill is to be "α units" wide, and by (15a) a cell is α/8. That makes 8 cells. But in (16a) stands a sine that runs from 50α to 58α, a hill of the width 8α. That would be 64 cells, more than his picture has room for. Read "cells" for α there, and all fits. The program below does it, and it gets his Fig. 3 with all its bumps. "The oscillation and the widening of the initial pulse is due to the imperfection of the finite difference system," he says of them. You met them in (a).

**Four things for a reader.**

1. Translate each formula of a paper into a sentence. A slip of the pen gives a sentence that nobody would say.
2. "It is required" and "it is enough" are two different promises. Ask which of the two you have been given.
3. Do the smallest example by hand, with one single 1. In two steps you have seen what a hundred steps show in the picture.
4. If a calculation is to obey a law exactly, look for a net in which the law is a sum that cancels, and not one in which it holds "approximately".

## In code

Optional. Nothing later depends on it.

`step` is the two lines of "Count along", first for E and then for H. The hill, its place and its H are those of the paper, with cells for α. Nothing in the program knows how fast light is. It only counts differences.

```python
"""Follow a pulse of light along a line, step by step, as Yee did in 1966."""
from math import pi, sin


def hill(place):
    """Half a sine wave, 8 cells wide, that begins at the place 0."""
    return sin(pi * place / 8) if 0 <= place <= 8 else 0.0


def step(E, H, r):
    """One step in time. E sits on the marks, H half a cell to the right."""
    last = len(E) - 1
    for i in range(1, last):        # E[0] and E[last] stay 0: metal
        E[i] += r * (H[i] - H[i - 1])
    for i in range(last):
        H[i] += r * (E[i + 1] - E[i])


def run(r, steps, cells=110):
    """Let the hill run to the left from cell 50. Light gets r cells a step."""
    E = [hill(i - 50) for i in range(cells + 1)]
    H = [hill(i + 0.5 - 50 + r / 2) for i in range(cells)]
    for _ in range(steps):
        step(E, H, r)
    return E, H


def show(E):
    """Where the top is, how high it is, and the deepest place behind it."""
    top, low = E.index(max(E)), round(min(E), 3) + 0
    return f"top at cell {top:2d}: {max(E):5.3f}   lowest: {low:6.3f}"


if __name__ == "__main__":
    print("light goes half a cell a step, as in the paper")
    for n in (0, 5, 35, 65, 95):
        print(f"  n = {n:2d}   {show(run(0.5, n)[0])}")
    print("light goes a whole cell a step")
    for n in (0, 5, 35):
        print(f"  n = {n:2d}   {show(run(1.0, n)[0])}")
    print("a little more than a whole cell a step")
    for n in (0, 35, 65):
        print(f"  n = {n:2d}   largest value {max(run(1.05, n)[0]):.3g}")
```

It prints:

```text
light goes half a cell a step, as in the paper
  n =  0   top at cell 54: 1.000   lowest:  0.000
  n =  5   top at cell 51: 0.979   lowest: -0.044
  n = 35   top at cell 37: 1.028   lowest: -0.118
  n = 65   top at cell 22: 1.057   lowest: -0.154
  n = 95   top at cell  7: 1.023   lowest: -0.123
light goes a whole cell a step
  n =  0   top at cell 54: 1.000   lowest:  0.000
  n =  5   top at cell 49: 1.000   lowest:  0.000
  n = 35   top at cell 19: 1.000   lowest:  0.000
a little more than a whole cell a step
  n =  0   largest value 1
  n = 35   largest value 1.2e+07
  n = 65   largest value 1.49e+15
```

With r = ½ the top should be at 54 − n/2, and it is there, give or take half a cell. The heights and the dents are those that one reads off in Yee's Fig. 3: a top of a little more than 1 after 65 steps, and behind it a dent of a little more than 0.1 below zero, near cell 28. With r = 1 the hill moves without any change. *The finer step is not the better one.* And with r = 1.05 the numbers are beyond all measure after 35 steps, although nothing is wrong with the equations.

**Your turn.** Two questions. First, build the same thing in a plane: E on the crossings, one H on each line between two of them, metal all round. Put one single 1 in the middle and look at the largest value after 60 steps, for several r between ½ and 1. Where is the border? Second, go back to the line, and let the hill with r = 1 run for 80 steps, so that it hits the metal at cell 0. What comes back?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def flat(r, steps, size=20):
    """The same in a plane: one single 1 in the middle of a metal box."""
    E = [[0.0] * (size + 1) for _ in range(size + 1)]
    A = [[0.0] * (size + 1) for _ in range(size + 1)]
    B = [[0.0] * (size + 1) for _ in range(size + 1)]
    E[size // 2][size // 2] = 1.0
    for _ in range(steps):
        for i in range(size):
            for j in range(size):
                A[i][j] += r * (E[i + 1][j] - E[i][j])
                B[i][j] += r * (E[i][j + 1] - E[i][j])
        for i in range(1, size):
            for j in range(1, size):
                E[i][j] += r * (A[i][j] - A[i - 1][j]
                                + B[i][j] - B[i][j - 1])
    return max(abs(value) for row in E for value in row)


print("in a plane, the largest value after 60 steps")
for r in (0.5, 0.7, 0.72, 0.8, 1.0):
    print(f"  r = {r:4.2f}   {flat(r, 60):.3g}")
E, H = run(1.0, 80)
print("a pulse on a line, back from the metal at cell 0")
print(f"  E goes to {max(E, key=abs):.3f}, H to {max(H, key=abs):.3f}")
```

```text
in a plane, the largest value after 60 steps
  r = 0.50   0.106
  r = 0.70   0.222
  r = 0.72   3.77e+07
  r = 0.80   2.07e+24
  r = 1.00   7.74e+43
a pulse on a line, back from the metal at cell 0
  E goes to -1.000, H to 1.000
```

0.70 is quiet, and 0.72 bursts. The border is where you calculated it, at 1/√2 = 0.707. By the printed condition everything up to 1.41 would have been allowed.

What comes back from the metal has its E upside down, and its H as before. In a metal the charges move until E is 0. So at cell 0 the hill that arrives and the hill that leaves must always add up to 0. Yee says it in one sentence: "The phase of the reflected wave is opposite that of the incident wave, as required by the boundary condition of the obstacle."

</details>
