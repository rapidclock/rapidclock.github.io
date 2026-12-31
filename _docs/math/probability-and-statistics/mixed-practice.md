---
title: "Stage 14 Mixed Practice"
description: "Twenty-four problems from the whole stage on probability and statistics, in no order and without labels, each with a complete solution. A suitcase that does not come, a shelf that may be too short, an auction in which the winner loses, a mushroom of which you are almost sure, cows that stand to the north. Nobody says which distribution fits and which bound to use. You practise the questions that come first. What is random here, what is counted, what is independent, and who chose the cases?"
kind: practice
level: Advanced
time: 4 h
math: true
prereqs:
  - /math/probability-and-statistics/information-entropy-cross-entropy-and-divergence/
next:
  - /math/probability-and-statistics/paper-lab/
---

A lesson on the Poisson distribution has Poisson problems. Outside, a suitcase does not come, and nobody says that this is a problem about Bayes' rule with a clock in it. Most wrong answers in this field are correctly calculated. They answer another question.

This page has twenty-four problems from all sixteen lessons, in no order.

## How to work

The four moves stay the same, in writing:

1. **Asked.** A chance, a mean, a spread, a guarantee, a decision? About one case or about many?
2. **Plan.** Say what is random and how it comes about. Then listen:
   - "How many of n" wants the **binomial**, "how many in an hour, on a pond, on a page" the **Poisson**, "how long until" the **geometric** or the **exponential**.
   - "The sum" or "the mean" of many wants the **bell**, and the σ of the sum comes first.
   - "The largest", "the first", "the weakest" want a **product of chances**.
   - "Now that I know" wants **odds times ratio**.
   - "At most, guaranteed" wants a **bound**, and the bound follows from what you know: only the mean, also σ, or independence.
   - "Is that chance?" wants the **boring world** first.
3. **Work.** Estimate before you calculate. In this field a factor of 100 is easily lost without anybody noticing.
4. **Close.** Ask three things. *Is it really independent? Who chose the cases? What would I do differently if the answer were half as large?*

Every solution opens with a line called **Recognise it**. It says what in the wording gives the kind of problem away. Read it even where you were right.

Do them in two sittings of twelve.

## Problems 1 to 12

**1.** Answer without calculating, or nearly. One line of reason for each.

- (a) One cherry in 400 has kept its stone. A cake has 200 cherries. How likely is a cake without any stone?
- (b) You open mussels until you find a pearl. One in fifty has one. How many do you open on the average, and how likely are you to need more than fifty?
- (c) Of 30 pupils 12 wear glasses. Five are drawn by lot. Is the number with glasses among them binomial? What is its mean?
- (d) It rains on Saturday with 0.7 and on Sunday with 0.6. How likely is it at least that it rains on both days?
- (e) X and Y are independent with σ = 3 and σ = 4. What is the σ of X − Y?
- (f) The mean of 100 measurements has an error of 0.5. How many do you need for 0.25?
- (g) A waiting time has the mean of 20 minutes. More is not known. How likely can it be at most to wait 100 minutes or longer?
- (h) A study reports p = 0.03. "So the effect is real with 97 per cent." Correct?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** None of these wants a long calculation. Each asks for one fact that you can say in a sentence. If a sentence is missing, that lesson deserves a second visit.

(a) Many cherries, each with a tiny chance: Poisson with the mean 0.5. $$e^{-0.5}=0.61$$ (lesson 14.3).

(b) Geometric: **50** on the average. More than fifty: 0.98⁵⁰ = **0.36**, about 1/e (lessons 14.3 and 14.4).

(c) No. Whoever has been drawn is not put back, so the draws depend on each other. But the mean does not ask for that: 5 · 12/30 = **2** (lesson 14.4).

(d) 0.7 + 0.6 − 1 = **0.3**. The two dry days have 0.3 and 0.4, and together they cannot cover more than 0.7 (lesson 14.1).

(e) **5**. Variances add, also for a difference: 9 + 16 = 25 (lesson 14.5).

(f) **400**. Half the error costs four times the work (lesson 14.10).

(g) At most **1/5**, by Markov (lesson 14.9).

(h) No. 0.03 is the chance of such data *if there is no effect*. How likely the effect is depends also on how plausible it was before (lessons 14.13 and 14.15).

**Check.** (a) exactly: (399/400)²⁰⁰ = 0.6062, against 0.6065 ✓.

**Answer:** (a) 0.61. (b) 50; 0.36. (c) No; 2. (d) 0.3. (e) 5. (f) 400. (g) 1/5. (h) No.

</details>

**2.** *The suitcase that does not come.* At an airport 5 of 100 suitcases do not arrive with their plane. Those that have arrived come out on the belt one after the other, evenly spread over 20 minutes. You stand there and wait.

- (a) How likely is it that yours is lost, if it has not come after 10 minutes? After 15? After 19?
- (b) How likely is it that it comes in the next minute, if it has not come so far? Give it for 0, 10, 15 and 19 minutes.
- (c) Both numbers rise. How can the hope for the next minute and the fear grow at the same time?
- (d) Somebody from the airport says after 15 minutes: "Of the suitcases that did arrive with this plane, 97 of 100 are already out." What now?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "If it has not come so far" is news, and "nothing has happened" is news too. Two explanations, *lost* and *still on its way*, and each says how likely the silence is.

(a) A lost suitcase is silent with 1. One that is here is still silent after t minutes with 1 − t/20. After 10 minutes:

$$\frac{0.05\cdot1}{0.05\cdot1+0.95\cdot0.5}=0.095$$

After 15 minutes 0.05/(0.05 + 0.2375) = **0.17**, after 19 minutes 0.05/(0.05 + 0.0475) = **0.51**. *For a quarter of an hour the silence says little. In the last minutes it says everything.*

(b) In each minute 0.95/20 = 0.0475 of all cases come out. Divide by what is still open: 0.0475/1 = **0.05**, 0.0475/0.525 = **0.09**, 0.0475/0.2875 = **0.17**, 0.0475/0.0975 = **0.49**.

{% include figure.html name="mq-suitcase" caption="What can still be true after some minutes of waiting. At first nearly everything is later. At the end only two possibilities are left." %}

(c) What becomes smaller is the third possibility: that it comes, but later. In the beginning this has 0.90. At the end there are only two left, "now" and "never". (A thing without memory would behave differently. If the suitcases came after an exponential waiting time, the hope for the next minute would only fall.)

(d) Then the clock was the wrong clock. Of the suitcases that are here only 3 per cent are still to come: 0.05/(0.05 + 0.95 · 0.03) = **0.64**. Go to the desk before the others do. *Do not count the minutes, count the suitcases.*

**Check.** After 20 minutes the formula gives 0.05/0.05 = 1 ✓.

**Answer:** (a) 0.095, 0.17, 0.51. (b) 0.05, 0.09, 0.17, 0.49. (c) "Later" disappears. (d) 0.64.

</details>

**3.** *Two fire engines.* A small town has two fire engines. On the average there are 1.2 calls a day, spread by chance over day and night. A call keeps one engine away for two hours.

