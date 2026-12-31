---
title: "Units, Estimates and Four Quick Checks"
description: "How to carry units through a calculation so that they catch your mistakes, how to estimate an answer in your head before you trust a calculator, and four checks that find most wrong answers in under a minute. Also what the checks cannot do. Afterwards you have a routine for the last step of every problem in this track."
level: Beginner
time: 100 min
math: true
prereqs:
  - /math/algebra-refresher/powers-roots-scientific-notation/
  - /math/algebra-refresher/algebraic-fractions-and-roots/
next:
  - /math/algebra-refresher/mixed-practice/
---

## The problem

On 23 July 1983 a new Boeing 767 of Air Canada was being fuelled in Montreal for a flight to Edmonton. Its fuel gauges were out of order, so the ground crew measured the fuel in the tanks with a dipstick and worked out by hand how much to add.

The flight needed 22,300 kilograms of fuel. The dipsticks showed 7,682 litres in the tanks. To compare the two, litres must be turned into kilograms, and the crew multiplied by the figure they had always used:

```text
fuel on board:   7,682 × 1.77 = 13,597
still needed:   22,300 − 13,597 = 8,703
litres to add:   8,703 ÷ 1.77 = 4,916
```

They added 4,916 litres, checked the arithmetic twice, and the aircraft took off. Halfway, at 12,500 metres, both engines stopped. The tanks were empty. The pilots glided the aircraft to a disused airfield at Gimli, and everyone survived.

Every line of the arithmetic above is correct (the last one is rounded down). Find the mistake if you can before reading on.

The number 1.77 is the weight of a litre of jet fuel **in pounds**. The older aircraft of the fleet were fuelled in pounds, and the 767 was the first to use kilograms. So 13,597 was a number of pounds, and it was subtracted from a number of kilograms. The right factor is 0.803 kilograms per litre:

```text
fuel on board:   7,682 L × 0.803 kg/L = 6,169 kg
still needed:   22,300 kg − 6,169 kg = 16,131 kg
litres to add:  16,131 kg ÷ 0.803 kg/L = 20,088 L
```

The aircraft left with about 10,100 kg of fuel, less than half of what it needed.

Nothing in the numbers shows the mistake. The words written next to the numbers show it at once.

**How do you catch a wrong answer when every step of the calculation looks right?**

## Building the idea

### Step 1: A quantity is a number times a unit

"7,682 litres" is not a number. It is a number *times* a unit, exactly as $$7682\,x$$ is a number times a letter. And units obey the algebra of letters: they multiply, divide and cancel.

$$60\ \frac{\text{km}}{\text{h}} \times 2\ \text{h} = 120\ \frac{\text{km} \times \cancel{\text{h}}}{\cancel{\text{h}}} = 120\ \text{km}$$

The hours cancel like a common factor, and kilometres remain. Write the crew's first line in this way:

$$7682\ \cancel{\text{L}} \times 1.77\ \frac{\text{lb}}{\cancel{\text{L}}} = 13{,}597\ \text{lb}$$

Pounds. The unit comes out of the calculation by itself, and it is not the unit of the number in the next line. Two rules follow, and they are the whole of this step:

- **Carry the units through every line**, and let them cancel as letters would.
- **Only quantities with the same unit can be added, subtracted or compared.** Kilograms minus pounds is as meaningless as $$3x - 2y$$ "simplified" to 1.

### Step 2: Converting is multiplying by one

To change units, multiply by a fraction whose top and bottom are the same quantity in different units. Such a fraction equals 1, so the quantity does not change. Only its name does.

$$1 = \frac{1000\ \text{m}}{1\ \text{km}} = \frac{1\ \text{h}}{3600\ \text{s}}$$

Choose each fraction so that the unit you want to remove cancels. 90 km/h in metres per second:

$$\begin{aligned} &90\ \frac{\cancel{\text{km}}}{\cancel{\text{h}}} \times \frac{1000\ \text{m}}{1\ \cancel{\text{km}}} \times \frac{1\ \cancel{\text{h}}}{3600\ \text{s}} \\[4pt] &\quad = \frac{90 \times 1000}{3600}\ \frac{\text{m}}{\text{s}} = 25\ \frac{\text{m}}{\text{s}} \end{aligned}$$

You never have to remember whether to multiply or divide. If you put a fraction in upside down, the units refuse to cancel, and you see km²/m on the paper.

**Squared and cubed units need the factor squared and cubed.** A square metre is 100 cm along each side, so it holds $$100 \times 100 = 10{,}000$$ square centimetres, not 100.

{% include figure.html name="units-square-metre" caption="One square metre, cut into squares of 10 cm by 10 cm. There are 100 of them, and each holds 100 square centimetres." %}

