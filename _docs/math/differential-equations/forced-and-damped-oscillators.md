---
title: "Forced and Damped Oscillators"
description: "A full bucket is carried across the yard. The first steps go well, then the water climbs over the rim. You learn why, and what to change. Something that can swing is pushed again and again, and the answer depends on the pace of the push. Three arrows in a right triangle tell you how far it swings and how late it comes. With this you find out how exactly one must sing to break a glass, set a microscope on springs above a tram line, and see why a bridge swayed although its report was correct. The paper takes the most famous example of resonance out of the textbooks."
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/differential-equations/second-order-linear-equations/
  - /math/complex-numbers/rotating-arrows/
  - /math/trigonometry/adding-waves/
next:
  - /math/differential-equations/the-laplace-transform/
---

## The problem

Kim carries a full bucket of water from the pump to the garden. It is sixty steps. The first few go well. After ten steps the water climbs over the rim, and then again with every step. Kim stops, waits until the water is calm, and starts again. After ten steps the shoes are wet again.

With a small jug none of this happens, and it does not happen with the big washing tub either. It is only the bucket.

**Should Kim walk slower or faster?** And what else could help?

Kim makes an experiment. The bucket stands on the ground and gets one kick. The water swings to and fro by itself, and Kim counts 18 swings in 10 seconds. Each swing is a tenth smaller than the one before. That is a thing from lesson 15.3. With y for the height of the water at the front rim, in centimetres above its place at rest, the law is y″ + cy′ + ky = 0. Step 6 of that lesson gives the two numbers from the kick:

$$\begin{aligned} c &= 2 \cdot 1.8 \cdot \ln\tfrac{1}{0.9} = 0.379 \\[4pt] k &= (2\pi \cdot 1.8)^2 + 0.19^2 = 128 \end{aligned}$$

Now Kim walks. Each step pushes the bucket forward once, and the push comes back in the same rhythm. The simplest rhythm is a cosine:

$$y'' + c\,y' + k\,y = F\cos\omega t$$

F says how strong the push is, and ω is its pace in radians per second. This push is weak. If one held it for a long time, it would raise the water by only 2 millimetres. The rim is 4 centimetres above the water. *How do 2 millimetres become 4 centimetres?*

{% include figure.html name="fo-bucket" caption="The water at the front rim. Above: Kim walks 1.8 steps a second. Below: 1.5 steps a second, with a push of the same strength. The dashed line is the rim." %}

## Building the idea

### Step 1: Push slowly, push quickly

Take a bunch of keys on a string as long as your forearm, and hold the end of the string. Do it now, it takes a minute.

*Move your hand to and fro very slowly.* The keys follow. They are always below the hand. *Now very quickly, with a small movement.* The keys nearly stand still. They have no time to follow. If you look closely, they even move a little *against* the hand.

*And now in between.* About once a second there is a pace at which a tiny movement of the hand is enough, and the keys swing wildly.

The law says the same. If the push is slow, then speed and acceleration are tiny, and ky = F cos ωt remains:

$$y \approx \frac Fk\,\cos\omega t$$

The *spring* rules. We call F/k the **slow height**. For Kim it is 2 millimetres. If the push is quick, the acceleration is by far the largest of the three terms, and y″ = F cos ωt remains:

$$y \approx -\frac{F}{\omega^2}\,\cos\omega t$$

The *mass* rules. The motion is small, and it has a minus sign: it goes against the push. Somewhere between "with" and "against" something has to happen.

{% include figure.html name="fo-three" caption="The push (thin) and the motion (thick) at three paces. Slow: together. In its own pace: a quarter turn late, and large. Quick: against each other, and small." %}

### Step 2: Three arrows that must add up

After a while the motion has the same pace as the push. (Step 4 says why.) Call its size A. It may come late, so

$$y = A\cos(\omega t - \varphi)$$

In lesson 7.6 such a motion was the shadow of a turning arrow of length A. The derivative of a turning arrow is an arrow again. It is ω times as long and a *quarter turn ahead*. The second derivative is ω² times as long and a *half turn ahead*, so it points backwards.

Now read the law as a sum of arrows. Three arrows stand on the left:

- the spring, kA long, in the direction of the motion,
- the friction, cωA long, a quarter turn ahead,
- the mass, ω²A long, exactly backwards.

Together they must give the push, F long. *Spring and mass lie on one line and work against each other.* What is left of them is (k − ω²)A. The friction stands at a right angle to it. So the three make a right triangle, and the push is its long side:

{% include figure.html name="fo-arrows" caption="The arrows of the law at one moment, for a pace below its own. The spring arrow minus the mass arrow is one leg, the friction is the other, and the push closes the triangle." %}

Pythagoras does the rest:

$$\big((k-\omega^2)A\big)^2 + (c\,\omega A)^2 = F^2$$

$$\begin{aligned} A &= \frac{F}{\sqrt{(k-\omega^2)^2 + (c\,\omega)^2}} \\[4pt] \tan\varphi &= \frac{c\,\omega}{k-\omega^2} \end{aligned}$$

The angle φ is how late the motion comes. That is all. *Everything about pushed swings is in this triangle.*

### Step 3: When spring and mass cancel

Look at the triangle when ω² = k. Then the leg k − ω² is 0. The spring and the mass hold each other, and nobody is left to hold the push but the friction. The swing has to grow until cωA is as large as F:

$$A = \frac{F}{c\,\omega_0} \qquad \text{at } \omega_0 = \sqrt k$$

This pace ω₀ is the **natural frequency**. It is the pace in which the thing swings by itself, if the friction is weak. A push in this pace is called **resonance**. The motion then comes exactly a quarter turn late. *So the push goes with the speed, and never against it.* That is how you push a child on a swing.

For the bucket k = 128 and ω₀ = 11.3, and that is 1.8 swings a second. Kim walks 1.8 steps a second. With F = 0.2 · 128 = 25.6 we get

$$A = \frac{25.6}{0.379 \cdot 11.3} = 6.0 \text{ cm}$$

That is 30 times the slow height, and more than the rim allows. The number 30 belongs to the bucket. It is called the **quality** Q:

$$Q = \frac{\omega_0}{c} \qquad \text{or} \qquad Q = \frac{\pi}{\ln(1/q)}$$

The second form holds for weak friction and needs only the kick: q is the factor from one swing to the next. (At the top of the page c was 2 · 1.8 · ln(1/q), and for weak friction ω₀ is 2π · 1.8. Divide, and the 1.8 cancels.) For q = 0.9 it is 3.142/0.1054 = 30. *Listen how long a thing rings, and you know how much a push in step will do to it.* (In terms of lesson 15.3, Q is 1 divided by twice the damping ratio.)

How exactly must one be in step? Divide the triangle by k, and call r = ω/ω₀ the ratio of the paces. The first leg becomes 1 − r². In the second one c is ω₀/Q and k is ω₀², so cω/k = r/Q. Then A is the slow height times the **gain**

$$G = \frac{1}{\sqrt{(1-r^2)^2 + (r/Q)^2}}$$

| steps a second | r | gain | height |
| --- | --- | --- | --- |
| 0.9 | 0.5 | 1.3 | 2.7 mm |
| 1.5 | 0.83 | 3.3 | 6.5 mm |
| 1.7 | 0.94 | 8.9 | 18 mm |
| 1.8 | 1 | 30 | 60 mm |
| 1.9 | 1.06 | 8.4 | 17 mm |
| 2.1 | 1.17 | 2.8 | 5.5 mm |
| 3.6 | 2 | 0.33 | 0.7 mm |