- (a) How likely is it that a second call comes while the first engine is away?
- (b) How often in a year does a call find no engine? Take as the measure: at least two more calls in the two hours after a call.
- (c) What would a third engine bring? What would it bring to be back after one hour?
- (d) In one stormy night the calls come at a rate of two in an hour for six hours. One can show that in a storm without end 8/13 of all calls would find no engine. About how many are these in the six hours? Compare with (b).

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Events at random moments, and a window of a fixed length: Poisson. The only work is to find the mean for the window.

(a) Two hours are 1/12 of a day, so the mean is 1.2/12 = 0.1. At least one call: $$1-e^{-0.1}$$ = **0.095**.

(b) At least two calls: $$1-e^{-0.1}(1+0.1)$$ = 0.00468. There are 438 calls in a year, so about **2 a year**. (It is an estimate: if a call finds no engine, it does not start a new window either. An exact calculation gives 1.98.)

(c) *Three engines:* at least three calls, $$1-e^{-0.1}(1+0.1+0.005)$$ = 0.000155. That is 0.07 a year, once in **15 years**. *One hour:* the mean is 0.05, and at least two calls have 0.00121, so **0.5 a year**. A third engine helps more, but to come back earlier costs perhaps only a better washing place for the hoses.

(d) 12 calls, and 8/13 of them are 7.4. It is a little less, because the night begins with both engines at home. (A simulation gives 6.9.) So **about 7** find no engine. **One such night brings as many failures as more than three ordinary years.** All numbers in (b) and (c) are right, as long as the calls have nothing to do with each other. A storm sends them all at once. *Whoever plans for the mean year has planned for the wrong year.*

**Check.** For small means a, "at least two" is about a²/2: 0.1²/2 = 0.005 ✓.

**Answer:** (a) 0.095. (b) About 2. (c) 0.07 and 0.5 a year. (d) About 7, more than three years of (b).

</details>

**4.** *The parking ticket.* A parking place costs 2.50 euros a day. Whoever has no ticket pays a fine of 40 euros, if there is a control. There is one on 4 days of 100. Somebody parks there on 220 days a year and never buys a ticket.

- (a) What does this cost on the average in a year, and what do tickets cost?
- (b) How much does it scatter from year to year?
- (c) How likely is it that somebody without tickets pays more than somebody with tickets?
- (d) How often would the town have to control so that it does not pay on the average? Or how high would the fine have to be?
- (e) The town reads this and says: "Then we simply control twice as often." Which assumption of (a) to (c) is the weakest?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "On the average" and "how likely is a bad year" are two questions. The first needs only the mean, the second also the spread. The number of fines is a count of n.

(a) 220 · 0.04 · 40 = **352 euros** against 220 · 2.50 = **550 euros**.

(b) The number of fines is binomial with the mean 8.8 and σ = √(220 · 0.04 · 0.96) = 2.91. Times 40: **116 euros**.

(c) More than 550 euros are at least 14 fines, since 550/40 = 13.75. With the half step: z = (13.5 − 8.8)/2.91 = 1.62, so **0.05**. (The exact sum is 0.060. The binomial is a little lopsided.) *Fines come in steps of 40. Without the thought of the 14th fine you would have calculated with 550 euros and got z = 1.70.*

(d) 2.50/40 = **0.0625**, one control in 16 days. Or 2.50/0.04 = **62.50 euros**.

(e) That the controls are independent of the driver. On paper the town is right: with 0.08 the year without tickets costs 704 euros, more than the 550. But the 0.04 was never a law of nature. Somebody who walks past the same car without a ticket for the third time writes down the number, and from then on looks at this car every day. *A chance that depends on what you do is not a fixed number.* And the calculation knows only euros. It does not know that the place belongs to everybody.

**Check.** Per day: 0.04 · 40 = 1.60 euros, less than 2.50 ✓.

**Answer:** (a) 352 and 550 euros. (b) 116 euros. (c) About 0.06. (d) 0.0625, or 62.50 euros. (e) That a control does not remember.

</details>

**5.** *The shelf in the archive.* 400 boxes shall stand on a shelf that is 50 metres long. Each box is between 5 and 20 centimetres wide. The mean is 12 centimetres, σ is 3.

- (a) What does Markov say about the chance that the shelf is too short? What does Chebyshev say?
- (b) What does Hoeffding say? Why is this bound so bad here, although it is said to be the strongest?
- (c) What does the bell say?
- (d) There are n boxes, and the shelf again has half a centimetre to spare for each. From about which n on is Hoeffding better than Chebyshev?
- (e) Which piece of news would make all of (a) to (d) worthless?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Too long, how likely at most?" A bound for a sum. Look at what you know: the mean gives Markov, σ gives Chebyshev, the range and independence give Hoeffding.

The sum has the mean 400 · 12 = 4,800 centimetres and σ = 3 · √400 = 60. There are 200 centimetres to spare.

(a) Markov: 4,800/5,000 = **0.96**. Chebyshev: (60/200)² = **0.09**.

(b) $$\exp\Bigl(-\frac{2\cdot200^2}{400\cdot15^2}\Bigr)=e^{-0.889}=\textbf{0.41}$$. *Worse than Chebyshev.* Hoeffding knows nothing about σ = 3. It only knows the range from 5 to 20, and there the worst case is that half of all boxes are 5 and half are 20 wide, with σ = 7.5. Against this it protects us, although we know better. *The strongest bound is the one that uses what you know.*

(c) z = 200/60 = 3.33, so **0.0004**. A sum of 400 is a good bell, but for so small a chance this is an estimate and no promise.

(d) Chebyshev: 9n/(0.5n)² = 36/n. Hoeffding: $$e^{-2\cdot0.25n/225}=e^{-n/450}$$. For 1,000 boxes 0.036 and 0.108, for 2,000 boxes 0.018 and 0.012. They meet at about **1,750**. *In the long run the exponential always wins against the 1/n. But the long run can be long.*

(e) That the boxes are not independent. If a whole department has bought only the boxes with 14 centimetres, then 400 · 14 = 5,600, and the shelf is too short for certain. Chebyshev, Hoeffding and the bell say "as if each box were drawn by itself". Only Markov does not ask for that. But even Markov needs the mean 12, and here it is 14. So measure forty boxes from different corners of the archive, not the first forty.

**Check.** At n = 1,750: 36/1,750 = 0.0206 and $$e^{-3.89}$$ = 0.0205 ✓.

**Answer:** (a) 0.96 and 0.09. (b) 0.41; it does not know σ. (c) 0.0004. (d) About 1,750. (e) Boxes that hang together.

</details>

**6.** *The baby on the bathroom scale.* A baby does not lie still on a bathroom scale. So somebody steps on it with the baby in their arms, 71.6 kilograms, and then without, 64.9. Each reading has an error of 0.2 kilograms by chance.

- (a) How heavy is the baby, and how large is the error?
- (b) The scale also has two faults of its own. It always shows half a kilogram too much, and besides that 1 per cent too much. What becomes of these in the difference?
- (c) How many pairs of readings are needed, so that the mean is within 0.1 kilograms with 95 per cent?
- (d) If the person stands on the scale and the baby is handed to them and taken away again, the errors of the two readings hang together with ρ = 0.8. How many pairs then?
- (e) A baby should gain about 150 grams in a week. Can this scale show it, with one pair of readings each week?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A small quantity as the difference of two large ones. Errors by chance become larger, errors that are the same in both readings disappear.

