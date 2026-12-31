---
title: "Paper Lab 1: How Much Faster? Amdahl and Gustafson"
description: "Two short papers disagree about how much faster a computer gets with more processors. You rebuild the numbers of both by hand, with fractions and one equation, and find out why both are right. Afterwards you have a first routine for reading a paper with a pen."
kind: practice
level: Beginner
time: 3 h
math: true
prereqs:
  - /math/algebra-refresher/mixed-practice/
next:
  - /math/reading-and-reasoning/
---

Every stage of this track ends with a paper lab. You take a result that was published, and you rebuild its numbers by hand with the mathematics of the stage and nothing else.

A paper is not read the way a story is read. It is read with a pen: you stop at every number and ask where it comes from. This lab is the first practice of that, on two papers that need only this stage.

## The two papers

- Gene M. Amdahl, "Validity of the single processor approach to achieving large scale computing capabilities", AFIPS Spring Joint Computer Conference, 1967, pages 483 to 485.
- John L. Gustafson, "Reevaluating Amdahl's Law", Communications of the ACM, volume 31, number 5, May 1988, pages 532 to 533.

The first has three pages and the second has two. Both can be found on the web by their titles. Do the lab first and read them afterwards. You will be able to follow the argument of both. Amdahl's paper also talks about machines of its time, in words that few people use today. Read over those.

In this lab, a sentence in quotation marks is the author's own, and a formula set off like a quotation is the paper's formula. Everything else is this page's wording.

## The question

In 1967 the builders of computers argued about the way forward. Should they keep making a single processor faster, or connect many processors and let them share the work?

Gene Amdahl, of IBM, argued for the single processor. His main argument is one paragraph long.

Twenty-one years later John Gustafson, of Sandia National Laboratories, reported programs that ran more than a thousand times faster on 1,024 processors. By then Amdahl's argument had become a formula with his name on it, and the formula seemed to say that such a result was impossible.

Both men were right. Seeing how takes fractions, one equation, and close attention to what a letter stands for.

## Part 1: Amdahl's paragraph

Amdahl looks at what programs spend their time on. One part he calls "data management housekeeping": reading the input, moving data to where it is needed, keeping track of things. Of this part he writes:

> "This fraction has been very nearly constant for about ten years, and accounts for 40% of the executed instructions in production runs."

And:

> "The nature of this overhead appears to be sequential so that it is unlikely to be amenable to parallel processing techniques."

**Sequential** means that the steps must happen one after another, each waiting for the one before. More processors do not help with such work, just as a second cook does not make an egg boil sooner. The rest of the program can be shared: if it is cut into pieces, several processors can each do a piece at the same time.

So think of a job that takes 100 units of time on one processor: 40 units that must run in order, and 60 units that can be shared. (Amdahl counts instructions. Counting time instead assumes that they all take about equally long. Note the assumption and go on.)

{% include figure.html name="lab-amdahl-bars" caption="One job on more and more processors. Only the part on the right shrinks. The part on the left is paid in full every time." %}

**1.** The 60 units that can be shared are split evenly among the processors. How long does the job take with 2, 3 and 6 processors? The **speedup** is the old time divided by the new time. Work it out for each.

<details class="check" markdown="1">
<summary>Solution</summary>

The part in order always takes 40. The shared part takes 60 divided by the number of processors, because they work at the same time.

| Processors | Time | Speedup |
| --- | --- | --- |
| 1 | 40 + 60 = 100 | 1 |
| 2 | 40 + 30 = 70 | 100 ÷ 70 ≈ 1.43 |
| 3 | 40 + 20 = 60 | 100 ÷ 60 ≈ 1.67 |
| 6 | 40 + 10 = 50 | 100 ÷ 50 = 2 |

**Check.** Size: six processors, and the job is only twice as fast. That is the surprise that the whole argument rests on, so it is worth a second look. The six processors do make their part six times faster, from 60 to 10. But 40 of the remaining 50 units were never theirs to speed up.

**Answer:** 70, 60 and 50 units of time, with speedups of about 1.43, 1.67 and 2

</details>

**2.** Suppose you could have as many processors as you like. (a) Can the job ever take less than 40 units? (b) What is the largest speedup that any number of processors can give?

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** No. With N processors the time is $$40 + \dfrac{60}{N}$$. The second term gets as small as you like, but it is always more than zero, so the time stays above 40.

**(b)** The speedup is $$\dfrac{100}{40 + \frac{60}{N}}$$. Its bottom is always more than 40, so the speedup is always less than

$$\frac{100}{40} = 2.5$$

A thousand processors give $$\dfrac{100}{40.06} \approx 2.496$$. A million give 2.49999. The limit of 2.5 is approached and never reached.