So Kim may walk slower *or* faster. With one step less in ten seconds the water already stays below the rim, and with 15 steps instead of 18 it stays quiet. (We let each step push equally hard. A quicker step really pushes harder, so slower is the better advice. Problem 7 does this properly.)

And the other way to help is friction. Kim lays a small board on the water. Now each swing has only half the size of the one before. Then Q = 3.142/0.693 = 4.5, and even in the worst pace the water rises by 0.9 centimetres. *For a push on the thing itself, friction matters only near the resonance, but there it is everything.* (When the ground does the shaking it is different, see Step 6.)

{% include figure.html name="fo-gain" caption="The gain against the ratio of the paces, for the qualities 1, 2, 5 and 30. Far from r = 1 the curves come together. The peak of the last one lies far outside, at 30." %}

### Step 4: Why the first steps go well

The formula says 6 centimetres. But after three steps there is almost nothing to see. The formula tells how it ends, not how it begins.

By lesson 15.2 the full solution is one solution plus all solutions without the push. Those are the motions of the kick, and they fade. *So the thing forgets its start, and in the end only the pace of the push is left.* That is why Step 2 could begin as it did.

At the start the two parts cancel, for the water is calm. In the pace ω₀ the steady part is A sin ω₀t, because it comes a quarter turn late. The kick has nearly the same pace and fades like $$e^{-ct/2}$$. So it must be −A $$e^{-ct/2}$$ sin ω₀t, and together this is nearly

$$y = A\,\big(1 - e^{-ct/2}\big)\,\sin\omega_0 t$$

The bracket grows as the kick fades: after n steps it is 1 − 0.9ⁿ.

| steps | 1 − 0.9ⁿ | height |
| --- | --- | --- |
| 5 | 0.41 | 2.4 cm |
| 10 | 0.65 | 3.9 cm |
| 15 | 0.79 | 4.7 cm |
| 30 | 0.96 | 5.7 cm |

There are Kim's ten steps. You can also see it as a household. Each step brings the same: π times the slow height, 6 millimetres. (Take the growth without friction from the end of this step. In one swing t grows by 2π/ω₀, so the size F t/(2ω₀) grows by πF/ω₀² = πF/k.) And each step costs a tenth of what is there. The water stops growing when a tenth of it is about 6 millimetres. *Big swings are not the work of a strong push. They are the work of many small ones that are not lost.*

And without any friction? Then nothing is lost, and it grows for ever along a straight line. In lesson 15.2 an input with the thing's own rate brought a factor t. Here it is again:

$$y = \frac{F}{2\omega_0}\;t\,\sin\omega_0 t$$

{% include figure.html name="fo-grow" caption="In step from rest. Thin: without friction it grows along two straight lines. Thick: with friction it grows at first in the same way and then stops at Q times the slow height." %}

**A rule of thumb.** After Q/3 swings two thirds of the full size are there, and after Q swings 96 per cent. A thing with a high quality can swing far, but it needs patience.

{% include viz.html type="function-plot" family="instep" caption="Above left: the gain. Above right: the push and the answer as arrows. Below: the motion from rest." %}

*Try it:* set the quality to 10 and move the pace slowly from 0.2 to 2. Watch the arrow of the answer turn from "with" over a quarter turn to "against". Then stop at 0.9. The motion from rest first grows too far, shrinks again, and only then becomes steady.

### Step 5: Nearly in step

What you saw at 0.9 has a reason. Leave out the friction and start at rest. The answer is a steady motion minus an own motion:

$$y = F\;\frac{\cos\omega t - \cos\omega_0 t}{\omega_0^2 - \omega^2}$$

Test it: at t = 0 it is 0, and its slope is 0. The first cosine brings the push, for (ω₀² − ω²) cos ωt is what y″ + ω₀²y makes of it. The second one brings nothing. In lesson 6.11 a difference of two cosines became a product:

$$y = \frac{2F}{\omega_0^2-\omega^2}\,\sin\frac{(\omega_0-\omega)\,t}{2}\,\sin\frac{(\omega_0+\omega)\,t}{2}$$

The second sine is the swing. The first one is slow, and it is the size of the swing. It grows, falls back to 0 and grows again: a *beat*, as with the two tuning forks of lesson 6.11. At first the pushes come in step. A little later they come late, and in the end they work against the swing that they have built themselves.

{% include figure.html name="fo-beats" caption="A push that is 5 per cent too slow (thick) and one that is in step (thin), both without friction. For the first five swings one can hardly tell them apart." %}

*In the first swings every near miss looks like resonance.* With a mistake of 5 per cent, the push is half a swing behind after ten swings, and only then does the motion get smaller. With friction the beats fade, and the small steady motion of the table remains.

### Step 6: When the ground does the shaking

Often nobody pushes. The *ground* shakes, and the thing stands on it with springs: a car on a road, a camera on a drone, a house in an earthquake. Let z be the movement of the ground. Spring and friction now see only the difference:

$$y'' = -k\,(y - z) - c\,(y' - z')$$

Bring z to the right side. The push is kz + cz′, two arrows at a right angle, and the triangle gives

$$\text{gain} = \sqrt{\frac{1 + (r/Q)^2}{(1-r^2)^2 + (r/Q)^2}}$$

{% include figure.html name="fo-base" caption="How much of the shaking of the ground arrives, for the qualities 1, 3 and 10. All curves pass through the same point. Left of it friction helps, right of it friction harms." %}

Where is the gain 1? When (1 − r²)² = 1, so at r = √2, and *for every Q*. Below this place the springs make it worse. Above it they protect. So a soft spring protects better than a stiff one: it makes ω₀ small and r large. And above √2 the friction carries the shaking *through*. A thing that is quite free would stand still.

## Where the formula comes from

The triangle was a picture. With complex numbers it becomes one line, and this line will be with you for the rest of the stage.

The push F cos ωt is the real part of $$F e^{i\omega t}$$. So look for a motion $$Y e^{i\omega t}$$ with a complex number Y. Each derivative brings a factor iω:

$$\big((i\omega)^2 + c\,(i\omega) + k\big)\,Y\,e^{i\omega t} = F\,e^{i\omega t}$$

In the bracket stands an old friend. It is the characteristic polynomial p(r) = r² + cr + k of lesson 15.3, but not at a root. It is taken at the place r = iω, the pace of the push:

$$Y = \frac{F}{p(i\omega)} = \frac{F}{k - \omega^2 + i\,c\,\omega}$$

The length of Y is A, and its angle is −φ. Since all numbers in the law are real, the real part of this motion solves the law with the real part of the push.

*Now you can see resonance in the plane.* With the two roots r and s, p(iω) = (iω − r)(iω − s). The length of a product is the product of the lengths. So

$$A = \frac{F}{\text{way from } i\omega \text{ to } r \;\cdot\; \text{way to } s}$$

The push walks up the imaginary axis as it gets quicker. The roots lie a little to the left of the axis, at the distance c/2. When the push passes close by a root, one of the ways becomes very short, and A becomes large. *The root says what a thing does by itself. Resonance is asking it for just that.*