(a) 6.7 kilograms. The variances add: √(0.2² + 0.2²) = **0.28 kilograms**, four per cent of the baby.

(b) The half kilogram is in both readings and **disappears**. The one per cent stays one per cent, but only of the *difference*: **0.07 kilograms**. For the adult it would be 0.65. *A difference forgives what is common.*

(c) 1.96 · 0.283/√n ≤ 0.1 gives n ≥ 30.7, so **31 pairs**. Nobody does that.

(d) Var(X − Y) = 0.04 + 0.04 − 2 · 0.8 · 0.04 = 0.016, so σ = 0.126. Now n ≥ 6.1, that is **7 pairs**. *Not a better scale, but the same feet on the same spot.*

(e) The gain is a difference of two such differences. Its error is 0.28 · √2 = 0.40 kilograms with the method of (a) and 0.126 · √2 = 0.18 with that of (d). **No**, 0.15 is smaller than both. After six weeks the gain is 0.9, and then it can be seen.

**Check.** (d) with ρ = 1 would give the variance 0: two errors that are always equal cancel completely ✓.

**Answer:** (a) 6.7 ± 0.28 kg. (b) The first disappears, the second is 0.07 kg. (c) 31. (d) 7. (e) No, the error is 0.18 kg at best.

</details>

**7.** *"This is not random."* A playlist has 300 songs, 20 of each of 15 singers. The player shuffles them and plays 60 on an evening. A guest complains: the same singer twice in a row, and that three times.

- (a) How many times is that to be expected on such an evening?
- (b) How likely is an evening without any such pair, roughly?
- (c) How likely is it, roughly, that somebody comes three times in a row?
- (d) Another player draws each song anew from all 300. How likely is it that no *song* comes twice on this evening?
- (e) What do people really want when they press "shuffle"?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "How many times" on the average: switches, one for each place, and add their chances. They need not be independent for that.

(a) There are 59 places where one song follows another. The next song has the same singer with 19/299 = 0.0635. So 59 · 0.0635 = **3.7 times**. The guest has heard *fewer* than usual.

(b) Many places, each with a small chance, and nearly independent: about Poisson with the mean 3.75. $$e^{-3.75}$$ = **0.02**. *An evening without a pair would be suspicious.*

(c) 58 places, each with 0.0635 · 18/298 = 0.00384, together 0.22. So about $$1-e^{-0.22}$$ = **0.20**, one evening in five.

(d) This is the birthday problem. There are 60 · 59/2 = 1,770 pairs, each equal with 1/300, so 5.9 on the average. $$e^{-5.9}$$ = 0.003, exactly **0.002**. *"Shuffle" and "draw" are two kinds of chance, and one must say which one is meant.*

(e) Not chance, but variety: no singer twice in a row, everything evenly mixed. A program that does this is *less* random than a shuffled deck. So the players of today have rules against repetition, and people say: "Now it is really random."

**Check.** (b) with a product: 0.9365⁵⁹ = 0.021 ✓.

**Answer:** (a) 3.7 times. (b) 0.02. (c) 0.2. (d) 0.002. (e) Variety, not chance.

</details>

**8.** *The turtles come back.* 40,000 young turtles reach the sea at a beach every year. One in a thousand comes back as an adult. In the last eight years 52, 31, 44, 25, 58, 36, 47 and 27 were counted. This year it is 28.

- (a) If each turtle has the same chance and all are independent, how much should the number scatter? How unusual is 28 then?
- (b) Compare with the eight years. What do you notice?
- (c) How unusual is 28 now?
- (d) The next two years bring 24 and 26. What do you say about the three years together? (Do not forget that the mean of the eight years is not known exactly either.)

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Rare events among many: Poisson, and there the variance is equal to the mean. That is a *claim* which one can test if one has several years.

(a) The mean is 40, σ = √40 = 6.3. With the half step z = (28.5 − 40)/6.3 = −1.8, so 28 or fewer come in **3 years of 100**. That looks like an alarm.

(b) The mean of the eight years is 320/8 = 40. The squares of the deviations are 144, 81, 16, 225, 324, 16, 49 and 169, together 1,024. Divided by 7 that is 146, so s = **12.1**. *Twice as much as Poisson allows.* So the chance is not the same in all years: storms, currents, food. The extra variance is 146 − 40 = 106, that is ± 10 turtles which have nothing to do with the luck of single animals.

(c) (28 − 40)/12.1 = −1.0. **Nothing unusual at all.** The wrong σ had made an alarm out of an ordinary year.

(d) The mean of the three years is 26. Its error is 12.1/√3 = 7.0, and that of the old mean 12.1/√8 = 4.3. Together √(7.0² + 4.3²) = 8.2. So z = −14/8.2 = **−1.7**. That is serious, and still no proof. The usual fence is 1.96, and because s comes from only eight years it is even 2.36 (seven degrees of freedom, lesson 14.12). *But who waits for proof with turtles?* What to do is a question of the costs, not of the fence. (Problem 24.)

**Check.** The squares: 12² + 9² + 4² + 15² + 18² + 4² + 7² + 13² = 1,024 ✓.

**Answer:** (a) 6.3; 3 in 100. (b) They scatter by 12.1. (c) Ordinary, z = −1.0. (d) z = −1.7, a serious hint.

</details>

**9.** *One clock or three.* On old ships the clock was needed to find the place at sea. Suppose that a clock goes wrong during a voyage with a chance of 0.1, each by itself, and then shows any time.

- (a) A ship takes two clocks. How likely is it to use the right time at the end? What have you gained against one clock?
- (b) With three clocks one believes the majority. And with five?
- (c) Three clocks show 12:00, 12:01 and 13:00. Do you take the mean or the one in the middle?
- (d) All clocks hang in the same cabin. In 5 voyages of 100 a wave of heat makes all of them wrong in the same way. Besides that each one goes wrong by itself, so that a single clock is right with 0.9, as before. What are three clocks worth now?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Several copies of the same thing" wants a count of those that work, so a binomial. But first ask whether they fail independently.

(a) Both right: 0.81. One right, one wrong: 0.18. Then they disagree, and you do not know which one to believe. If you choose by chance, you are right with 0.81 + 0.09 = **0.90**. *The second clock has gained nothing for the time.* It has gained something else: you know when to doubt. Hence the old advice to go to sea with one clock or with three, but never with two.

(b) At least two of three: 0.9³ + 3 · 0.9² · 0.1 = **0.972**. At least three of five: **0.991**.

(c) The mean is 12:20, and no clock says that. The one in the middle is **12:01**. One single wrong clock can pull a mean as far as it likes. It cannot move the middle.

(d) Without the heat a clock must be right with 0.9/0.95 = 0.947. Three clocks: 0.95 · (0.947³ + 3 · 0.947² · 0.053) = 0.95 · 0.992 = **0.942**. In place of 28 failures in 1,000 voyages there are 58, and 50 of them come from the heat. *No number of clocks in this cabin gets above 0.95.* And in this case they all agree. A second place on the ship is worth more than ten more clocks.

