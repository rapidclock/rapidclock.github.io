---
title: "Rotating Arrows"
description: "A fan on a roof shakes because one spot of its wheel is too heavy, and nobody can see where. Two short runs and one division of complex numbers find the place and the weight. This lesson shows why a swing fits into a single complex number, how swings are added, delayed and differentiated by arithmetic, why every spring, coil and thermometer answers a swing by one multiplication, what the real part has to do with energy, and how a swing dies out. With it you balance the fan, drive smoothly over a rough road, calm a weighing scale, bury a water pipe at the right depth, and read how a neural network remembers."
level: Intermediate
time: 150 min
math: true
prereqs:
  - /math/complex-numbers/trigonometry-from-exponentials/
  - /math/complex-numbers/eulers-formula/
  - /math/trigonometry/adding-waves/
next:
  - /math/complex-numbers/fundamental-theorem-of-algebra/
---

## The problem

On the roof of a bakery a big fan draws the hot air out. For a week it has been shaking, and the bearing will not last long. One spot of the wheel is heavier than the rest, perhaps because dough dust has caked on a blade. A small weight on the opposite side would cure it. But where is the heavy spot, and how heavy is it? The wheel looks the same all round.

The technician paints a mark on the rim and puts a sensor on the bearing. The sensor says how fast the bearing moves to and fro. A lamp catches the mark each time it passes the sensor. So the technician knows two things about the shaking: how strong it is, and how far the top of each swing lies before or after the passing of the mark.

- **First run.** The bearing swings with 6.00 millimetres per second, and the top comes 16.26° ahead of the mark.
- **Second run.** The technician stops the fan and clips a trial weight of 20 grams to the rim, right at the mark. Then the fan runs again, exactly as fast as before. Now the bearing swings with 8.99 millimetres per second, 4.59° behind the mark.

That is all. The weight has made things worse. In lesson 6.11 a machine in a workshop measured the pull of the heavy spot itself, and the rest was easy. Here the sensor does not feel the pull. Between the wheel and the sensor lie an axle, a bearing, a steel frame and a roof. They weaken the shaking and pass it on late, and nobody knows by how much.

{% include figure.html name="rot-fan" caption="The fan, seen along its axle. Angles on the rim are counted from the painted mark, in the direction in which the wheel turns. On the right, the two records of the sensor. The dashed lines are the moments at which the lamp catches the mark." %}

**Can two readings tell where a weight must go, and how heavy it must be?**

## Building the idea

### Step 1: A swing is the shadow of a turning arrow

Take an arrow of length A that turns around zero with a steady rate. At time t = 0 it has the angle φ. The rate is ω radians per second, so at time t the angle is $$\omega t + \varphi$$. By Euler's formula the tip is the complex number

$$A\,e^{i(\omega t + \varphi)} = A\cos(\omega t + \varphi) + i\,A\sin(\omega t + \varphi)$$

Now look only at the horizontal position of the tip. That is the real part, and it is a swing:

$$A\cos(\omega t + \varphi) = \text{Re}\left(A\,e^{i(\omega t + \varphi)}\right)$$

Imagine a lamp far above the arrow. The shadow of the tip on the floor runs to and fro between A and −A. Nothing in the world has to turn. A bearing moves only to and fro, a loudspeaker only in and out. But we may always **imagine** the arrow whose shadow the swing is.

Why would anybody replace a simple motion by a more complicated one? Because the arrow is the simpler of the two. The swing slows down, stops, turns round and speeds up again. The arrow does the same thing all the time.

{% include figure.html name="rot-shadow" caption="An arrow of length A turns with a steady rate. Its horizontal position, drawn downwards against the time, is the swing. The arrow has the same speed all the time. The shadow does not." %}

### Step 2: One number holds the swing

The laws of exponents take the arrow apart:

$$A\,e^{i(\omega t + \varphi)} = \underbrace{A\,e^{i\varphi}}_{C}\; e^{i\omega t}$$

The second factor only turns. It is the same for every swing with the rate ω. All that is special about **this** swing sits in the first factor, and that is one complex number:

$$C = A\,e^{i\varphi}$$

C is a photograph of the arrow at the time t = 0. Its size is the strength of the swing, and its angle says how far the swing is ahead. This number is called the **complex amplitude**, and engineers also call it a **phasor**.

Write $$C = a + bi$$ and multiply out. The real part of $$(a + bi)(\cos\omega t + i\sin\omega t)$$ is

$$a\cos\omega t - b\sin\omega t$$

Mind the minus sign. It gives a small dictionary:

| The swing | Its number |
| --- | --- |
| $$3\cos\omega t$$ | 3 |
| $$3\sin\omega t$$ | −3i |
| $$5\cos(\omega t + 53.13°)$$ | 3 + 4i |
| $$4\cos\omega t - 3\sin\omega t$$ | 4 + 3i |

The second line surprises everybody at first. The sine reaches its top a quarter turn **after** the cosine. So its arrow is a quarter turn behind, and points down.

This answers a question from lesson 7.3: a satellite dish measures a wave and writes down one complex number. It writes down C. The rate ω need not be written, because the receiver is tuned to it.

One warning before you open other books. Many physics papers let the arrow turn the other way, with $$e^{-i\omega t}$$. That is just as good, but then every number in this lesson is replaced by its conjugate. Look for the sign before you read on.

### Step 3: Adding swings is adding numbers

Two swings with the same rate act together. Their numbers are C and D. The real part of a sum is the sum of the real parts, so

$$\text{Re}\left(C e^{i\omega t}\right) + \text{Re}\left(D e^{i\omega t}\right) = \text{Re}\left((C + D)\,e^{i\omega t}\right)$$

The sum is again a swing with the rate ω, and its number is $$C + D$$. In lesson 6.11 this was a page of trigonometry. Here it is one line.

The picture says the same. Lay the two arrows tip to tail. With their sum they form a triangle. All three turn at the same rate, so the triangle turns like a piece of cardboard and never changes its shape. It is enough to look at it once, in the photograph.

{% include figure.html name="rot-triangle" caption="The arrows of two swings and their sum, at the time 0 and a little later. The triangle turns as a whole. So the sum has a fixed length, and it is a swing with the same rate." %}

Try it with $$4\cos(\omega t + 30°)$$ and $$3\cos(\omega t + 120°)$$. The numbers are

$$\begin{aligned} C &= 4e^{i\,30°} = 3.464 + 2.000i \\[4pt] D &= 3e^{i\,120°} = -1.500 + 2.598i \\[4pt] C + D &= 1.964 + 4.598i = 5\,e^{i\,66.87°} \end{aligned}$$

The sum is $$5\cos(\omega t + 66.87°)$$. The two arrows stand at a right angle, so the length had to be 5.

### Step 4: Later, and how fast

**Later.** A swing arrives τ seconds late, because it had to travel. Replace t by $$t - \tau$$:

$$C\,e^{i\omega(t - \tau)} = C\,e^{-i\omega\tau}\; e^{i\omega t}$$

So a delay multiplies the number by $$e^{-i\omega\tau}$$. The arrow is turned back, and its length stays. A tone of 50 swings per second that arrives 5 milliseconds late has made a quarter of a turn in this time, so its number is multiplied by −i.

**How fast.** Often we need the speed of a swinging thing, or the speed of the speed. Watch the arrow for a very short time h. It turns by the small angle $$\omega h$$. Its tip moves by the length $$\omega h$$ times the length of the arrow, at a right angle to it, ahead. In numbers (lesson 7.5):

$$C e^{i\omega(t + h)} - C e^{i\omega t} \approx i\omega h \cdot C e^{i\omega t}$$

Divide by h to get the change per second:

$$\boxed{\;\text{the rate of change of the swing } C \text{ is the swing } i\omega\,C\;}$$

A factor i is a quarter turn ahead, and a factor ω makes it bigger when the swinging is fast. That fits what you see: a swing is fastest in the middle, a quarter turn before it reaches its top.

Do it twice to get the rate of change of the speed, the acceleration:

$$(i\omega)^2\,C = -\omega^2\,C$$

The acceleration always points against the position. That is what a spring does.

{% include figure.html name="rot-rate" caption="Position, speed and acceleration of a swing as arrows. Each one is a quarter turn ahead of the one before. On the right, the three swings that are their shadows." %}

### Step 5: Every machine is one number

What happens to a swing between the fan wheel and the sensor? Steel bends in proportion to the force. Masses resist acceleration. Oil slows a motion in proportion to its speed. Sound comes later. Whatever the machine is made of, only four things are done to swings: they are **added**, made **larger or smaller**, **delayed**, and replaced by their **rate of change**.

Each of the four is arithmetic with the number of the swing. Adding is adding. The others are a multiplication: by a real number, by $$e^{-i\omega\tau}$$, by $$i\omega$$. If you put many of them together, you still get nothing but one multiplication:

$$\text{answer} = H \cdot C$$

H is a complex number that belongs to the machine. Its size says how strongly the machine answers, and its angle says how much earlier or later. You do not have to know what is inside. **For swings of one rate, the whole machine is one complex number.**