{% include figure.html name="fo-plane" caption="The two roots of the bucket with a board on the water, and three paces on the imaginary axis. At the second one the way to the upper root is shortest." %}

If the root lies *on* the axis (c = 0) and the push hits it, then p(iω₀) = 0, and nothing can be divided. As in lesson 15.2 the guess needs a factor t. Put $$y = K\,t\,e^{i\omega_0 t}$$ into the law. All terms with t cancel, and 2iω₀K = F remains. The real part of $$\tfrac{F}{2i\omega_0}\,t\,e^{i\omega_0 t}$$ is (F/2ω₀) · t sin ω₀t. This is the growth of Step 4.

And where exactly is the top of the gain? A is largest when (k − ω²)² + c²ω² is smallest. With s = ω² this is a quadratic function of s, and its derivative −2(k − s) + c² is 0 at

$$\omega_{\text{top}}^2 = k - \frac{c^2}{2}$$

This is a little below ω₀. For weak friction nobody can measure the difference. But if c² is larger than 2k, so for Q below 0.71, there is no top at all. *A thing with that much friction has no resonance.*

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Draw the three arrows: spring forward, mass backward, friction across. Close the triangle with the push. Slow pushes meet the spring, quick ones the mass, and at the pace where the two cancel only the friction is left. How high it gets there you read from a kick: π divided by the logarithm of the shrinking.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: To sing a glass to pieces

**Asked.** A thin wine glass rings with 660 vibrations a second when it is tapped. After half a second the ring is down to half its size. A strong voice at a constant pressure would bend the rim by a thousandth of a millimetre. The glass breaks if the rim swings by 1 millimetre. Can a voice break it? How long must one sing, and how exactly must one hit the tone?

**Plan.** The ring gives the friction and the quality (Step 3). The full size is Q times the slow bending. The build-up of Step 4 gives the time. For the exactness look at the gain near r = 1.

**Work.** *Quality.* The ring fades like $$e^{-at}$$ with a = ln 2/0.5 = 1.386 per second, so c = 2a = 2.77. With ω₀ = 2π · 660 = 4,147

$$Q = \frac{4{,}147}{2.77} = 1{,}500$$

*Full size.* 1,500 times a thousandth of a millimetre is 1.5 millimetres. It is enough.

*Time.* One needs 1 of the 1.5 millimetres, so 1 − $$e^{-at}$$ = 0.667 and

$$t = \frac{\ln 3}{1.386} = 0.79 \text{ s}$$

*Exactness.* The gain must be at least 1,000. Let the voice be off by the share δ, so r = 1 + δ. Then 1 − r² is nearly −2δ, and the bracket in the gain must be small enough:

$$(2\delta)^2 + \frac{1}{1{,}500^2} \le \frac{1}{1{,}000^2}$$

This gives (2δ)² ≤ 0.556 · 10⁻⁶, so 2δ ≤ 0.000745, and δ is at most 0.00037. Of 660 vibrations that is a quarter of one.

**Close.** The voice must be right to *a quarter of a vibration in 660*, for nearly a second. From one key of the piano to the next there are 39. So it can be done, and it has been done, but hardly by chance. In lecture halls it is done with a loudspeaker. There one first measures the tone of the glass to about a tenth of a vibration, and then it takes about a second. Both numbers now make sense.

What if you are twice as loud? Then 500 times is enough, and δ may be 0.0009. That is 0.6 vibrations. *A high quality makes a thing sensitive, and choosy.* And put a finger on the rim: the glass now goes "tock", and the ring is down to half in 0.02 seconds. Then Q is 60, and nobody can break it.

{% include figure.html name="fo-glass" caption="The swing of the rim against the tone. Two vibrations beside the right tone, only a sixth of what is needed is left." %}

### Example 2: Your move. The microscope above the tram line

A laboratory lies in a cellar. When a tram goes by, the floor shakes 15 times a second, by 0.030 millimetres. Under the microscope the picture blurs when the table moves by more than 0.003 millimetres. The table will be put on springs.

- (a) Forget the friction. Which gain is needed, which r, and what must be the natural frequency of the table?
- (b) How far do such springs sink when the table is put on them?
- (c) Real springs bring some friction. Take Q = 5. Is the picture sharp? Which springs would you take?
- (d) A salesperson offers strong dampers with Q = 1, "against all vibrations". What do they do?
- (e) Why does one still want *some* friction?

<details class="check" markdown="1">
<summary>Part (a): how soft</summary>

The gain must be 0.003/0.030 = 0.1. We must be above √2, where r² − 1 is positive. So

$$\frac{1}{r^2-1} = 0.1 \qquad r^2 = 11 \qquad r = 3.32$$

The natural frequency is 15/3.32 = 4.5 a second, or lower.

</details>

<details class="check" markdown="1">
<summary>Part (b): one measurement with a ruler</summary>

Under its weight the table sinks until ky = g, with g = 9.81 metres per second squared. And k is ω₀² = (2π · 4.52)² = 807. So

$$y = \frac{g}{\omega_0^2} = \frac{9.81}{807} = 0.012 \text{ m}$$

It is 12 millimetres. *How far it sinks tells how fast it swings*, and the weight of the table is not needed. If somebody has put the table on hard rubber, and it sank by half a millimetre, then it is useless here.

</details>

<details class="check" markdown="1">
<summary>Part (c): with some friction</summary>

Now r/Q = 3.32/5 = 0.66, and

$$\text{gain} = \sqrt{\frac{1 + 0.44}{100 + 0.44}} = 0.120$$

The table moves by 0.0036 millimetres. This is a little too much. Softer springs help: with 3 swings a second r is 5, and the gain is √(2/577) = 0.059. The table moves by 0.0018 millimetres. These springs sink by 28 millimetres.

</details>

<details class="check" markdown="1">
<summary>Part (d): the dampers</summary>

For Q = 1 and r = 3.32

$$\text{gain} = \sqrt{\frac{1 + 11}{100 + 11}} = 0.33$$

The table moves by 0.01 millimetres. That is three times what is allowed. *The damper is a bridge for the shaking.* It holds the table to the floor.

</details>

<details class="check" markdown="1">
<summary>Part (e): why some friction</summary>

Because of everything that is not a tram. Somebody bumps against the table. Without friction it would swing for a very long time. With Q = 5 each swing is $$e^{-\pi/5} = 0.53$$ of the last one, and after five swings, about a second, 4 per cent are left. Also a tram that starts goes slowly through all paces, and for a moment it hits the natural frequency of the table.

</details>

**Close.** Three rules for quiet things: *soft springs, heavy table, little friction.* The mass makes the same springs softer in the sense of k, for k is pull per mass. And before all calculation ask which pace has to be kept out.

### Example 3: Off the usual path. The bridge with the correct report

**Asked.** A town gets a slim footbridge. By itself it swings up and down 3.1 times a second, and from side to side 0.95 times a second. It has very little friction, 0.7 per cent of the critical one. People walk with about 1.9 steps a second. The report says: "Both numbers are far from 1.9. For the sideways swing r is 2, and the gain is a third. There is no danger of resonance." On the day of the opening a crowd walks over it, and it swings from side to side so much that people hold on to the railing. Was the calculation wrong?

**The wrong turn.** The engineers look for a mistake in the 0.95. They measure again, and it is right. Then they say that the wind has done it.

