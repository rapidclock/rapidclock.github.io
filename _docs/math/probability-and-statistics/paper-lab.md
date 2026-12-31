---
title: "Paper Lab 14: Probability and Statistics. Shannon 1948, Vitter 1985 and Student 1908"
description: "Three papers in which somebody uses chance on purpose. In 1948 Claude Shannon measured messages without reading them, and proved with codes drawn by lot that a noisy line can be made as reliable as you like. In 1985 Jeffrey Vitter drew fair samples from a stream that nobody can count. In 1908 a brewer who signed as Student asked how far ten measurements can be trusted. You repeat all three by hand, and find a trick with a book that is not quite fair, a theorem without a proof, a table that has slipped by one line, and a subtraction that turned odds of 6 to 1 into 33 to 1."
kind: practice
level: Beginner
time: 12 h
math: true
prereqs:
  - /math/probability-and-statistics/mixed-practice/
next:
  - /math/differential-equations/what-a-differential-equation-says/
---

Three papers, and in each of them somebody uses chance on purpose.

Shannon wants to send messages through a line that makes errors at random. His answer is a code, and he finds it by drawing it at random. Vitter has a tape of unknown length and wants a fair sample of it. He lets a random number decide how many records he may leave out unread. Student wants to know how far the mean of four measurements can lie from the truth. He writes the measurements of 3,000 people on pieces of cardboard, shuffles them, and draws.

Until now chance was mostly the thing that disturbs you. In these papers it is a tool, and it can do something that no clever plan can do: *it has no favourites.* A code that was drawn by lot prefers no message and no kind of error. Only bad luck could give it a weak point just where the noise hits. A sample that was drawn by lot does not know what you hope for. That is the thread to hold on to.

There is a second thread, and it runs through the whole stage. All three authors say exactly how much they do *not* know. Shannon counts it in bits and subtracts it. Vitter does not know how long the tape is, and he arranges everything so that it does not matter. Student does not know the spread, and he does not pretend that he does.

The three papers do not need each other. Shannon is Parts 1 to 5, Vitter is Parts 6 to 8, Student is Parts 9 to 12. Take one or two sittings for each. You need a pocket calculator with logarithms and the inverse tangent.

## The papers

- C. E. Shannon, "A Mathematical Theory of Communication", The Bell System Technical Journal, volume 27, pages 379 to 423 and 623 to 656, July and October 1948. This page uses the reprint "with corrections", and quotes from it word for word.
- Jeffrey Scott Vitter, "Random Sampling with a Reservoir", ACM Transactions on Mathematical Software, volume 11, number 1, March 1985, pages 37 to 57.
- "Student", "The Probable Error of a Mean", Biometrika, volume 6, number 1, March 1908, pages 1 to 25. The author's name was William Sealy Gosset. He worked for the Guinness brewery, which did not want its people to publish under their own names.

A warning about Student's paper. On the internet you mostly find a version that was typed again much later, with corrections that somebody made in 1942 and with fresh typing errors. This page uses photographs of the pages of 1908. In Part 12 you will see why that matters.

Three dictionaries, one for each paper. Shannon:

- **log** is the logarithm with base 2, unless he says something else.
- $$p_i(j)$$ is the chance that the letter j comes next, if i was the last one. We write $$P(j\mid i)$$.
- **H(x)** is the entropy of x, and $$H_y(x)$$ is what is still open about x when y is known. We write $$H(X\mid Y)$$. He calls it the **equivocation**.
- **R** is the rate of transmission, in bits per digit or per second. **C** is the largest possible R, the capacity.

Vitter:

- **n** is the size of the sample, **N** the size of the file, and N is not known. **t** is the number of records that have gone by.
- **S(n, t)** is the number of records that are skipped before the next one is taken. (He writes a curly S.)
- **RANDOM** gives a number between 0 and 1, all equally likely.

Student:

- **s** is the standard deviation of the sample, *divided by n and not by n − 1*.
- **x** is the distance of the sample's mean from the true mean. (Not a measurement.)
- **z** is x/s. (Not the z of our bell table.) The number t that everybody uses today is z√(n − 1).
- **S(…)** is a sum, our Σ. $$\mu_2$$ is the variance σ² of the population.

## The question

*What is the most that can be got through a line that makes errors?* A telegraph line swaps one sign in a hundred, and nobody knows which. If you send everything three times, fewer errors get through, and the line is three times as slow. Is there an end to this trade?

*How do you draw ten names from a list whose length you do not know?* The list goes by only once. As long as it runs, you do not know whether you have seen half of it or a millionth. At the end every name must have had the same chance.

*What are four measurements worth?* The rules of 1908 were made for large samples. A brewer has four plots of barley, and a decision to make. The books say: with so few you can't say anything. That is not true. But what you can say is less than the rule promises.

## Part 1: A machine that writes English

Shannon looks at a message as if a machine had produced it, letter after letter, by chance. How far does that go? He gives samples. This one comes from a machine that knows how often each letter occurs, and nothing else:

> OCRO HLI RGWR NMIELWIS EU LL NBNESEBYA TH EEI ALHENHTTPA OOBTTVA NAH BRL.

This one looks at the last two letters before it chooses the next:

> IN NO IST LAT WHEY CRATICT FROURE BIRS GROCID PONDENOME OF DEMONSTURES OF THE REPTAGIN IS REGOACTIONA OF CRE.

And this one does the same with words, looking one word back:

> THE HEAD AND IN FRONTAL ATTACK ON AN ENGLISH WRITER THAT THE CHARACTER OF THIS POINT IS THEREFORE ANOTHER METHOD FOR THE LETTERS THAT THE TIME OF WHO EVER TOLD THE PROBLEM FOR AN UNEXPECTED.

None of these machines understands anything. But each step up needs fewer bits per letter, because what came before narrows down what comes next. Shannon explains the idea with a small language of three letters.

{% include figure.html name="lab14-letters" caption="The language with three letters. An arrow says how likely the next letter is. After A there is never another A, and after B there is never a C." %}

**1.** In his table the letters have the shares 9/27 for A, 16/27 for B and 2/27 for C.

- (a) Show that these shares repeat themselves: if they hold for one place of the message, they hold for the next one too.
- (b) His sample message, here in groups of ten, is ABBABABABA BABABBBABB BBBABABABA BABBBACACA BBABBBBABB ABACBBBABA. Count the letters. Are there AA or BC in it?
- (c) How many bits is the next letter worth after A, after B and after C? What is the mean?
- (d) How many bits would it be if the letters were independent, with the same shares? And with three equal shares? What does the memory save?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) An A comes after a B with ½ or after a C with ½:

$$\tfrac12\cdot\tfrac{16}{27}+\tfrac12\cdot\tfrac{2}{27}=\tfrac{9}{27}$$

A B comes after each of the three:

$$\begin{aligned} & \tfrac45\cdot\tfrac{9}{27}+\tfrac12\cdot\tfrac{16}{27}+\tfrac25\cdot\tfrac{2}{27} \\[4pt] &\quad = \tfrac{7.2+8+0.8}{27}=\tfrac{16}{27} \end{aligned}$$

The rest, 2/27, is C. *These are the shares of an eigenvector for the eigenvalue 1* (lesson 12.12).

(b) 22 A, 35 B and 3 C, together 60. Expected are 20, 35.6 and 4.4. There is no AA and no BC, as it has to be.

(c) After A: 0.8 · log₂(1/0.8) + 0.2 · log₂(1/0.2) = 0.722. After B: 1. After C: 0.5 · 1 + 0.4 · 1.322 + 0.1 · 3.322 = 1.361. The mean over the places where the letters stand:

$$\frac{9\cdot 0.722+16\cdot 1+2\cdot 1.361}{27}=0.934$$

**0.934 bits per letter.**

(d) Independent with these shares: 1.254. Three equal shares: log₂ 3 = 1.585. So the unequal shares save 0.33 bits, and the memory another 0.32. The language uses 0.934/1.585 = 59 per cent of what three letters could carry. The other 41 per cent Shannon calls **redundancy**. For English he estimates "roughly 50%", when the last eight letters are taken into account.

**Check.** (c) without memory can't be smaller than with it: 0.934 < 1.254 ✓. Knowing something never raises the mean surprise (lesson 14.16).

**Answer:** (a) Yes. (b) 22, 35, 3; neither. (c) 0.722, 1, 1.361; mean 0.934. (d) 1.254 and 1.585; the memory saves 0.32 bits.

</details>

How did he get his samples, without a computer? With books.

> To construct (3) for example, one opens a book at random and selects a letter at random on the page. This letter is recorded. The book is then opened to another page and one reads until this letter is encountered. The succeeding letter is then recorded.

He calls this "a simpler equivalent method", simpler than a table of all pairs with random numbers. Try it with any book, for twenty letters. It takes ten minutes, and it is great fun. But is it equivalent?

**2.** Take a very strange book. It consists of the ten letters E X E Y Y Y Y Y Y Y, printed again and again. You have an E and look for its successor. You open the book at a random letter and read until you meet an E. (If you have opened it at an E, you take that one.)

- (a) How often does an X follow an E in this book, and how often a Y?
- (b) How often does the trick write an X?
- (c) Why? Where have you met this before?
- (d) In which places of an English text would the trick go wrong in the same direction?
- (e) Repair the trick. One repair needs a second look at the random letter, another needs one patient reader.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) There are two E in ten letters. One is followed by X, the other by Y. So ½ each.

(b) The first E is met from eight starting points: from itself, and from the seven Y before it. The second E is met from two: from itself and from the X. So the trick writes an X in **8 of 10** cases.

(c) A random point lies more often in a long gap than in a short one. The E *at the end of a long gap* is found too often. This is the bus of lesson 14.5: whoever comes at a random time waits in the long gaps, and whoever asks pupils finds the large classes.

(d) Where a letter comes twice in a short distance, the second one is found too rarely. In SEE the second E is found only by those who happen to open the book exactly there. So the trick writes too many E after E, and too few of the letters that follow EE. The effect is small, since most gaps in English have little to do with what follows them. *But "equivalent" is a claim, and nobody had tested it.*

(e) Open the book at a random letter. Is it an E? Then take its successor. Is it not? Then do *not* read on, but open the book again. Now every E has the same chance, because each is hit directly. That throws many attempts away. (Part 8 has the name for this: rejection.) Or somebody reads the whole book once and takes one E by lot, although nobody knows beforehand how many there will be. *How that is done is the subject of Part 6.*

**Check.** The gaps before the two E are 8 and 2 letters long, the E itself counted. 8 + 2 = 10, the whole book ✓.

**Answer:** (a) ½ each. (b) 8 of 10. (c) Long gaps are hit more often. (d) At double letters. (e) Try again instead of reading on, or one pass with a fair lot.

</details>

## Part 2: Long messages are all alike

A single letter can be a surprise or not. A long message is hardly ever a surprise. Shannon states it like this. Take a source with the entropy H, and all its messages of the length N. If N is large enough, they fall into two classes: one whose total chance is as small as you like, and a remainder in which every single message has a chance p with

$$\frac{\log(1/p)}{N}\approx H$$

> … it is possible for most purposes to treat the long sequences as though there were just $$2^{HN}$$ of them, each with a probability $$2^{-HN}$$.