There is one condition. H depends on ω, because $$i\omega$$ and $$e^{-i\omega\tau}$$ do. If the fan runs faster, it is a different number.

### Step 6: Back to the roof

Now the two readings are two complex numbers. First run: 6.00 at 16.26° ahead. Second run: 8.99 at 4.59° behind.

$$\begin{aligned} V_0 &= 6.00\,e^{i\,16.26°} = 5.76 + 1.68i \\[4pt] V_1 &= 8.99\,e^{-i\,4.59°} = 8.96 - 0.72i \end{aligned}$$

The heavy spot is an arrow too. A spot with the weight u at the angle α ahead of the mark pulls outwards, and its pull goes round with the wheel. Its number is $$U = u\,e^{i\alpha}$$, in grams. The trial weight is the number 20, because it sits at the mark. Two weights on one rim pull together, so their numbers are added.

The machine turns pulls into readings by one unknown number H:

$$\begin{aligned} \text{first run:} \quad V_0 &= H\,U \\[4pt] \text{second run:} \quad V_1 &= H\,(U + 20) \end{aligned}$$

Two equations and two unknowns. Subtract the first from the second, and U is gone:

$$\begin{aligned} &20\,H = V_1 - V_0 = 3.20 - 2.40i, \\[4pt] &\text{so}\quad H = 0.16 - 0.12i \end{aligned}$$

So the steel and the roof turn 1 gram into 0.2 millimetres per second, 36.87° late. This is what the trial weight was for. It was a **known** pull, and it measured the machine. That the shaking became worse does not matter at all.

The heavy spot follows by a division:

$$\begin{aligned} U &= \frac{V_0}{H} = \frac{(5.76 + 1.68i)(0.16 + 0.12i)}{0.16^2 + 0.12^2} \\[4pt] &= \frac{0.72 + 0.96i}{0.04} = 18 + 24i \end{aligned}$$

That is $$30\,e^{i\,53.13°}$$. Thirty grams too much, 53.13° ahead of the mark. The cure is the opposite number, $$-18 - 24i$$. **Take the trial weight off, and clip 30 grams to the rim at 233.13°.**

{% include figure.html name="rot-balance" caption="Left, the readings. The arrow from the first to the second is what the trial weight did. Right, the weights on the rim. The machine turns the right picture into the left one by a turn of 36.87° and a change of size. Going back finds the heavy spot." %}

Test it: with the trial weight still on, the pull is $$18 + 24i + 20 = 38 + 24i$$, and $$H\,(38 + 24i) = 8.96 - 0.72i$$. That is the second reading.

And if the technician is not exact? Suppose the 30 grams end up at 230°. Two arrows of length 30 that miss each other by 3.13° leave $$2 \cdot 30\sin 1.565° = 1.64$$ grams. The bearing then swings with $$0.2 \cdot 1.64 = 0.33$$ millimetres per second in place of 6. Good enough for any bearing.

### Step 7: Where complex ohms come from

In lesson 7.2 you worked with coils of so many i ohms and had to take them as they came. Now you can see why.

The current from a socket swings, 50 times a second in many countries. So $$\omega = 2\pi \cdot 50 = 314.16$$ per second. Voltage and current have the numbers V and I. Three kinds of parts connect them.

- **A resistor.** The voltage is proportional to the current: $$V = R\,I$$.
- **A coil.** It resists every **change** of the current. The voltage is proportional to the rate of change: $$V = L \cdot i\omega I$$.
- **A capacitor.** It fills and empties. The current is proportional to the rate of change of the voltage: $$I = K \cdot i\omega V$$.

Solve each for $$\tfrac VI$$:

| Part | Ohms | The current is |
| --- | --- | --- |
| resistor | R | in step with the voltage |
| coil | $$i\omega L$$ | a quarter turn behind |
| capacitor | $$\tfrac{1}{i\omega K} = -\tfrac{i}{\omega K}$$ | a quarter turn ahead |

So $$V = Z\,I$$ holds for all three, with a complex number Z. The i in 9i ohms is nothing mysterious. It says "a quarter turn". And since the rules for joining parts only add voltages or currents, all formulas for resistors stay true.

The strength of a current is the length of its arrow, so $$\lvert I \rvert = \tfrac{\lvert V \rvert}{\lvert Z \rvert}$$. For a current $$a + bi$$ that is $$\sqrt{a^2 + b^2}$$, the rule that lesson 7.2 used without a reason.

### Step 8: What two swings deliver together

Power is a **product**: voltage times current, or force times speed. Here is a trap. You must not multiply the two numbers and take the real part. Lesson 7.7 showed an engineer who did it and got zero.

The mean over whole turns is

$$\boxed{\;\text{mean of the product} = \tfrac12\,\text{Re}\left(V\,\overline{I}\right)\;}$$

The bar turns the second arrow over. The product then has the size $$\lvert V \rvert\,\lvert I \rvert$$ and, as its angle, the angle **between** the two arrows. So the mean is

$$\tfrac12\,\lvert V \rvert\,\lvert I \rvert\cos(\text{angle between them})$$

Put V on the real axis, as for a socket. Then only the real part of I counts. A current that is a quarter turn ahead or behind delivers nothing on average: what it brings in one quarter of the turn, it carries back in the next.

{% include figure.html name="rot-power" caption="Voltage, current and power. In step, the power is never negative. An eighth of a turn apart, some of it flows back. A quarter of a turn apart, all of it flows back, and the mean is zero." %}

Take the lamp with a coil from lesson 7.2, with $$12 + 9i$$ ohms at 230 volts:

$$I = \frac{230}{12 + 9i} = \frac{230\,(12 - 9i)}{225} = 12.27 - 9.20i$$

(The 230 volts of a socket are not the length of the arrow but this length divided by $$\sqrt2$$. The same holds for the amperes. That is done so that the factor ½ disappears.) The lamp takes $$230 \cdot 12.267 = 2821$$ watts. The 9.20 amperes of the imaginary part swing to and fro in the cable and heat it for nothing. The capacitor of lesson 7.2 supplies them on the spot.

**The square of the light.** If both factors are the same swing C, the mean is $$\tfrac12\,C\,\overline{C} = \tfrac12\,\lvert C \rvert^2$$. The energy of a swing grows with the **square** of its size. A coating on glass throws back the arrow RC in place of C, so it throws back the share $$\lvert R \rvert^2$$ of the light. That is the square in lesson 7.5.

### Step 9: A swing that dies out

Pluck a string, let a door swing, stop a lift. The swing gets smaller and smaller. Its arrow must turn and shrink at once, and lesson 7.5 has such an arrow:

$$C\,e^{st} \quad\text{with}\quad s = a + bi, \qquad e^{st} = e^{at}\,e^{ibt}$$

The factor $$e^{at}$$ shrinks if a is negative, and $$e^{ibt}$$ turns. The tip runs inwards on a spiral. The shadow is a dying swing. And the rule of Step 4 stays true with s in place of iω. In a short time h the arrow is multiplied by $$e^{sh} \approx 1 + sh$$, so it changes by sh times itself: **the rate of change of $$e^{st}$$ is s times $$e^{st}$$.**

Now take a mass m on a spring, with a damper that brakes it. Count the position from the place where the mass comes to rest. There the spring already carries the weight, so the weight drops out, and only the changes count. The spring pulls back with k times the position. The damper brakes with c times the speed. Newton's law says that mass times acceleration equals the sum of the forces. The three numbers m, c and k are real, so an arrow obeys this law exactly when its real part and its imaginary part both do. We may calculate with the arrow. With position $$e^{st}$$, speed $$s\,e^{st}$$ and acceleration $$s^2 e^{st}$$, it reads

$$m\,s^2\,e^{st} = -k\,e^{st} - c\,s\,e^{st}$$

The factor $$e^{st}$$ is never zero. Divide by it:

$$\boxed{\;m\,s^2 + c\,s + k = 0\;}$$

A question about motion has become a quadratic equation of lesson 1.8, and its discriminant tells the story:

- **Weak damper,** $$c^2 < 4mk$$. The solutions are a mirror pair, $$s = a \pm bi$$ with $$a = -\tfrac{c}{2m}$$. The thing swings and dies out.
- **Strong damper,** $$c^2 > 4mk$$. The solutions are two negative real numbers. The thing creeps back without swinging.

Lesson 7.8 called growth and swinging two faces of one function. Here you see one face turn into the other while somebody tightens a screw on the damper.

This also explains the lift of lesson 7.3 and 7.5. It moves only up and down, and yet it has a complex rate. The two solutions belong together. Add their arrows, and the imaginary parts cancel:

$$e^{(a + bi)t} + e^{(a - bi)t} = 2e^{at}\cos bt$$

A motion along a line is **two** arrows that turn against each other, and s is the rate of one of them. The further left s lies, the faster $$e^{at}$$ dies out. The higher it lies, the faster the cabin swings.

{% include figure.html name="rot-decay" caption="Five places for s in the plane, and the motion that belongs to each. Left of the vertical axis everything dies out, on it a swing goes on for ever, right of it the motion grows. On the real axis nothing swings." %}