**What went wrong.** Not the gain, but the pace of the push. *Which push?* Each foot pushes down, so there are 1.9 pushes downwards in a second. But sideways the left foot pushes to the left and the right foot to the right. After one step the push is reversed, and only after *two* steps does it come back. Its pace is half of 1.9:

$$\frac{1.9}{2} = 0.95$$

So r = 1. And Q = 1/(2 · 0.007) = 71. A sideways push that would bend the bridge by a millimetre, if it were constant, moves it by 7 centimetres.

{% include figure.html name="fo-feet" caption="Six steps from above, and the two pushes that they make. The push downwards comes back after each step, the push sideways after two." %}

**How to notice.** Before you put a pace into a formula, ask: *after what time does everything repeat, in this direction?* And a second question belongs to it. A real push is not a pure cosine. It also contains the double pace, and the threefold one. A mug of coffee swings 3.6 times a second, and yet it spills at 1.8 steps a second. (Stage 17 takes a push apart into its pure tones.)

**The right way.** One cannot forbid people to walk. One can move the natural frequency away, which for a finished bridge is expensive. Or one can put in dampers. The Millennium Bridge in London swayed like this when it opened in June 2000, and it was closed after two days. Its dampers brought the friction from about half a per cent to 20 per cent of the critical one. Then Q is 2.5, and the resonance is as good as gone.

**Close.** The formula was right, the numbers were right, and the sentence "far from 1.9" was right as well. It answered a question about another push. *The gain is easy. To name the push is the work.* (In London the walkers did something else, too. Problem 13 is about that.)

## What people get wrong

- **"A strong push makes a big swing."** Near its own pace a weak push does more than a strong one elsewhere. *How to notice:* ask how large it would be if the push stood still. If the swing is much larger than that, it is the pace.
- **"At resonance it goes to infinity."** Only without friction, and then only after an infinite time. *How to notice:* find Q, and count how many swings there are at all. A crash lasts one swing. It cannot build up anything.
- **Vibrations a second and radians a second are mixed up.** The formulas want ω = 2π times the number per second. In r = ω/ω₀ it does not matter, but in (k − ω²) it does. *How to notice:* if k = 128 belongs to "11.3", then the 1.8 may not stand beside it.
- **"More friction is always safer."** For a push on the thing itself, yes. For shaking ground, only up to √2. *How to notice:* ask through what the shaking gets in. If it also comes through the damper, be careful.
- **The angle of a quick push comes out negative.** For ω² > k the tangent is negative, and the calculator says −20° where 160° is right. *How to notice:* late means between 0 and 180 degrees. If k − ω² is negative, add 180.
- **The final formula is used for the first seconds.** *How to notice:* compare the time you look at with Q swings.
- **Every big swing is called resonance.** A squeaking door and a flag in the wind have no push with a pace of its own. They have negative friction. *How to notice:* ask who holds the clock. If the pace of the push comes from the swinging thing itself, it is not resonance. The paper of this lesson is about this.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find the size and the delay of the steady motion.

- (a) y″ + 4y′ + 4y = 10 cos t
- (b) y″ + 2y′ + y = 10 cos 2t
- (c) y″ + 0.5y′ + 9y = 6 cos 3t
- (d) y″ + 9y = 5 cos 2t
- (e) y″ + y = 8 cos 3t

<details class="check" markdown="1">
<summary>Solution</summary>

The legs are k − ω² and cω.

(a) 4 − 1 = 3 and 4 · 1 = 4. The long side is 5. So A = 10/5 = 2, and tan φ = 4/3, φ = 53°.

(b) 1 − 4 = −3 and 2 · 2 = 4. Again A = 2. But the first leg is negative, so φ = 180° − 53° = 127°.

(c) 9 − 9 = 0 and 0.5 · 3 = 1.5. In step. A = 6/1.5 = 4, φ = 90°.

(d) 9 − 4 = 5 and 0. So A = 1 and φ = 0. It goes with the push.

(e) 1 − 9 = −8 and 0. So A = 1 and φ = 180°. It goes against the push: y = −cos 3t.

**Check.** (e): y″ = 9 cos 3t, and 9 cos 3t − cos 3t = 8 cos 3t.

**Answer:** (a) 2, 53°. (b) 2, 127°. (c) 4, 90°. (d) 1, 0°. (e) 1, 180°.

</details>

**2.** The curve shows the gain of a machine on its feet.

{% include figure.html name="fo-read" caption="The gain against the pace of the push." %}

- (a) Read off the natural frequency and Q.
- (b) A constant push would bend it by 0.5 millimetres. How far does it swing with the same push at 2 and at 8 a second?
- (c) It gets a kick. By which factor does each swing shrink?
- (d) About how wide is the peak at the height 5.7, which is 1/√2 of the top? Compare with 4/Q.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The top is at 4 a second, and it is 8 high. So Q = 8.

(b) At 2 a second r = 0.5, and the gain is about 1/(1 − 0.25) = 1.33: 0.67 millimetres. At 8 a second r = 2, and the gain is about 1/(4 − 1) = 0.33: 0.17 millimetres.

(c) Q = π/ln(1/q), so q = $$e^{-\pi/8}$$ = 0.68.

(d) From about 3.75 to 4.25, so 0.5 wide. And 4/8 = 0.5. This is no accident (problem 12).

**Check.** With friction the gain at r = 0.5 is 1/√(0.75² + 0.0625²) = 1.329. The friction does not matter there.

**Answer:** (a) 4 a second, Q = 8. (b) 0.67 mm and 0.17 mm. (c) 0.68. (d) 0.5 a second, the same as 4/Q.

</details>

**3.** Find the whole motion, from rest at y = 0.

- (a) y″ + 4y = 3 cos t
- (b) y″ + 4y = 4 cos 2t
- (c) y″ + 2y′ + 5y = 10 cos t

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The steady part is 3/(4 − 1) cos t = cos t. The own motions are cos 2t and sin 2t. For y(0) = 0 and y′(0) = 0 one needs −cos 2t. So y = cos t − cos 2t.

(b) In step. By Step 4, y = (4/(2 · 2)) t sin 2t = t sin 2t.

(c) p(i) = 5 − 1 + 2i = 4 + 2i, and 10/(4 + 2i) = 10(4 − 2i)/20 = 2 − i. The real part of (2 − i)(cos t + i sin t) is 2 cos t + sin t. The own motions have the roots −1 ± 2i:

$$\begin{aligned} y = {}& 2\cos t + \sin t \\[4pt] & + e^{-t}(A\cos 2t + B\sin 2t) \end{aligned}$$

From y(0) = 0 comes A = −2. From y′(0) = 1 − A + 2B = 0 comes B = −1.5.

**Check.** (b): y′ = sin 2t + 2t cos 2t and y″ = 4 cos 2t − 4t sin 2t. Add 4y, and 4 cos 2t is left.

**Answer:** (a) cos t − cos 2t. (b) t sin 2t. (c) 2 cos t + sin t − $$e^{-t}$$(2 cos 2t + 1.5 sin 2t).

</details>

**4.** Backwards. A thing is pushed with F cos ωt. At ω = 3 it swings by 2 centimetres and is exactly a quarter turn late. A constant push of the same strength moves it by 0.5 centimetres.