This is the reason why entropy counts something. His example is a source with four letters A, B, C, D with the chances ½, ¼, ⅛, ⅛. You know it, it is the weather code of [lesson 14.16](/math/probability-and-statistics/information-entropy-cross-entropy-and-divergence/). H is 7/4 bits.

**3.** Letters from this source, independent of each other.

- (a) A message has 8 letters, among them 4 A, 2 B, 1 C and 1 D. How likely is it? How many such messages are there? How likely is it that a message has exactly these numbers?
- (b) For 80 letters with 40, 20, 10 and 10 there are $$2^{131.0}$$ messages, for 800 letters $$2^{1386}$$. Divide the exponents by the number of letters. Where does it lead?
- (c) What is the most likely message with 80 letters? By how much is it more likely than a message of (b)? Why will you never see it?
- (d) Which theorem of this stage stands behind "log(1/p)/N ≈ H"? By how much does this quantity scatter for 800 letters?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The chances multiply:

$$\left(\tfrac12\right)^4\left(\tfrac14\right)^2\cdot\tfrac18\cdot\tfrac18=2^{-4-4-3-3}=2^{-14}$$

*The exponent is 8 · 7/4.* The number of orders is 8!/(4! · 2! · 1! · 1!) = 40,320/48 = 840. Together 840/16,384 = 0.051. So only one message in twenty has exactly the shares ½, ¼, ⅛, ⅛.

(b) For 8 letters log₂ 840 = 9.71, that is 1.21 per letter. Then 131.0/80 = 1.64 and 1,386/800 = 1.73. It climbs towards **1.75**, which is H. The number of messages that look as they should is about $$2^{HN}$$, and all of them are equally likely.

(c) Eighty times A, with $$2^{-80}$$. That is $$2^{60}$$ times as likely as a message of (b), with its $$2^{-140}$$. But there is only one such message, against $$2^{131}$$ others. *The most likely one is not a typical one.* Take a coin that shows heads nine times out of ten, and throw it a thousand times. The most likely single result is a thousand heads, and nobody expects to see it.

(d) Since the letters are independent, log(1/p) is the sum of the surprises of the single letters. Divided by N it is their mean, and the mean settles at H. It is **the law of large numbers** (lesson 14.10). One letter has the variance

$$\begin{aligned} & \tfrac12\cdot 0.75^2+\tfrac14\cdot 0.25^2+\tfrac14\cdot 1.25^2 \\[4pt] &\quad = 0.6875 \end{aligned}$$

so σ = 0.83, and the mean of 800 has 0.83/√800 = 0.029.

**Check.** The share of (a) in another way, one letter after the other. Exactly 4 of 8 are A: 70/256. Of the other four, 2 are B: 6/16. Of the last two, one is C and one is D: ½. Together 0.273 · 0.375 · 0.5 = 0.0513 ✓.

**Answer:** (a) $$2^{-14}$$; 840; 0.051. (b) 1.64, 1.73, towards 1.75. (c) Eighty A; $$2^{60}$$ times; it is only one. (d) The law of large numbers; 0.029.

</details>

{% include figure.html name="lab14-typical" caption="How the surprise per letter is distributed, for messages of three lengths. All three have the mean 1.75. The longer the message, the more certain is its price." %}

If only $$2^{HN}$$ messages matter, then HN digits of 0 and 1 are enough to number them. Shannon also gives a code that one can write down at once. Order the messages by their chance, the most likely first. Let P be the sum of the chances *before* a message. Write P as a binary fraction and keep m digits, where m is log(1/p) rounded up.

**4.** Four messages with the chances 0.4, 0.3, 0.2 and 0.1.

- (a) Find the four sums P, the four lengths m and the four code words.
- (b) How many digits are needed on the average? Compare with H, and with the code of Huffman, which needs 1.9.
- (c) Prove that no word is the beginning of another one.
- (d) Shannon writes that Fano's code is the same, "apart from minor differences (generally in the last digit)". Fano cuts the list into two halves that are as equal as possible, gives 0 to the first and 1 to the second, and goes on in the same way. Do it for these four. Is the difference minor?
- (e) Why does Shannon not care?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Here is the work in a table. In binary, 0.4 is 0.0110…, 0.7 is 0.1011… and 0.9 is 0.1110…

| p | log(1/p) | m | P | word |
| --- | --- | --- | --- | --- |
| 0.4 | 1.32 | 2 | 0 | 00 |
| 0.3 | 1.74 | 2 | 0.4 | 01 |
| 0.2 | 2.32 | 3 | 0.7 | 101 |
| 0.1 | 3.32 | 4 | 0.9 | 1110 |

(b) 0.4 · 2 + 0.3 · 2 + 0.2 · 3 + 0.1 · 4 = **2.4 digits**. H is 1.846. Huffman's code of 1952 is better by half a digit. *Shannon's code is easy to prove things about, and not the best.*

(c) Rounding up means m ≥ log(1/p), so $$2^{-m}\le p$$. The sum P of every later message is larger by at least p, so by at least $$2^{-m}$$. Two numbers that lie so far apart can't have the same first m binary digits. So a later word never begins with an earlier one. An earlier word is never longer than a later one, so the other direction is excluded too.

(d) 0.4 against 0.6: the first gets 0. Then 0.3 against 0.3: 10. Then 110 and 111. That needs 0.4 + 0.6 + 0.6 + 0.3 = 1.9 digits, as Huffman's. The difference is half a digit out of 2.4, more than a fifth. *For so short a list it is not minor.*

(e) Because he takes whole blocks as "messages". The rounding costs less than one digit *per block*. With blocks of N letters that is less than 1/N per letter, whatever the source. For N = 100 all these codes are within a hundredth of H.

**Check.** The budget of lesson 14.16: ¼ + ¼ + ⅛ + 1/16 = 0.69, below 1 ✓. Shannon leaves nearly a third of the budget unspent, and that is where the half digit has gone.

**Answer:** (a) 00, 01, 101, 1110. (b) 2.4 against H = 1.846. (c) Later sums are at least $$2^{-m}$$ away. (d) 0, 10, 110, 111 with 1.9; not minor here. (e) Less than 1/N per letter for blocks of N.

</details>

## Part 3: What a mistake costs

Now the line makes errors. Shannon's first example:

> Suppose there are two possible symbols 0 and 1, and we are transmitting at a rate of 1000 symbols per second with probabilities $$p_0 = p_1 = \tfrac12$$. … During transmission the noise introduces errors so that, on the average, 1 in 100 is received incorrectly (a 0 as 1, or 1 as 0). What is the rate of transmission of information?

One wants to say 990. He says no. What has to be subtracted is not the number of the errors, but what the receiver still does not know. This is the equivocation:

$$R = H(x) - H_y(x)$$

**5.** 1,000 digits per second, and one in a hundred is wrong.

- (a) Shannon drives the "990" to the extreme. What would the same way of counting say about a line that delivers pure chance? What is wrong with it?
- (b) You receive a 0. What do you believe about the digit that was sent? How many bits are still open? So what is R?
- (c) Another line is better behaved. It never swaps a digit, but one in a hundred arrives as a smudge, "?". Calculate R in the same way.
- (d) A third line swaps 99 digits of 100. What is R?
- (e) A friend sees both ends of the line and sends you a list of the places where an error happened. How many bits per second does the friend need, if the list simply gives ten numbers between 1 and 1,000? How many are enough?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) If the received digit has nothing to do with the sent one, half of them agree by chance. One would have to say "500 bits per second". But a coin at your own table does the same, without any line. *Not every right digit has told you something. You have to know which ones are right.*

(b) That a 0 was sent, with 0.99. Open are

$$\begin{aligned} & 0.99\cdot 0.0145+0.01\cdot 6.644 \\[4pt] &\quad = 0.0144+0.0664=0.081 \end{aligned}$$

bits per digit, that is 81 per second. So R = 1,000 − 81 = **919 bits per second**.

(c) If a digit arrives, nothing is open. If a smudge arrives, 1 bit is open. The mean is 0.01, so R = **990**. *Here the first impulse is right.* An error that shows itself costs one digit. An error that hides costs eight, because it makes all the others suspect too. Whoever fills in a form should leave a doubtful box empty.

(d) Again 919. You receive a 0 and believe with 0.99 that it was a 1. You turn everything round. *Somebody who always lies is as useful as somebody who always tells the truth.*

(e) Ten numbers of ten digits each (since 2¹⁰ = 1,024) are 100 bits. But 81 are enough, if the friend writes the list well. The list of errors is itself a message, with 1 for "wrong" and 0 for "right", and its entropy is 0.081 per place. This is Shannon's Theorem 10: *the equivocation is exactly what a friend would have to tell you.*

**Check.** (e) counted directly: ten places out of 1,000 can be chosen in C(1000, 10) ways, and log₂ of it is 77.8 ✓. A few bits more are needed because the number of errors is not always ten.

**Answer:** (a) 500 for a coin; it does not ask which digits are right. (b) 0.081 bits; 919 per second. (c) 990. (d) 919. (e) 100 with plain numbers, 81 with a good code.

</details>

The rate depends on what you send. Whoever sends only zeros has H(x) = 0 and transmits nothing. So Shannon looks for the best source:

$$C = \text{Max}\,\big(H(x)-H_y(x)\big)$$

That is the **capacity** of the line. In the maximum one may exchange the two ends, since both differences are what x and y have in common (lesson 14.16): H(x) − $$H_y(x)$$ = H(y) − $$H_x(y)$$. The second form is much easier, for $$H_x(y)$$ is the uncertainty that the noise makes, and that is often always the same.

**6.** A line swaps each digit with the chance p, independent of all others. Write h(p) for the entropy of the two chances p and 1 − p.

- (a) What is $$H_x(y)$$? Does it depend on what is sent?
- (b) How large can H(y) be? When does it reach that value? So what is C?
- (c) Calculate C for p = 0.01, 0.11, 0.5 and 0.9.
- (d) A source sends 0 with 0.9 and 1 with 0.1, through a line with p = 0.1. How much gets through? Compare with C.
- (e) "With p = 0.11 every second digit gets through." Correct this sentence.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Whatever was sent, the received digit is the same with 1 − p and the other one with p. So it is h(p), always.

(b) y has two values, so H(y) is at most 1. It is 1 when both are equally likely, and that is so when both are *sent* equally often. So

$$C = 1 - h(p)$$

(c) 0.919, 0.500, 0 and 0.531.

(d) A 0 arrives with 0.9 · 0.9 + 0.1 · 0.1 = 0.82. h(0.82) = 0.680 and h(0.1) = 0.469. So R = **0.211**, against C = 0.531. The source itself has only 0.469 bits per digit. *More than half of the little that it says is lost,* although nine digits of ten are right. Before you send something through a bad line, press it together. Then add redundancy of a kind that fits the noise.

(e) Of each two digits *one bit* gets through, but nobody can point to it. It is spread over all digits. Eighty-nine of a hundred digits are right, and still only fifty bits have arrived.

**Check.** p = 0.5 gives C = 0 ✓, and p and 1 − p give the same ✓, as in Problem 5 (d).

**Answer:** (a) h(p), no. (b) 1, with equal shares; C = 1 − h(p). (c) 0.919, 0.500, 0, 0.531. (d) 0.211 against 0.531. (e) One bit for every two digits, and in no particular one.

</details>