In symbols the algebra does it for you: $$1\ \text{m}^2 = (100\ \text{cm})^2 = 100^2\ \text{cm}^2 = 10{,}000\ \text{cm}^2$$. In the same way $$1\ \text{m}^3 = 100^3\ \text{cm}^3$$, a million, and since a litre is 1,000 cm³, a cubic metre holds 1,000 litres.

### Step 3: Check one: the units

Before trusting any result, ask: **does the answer have the unit it should have?**

This check also works on formulas that you half remember. Is the time of one swing of a pendulum of length L given by $$2\pi\sqrt{\frac{L}{g}}$$ or by $$2\pi\sqrt{\frac{g}{L}}$$? Here g is the acceleration of gravity, in m/s². (It says how much faster a falling thing gets in every second: 9.81 metres per second, *per second*. That is where the square comes from.) Work out the unit under the root:

$$\frac{L}{g}:\ \frac{\text{m}}{\text{m}/\text{s}^2} = \text{s}^2 \qquad\qquad \frac{g}{L}:\ \frac{\text{m}/\text{s}^2}{\text{m}} = \frac{1}{\text{s}^2}$$

The root of the first is seconds. The root of the second is "per second". A time must be in seconds, so the first is right. (The number $$2\pi$$ has no unit, so the check says nothing about it.)

### Step 4: Check two: the size

Ask: **is the answer about as big as it should be?** For that you need a rough answer, found in your head, before or after the exact one. The method:

1. Round every number to **one significant figure**, the first digit that is not zero.
2. Do the arithmetic with the digits, and count the powers of ten separately.

$$\frac{4870 \times 0.0312}{19.6} \approx \frac{5000 \times 0.03}{20} = \frac{150}{20} = 7.5$$

The exact value is 7.75. The estimate will not tell you whether the third digit is right. It tells you at once that 77.5 or 0.775 must be a slip of the decimal point, and that is the most common slip there is.

The same method answers questions for which there is no exact data. How many times does a heart beat in a lifetime? About 70 beats a minute, 60 minutes, 24 hours, 365 days, 80 years:

$$
\begin{aligned}
70 \times 60 \times 24 \times 365 \times 80 &\approx 7 \times 6 \times 2 \times 4 \times 8 \times 10^{1+1+1+2+1} \\
&\approx 2700 \times 10^6 \approx 3 \times 10^9
\end{aligned}
$$

About three billion. Nobody needs the fourth digit of that, and the estimate took less time than finding a calculator.

### Step 5: Check three: special cases

Ask: **does the formula give the right answer in a case where I already know the answer?** Good cases to try are zero, one, two equal values, and something very large. A relative of this check: **push one input up and see whether the answer moves the way it should.**

Take the formula from the last lesson for the average speed over two equal distances, $$\dfrac{2ab}{a + b}$$.

- Both speeds equal, $$b = a$$: $$\dfrac{2a^2}{2a} = a$$. Of course: the same speed all the way.
- One speed zero, $$b = 0$$: the result is 0. Right again: you never arrive, so no speed counts as your average.
- Raise b: with a = 40 the result is 48 for b = 60, and 60 for b = 120. It rises, as it should.

A formula that fails one such test is wrong, however it was obtained.

### Step 6: Check four: back into the question

Ask: **does my answer, put back into the original problem, do what the problem said?** You have used this check since the first lesson. Three points make it sharp:

- Go back to the **original wording**, not to your first equation. If the equation was set up wrongly, the answer will satisfy the equation and not the problem.
- Where you can, reach the answer by a **second route**: a different method, a graph, adding up the parts.
- Ask whether the answer is **possible at all**: a negative length, 115 points out of 100, 2 tiles for a floor.

### Step 7: How many digits to report

A calculator gives $$3.57 \times \sqrt{1.7} = 4.654710517$$. If 1.7 m was measured to the nearest 10 cm, the true height is somewhere between 1.65 and 1.75, and the result is somewhere between 4.59 and 4.72. Only the first two digits mean anything. Reporting ten of them claims a precision that is not there.

A working rule: **a result is as good as its weakest input.** The significant figures of a number are its digits from the first one that is not zero: 4.2 has two, 0.0312 has three, 13.02 has four. Give about as many significant figures as the least precise number that went in. And round only at the very end. During the calculation keep a digit or two more, because rounding at every step lets small errors pile up.

## Why it works

**Why units behave like letters.** A length of 3 m is the product $$3 \times \text{m}$$, where m stands for a fixed length, the metre. Products follow the rules of algebra whatever the factors stand for. So units multiply, divide and cancel exactly as letters do, and "multiplying by one" is the ordinary rule for equivalent fractions.