**Check.** A special case: with nothing in order the time would be $$\frac{100}{N}$$ and the speedup would be N, as it should be when all the work can be shared.

**Answer:** (a) no, (b) the speedup stays below 2.5

</details>

**3.** Amdahl does not stop at 40%. He grants that in a machine built for one purpose the housekeeping might be cut by a factor of two, and he thinks it very unlikely that it could be cut by a factor of three. Then he concludes:

> "Overhead alone would then place an upper limit on throughput of five to seven times the sequential processing rate"

Where do "five" and "seven" come from? Rebuild both numbers.

<details class="check" markdown="1">
<summary>Solution</summary>

Problem 2 showed the pattern: if a fraction of the work must run in order, the speedup cannot pass 1 divided by that fraction.

Cut by a factor of two, the housekeeping is $$\frac{40\%}{2} = 20\%$$, and the limit is

$$\frac{1}{0.2} = 5$$

Take care what the 20% is a fraction of. If the 40 units become 20 and the other 60 stay, the new job has 80 units. Against the **old** job the limit is $$\frac{100}{20} = 5$$. Against the new, shorter job it is only $$\frac{80}{20} = 4$$. Amdahl halves the fraction and compares with the old rate, and that gives his five.

Cut by a factor of three, it would be $$\frac{40\%}{3} \approx 13.3\%$$, and the limit would be

$$\frac{1}{0.133} = \frac{3}{0.4} = 7.5$$

He thinks that a factor of two is possible and a factor of three is not. So the limit lies from 5 upwards, and short of 7.5: "five to seven times".

**Check.** A published number has been reproduced from the sentences around it, with two divisions. That is the test to apply to every number in every paper. Here it passes.

**Answer:** $$\dfrac{1}{0.2} = 5$$ and $$\dfrac{1}{0.133} = 7.5$$. The limit is between them.

</details>

## Part 2: The formula that is not in the paper

Amdahl's paper states this argument in words. The formula that everybody calls **Amdahl's law** was written down afterwards, by others. You can write it down now.

**4.** Let s be the fraction of a job that must run in order, as a number between 0 and 1. The rest, 1 − s, can be shared among N processors. (a) Write the speedup as a formula in s and N. (b) Test your formula with three special cases. (c) Fill in a table for s = 0.2 and N = 1, 2, 4, 8, 16, 64 and 1,024.

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** Call the time on one processor 1. On N processors the part in order still takes s, and the shared part takes $$\dfrac{1 - s}{N}$$. The speedup is the old time over the new time:

$$S = \frac{1}{s + \dfrac{1 - s}{N}}$$

**(b)** Three cases where the answer is known beforehand:

- One processor, N = 1: $$S = \dfrac{1}{s + 1 - s} = 1$$. No speedup, as it must be.
- Nothing in order, s = 0: $$S = \dfrac{1}{1/N} = N$$. All the work is shared, and N processors are N times as fast.
- Everything in order, s = 1: $$S = \dfrac{1}{1 + 0} = 1$$. More processors change nothing.

**(c)** For s = 0.2:

| N | 1 | 2 | 4 | 8 | 16 | 64 | 1,024 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S | 1 | 1.67 | 2.5 | 3.33 | 4 | 4.71 | 4.98 |

The first 16 processors bring the speedup to 4. The next 1,008 bring it from 4 to 4.98. The limit is $$\dfrac{1}{s} = 5$$, the first of Amdahl's two numbers.

**Check.** With s = 0.4 and N = 6 the formula gives $$\dfrac{1}{0.4 + 0.1} = 2$$, which is the last row of problem 1.

**Answer:** $$S = \dfrac{1}{s + \frac{1 - s}{N}}$$

</details>

{% include figure.html name="lab-amdahl-curve" caption="The formula for the three shares in Amdahl's paragraph. Every curve rises quickly at first and then lies flat under its limit of 1 divided by s." %}

**5.** Solve the formula for N. Then, for a program with s = 0.2, find how many processors are needed for a speedup of (a) 4, (b) 4.5, (c) 5, (d) 6. What does the algebra do when it is asked for the impossible?

<details class="check" markdown="1">
<summary>Solution</summary>

Take the reciprocal of both sides, then free N one move at a time:

$$
\begin{aligned}
\frac{1}{S} &= s + \frac{1 - s}{N} \\
\frac{1}{S} - s &= \frac{1 - s}{N} \\
N &= \frac{1 - s}{\frac{1}{S} - s} = \frac{S(1 - s)}{1 - sS}
\end{aligned}
$$

The last step multiplied the top and the bottom by S. With s = 0.2 the formula is $$N = \dfrac{0.8\,S}{1 - 0.2\,S}$$.