The lift builder also asked for an angle of at most 45° to the negative real axis. At 45°, b is as large as −a. Half a swing takes the time $$\tfrac{\pi}{b}$$, and in this time the swing shrinks to $$e^{-\pi} = 0.043$$. So the cabin runs past the floor by 4% of the first distance, and nobody notices.

## Where the formula comes from

**Why every machine is one multiplication.** Step 5 went through the parts of a machine one by one. There is a deeper reason, and it does not need the parts. It needs two promises:

1. **Sums stay sums.** If two inputs act together, the answers add. If an input is multiplied by a number, so is the answer.
2. **Later stays later.** If the same input comes τ seconds later, the same answer comes τ seconds later, and nothing else changes.

Feed the turning arrow $$e^{i\omega t}$$ into such a machine. (Feed in its real part and its imaginary part one after the other, and put the two answers together again.) Call the answer y(t). We know nothing about it yet.

Now feed in the same arrow τ seconds later. This can be read in two ways. By promise 2 the answer is $$y(t - \tau)$$. But the late arrow is $$e^{i\omega(t - \tau)} = e^{-i\omega\tau}\,e^{i\omega t}$$, the old arrow times a number. So by promise 1 the answer is $$e^{-i\omega\tau}\,y(t)$$. Both are right:

$$y(t - \tau) = e^{-i\omega\tau}\,y(t) \quad\text{for all } t \text{ and } \tau$$

Put in $$t = \tau$$. The left side is y(0), and

$$y(\tau) = y(0)\,e^{i\omega\tau}$$

The answer is the same turning arrow, times the fixed number $$H = y(0)$$. Nothing else is possible.

Read again what was used. For a turning arrow "later" is the same as "times a number". Only exponentials have this property. (The dying arrow $$e^{st}$$ of Step 9 is one of them: $$e^{s(t - \tau)} = e^{-s\tau}\,e^{st}$$. Problem 12 makes use of it.) A cosine does not have this property: $$\cos(\omega t - \omega\tau)$$ is not a multiple of $$\cos\omega t$$. That is why the arrow is simple and its shadow is not. It is also why this one function runs through electronics, optics, acoustics and quantum physics. Stage 17 builds on it.

**Why the number is unique.** Could two different numbers C and D describe the same swing? Then the swing with the number $$C - D = a + bi$$ would be zero at all times, that is $$a\cos\omega t - b\sin\omega t = 0$$. At t = 0 this says a = 0. A quarter turn later it says b = 0. So C = D.

This small fact lets you go back. When a calculation with arrows gives a number, you may read off the swing, and when two swings are equal, you may set their numbers equal. Step 9 used it, and so will every example.

**Where the ½ and the bar come from.** The real part of an arrow is half the sum of the arrow and its conjugate (lesson 7.7). So

$$\begin{aligned} &\text{Re}\left(Ve^{i\omega t}\right) \cdot \text{Re}\left(Ie^{i\omega t}\right) \\[4pt] &\quad = \frac{Ve^{i\omega t} + \overline{V}e^{-i\omega t}}{2} \cdot \frac{Ie^{i\omega t} + \overline{I}e^{-i\omega t}}{2} \\[4pt] &\quad = \frac{V\overline{I} + \overline{V}I}{4} + \frac{VI\,e^{2i\omega t} + \overline{V}\,\overline{I}\,e^{-2i\omega t}}{4} \end{aligned}$$

The second fraction is a swing with twice the rate. Over whole turns its mean is 0. The first fraction does not move at all. Its two parts are conjugates of each other, so their sum is $$2\,\text{Re}(V\overline{I})$$, and a quarter of that is $$\tfrac12\,\text{Re}(V\overline{I})$$.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Everything here follows from one line: a swing is the real part of $$C\,e^{i\omega t}$$. Put $$t - \tau$$ in place of t, and the delay factor falls out. Let the arrow turn a tiny bit, and you get iω. Only for products do you have to stop and think: write both real parts as half an arrow plus half its conjugate, and keep what does not turn.
</div>

## Worked by hand

### Example 1: Smooth driving on a rough road

A dirt road has worn into ripples, 0.8 metres from top to top. They rise 1 centimetre above the middle level and fall 1 centimetre below it. A car drives over them. One quarter of the car's body, 300 kilograms, rests on one wheel through a spring and a damper. The spring pushes with 30,000 newtons for every metre that it is pressed together, and the damper with 1,500 newtons for every metre per second.

**Asked.** How strongly does the body swing at walking pace, 4.58 kilometres per hour? How strongly at 40? And from what speed on is the ride smoother than the road?

**Plan.** Road and body are two swings with the same rate. Write their numbers as Y and X. Then turn Newton's law into an equation for X. The answer of the car is $$H = \tfrac XY$$.

**Work.** The rate first. At speed v the wheel meets $$\tfrac{v}{0.8}$$ ripples in a second, so $$\omega = 2\pi\,\tfrac{v}{0.8}$$.

Count both heights from the state of rest on a flat road. There the spring already carries the weight of the body, so the weight does not appear below. Spring and damper do not feel where the road is. They feel the **difference** between road and body. The spring pushes with $$k\,(Y - X)$$. The damper pushes in proportion to the rate of change of the difference, $$c \cdot i\omega\,(Y - X)$$. Together they accelerate the body:

$$-m\omega^2\,X = (k + i\omega c)(Y - X)$$

Bring all X to one side, and divide by m:

$$H = \frac XY = \frac{k + i\omega c}{k - m\omega^2 + i\omega c} = \frac{100 + 5i\omega}{100 - \omega^2 + 5i\omega}$$

*Walking pace.* 4.58 kilometres per hour are 1.273 metres per second, so $$\omega = 2\pi \cdot \tfrac{1.273}{0.8} = 10$$:

$$H = \frac{100 + 50i}{50i} = 1 - 2i, \qquad \lvert H \rvert = \sqrt5 = 2.24$$

The body goes up and down by 2.24 centimetres on a road with 1 centimetre. The car makes the road worse.

*40 kilometres per hour.* That is 11.11 metres per second, so $$\omega = 87.27$$:

$$\lvert H \rvert = \frac{\lvert 100 + 436.3i \rvert}{\lvert -7516 + 436.3i \rvert} = \frac{447.6}{7529} = 0.059$$

The body moves by six tenths of a millimetre.

*The limit.* The ride is as rough as the road when $$\lvert H \rvert = 1$$, so when the top and the bottom have the same size. Their imaginary parts are equal. So the real parts must have equal squares: $$100 = \omega^2 - 100$$, which gives $$\omega = \sqrt{200} = 14.14$$. The speed is $$\tfrac{14.14 \cdot 0.8}{2\pi} = 1.80$$ metres per second, or 6.5 kilometres per hour.

{% include figure.html name="rot-road" caption="Left, a quarter of a car on the ripples. Right, how strongly the body answers at each speed, for three dampers. All three curves go through the same point at 6.5 kilometres per hour." %}

**Close.** Test the formula where you know the answer. At crawling speed, ω is nearly 0 and H is nearly 1: the body simply follows the road. That is right.

The limit does not contain c. So it is the same for every damper, and the picture shows it. A stiffer damper helps below the limit and makes the ride **harder** above it. Every car is a compromise between the two.

People who live on such roads know the result: "Drive faster, and it gets smooth." The calculation agrees, for the body. It says nothing about the wheel. At 40 kilometres per hour the wheel hammers over fourteen ripples a second and hardly touches the ground, so the car steers and brakes badly. Smooth is not the same as safe.

### Example 2: The scale that will not come to rest

A warehouse weighs parcels on a platform scale. Platform and parcel together have 50 kilograms and stand on a spring with k = 5,050 newtons per metre. A small damper brakes with c = 100 newtons for each metre per second. Each time a parcel is put down, the display swings around the right value, and the workers wait.

**Asked.** How long does it take until the swing has shrunk to 1%? What damper brings that down to 1 second?

**Plan.** Step 9 turns the motion into a quadratic equation for s. The real part of s says how fast the swing dies out.

**Work.** Divide $$m\,s^2 + c\,s + k = 0$$ by 50:

$$\begin{aligned} &s^2 + 2s + 101 = 0, \\[4pt] &s = -1 \pm \sqrt{1 - 101} = -1 \pm 10i \end{aligned}$$

The display swings with $$b = 10$$ radians per second, so one swing takes $$\tfrac{2\pi}{10} = 0.63$$ seconds. It shrinks like $$e^{-t}$$. One percent is reached when $$e^{-t} = 0.01$$, so after $$t = \ln 100 = 4.61$$ seconds. In that time it swings seven times. No wonder they are annoyed.

**Your move.** The swing should be down to 1% after 1 second. Which c does that? What does b become? The boss says: "Then take a really strong one, c = 2,000, to be safe." What will happen? Work it out. Then open.

<details class="check" markdown="1">
<summary>The rest of the example</summary>

After 1 second, $$e^{a}$$ must be 0.01, so $$a = -\ln 100 = -4.605$$. Since $$a = -\tfrac{c}{2m} = -\tfrac{c}{100}$$, the damper needs $$c = 460$$.