- (a) Find k, F and c.
- (b) Find Q in two ways.
- (c) How far does it swing at ω = 6?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A quarter turn late means k = ω² = 9. The slow height F/k is 0.5, so F = 4.5. And cω · 2 = F gives c = 4.5/6 = 0.75.

(b) Q = ω₀/c = 3/0.75 = 4. Or: the gain in step is 2/0.5 = 4.

(c) k − ω² = −27 and cω = 4.5. The long side is 27.37, and A = 4.5/27.37 = 0.16 centimetres.

**Check.** r = 2 without friction gives a third of the slow height, 0.167. The friction makes it a little smaller.

**Answer:** (a) k = 9, F = 4.5, c = 0.75. (b) 4. (c) 0.16 cm.

</details>

**5.** True or false?

- (a) If F is doubled, the steady swing is doubled.
- (b) If F is doubled, the resonance moves to another pace.
- (c) A child on a swing is pushed at every second swing only. This also works.
- (d) In step, the thing is at its highest place when the push is strongest.
- (e) A thing with Q = 100 has almost its full swing after 10 swings.
- (f) Without friction and out of step, the motion from rest never becomes steady.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. F stands in front of everything. The law is linear.

(b) False. The place depends on k and c only.

(c) True. The push then comes with half the pace. But a short push is not a cosine, and it contains the double pace as well. Between two pushes the swing keeps most of its size.

(d) False. It is a quarter turn late. When the push is strongest, the thing passes the middle at full speed.

(e) False. After 10 swings the bracket is 1 − $$e^{-10\pi/100}$$ = 0.27.

(f) True. The own motion does not fade, so the beats go on for ever.

**Check.** For (d) think of the swing: you push when it comes through the lowest place and moves away from you, or shortly after the turn. You never push while it comes towards you.

**Answer:** (a) True. (b) False. (c) True. (d) False. (e) False. (f) True.

</details>

### In the wild

**6.** *The church bell again.* In lesson 9.15 a ringer pulled a bell of two tonnes. Its natural time is 3.0 seconds, the pull has the size b = 0.02 metres per second squared, and

$$x = b\,\frac{\cos\omega t - \cos\omega_0 t}{\omega_0^2-\omega^2}$$

was given without a reason.

- (a) What is the law of the bell? Show that this x solves it and starts from rest.
- (b) In step the bell came to 0.29 metres after one minute. Now the bell loses 1 per cent of its size in each swing. How far does it get in the long run, and how far after one minute?
- (c) How long until it has two thirds of its full swing?
- (d) A beginner pulls every 3.1 seconds. Without friction, after how many seconds does the bell stand still again?
- (e) The bell must stop. What does the ringer do?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A thing with a pace of its own gets small pulls in a rhythm. That is Step 4 and Step 5.

(a) x″ + ω₀²x = b cos ωt. Put x in. The part with cos ωt brings (ω₀² − ω²) times itself, so b cos ωt. The part with cos ω₀t brings 0. At t = 0 both cosines are 1 and both slopes are 0.

(b) Q = π/ln(1/0.99) = 3.142/0.01005 = 313. The slow height is b/ω₀² = 0.02/4.386 = 0.00456 metres. In the long run it is 313 · 0.00456 = 1.43 metres. One minute is 20 swings, and 1 − 0.99²⁰ = 0.182, so 0.26 metres. Without friction it was 0.29. In the first minute the friction hardly matters.

(c) After Q/3 = 104 swings, about 5 minutes.

(d) After one beat. The two paces differ by 1/3.0 − 1/3.1 = 0.01075 swings a second. That is one swing in 93 seconds, or 30 pulls.

(e) They pull at the wrong time on purpose: against the motion, a half swing later. It takes about as many pulls to stop it as it took to start it.

**Check.** Each pull adds π · 0.00456 = 0.0143 metres. Twenty pulls are 0.29. That is the number of lesson 9.15.

**Answer:** (a) x″ + ω₀²x = b cos ωt. (b) 1.43 m, and 0.26 m after a minute. (c) About 5 minutes. (d) 93 s. (e) Pull against the motion.

</details>

**7.** *The pump in the cellar.* In lesson 9.13 a pump on rubber feet shook at x hundred turns a minute by

$$f(x) = \frac{2x^2}{\sqrt{x^4 - 7.84x^2 + 16}}$$

hundredths of a millimetre. Something in it turns and is a little out of balance.

- (a) Why does the push grow with the square of x?
- (b) The law is y″ + cy′ + ky = 2x² cos(xt), with the time in suitable units. Find c and k from the formula.
- (c) Find Q and the pace of the resonance in turns a minute.
- (d) Find the highest value exactly. (Divide top and bottom by x².)
- (e) Why does the shake stay at 2 for high speeds, no matter which feet one takes?
- (f) The pump must run at 1,400 turns. On the way up it passes 200. What do you tell the caretaker?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The push comes from inside, once in each turn. So its pace is the speed of the motor.

(a) A small mass that goes round in a circle pulls outwards with its mass times the radius times the square of the pace. (Lesson 9.7: the second derivative of a circular motion has the factor ω².)

(b) The triangle has the legs k − x² and cx. So the bracket under the root is

$$(k - x^2)^2 + c^2x^2 = x^4 - (2k - c^2)\,x^2 + k^2$$

k² = 16 gives k = 4. And 8 − c² = 7.84 gives c² = 0.16, c = 0.4.

(c) ω₀ = 2, so 200 turns a minute. Q = 2/0.4 = 5.

(d) f = 2/√(1 − 7.84u + 16u²) with u = 1/x². The quadratic is smallest at u = 7.84/32 = 0.245, where it is 1 − 0.9604 = 0.0396. So f = 2/0.199 = 10.05, at x = 1/√0.245 = 2.02. Because the push grows with x, the top lies a little *above* 2 here.

(e) For quick turns the mass rules, and y = −(push)/x² = −2 cos(xt). The feet have no say. The pump and the small mass turn about their common centre of mass. Only balancing helps.

(f) Go through quickly, and never stay there. But do not hope for too much. At 200 turns it needs about Q/3, so two turns, to come near its full shake, and two turns take 0.6 seconds. With such a low Q even a quick start brings a good part of it.

**Check.** f(2) = 8/0.8 = 10 = 2Q. In step the gain is Q, and the push is 2 · 4 = 8, so the slow height is 8/4 = 2.

**Answer:** (a) The pull outwards has the factor ω². (b) c = 0.4, k = 4. (c) Q = 5, 200 turns. (d) 10.05 at x = 2.02. (e) It turns about the centre of mass. (f) Pass 200 quickly.

</details>

**8.** *The highest tides of the world.* The Bay of Fundy in Canada and the sea in front of it are like a long tub, open to the ocean. If one could push the water once, it would swing to and fro in about 13.3 hours (Garrett, 1972). The ocean pushes at the mouth: the Moon's tide every 12.42 hours, and the Sun's every 12.00.

- (a) Find the gain for the Moon, without friction and with Q = 5.
- (b) Find it for the Sun, with Q = 5. By its pull the Sun's tide should be 0.46 of the Moon's. What becomes of this share in the bay?
- (c) How many hours does the high water in the bay come after the push of the Moon?
- (d) A dam with turbines would cut off the end of the bay. Would the bay swing faster or slower? Suppose it becomes 12.9 hours. What happens to the tides at the coast outside the dam?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A thing with its own time, 13.3 hours, and a push with a given time. The times stand in the bottom, so r = 13.3/12.42.