**(a)** $$N = \dfrac{3.2}{0.2} = 16$$

**(b)** $$N = \dfrac{3.6}{0.1} = 36$$

**(c)** $$N = \dfrac{4}{0}$$. The bottom is zero. No number of processors gives a speedup of 5.

**(d)** $$N = \dfrac{4.8}{-0.2} = -24$$. A negative count of processors.

The algebra has no way to say "impossible" in words. It says it in the only two ways open to it: a division by zero at the limit, and an answer without meaning beyond the limit. This is the fourth of the [four checks](/math/algebra-refresher/units-estimates-and-checks/), putting the result back into the question. Minus 24 processors is the formula reporting that the question had no answer.

Look also at (a) and (b). The last half step of speedup, from 4 to 4.5, costs another 20 processors. That is more than the 16 that brought the speedup to 4.

**Check.** Back into the formula of problem 4, with N = 36: $$\dfrac{1}{0.2 + \frac{0.8}{36}} = \dfrac{1}{0.2222} = 4.5$$.

**Answer:** $$N = \dfrac{S(1 - s)}{1 - sS}$$. (a) 16, (b) 36, (c) and (d) impossible

</details>

**6.** Now turn the question round. A machine has 1,024 processors. (a) Solve the formula for s. (b) How large may the part in order be if the speedup is to reach 1,000? (c) And if it is to reach 512, half of what the machine could ideally give?

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** Start again from the reciprocal, and collect the terms with s:

$$
\begin{aligned}
\frac{1}{S} &= s + \frac{1}{N} - \frac{s}{N} \\
\frac{1}{S} - \frac{1}{N} &= s\left(1 - \frac{1}{N}\right) \\
s &= \frac{\frac{1}{S} - \frac{1}{N}}{1 - \frac{1}{N}} = \frac{N - S}{S(N - 1)}
\end{aligned}
$$

The last step multiplied the top and the bottom by SN.

**(b)** $$s = \dfrac{1024 - 1000}{1000 \times 1023} = \dfrac{24}{1{,}023{,}000} \approx 0.0000235$$. That is about 0.002%.

**(c)** $$s = \dfrac{1024 - 512}{512 \times 1023} = \dfrac{1}{1023} \approx 0.00098$$. That is about 0.1%.

So on this machine, one part in a thousand that must run in order throws away half the speedup. And a speedup of 1,000 needs a program in which all but two parts in a hundred thousand can be shared.

**Check.** Special cases of the new formula. For S = N it gives s = 0: the full speedup needs nothing in order. For S = 1 it gives $$\dfrac{N - 1}{N - 1} = 1$$: no speedup means everything is in order. Both agree with problem 4.

**Answer:** (a) $$s = \dfrac{N - S}{S(N - 1)}$$, (b) about 0.002%, (c) about 0.1%

</details>

## Part 3: Gustafson's measurements

Gustafson opens with the formula, in this form:

> Speedup = (s + p) / (s + p / N) = 1 / (s + p / N)

N is the number of processors. He defines s as "the amount of time spent (by a serial processor) on serial parts of a program" and p as the time spent, also by a serial processor, on the parts that can be done in parallel. He sets s + p = 1. "Serial" is his word for "in order", and his p is the 1 − s of problem 4. It is the same formula.

Then he reports what his group achieved on a machine with 1,024 processors, for three programs that he calls "very practical": a stress analysis of a beam, a simulation of waves on a surface, and a simulation of an unstable flow of fluid. The speedups were **1021**, **1020** and **1016**. He gives the serial fractions of the three programs as

> s = 0.4 – 0.8 percent

**7.** Put those serial fractions into the formula. What speedup does it predict on 1,024 processors for s = 0.004 and for s = 0.008? Compare with what was measured. Before you read on, write down what could explain the difference.

<details class="check" markdown="1">
<summary>Solution</summary>

$$\begin{aligned} &s = 0.004: \\[4pt] &\frac{1}{0.004 + \frac{0.996}{1024}} = \frac{1}{0.004 + 0.00097} \\[4pt] &\quad = \frac{1}{0.00497} \approx 201 \end{aligned}$$

$$\begin{aligned} &s = 0.008: \\[4pt] &\frac{1}{0.008 + \frac{0.992}{1024}} = \frac{1}{0.008 + 0.00097} \\[4pt] &\quad = \frac{1}{0.00897} \approx 111 \end{aligned}$$

The formula predicts speedups between about 110 and 200. The machine delivered more than 1,000. That is no rounding matter. It is a factor of five to nine.

**Check.** Problem 6 agrees: half a percent in order is five times the 0.1% that already halves the speedup, so a result near 200 is what the formula has to give.

There are three possible explanations, and a reader of any paper should hold all three open:

1. The measurements are wrong.
2. The formula is wrong.
3. The formula is right and the measurements are right, and the formula is being applied to something that it does not describe.

Gustafson argues for the third. Part 4 follows his argument.

**Answer:** about 201 and about 111, against measured speedups of more than 1,000

</details>

## Part 4: The same letter for another thing

Gustafson's argument, in this page's words:

The formula assumes that the job stays the same when processors are added. Then more processors mean a shorter run. But people who get a machine with 1,024 processors do not use it to run their old job in a thousandth of the time. They use it to run a **bigger** job in the same time: a finer grid, more time steps, more detail. And when the job grows, it is mostly the part that can be shared that grows. Loading the program and reading the input take about as long as before.

So he measures the other way round. Look at the run **on the parallel machine**, and call its time 1. Let s′ be the fraction of that run spent in order, and p′ the fraction spent with all N processors working, so that s′ + p′ = 1. The dashes mark fractions of the parallel run.

How long would one processor need for the same job? It must do the part in order, and then the work of all N processors, one share after another. That is s′ + p′ × N.

{% include figure.html name="lab-gustafson-bars" caption="A run on 4 processors with a quarter of its time in order, and the same job on one processor. The run is the unit, so the single processor needs 3.25 times as long." %}

Gustafson credits this idea to E. Barsis at Sandia. In the printed paper the formula reads:

> Scaled speedup = (s + p × N) / (s + p) = s + p × N = N + (1 − N) × s

Look at the letters. A page earlier, s and p were fractions of a run on one processor. Now they are, in his words, "serial and parallel time spent on the parallel system". Two pages, and the same letter stands for two things. In the copy on his own web site the new pair has dashes, and this lab keeps them:

> Scaled speedup = (s′ + p′ × N) / (s′ + p′) = s′ + p′ × N = N + (1 − N) × s′

**8.** That line has three equals signs. Justify each of them.

<details class="check" markdown="1">
<summary>Solution</summary>

**The first** is the definition of a speedup, the time on one processor over the time on N. One processor needs $$s' + p'N$$, and the parallel run takes $$s' + p'$$.

**The second** uses $$s' + p' = 1$$. Dividing by 1 changes nothing.

**The third** uses $$s' + p' = 1$$ once more, as $$p' = 1 - s'$$:

$$
\begin{aligned}
s' + p'N &= s' + (1 - s')N \\
&= s' + N - Ns' \\
&= N + (1 - N)\,s'
\end{aligned}
$$

**Check.** With the numbers of the figure, N = 4 and s′ = 0.25: $$4 + (1 - 4) \times 0.25 = 4 - 0.75 = 3.25$$, as counted in the picture. Special cases: s′ = 0 gives N, and s′ = 1 gives $$N + 1 - N = 1$$.

**Answer:** definition of speedup, then $$s' + p' = 1$$, then $$p' = 1 - s'$$ and collecting terms

</details>

**9.** (a) Work out the scaled speedup for N = 1,024 with s′ = 0.004 and with s′ = 0.008, and compare with the three measured values. (b) Solve the formula for s′, and find the s′ that goes with each of 1021, 1020 and 1016. Do they lie in the range that the paper gives?

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** Put the two fractions into the formula:

$$\begin{aligned} &1024 + (1 - 1024) \times 0.004 = 1024 - 4.09 \\[4pt] &\quad = 1019.9 \end{aligned}$$

$$\begin{aligned} &1024 + (1 - 1024) \times 0.008 = 1024 - 8.18 \\[4pt] &\quad = 1015.8 \end{aligned}$$

The measured values were 1021, 1020 and 1016. With the fractions of 0.4 to 0.8 percent read as fractions of the parallel run, the formula gives what the paper reports.

Before you count this as proof, look at Figure 2b in his paper. The run on one processor is labelled "Hypothetical". The parallel run was timed. The time of the same large job on one processor was worked out, as s′ + p′ × N, which is the top of the formula. So the agreement shows that his numbers fit together. It is not a second, independent measurement. When a paper reports a ratio, ask of both its numbers how they were obtained.

**(b)** From $$S = N + (1 - N)s'$$:

$$s' = \frac{N - S}{N - 1}$$

| Measured speedup | s′ |
| --- | --- |
| 1021 | 3 ÷ 1023 ≈ 0.29% |
| 1020 | 4 ÷ 1023 ≈ 0.39% |
| 1016 | 8 ÷ 1023 ≈ 0.78% |

Two of the three lie in the range of 0.4 to 0.8 percent when rounded to one digit. The first comes out at 0.3 percent, a little below it.