Then $$s^2 + 9.2s + 101 = 0$$ and

$$s = -4.6 \pm \sqrt{21.16 - 101} = -4.6 \pm 8.94i$$

It still swings, a little more slowly than before, but in one swing it shrinks to $$e^{-4.6 \cdot 2\pi/8.94} = 0.04$$. The display runs past the right value once and is there.

Now the boss's damper, c = 2,000:

$$\begin{aligned} &s^2 + 40s + 101 = 0, \\[4pt] &s = -20 \pm \sqrt{400 - 101} = -20 \pm 17.29 \end{aligned}$$

The solutions are −2.71 and −37.29. No swinging. But the motion is a sum of two shrinking parts, and the **slower** one decides how long it takes. $$e^{-2.71t}$$ needs $$\tfrac{4.605}{2.71} = 1.70$$ seconds to reach 1%. The strong damper is slower than the medium one. The platform creeps through its own oil.

**Close.** Where is the best damper? The two real solutions have the product $$\tfrac km = 101$$ (lesson 5.9). If one lies far to the left, the other must lie close to 0. The slower one decides, and it is as far left as possible when the two meet, at $$-\sqrt{101} = -10.05$$. That is where the discriminant is zero, at $$c = 2\sqrt{mk} = 1005$$. Engineers call it **critical damping**.

And the check for the first part: the pair $$-1 \pm 10i$$ has the sum −2 and the product $$1 + 100 = 101$$, as the equation demands.

One thing remains to be said to the boss. A heavier parcel changes m, and with it everything else. A scale has to be calm for the lightest and for the heaviest parcel. So a builder does not aim for the exact critical value, but for something a little below it, where nobody notices the error.

</details>

### Example 3: Off the usual path. The two engines of the ferry

A ferry has two engines. In the cabin above them the floor shakes. With only the left engine running, the technician measures 4 millimetres per second, and with only the right one 3. For the certificate the cabin must stay below 6.

Then both engines run. The recording starts at a moment when the left swing is at its top. The right one is a quarter turn ahead. The display of the engines says: left 10.0 turns per second, right 10.4.

Is the cabin below the limit? Work it before you open the rest.

<details class="check" markdown="1">
<summary>The rest of the example</summary>

**Asked.** The strength of the sum of two swings, and whether it stays below 6.

**Plan.** Two swings, two numbers, one sum.

**The wrong turn.** "Left is 4. Right is a quarter turn ahead, so 3i. The sum is $$4 + 3i$$ with the size 5. That is below 6. Passed."

**How to notice.** Ask the passengers. They say: "It comes and goes." A swing with a fixed number cannot come and go. Its triangle keeps its shape.

Or look at the assumption. Step 3 took the factor $$e^{i\omega t}$$ out of both terms. That is possible only if both have the **same** ω. Here one arrow makes 10.0 turns in a second and the other 10.4. After a second the right one is 0.4 turns further on, and the triangle has a different shape.

**The way out.** Ride along with the left arrow. Take its turning out, and keep what is left over of the right one:

$$4\,e^{i\omega_1 t} + 3i\,e^{i\omega_2 t} = e^{i\omega_1 t}\left(4 + 3i\,e^{i(\omega_2 - \omega_1)t}\right)$$

The bracket is not one number any more. But it moves slowly, and it is easy to see where: the tip runs on a circle with the radius 3 around the point 4, with 0.4 turns per second. The size of the bracket is the strength of the shaking at that moment.

{% include figure.html name="rot-ferry" caption="Left, the bracket. The first arrow stands still, and the second goes round once in 2.5 seconds. Where the tip lies outside the dashed circle, the limit is broken. Right, the shaking in the cabin and its strength." %}

So the strength goes up to $$4 + 3 = 7$$ and down to $$4 - 3 = 1$$, once in $$\tfrac{1}{0.4} = 2.5$$ seconds. The limit is broken. The technician looked at one moment of a film and took it for the whole.

For how much of the time? If δ is the angle between the two arrows, the squared size is

$$4^2 + 3^2 + 2 \cdot 4 \cdot 3\cos\delta = 25 + 24\cos\delta$$

It is more than 36 when $$\cos\delta > \tfrac{11}{24}$$, so for δ between −62.7° and 62.7°. That is $$\tfrac{125.4}{360} = 35\%$$ of the time, or 0.87 seconds in every 2.5.

**Close.** The mean of the squared size is 25, because the cosine has the mean 0. So 5 is right in one sense: it is the strength that belongs to the mean **energy**. For different rates the energies add. For equal rates the arrows add. Problem 13 proves it.

Can the ferry be saved? Yes, and without any steel. If the engines run at exactly the same speed, the arrows stand still against each other, and the control can choose the angle between them. At 180° the cabin shakes with $$4 - 3 = 1$$. Aircraft with propellers have a device for this, because passengers can hear the difference.

</details>

## What people get wrong

1. **Losing the minus of the sine.** The number of $$3\sin\omega t$$ is −3i, not 3i. *How to notice:* wait a quarter turn. The arrow −3i has then arrived at 3, and the sine is indeed at its top.

2. **Adding arrows that turn at different rates.** Such a sum has no fixed number. *How to notice:* the strength comes and goes. In the calculation, look whether you really took the same $$e^{i\omega t}$$ out of all terms.

3. **Mixing degrees and radians.** In $$\cos(314t + 30°)$$ the first part is in radians and the second in degrees. *How to notice:* before you put in a time, turn both into the same unit. In 1 millisecond, 314t is 0.314 radians, and that is 18°.

4. **Multiplying two swings by multiplying their numbers.** The real part of a product is not the product of the real parts. *How to notice:* start the clock a quarter turn later. Both numbers are multiplied by i, and a true mean must not change. $$\tfrac12\,\text{Re}(VI)$$ changes its sign, and $$\tfrac12\,\text{Re}(V\overline{I})$$ stays.

5. **Carrying H over to another rate.** The number of a machine holds for one rate only. *How to notice:* ask at which rate it was measured. If the fan runs faster today, the old H is worth nothing, and you need a new trial run. The heavy spot U, on the other hand, is a spot on a wheel, and it stays the same.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** From swings to numbers and back.

- (a) $$6\cos(\omega t - 90°)$$
- (b) $$2\cos(\omega t + 135°)$$
- (c) $$-5\cos\omega t$$
- (d) $$8\cos\omega t + 6\sin\omega t$$. Write it also as a single cosine.
- (e) Which swing has the number 2i?
- (f) Which swing has the number −1 − i?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Size 6, angle −90°: $$-6i$$. It is the swing $$6\sin\omega t$$.

(b) $$2\,(\cos 135° + i\sin 135°) = -1.414 + 1.414i$$.

(c) −5. The size is 5 and the angle 180°: a swing that is half a turn off.

(d) The rule is $$a\cos\omega t - b\sin\omega t$$ for a + bi. So a = 8 and b = −6, and the number is $$8 - 6i$$. Its size is 10 and its angle is $$-\arctan\tfrac68 = -36.87°$$. The swing is $$10\cos(\omega t - 36.87°)$$.

(e) a = 0 and b = 2: $$-2\sin\omega t$$, or $$2\cos(\omega t + 90°)$$.

(f) Size $$\sqrt2$$, third quarter of the plane, angle −135°: $$1.414\cos(\omega t - 135°)$$. That is $$-\cos\omega t + \sin\omega t$$.

**Check.** For (d) take $$\omega t = 90°$$. The sum is 6, and $$10\cos 53.13° = 6$$.

**Answer:** (a) $$-6i$$. (b) $$-1.414 + 1.414i$$. (c) −5. (d) $$8 - 6i$$, $$10\cos(\omega t - 36.87°)$$. (e) $$-2\sin\omega t$$. (f) $$1.414\cos(\omega t - 135°)$$.

</details>

**2.** Find the single swing.

- (a) $$6\cos(\omega t + 20°) + 8\cos(\omega t + 110°)$$
- (b) $$10\cos(\omega t + 30°) + 10\cos(\omega t + 90°)$$
- (c) $$\cos\omega t + \cos(\omega t + 120°) + \cos(\omega t + 240°)$$
- (d) Which swing must be added to $$5\cos(\omega t + 40°)$$ to give $$5\cos(\omega t + 100°)$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The arrows stand at a right angle. So the length is $$\sqrt{36 + 64} = 10$$, and the sum lies $$\arctan\tfrac86 = 53.13°$$ ahead of the first: $$10\cos(\omega t + 73.13°)$$.

(b) Two equal arrows, 60° apart. Take out the middle (lesson 7.5), $$e^{i\,60°}$$:

$$\begin{aligned} &10e^{i\,30°} + 10e^{i\,90°} \\[4pt] &\quad = 10e^{i\,60°}\left(e^{-i\,30°} + e^{i\,30°}\right) \\[4pt] &\quad = 20\cos 30°\; e^{i\,60°} \end{aligned}$$

So the sum is $$17.32\cos(\omega t + 60°)$$.

(c) The three arrows are the third roots of 1, and their sum is 0 (lesson 7.6). Nothing is left.