**Why you cannot add metres to seconds.** Suppose a formula contained $$L + t$$. Change the unit of length from metres to centimetres: the first term becomes 100 times as large and the second does not change. The sum would mean something different for every choice of unit, which is to say nothing at all. A formula about the real world must hold whichever units you use, and that forces every term of a sum to have the same unit.

**Why a rough estimate lands close.** Rounding to one significant figure changes each factor by less than a third, usually much less, and some factors are rounded up while others are rounded down. In a product these changes largely cancel, so the estimate is normally within a factor of 2 of the truth. That is far better than is needed to catch an error of a factor of 10.

**What a check can and cannot do.** A claim such as "this formula is right" is a claim about *every* case. One case in which it fails destroys it. One case in which it holds proves nothing. So a failed check is certain, and a passed check is only encouraging. Each check is a net with its own mesh:

| Check | Catches | Lets through |
| --- | --- | --- |
| Units | a wrong conversion, a formula turned upside down, adding unlike things | wrong numbers, wrong pure factors such as 2 or π |
| Size | a slipped decimal point, a wrong power of ten, a mistyped key | errors of 20% or 30% |
| Special cases | a wrong form, a wrong sign | forms that happen to agree at the cases you chose |
| Back into the question | slips in the algebra, extraneous solutions | a misreading that you repeat when checking |

No single net is fine enough, and that is the reason to use all four.

<div class="callout callout-tip" markdown="1">
**Make it a routine.** After every calculation in this track, and after every one that matters outside it: **units, size, a special case, back into the question.** Together they take about a minute. The crew at Montreal checked their arithmetic twice, with the same method both times. Repeating a calculation is not a check. A check comes at the answer from a different side.
</div>

## Worked by hand

### Example 1: Filling a pool

A garden hose delivers 15 litres a minute. How long does it take to fill a pool 8 m long, 4 m wide and 1.5 m deep?

**Asked.** A time. Minutes will come out first, and something more readable should go in the answer.

**Plan.** Volume of the pool in cubic metres, then in litres, then divide by the rate, carrying the units.

**Work.**

$$\begin{aligned} V &= 8\ \text{m} \times 4\ \text{m} \times 1.5\ \text{m} = 48\ \text{m}^3 \\[4pt] &= 48\ \cancel{\text{m}^3} \times \frac{1000\ \text{L}}{1\ \cancel{\text{m}^3}} = 48{,}000\ \text{L} \end{aligned}$$

$$\begin{aligned} t &= \frac{48{,}000\ \cancel{\text{L}}}{15\ \cancel{\text{L}}/\text{min}} = 3200\ \text{min} \\[4pt] &= 3200\ \cancel{\text{min}} \times \frac{1\ \text{h}}{60\ \cancel{\text{min}}} \approx 53.3\ \text{h} \end{aligned}$$

**Close.** *Units:* litres divided by litres per minute leaves minutes. *Size:* about 1,000 litres an hour (15 × 60 is 900), and about 50,000 litres to fill, so about 50 hours. It fits. *Special case:* a hose twice as strong would halve the time, and in the formula the rate is in the denominator, so it does. *Back into the question:* 53.3 h × 60 × 15 L is about 48,000 L. The pool takes about 53 hours to fill, a little over two days.

### Example 2: Copying a disk

You have to copy 2 terabytes of data over a line that carries 100 megabits per second. How long does it take?

**Asked.** A time, in hours.

**Plan.** Amount divided by rate, once both are in the same unit. Look hard at the two units before you start: they are not the same kind of "mega" thing.

<details class="check" markdown="1">
<summary>Your move: what is different about the two units, apart from tera and mega? Then open.</summary>

The data is in **bytes** and the line is in **bits**. A byte is 8 bits. The amount to send is

$$2\ \text{TB} = 2 \times 10^{12}\ \cancel{\text{bytes}} \times \frac{8\ \text{bits}}{1\ \cancel{\text{byte}}} = 1.6 \times 10^{13}\ \text{bits}$$

and the rate is $$100\ \text{Mbit/s} = 10^8$$ bits per second.

</details>

<details class="check" markdown="1">
<summary>Your move: divide, and convert to hours. Then open.</summary>

$$\begin{aligned} t &= \frac{1.6 \times 10^{13}\ \text{bits}}{10^{8}\ \text{bits/s}} = 1.6 \times 10^5\ \text{s} \\[4pt] &= \frac{160{,}000\ \text{s}}{3600\ \text{s/h}} \approx 44\ \text{h} \end{aligned}$$

</details>

**Close.** *Units:* bits over bits per second leaves seconds. *Size:* a day has 86,400 seconds, about $$10^5$$, so $$1.6 \times 10^5$$ seconds is a little under two days, and 44 hours is that. *The slip to expect:* without the factor 8 the answer is 5.6 hours, and you would promise the data for the same afternoon. The copy takes about 44 hours.