**Check.** (b) wrong means two or three wrong: 3 · 0.01 · 0.9 + 0.001 = 0.028 ✓.

**Answer:** (a) 0.90, no better, but one notices it. (b) 0.972 and 0.991. (c) The middle one, 12:01. (d) 0.942, and never above 0.95.

</details>

**10.** *The winner loses.* A locked storage room is sold by auction, unseen. Its contents are worth the same to everybody, but nobody knows how much. Each bidder makes an estimate that is right on the average, with an error of σ = 200 euros. The estimates are independent. Everybody bids what they estimate, and the highest bid wins and is paid.

- (a) There are two bidders. By how much does the winner pay too much, on the average? (Hint: the larger of two numbers is the mean plus half of the distance. The distance of two bells with σ has the mean 2σ/√π.)
- (b) With eight bidders the largest of the estimates lies 1.42σ above the true value on the average. What does the winner lose? How often is the highest estimate too high?
- (c) Nobody has made a mistake, and all estimates were honest. Where does the loss come from?
- (d) What should you bid, if you estimate 1,000 euros and there are eight bidders? What if there are twenty (1.87σ)?
- (e) Name two other places where the same thing happens.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "The highest of n" is not a typical one of n. The choice comes after the measurement and looks at the error.

(a) Half of the distance is σ/√π = 0.564 · 200 = **113 euros**.

(b) 1.42 · 200 = **284 euros**. The highest is too high unless all eight are too low: 1 − 0.5⁸ = **0.996**.

{% include figure.html name="mq-auction" caption="One estimate, and the highest of eight. Each single estimate is right on the average. The one that wins is not." %}

(c) From being chosen. Your estimate is right on the average *over all auctions*. It is not right on the average *over those that you win*, for you win when your error is large and positive. **Winning is news**, and it says: you have estimated too high.

(d) Calculate as if you had won. 1,000 − 284 = **716 euros**, and with twenty bidders 1,000 − 374 = **626**. *The more bidders, the less you should offer.* That goes against every feeling in an auction room. (If all of them do it, the winner neither loses nor gains on the average. So these numbers are the limit. Whoever wants to earn something must offer less.)

(e) The best of fifty settings of a program, tried on the same test data. The person who shone in the interview. The published study among many that were tried. The fund of the year. In all of them the number that stands on the poster is too good, and next time it is smaller.

**Check.** (a) with the area: the mean of $$\lvert X-Y\rvert$$ for σ√2 is σ√2 · √(2/π) = 2σ/√π ✓.

**Answer:** (a) 113 euros. (b) 284 euros; 99.6 per cent. (c) Winning selects the errors. (d) 716 and 626 euros. (e) The best setting, the published study.

</details>

**11.** *The lost theatre ticket.* A theatre with 100 seats is sold out, and the guests come in one after the other. The first one has lost the ticket and sits down anywhere, by chance. Everybody after that takes their own seat if it is free, and any free seat if it is not.

- (a) Try it with two guests, then with three. How likely is it that the last guest gets their own seat?
- (b) And with 100? Find the reason, not only the number.
- (c) The guest who comes in as number k finds their own seat taken with the chance 1/(102 − k), for k from 2 on. Test this with the last one and with the second. How many guests sit in a wrong seat on the average?
- (d) A theatre with 10,000 seats: how many now?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The tree has far too many branches. When a calculation explodes, look for something that stays equal the whole time. And "how many on the average" wants switches.

(a) *Two:* the first takes the right seat or the other one, so **1/2**. *Three:* with 1/3 the first sits right, and the last does too. With 1/3 the first sits in the last one's seat. With 1/3 in the second one's seat, and then the second has two free seats, the first one's and the last one's: 1/2. Together 1/3 + 1/6 = **1/2**.

(b) Follow the "homeless" guest, the one who has to choose at the moment. Among the free seats there are always the *first* guest's seat and the *last* guest's seat, until one of the two is taken. If it is the first one's, all is in order from then on. If it is the last one's, the last one has lost. *For everybody who chooses, these two seats are equally attractive.* So **1/2**, however many seats there are.

(c) The last one: k = 100 gives 1/2 ✓. The second: k = 2 gives 1/100, for only the first can have taken it ✓. The first one is wrong with 99/100. So

$$\begin{aligned} &\frac{99}{100}+\frac1{100}+\frac1{99}+\dots+\frac12 \\[4pt] &\quad = 1+\frac12+\dots+\frac1{99} \end{aligned}$$

That is about ln 99 + 0.58 = **5.2 guests** out of 100.

(d) ln 9,999 + 0.58 = **9.8**. *A hundred times as many guests, and only twice as many in the wrong place.* The chain breaks by itself as soon as somebody takes the empty first seat.

**Check.** For three guests by (c): 2/3 + 1/3 + 1/2 = 1.5, and 1 + 1/2 = 1.5 ✓.

**Answer:** (a) 1/2, 1/2. (b) 1/2; first and last seat are equally attractive. (c) 5.2. (d) 9.8.

</details>

**12.** *Two vets agree.* Two vets look at the same 200 X-ray pictures of dogs' hips and say "healthy" or "ill", each alone.

| | B: healthy | B: ill |
| --- | --- | --- |
| A: healthy | 168 | 12 |
| A: ill | 12 | 8 |

- (a) How often do they agree? How often would they agree if both only guessed, but each with their usual share of "ill"?
- (b) How much of the way from chance to complete agreement have they gone?
- (c) A says "ill". How likely is B to say so too?
- (d) How many bits does A's judgement tell about B's, out of how many that are open?
- (e) A third vet always says "healthy". How often does this vet agree with A? What does that teach about the number in (a)?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "They agree in so and so many per cent" sounds like a result. It is half of one, as long as one does not know how often they would agree by chance.

(a) 176 of 200: **88 per cent**. Each of them says "healthy" in 180 of 200 cases. By chance: 0.9 · 0.9 + 0.1 · 0.1 = **82 per cent**.

(b) (0.88 − 0.82)/(1 − 0.82) = **1/3**. This number is known as Cohen's *kappa*. Papers in medicine and about marking texts by hand report it for exactly this reason.

(c) 8 of 20, **40 per cent**. Even for a dog that A calls ill, B says "healthy" more often than "ill". But 40 per cent is four times as much as B's usual 10, so the two do not judge blindly.

(d) Open are H(0.1) = 0.469 bits. If A says "healthy", H(12/180) = 0.353 stay open. If A says "ill", H(0.4) = 0.971. On the average 0.9 · 0.353 + 0.1 · 0.971 = 0.415. So **0.054 bits of 0.469**, about a ninth.

(e) In 180 of 200, **90 per cent**. *More than B, who at least looks at the pictures.* If one answer is frequent, agreement is cheap. The third vet brings 0 bits.

**Check.** (d) as a divergence: 0.84 · log₂(0.84/0.81) + 0.12 · log₂(0.06/0.09) + 0.04 · log₂(0.04/0.01) = 0.044 − 0.070 + 0.080 = 0.054 ✓.

**Answer:** (a) 88 and 82 per cent. (b) 1/3. (c) 40 per cent. (d) 0.054 of 0.469 bits. (e) 90 per cent, with no knowledge at all.