(d) The missing number is the end minus the start, again with the middle taken out:

$$\begin{aligned} 5e^{i\,100°} - 5e^{i\,40°} &= 5e^{i\,70°}\left(e^{i\,30°} - e^{-i\,30°}\right) \\[4pt] &= 5e^{i\,70°} \cdot 2i\sin 30° \\[4pt] &= 5\,e^{i\,160°} \end{aligned}$$

It is $$5\cos(\omega t + 160°)$$.

**Check.** For (d) draw it. Two sides of length 5 with 60° between them make an equal-sided triangle, so the third side must be 5 as well. For (a) at t = 0: $$6\cos 20° + 8\cos 110° = 5.638 - 2.736 = 2.902$$, and $$10\cos 73.13° = 2.902$$.

**Answer:** (a) $$10\cos(\omega t + 73.13°)$$. (b) $$17.32\cos(\omega t + 60°)$$. (c) 0. (d) $$5\cos(\omega t + 160°)$$.

</details>

**3.** The needle of a sewing machine goes 15 millimetres up and 15 millimetres down from its middle position, 15 times in a second. Treat it as a swing.

- (a) Write the position as an arrow with the number 15 millimetres. What are the numbers of speed and acceleration?
- (b) What is the greatest speed? What is the greatest acceleration, as a multiple of 9.81 metres per second squared?
- (c) The machine is set to twice the rate. By how much do speed and acceleration grow?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\omega = 2\pi \cdot 15 = 94.25$$ per second. The speed has the number $$i\omega \cdot 15 = 1414i$$ millimetres per second. The acceleration has the number $$-\omega^2 \cdot 15 = -133{,}240$$ millimetres per second squared.

(b) The sizes: 1.41 metres per second, and 133.2 metres per second squared. That is $$\tfrac{133.2}{9.81} = 13.6$$ times the acceleration of a falling stone.

(c) The speed has one factor ω, so it doubles. The acceleration has two, so it grows four times, to 54 times that of a falling stone. This is why sewing machines have light needles, and why they rattle at full speed.

**Check.** In one stitch the needle travels 60 millimetres in $$\tfrac{1}{15}$$ second, on average 0.90 metres per second. The greatest speed must be larger than that, and for a swing it is $$\tfrac{\pi}{2}$$ times larger: 1.41.

**Answer:** (a) $$1414i$$ mm/s and $$-133{,}240$$ mm/s². (b) 1.41 m/s and 13.6 times. (c) 2 times and 4 times.

</details>

**4.** A box for guitar players adds an echo: it sends out the sound itself, and 2 milliseconds later the same sound again with half the strength.

- (a) Find the number H of the box for a tone with the rate ω.
- (b) Compute H and its size for 125, 250 and 500 swings per second.
- (c) Which tones does the box weaken most?
- (d) Somebody wants to remove a hum of 50 swings per second by adding the sound to itself once more, at full strength, a little later. How much later? What else disappears?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The sound has the number C, the echo $$\tfrac12 C e^{-0.002\,i\omega}$$. So $$H = 1 + \tfrac12 e^{-0.002\,i\omega}$$.

(b) In 2 milliseconds the arrow turns by $$360° \cdot 0.002 \cdot f$$. That is 90°, 180° and 360°:

| Tone | H | Size |
| --- | --- | --- |
| 125 | $$1 - 0.5i$$ | 1.118 |
| 250 | $$1 - 0.5 = 0.5$$ | 0.5 |
| 500 | $$1 + 0.5 = 1.5$$ | 1.5 |

(c) The size is smallest when the echo points against the sound, so when the delay is half a turn, one and a half turns, and so on. These are the tones 250, 750, 1250 and so on.

(d) Now $$H = 1 + e^{-i\omega\tau}$$, and it must be 0. The delay must be half a turn of the hum. One turn takes 20 milliseconds, so $$\tau = 10$$ milliseconds. But then every tone that makes an **odd** number of half turns in 10 milliseconds disappears too: 150, 250, 350. And the tones 100, 200, 300 become twice as strong. The hum is gone, and the music sounds like through a tube.

**Check.** At ω = 0 the box must simply add: $$H = 1.5$$. The formula gives $$1 + \tfrac12$$.

**Answer:** (a) $$H = 1 + \tfrac12 e^{-0.002\,i\omega}$$. (b) $$1 - 0.5i$$, 0.5 and 1.5, with sizes 1.118, 0.5 and 1.5. (c) 250, 750, 1250 and so on. (d) 10 ms, and 150, 250, 350 and so on disappear as well.

</details>

**5.** Four things move with $$e^{st}$$, where s solves the equation. Say for each what it does, how long one swing takes, and how long it takes until the motion has halved or doubled. Time is in seconds.

- (a) $$s^2 + 6s + 25 = 0$$
- (b) $$s^2 + 10s + 16 = 0$$
- (c) $$s^2 + 9 = 0$$
- (d) $$s^2 - 2s + 10 = 0$$

<details class="check" markdown="1">
<summary>Solution</summary>

The real part a decides about growing and shrinking. The time to halve or double is $$\tfrac{\ln 2}{\lvert a \rvert}$$. The imaginary part b gives the swing, $$\tfrac{2\pi}{b}$$.

(a) $$s = -3 \pm \sqrt{9 - 25} = -3 \pm 4i$$. It swings and dies out. One swing takes 1.57 seconds, and the motion halves every 0.231 seconds.

(b) $$s = -5 \pm \sqrt{25 - 16} = -5 \pm 3$$, so −2 and −8. No swing. It creeps back. The slow part, −2, decides in the end: it halves every 0.347 seconds.

(c) $$s = \pm 3i$$. It swings for ever with the same strength. One swing takes 2.09 seconds.

(d) $$s = 1 \pm \sqrt{1 - 10} = 1 \pm 3i$$. It swings, 2.09 seconds each, and **grows**. It doubles every 0.693 seconds. The minus sign in the equation is a damper that pushes in place of braking. A violin bow does that to the string.

**Check.** The sum of the solutions must be the middle coefficient with the opposite sign, and the product the last one: −6 and 9 + 16 = 25 for (a), −10 and 16 for (b), 0 and 9 for (c), 2 and 1 + 9 = 10 for (d).

**Answer:** (a) $$-3 \pm 4i$$, dying swing, 1.57 s, halves in 0.231 s. (b) −2 and −8, creeps, halves in 0.347 s. (c) $$\pm 3i$$, steady swing, 2.09 s. (d) $$1 \pm 3i$$, growing swing, 2.09 s, doubles in 0.693 s.

</details>

### In the wild

**6.** Back on the roof. The rim of the fan turns out to have no place where a weight will hold. Weights can only be clipped to the five blades. They stand at 0° (the blade with the mark), 72°, 144°, 216° and 288°. Needed is the number $$-18 - 24i$$ grams.

- (a) Between which two blades does the right place lie?
- (b) How many grams belong on each of the two?
- (c) The weights come in steps of 5 grams. What do you clip on, and with what strength does the bearing still swing? (One gram makes 0.2 millimetres per second.)