{% include figure.html name="lab14-capacity" caption="The capacity of the line, over the chance p of an error. The dashed line is the share of the right digits. It is far too generous, and on the right side it is far too severe." %}

What if the signs are not equally good? Shannon takes three. The first is never disturbed. The second and the third are swapped with each other with the chance q = 1 − p. How often should one use each of them?

**7.** Let P be the share of the first sign and Q the share of each of the others, so P + 2Q = 1. Write α for h(p).

- (a) Show that R = P · log(1/P) + 2Q · log(1/Q) − 2Qα.
- (b) Find the best P and Q with the price of a limit (lesson 13.8). Read the condition aloud: what must be equal?
- (c) Shannon's result is P = β/(β + 2), Q = 1/(β + 2) and C = log((β + 2)/β), with $$\beta=2^\alpha$$. Get it from (b).
- (d) Test p = 1 and p = ½ without any calculation.
- (e) For p = 0.9 calculate P, Q and C. What do you lose if you use all three signs equally often? What if you never use the third one?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) H(x) has one term for the first sign and two equal ones for the others. Something is open only if a second or third sign has arrived. That happens with 2Q, and then α is open.

(b) Take the derivative of R − λ(P + 2Q). (The derivative of P · log(1/P) is log(1/P) − log e, and the same constant appears everywhere, so it goes into λ.)

$$\begin{aligned} & \log\frac1P = \lambda' \\[4pt] & \log\frac1Q - \alpha = \lambda' \end{aligned}$$

*The surprise of a sign, minus the confusion that it brings, must be the same for all signs.* If one sign brought more, one would use it more often, and its surprise would fall. It is the same as with lamps on a budget: in the best mix the next euro brings the same everywhere.

(c) log(1/Q) = log(1/P) + α means P = βQ. With βQ + 2Q = 1 follow both shares. And R is the mean of "surprise minus confusion", which is the same for all signs. So C = log(1/P) = log((β + 2)/β).

(d) p = 1: nothing is swapped, α = 0, β = 1, and C = log 3. Right. p = ½: the second and the third sign can't be told apart. They are one sign, and C = log 2. With α = 1 and β = 2 the formula gives log(4/2) ✓.

(e) α = h(0.9) = 0.469 and β = 1.384. P = 1.384/3.384 = **0.409**, Q = **0.295**, C = log₂(3.384/1.384) = **1.290 bits**. With equal shares R = 1.585 − ⅔ · 0.469 = 1.272. That is only one and a half per cent less. Without the third sign R = 1. *Near the top the hill is flat* (lesson 9.11). A sign that is swapped once in ten times is still worth using.

**Check.** 0.409 + 2 · 0.295 = 0.999, which is 1 up to rounding ✓. And P · log(1/P) + 2Q · log(1/Q) − 2Qα = 0.528 + 1.039 − 0.277 = 1.290 ✓.

**Answer:** (a) Only the last two signs leave α open. (b) Surprise minus confusion is equal. (c) P = βQ. (d) log 3 and log 2. (e) 0.409, 0.295, 1.290 bits; 1.272 with equal shares, 1 without the third.

</details>

## Part 4: Repeat, or think

How do you make a bad line reliable? The first idea is to say everything several times and to take a vote. Shannon describes what one would expect:

> One would expect, however, that to make this probability of errors approach zero, the redundancy of the encoding must increase indefinitely, and the rate of transmission therefore approach zero. This is by no means true.

**8.** A line swaps each digit with the chance p, independently.

- (a) Each digit is sent three times, and the majority decides. How likely is a wrong digit for p = 0.1? For p = 0.01? How much is sent per digit of the line?
- (b) The same with five and with seven repetitions, for p = 0.01.
- (c) You want at most one error in a million. How many repetitions do you need, and what is left of the rate?
- (d) A message has 1,000 bits. How likely is it that it arrives completely right with three repetitions, for p = 0.01?
- (e) Compare the rate of (c) with C.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Two or three of the copies must be wrong: 3p²(1 − p) + p³. For 0.1 that is 0.027 + 0.001 = **0.028**, for 0.01 it is **0.000298**. The rate is ⅓.

(b) Five: at least three wrong, 10p³(1 − p)² + … = 0.0000099. Seven: 35p⁴ + … = 0.00000034.

(c) Five are not enough, they leave ten in a million. **Seven**, with the rate 1/7 = 0.14.

(d) $$(1-0.000298)^{1000}$$ = **0.742**. So one message in four still has an error somewhere. *The error per digit is not the error per message.*

(e) C = 0.919. The repetition gets only 0.14 through, and for each further zero after the point it needs more copies, so the rate falls further. If that were the best one can do, "capacity" would be an empty word. Each repeated digit protects only one digit. That is the waste.

**Check.** (a) for p = ½: 3/8 + 1/8 = ½. A vote among three coins is a coin ✓.

**Answer:** (a) 0.028 and 0.000298; ⅓. (b) 0.0000099 and 0.00000034. (c) Seven; 0.14. (d) 0.742. (e) 0.919 would be possible.

</details>

Better codes were just being found. At the very end of the part about noise Shannon shows one that was "found by a method due to R. Hamming". You know it. It is the code with seven positions of [Paper Lab 5](/math/advanced-algebra/paper-lab/), four digits of message and three checks, and it appeared here two years before Hamming's own paper.

{% include figure.html name="lab14-seven" caption="The code of Lab 5 in another picture. Positions 3, 5, 6 and 7 carry the message. Positions 4, 2 and 1 make the number of ones even in each of the three circles. If one digit is swapped, the circles that complain give it away." %}

In Lab 5 you repaired symbols with it. Now you can ask the question that could not be asked then: *how good is it?*

**9.** Hamming's codes have n positions, and k of them are checks, with n = 2ᵏ − 1. They repair any single error in a block. If two digits are wrong, the block is damaged.

- (a) Shannon invents a noise that suits the code: a block of seven has no error or exactly one, and these eight cases are equally likely. Calculate C per digit. Does the code reach it?
- (b) Now a real line, on which each digit is swapped with p = 0.01, independently. How likely is it that a block of seven is damaged? What is the rate? Compare with three repetitions, for four bits of message.
- (c) The same for the blocks with 31 positions and 5 checks.
- (d) The block with 127 positions has 7 checks, so its rate is 120/127 = 0.945. That is *more* than C = 0.919. Does it break Shannon's theorem?
- (e) What do you learn from the row of these codes?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Eight equal cases are 3 bits that the noise leaves open per block. So C = (7 − 3)/7 = **4/7**. The code sends 4 bits in 7 digits. *It reaches the capacity exactly, and without a single error.* In Lab 5 that was the count 16 · 8 = 128 = 2⁷, with nothing left over.

(b) Two or more errors: 1 − 0.99⁷ − 7 · 0.01 · 0.99⁶ = **0.0020**, at the rate 0.571. Three repetitions damage four bits with 4 · 0.000298 = 0.0012, at the rate 0.333. So the code is nearly twice as fast, and somewhat less safe.

(c) 26 bits in 31 digits: rate 0.839. The block is damaged with 1 − 0.99³¹ − 31 · 0.01 · 0.99³⁰ = **0.038**. That is faster again, and much worse.

(d) No. The block is damaged with 1 − 0.279 − 0.358 = **0.36**. The theorem forbids a rate above C *with few errors*. It even says how much must stay open: 120 − 127 · 0.919 = 3.3 bits per block, whatever the receiver does. Many bits are sent, and nobody knows how many of them one may believe.

(e) A code that repairs one error suits blocks in which more than one error is the exception. In longer blocks there are more errors, and one repair is not enough. *Longer blocks need codes that repair many errors, in just the numbers that the noise will bring.* With such codes the long block is no longer a danger. It is the help, because in a long block one knows quite exactly how many errors there will be.

**Check.** (d) 0.99¹²⁷ = 0.279 and 127 · 0.01 · 0.99¹²⁶ = 0.358 ✓.

**Answer:** (a) 4/7, reached. (b) 0.0020 at 0.571, against 0.0012 at 0.333. (c) 0.038 at 0.839. (d) No, 36 blocks of 100 are damaged; at least 3.3 bits stay open. (e) Long blocks need many repairs.

</details>

## Part 5: A code drawn by lot

Now the great theorem. Take a line whose noise has no memory: what it does to one sign, or to one block, says nothing about the next. On *every* such line, with the capacity C, one can send at every rate below C, with as few errors as one likes. The rate need not go to zero. And above C it is impossible.

> Nature takes payment by requiring just that much uncertainty, so that we are not actually getting any more than C through correctly.

How does one prove that a good code exists, when nobody can write one down? Shannon's idea is one of the boldest in this course. *Draw the code by lot, and calculate how good it is on the average.* If the average is good, there must be at least one that is good.

Here is the calculation with numbers. The line swaps one digit in a hundred. A block has T = 1,000 digits. The code is a list of $$2^{TR}$$ words of 1,000 digits, and every digit of the list is thrown with a coin. Sender and receiver both have the list. When a word arrives, the receiver looks for a word of the list that differs from it in at most 20 places.

**10.** Two things can go wrong.

- (a) The noise swaps more than 20 digits. How likely is that, roughly? Use the Poisson distribution with the mean 10, or the bell.
- (b) A *wrong* word of the list lies within 20 places of what has arrived. There are $$2^{138.0}$$ words with 1,000 digits that differ from the received one in at most 20 places. How likely is it that one particular wrong word, thrown with a coin, is among them?
- (c) The list has $$2^{850}$$ words, so R = 0.85. Give a bound for the chance that any wrong word is among them.
- (d) So how likely is it that a block of 850 bits arrives wrong? What would three repetitions do with these 850 bits, and at which rate?
- (e) With T = 10,000 one may allow 130 errors (more than 130 come with the chance 0.0016, as rarely as more than 20 came before), and $$2^{996}$$ words are near. How large may R be now? Why does R come closer and closer to C = 0.919?
- (f) Why does nobody build it like this?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) σ = √(1,000 · 0.01 · 0.99) = 3.1. With the half step, 20.5 is 3.34 σ above the mean, and the bell says 0.0004. The exact value is **0.0015**. (So far out the lopsided Poisson hill is the better picture, and it gives 0.0016.)

(b) All $$2^{1000}$$ words are equally likely for it. So the chance is $$2^{138.0-1000}=2^{-862}$$.

(c) The chance for "at least one" is at most the sum (the union bound, lesson 14.1):

$$2^{850}\cdot 2^{-862}=2^{-12}=0.00024$$

*There are unimaginably many wrong words, and still so much more room.*

(d) At most 0.0015 + 0.0002 = **0.0017**, less than two blocks in a thousand, at the rate 0.85. Three repetitions with the rate 0.33 leave the 850 bits completely right only with $$(1-0.000298)^{850}$$ = 0.776. So 22 blocks in a hundred are damaged. *The drawn code is two and a half times as fast and more than a hundred times as reliable.*

(e) R · 10,000 + 996 has to stay below 10,000 by a few digits, 12 for example. So R = 0.899. The longer the block, the closer the number of errors stays to its mean, in shares. (Again the law of large numbers.) So one may allow fewer and fewer above 1 per cent, and the number of near words approaches $$2^{T\cdot h(0.01)}=2^{0.081\,T}$$. What is left is R < 1 − 0.081 = C.