</details>

## Problems 13 to 24

**13.** *Almost sure about the mushroom.* You have found a mushroom and are 99.5 per cent sure that it is a good one. If it is, the supper gives you one point of pleasure. If it is the poisonous twin, you end in hospital, and that is worth minus 2,000 points to you.

- (a) Do you eat it? How sure would you have to be?
- (b) An app says "good". It does so for 98 of 100 good ones and for 2 of 100 poisonous ones. How sure are you now? And do you eat it?
- (c) You learn that the app was trained with photos that look like those in your book. Where the twin has deceived you, it deceives the app in 50 cases of 100. What now?
- (d) How strong would a second piece of evidence have to be, at least? What should it look like?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A decision needs two things: a chance and what is at stake. "Almost sure" is only the first.

(a) 0.995 · 1 − 0.005 · 2,000 = **−9 points**. No. It pays only if p > 2,000(1 − p), that is p > 2,000/2,001 = **0.9995**.

(b) The odds are 199 : 1. The app multiplies them by 0.98/0.02 = 49. That makes 9,751 : 1, or 0.9999. The supper is worth 0.9999 − 2,000/9,752 = **+0.79**. By this calculation one eats.

(c) The app is no second opinion, it is nearly your own once more. Given that you have been deceived, it says "good" with 0.5. The ratio is only 0.98/0.5 = 1.96, the odds 390 : 1, and the supper is worth 0.997 − 2,000/391 = **−4.1**. *Do not eat.* The step from (b) to (c) did not change one word of what the app said. It changed only what it means.

(d) From 199 : 1 to 2,000 : 1 a ratio of **10** is needed, and it must be a ratio *for the cases that have deceived you*. So it has to look at something else: the colour of the spores, the smell, the place where the ring sits, or a person who takes the thing into the hand. *Ten more photos are worth nothing. One different feature is worth much.*

**Check.** At odds of exactly 2,000 : 1 the supper is worth (2,000 − 2,000)/2,001 = 0 ✓.

**Answer:** (a) No, −9; at least 0.9995. (b) 0.9999, +0.79. (c) 390 : 1, −4.1, no. (d) A ratio of 10, from a different kind of feature.

</details>

**14.** *The glacier and the platform.* Each autumn somebody measures how far the edge of a glacier has moved back behind a mark: 3, 12, 27, 34, 49 and 55 metres, in the years 0 to 5.

- (a) Fit a line. How fast does the edge move back, and how exactly is this known?
- (b) From a platform tourists see the ice as long as the edge is less than 120 metres behind the mark. When is it over?
- (c) R² is 0.989. "So the forecast is nearly certain." What do you say?
- (d) Somebody calculates differently: "Every year the edge makes a step of its own, 9, 15, 7, 15 and 6 metres. The mean is 10.4, with s = 4.3." How exactly does this person know the speed? Why is the error more than three times as large as in (a), with the same data?
- (e) Which of the two pictures fits a glacier?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A line through points, and then a question outside the points. The first is regression, the second needs a belief about how the errors come about.

(a) The mean of the years is 2.5, that of the distances 30. $$S_{xx}=17.5$$ and $$S_{xy}=67.5+27+1.5+2+28.5+62.5=189$$. The slope is 189/17.5 = **10.8 metres a year**, and the line is 3 + 10.8t.

The rests are 0, −1.8, 2.4, −1.4, 2.8 and −2.0. Their squares add up to 22.8, so s = √(22.8/4) = 2.39. The error of the slope is 2.39/√17.5 = **0.57**. With t = 2.78 for four degrees of freedom: 10.8 ± 1.6.

(b) (120 − 3)/10.8 = 10.8, so in **year 11**, in about six years. How sure is that? The line always goes through the point of the means, year 2.5 and 30 metres, so with another slope it turns around this point. From there 90 metres are left. With the slope 9.2 that takes 9.8 years, with 12.4 it takes 7.3. So the end comes between **year 9.8 and year 12.3**.

{% include figure.html name="mq-glacier" caption="Six measurements, the line, and the band for a single year. Outside the measured years it becomes wide quickly." %}

(c) R² speaks about the years 0 to 5. In year 11 a single measurement has the error 2.39 · √(1 + 1/6 + 8.5²/17.5) = 5.5 metres, and with the factor 2.78 it is ± 15. *And that holds only if the line goes on.* No number from six years can promise this.

(d) The error of the mean step is 4.3/√5 = **1.9 metres a year**. In (a) one believes: the edge really moves evenly, and only the *readings* are a little wrong. Then the first and the last year hold the line fast. In (d) one believes: each year is as it is, and what has gone does not come back. Then five steps are five random numbers and no more.

(e) Mostly the second. A hot summer takes away ice that does not come back, and a reading error of two metres is too much for a tape measure. The rests in (a) alternate in their signs, though, and that would speak for the first. *With six points the data cannot decide it.* So say it honestly: about 10 metres a year, give or take 2 to 5. (With t = 2.78 the range of (d) is ± 5.4.)

**Check.** The rests have the sum 0 ✓. The steps add up to 55 − 3 = 52, and 52/5 = 10.4 ✓.

**Answer:** (a) 10.8 ± 0.57. (b) Year 11. (c) It does not speak about the future. (d) ± 1.9; the errors add up from year to year. (e) Rather the second.

</details>

**15.** *How large is the average class?* A school has ten classes, six with 15 pupils and four with 35. The head writes: "On the average our classes have 23 pupils." The parents ask their children and get 27.

- (a) Show that both are right.
- (b) Prove: whoever asks the pupils gets the mean μ + σ²/μ.
- (c) What share of the pupils sits in a large class?
- (d) You may ask only pupils by chance, each about the size of their class. How do you find the head's 23 from their answers?
- (e) A railway says that its trains are 40 per cent full on the average. The passengers say that they are always packed. Explain. Name a third case.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two people average over different things. Ask in every mean: *a mean over what?* And here the large ones are drawn more often, exactly because they are large.

(a) Over the classes: (6 · 15 + 4 · 35)/10 = 230/10 = **23**. Over the pupils: 90 of them answer 15 and 140 answer 35: (90 · 15 + 140 · 35)/230 = 6,250/230 = **27.2**.

(b) A class of size x is named by x pupils. So the mean of the answers is the sum of all x² divided by the sum of all x:

$$\frac{E(X^2)}{E(X)}=\frac{\mu^2+\sigma^2}{\mu}=\mu+\frac{\sigma^2}\mu$$

Here σ² = 625 − 529 = 96, and 23 + 96/23 = 27.2 ✓. *The two means agree only if all classes have the same size.*

(c) 140/230 = **61 per cent**, although only four of ten classes are large.

(d) Give each answer x the weight 1/x, because it came x times too often. The mean of 1/x over the pupils is 10/230, the number of classes divided by the number of pupils. Turn it over: **23**. In practice: average the numbers 1/x and take the reciprocal.

(e) Few people sit in the empty trains, so few can tell about them. Both numbers are right. The same thing: your friends have more friends than you have, on the average, for people with many friends are named by many. Or: whoever waits for a bus meets the long gaps more often (lesson 14.5).

**Check.** (d) by hand: (90/15 + 140/35)/230 = (6 + 4)/230 ✓.