{% include figure.html name="rot-blades" caption="The wheel with its five blades. The arrow that is needed lies between two of them, and it is the sum of one arrow along each." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The place is 233.13°. It lies between the blades at 216° and 288°.

(b) Look for two numbers p and q with $$p\,e^{i\,216°} + q\,e^{i\,288°} = -18 - 24i$$. Real parts and imaginary parts must agree:

$$\begin{aligned} -0.8090\,p + 0.3090\,q &= -18 \\[4pt] -0.5878\,p - 0.9511\,q &= -24 \end{aligned}$$

Multiply the first line by 0.9511 and the second by 0.3090, and add. Then q disappears:

$$\begin{aligned} &-(0.7695 + 0.1816)\,p = -17.119 - 7.416, \\[4pt] &p = \frac{24.535}{0.9511} = 25.80 \end{aligned}$$

The first line gives $$q = \tfrac{-18 + 0.8090 \cdot 25.798}{0.3090} = 9.29$$. So 25.8 grams on one blade and 9.3 on the other.

(c) Take 25 and 10 grams. Together they are

$$\begin{aligned} 25\,e^{i\,216°} + 10\,e^{i\,288°} &= (-20.23 - 14.69i) \\[4pt] &\quad {} + (3.09 - 9.51i) \\[4pt] &= -17.14 - 24.20i \end{aligned}$$

Added to the heavy spot $$18 + 24i$$ this leaves $$0.86 - 0.20i$$, with the size 0.89 grams. The bearing swings with $$0.2 \cdot 0.89 = 0.18$$ millimetres per second. At the start it was 6.

**Check.** The law of sines gives the same weights. The angles from the wanted arrow to the blades are 17.13° and 54.87°: $$p = \tfrac{30\sin 54.87°}{\sin 72°} = 25.80$$ and $$q = \tfrac{30\sin 17.13°}{\sin 72°} = 9.29$$. The nearer blade gets more.

**Answer:** (a) Between 216° and 288°. (b) 25.8 g and 9.3 g. (c) 25 g and 10 g, which leaves 0.18 mm/s.

</details>

**7.** An incubator for hens' eggs has a heater that switches on and off. The temperature of the air swings, and one swing takes 8 minutes. The dial of the thermometer goes from 37.2 to 37.8 °C and back. The thermometer is slow: its reading changes, per minute, by the difference between air and reading, divided by 3 minutes.

- (a) Let X be the number of the reading and Y that of the air. Show that $$Y = (1 + 3i\omega)\,X$$, with ω in radians per minute.
- (b) How far does the air really swing? How late is the dial?
- (c) The instructions say that the air may swing by 0.5 degrees at most to each side. Is the incubator good enough for the air? An egg is itself a slow thermometer, with 60 minutes in place of 3. How much does the inside of the egg swing?
- (d) How quick must a thermometer be (what number in place of 3) to show at least 90% of the true swing?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The rate of change of the reading is $$i\omega X$$. The rule says $$i\omega X = \tfrac{Y - X}{3}$$. Multiply by 3 and bring X to the other side.

(b) $$\omega = \tfrac{2\pi}{8} = 0.7854$$ per minute, so $$3\omega = 2.356$$. The size of $$1 + 2.356i$$ is 2.560. The dial swings by 0.3 degrees, so the air swings by $$0.3 \cdot 2.560 = 0.77$$ degrees to each side.

The angle of $$1 + 2.356i$$ is 67.0°. The dial is late by $$\tfrac{67.0}{360} \cdot 8 = 1.5$$ minutes.

(c) For the air it is not good enough: 0.77 is more than 0.5. The dial hid that. But the egg has $$60\omega = 47.12$$, and its swing is $$\tfrac{0.77}{\lvert 1 + 47.12i \rvert} = \tfrac{0.77}{47.13} = 0.016$$ degrees. The embryo does not notice anything. For the eggs only the mean value counts, and that is 37.5.

(d) $$\tfrac{1}{\sqrt{1 + x^2}} = 0.9$$ gives $$x^2 = \tfrac{1}{0.81} - 1 = 0.2346$$ and $$x = 0.4843$$. So the number must be at most $$\tfrac{0.4843}{0.7854} = 0.617$$ minutes, which is 37 seconds.

**Check.** Two borders. For a very slow swing, ω near 0, the factor is 1 and the dial is right. For a very quick one the factor is huge, and the dial hardly moves. Both are what a slow thermometer does.

**Answer:** (a) See above. (b) 0.77 degrees to each side, and the dial is 1.5 minutes late. (c) Not for the air, but the egg swings by only 0.016 degrees. (d) At most 0.62 minutes, about 37 seconds.

</details>

**8.** A new footbridge sways from side to side when people walk over it. After the last group has left, an engineer records the swaying: 0.80 swings per second, first 36 millimetres to each side, and ten swings later 27 millimetres.

- (a) Find s = a + bi.
- (b) The swaying should shrink to a tenth in 10 seconds. By what factor must the damper be strengthened?
- (c) What does the stronger damper do to the rhythm of the bridge?
- (d) If the people walk in the rhythm $$\omega = \sqrt{\tfrac km}$$, their pushes P drive the bridge. Show that its swing is then $$X = \tfrac{P}{i\omega c}$$. What does the new damper do to it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Ten swings take $$\tfrac{10}{0.80} = 12.5$$ seconds. In this time the size falls by the factor $$\tfrac{27}{36} = 0.75$$, so $$e^{12.5a} = 0.75$$ and

$$a = \frac{\ln 0.75}{12.5} = -0.0230, \qquad b = 2\pi \cdot 0.80 = 5.027$$

So $$s = -0.0230 + 5.027i$$.

(b) $$e^{10a} = 0.1$$ needs $$a = -0.230$$. Since $$a = -\tfrac{c}{2m}$$ is proportional to c, the damper must be 10 times as strong.

(c) The product of the pair, $$a^2 + b^2 = \tfrac km$$, does not contain c. It stays:

$$\begin{aligned} &0.0230^2 + 5.027^2 = 25.271, \\[4pt] &b_{\text{new}} = \sqrt{25.271 - 0.230^2} = 5.022 \end{aligned}$$

That is 0.799 swings per second in place of 0.800. Nobody can feel the difference.

(d) With pushes P, Newton's law for the numbers is $$-m\omega^2 X = -kX - i\omega c X + P$$, so

$$X = \frac{P}{k - m\omega^2 + i\omega c}$$

For $$\omega^2 = \tfrac km$$ the first two terms cancel, and $$X = \tfrac{P}{i\omega c}$$ remains. Spring and mass cancel each other, and the damper alone holds the bridge. Ten times the damper means a tenth of the swaying.

**Check.** After the change, ten swings take 12.5 seconds and shrink the swaying to $$e^{-0.230 \cdot 12.5} = 0.056$$. The old value was 0.75, and $$0.75^{10} = 0.056$$. That fits "ten times".

**Answer:** (a) $$-0.0230 + 5.027i$$. (b) 10 times. (c) Almost nothing, 0.799 in place of 0.800 swings per second. (d) See above. It makes the swaying ten times smaller.

</details>

**9.** How deep must a water pipe lie so that it never freezes? In the ground, heat spreads slowly. If the temperature at the surface swings with the number A, the number at the depth x is $$A\,e^{-px}$$, where $$p^2 = \tfrac{i\omega}{D}$$. For moist soil, D = 0.0000006 square metres per second. (Stage 15 derives this rule. Here you may use it.)

At some place the temperature of the surface swings over the year by 15 degrees to each side of a mean of 8 °C.

- (a) Show that $$p = q\,(1 + i)$$ with $$q = \sqrt{\tfrac{\omega}{2D}}$$. What do the two parts of p do to the swing?
- (b) Compute q for the yearly swing. From what depth on does the ground never reach 0 °C?
- (c) When is it coldest there, compared with the surface?
- (d) The temperature also swings between day and night, by 7 degrees to each side. How much of that arrives at a depth of half a metre?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The square root of i is $$\tfrac{1 + i}{\sqrt2}$$ (lesson 7.6), so $$p = \sqrt{\tfrac{\omega}{D}} \cdot \tfrac{1 + i}{\sqrt2} = \sqrt{\tfrac{\omega}{2D}}\,(1 + i)$$. (The other root has a negative real part. It would grow with the depth.)

Then $$e^{-px} = e^{-qx}\,e^{-iqx}$$. The first factor makes the swing smaller, the second one makes it later. Both have the same q.

(b) A year has 31,536,000 seconds, so $$\omega = 1.9924 \cdot 10^{-7}$$ per second and

$$q = \sqrt{\frac{1.9924 \cdot 10^{-7}}{1.2 \cdot 10^{-6}}} = 0.4075 \text{ per metre}$$

The lowest temperature at the depth x is $$8 - 15e^{-qx}$$. It is 0 when $$e^{-qx} = \tfrac{8}{15}$$, so $$x = \tfrac{\ln(15/8)}{0.4075} = \tfrac{0.6286}{0.4075} = 1.54$$ metres.

(c) The swing is late by the angle $$qx = 0.6286$$ radians. That is $$\tfrac{0.6286}{2\pi} \cdot 365 = 36.5$$ days. The pipe has its worst day five weeks after the coldest day outside, perhaps when everybody thinks that winter is over.

(d) A day is 365 times shorter, so q is $$\sqrt{365} = 19.1$$ times larger: 7.78 per metre. At half a metre $$e^{-3.89} = 0.020$$. Of the 7 degrees, 0.14 arrive. Day and night do not matter to the pipe.

**Check.** The layer that matters has the thickness $$\tfrac1q$$, 2.45 metres for the year and 13 centimetres for the day. That fits experience: the sun of one day warms the ground by a hand's width.

**Answer:** (a) See above. The real part weakens the swing, and the imaginary part delays it. (b) q = 0.4075 per metre, from 1.54 m on. (c) 36.5 days later. (d) About 0.14 degrees.

</details>

**10.** Find the mistake. A colleague of the technician has no lamp. He says:

"The first run gives 6.00 and the run with 20 grams at the mark gives 8.99. So 20 grams make 2.99 millimetres per second, and one gram makes 0.15. The fault is therefore $$\tfrac{6.00}{0.15} = 40$$ grams. And since the trial weight made it worse, the heavy spot is at the mark. I put 40 grams on the opposite side."

- (a) What strength will he find in the next run? (You know the truth: the heavy spot is $$18 + 24i$$, and one gram makes 0.2.)
- (b) Where is the mistake?
- (c) How could he have noticed it with one more run, still without a lamp?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) His weight is the number −40. Together with the heavy spot that is $$-22 + 24i$$, with the size $$\sqrt{484 + 576} = 32.56$$. The bearing swings with $$0.2 \cdot 32.56 = 6.51$$ millimetres per second. After his repair the fan shakes more than before.

(b) He subtracted the **sizes** of two arrows. The trial weight did not add 2.99. It added an arrow of the size $$0.2 \cdot 20 = 4$$, in another direction. Sizes may be added only if the arrows point the same way (the triangle inequality of lesson 7.3). His words "the heavy spot is at the mark" are the same mistake: worse means only that the angle between the arrows is less than about a right angle.