**Check.** A gap of this size is normal when you rebuild a paper's numbers. The range is printed with one digit, the speedups are whole numbers, and we do not know how either was rounded. Note such a gap, see whether it changes any conclusion, and go on. Here it changes nothing: every s′ below one percent gives a speedup above 1,013.

**Answer:** (a) 1019.9 and 1015.8, (b) about 0.29%, 0.39% and 0.78%

</details>

**10.** Put the two formulas side by side on a machine with N = 1,024. Fill in the speedup that each gives when the fraction in order is 0, 0.1%, 1% and 10%. Then describe in a sentence how each formula reacts to a small part in order.

<details class="check" markdown="1">
<summary>Solution</summary>

The same job on more processors follows $$\dfrac{1}{s + \frac{1 - s}{N}}$$. A job that grows with the machine follows $$N + (1 - N)s'$$.

| Fraction in order | The same job | A job that grows |
| --- | --- | --- |
| 0 | 1024 | 1024 |
| 0.1% | 506 | 1023 |
| 1% | 91 | 1014 |
| 10% | 9.9 | 922 |

In the first formula the fraction sits in a denominator, next to a term that is already tiny, $$\dfrac{1}{N}$$. Anything added there matters at once: one tenth of a percent halves the result.

The second formula is a straight line in s′, with the slope $$1 - N = -1023$$. Each percent in order costs about 10 of the 1,024.

**Check.** Both columns start at 1,024, as they must when nothing is in order. The first column repeats problem 6: 0.1% gives about half of 1,024.

**Answer:** The first falls steeply near zero, to half at 0.1%. The second falls in a straight line and is still above 900 at 10%.

</details>

## Part 5: Who is right?

Both formulas use a letter for "the fraction in order". In the [first lesson](/math/algebra-refresher/fractions-ratios-percentages/) of this stage, the question that sorted out every percentage was: **a fraction of what?**

**11.** Take Gustafson's job with N = 1,024 and s′ = 0.004. (a) Counted as Amdahl counts, on **one** processor, what fraction s of this job is in order? (b) Put that s into Amdahl's formula from problem 4. (c) Now do the same with letters: show that Amdahl's formula, fed with the fraction from (a), gives exactly Gustafson's scaled speedup.

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** On one processor the job takes $$s' + p'N = 0.004 + 0.996 \times 1024 = 1019.9$$ units, where one unit is the time of the parallel run. Of these, 0.004 are in order:

$$s = \frac{0.004}{1019.9} \approx 0.0000039$$

That is 0.0004%. The same part in order, of the same job, is 0.4% of the parallel run and 0.0004% of the run on one processor. It is a fraction of two different wholes.

**(b)** With this s and N = 1,024:

$$\begin{aligned} &\frac{1}{0.0000039 + \frac{0.9999961}{1024}} \\[4pt] &\quad = \frac{1}{0.0000039 + 0.0009766} = \frac{1}{0.0009805} \\[4pt] &\quad \approx 1019.9 \end{aligned}$$

Amdahl's formula gives the speedup that Gustafson reports, once it is given the fraction that it was written for.

**(c)** Write $$T = s' + p'N$$ for the time on one processor. Amdahl's fractions are then

$$s = \frac{s'}{T} \qquad\text{and}\qquad 1 - s = \frac{p'N}{T}$$

Put them into the bottom of his formula:

$$s + \frac{1 - s}{N} = \frac{s'}{T} + \frac{p'N}{T \times N} = \frac{s' + p'}{T} = \frac{1}{T}$$

So the speedup is $$\dfrac{1}{1/T} = T = s' + p'N$$. That is Gustafson's scaled speedup, and the two formulas are one equation.

**Check.** The numbers of (a) and (b) are the case N = 1,024 and s′ = 0.004 of (c), and they gave 1019.9 both ways.

**Answer:** (a) about 0.0004%, (b) about 1019.9, (c) the bottom of Amdahl's formula becomes $$\frac{1}{T}$$

</details>

So nobody was wrong.

- Amdahl answers: I have a job of **fixed size**. How much sooner is it done with more processors? Not much sooner, once the part in order dominates.
- Gustafson answers: I have a **fixed time**. How much more work gets done in it with more processors? Nearly N times as much, if the growth is in the part that can be shared.

What Gustafson attacks is neither of these. He calls it "a misuse of Amdahl's speedup formula". Take a small job that keeps one processor busy for the time you have, with 0.4% of it in order. Put the 0.4% into Amdahl's formula, and you learn what 1,024 processors would do for this small job: 201 times as fast. That says little about the large job that people will really run. The large job has the same part in order and 1,024 times as much that can be shared. Its own fraction in order is the 0.0004% of problem 11, and with that fraction the formula gives 1,020.

## Part 6: Three more places to stop

The lab has followed one argument through both papers. A reader with a pen stops at every other number, too. Here are three such places, and the last one holds a small slip.