(f) The list has $$2^{850}$$ words, a number with 256 digits. Nobody can store it or look through it. *The proof shows that there is treasure on the island, and gives no map.* Shannon says so himself: following the proof "is generally impractical".

{% include figure.html name="lab14-trade" caption="What becomes of a message of 1,000 bits when one digit in a hundred is swapped. To the right the codes are faster, downwards they are safer. The dashed line is the capacity." %}

**Check.** (b) with small numbers: the words that differ from a given word of 7 digits in at most one place are 1 + 7 = 8 = 2³, out of 2⁷. So a coin word is among them with $$2^{-4}$$. That is the count of Lab 5 ✓.

**Answer:** (a) 0.0015. (b) $$2^{-862}$$. (c) At most $$2^{-12}$$ = 0.00024. (d) 0.0017 at rate 0.85; repetition 0.22 at rate 0.33. (e) 0.899; the number of errors is known better and better. (f) The list can't be stored.

</details>

**11.** Read closely.

- (a) "The average over all codes is below ε, so there must exist at least one code below ε." Why?
- (b) Shannon adds that almost all codes are good: "a fraction of at most √ε can be more than √ε below the maximum". Which bound of lesson 14.9 is that? If the average is 0.0017, how many codes can be worse than 0.017?
- (c) If almost every code is good, why did people search for a good one for nearly fifty years?
- (d) Theorem 12 says: let N(T, q) be the largest number of signals of the length T for which a wrong interpretation has at most the chance q. Then log N(T, q)/T goes to C, for *every* q except 0 and 1, so also for q = 0.9. What Shannon proves is another thing: above C something must stay open, at least H − C. Suppose somebody is content with q = ½. The proven part then only says that R(1 − q) can't be larger than C. Which rate does that allow for our line?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) If all of them were at ε or above, the average would be so too. *A mean always has somebody at or below it.*

(b) It is **Markov's bound**: of numbers that are not negative with the mean 0.0017, at most a tenth can be ten times as large. So at most one code in ten is worse than 0.017.

(c) Because "good" is not enough. A drawn code has no order in it, and so there is nothing that would help the receiver to find the right word faster than by looking through the whole list. A code with order is easy to read, and for a long time all codes with order stayed far below C. *It is easy to find hay in a haystack and hard to describe a single straw.* Codes that come close and can be read in reasonable time have been known since the nineties. They mix a little order with a lot of chance.

(d) First, where does R(1 − q) come from? If a block has been read rightly, nothing is open. If it has been read wrongly, at most all its bits are open, R for each digit. So on the average at most q · R is open. (And one bit for the whole block, whether it is right. In a long block that is nothing.) The proven part demands that at least R − C is open. So R − C ≤ qR, and that is R(1 − q) ≤ C.

That allows R up to C/(1 − q) = 0.919/0.5 = 1.84. That is more than one bit per digit, which is absurd. So the proven part does not give Theorem 12. That the chance of success falls to zero for every rate above C, is much stronger. *It is true, and Jacob Wolfowitz proved it in 1957.* When an author writes "in other words", look whether they really are only other words.

**Check.** (b) with an extreme case: one code in ten with 0.017 and nine in ten with 0 have the mean 0.0017 ✓. The bound can be reached.

**Answer:** (a) Not all can lie above their mean. (b) Markov; at most one in ten. (c) They can't be read; only an order helps the receiver. (d) 1.84, so Theorem 12 is not proven there.

</details>

## Part 6: Ten names out of the stream

A new paper, and a completely different scene. Records go by on a magnetic tape. You want n of them, a fair sample. How many there are altogether, nobody can tell you. You could let the tape run through twice, once for counting. But often there is no second time.

Vitter first describes a method of Alan Waterman, "Algorithm R". The first n records go into a **reservoir**. Then:

> The (t + 1)st record has a n/(t + 1) chance of being in a random sample of size n of the first t + 1 records, and so it is made a candidate with probability n/(t + 1). The candidate it replaces is chosen randomly from the n candidates. It is easy to see that the resulting set of n candidates forms a random sample of the first t + 1 records.

"It is easy to see" is an invitation. Let us see it.

**12.** A reservoir with n places.

- (a) Suppose that after t records each of them sits in the reservoir with the chance n/t. Show that after the next step each of the t + 1 records does so with n/(t + 1).
- (b) A fair sample needs more. *Every group of n records* must be equally likely. Prove that too, by the same kind of step.
- (c) Do it by hand for n = 2 and four records. The third is taken with ⅔, the fourth with ½. How likely is each of the six pairs?
- (d) One person at the tape says: "I take every hundredth record. Then everybody has the chance 1/100 too." Which demand is kept, and which is broken? Give a case where it matters.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The new one: n/(t + 1), by the rule. An old one must have been in, and it must stay. It is thrown out if the new one is taken *and* meets just this place, with n/(t + 1) · 1/n = 1/(t + 1). So

$$\frac nt\cdot\left(1-\frac1{t+1}\right)=\frac nt\cdot\frac{t}{t+1}=\frac{n}{t+1}$$

(b) Before the step each group has the chance 1/C(t, n). Take a group *without* the new record. It must have been there already, and the new one must be left out:

$$\frac{1}{C(t,n)}\cdot\frac{t+1-n}{t+1}=\frac{1}{C(t+1,n)}$$

Now a group *with* the new record. Before, there was somebody else in its place, and for that there are t + 1 − n possibilities. The new one must be taken, and must hit the right place:

$$\frac{t+1-n}{C(t,n)}\cdot\frac{n}{t+1}\cdot\frac1n$$

This is the same number. *So all groups are equally likely again.* With the start "after n records there is one group" this is a proof by induction (lesson 5.5).

(c) After three records the pairs 12, 13 and 23 have ⅓ each. The fourth is left out with ½, so these three keep ⅙ each. With ½ it comes in, and it replaces one of the two. 14 arises from 12 or 13, each with ⅓ · ½ · ½ = 1/12, together ⅙. The same for 24 and 34. **Each pair has ⅙.**

(d) Each record has the same chance, if the start is drawn by lot. But two neighbours are never in the sample together. *The first demand is kept, the second broken.* If the records are measurements, one per minute, every hundredth can fall together with a machine that switches on every hundred minutes. The sample then shows only good minutes or only bad ones.

**Check.** (a) for the first step, t = n: an old record has n/n · n/(n + 1) = n/(n + 1), the same as the new one ✓.

**Answer:** (a) n/t · t/(t + 1). (b) Both kinds of groups get 1/C(t + 1, n). (c) ⅙ each. (d) Equal chances for each one, but not for groups; it goes wrong when the stream has a rhythm.

</details>

**13.** Four other proposals for a fair sample from a stream. Which ones are fair? Where one is not, say who has the advantage.

- (a) One place. Each new record replaces the old one with ½.
- (b) Each record gets a random number between 0 and 1. The ten records with the largest numbers are kept.
- (c) n = 10. The new record is always taken, and it replaces a random one of the ten.
- (d) Two people listen to two streams. One has kept 10 out of 1,000, the other 10 out of 9,000. They want ten names from all 10,000 and take five from each.
- (e) Repair (d).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Not fair. The last record has ½, the one before it ¼, and the first one next to nothing. *A short memory.* Sometimes one wants just that, a sample of what has happened recently. But one must know that one has it.

(b) **Fair.** No record is treated differently from any other, so all groups are equally likely. No calculation is needed. One has to remember only the ten largest numbers so far. Record t + 1 gets in if its number is among the ten largest of t + 1, and that has the chance 10/(t + 1). *Seen from outside it is the same method.*

(c) Not fair, for the same reason as (a). A record that is k places back is still there with 0.9ᵏ. After fifty further records that is half a per cent.

(d) Not fair. Someone from the small stream has the chance 5/1,000, someone from the large one 5/9,000. That is nine times as much.

(e) The number that comes from the small stream has to be drawn too. On the average it is 1, not 5. With the ten and ten that they already have, it goes like this: take 1,000 red and 9,000 white tickets, draw ten of them, and count the red ones. So many names come by lot from the small stream's ten, and the rest from the other ten. If one can plan ahead, the simplest way is (b): both people write down the random number of each record that they keep. Then they put the twenty together and take the ten largest. It works with any number of listeners, and nobody has to know how long anybody's stream was. *Large databases do it like this.*

**Check.** (c) 0.9⁵⁰ = 0.0052 ✓.

**Answer:** (a) No, the last ones win. (b) Yes. (c) No, the last ones win. (d) No, nine times as much for the small stream. (e) Merge by the random numbers.

</details>

## Part 7: The stream gets quiet

The reservoir is restless at first and calm later on. This is worth a closer look, because it is where the time can be saved.

{% include figure.html name="lab14-reservoir" caption="A reservoir with three places and 60 records. The arcs jump over the records that are left out. Below, one row for each place: who sits there, and for how long." %}

**14.** A reservoir with n = 10 places, and N records altogether.

- (a) How many records are taken on the average *after* the first ten, up to the millionth?
- (b) Then a second million goes by. How many more are taken?
- (c) Could a cleverer method manage with fewer? It does not know when the tape ends.
- (d) Vitter's Table I says that Algorithm R needs N − n random numbers, and his Algorithm X about 2n ln(N/n). Compare for N = 1,000,000. Where does the 2 come from?
- (e) How likely is it that in the second half of a long tape nothing changes at all? For n = 10, and for n = 1?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Record number k is taken with 10/k. Averages add, whether the events are independent or not (lesson 14.4):

$$\begin{aligned} & 10\left(\tfrac1{11}+\tfrac1{12}+\dots+\tfrac1{1{,}000{,}000}\right) \\[4pt] &\quad \approx 10\,\ln\frac{1{,}000{,}000}{10}=115 \end{aligned}$$

**115 out of a million.** (The sum is 114.6, lesson 10.13.)

(b) 10 · ln 2 = **7**. Every doubling of the tape brings only seven new names.

(c) No. The tape can end at any moment, and at that moment a fair sample must be at hand. So the last record that has gone by must be in it with n/t, at *every* t. A method that takes it more rarely is caught by the first tape that ends just there. *So 115 is not only what this method needs. It is the least that any method needs.*

(d) 999,990 against 2 · 115 = **230**. If a record is left out, nothing happens. Algorithm X does not ask at each record "you or not?". It draws once *how many are left out*, and once in which place the next one goes. That makes two numbers for each record that is taken.

(e) A record k in the second half is left out with 1 − n/k. For n = 1 the product shrinks to t/(2t) = **½**. For n = 10 each factor 1 − 10/k is nearly (1 − 1/k)¹⁰, because k is large. So the product is about ½¹⁰ = **0.001**.

**Check.** (e) with (b): on the average 6.9 changes, and the Poisson chance for none is $$e^{-6.9}$$ = 0.001 ✓.

**Answer:** (a) 115. (b) 7. (c) No; the last record always needs the chance n/t. (d) 999,990 against 230; one for the jump and one for the place. (e) 0.001 and ½.

</details>

So everything depends on the jump S, the number of records that are left out before the next one is taken. S is at least s exactly if the next s records are *all* left out, and record t + i is left out with the chance 1 − n/(t + i). So after t records:

$$P(S\ge s)=\left(1-\frac{n}{t+1}\right)\cdots\left(1-\frac{n}{t+s}\right)$$

$$E(S)=\frac{t-n+1}{n-1}\tag{3.3}$$