(c) Move the same trial weight to another place. If his reasoning were right, 20 grams at 120° or at 240° would both do the same, by symmetry. The true values are

$$\begin{aligned} 0.2\,\lvert 18 + 24i + 20e^{i\,120°} \rvert &= 0.2\,\lvert 8 + 41.32i \rvert = 8.42 \\[4pt] 0.2\,\lvert 18 + 24i + 20e^{i\,240°} \rvert &= 0.2\,\lvert 8 + 6.68i \rvert = 2.08 \end{aligned}$$

They are very different, so the heavy spot is not at the mark.

**Check.** The triangle inequality for the first two runs: the arrow of the trial weight has the size 4. The second reading must lie between $$6 - 4 = 2$$ and $$6 + 4 = 10$$. 8.99 does.

**Answer:** (a) 6.51 mm/s, worse than before. (b) He subtracted sizes in place of arrows. (c) With the same weight at another place: at 120° the reading is 8.42, at 240° it is 2.08.

</details>

### Stretch

**11.** The colleague of Problem 10 can still be helped. He has made four runs, and he knows only strengths: 6.00 without a weight, and 8.99, 8.42 and 2.08 with 20 grams at 0°, 120° and 240°. Let U be the heavy spot in grams, let one gram make h millimetres per second, and let $$w = e^{i\,120°}$$.

- (a) Show that the mean of the three squared readings is $$6.00^2 + (20h)^2$$.
- (b) Find h and the size of U.
- (c) Find U itself. Where does the weight go?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With the weight at $$w^k$$ the reading squared is

$$h^2\,\lvert U + 20w^k \rvert^2 = h^2\left(\lvert U \rvert^2 + 400 + 40\,\text{Re}\left(U\,\overline{w^k}\right)\right)$$

Add the three lines. The last terms give $$40\,\text{Re}\left(U \cdot (\text{sum of the three } \overline{w^k})\right)$$, and the sum of the third roots of 1 is 0. So the mean is $$h^2\lvert U \rvert^2 + 400h^2$$. The first term is the square of the reading without a weight.

(b) The squares are 80.82, 70.90 and 4.33. Their mean is 52.02. So $$(20h)^2 = 52.02 - 36 = 16.02$$, 20h = 4.00 and h = 0.200. Then $$\lvert U \rvert = \tfrac{6.00}{0.200} = 30.0$$ grams.

(c) Write U = x + yi. The first run with a weight, k = 0, has $$\text{Re}(U) = x$$:

$$\frac{80.82}{0.04} = 2020.5 = 900 + 400 + 40x, \qquad x = 18.0$$

For k = 1 and k = 2, $$\text{Re}\left(U\,\overline{w^k}\right) = -\tfrac x2 \pm \tfrac{\sqrt3}{2}y$$. Subtract the two lines:

$$\frac{70.90 - 4.33}{0.04} = 1664 = 40\sqrt3\,y, \qquad y = 24.0$$

So $$U = 18 + 24i$$, as before, and 30 grams go to 233°.

**Check.** The size of the result was not used in (c), so it is a test: $$\sqrt{18^2 + 24^2} = 30$$, as (b) says.

This is not a trick for a textbook. Technicians use it when no lamp is at hand. The price is two more runs.

**Answer:** (a) See above. (b) h = 0.200 and 30.0 grams. (c) $$U = 18 + 24i$$, so 30 grams at 233°.

</details>

**12.** Everybody knows the howl of a loudspeaker when the microphone is too close. The microphone hears the loudspeaker 10 milliseconds late, from a distance of 3.4 metres. The amplifier makes the sound stronger, the way through the air makes it weaker. On one round trip it is multiplied by g.

- (a) A sound that keeps itself going obeys x(t) = g · x(t − 0.01). Try $$x = e^{st}$$ and find **all** solutions s for a positive g.
- (b) Take g = 0.8. How long does it take until a clap has shrunk to a thousandth? Which tones ring in the room?
- (c) Take g = 1.05. What happens? After what time has the sound doubled?
- (d) In reality g is a little different for each tone. One tone has g = 1.05 and another g = 1.02. Compare them after one second. Why does a loudspeaker howl with **one** tone?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$e^{st} = g\,e^{s(t - 0.01)}$$. Divide by $$e^{st}$$ and rearrange: $$e^{0.01s} = g$$. Real solutions are not all. A full turn more does not change $$e^{0.01s}$$ (lesson 7.6), so

$$\begin{aligned} &0.01s = \ln g + 2\pi i\,k, \\[4pt] &s = 100\ln g + 200\pi k\,i, \\[4pt] &k = 0, \pm 1, \pm 2, \dots \end{aligned}$$

There are infinitely many. All have the same real part.

(b) $$a = 100\ln 0.8 = -22.3$$ per second. $$e^{at} = 0.001$$ gives $$t = \tfrac{6.908}{22.3} = 0.31$$ seconds. The imaginary parts are $$2\pi \cdot 100k$$, so the tones with 100, 200, 300 and so on swings per second ring.

(c) $$a = 100\ln 1.05 = 4.88$$. The real part is positive, and the sound grows. It doubles every $$\tfrac{0.693}{4.88} = 0.142$$ seconds, until the amplifier can give no more.

(d) After one second, 100 round trips: $$1.05^{100} = 131.5$$ and $$1.02^{100} = 7.2$$. The first tone is 18 times as strong as the second, although it had only 3% more on each trip. After two seconds it is $$18^2$$, more than 300 times as strong. The tone with the largest g wins, and it is the only one that you hear.

**Check.** For (b) without complex numbers: $$0.8^n = 0.001$$ needs n = 31 round trips of 10 milliseconds, 0.31 seconds.

**Answer:** (a) $$s = 100\ln g + 200\pi k\,i$$ for every whole number k. (b) 0.31 s, and the tones 100, 200, 300 and so on. (c) It grows and doubles every 0.142 s. (d) 131.5 against 7.2. The tone with the largest g outgrows all others.

</details>

**13.** Two lamps are twice as bright as one. But light is a wave. Why do the two lamps never make a dark spot, and never four times the brightness? Prove it with arrows.

- (a) The swings $$v_1$$ and $$v_2$$ have the numbers C and D and **different** rates. Show that the mean of the product $$v_1 v_2$$ over a long time T comes as close to 0 as you like.
- (b) Conclude that the mean of $$(v_1 + v_2)^2$$ is $$\tfrac12\lvert C \rvert^2 + \tfrac12\lvert D \rvert^2$$.
- (c) What is it for **equal** rates? Between which values can it lie when $$\lvert C \rvert = \lvert D \rvert$$? Answer the question about the lamps.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) As in the derivation of the ½ and the bar, write both swings as half an arrow plus half its conjugate, and multiply. The result is

$$\begin{aligned} v_1 v_2 &= \tfrac12\,\text{Re}\left(C\overline{D}\,e^{i(\omega_1 - \omega_2)t}\right) \\[4pt] &\quad {} + \tfrac12\,\text{Re}\left(CD\,e^{i(\omega_1 + \omega_2)t}\right) \end{aligned}$$

Both terms are swings, because $$\omega_1 - \omega_2$$ is not 0. Over each whole turn a swing adds up to nothing. In the time T only an unfinished turn can remain. It lasts at most $$\tfrac{2\pi}{\lvert \omega \rvert}$$, where ω is the rate of the term, and the swing is never larger than its size. So the mean of a swing of the size M over the time T is at most

$$\frac{M \cdot 2\pi/\lvert \omega \rvert}{T}$$

The top is fixed, and T can be as large as you like.

(b) $$(v_1 + v_2)^2 = v_1^2 + v_2^2 + 2v_1v_2$$. By Step 8 the first two have the means $$\tfrac12\lvert C \rvert^2$$ and $$\tfrac12\lvert D \rvert^2$$. By (a) the third has the mean 0.

(c) For equal rates the sum is one swing with the number C + D, so the mean is $$\tfrac12\lvert C + D \rvert^2$$. With equal sizes $$\lvert C + D \rvert$$ lies between 0 and $$2\lvert C \rvert$$. So the mean lies between 0 and **four** times that of one swing.

A lamp is a crowd of atoms that send out light with slightly different rates, and each only for a short moment. So for two lamps case (b) holds: the energies add, and two lamps are twice as bright. Two beams that come from the **same** source have equal rates. For them case (c) holds, and then you do see dark and bright stripes, as in the two-slit experiment.

**Check.** For the ferry of Example 3: $$\tfrac12 \cdot 4^2 + \tfrac12 \cdot 3^2 = \tfrac12 \cdot 25$$. The mean of the squared strength was 25, and that fits.

**Answer:** (a) The mean is at most a fixed number divided by T. (b) The mixed term disappears. (c) $$\tfrac12\lvert C + D \rvert^2$$, between 0 and 4 times one swing. Two lamps have different rates, so their energies add.

</details>

## In a paper