**12.** Near the end of his paper Amdahl compares two ways to spend money. The first is to put two processors side by side with a shared memory. He estimates "approximately 2.2 times as much hardware", because the switching between the processors and the memory needs something as well, and a performance of "about 1.8". The reason for the 1.8: the two get in each other's way, which would "extend the execution of one of two operations by one quarter of the execution time".

The second way is one larger processor. Here he uses a rule of thumb of those years, **Grosch's law**, by which performance grows with the square of the cost. He sums up: "The net result is a price performance degradation to 0.8 rather than an improvement to 2.0 for the single larger processor."

- (a) Rebuild the 1.8.
- (b) Rebuild the 0.8.
- (c) Rebuild the 2.0.
- (d) Suppose that performance only grew in proportion to the cost. What would the single larger processor score then?

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** Let an operation take 1 unit of time. Two operations take 2 units on a processor that works alone. In the shared system one of the two takes a quarter longer, so they take $$1 + 1.25 = 2.25$$. Each processor therefore runs at $$\dfrac{2}{2.25} = \dfrac{8}{9}$$ of its normal speed, and two of them give

$$2 \times \frac{8}{9} = \frac{16}{9} \approx 1.78$$

**(b)** Performance for the money is performance divided by hardware: $$\dfrac{1.8}{2.2} \approx 0.82$$. One ordinary processor scores $$\dfrac{1}{1} = 1$$, so this is a step back.

**(c)** Twice the cost gives $$2^2 = 4$$ times the performance, and $$\dfrac{4}{2} = 2$$.

**(d)** Then it would have twice the performance for twice the cost, $$\dfrac{2}{2} = 1$$.

The gap between 0.8 and 2.0 is large, and part (d) shows where most of it comes from. It comes from the square. Without Grosch's law the single processor still wins, by 1 against 0.82. A rule of thumb about prices holds for the machines and the years in which it was observed, so this is the number to question first.

**Check.** Without any conflict the two processors would give exactly 2, and the answer to (a) must be a little below that. It is.

**Answer:** (a) $$\dfrac{16}{9} \approx 1.78$$, (b) $$\dfrac{1.8}{2.2} \approx 0.82$$, (c) $$\dfrac{4}{2} = 2$$, (d) 1

</details>

**13.** Amdahl places the usual program at "25% data management overhead and 10% of the problem operations forced to be sequential". In a reprint of 2007 his figure marks this place as "65%" parallel.

- (a) How do you get 65%?
- (b) Read the sentence again. 10% **of what**? Which share can be shared if "the problem operations" are everything except the overhead?
- (c) What does the formula of problem 4 give for 32 processors, with the share of (a) and with the share of (b)?

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** Take both percentages from the same whole: $$100\% - 25\% - 10\% = 65\%$$.

**(b)** The overhead takes 25%. The problem itself is the other 75%, and 10% of that is forced to be sequential. The share that is left is

$$0.75 \times 0.9 = 0.675$$

or 67.5%.

**(c)** With 65% shared, 35% is in order. With 67.5% shared, 32.5% is in order.

$$\begin{aligned} &\frac{1}{0.35 + \frac{0.65}{32}} = \frac{1}{0.3703} \approx 2.70 \\[4pt] &\frac{1}{0.325 + \frac{0.675}{32}} = \frac{1}{0.3461} \approx 2.89 \end{aligned}$$

The wording points to the second reading, and the figure uses the first. Nothing depends on it here. Thirty-two units give less than three times the speed either way, and that is Amdahl's point.

**Check.** The limits for any number of processors are $$\dfrac{1}{0.35} \approx 2.86$$ and $$\dfrac{1}{0.325} \approx 3.08$$. Both results lie a little below their limits.

**Answer:** (a) 100 − 25 − 10, (b) 67.5%, (c) about 2.70 and about 2.89

</details>

**14.** Gustafson's Figure 1 draws Amdahl's formula for 1,024 processors, with the fraction in order on the horizontal axis. Along the curve stand the speedups 1024x, 288x, 167x, 91x, 63x, 48x, 31x and 24x. The marks on the axis are 0%, 1%, 2%, 3% and 4%, and the numbers 91, 48, 31 and 24 stand above the last four.

- (a) Compute the speedup for 1%, 2%, 3% and 4%. Which printed number does not come out?
- (b) At which fractions do 288, 167 and 63 stand?
- (c) He writes that "very few problems will experience even a 100-fold speedup". How small must the fraction in order be for a speedup of 100?
- (d) He calls the steepness of the curve near zero "approximately −N²". Test it. Find the slope between the point at s = 0 and the point at s = 0.00001.

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** From $$\dfrac{1}{s + \frac{1 - s}{1024}}$$:

| s | computed | printed |
| --- | --- | --- |
| 1% | 91.2 | 91 |
| 2% | 47.7 | 48 |
| 3% | 32.3 | 31 |
| 4% | 24.4 | 24 |

The number at 3% should be 32. It is a small slip in a label, and nothing in the paper uses it.

**(b)** Problem 6 solved the formula for s: $$s = \dfrac{N - S}{S(N - 1)}$$. That gives

$$\begin{aligned} \frac{736}{288 \times 1023} &\approx 0.0025 \\[4pt] \frac{857}{167 \times 1023} &\approx 0.0050 \\[4pt] \frac{961}{63 \times 1023} &\approx 0.0149 \end{aligned}$$

So they stand at 0.25%, 0.5% and 1.5%.

**(c)** $$s = \dfrac{1024 - 100}{100 \times 1023} = \dfrac{924}{102{,}300} \approx 0.0090$$. No more than 0.9% may be in order.

**(d)** At s = 0.00001 the speedup is $$\dfrac{1}{0.00001 + \frac{0.99999}{1024}} \approx 1013.63$$. Rise over run:

$$\frac{1013.63 - 1024}{0.00001} \approx -1{,}037{,}000$$

And $$-N^2 = -1024^2 = -1{,}048{,}576$$. The two agree to about 1%. A slope of minus a million sounds absurd until you look at the units: s runs from 0 to 1, and a whole unit of s is 100%. For each hundredth of a percent the curve falls by about 100.

**Check.** Problem 7 had 201 for 0.4% and 111 for 0.8%. In the figure 0.4% lies between 288 and 167, and 0.8% lies between 167 and 91. Both fit.

**Answer:** (a) 91, 48, 32 and 24, so the 31 is wrong, (b) 0.25%, 0.5% and 1.5%, (c) at most 0.9%, (d) about −1,037,000 against −1,048,576

</details>

## Part 7: Out of the lab

The argument was about computers, and the mathematics is about any work that is partly in order and partly shareable.

**15.** A report takes you 10 hours alone. Two of those hours only you can do: agreeing what is wanted at the start, and putting the pieces together at the end. The other 8 hours are chapters that could be written by several people at once. (a) With a team of 4, yourself included, how soon is the report done, and what is the speedup? (b) What is the limit for any size of team? (c) How many people would it take to be done 4 times as fast? (d) Now take Gustafson's view. The team of 4 works for the full 10 hours, with the same 2 hours in order. How much report does it produce, measured in hours of one person's work, and what is the scaled speedup?

<details class="check" markdown="1">
<summary>Solution</summary>

The fraction in order is $$\dfrac{2}{10} = 0.2$$ of the job done alone.

**(a)** $$2 + \dfrac{8}{4} = 4$$ hours. The speedup is $$\dfrac{10}{4} = 2.5$$.

**(b)** The 2 hours remain whatever the team: at most $$\dfrac{10}{2} = 5$$ times as fast.

**(c)** From problem 5, $$N = \dfrac{S(1 - s)}{1 - sS} = \dfrac{4 \times 0.8}{1 - 0.8} = 16$$ people. Then each writes half an hour of chapter, and the whole takes $$2 + 0.5 = 2.5$$ hours.

**(d)** Of the 10 hours, 2 are in order and 8 are spent with 4 people writing. That is $$2 + 4 \times 8 = 34$$ hours of one person's work, done in 10 hours:

$$\frac{34}{10} = 3.4$$

The formula agrees. Here the fraction in order is a fraction of the team's run, $$s' = \dfrac{2}{10}$$, and $$N + (1 - N)s' = 4 - 3 \times 0.2 = 3.4$$.

**Check.** (a) against the formula of problem 4: $$\dfrac{1}{0.2 + \frac{0.8}{4}} = \dfrac{1}{0.4} = 2.5$$. The same team has the speedup 2.5 or 3.4 depending on the question: the same report sooner, or a report with four times the chapters in the same time.

One limit of the model, as with the wall in the mixed practice: it assumes that four people writing chapters need no time to agree with each other. In practice the part in order grows with the team.

**Answer:** (a) 4 hours, 2.5 times as fast, (b) 5 times, (c) 16 people, (d) 34 hours of work, a scaled speedup of 3.4

</details>

**16.** Find the mistake on this slide from a sales talk, and give the right figures. "Our software is 95% parallel. On your new machine with 100 processors it will therefore run 95 times faster." Then say how many processors a speedup of 19 would need.

<details class="check" markdown="1">
<summary>Solution</summary>

The slide multiplies the shareable fraction by the number of processors. It forgets that the other 5% takes as long as ever.

With s = 0.05 and N = 100:

$$S = \frac{1}{0.05 + \frac{0.95}{100}} = \frac{1}{0.0595} \approx 16.8$$

Not 95 but about 17. And no machine of any size takes this program past $$\dfrac{1}{0.05} = 20$$.

For a speedup of 19, from problem 5:

$$N = \frac{19 \times 0.95}{1 - 0.05 \times 19} = \frac{18.05}{0.05} = 361$$

**Check.** A special case exposes the slide's rule without any formula. By that rule, a program that is 95% parallel would run 950 times faster on 1,000 processors. But its 5% in order alone take a twentieth of the old time.

The slide could be defended in Gustafson's sense, if the customer plans to run jobs 100 times as large and 95% is a fraction of the parallel run. Then the scaled speedup is $$100 - 99 \times 0.05 \approx 95$$. So the first question to the speaker is the one from Part 5: 95% of what?

**Answer:** about 16.8 times faster, with a limit of 20. A speedup of 19 needs 361 processors.

</details>

## What to take from this lab

Five habits, which every later lab will use again:

1. **Rebuild the numbers.** "Five to seven times" took two divisions. A number that you have rebuilt is one that you understand, and a number that you cannot rebuild is a question to ask.
2. **Try the special cases.** One processor, nothing in order, everything in order. A formula that fails a case where you know the answer is wrong, whoever printed it.
3. **Ask the formula for the impossible.** Problem 5 asked for a speedup beyond the limit and got minus 24 processors. A formula shows its limits in what it does at the edge.
4. **Ask "a fraction of what?"** A letter in one paper and the same letter in another need not mean the same thing. When two results seem to contradict each other, look first for a word or a letter with two meanings.
5. **Write down the small gaps.** The 0.29% of problem 9 did not quite fit the printed range, and the 31 in Gustafson's figure should be 32. Note such a thing, see whether anything depends on it, and move on. Do not smooth it away.

## Read the originals

Now read the two papers. In Amdahl's, find the paragraph with the 40% and see that you can supply the calculation that he leaves out. Then stop at a place where the lab did not. For a computation in which every point of a grid needs its neighbours, he counts the kinds of points, because a point at the edge has fewer neighbours than one inside. The reprint of 2007 says that "for spatial dimension of N there are 3N different point geometries". Test it on a flat grid, N = 2: count the corners, the edges and the inside as separate kinds. Is that 3 × 2, or is it $$3^2$$?

(There are 4 corners, 4 edges and the inside, 9 kinds. So the N has to be an exponent, and in that reprint it slipped down onto the line. In a paper, a raised letter that has lost its height is one of the commonest misprints.)

In Gustafson's, look at his figures and compare them with the bars on this page. Then look for the sentence in which he says what users do with a larger machine. It is the assumption on which his whole result stands, and you now know how to ask whether it holds for a job of your own.

## In code

Optional. Nothing later depends on it.

The program below puts the three formulas of the lab into three functions and prints the table of problem 10, with one more column: Amdahl's formula fed with the converted fraction of problem 11.

```python
def fixed_job(s, n):
    """Speedup of a job of fixed size on n processors. s: fraction in order, of the run on one processor."""
    return 1 / (s + (1 - s) / n)


def grown_job(s_par, n):
    """Speedup of a job that fills n processors. s_par: fraction in order, of the parallel run."""
    return n + (1 - n) * s_par


def of_one_processor(s_par, n):
    """The fraction in order of the same job, counted on one processor."""
    return s_par / (s_par + (1 - s_par) * n)


if __name__ == "__main__":
    n = 1024
    print("in order   fixed job   grown job   fixed formula, converted fraction")
    for share in (0.0, 0.001, 0.004, 0.008, 0.01, 0.1):
        converted = of_one_processor(share, n)
        print(f"{share:8.3f}   {fixed_job(share, n):9.1f}   {grown_job(share, n):9.1f}   {fixed_job(converted, n):9.1f}")
```

The last two columns agree in every row, which is problem 11(c) seen in numbers.

**A small task.** On 1,024 processors, 0.1% in order halves the speedup of a fixed job. Which fraction halves it on 65,536 processors? Predict it from the formula of problem 6, then change `n` and try.

<details class="check" markdown="1">
<summary>Answer</summary>

Put $$S = \dfrac{N}{2}$$ into $$s = \dfrac{N - S}{S(N - 1)}$$:

$$s = \frac{N/2}{(N/2)(N - 1)} = \frac{1}{N - 1}$$

For 65,536 processors that is $$\dfrac{1}{65{,}535} \approx 0.0015\%$$. The larger the machine, the smaller the part in order that it forgives. `fixed_job(1 / 65535, 65536)` returns 32768.0.

</details>