(a) r = 1.071 and 1 − r² = −0.147. Without friction the gain is 1/0.147 = 6.8. With r/Q = 0.214 it is 1/√(0.147² + 0.214²) = 1/0.260 = 3.85.

(b) r = 13.3/12 = 1.108, 1 − r² = −0.228 and r/Q = 0.222. The gain is 1/0.318 = 3.14. The share becomes 0.46 · 3.14/3.85 = 0.38. *So the difference between spring tides and neap tides is smaller there.* (Measured, the share is still smaller, for the Atlantic is a tub as well.)

(c) tan φ = 0.214/(−0.147). The leg is negative, so φ = 180° − 55.5° = 124.5°. Of 12.42 hours that is 4.3 hours.

(d) A shorter tub swings faster. With 12.9 hours r = 1.039, 1 − r² = −0.079 and r/Q = 0.208. The gain is 1/0.222 = 4.5. That is about 17 per cent more than 3.85. *A dam at the end of the bay raises the tides along the whole coast*, for hundreds of kilometres. Such plans were studied, and this was one of the objections.

**Check.** The bay is a little too long to be in step. Everything that makes it shorter brings it nearer to resonance.

**Answer:** (a) 6.8 and 3.85. (b) 3.14, and 0.38 instead of 0.46. (c) 4.3 hours. (d) It swings faster, and the tides rise by about 17 per cent.

</details>

**9.** *Which houses fell.* In September 1985 an earthquake shook Mexico City. A part of the city stands on the soft bed of an old lake, and this ground swung to and fro in about 2 seconds, many times. As a rule of thumb, a house with n storeys swings by itself in n/10 seconds.

- (a) Which houses are in step with the ground?
- (b) Use the gain of Step 6 with Q = 10. Find it for 5, 10, 15, 20, 30 and 40 storeys.
- (c) The heaviest damage was in houses with 6 to 15 storeys, and not at 20. When a house cracks, its walls become softer. Suppose k falls to a half. How does this change its own time?
- (d) Use (c) to explain which houses fell.
- (e) An old church of thick stone walls, 12 metres high, had no damage. Why?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The ground shakes, not a push on the house. So it is Step 6. And r is the time of the house divided by the time of the ground, r = n/20.

(a) n/10 = 2, so 20 storeys.

(b) See the table. For n = 15, for example, r = 0.75, r/Q = 0.075, and the gain is √(1.0056/(0.1914 + 0.0056)) = 2.26.

| storeys | r | gain |
| --- | --- | --- |
| 5 | 0.25 | 1.07 |
| 10 | 0.5 | 1.33 |
| 15 | 0.75 | 2.26 |
| 20 | 1 | 10 |
| 30 | 1.5 | 0.80 |
| 40 | 2 | 0.34 |

(c) ω₀ = √k becomes smaller by √½, so the own time becomes 1.41 times as long.

(d) A house with 14 storeys begins with r = 0.7. It cracks, and then r = 0.99. *The damage carries it into the resonance*, and the gain goes from about 2 to about 10. A house with 20 storeys that cracks goes from r = 1 to 1.41, and there the gain is 1. *The damage carries it out.* So those below 20 are in the greater danger. And the more a house cracks, the lower it may have been.

(e) It is stiff and low, and its own time is a small part of a second. So r is nearly 0, and the gain is 1. It just moves along with the ground.

{% include figure.html name="fo-city" caption="What happens to two houses when their stiffness falls to a half." %}

**Check.** At r = √2 the gain is exactly 1, for every Q (Step 6). The cracked house of 20 storeys lands just there.

**Answer:** (a) 20 storeys. (b) 1.07, 1.33, 2.26, 10, 0.80, 0.34. (c) 1.41 times as long. (d) Lower houses crack into the resonance, higher ones out of it. (e) It is much quicker than the ground.

</details>

**10.** *Finding one station.* In a radio, a coil L, a resistor R and a capacitor C stand in a circle, and the antenna brings a voltage. For the charge q

$$L\,q'' + R\,q' + \frac{1}{C}\,q = V\cos\omega t$$

- (a) Translate: what plays the mass, the friction and the spring? Find ω₀ and Q in terms of L, R and C.
- (b) L = 0.2 millihenry and R = 10 ohms. You want the station at 999 kilohertz. How large must C be? What is Q?
- (c) The next station sends at 1,008 kilohertz, equally strong. How large is its share, compared with yours?
- (d) Why not take Q = 2,000? (A station needs about 4.5 kilohertz on each side for the voice.)
- (e) You turn the knob, and it changes C. By what factor must C change to go from 600 to 1,200 kilohertz?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The same law with other letters. *Whoever has solved one has solved both.*

(a) Divide by L. The coil is the mass, the resistor is the friction c = R/L, and 1/(LC) is k. So ω₀ = 1/√(LC) and Q = ω₀L/R.

(b) ω₀ = 2π · 999,000 = 6.277 · 10⁶. C = 1/(ω₀²L) = 1/(3.940 · 10¹³ · 2 · 10⁻⁴) = 1.27 · 10⁻¹⁰ farad. Q = 6.277 · 10⁶ · 2 · 10⁻⁴/10 = 126.

(c) r = 1,008/999 = 1.009. So 1 − r² = −0.0181 and r/Q = 0.0080. The gain is 1/0.0198 = 50.5. That is 0.40 of 126. The neighbour is still there, at 40 per cent.

(d) With Q = 2,000 the peak is 999/2,000 = 0.5 kilohertz wide. The neighbour is gone, but so are the high tones of the voice. *A choosy receiver hears nothing but one tone.* Good radios use several circles, one after the other, for a peak with a flat top and steep sides.

(e) The pace doubles, so LC must fall to a quarter.

**Check.** In (c) use the rule of Example 1: 2δ = 0.018, and 2δQ = 2.27. The share is 1/√(1 + 2.27²) = 0.40.

**Answer:** (a) L, R, 1/C; ω₀ = 1/√(LC), Q = ω₀L/R. (b) 127 picofarads, Q = 126. (c) 0.40. (d) It would cut off the voice. (e) To a quarter.

</details>

### Stretch

**11.** *Where is the top?* Write the gain with r and Q.

- (a) Show that the top is at r² = 1 − 1/(2Q²), and that it is Q/√(1 − 1/(4Q²)) high.
- (b) How large is the mistake if one says "at r = 1, and Q high", for Q = 30 and for Q = 1?
- (c) For which Q is there no top?
- (d) A loudspeaker shall make all tones equally loud, down to a deep limit. Why does one take Q = 1/√2? What does the gain become?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let s = r². Under the root stands (1 − s)² + s/Q². Its derivative −2(1 − s) + 1/Q² is 0 at s = 1 − 1/(2Q²). There

$$\begin{aligned} (1-s)^2 + \frac{s}{Q^2} &= \frac{1}{4Q^4} + \frac{1}{Q^2} - \frac{1}{2Q^4} \\[4pt] &= \frac{1}{Q^2}\left(1 - \frac{1}{4Q^2}\right) \end{aligned}$$

One divided by the root of this is the height.