**15.** Get to know the jump.

- (a) Show that for n = 1 the product is t/(t + s). After ten records: how likely is it that at least 10 are left out? At least 90? At least 990?
- (b) What is E(S) for n = 1? Add up the chances of (a). And what does (3.3) say?
- (c) Prove (3.3) for n = 2.
- (d) Vitter concludes that Algorithm X, which counts through each jump step by step, "should not be used" for n = 1. But all jumps together can't be longer than the tape. So where is the danger?
- (e) About (3.3) he says: "The standard deviation of S is approximately equal to expected(S), but slightly greater." One can calculate that for large t the ratio of the two is √(n/(n − 2)). For which n is his sentence right?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1 − 1/(t + i) = (t + i − 1)/(t + i). In the product each denominator cancels against the next numerator, and t/(t + s) is left. For t = 10: 10/20 = **½**, 10/100 = **0.1**, 10/1,000 = **0.01**.

(b) The mean is the sum of the tails (lesson 14.4):

$$\frac{10}{11}+\frac{10}{12}+\frac{10}{13}+\dots$$

That is ten times the harmonic series without its beginning. It has no limit. (3.3) has a zero in the denominator and says the same. *The jump is always finite, and its mean is infinite.* You know such a thing from the game of Saint Petersburg.

(c) For n = 2 the tail is t(t − 1)/((t + s)(t + s − 1)). By partial fractions (lesson 5.11) that is

$$t(t-1)\left(\frac{1}{t+s-1}-\frac{1}{t+s}\right)$$

Added up from s = 1 on, everything cancels but the first part, 1/t. So E(S) = t − 1, and (3.3) says (t − 1)/1 ✓.

(d) In the *last* jump. The program does not know that the tape has ended. It first counts the whole jump to its end, and only then does it notice that nothing is there any more. With n = 1 this last jump has an infinite mean. *One quite ordinary run in a hundred counts a hundred times as far as the tape is long.* Even for n = 10 the last jump reaches (N − 9)/9 beyond the end on the average, 11 per cent of the tape.

(e) n = 100: 1.01. n = 10: 1.12. n = 3: 1.73. **n = 2: infinite.** The sentence is right for large samples, and for them it was meant. For small ones the jump scatters far more than its mean. *"Slightly" is a word that needs a number.*

**Check.** (d) in numbers, for a tape of length N and n = 1: the last jump, seen from the end, is at least 99N long with N/(N + 99N) = 0.01 ✓.

**Answer:** (a) ½, 0.1, 0.01. (b) Infinite, both ways. (c) The sum telescopes to t − 1. (d) The last jump runs beyond the end. (e) For large n: 1.01 at 100, 1.12 at 10, 1.73 at 3, infinite at 2.

</details>

## Part 8: Drawing a jump

How do you draw a jump with exactly this distribution? Algorithm X takes one random number V and goes through s = 0, 1, 2, … until P(S > s) is at most V. For n = 3 and t = 10 these chances are

| s | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| P(S > s) | 0.727 | 0.545 | 0.420 | 0.330 |

| s | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- |
| P(S > s) | 0.264 | 0.214 | 0.176 | 0.147 |

**16.** Let us be the computer.

- (a) Calculate the first two numbers of the table. Then draw four jumps, with V = 0.62, 0.15, 0.90 and 0.30.
- (b) Why do these jumps have the right distribution?
- (c) Late on the tape the jumps have thousands of steps. Vitter's Algorithm Z guesses first: t($$V^{-1/n}$$ − 1), without the decimals. Do it for the same four V. How often is it the same?
- (d) A guess with a slightly wrong distribution has to be corrected. How does he do it? The guess is only accepted if a second random number allows it, and this happens in a share (t + 1 − n)/(t + 1) of all cases. How large is this share for t = 10, and for t = 66?
- (e) He uses the fast way only after 22n records. Why not from the beginning?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) S > 0 means that record 11 is left out: 1 − 3/11 = 0.727. S > 1 needs record 12 too: 0.727 · (1 − 3/12) = 0.545.

V = 0.62: 0.727 is too large, 0.545 is not, so S = **1**. V = 0.15: only 0.147 is small enough, S = **7**. V = 0.90: S = **0** at once. V = 0.30: S = **4**.

(b) S comes out larger than s exactly when V is smaller than P(S > s). A number between 0 and 1 does that with just this chance. It is the trick of lesson 14.6, with a staircase instead of a curve.

(c) $$0.62^{-1/3}$$ = 1.173, so 1.7 and **1**. $$0.15^{-1/3}$$ = 1.882, so 8.8 and **8**. $$0.90^{-1/3}$$ = 1.036, so 0.4 and **0**. $$0.30^{-1/3}$$ = 1.494, so 4.9 and **4**. Three of four are the same. Where does the guess come from? For n = 1 the chance of a jump of at least s was t/(t + s), by Problem 15 (a). For n places it is nearly the nth power of that, as long as t is much larger than n. Set (t/(t + s))ⁿ equal to V and solve for s: that is his formula. *And it takes the same time for a jump of 4 as for a jump of 4,000.*

(d) This is **rejection**. Draw the true distribution, and over it a curve that is easy to draw from and nowhere lower. Throw a point at random under the easy curve. Does it also lie under the true one? Keep it. Else throw again. What is kept has the true distribution, since every point under the true curve had the same chance. (The honest version of Shannon's book trick in Problem 2 did just that.) Accepted are 8/11 = **0.73** for t = 10 and 64/67 = **0.96** for t = 66. Later nearly every guess is good.

(e) At first the jumps are short, and counting two or three steps is quicker than powers and second throws. And many guesses would be thrown away. The number 22 comes from trying it out on his machine, not from the theory. He says so.

**Check.** E(S) = (10 − 3 + 1)/2 = 4 by (3.3). The four jumps 1, 7, 0, 4 have the mean 3 ✓. It could be so.

**Answer:** (a) 0.727, 0.545; 1, 7, 0, 4. (b) S > s exactly if V < P(S > s). (c) 1, 8, 0, 4; three times. (d) Rejection; 0.73 and 0.96. (e) Short jumps are counted faster.

</details>

At the end Vitter takes a stopwatch to them. The machine is a VAX 11/780, and the times are in seconds. For Algorithm Z he gives a formula, "obtained using least squares curve fitting": 950n · ln(N/n) − 1,250n, in millionths of a second. For R it is 160N, for X it is 40N.

| N = 10⁷ | R | X | Z |
| --- | --- | --- | --- |
| n = 10² | 1590 | 356 | 1 |
| n = 10³ | 1553 | 371 | 8 |
| n = 10⁴ | 1560 | 387 | 55 |
| n = 10⁵ | 1604 | 500 | 303 |

**17.** Read the table closely.

- (a) Calculate the column of Z with his formula.
- (b) Use the formula for N = 1,000,000 and n = 500,000. What do you say?
- (c) Z needs about 3n ln(N/n) random numbers, and X only 2n ln(N/n). Why is Z faster all the same?
- (d) In the text about this example stands: "The corresponding CPU times for this example are 1590 seconds (Algorithm R), 356 seconds (Algorithm X), and 1 second (Algorithm R)." And in the summary: "All reservoir algorithms require Ω(n(1 + log(N/t))) time." One letter is wrong in each sentence. Which one, and how do you notice without knowing the subject?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) n = 100: ln 100,000 = 11.51, and 950 · 100 · 11.51 − 125,000 = 968,000 millionths, **1.0 second**. n = 1,000: ln 10,000 = 9.21, **7.5**. n = 10,000: ln 1,000 = 6.91, **53**. n = 100,000: ln 100 = 4.61, **312**. The table has 1, 8, 55 and 303. A good fit.

(b) ln 2 = 0.693, and 950 · 0.693 − 1,250 = −592 for each n. That gives **−296 seconds**. The program would be finished five minutes before it starts. The formula is a fit to the cases that he has measured, and there N/n was at least 10. *A fit knows nothing outside its data* (lesson 14.14).

(c) A random number is not the expensive part. X counts through every record that is left out, all ten million of them. Z jumps. *Count what the program really does most often,* and not what is easy to count.

(d) Algorithm **R** can't need 1,590 seconds and 1 second for the same thing. The table and the order R, X, Z say that the last one is Z. In the second sentence t is a number that changes while the tape runs, so it can't stand in a statement about the whole tape. It must be **n**, as everywhere else in the paper. *Ask of every letter: is it fixed at this place, or does it still move?*

**Check.** (a) for the smaller file, N = 10⁶ and n = 10⁴: 950 · 10,000 · 4.605 − 12,500,000 = 31.2 million, 31 seconds. His table says 31 ✓.

**Answer:** (a) 1.0, 7.5, 53, 312. (b) −296 seconds; far outside the data. (c) X counts each record, Z jumps. (d) The second R should be Z, the t should be n.

</details>

## Part 9: The yardstick is made of rubber

Student works at a brewery. He has four samples of malt, or six plots of barley, seldom more. The rule of his day says: the mean lies within so many s/√n of the truth, and the bell gives the odds. The s comes from the same few measurements. And there he stops.

> But, as we decrease the number of experiments, the value of the standard deviation found from the sample of experiments becomes itself subject to an increasing error, until judgments reached in this way may become altogether misleading.

You measure the error of the mean with a yardstick, and the yardstick is made of rubber. *How much does s itself scatter?* Remember that he divides by n.

**18.** Start with the smallest case, two measurements $$x_1$$ and $$x_2$$ from a bell with the variance μ₂.

- (a) Show that s is half the distance of the two. What is the mean of s²? Compare with his formula for n measurements, μ₂(n − 1)/n.
- (b) He finds the mean of s⁴ to be μ₂²(n − 1)(n + 1)/n², and that of s⁶ to be μ₂³(n − 1)(n + 1)(n + 3)/n³. ("In a similar tedious way", he says.) Test both for n = 2. For a number D from a bell with the mean 0 and the variance V, the mean of D⁴ is 3V² and that of D⁶ is 15V³. Here D is the difference of the two measurements.
- (c) From the first two follows: s² scatters by the share √(2/(n − 1)) of its mean. Calculate it for n = 4, 10 and 100.
- (d) How likely is it, for n = 2, that s is less than a tenth of σ?
- (e) After four such means Student sees a rule. "I have not seen my way to a general proof," he writes. He knows a curve that has the same four means, and goes on: "although we have no actual proof we shall assume it to do so in what follows." What is missing? What speaks for him?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The mean lies in the middle. Both measurements are $$\lvert x_1-x_2\rvert/2$$ away from it, and so that is s. The difference D has the variance V = 2μ₂, so the mean of s² = D²/4 is μ₂/2. His formula gives (2 − 1)/2 = ½ ✓. *On the average s² is only half as large as it should be.*

(b) s⁴ = D⁴/16 has the mean 3 · 4μ₂²/16 = ¾μ₂², and the formula says 1 · 3/4 ✓. s⁶ = D⁶/64 has the mean 15 · 8μ₂³/64 = 15/8 · μ₂³, and the formula says 1 · 3 · 5/8 ✓.

(c) √(2/3) = **0.82**, √(2/9) = **0.47**, √(2/99) = **0.14**. With four measurements the standard deviation of s² is four fifths of its mean. *An error of that size is nothing unusual:* about one sample in four has a larger one.