### Example 3: Three formulas, and no time to derive one

A colleague's spreadsheet needs the average speed for a trip of two equal distances at speeds a and b. Three formulas are going around the office:

$$\text{(1)}\ \ \frac{a + b}{2} \qquad\qquad \text{(2)}\ \ \frac{2ab}{a + b} \qquad\qquad \text{(3)}\ \ \sqrt{ab}$$

Suppose you had not seen the last lesson. Decide which one is right using checks alone.

Here is the plan. Work it before you open the solution.

**Plan.** Run each check on all three, and watch which checks separate them and which do not.

<details class="check" markdown="1">
<summary>Solution</summary>

**Units.** With a and b in km/h: (1) is a speed. (2) is speed times speed over speed, a speed. (3) is the root of a speed squared, a speed. **All three pass.** The unit check cannot tell them apart.

**Special case, equal speeds.** With $$b = a$$: (1) gives a. (2) gives $$\frac{2a^2}{2a} = a$$. (3) gives $$\sqrt{a^2} = a$$. **All three pass again.** This case was too easy: any sensible average of a and a is a.

**Special case, one speed zero.** With $$b = 0$$ you never arrive, so the average must be 0. (1) gives $$\frac{a}{2}$$. **Wrong.** (2) gives 0. (3) gives 0. Formula (1) is out.

**Special case, one speed enormous.** Let the way back take almost no time. Then the whole trip, twice the distance, takes the time of the way out, so the average must be close to $$2a$$. In (2), for very large b the sum $$a + b$$ is practically b, so $$\frac{2ab}{a + b}$$ is practically $$\frac{2ab}{b} = 2a$$. Right. In (3), $$\sqrt{ab}$$ grows without limit as b grows. **Wrong.** Formula (3) is out.

**Back into a question with numbers.** 120 km at 40 km/h and 120 km at 60 km/h take 3 h and 2 h, so the true average is $$240 \div 5 = 48$$. Formula (2) gives $$\frac{4800}{100} = 48$$. For comparison, (1) gives 50 and (3) gives about 49.0.

**The wrong turn** would have been to stop after the first two checks, with all three formulas "confirmed". A check that every candidate passes has told you nothing. The useful special cases are the ones in which the candidates *disagree*, and in which you know the true answer for a reason of your own.

**Close.** Formula (2) is the only one that survives. That is still not a proof that it is right. It is a good reason to trust it, and the proof is in the last lesson.

</details>

## What people get wrong

- **Converting an area or a volume with the plain factor.** $$1\ \text{m}^2$$ is 10,000 cm², and $$1\ \text{m}^3$$ is 1,000 litres. *How to notice:* write $$(100\ \text{cm})^2$$ and let the algebra square the 100.
- **Multiplying where you should divide.** *How to notice:* write the units. Upside down, they do not cancel.
- **Dropping the units during the work and attaching them at the end by hope.** That is what happened at Montreal.
- **Bits and bytes, kilowatts and kilowatt-hours, miles and kilometres.** Names that sound alike for things that differ by a factor, or in kind. A kilowatt is a rate, and a kilowatt-hour is an amount.
- **Adding a conversion's offset to a difference.** A temperature of 10 °C is 50 °F. A *rise* of 10 °C is a rise of 18 °F: the +32 belongs to temperatures, not to differences.
- **Ten digits from two-digit data.** See Step 7.
- **Rounding in the middle of a calculation.** Round once, at the end.
- **Taking a passed check for a proof.** See Example 3.
- **Checking by doing the same thing again.** The same method repeats the same mistake.

## Your turn

Close each one with the checks that apply: units, size, a special case, back into the question.

### Warm-up

**1.** Convert: (a) 72 km/h to m/s   (b) 2.5 m² to cm²   (c) one day to seconds   (d) 0.3 litres to cm³

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** $$72\ \dfrac{\text{km}}{\text{h}} \times \dfrac{1000\ \text{m}}{1\ \text{km}} \times \dfrac{1\ \text{h}}{3600\ \text{s}} = 20$$ m/s

**(b)** $$2.5 \times (100\ \text{cm})^2 = 2.5 \times 10{,}000\ \text{cm}^2 = 25{,}000$$ cm²

**(c)** $$24\ \text{h} \times 60\ \dfrac{\text{min}}{\text{h}} \times 60\ \dfrac{\text{s}}{\text{min}} = 86{,}400$$ s

**(d)** A litre is 1,000 cm³, so $$0.3 \times 1000 = 300$$ cm³.

**Check.** (a) A useful one to keep: divide km/h by 3.6 to get m/s. 72 ÷ 3.6 = 20. (b) Size: a sheet of 2.5 m² is large, and a square centimetre is small, so tens of thousands is right and 250 is not.