(b) For Q = 30: r = 0.9997 and the height is 30.004. For Q = 1: r = 0.707 and the height is 1.155 instead of 1. At Q = 1 the rule is no longer good.

(c) If 1 − 1/(2Q²) is not positive, so for Q ≤ 1/√2 = 0.707. Then the gain falls from the beginning.

(d) With 1/Q² = 2 the middle terms cancel: (1 − s)² + 2s = 1 + s². The gain is

$$G = \frac{1}{\sqrt{1 + r^4}}$$

It stays near 1 as long as possible and has no hump. At r = 0.5 it is still 0.97. (For a loudspeaker the picture is upside down, since there the loudness goes with the acceleration. r becomes 1/r, and the curve is the same.)

**Check.** Q = 1/√2 in (a): the height is (1/√2)/√(1 − ½) = 1, at r = 0. The top has moved to the start.

**Answer:** (a) As shown. (b) Hardly anything for 30, and 15 per cent for 1. (c) Q ≤ 0.707. (d) No hump: 1/√(1 + r⁴).

</details>

**12.** *Who pays for the swing?* The power of a push is the push times the speed.

- (a) Show that in the steady motion the push brings on average ½ F ω A sin φ.
- (b) Show that this is ½ c ω²A². What does this say?
- (c) Show that the power is largest exactly at ω₀.
- (d) Show that the power is half as large where $$\lvert k-ω²\rvert$$ = cω, and that these two places are exactly c apart. Conclude: Q = ω₀/width.
- (e) The bucket: how wide is its peak, in steps a second?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The speed is −ωA sin(ωt − φ) = ωA(sin φ cos ωt − cos φ sin ωt). Times F cos ωt. On average cos² gives ½, and cos · sin gives 0. So ½FωA sin φ is left.

(b) In the triangle F sin φ is the leg cωA. So it is ½ cω²A². The friction takes cy′ · y′, on average ½ cω²A². *In the steady motion the push pays exactly what the friction eats.* The spring and the mass only lend.

(c) Put A in:

$$P = \frac{c\,\omega^2F^2/2}{(k-\omega^2)^2 + c^2\omega^2} = \frac{F^2/(2c)}{1 + \left(\dfrac{k-\omega^2}{c\,\omega}\right)^2}$$

The bottom is smallest when the bracket is 0, so at ω² = k, for every friction.

(d) Half means that the square is 1, so k − ω² = ±cω. The positive solutions are

$$\omega = \sqrt{k + \tfrac{c^2}{4}} \pm \tfrac{c}{2}$$

They are c apart. And Q = ω₀/c.

(e) 1.8/30 = 0.06 steps a second. *Kim could not have hit it better by trying.*

**Check.** Problem 2: a peak at 4 with the width 0.5, and Q = 8.

**Answer:** (a), (b), (d) as shown. The push pays the friction. (c) At ω₀. (e) 0.06 steps a second.

</details>

**13.** *The bridge that pushes itself.* When a bridge moves sideways, walkers set their feet wider and push in the direction in which it is just moving. Tests in London gave about 300 newtons for each metre per second, for each person. Take the bridge of Example 3 with a moving mass of 250,000 kilograms, 0.95 swings a second and 0.7 per cent of the critical friction.

- (a) Write the law for N walkers. Where does N appear?
- (b) At which N does the friction become 0?
- (c) 100 people walk on it. How long does a sway of 1 millimetre need to become 5 centimetres?
- (d) A test with 35 people shows no swaying worth mentioning. The report says: "With 100 people it will be three times as much." What do you answer?
- (e) How many people are allowed with 20 per cent of the critical friction?
- (f) In what is this different from resonance?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The push is 300 N y′. It has the form of the friction, with the other sign:

$$M\,y'' + (C - 300\,N)\,y' + K\,y = 0$$

(b) ω₀ = 2π · 0.95 = 5.97. C = 0.007 · 2ω₀M = 0.007 · 2 · 5.97 · 250,000 = 20,900. So N = 20,900/300 = 70.

(c) C − 30,000 = −9,100, and divided by M that is −0.0364. The size grows like $$e^{0.0182t}$$. For the factor 50 one needs ln 50/0.0182 = 215 seconds, between three and four minutes.

(d) Up to 69 people everything fades. From 70 on everything grows. *The effect is not proportional to the number, it has a threshold.* A test below the threshold shows nothing at all. One must measure the friction: with 35 people it is already down to a half, and that can be seen in the ring after a kick.

(e) 20 per cent is 20/0.7 = 28.6 times as much friction, so about 1,990 people.

(f) There is no push with a clock of its own. The right side is 0. The bridge gives the pace, and the walkers only bring energy. So one cannot get out of step with it.

**Check.** In (b) the mass is in C, too. A heavier bridge with the same share of friction carries more people.

**Answer:** (a) As −300N in the friction. (b) 70. (c) 215 s. (d) There is a threshold; measure the friction. (e) 1,990. (f) The push has no clock of its own.

</details>

## In a paper

K. Yusuf Billah and Robert H. Scanlan, "Resonance, Tacoma Narrows bridge failure, and undergraduate physics textbooks", American Journal of Physics 59, 1991. On 7 November 1940 a new suspension bridge in the state of Washington twisted for three quarters of an hour in a steady wind and then broke. There is a film of it. Since then it has been *the* example of resonance in textbooks. The two authors, one of them an engineer who had studied the wind on bridges for decades, went through some thirty textbooks and found the same story in them. They show that it is wrong.

**The task.** The textbooks say: the wind pushed the bridge in its own pace. The equation for this is the first one of the paper, and it is ours: mx″ + bx′ + kx = F cos ωt. But the wind blew steadily. *Where should a steady wind get a pace from?*

**The idea.** There is one good candidate. Behind a blunt body the wind breaks into whirls, on the upper and on the lower side by turns. You see it in a flag, and you hear it in a wire. The number of whirls in a second is

$$f = \frac{S\,U}{D}$$

where U is the speed of the wind and D the height of the body. S is a number that belongs to the shape. Here D = 8 feet and S is about 0.11. So one can calculate the pace of the push, and compare it.

The authors then propose another law. The force of the wind depends on the *motion of the bridge itself*, on its angle α and on its speed α′. A force with α′ belongs on the left side, to the friction. *And there it can make the friction negative.*

**Count along.** The wind blew with 42 miles an hour. That is 42 · 22/15 = 61.6 feet a second. So the whirls came 0.11 · 61.6/8 = 0.85 times a second. The bridge twisted 12 times a minute, and that is 0.2 a second. So r = 4.2, and the gain is 1/(4.2² − 1) = 0.06. *The whirls were four times too quick, and the bridge must have been nearly deaf to them.* The paper says "wholly out of synch".

Now the friction. In the wind tunnel one had measured how much friction the wind takes away, for a model of the same cross-section. The table of the paper says at which wind the friction is just 0, if the bridge itself has the damping ratio in the first column.

| damping ratio | wind, miles an hour |
| --- | --- |
| 0.003 | 17.0 |
| 0.005 | 18.6 |
| 0.010 | 22.9 |
| 0.015 | 27.4 |
| 0.020 | 30.6 |

The bridge had about 0.005. So from 18.6 miles an hour on its friction was below zero. On that day the wind was more than twice as strong.