(d) s < σ/10 means that D is smaller than 0.2σ in size, and D has the standard deviation 1.414σ. So it is the chance to lie within 0.141 standard deviations: **0.11**. *Once in nine pairs the yardstick has shrunk to less than a tenth.*

(e) That two distributions agree in four means does not make them equal. A coin with +1 and −1 has the same mean and the same variance as a bell, and it looks different. What is missing is the proof that *all* such means agree and that this is enough. For him speak the smallest case, which you have just tested, and the 750 samples of Part 12. *He says openly that it is a guess, he builds on it, and he tests the result on real measurements.* The guess was right. Ronald Fisher proved it a few years later. (Friedrich Helmert had already published a proof in Germany in 1876, and Student did not know it.)

**Check.** (c) for n = 2: √2 = 1.41. The mean of s⁴ is ¾, the square of the mean of s² is ¼, the variance is ½, and √½ divided by ½ is 1.41 ✓.

**Answer:** (a) μ₂/2, as the formula says. (b) ¾ and 15/8, both right. (c) 0.82, 0.47, 0.14. (d) 0.11. (e) Four means do not fix a curve; he says so and tests it.

</details>

For the next step he needs to know how the error u of the mean (later he calls it x) and the yardstick s belong together. In his list of contents it says: "There is shown to be no kind of correlation between the mean and the standard deviation of such a sample." In the text he shows that the squares u² and s² are not *correlated*. Then he multiplies the chances for u and for s, as if the two were *independent*. Is that the same?

**19.** Here is a population that is no bell. It has only the values −1, 0 and 1, with the chances ⅙, ⅔ and ⅙. Take samples of two. The true mean is 0, so u = ($$x_1+x_2$$)/2.

- (a) Make a table of the cases: both zero, one zero and one not, both equal and not zero, one of each sign. Give the chance, u² and s².
- (b) Calculate the means of u², s² and u²s². Are u² and s² correlated?
- (c) Are they independent? What happens to z = u/s?
- (d) From his calculation follows that the covariance of u² and s² is (μ₄ − 3μ₂²)(n − 1)/n³, where μ₄ is the mean of the fourth power. Which populations pass this test? Why is that not enough?
- (e) For a real bell the step is right. Show it for n = 2, by turning the picture (lesson 14.8).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) s is half the distance.

| case | chance | u² | s² |
| --- | --- | --- | --- |
| 0, 0 | 4/9 | 0 | 0 |
| 0, ±1 | 4/9 | ¼ | ¼ |
| equal | 1/18 | 1 | 0 |
| opposite | 1/18 | 0 | 1 |

(b) u²: 4/9 · ¼ + 1/18 = 1/9 + 1/18 = ⅙. s²: the same, ⅙. The product: only the second row counts, 4/9 · 1/16 = 1/36. And ⅙ · ⅙ = 1/36. **The covariance is exactly 0.**

(c) No. If s² = 1, then u is certainly 0. If s² = ¼, then u is certainly not 0. *Zero correlation, and one can hardly be more dependent.* For z this is a disaster. In one sample of 18 both values are 1 or both are −1, so s is 0 and z is infinite. In eight of 18 both are 0, and z = 0/0 has no value at all.

(d) All with μ₄ = 3μ₂². The bell is one of them, and this population is another: μ₂ = ⅓, μ₄ = ⅓, and 3 · 1/9 = ⅓. *The test looks at one single number, and independence is a statement about everything.*

(e) The pair ($$x_1$$, $$x_2$$) is a point of a round hill. A round hill stays the same when it is turned. Turn it by 45°. The new coordinates are ($$x_1+x_2$$)/√2 and ($$x_1-x_2$$)/√2, and since the hill still is round, they are independent bells. The first one is √2 · u, the second one in size √2 · s. *Only the bell has this symmetry.* So the step is right for Student's population, and it is right for a reason that he does not give.

**Check.** The chances: 4/9 + 4/9 + 1/18 + 1/18 = 1 ✓.

**Answer:** (a) See the table. (b) ⅙, ⅙, 1/36; not correlated. (c) Not independent; infinite in one of 18. (d) μ₄ = 3μ₂², one condition only. (e) A round hill can be turned.

</details>

## Part 10: An angle instead of a hill

Student now has the hill of u and the hill of s, and for z = u/s he has to integrate over both. It takes him pages. At the end stands a curve in which σ no longer occurs, and that is the point of the whole paper: *the unknown σ has cancelled out.* Then he notices that everything becomes simple with an angle: z = tan θ. Where does an angle come from?

You have seen the reason in [lesson 14.12](/math/probability-and-statistics/confidence-intervals-and-error-bars/). Take the n errors of a sample as an arrow in a space with n axes. For independent bells the hill is round, so *every direction is equally likely.* The part of the arrow along the line of equal values is √n · u. The part across it is √n · s. The quotient of the two depends on the direction alone.

{% include figure.html name="lab14-angle" caption="Left: two errors as an arrow. Measured from the axis of s, its angle θ has the tangent u/s. Right: the curves for z. With two measurements it is flat and wide, with ten it is narrow." %}

**20.** Two measurements, and three.

- (a) For n = 2 every angle is equally likely. Show that the chance for z ≤ tan θ is ½ + θ/180°.
- (b) How likely is it that the true mean lies between your two measurements?
- (c) Student writes about (b): "if two observations have been made and we have no other information, it is an even chance that the mean of the (normal) population will lie between them." He writes "normal" in brackets. Show that the sentence, said about the *median*, is right for every smooth population, without any bell.
- (d) For n = 3 the arrow ends on a sphere. Show with Archimedes (lesson 10.11) that the chance is ½ + ½ sin θ. How likely is −s < u < s now?
- (e) Then he notes that for n = 2 "the standard deviation is infinite". What does this mean for somebody who wants to test the table by drawing samples and averaging z²?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) If the two measurements change places, u and s stay as they are. So an arrow and its mirror image across the line of the mean have the same z, and one half of the circle is enough: θ runs from −90° to 90°, evenly. Below θ lies the share (θ + 90°)/180° = ½ + θ/180°.

(b) s is half the distance of the two, so "between them" means that u lies between −s and s, and θ between −45° and 45°. That is 45° on each side of the axis of s, together 90° of 180°: **½**.

(c) Each measurement lies above the median with ½ and below it with ½. The median lies between the two if one is above and one below, and that is ½ · ½ + ½ · ½ = **½**. For a bell the median is the mean, so his statement is a special case. *The simple argument reaches further than the integral.*

(d) The axis of the equal values is the axis of the earth, and θ is the latitude. Slices of the same height have the same share of the skin. Below the latitude θ lies the height 1 + sin θ of 2. So the chance is ½ + ½ sin θ. For z between −1 and 1 it is sin 45° = **0.707**.

(e) The average of z² never settles. It grows by jumps, whenever two measurements are nearly equal (the lighthouse of lesson 14.10). *Compare shares, and not means of squares.* Student does it that way in his test with the 750 samples: he counts how many fall into each group.

**Check.** (b) by (a): (½ + 45/180) − (½ − 45/180) = ½ ✓.

**Answer:** (a) An even angle. (b) ½. (c) Above and below with ½ each. (d) 0.707. (e) That average does not settle.

</details>

For n measurements the share at the latitude θ is proportional to $$\cos^{n-2}\theta$$, since the points there form a circle with the radius cos θ for n = 3, and a sphere with this radius and n − 2 dimensions for a larger n (lesson 14.12). That is Student's result, and his tables are areas under this curve. Today one uses t = z√(n − 1), because one divides by n − 1 in the scatter. It is the same number in other clothes.

**21.** Make a piece of the table yourself.