**Answer:** (a) 20 m/s, (b) 25,000 cm², (c) 86,400 s, (d) 300 cm³

</details>

**2.** Estimate in your head, to one significant figure: (a) $$487 \times 0.0312$$   (b) $$6120 \div 0.0195$$   (c) $$19.2^2 \times 3.14$$

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** $$500 \times 0.03 = 15$$

**(b)** $$6000 \div 0.02 = 300{,}000$$. Dividing by a small number gives a large one: dividing by 0.02 is multiplying by 50.

**(c)** $$20^2 \times 3 = 1200$$

**Check.** The exact values are 15.19, about 313,800 and about 1,158. Each estimate is within a few percent.

**Answer:** (a) about 15, (b) about 300,000, (c) about 1,200

</details>

**3.** Here s is a distance in m, v a speed in m/s, t a time in s and a an acceleration in m/s². Which of these formulas cannot be right, by their units alone? (a) $$s = vt + at$$   (b) $$v^2 = 2as$$   (c) $$t = \sqrt{\dfrac{2s}{a}}$$   (d) $$s = \dfrac{v}{t}$$

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** $$vt$$ is $$\frac{\text{m}}{\text{s}} \times \text{s} = \text{m}$$. $$at$$ is $$\frac{\text{m}}{\text{s}^2} \times \text{s} = \frac{\text{m}}{\text{s}}$$. A distance plus a speed: **cannot be right.**

**(b)** Left: $$\frac{\text{m}^2}{\text{s}^2}$$. Right: $$\frac{\text{m}}{\text{s}^2} \times \text{m} = \frac{\text{m}^2}{\text{s}^2}$$. Passes.

**(c)** Under the root: $$\text{m} \div \frac{\text{m}}{\text{s}^2} = \text{s}^2$$. Its root is s. Passes.

**(d)** $$\frac{\text{m}}{\text{s}} \div \text{s} = \frac{\text{m}}{\text{s}^2}$$, not m: **cannot be right.**

**Check.** (b) and (c) are in fact correct formulas for motion from rest with steady acceleration. The unit check could not have told you that. It can only clear a formula of one kind of error.

**Answer:** (a) and (d) cannot be right

</details>

**4.** A room is measured as 4.2 m by 3.1 m, each to the nearest 10 cm. (a) What does the calculator give for the area? (b) Between which values does the true area lie? (c) How should the area be reported?

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** $$4.2 \times 3.1 = 13.02$$ m².

**(b)** "To the nearest 10 cm" means that the true sides lie between 4.15 and 4.25, and between 3.05 and 3.15.

$$4.15 \times 3.05 \approx 12.66 \qquad 4.25 \times 3.15 \approx 13.39$$

**(c)** The area is known only to within about 0.4 m² either way. Report **13 m²**. The digits "02" in 13.02 say nothing about the room.

**Check.** Two significant figures went in, and two come out.

**Answer:** (a) 13.02 m², (b) between about 12.66 and 13.39 m², (c) 13 m²

</details>

**5.** Somebody claims that a flat ring with outer radius R and inner radius r has the area $$\pi(R - r)^2$$. (a) Test the claim with $$r = 0$$ and with $$r = R$$. (b) Test it with $$R = 2$$ and $$r = 1$$, where you can work out the true area from two circles. (c) What is the right formula?

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** With $$r = 0$$ the ring is a full disc, and the claim gives $$\pi R^2$$. Correct. With $$r = R$$ the ring has no width, and the claim gives 0. Correct. The units are right too: a length squared.

**(b)** The true area is the large disc minus the small one: $$\pi \times 2^2 - \pi \times 1^2 = 3\pi$$. The claim gives $$\pi(2 - 1)^2 = \pi$$. **Wrong, by a factor of 3.**

**(c)** Large disc minus small disc: $$\pi R^2 - \pi r^2 = \pi(R^2 - r^2)$$. The claim confused $$R^2 - r^2$$ with $$(R - r)^2$$.

**Check.** The right formula at the special cases: $$r = 0$$ gives $$\pi R^2$$, and $$r = R$$ gives 0. It passes the same two tests, which is exactly why those two tests could not tell the formulas apart.

**Answer:** (a) the claim passes both, (b) it fails: π against the true 3π, (c) $$\pi(R^2 - r^2)$$

</details>

### In the wild

**6.** A child weighs 44 pounds. A medicine is prescribed at 15 mg per kilogram of body weight per day, in three equal doses. The syrup contains 100 mg in every 5 mL. How many mL is one dose? (1 kg is about 2.2 pounds.)

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** A volume in mL per dose.

**Work.** Carry every unit.