**Answer:** (a) 23 and 27.2, over classes and over pupils. (b) E(X²)/E(X). (c) 61 per cent. (d) One divided by the mean of 1/x. (e) Full trains have more witnesses.

</details>

**16.** *Three windows before closing time.* In an office you have to go to three windows, one after the other. At each it takes five minutes on the average, and the times are exponential. The office closes in 20 minutes.

- (a) What is the mean of the whole, and what is σ?
- (b) How likely are you to be finished in time? (Hint: think of a ticking of random events, one every five minutes. When is the third one before minute 20?)
- (c) What would the bell say? Why is it not good here?
- (d) At what time before closing should you come, to be finished with 95 per cent?
- (e) At another office each window takes five minutes with σ = 1 minute, close to a bell. How likely is it there to be finished in 20 minutes?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The sum of three waiting times. One can fold densities (lesson 14.7). Or one turns the question around, from "how long until the third" to "how many by then", and that is Poisson.

(a) 15 minutes. The variances add: 3 · 25 = 75, so σ = **8.7 minutes**.

(b) In 20 minutes there are 4 events on the average. You are finished if there have been at least three: $$1-e^{-4}(1+4+8)$$ = **0.76**.

(c) z = (20 − 15)/8.66 = 0.58, so 0.72. Three times are few, and each of them is very lopsided. *The bell gives a part of its area to negative times.*

(d) We need $$e^{-m}(1+m+m^2/2)$$ = 0.05. By trying: m = 6 gives 0.062, m = 6.3 gives 0.050. So 6.3 events, and that is 6.3 · 5 = **31 to 32 minutes**. *For a mean of 15 one needs twice the time to be fairly safe.*

(e) σ = √3 = 1.73, z = 5/1.73 = 2.89, so **0.998**. *The same mean, and quite another evening.* If you may ask only one question before you go to an office, do not ask how long it takes on the average. Ask how much it varies.

**Check.** (b) for one window: $$1-e^{-4}$$ = 0.98 is the exponential itself ✓.

**Answer:** (a) 15 and 8.7 minutes. (b) 0.76. (c) 0.72; too few and too lopsided. (d) About 32 minutes. (e) 0.998.

</details>

**17.** *Three copies of the photos.* Somebody keeps all family photos on three disks, which stand side by side on a shelf. A disk breaks in a year with 0.03.

- (a) How likely is it that all three break in the same year, if they are independent?
- (b) A fire, a burst pipe or a burglar comes with 0.002 a year and takes all three. How likely is the loss now?
- (c) One disk moves to a friend's house. And now?
- (d) Nobody ever looks at the disks. After ten years the photos are wanted. How likely is it that all three disks (at home, no fire) are dead by then, without anybody knowing? Compare with (a).
- (e) All three are kept equal by a program, day by day. Which danger has nobody mentioned so far?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "All of them fail" is a product, *if* they are independent. So look for what they have in common before you multiply.

(a) 0.03³ = **0.000027**, once in 37,000 years.

(b) 0.002 + 0.998 · 0.000027 = **0.0020**, once in 500 years. *75 times as much.* A fourth and a fifth disk on the same shelf would change nothing.

(c) Now the loss needs the fire *and* a broken disk at the friend's, or three broken disks: 0.002 · 0.03 + 0.000027 = **0.000087**. That is 23 times better than (b), and it has cost nothing. (The friend must live far enough away. A flood takes both houses.)

(d) A disk is dead after ten years with 1 − 0.97¹⁰ = 0.26, and all three with 0.26³ = **0.018**. That is not 10 times (a), which would be 0.0003, but about 670 times. *In (a) every year begins with three good disks, so somebody has looked and replaced the broken ones.* The three copies help only if somebody notices the first loss. So the most important part of a backup is to look at it.

(e) The mistake. Whoever deletes a folder deletes it three times, within a day. Blackmail programs do the same. *Three copies of one state are one copy.* Keep one that changes only once a month.

**Check.** (d): 0.2626³ = 0.0181 ✓.

**Answer:** (a) 0.000027. (b) 0.0020. (c) 0.000087. (d) 0.018. (e) A mistake that is copied faithfully.

</details>

**18.** *The weakest link.* A single link of a certain chain breaks at 12 kilonewtons on the average, with σ = 0.8, close to a bell. A chain has 150 links. It is to carry 9.5 kilonewtons.

- (a) How likely is one link to be too weak? How likely is the chain to break?
- (b) How strong is a chain that is just as likely to be weaker as to be stronger?
- (c) The same for a chain that is ten times as long: how likely is it to break at 9.5?
- (d) The factory has torn 30 links and calculated the 12 and the 0.8 from them. How much do you trust (a)?
- (e) Before delivery every chain is pulled once with 10.5 kilonewtons. What does this change?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "A chain breaks if one link breaks": the smallest of n. Calculate the chance that all hold, and that is a product.

(a) z = (9.5 − 12)/0.8 = −3.125, so 0.00089. All 150 hold with 0.99911¹⁵⁰ = 0.875. The chain breaks with **0.125**, one in eight. *Every link looks safe, and the chain is not.*

(b) All must hold with 0.5: one link fails with $$1-0.5^{1/150}$$ = 0.0046. That is z = −2.60, so 12 − 2.6 · 0.8 = **9.9 kilonewtons**. A chain is not as strong as a mean link, but as its weakest one.

{% include figure.html name="mq-chain" caption="The strength of one link, and that of the weakest of 150. The second hill is narrower and lies two and a half σ further to the left." %}

(c) 0.99911¹⁵⁰⁰ = 0.26, so it breaks with **0.74**. *Length is a risk of its own.* The same holds for long cables, for programs with many parts and for plans with many steps.

(d) Little. With 30 links nobody has ever seen the region three σ below the mean, where one in a thousand lies. That the bell still fits out there is a belief. Real metal has cracks, and the tail on the left is mostly thicker.

(e) A chain that has carried 10.5 has no link below 10.5. *(The test may do some harm itself, so one does not pull arbitrarily hard.)* 9.5 is then safe, without any bell. The price: a chain fails the test with $$1-(1-0.0304)^{150}$$ = 0.99, because z = −1.875 has 0.0304. *Nearly every chain would be thrown away.* So the links have to become better, or one tests each link before the chain is made.

**Check.** For small chances: 150 · 0.00089 = 0.133, a little more than 0.125, as the union bound demands ✓.

**Answer:** (a) 0.00089; 0.125. (b) 9.9 kN. (c) 0.74. (d) The tail has never been seen. (e) 9.5 is safe, but 99 of 100 chains fail the test.

</details>

**19.** *The question with three answers.* A straight straw falls on a round table with the radius R and lies across it. How likely is the part on the table to be longer than R√3? (That is the side of the largest triangle with equal sides that fits on the table. It has the distance R/2 from the centre.)

- (a) First person: "The two ends on the edge are random points." Find the chance.
- (b) Second person: "The distance from the centre is random, from 0 to R." Find it.
- (c) Third person: "The middle of the straw is a random point on the table." Find it.
- (d) Who is right?
- (e) You throw a long straw many times from far away on a floor with a circle on it, and count only the throws that hit the circle. What will come out?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "By chance" without saying how. As long as nobody says how the thing comes about, the question has no answer.