{% include figure.html name="fo-tacoma" caption="What is left of the friction of the bridge against the wind, from the table of the paper. Below zero every twist grows. At 10 miles an hour the whirls would have been in step." %}

**Work it.**

- (a) At which wind would the whirls be in step with the twisting?
- (b) The tests were made with a model of the whole bridge, 1 to 50. Its speeds must be multiplied by √50. In the model the twisting began at 3.3 feet a second. Which wind is that, in miles an hour? And 5 feet a second, where it became violent?
- (c) At 30.6 miles an hour the wind takes away a damping ratio of 0.020. What is left for the bridge? How long does a twist need to double?
- (d) The twisting lasted about 45 minutes. How often would it have doubled in this time? What follows?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) U = f D/S = 0.2 · 8/0.11 = 14.5 feet a second, or 9.9 miles an hour. That is a light breeze.

(b) 3.3 · √50 = 23.3 feet a second, and divided by 22/15 this is 15.9 miles an hour. It fits the table. 5 · √50 = 35.4 feet a second, or 24.1 miles an hour.

(c) 0.005 − 0.020 = −0.015. The size grows like $$e^{at}$$ with a = 0.015 · 2π · 0.2 = 0.0188 per second. It doubles in ln 2/0.0188 = 37 seconds, that is in about seven twists.

(d) 2,700/37 = 73 times. And 2⁷³ is about 10²². Even a twist as small as an atom would have been larger than the bridge long before. So the law with a constant negative friction cannot hold for the 45 minutes. It tells how it *began*. Something stopped the growth at a large size and held it there.

</details>

**What came out.** The authors do not say that the word resonance is forbidden. In a loose sense, a thing that swings strongly in its own pace, it even fits. But they separate two laws. In the first, a push with its own clock stands on the right side. In the second, the right side is 0 and the friction is negative. They call it "self-excitation". As they put it, "forced resonance and self-excitation are fundamentally different phenomena". And whoever wants to prevent it must do different things. Against resonance one changes the pace. Against negative friction one changes the *shape*. The new bridge got an open framework through which the wind can blow.

**Read closely.** Three things.

*First*, a slip with the units. On page 123 it says that the model twisted without limit at "around 5 ft/s which corresponds to a full-scale speed of about 35 mph". In (b) you found 35.4 *feet a second*. In miles an hour that is 24. Two paragraphs before, for 3.3, the factor 15/22 is there. Here it was forgotten. For the argument it is even better: the wind of 42 was not a little above this speed but far above it. *If a number comes twice by the same way, do it both times yourself.*

*Second*, what the law does not tell. In (d) the constant negative friction ran away much too quickly. The paper knows this and says that the damping changes when the twist becomes large. But the table has one number for each wind, however large the twist is. So it proves that the bridge had to begin, and it does not explain the 45 minutes, nor why it broke. How a motion can grow and still stay limited comes in lesson 15.7.

*Third*, where the whirls came from. A twisting bridge does have whirls behind it, and in the pace of the twist. That looks like a proof for the old story. The authors turn it round: a plate that twists makes whirls in its own pace. "Did the vortices cause the motion or the motion cause the vortices?" *If two things have the same pace, this does not say who leads.* One has to stop one of them. Hold the bridge still in the tunnel, and the whirls come 0.85 times a second.

**Four things for a reader.**

1. For every "resonance" ask who holds the clock of the push. If you find none, look at the sign of the friction.
2. Calculate the pace of the push before you believe the story. Here it took one line.
3. A linear law tells whether something begins. It does not tell how it ends.
4. A good story is copied from book to book. Thirty sources that copied from each other are one source.

## In code

Optional. Nothing later depends on it.

`ride` follows a pushed swing in small steps, without any formula of this lesson. `gain` is the formula. If both agree, then we have understood it.

```python
from math import cos, hypot, pi


def ride(c, k, push, end, step=0.0005):
    """Follow y'' + c y' + k y = push(t) from rest; return all heights."""
    y, v, heights = 0.0, 0.0, []
    for n in range(int(end / step)):
        t = n * step
        v += step / 2 * (push(t) - c * v - k * y)
        y += step * v
        v += step / 2 * (push(t + step) - c * v - k * y)
        heights.append(y)
    return heights


def gain(r, quality):
    return 1 / hypot(1 - r * r, r / quality)


if __name__ == "__main__":
    own, quality = 2 * pi * 1.8, 29.8
    c, k = own / quality, own**2
    print("steps    after 10   after 200   triangle")
    for pace in (0.9, 1.5, 1.7, 1.8, 1.9, 2.1, 3.6):
        w = 2 * pi * pace
        seen = ride(c, k, lambda t: 2.0 * k * cos(w * t), 200 / pace)
        swing = len(seen) // 200
        first, last = max(seen[: 10 * swing]), max(seen[-swing:])
        print(f"{pace:5}  {first:7.1f} mm  {last:7.1f} mm"
              f"  {2.0 * gain(pace / 1.8, quality):6.1f} mm")
```

It prints:

```text
steps    after 10   after 200   triangle
  0.9      2.9 mm      2.7 mm     2.7 mm
  1.5     11.1 mm      6.5 mm     6.5 mm
  1.7     25.0 mm     17.8 mm    17.8 mm
  1.8     37.1 mm     59.6 mm    59.6 mm
  1.9     23.6 mm     16.7 mm    16.7 mm
  2.1      9.5 mm      5.5 mm     5.5 mm
  3.6      0.7 mm      0.7 mm     0.7 mm
```

The last two columns come from the law alone and from the triangle alone. After 200 steps they agree. The column with 10 steps shows the largest height until then. At 1.7 it is 25 millimetres, more than the 18 at which the water settles later. The push has not yet fallen behind by much, and so the water starts as if it were in step (Step 5).

**Your turn.** The pump of problem 7 must go through its resonance at 200 turns a minute. Let it speed up evenly from 0 to 600 turns, in half a second, in 2, 10, 60 and 300 seconds. What is the largest shake on the way? The push is 2ω² cos θ, where θ is the angle through which the motor has turned. Do it for Q = 5 and for a pump with less friction, Q = 50.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def highest(seconds, quality, top=600):
    """The largest shake while the motor speeds up evenly to the top."""
    own = 2 * pi * 200 / 60
    rise = 2 * pi * top / 60 / seconds
    push = lambda t: 2 * (rise * t) ** 2 * cos(rise * t * t / 2)
    return max(map(abs, ride(own / quality, own**2, push, seconds)))


print("start takes   Q = 5   Q = 50")
for seconds in (0.5, 2, 10, 60, 300):
    print(f"{seconds:9} s  {highest(seconds, 5):6.1f}  {highest(seconds, 50):7.1f}")
```

It prints:

```text
start takes   Q = 5   Q = 50
      0.5 s     5.6      6.8
        2 s     7.5     11.3
       10 s     9.5     22.6
       60 s    10.2     44.5
      300 s    10.1     70.4
```

For Q = 5 hurry helps little. Such a swing has built up after two turns, and only a start in half a second cuts it to a half. For Q = 50 the full shake would be 100. It needs about 17 turns to get there, and a start in 10 seconds does not give it the time. Even five minutes are too short for that. *The sharper the resonance, the more it helps to pass it quickly.* But the motor must be strong enough. A weak one can get stuck there, because the shaking eats its power (problem 12).

</details>