- (a) For n = 4 integrate cos²θ, and show that the chance is ½ + (θ + sin θ cos θ)/π, with θ in radians.
- (b) Calculate it for z = 1 and z = 2.
- (c) The usual table of t says for four values: 3.18 for 97.5 per cent. Which z is that? Test it with (a).
- (d) You measure the strength of a beer four times. The values scatter with s = 0.5 degrees (Student's s, by n). How far from their mean can the true strength be, with 95 per cent? And what would the bell say, with s/√n and 1.96?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) cos²θ = ½ + ½ cos 2θ has the antiderivative ½(θ + sin θ cos θ), by lesson 10.7. From −π/2 to π/2 that is π/2. So divide by it. Below θ lies ½ + (θ + sin θ cos θ)/π.

(b) z = 1: θ = 0.7854, sin θ cos θ = ½, and 1.2854/3.1416 + ½ = **0.909**. z = 2: θ = 1.1071. From tan θ = 2 follows sin θ cos θ = 2/(1 + 4) = 0.4, because sin θ cos θ = tan θ · cos²θ and cos²θ = 1/(1 + tan²θ). So 1.5071/3.1416 + ½ = **0.980**. His table has 0.9092 and 0.9797.

(c) z = 3.18/√3 = **1.84**. θ = 1.0730, sin θ cos θ = 1.84/(1 + 3.386) = 0.4195, and 1.4925/3.1416 + ½ = 0.975 ✓.

(d) 1.84 · 0.5 = **0.92 degrees**. The bell says 1.96 · 0.5/2 = **0.49 degrees**, not much more than half of it.

**Check.** (d) with the modern way: s with n − 1 is 0.5 · √(4/3) = 0.577, divided by √4 is 0.289, times 3.18 is 0.92 ✓.

**Answer:** (a) As stated. (b) 0.909 and 0.980. (c) 1.84. (d) 0.92 degrees against 0.49.

</details>

## Part 11: Ten people who can't sleep

The first example of the paper is famous. In a hospital ten patients got two drugs, on different nights. The table shows how many hours longer they slept than without any drug.

| patient | drug 1 | drug 2 | 2 − 1 |
| --- | --- | --- | --- |
| 1 | 0.7 | 1.9 | 1.2 |
| 2 | −1.6 | 0.8 | 2.4 |
| 3 | −0.2 | 1.1 | 1.3 |
| 4 | −1.2 | 0.1 | 1.3 |
| 5 | −0.1 | −0.1 | 0 |
| 6 | 3.4 | 4.4 | 1.0 |
| 7 | 3.7 | 5.5 | 1.8 |
| 8 | 0.8 | 1.6 | 0.8 |
| 9 | 0 | 4.6 | 4.6 |
| 10 | 2.0 | 3.4 | 1.4 |

Listen to how Student speaks about his result. He gives *odds that the drug helps*. Lesson 14.13 warned you not to read a test like that. What the curve itself says is: if a drug did nothing, z would stay below this value with the chance p. To turn that round into a chance for the drug, one needs a belief from before (lesson 14.15). Student's odds are right for somebody who had none: for whom every mean, and every order of magnitude of σ, was equally believable. We speak here as he does, but hear the condition each time.

And here is a part of Student's table for n = 10:

| z | 0.4 | 0.5 | 1.3 | 1.4 |
| --- | --- | --- | --- | --- |
| p | 0.8697 | 0.9161 | 0.99819 | 0.99885 |

**22.** Do the calculation again.

- (a) Find the mean, s (by n) and z for drug 1, and the odds that it helps.
- (b) The same for the differences. What are the odds that drug 2 is the better one?
- (c) "But I take it the real point of the authors was that 2 is better than 1." Why does he take the differences and not the two columns? Two separate groups of ten would give t = 1.86, one-sided p = 0.04.
- (d) Without any bell: if the drugs were equally good, the sign of each difference would be chance. In how many of the 1,024 choices of signs is the sum at least as large as the 15.8 that were found?
- (e) Leave out patient 9, the one with the largest difference. What happens to the mean, and what to z?

{% include figure.html name="lab14-sleep" caption="Hours of sleep gained. Each line is one patient, from drug 1 to drug 2. The patients differ a lot from each other, and yet nearly every line goes to the right." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The sum is 7.5, the mean 0.75. The squares add up to 34.43, so s² = 3.443 − 0.5625 = 2.88 and s = 1.70. z = 0.75/1.70 = **0.44**. Between 0.4 and 0.5: 0.8697 + 0.4 · 0.0464 = 0.888. The odds are 0.888 to 0.112, **8 to 1**. (Student prints 0.8873, a slip in the third place and without any consequence. The curve itself gives 0.890. It is bent, and between two rows of a table we have walked in a straight line.)

(b) Mean 1.58. The squares add up to 38.58, so s² = 3.858 − 2.496 = 1.36 and s = 1.17. z = 1.58/1.17 = **1.35**. Half way between 1.3 and 1.4: 0.9985. The odds are 0.9985 to 0.0015, **666 to 1**, as he says.

(c) The patients differ. Some of them slept hours longer with either drug, and others with neither. This scatter is in both columns, and in the difference it falls out. The correlation of the columns is 0.8, and the variance of the difference is only a fifth of the sum of the two variances (lesson 14.5). Student saw it: "The low value of the s.d. is probably due to the different drugs reacting similarly on the same patient, so that there is correlation between the results."

(d) No difference is negative. If you turn the sign of some of them, the sum gets smaller, unless it is patient 5 with the 0. So exactly **2** of 1,024, 0.002. *The test without any bell gives nearly the same as the test with it,* and it needs no belief about the shape of the errors. Only one thing: that a choice by chance decided which drug came first, or that nothing else changed in the same direction.

(e) The mean falls to 11.2/9 = **1.24**. The squares: 38.58 − 21.16 = 17.42, s² = 1.936 − 1.549 = 0.387, s = 0.62, and z = **2.0**. Each number of people has its own curve for z, so to compare them take t = z√(n − 1): it rises from 4.1 to 5.7. *The evidence gets stronger when the best patient is left out.* The one large value had raised the yardstick more than the mean. In a test like this, *one* wonderful success more can weaken the case.

**Check.** 1.58 = 2.33 − 0.75 ✓.

**Answer:** (a) 0.75, 1.70, 0.44; 8 to 1. (b) 1.58, 1.17, 1.35; 666 to 1. (c) The differences between patients fall out. (d) In 2. (e) The mean falls to 1.24, z rises to 2.0.

</details>

*And now the other side.* The labels in this table are wrong. Student took the drugs for two mirror images of the same substance. They were two different substances, as the original paper by Cushny and Peebles shows, and each number is a mean over several nights, not always the same number of nights. In 1994 two statisticians, Senn and Richardson, looked it all up. *A test does not know what the columns mean.* The odds are right, and the sentence about the drug was not.

**23.** To show what his curve is good for, Student prints beside it a bell with the same scatter. For n = 10 that is 1/√7. "… beyond that the normal curve gives a false feeling of security, for example, according to the normal curve it is 99,986 to 14 (say 7000 to 1) that the mean of the population lies between −∞ and +1·3s whereas the real odds are only 99,819 to 181 (about 550 to 1)."

- (a) Test both odds: 99,819 to 181, and 99,986 to 14.
- (b) Now test the bell itself. How many standard deviations is 1.3 for a scatter of 1/√7? The bell has beyond 3.44 standard deviations the share 0.00029.
- (c) Here is the end of his column, and beside it the bell as a computer gives it. What has happened?
- (d) So what are the right odds of the bell? Does his conclusion still stand?
- (e) Nobody in 1908 used a bell with √7. The usual rule was s/√n. What odds does it give at 1.3? (Beyond 4.11 standard deviations the bell has 0.00002.)

| z | printed | true |
| --- | --- | --- |
| 0.9 | 0.99137 | 0.99137 |
| 1.0 | 0.99820 | 0.99592 |
| 1.1 | 0.99926 | 0.99819 |
| 1.2 | 0.99971 | 0.99925 |
| 1.3 | 0.99986 | 0.99971 |
| 1.4 | 0.99989 | 0.99989 |

{% include figure.html name="lab14-security" caption="The chance that the true mean lies above the limit z, on a scale in powers of ten. The dots are the values that Student printed for the bell. From z = 1.0 to 1.3 they have left their curve, and at 1.5 once more." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 99,819/181 = 551 ✓. 99,986/14 = 7,142 ✓. The division is right.

(b) 1.3 · √7 = 1.3 · 2.646 = 3.44. The share below is 1 − 0.00029 = **0.99971**, and not 0.99986.

(c) Compare crosswise: what is printed at 1.0, 1.1 and 1.2 are the true values of 1.1, 1.2 and 1.3. **Three values have slipped up by one line.** The true value of 1.0 has got lost. At 1.3, where a gap had opened, stands a number that is right for no line. At 1.4 it is in order again. (A difference of 1 in the last place is only rounding. But the last dot of the figure, at 1.5, is off once more: he prints 0.99999, and the bell has 0.99996. So far out, three units in the last place make the rest nearly four times too small.) And just this number at 1.3 he took for his example.

(d) 0.99971 to 0.00029 is about **3,400 to 1**, not 7,000. Against the real 550 to 1 it is still six times too sure. The conclusion stands, and the example is only half as strong.

(e) 1.3 · √10 = 4.11, so 0.99998 to 0.00002, **50,000 to 1**. *The comparison that he chose was the kind one.* What people really did was wrong by a factor of 90.

**Check.** You can find such a slip without a computer. Look at the rests: 0.0086 at 0.9 and 0.0018 at 1.0 are a factor of 5. One line higher the factor was 2 (at 0.8 the bell leaves 0.0171), and from 1.3 to 1.4 it is only 1.3. In a smooth curve the factors change smoothly ✓.

**Answer:** (a) Both divisions are right. (b) 3.44; 0.99971. (c) Three values have slipped up by one line. (d) About 3,400 to 1; yes. (e) 50,000 to 1.

</details>

## Part 12: Two pots of barley

For the end he has saved a warning: "As an example of how the tables should be used with caution, I take the following pot culture experiments to test whether it made any difference whether large or small seeds were sown." Two years, one pair of pots each. The yields are in grammes. This is how it stands on page 23:

| | 1899 | 1903 |
| --- | --- | --- |
| Large seed | 13.9 | 7.3 |
| Small seed | 14.4 | 8.7 |
| | +.5 | +.6 |

> The average gain is thus .55 and the S.D. .05, giving z = 11. Now the table for n = 2 is not given, but if we look up the angle whose tangent is 11 in Chambers' tables, … so that the odds are about 33 : 1 that small corn gives a better yield than large. These odds are those which would be laid, and laid rightly, by a man whose only knowledge of the matter was contained in the two experiments.

**24.** Use it with caution.

- (a) Repeat his calculation from the two differences to the odds. The angle with the tangent 11 is 84.8°.
- (b) Now check the subtraction.
- (c) Calculate mean, s, z and the odds again with the right number. The angle with the tangent 2.11 is 64.6°.
- (d) Both gains have become larger or stayed the same. Why does the evidence get *weaker*?
- (e) "Anyone conversant with pot culture would however know that the difference between the two results would generally be greater." What does such a person know that the two experiments do not say? How would you put that in today?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The mean is 0.55, and s is half the distance, 0.05. z = 11. ½ + 84.8/180 = 0.971, and 0.971 to 0.029 is **33 to 1** ✓.

(b) 14.4 − 13.9 = 0.5 ✓. But 8.7 − 7.3 is **1.4**, and not 0.6.

(c) The mean is 0.95, and s = (1.4 − 0.5)/2 = 0.45. z = 0.95/0.45 = **2.11**. ½ + 64.6/180 = 0.859, and 0.859 to 0.141 is **6 to 1**.

(d) z compares the mean with the scatter. The mean has not even doubled, and the scatter is nine times as large. *The 33 to 1 came from two numbers that happened to be close to each other.* With two measurements that happens easily (Problem 18: once in nine cases s is less than a tenth of σ). A small sample with a tiny scatter is no strong evidence. It is a yardstick that has shrunk.

(e) How much pots differ from year to year. This is knowledge about σ from *other* pots. Today one puts it in as a prior for σ (lesson 14.15), or one estimates σ from many pairs together. Student warned of the very thing that happened to him: the difference between the two results *was* greater, and he did not see it. The editors of his collected papers corrected it in 1942, with a footnote about "a numerical slip". The slipped column of Problem 23 they left as it was.

**Check.** The mean gain by way of the rows, without the two differences: small seed (14.4 + 8.7)/2 = 11.55, large seed (13.9 + 7.3)/2 = 10.6, and 11.55 − 10.6 = 0.95 ✓. *This little check would have saved Student from his 0.55.*

**Answer:** (a) 33 to 1. (b) 1.4 instead of 0.6. (c) 0.95, 0.45, 2.11; 6 to 1. (d) The scatter has grown nine times. (e) The usual scatter of pots; as a prior, or from many pairs.

</details>

Is the theory right after all, in spite of the slips? He has tested it, before he could prove it. The heights of 3,000 criminals were "written out on 3000 pieces of cardboard, which were then very thoroughly shuffled and drawn at random". He made 750 samples of four and compared 750 values of z with his curve. In three samples all four men had the same height to the inch, so that s was 0 and z infinite. He put them to the largest values that had occurred. *He says so, and that is why we can judge it.* It is one of the first great simulations in statistics, and it was done by hand.

**25.** All three together. At the gate of a festival people stream in, and nobody knows how many will come. You want to know how long they have waited in the queue. You have a phone and time for ten questions.

- (a) How do you choose the ten, so that everybody has the same chance? (Nobody can be called back. What do you do about that?)
- (b) 4,000 people come. How many do you have to stop on the average, and how many of them in the second half?
- (c) At the end these ten answers stand on your list: 12, 25, 8, 31, 17, 22, 9, 40, 15 and 21 minutes. Give the mean and a range for 95 per cent. (t = 2.26.)
- (d) How many visitors stood in the queue at the same time, if 4,000 came in 5 hours?
- (e) You send each answer by radio, in whole minutes, evenly likely from 0 to 63. The radio flips each bit with 1 per cent. How often is an answer damaged? How many bits must you send for each answer at the least, so that nearly nothing is damaged?
- (f) Name three things that can go wrong here and that none of the three papers would notice.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A reservoir. Ask the first ten. Then person number k is stopped with the chance 10/k, and the answer replaces one of the ten answers on the list, chosen by lot. *You have to ask at once.* An answer that gets replaced later was asked for nothing, and that is the price for not knowing the end.

(b) 10 + 10 · ln 400 = 10 + 60 = **70**, and 10 · ln 2 = **7** of them in the second half. That is more than ten questions, so the time is not enough: you have to plan for about 70. If you know beforehand how many will come, draw ten numbers by lot before the gate opens, and ask only these ten people. But if you have only a guess, and more people come, then everybody after the last number of your guess has no chance at all.

(c) The sum is 200, the mean 20. The distances −8, 5, −12, 11, −3, 2, −11, 20, −5, 1 have squares with the sum 914. s = √(914/9) = 10.1, divided by √10 is 3.19, times 2.26 is 7.2. **20 minutes, between 13 and 27.**

(d) 4,000 in 300 minutes are 13.3 per minute, and each stays 20 minutes: about **270 people** (between 170 and 360). This is Little's law from lesson 10.12: the people behind you are all those who came while you waited.

(e) Six bits: 1 − $$0.99^6$$ = **0.059**, every 17th answer. The channel carries 1 − h(0.01) = 1 − 0.081 = 0.919 bits per sent bit. So at least 6/0.919 = **6.5 bits** for each answer, over long blocks. (Shannon does not say how. Repeating three times needs 18 bits and still damages one answer in 560.)

(f) People who gave up and went home are not in the stream at all. People round their answers to 5 and 10 minutes, and they say what they felt. The waits are not independent: ten people from the same rush are nearly one person. And the waits are skewed, not a bell. Ten values with one very large one make the range wrong on the upper side. *All three papers start after somebody has decided what a fair question is.*

**Check.** (c) by Student's way: s by n is √91.4 = 9.56, z = t/√9 = 0.753, and 0.753 · 9.56 = 7.2 ✓.

**Answer:** (a) A reservoir of answers, asked at once. (b) 70, and 7 in the second half. (c) 20, between 13 and 27. (d) About 270. (e) 5.9 per cent; 6.5 bits. (f) Those who left, rounding, rushes, skewed waits.

</details>

## What became of the three papers

**Shannon** gave the world a number to aim at, and it took almost fifty years to get there. The codes in the first decades were far from C. In 1993 two French engineers and a colleague from Thailand showed the turbo codes, which came close to it. Codes that Robert Gallager had described in 1960, and that nobody could compute at the time, turned out to be as good. Today your phone uses them all day. The machine that picks the next letter from a book has had a career as well. It now takes thousands of words into account instead of two. How surprised it is by the next one is measured with Shannon's formula, and one calls it the loss.

**Vitter's** jumps are still at work. The database PostgreSQL, for one, uses Algorithm Z when it draws a sample of the rows of a table, to plan its searches. Kim-Hung Li gave a shorter method in 1994, with the same order of time. The simple Algorithm R, which Vitter credits to Alan Waterman, is still the one that people write when nobody is in a hurry. It has four lines, and it is fair for a reason that you can say in one sentence.

**Student** was William Sealy Gosset. The brewery did not allow him to publish under his own name. At first hardly anybody took notice. Then Ronald Fisher proved the curve, put t in the place of z, and carried the idea to regression and to many groups. Today it is one of the most used tests in the world. Whether one should decide anything by a fixed limit of 0.05 is another question. The paper itself has no such limit. It gives odds, and leaves it to the reader what to do with them.

## What to take from this lab

- **Chance can be a tool, and not only a nuisance.** One code is drawn by lot, one sample by jumps, and one table by shuffling cards.
- **The average of all is a proof for one.** If codes chosen by lot are good on the average, a good one exists.
- **A promise about long messages says nothing about your short one.** Ask how long, and calculate it.
- **State the property that holds at every moment.** Then the proof is one step from t to t + 1.
- **A quantity that is always finite can have an infinite mean.** Then the last jump, the longest queue or the largest loss decides everything.
- **A fit knows nothing outside its data.** It can finish five minutes before it starts.
- **If your yardstick comes from the data, its error counts too.** The smaller the sample, the more.
- **Two numbers close together are no evidence.** They are two numbers close together.
- **Zero correlation is one number. Independence is a statement about everything.**
- **Recalculate the example, also in a famous paper.** A column had slipped, and 8.7 − 7.3 was 0.6. The theory was right all the same, and both can be said in the same breath.

## Read the original

All three papers are free on the internet. Shannon's is the longest and the most pleasant to read. Take sections 1 to 7 first, with the texts from the book, and look at Theorem 11 with the figures 8 to 10. Leave the appendices for later.

Vitter's Sections 1 to 3 and 6 are enough for the ideas. The pages about how the program was made faster are for people who like to watch a master carpenter. Correct two letters in it: the *t* in the last Ω of the summary, and the second *R* in the example with 1,590 seconds.

Student's paper has 25 pages, and you know the hard parts. Read the introduction and Sections VI and IX, with a pencil. Look for a photograph of the pages of 1908. Versions that have been typed again have mistakes of their own. In one of them the small seed of 1903 has a yield of 1.4 grammes.

## In code

Optional. Nothing later depends on it.

The program joins Shannon and Vitter. It is Shannon's game with a book, but the honest version from Problem 2: it reads the whole text once, and every place where the last letters fit is offered to a reservoir with *one* seat. So each of them has the same chance, and nothing has to be counted before. The text is an old rhyme for children, "The House That Jack Built". Then the program measures how surprising the next letter is when the last 0, 1, 2 or 3 letters are known.

```python
"""Shannon's text machine, with a reservoir in the place of the bookshelf."""
import math
import random
from collections import Counter

PARTS = [
    "the house that jack built", "the malt that lay in",
    "the rat that ate", "the cat that killed", "the dog that worried",
    "the cow with the crumpled horn that tossed",
    "the maiden all forlorn that milked",
    "the man all tattered and torn that kissed",
    "the priest all shaven and shorn that married",
    "the cock that crowed in the morn that woke",
    "the farmer sowing his corn that kept",
]


def rhyme():
    """Verse 1 is part 1, verse 2 is parts 2 and 1, and so on."""
    verses = []
    for k in range(1, len(PARTS) + 1):
        verses.append("this is " + " ".join(reversed(PARTS[:k])))
    return " ".join(verses) + " "


def reservoir(stream, n, rng):
    """n records, each group of n with the same chance. One pass."""
    seats = []
    for k, record in enumerate(stream, 1):
        if k <= n:
            seats.append(record)
        elif rng.random() < n / k:
            seats[rng.randrange(n)] = record
    return seats


def after(text, last):
    """All letters that follow the letters 'last'. The text is a ring."""
    size = len(last)
    ring = text + text[:size]
    for i in range(len(text)):
        if ring[i:i + size] == last:
            yield ring[i + size]


def speak(text, size, length, rng):
    """Each next letter depends on the last 'size' letters."""
    said = text[:size]
    while len(said) < length:
        last = said[len(said) - size:]
        said += reservoir(after(text, last), 1, rng)[0]
    return said


def surprise(text, size):
    """Mean surprise of a letter when 'size' letters are known, in bits."""
    ring = text + text[:size]
    known = Counter(ring[i:i + size] for i in range(len(text)))
    both = Counter(ring[i:i + size + 1] for i in range(len(text)))
    total = sum(both.values())
    return sum(m / total * math.log2(known[block[:size]] / m)
               for block, m in both.items())


def taken(n, end, rng):
    """How many records are taken after the first n."""
    return sum(rng.random() < n / k for k in range(n + 1, end + 1))


if __name__ == "__main__":
    rng = random.Random(1948)
    print("Is the reservoir fair? 3 of 6 records, 60,000 times")
    count = Counter()
    for _ in range(60000):
        count.update(reservoir(range(1, 7), 3, rng))
    print("  share of each record:",
          " ".join(f"{count[k] / 60000:.3f}" for k in range(1, 7)))
    runs = [taken(10, 100000, rng) for _ in range(20)]
    print("Ten seats, 100,000 records: taken after the first ten")
    print(f"  mean of 20 runs {sum(runs) / 20:.1f},",
          f"by the formula {10 * math.log(100000 / 10):.1f}")
    text = rhyme()
    print(f"The rhyme has {len(text)} letters and spaces.")
    for size in range(4):
        print(f"{size} letters known: {surprise(text, size):.2f} bits")
        print("  " + speak(text, size, 66, rng).strip())
```

It prints:

```text
Is the reservoir fair? 3 of 6 records, 60,000 times
  share of each record: 0.499 0.497 0.505 0.497 0.503 0.499
Ten seats, 100,000 records: taken after the first ten
  mean of 20 runs 94.0, by the formula 92.1
The rhyme has 1903 letters and spaces.
0 letters known: 3.78 bits
  tuitm  ii dtct atetdtat md raathwet  shs idhwe mnsrrihk rnne e n e
1 letters known: 2.02 bits
  t le ted the ttherisshathen that hathan t sed forathe thed at t to
2 letters known: 0.85 bits
  that that the dog the that th that malled house dog th the malled
3 letters known: 0.51 bits
  this the house the cat killed this the rat jack built the priest a
```

The first test looks only at the single records, and Problem 12 (d) has shown that this is not enough. Somebody who throws one coin and keeps either 1, 2, 3 or 4, 5, 6 would pass it as well. So count the *groups* too: put `tuple(sorted(...))` round the reservoir and collect these. There are 20 groups of three, and in 60,000 rounds each has a share between 0.048 and 0.052. That is the fairness that we want.

Now look at the last lines. With three known letters nearly every word is English, and the surprise has fallen to half a bit. *That is not the language. It is the small book.* The rhyme says the same eleven things again and again. Of the 187 groups of three letters that occur in it, 162 have only one continuation, so there is nothing left to be surprised about. In a second text such a machine would meet groups that it has never seen, and it would give them the chance 0. (What that costs, you know from lesson 14.16.) *Never measure what a machine has learned on the text from which it has learned.*

**Your turn.** Write Student's test without a table. Take the ten differences of Problem 22, go through all 1,024 choices of signs, and count. Then draw 20,000 samples of ten from a bell with the mean 0, calculate z for each, and look how often it is at least 1.35. Compare with 1 − 0.9985.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
from itertools import product

gains = [1.2, 2.4, 1.3, 1.3, 0.0, 1.0, 1.8, 0.8, 4.6, 1.4]


def z_of(values):
    """Student's z: the mean in units of s, with s divided by n."""
    mean = sum(values) / len(values)
    var = sum((x - mean) ** 2 for x in values) / len(values)
    return mean / math.sqrt(var)


found = sum(gains)
least = sum(sum(s * g for s, g in zip(signs, gains)) > found - 1e-9
            for signs in product((1, -1), repeat=10))
print(f"mean {found / 10:.2f}, z = {z_of(gains):.2f}")
print(f"signs: {least} of 1024 choices, {least / 1024:.4f}")

rng = random.Random(1908)
runs = 20000
large = sum(z_of([rng.gauss(0, 1) for _ in range(10)]) >= 1.35
            for _ in range(runs))
print(f"cards: {large} of {runs} samples, {large / runs:.4f}")
print("table: 0.0015")
rest = gains[:8] + gains[9:]
print(f"without patient 9: mean {sum(rest) / 9:.2f}, z = {z_of(rest):.2f}")
```

It prints:

```text
mean 1.58, z = 1.35
signs: 2 of 1024 choices, 0.0020
cards: 28 of 20000 samples, 0.0014
table: 0.0015
without patient 9: mean 1.24, z = 2.00
```

Only 2 of the 1,024 choices of signs reach the sum, 0.0020. The shuffled cards give 28 of 20,000, 0.0014, and the table says 0.0015. Three ways, and one of them needs no theory at all. Student did the second one in 1908 with real cardboard and 750 samples, before he had the formula. And without patient 9 the mean falls and z rises, as in Problem 22 (e).

</details>