(a) Hold one end fixed and draw the triangle from it. The other end lies on one of three equal arcs, and only in the middle one is the straw long enough: **1/3**.

(b) It is long enough if the distance is less than R/2: **1/2**.

(c) The middle must lie in the circle with R/2, and that is a quarter of the area: **1/4**.

{% include figure.html name="mq-chord" caption="Three ways to draw a line by chance. Each has a right answer of its own." %}

(d) All three. *They have calculated correctly, each a different experiment.* "At random" is no description of an experiment. Say what is spread evenly: points on the edge, distances, or points on the area.

(e) The straw does not know where the circle is. If you imagine the direction fixed, all distances from the centre are equally likely. That is the second person, **1/2**. (Try it with a spaghetti and a circle of chalk. Somebody has.)

**Check.** In (c) the distance r has the density 2r/R², since rings further out are larger. In (b) it has the density 1/R. So these are really two different lists of weights ✓.

**Answer:** (a) 1/3. (b) 1/2. (c) 1/4. (d) All, for three experiments. (e) 1/2.

</details>

**20.** *Does the message die out?* A funny message is passed on. Each person who gets it sends it to nobody with 0.2, to one new person with 0.5, and to two with 0.3, independently.

- (a) How many people get it from one person on the average? How many are there in the tenth round, on the average, if one person starts?
- (b) Let q be the chance that the message dies out some time. Explain the equation q = 0.2 + 0.5q + 0.3q² and solve it. Which solution is the right one?
- (c) How likely is it to have died out after round one, two and three at the latest?
- (d) Five people start independently. How likely is it to die out now?
- (e) How little would one have to change so that every message dies out? What does this have to do with a disease?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Each new person is in the same position as the first one. So condition on the first step, and the unknown number stands on both sides.

(a) 0.5 + 0.6 = **1.1**. In the tenth round 1.1¹⁰ = **2.6** people.

(b) If the first person sends it to nobody, it is dead. If to one, that one's line must die out: q. If to two, both lines must: q². So 0.3q² − 0.5q + 0.2 = 0, with the solutions 1 and **2/3**. *Start from 0 and go on step by step*, as in (c): the numbers climb and stop at the first solution they meet. That is 2/3. **Two of three messages die out, although each person passes them on to more than one.**

{% include figure.html name="mq-rumour" caption="The right side of the equation, and the line on which both sides are equal. The staircase climbs from 0 and cannot get past the first meeting point." %}

(c) 0.2. Then 0.2 + 0.5 · 0.2 + 0.3 · 0.04 = **0.312**. Then 0.2 + 0.156 + 0.029 = **0.385**. *Most of those that die, die early.*

(d) (2/3)⁵ = **0.13**.

(e) If the mean falls to 1 or below, there is no solution between 0 and 1 any more, and q = 1. (At exactly 1 the two solutions meet at 1: with 0.25, 0.5 and 0.25 the equation is 0.25(q − 1)² = 0.) From 1.1 to 1: one forward in eleven left out is enough. For a disease it is the same number, there called R. It must not become 0. *It only has to stay below 1.* (And the mean of 2.6 in (a) misleads twice: after ten rounds 58 of 100 messages are dead, and the others have reached six people each in that round.)

**Check.** Put in 2/3: 0.2 + 1/3 + 0.3 · 4/9 = 0.2 + 0.333 + 0.133 = 0.667 ✓.

**Answer:** (a) 1.1; 2.6. (b) 2/3. (c) 0.2, 0.312, 0.385. (d) 0.13. (e) At most 1 on the average, one forward in eleven less.

</details>

**21.** *One store or two.* Two pharmacies need a medicine that keeps only for a week. Each sells 40 doses a week on the average, with σ = 8, close to a bell. In 97.5 per cent of all weeks there shall be enough.

- (a) How much must each keep, if each looks after itself? How much together?
- (b) How much is enough if they have one store in common?
- (c) Some weeks have a wave of flu, and then both sell more than usual. Over the year each still has the mean 40 and σ = 8, but the two needs have the correlation ρ = 0.6. Calculate (b) again. What happens with ρ = 1?
- (d) With separate stores: how often does one of the two have too little while the other one has enough?
- (e) A chain with 100 pharmacies hears this and builds one central store. What do you ask first?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A reserve against scatter. The reserve belongs to σ and not to the mean, and σ grows more slowly than the amount, if the needs are independent.

(a) 40 + 1.96 · 8 = 55.7, so **56 each and 112 together**.

(b) σ = √2 · 8 = 11.31. So 80 + 1.96 · 11.31 = 102.2, that is **103 doses**. *Nine fewer, with the same safety.* The needs do not have their peaks in the same week.

(c) Var = 64 + 64 + 2 · 0.6 · 64 = 204.8, σ = 14.3, so 80 + 28.05 = 108.05, that is **109**. With ρ = 1 it is σ = 16 and 111.4, the same as in (a). *If all need it at the same time, sharing saves nothing.* And that is exactly when one needs it most.

(d) 2 · 0.025 · 0.975 = **0.049**, one week in twenty. In these weeks somebody is sent away although the medicine lies in the next street. A telephone call would do nearly as much as a common store.

(e) How independent are they, in the *bad* weeks and not in the usual ones? How long does the way take? And what happens if the one store burns down? *What balances the small shortages can make the large one common.*

**Check.** For n pharmacies with independent needs the reserve for each is 15.7/√n: for 100 of them 1.6 in place of 15.7 ✓.

**Answer:** (a) 56, together 112. (b) 103. (c) 109; nothing is saved. (d) 0.049. (e) Dependence in bad weeks, the way, and the fire.

</details>

**22.** *Do cows know where north is?* Somebody has read that cows like to stand in the north-south direction. On a photo there are 36 cows. 26 of them stand nearer to north-south than to east-west.

- (a) How likely is it that 26 or more do so by chance?
- (b) The 36 cows are four herds of nine. In a herd all like to look the same way. Suppose that two cows of one herd agree with ρ = 0.5. How large is σ now? And the chance?
- (c) What would ρ = 1 mean? How many cows would you have then?
- (d) How would you plan the study?
- (e) It is a photo from noon, with wind from the west. Which other explanations are there?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Is that chance?" The boring world is a coin for every cow. But a coin *for every cow* is an assumption: do they stand there independently?

(a) Mean 18, σ = √36/2 = 3. With the half step z = 7.5/3 = 2.5, so **0.006**. "Highly significant."

(b) The variance of a sum in one herd is 9 · ¼ · (1 + 8 · 0.5) = 9 · ¼ · 5. So everything has five times the variance, and σ = 3 · √5 = **6.7**. Now z = 7.5/6.7 = 1.1, and the chance is **0.13**. *One case in eight. The same photo, and nothing is left.* The 36 cows are worth 36/5 = 7 independent ones.

(c) Each herd would turn as a whole. Then there are **four** cows on the photo, and even if all four stood to the north, that would have 1/16.

(d) Many photos of many places, and from each herd *one* number. So count herds and not cows. Say before you look what counts as north-south. And let somebody judge the pictures who does not know where north is on them.