$$44\ \cancel{\text{lb}} \times \frac{1\ \text{kg}}{2.2\ \cancel{\text{lb}}} = 20\ \text{kg}$$

$$\begin{aligned} &20\ \cancel{\text{kg}} \times 15\ \frac{\text{mg}}{\cancel{\text{kg}}\ \text{day}} = 300\ \frac{\text{mg}}{\text{day}} \\[4pt] &\frac{300\ \text{mg/day}}{3\ \text{doses/day}} = 100\ \frac{\text{mg}}{\text{dose}} \end{aligned}$$

$$100\ \cancel{\text{mg}} \times \frac{5\ \text{mL}}{100\ \cancel{\text{mg}}} = 5\ \text{mL per dose}$$

**Check.** *Units:* every line ended in the unit it should. *The slip to expect:* using 44 as if it were kilograms gives 11 mL, more than twice the dose. It is the Gimli mistake with a child at the other end of it.

**Answer:** 5 mL per dose

</details>

**7.** A film of 4.7 gigabytes must reach a cinema within 10 minutes. How many megabits per second must the line carry?

<details class="check" markdown="1">
<summary>Solution</summary>

**Work.**

$$4.7 \times 10^9\ \text{bytes} \times 8\ \frac{\text{bits}}{\text{byte}} = 3.76 \times 10^{10}\ \text{bits}$$

$$\frac{3.76 \times 10^{10}\ \text{bits}}{10\ \cancel{\text{min}}} \times \frac{1\ \cancel{\text{min}}}{60\ \text{s}} \approx 6.27 \times 10^7\ \frac{\text{bits}}{\text{s}}$$

**Check.** *Size:* 63 megabits per second is about 8 megabytes per second, or 480 megabytes in a minute. In 10 minutes that is 4,800 megabytes, a little more than the film. It fits. Without the factor 8 the answer would be about 8, and the film would still be on its way when the audience goes home.

**Answer:** about 63 megabits per second

</details>

**8.** In the United States the fuel use of a car is given in miles per gallon. In Europe it is given in litres per 100 km. (a) Convert 30 miles per gallon. (1 mile is 1.609 km, and 1 US gallon is 3.785 litres.) (b) A second car makes 60 miles per gallon. Is its European figure twice as large or half as large?

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** First turn miles per gallon into kilometres per litre:

$$30\ \frac{\text{mi}}{\text{gal}} \times \frac{1.609\ \text{km}}{1\ \text{mi}} \times \frac{1\ \text{gal}}{3.785\ \text{L}} \approx 12.75\ \frac{\text{km}}{\text{L}}$$

The European figure is the other way up, litres per distance. Turn the fraction over:

$$\frac{1\ \text{L}}{12.75\ \cancel{\text{km}}} \times 100\ \cancel{\text{km}} \approx 7.84\ \text{L}$$

for every 100 km.

**(b)** Half as large: about 3.92 L per 100 km. One measure is distance per fuel and the other is fuel per distance, so when one doubles the other halves.

**Check.** *Size:* 12.75 km per litre means 100 km needs about 8 litres. *Special case:* a car that used no fuel at all would have an endless number of miles per gallon and 0 litres per 100 km. The two scales run in opposite directions, and the units told you so before any arithmetic.

**Answer:** (a) about 7.84 litres per 100 km, (b) half as large, about 3.92

</details>

**9.** A newspaper writes: "The national debt of 1.2 trillion comes to 1,800 for each of the country's 67 million citizens." (A trillion is $$10^{12}$$.) Is the figure right?

<details class="check" markdown="1">
<summary>Solution</summary>

**Work.** Estimate first: $$\dfrac{10^{12}}{7 \times 10^7}$$ is $$\dfrac{1}{7} \times 10^5$$, about 14,000 for one trillion, so somewhat more for 1.2 trillion. Exactly:

$$\frac{1.2 \times 10^{12}}{6.7 \times 10^{7}} \approx 0.179 \times 10^5 = 17{,}900$$

The newspaper's digits, 1-8, are right, and its figure is ten times too small.

**Check.** *Back into the question:* 1,800 times 67 million is about 120 billion, a tenth of the debt.

**Answer:** no: it is about 17,900 per citizen, ten times the printed figure

</details>

**10.** Electricity costs 0.30 per kilowatt-hour. (a) A kettle of 2 kilowatts runs for 3 minutes. What does that cost? (b) A router draws 5 watts all year round. What does that cost in a year?

<details class="check" markdown="1">
<summary>Solution</summary>

A kilowatt (kW) is a rate of using energy. A kilowatt-hour (kWh) is an amount of energy: one kilowatt for one hour. Energy is rate times time.