A. Orvieto, S. L. Smith, A. Gu, A. Fernando, C. Gulcehre, R. Pascanu and S. De, "Resurrecting Recurrent Neural Networks for Long Sequences", ICML, 2023. (Read here in the version of 11 March 2023.)

A recurrent network reads a text or a signal one item after the other and carries a memory along. The authors ask why such networks forget so quickly, and they build one that does not. They call it the Linear Recurrent Unit. At its heart, each cell of the memory is one complex number x, and at every item it does this:

$$x_k = \lambda\,x_{k-1} + (\text{the new input, times a number})$$

Between two inputs nothing happens but a multiplication by λ. So after k steps, an input that came once has become $$\lambda^k$$ times itself. The paper writes

$$\lambda = e^{-\nu + i\theta}, \qquad\text{so}\qquad \lambda^k = e^{-\nu k}\,e^{i\theta k}$$

That is the arrow of Step 9, looked at only at whole steps. It turns by θ at every step, and it shrinks by $$e^{-\nu}$$. The outside world sees only the real part, a dying swing. **The memory of this network is a set of arrows that turn and shrink.**

**Do it by hand: how long does a cell remember?** Say an input is forgotten when 1% of it is left. With $$\lvert \lambda \rvert = 0.9$$ that takes $$\tfrac{\ln 0.01}{\ln 0.9} = 44$$ steps, and with 0.99 it takes 458. In one of the tests the network must read 16,000 items. For Figure 4 the authors choose ν = 0.00005. After 16,000 steps, $$e^{-0.8} = 0.45$$ of the input is still there. So the sizes have to lie extremely close to 1, but never above it. A size of 1.001 would grow to nearly nine million in the same time.

**Why the exponential inside the exponential?** In training, the computer changes the numbers of the network again and again, and it might push a size over 1. The authors prevent this with a trick. They let the training change a number n, and they set $$\nu = e^{n}$$. Whatever n is, ν is positive. So $$\lvert \lambda \rvert = e^{-\nu}$$ is always below 1. In the plane of Step 9, s can never leave the left half.

**Do it by hand: two arrows are enough.** In the appendix a small network has to learn the memory curve

$$h_k = \tfrac{1}{10}\,e^{-0.015k}\cos^2(0.04k)$$

A squared cosine does not look like a turning arrow. But by lesson 7.7, $$\cos^2 x = \tfrac12 + \tfrac12\cos 2x$$. So

$$\begin{aligned} h_k &= \tfrac{1}{20}\,e^{-0.015k} + \tfrac{1}{20}\,e^{-0.015k}\cos(0.08k) \\[4pt] &= \text{Re}\left(\tfrac{1}{20}\lambda_1^k + \tfrac{1}{20}\lambda_2^k\right) \end{aligned}$$

with $$\lambda_1 = e^{-0.015}$$ and $$\lambda_2 = e^{-0.015 + 0.08i}$$. One arrow that only shrinks, and one that turns as well. The network in the test had 100 memory cells for this. Two complex ones would do.

| k | 0 | 20 | 39 | 74 | 100 |
| --- | --- | --- | --- | --- | --- |
| first arrow | 0.0500 | 0.0370 | 0.0279 | 0.0165 | 0.0112 |
| second, real part | 0.0500 | −0.0011 | −0.0278 | 0.0154 | −0.0016 |
| sum, $$h_k$$ | 0.1000 | 0.0360 | 0.0000 | 0.0319 | 0.0095 |

At k = 39 the second arrow has made half a turn and cancels the first. After that it comes round again, and the curve gets a second hump at about k = 74. The network has to remember the past of 74 steps ago better than the past of 39 steps ago. A cell with a real λ can never do that, because it only fades. That is what the turning is for.

{% include figure.html name="rot-memory" caption="Left, the powers of the second number of the curve. Each step turns by 0.08 radians and shrinks by 1.5%. Right, the memory curve as the sum of the two arrows' real parts." %}

**Read the claims closely.** On page 27 the authors praise their way of writing λ:

> the real part of λᵏ is simply exp(−kν)

Test it at k = 39 with their own curve. $$\lambda_2^{39}$$ has the real part −0.557. But $$e^{-0.015 \cdot 39} = 0.557$$. So the sentence cannot be about the real part. It is true for the **size**: $$\lvert \lambda^k \rvert = e^{-k\nu}$$. The real part is $$e^{-k\nu}\cos k\theta$$. The argument of the paper needs only the size, and it survives.

A second slip stands on page 10. There the matrix of all λ is written as diag(exp(−exp($$\nu^{\log}$$) + θ)), where $$\nu^{\log}$$ is our n. Look at the units of the thought: something is missing in front of θ. Without the i, θ would not turn the arrow but stretch it. With θ = 0.314, the largest angle that the authors use for the hardest test, every step would multiply the memory by $$e^{0.314} = 1.37$$, and after 100 steps by more than ten million million. Everywhere else the paper has the i, and the program at the end has it too.

Nobody writes a long paper without such slips. You find them with two questions that cost ten seconds: what is the size, and what is the angle?

## In code

Optional. Nothing later depends on it.

The program repairs the fan. The function `record` plays the roof: it knows the heavy spot and the machine, and it returns 10,000 sensor values with a lot of noise. The rest of the program sees only these values. To find the arrow in them it uses an idea from this lesson: turn each value back by the angle $$\omega t$$ of its moment. What belongs to the swing then stands still and adds up. Everything else keeps turning and averages to nothing. The factor 2 is there because a real swing is only half of the arrow (lesson 7.7).

```python
import cmath
import math
import random

OMEGA = 2 * math.pi * 25          # the fan makes 25 turns in a second


def record(pull, noise, seed):
    """Two seconds of sensor values. The fan's secrets are in here."""
    machine = 0.16 - 0.12j
    heavy_spot = 18 + 24j
    swing = machine * (heavy_spot + pull)
    rng = random.Random(seed)
    times = [k / 5000 for k in range(10000)]
    return [(t, (swing * cmath.exp(1j * OMEGA * t)).real + rng.gauss(0, noise))
            for t in times]


def read_arrow(samples):
    """Turn every value back by the angle of its moment, and average."""
    total = sum(v * cmath.exp(-1j * OMEGA * t) for t, v in samples)
    return 2 * total / len(samples)


def show(name, z):
    angle = math.degrees(cmath.phase(z)) % 360
    print(f"{name:<16}{z.real:8.2f} {z.imag:+8.2f}i"
          f"   size {abs(z):6.2f} at {angle:6.2f} deg")


if __name__ == "__main__":
    first = read_arrow(record(0, noise=3.0, seed=1))
    second = read_arrow(record(20, noise=3.0, seed=2))
    show("first run", first)
    show("second run", second)

    machine = (second - first) / 20
    weight = -first / machine
    show("grams needed", weight)
    show("after repair", read_arrow(record(weight, noise=3.0, seed=3)))
```

```text
first run           5.77    +1.70i   size   6.02 at  16.43 deg
second run          8.99    -0.73i   size   9.02 at 355.38 deg
grams needed      -17.77   -23.99i   size  29.85 at 233.47 deg
after repair        0.04    +0.03i   size   0.05 at  34.63 deg
```

The noise is half as strong as the swing itself. Still the repair leaves less than a hundredth of the shaking.

**Your turn.** Check Example 1 without complex numbers. Write a function `drive(omega)` that lets the body of the car start at rest and then moves it in tiny time steps: force from spring and damper, change of speed, change of position. Divide everything by m, so the force is $$100\,(y - x) + 5\,(y' - x')$$, where y is the road and the dash means the speed. Wait until the start is forgotten. Then print the greatest height beside the size of H, for ω = 5, 10, $$\sqrt{200}$$, 20 and 87.27.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def drive(omega, step=0.00005, seconds=20):
    """Largest height of the body in the last 5 seconds, road height 1."""
    x, speed, top = 0.0, 0.0, 0.0
    for k in range(int(seconds / step)):
        t = k * step
        road = math.cos(omega * t)
        road_speed = -omega * math.sin(omega * t)
        force = 100 * (road - x) + 5 * (road_speed - speed)
        speed += force * step
        x += speed * step
        if t > seconds - 5:
            top = max(top, abs(x))
    return top


def answer(omega):
    s = 1j * omega
    return (100 + 5 * s) / (s * s + 5 * s + 100)


print("omega   km/h   step by step   size of H")
for omega in (5, 10, math.sqrt(200), 20, 87.27):
    speed = omega * 0.8 / (2 * math.pi) * 3.6
    print(f"{omega:5.2f}  {speed:5.1f}   {drive(omega):12.4f}"
          f"   {abs(answer(omega)):9.4f}")
```

```text
omega   km/h   step by step   size of H
 5.00    2.3         1.3038      1.3038
10.00    4.6         2.2361      2.2361
14.14    6.5         1.0002      1.0000
20.00    9.2         0.4473      0.4472
87.27   40.0         0.0595      0.0595
```

The two columns agree. The last digit differs here and there, because the time steps are small but not infinitely small. The simulation takes 400,000 steps for each line, and the arrow takes one division. The simulation also had to wait: at the start, the dying swing of Step 9 is mixed in, with a = −2.5.

</details>