(e) Cows turn their back or their side to the wind and the sun, and they stand along a slope. All of these know the points of the compass, without any sense in the cow. *First show that there is something. Then ask what it is.*

**Check.** For ρ = 0 the factor 1 + 8ρ is 1, and (a) comes back ✓.

**Answer:** (a) 0.006. (b) 6.7; 0.13. (c) Four herds, four cows. (d) One number for each herd, many herds. (e) Sun, wind, slope.

</details>

**23.** *The number in bold.* A paper has a table: old method 81.4 ± 0.6, **new method 82.5 ± 0.5**, in per cent of correctly recognised pictures. Below it stands: "Five training runs each."

- (a) Suppose that ± is the scatter s of the five runs. Is the difference more than the luck of training? (The fence for eight degrees of freedom is 2.31.)
- (b) Suppose that ± is already the error of the mean. And now?
- (c) All runs were tested on the same 1,000 pictures. How large is the error that comes from the choice of these pictures, for one method?
- (d) Both methods saw the same pictures. On 40 of them only the new one was right, on 29 only the old one. What does this say about *other* pictures?
- (e) In the appendix you read that twelve settings were tried for the new method and the best one was reported, on the same 1,000 pictures. What do you do with the 1.1 points?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A table with ±. Three questions before any calculation: scatter or error of the mean? Which kind of chance does it cover? Who chose the number that stands there?

(a) The error of the difference is √(0.6²/5 + 0.5²/5) = 0.349. t = 1.1/0.349 = **3.1**, more than 2.31. *More than the luck of training.*

(b) √(0.6² + 0.5²) = 0.78, and t = **1.4**. Nothing. *The whole result hangs on one word in the caption*, and that word is often missing.

(c) √(0.82 · 0.18/1,000) = 0.012, so **1.2 points**. This is as large as the difference, and it does not appear in the ± at all. For all ten runs used the same pictures.

(d) Only the 69 pictures count on which they differ. By chance half of them would go to each: 34.5 ± √69/2 = 4.2. With 40 it is z = 5.5/4.15 = **1.3**. About other pictures nothing is shown yet. *So there are two sentences: "the new one is better on these pictures" is supported, "the new one is better" is not.*

(e) The best of twelve lies 1.63 scatters above the mean on the average, even if all twelve are equally good (problem 10). How large is such a scatter? By (d) two equally good methods differ by √69 = 8.3 pictures through luck alone. That is 0.83 points for the difference and 0.83/√2 = 0.6 for each of the two. So take 0.5 for the settings, which are more alike. Then choosing brings 1.63 · 0.5 = 0.8 of the 1.1 points. The old method did not get twelve attempts. *Ask for the result of the chosen setting on pictures that were not used for the choice.*

**Check.** (d) in points: (40 − 29)/1,000 = 1.1 points, exactly the difference in the table ✓.

**Answer:** (a) t = 3.1, yes. (b) t = 1.4, no. (c) 1.2 points. (d) z = 1.3, not shown. (e) About 0.8 of it may come from choosing.

</details>

**24.** *The road below the slope.* A road in the mountains can be closed when an avalanche threatens. A day of closure costs 30,000 euros. An avalanche on the open road costs 2 million, all things considered. A service gives a chance for each day. In a winter of 100 days there are 10 days with 0.06, 30 days with 0.01 and 60 days with 0.001.

- (a) From which chance on should one close?
- (b) What does the winter cost if the road is always open, if it is always closed, and with the rule of (a)?
- (c) After the winter somebody counts: "Of ten closures nine or ten were for nothing. The service is useless." Answer.
- (d) In ten closed days no avalanche came. How likely was that, if the service is right? Does it show that the 0.06 is too high?
- (e) One can also blast the snow loose in the morning. That costs 8,000 euros and makes the chance ten times smaller. On which days does it pay?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A decision under chance, repeated on many days. Compare two means, and the chance at which they are equal is the fence. It has nothing to do with 0.05 or 0.5.

(a) Closing costs 30,000, staying open costs p · 2,000,000 on the average. They are equal at p = **0.015**.

(b) *Always open:* 10 · 0.06 + 30 · 0.01 + 60 · 0.001 = 0.96 avalanches, so **1.92 million**. *Always closed:* **3 million**. *With the rule:* ten closures and 0.36 avalanches on the remaining days, 0.30 + 0.72 = **1.02 million**. The service is worth 900,000 euros a winter, compared with the better of the two ways without it.

{% include figure.html name="mq-road" caption="What one day costs on the average, open or closed. Where the lines cross, the decision changes." %}

(c) Yes, 94 of 100 closures are for nothing, and *that is how it should be*. A missed avalanche costs 67 times as much as a closure for nothing. Whoever wants fewer false alarms gets more avalanches on the road. False alarms are no mistakes, they are the price. **A decision is not judged by how one day went, but by the rule behind it.**

(d) 0.94¹⁰ = **0.54**. More likely than not. So the ten quiet days show next to nothing. (If the true chance were 0.03, they would have 0.74. The ratio is only 1.4.) To test 0.06, one would need many winters. And one more thing: from a closed road one still sees the slope, so count the avalanches there and not the accidents.

(e) It saves 0.9 · p · 2 million on a day when the road stays open. For p = 0.01 that is 18,000, more than 8,000: **yes**. For p = 0.001 it is 1,800: **no**. For p = 0.06 it leaves 0.006 · 2 million = 12,000, together with the blasting 20,000, less than the 30,000 of a closure: **yes**, and then the road may even be opened. *A third way changes the fences of the first two.*

**Check.** (b) at the fence: 0.015 · 2,000,000 = 30,000 ✓.

**Answer:** (a) 0.015. (b) 1.92, 3 and 1.02 million. (c) That is the price of the rule. (d) 0.54; no. (e) On the days with 0.01 and 0.06, not with 0.001.

</details>

## After the twenty-four

Look at what went wrong for you, and sort it.

- **You chose the wrong distribution.** Say how the number comes about before you name it: counted out of n, counted in a time, waited for, summed up, or the largest of many. (Problems 1, 3, 7, 16 and 18.)
- **You multiplied chances that hang together.** Look for the common cause first: the storm, the shelf, the cabin, the herd, the flu. (Problems 3, 5, 9, 13, 17, 21 and 22.)
- **You believed a number that had been chosen.** The highest bid, the best setting, the class that most pupils sit in. Ask who chose it, and by what. (Problems 10, 15 and 23.)
- **You took the mean for the whole answer.** The same mean can mean a quiet evening or a closed window. (Problems 4, 8, 16, 20 and 24.)
- **You took a chance for a decision.** 99.5 per cent can be too little, and 6 per cent can be enough. Only the costs say where the fence is. (Problems 13 and 24.)
- **You calculated correctly and for the wrong experiment.** (Problems 2, 19 and 23.)

One thing runs through all of it. *In this field the calculation is seldom the hard part. The hard part is the sentence before it: what is random here, and how does it come about?* In the lab you meet three papers that ask this sentence in a new way: one that measures messages without reading them, one that draws a fair sample from a stream that has no end, and one by a man in a brewery who had only ten measurements and wanted to know how far he could trust them.