**(a)** $$2\ \text{kW} \times 3\ \text{min} \times \dfrac{1\ \text{h}}{60\ \text{min}} = 0.1\ \text{kWh}$$, and $$0.1\ \text{kWh} \times 0.30\ \dfrac{1}{\text{kWh}} = 0.03$$.

**(b)** A year has $$24 \times 365 = 8760$$ hours.

$$\begin{aligned} &5\ \text{W} \times 8760\ \text{h} = 43{,}800\ \text{Wh} = 43.8\ \text{kWh} \\[4pt] &43.8 \times 0.30 = 13.14 \end{aligned}$$

**Check.** *Size:* the router uses 400 times less power than the kettle and runs about 175,000 times longer than 3 minutes, so it should cost about 440 times as much: $$0.03 \times 440 \approx 13$$. It fits.

**Answer:** (a) 0.03, (b) about 13.14 a year

</details>

### Stretch

**11.** Find the mistake, and say which check would have caught it in ten seconds.

"A floor of 3.5 m by 4.2 m is to be tiled with tiles of 30 cm by 30 cm. The floor has 14.7 m², which is 1,470 cm². One tile has 900 cm². So $$1470 \div 900 = 1.6$$: two tiles are enough."

<details class="check" markdown="1">
<summary>Solution</summary>

A square metre has $$100^2 = 10{,}000$$ cm², not 100. The floor has 147,000 cm²:

$$147{,}000 \div 900 \approx 163.3$$

so at least 164 tiles. In practice you lay 12 rows of 14, which is 168, because the strips that are cut off the last row are too narrow to use.

**The check.** *Size*, or simply sense: nobody tiles a room with two tiles of 30 cm. A second route confirms the right number: along 3.5 m fit about $$350 \div 30 \approx 11.7$$ tiles, along 4.2 m exactly 14, and $$11.7 \times 14 \approx 164$$.

**Answer:** at least 164 tiles, and 168 if the strips that are cut off are not used

</details>

**12.** A long wave in water that is shallow compared with its length, such as a tsunami in the open ocean, travels at a speed v that depends only on the depth h of the water, in metres, and on the acceleration of gravity g, in m/s². (a) Find the only way to combine h and g into a speed. (b) Units cannot supply a pure number in front. For this wave the number is 1. How fast does a tsunami cross an ocean 4,000 m deep, in km/h? Use $$g = 9.81$$ m/s².

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** Try $$v = h^p g^q$$ and compare units. The right side has the unit

$$\text{m}^p \times \left(\frac{\text{m}}{\text{s}^2}\right)^q = \frac{\text{m}^{p + q}}{\text{s}^{2q}}$$

A speed is $$\frac{\text{m}}{\text{s}}$$. So the exponents must satisfy a small [system](/math/algebra-refresher/systems-of-linear-equations/):

$$\begin{aligned} p + q &= 1 && \text{metres} \\ 2q &= 1 && \text{seconds} \end{aligned}$$

$$q = \frac{1}{2}$$ and $$p = \frac{1}{2}$$. So $$v = h^{1/2} g^{1/2} = \sqrt{gh}$$.

**(b)** $$v = \sqrt{9.81 \times 4000} = \sqrt{39{,}240} \approx 198$$ m/s. In km/h: $$198 \times 3.6 \approx 713$$.

**Check.** *Units:* $$\sqrt{\frac{\text{m}}{\text{s}^2} \times \text{m}} = \frac{\text{m}}{\text{s}}$$. *Size:* $$\sqrt{40{,}000} = 200$$. *Special cases:* deeper water gives a faster wave, and no depth gives no wave. The speed is that of a passenger jet, which is why a tsunami crosses an ocean in hours. It also explains its danger at the coast: as h shrinks the front slows down, the water behind catches up, and the wave piles up.

**Answer:** (a) $$v = \sqrt{gh}$$, (b) about 198 m/s, which is about 713 km/h

</details>

## In a paper

In 1947 a series of photographs of the first atomic test, of July 1945, was made public. Each picture was marked with the time since the explosion and with a scale of length. The energy of the explosion was still secret. The British physicist G. I. Taylor measured the radius of the fireball on the pictures, and in 1950 he published the energy. His tool was the one from problem 12.

Taylor argued that soon after the explosion the radius R of the fireball can depend on only three things: the energy E that was released, the density $$\rho$$ of the air around it, and the time t. Their units, with energy in joules:

$$E:\ \frac{\text{kg}\ \text{m}^2}{\text{s}^2} \qquad \rho:\ \frac{\text{kg}}{\text{m}^3} \qquad t:\ \text{s}$$

There is exactly one way to combine them into a length. In today's notation:

> $$R = C \left( \frac{E\,t^2}{\rho} \right)^{1/5}$$
>
> after G. I. Taylor, *The Formation of a Blast Wave by a Very Intense Explosion. II. The Atomic Explosion of 1945*, Proceedings of the Royal Society A 201, 1950

Check the units inside the bracket, and the reason for the odd power appears:

$$\frac{E\,t^2}{\rho}:\quad \frac{\text{kg}\ \text{m}^2}{\text{s}^2} \times \text{s}^2 \times \frac{\text{m}^3}{\text{kg}} = \text{m}^5$$

Kilograms cancel, seconds cancel, and metres to the fifth power remain. The fifth root of that is a length. C is a pure number, which units cannot give. Taylor calculated it from the physics of air and found it close to 1.

Now solve for the energy, with $$C = 1$$. Raise both sides to the fifth power and rearrange:

$$R^5 = \frac{E\,t^2}{\rho} \quad\text{so}\quad E = \frac{\rho\,R^5}{t^2}$$

One of the measurements: at $$t = 0.062$$ s the radius was 185 m. The density of air is about 1.25 kg/m³.

$$\begin{aligned} E &\approx \frac{1.25 \times 185^5}{0.062^2} \\[4pt] &= \frac{1.25 \times 2.17 \times 10^{11}}{3.84 \times 10^{-3}} \\[4pt] &\approx 7.0 \times 10^{13}\ \text{joules} \end{aligned}$$

A thousand tons of the explosive TNT release about $$4.2 \times 10^{12}$$ joules, so this is about 17 thousand tons of TNT. Taylor's published figure was 16,800 tons. The figure that was measured in 1945, from the debris, was 18,600 tons. It was later revised to 21,000, and in 2021 a new analysis of the debris gave about 24,800. Three careful determinations of one explosion differ by a third, and Taylor's estimate from a few photographs is close to all of them.

Run the checks. *Units:* done above. *Size:* estimate $$185^5$$ as $$2^5 \times 10^{10} = 3.2 \times 10^{11}$$ and $$0.062^2$$ as $$4 \times 10^{-3}$$, which gives $$10^{14}$$ joules, the same order of magnitude. *Special case and direction:* more energy gives a larger fireball, denser air a smaller one, and the fireball grows with time, all as they should. Three symbols, their units, and one line of algebra recovered a military secret from a set of photographs.

## In code

Optional. A quantity that carries its units, so that the machine refuses what the crew at Montreal did.

```python
class Quantity:
    """A number with units. The units are a dictionary such as {"kg": 1, "L": -1} for kg/L."""

    def __init__(self, value: float, **units: int) -> None:
        self.value = value
        self.units = {name: power for name, power in units.items() if power != 0}

    def __mul__(self, other: "Quantity") -> "Quantity":
        units = dict(self.units)
        for name, power in other.units.items():
            units[name] = units.get(name, 0) + power      # multiplying adds exponents
        return Quantity(self.value * other.value, **units)

    def __truediv__(self, other: "Quantity") -> "Quantity":
        inverse = Quantity(1 / other.value, **{name: -power for name, power in other.units.items()})
        return self * inverse

    def __sub__(self, other: "Quantity") -> "Quantity":
        if self.units != other.units:
            raise TypeError(f"cannot subtract {other.units} from {self.units}")
        return Quantity(self.value - other.value, **self.units)

    def __repr__(self) -> str:
        return f"{self.value:,.0f} {self.units}"


def main() -> None:
    needed = Quantity(22_300, kg=1)
    in_tanks = Quantity(7_682, L=1)

    right = in_tanks * Quantity(0.803, kg=1, L=-1)
    print("on board:", right)
    print("to add:  ", (needed - right) / Quantity(0.803, kg=1, L=-1))

    wrong = in_tanks * Quantity(1.77, lb=1, L=-1)
    print("the crew's product:", wrong)
    try:
        print(needed - wrong)
    except TypeError as error:
        print("refused:", error)


if __name__ == "__main__":
    main()
```

The program prints 6,169 kg on board and 20,089 litres to add. That is one litre more than at the top of the page, where 6,169 was rounded before the subtraction: a small case of the rule to round only at the end. For the crew's version it prints `refused: cannot subtract {'lb': 1} from {'kg': 1}`. Notice how multiplication handles units: it adds the exponents, which is the first rule of the [lesson on powers](/math/algebra-refresher/powers-roots-scientific-notation/). Libraries for scientific computing offer exactly this, with all the conversions built in.

Use the class to redo Example 1. What units does the pool's volume divided by the hose's rate come out in, if you enter the rate as `Quantity(15, L=1, min=-1)` and the volume as `Quantity(48_000, L=1)`?

<details class="check" markdown="1">
<summary>Answer</summary>

`3,200 {'min': 1}`: the litres cancel (their exponent becomes 0 and is dropped), and dividing by "per minute" leaves minutes.

</details>
