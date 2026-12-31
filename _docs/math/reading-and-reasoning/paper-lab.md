---
title: "Paper Lab 2: The Diagonal Argument. Cantor and Turing"
description: "One proof by contradiction, used twice. In 1891 Georg Cantor shows with it that no list can hold all infinite sequences. In 1936 Alan Turing turns the same argument on machines and finds a question that no machine can answer. You rebuild both by hand, find the faulty line in an argument that Turing quotes, and practise testing a proof where it ought to fail."
kind: practice
level: Beginner
time: 3 h
math: true
prereqs:
  - /math/reading-and-reasoning/mixed-practice/
next:
  - /math/functions/
---

The first paper lab rebuilt numbers. This one rebuilds an argument. Each of the two papers here contains a famous proof, and it is the same idea in both. Nothing in it needs more than this stage: sets, "for all" and "there is", the exact negation, and the habit of asking what collides with what.

## The two papers

- Georg Cantor, "Über eine elementare Frage der Mannigfaltigkeitslehre" (On an elementary question of the theory of sets), Jahresbericht der Deutschen Mathematiker-Vereinigung, volume 1, 1891, pages 75 to 78.
- A. M. Turing, "On Computable Numbers, with an Application to the Entscheidungsproblem", Proceedings of the London Mathematical Society, series 2, volume 42, 1937, pages 230 to 265. It was received on 28 May 1936.

Cantor's paper has four pages and is in German. This page gives his argument in today's words and keeps his two letters, m and w, and his three examples. It does not quote him.

Turing's paper has thirty-six pages. This lab reads the first two pages of its section 8. A sentence in quotation marks is Turing's own, and so is every passage that is set off as a quotation, except the two theorems that are marked "in today's words". Everything else is this page's wording.

## The question

How many whole numbers are there? Infinitely many. How many fractions? Infinitely many. How many points on a line? Infinitely many. For most of history that was the end of the matter: infinite is infinite.

Cantor asked whether it is. Can the points of a line be counted off, one for each whole number, the way the fractions can? In 1891 he gave a short argument that says no: some infinite sets are too large for any list. He had proved the fact once before, in 1874, by a harder route. The argument of 1891 is the one that everybody remembers.

Forty-five years later Turing, then 23 years old, was thinking about what a machine can compute, before any computer existed. He noticed that Cantor's argument, pointed at machines, seems to prove something false. He found the faulty line, and then he turned the fault round into a theorem: there are questions about machines that no machine can answer.

## Part 1: What it means to list an infinite set

For finite sets, "as many" is settled by counting. For infinite sets Cantor used something more basic than counting: pairing off. A set is called **enumerable** (Turing's word, and many books say **countable**) if its elements can be written as a list with a first element, a second, a third, and so on, in such a way that **every element appears at some finite position**.

The last clause is the whole definition. A list that never gets round to some element is not a list of the set.

**1.** (a) List the positive even numbers. At which position is 1,000? (b) Somebody lists all integers like this: 1, 2, 3, 4, ... and after them 0, −1, −2, ... Why is that not a list in the sense of the definition? (c) List all integers properly, starting with 0, and find the positions of 7 and of −7.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2, 4, 6, 8, ... The number $$2n$$ is at position n, so 1,000 is at position 500.

(b) The number 0 has no finite position. Whichever position you name, a positive number stands there. "After infinitely many" is not a position.

(c) Alternate: 0, 1, −1, 2, −2, 3, −3, ... A positive n is at position $$2n$$, and $$-n$$ is at position $$2n + 1$$. So 7 is at position 14 and −7 at position 15.

**Check.** The formulas on the start of the list: $$n = 1$$ gives positions 2 and 3, where 1 and −1 stand.

**Answer:** (a) position 500. (c) Positions 14 and 15. An infinite set can be paired off with a part of itself: there are "as many" even numbers as whole numbers.

</details>

**2.** The positive fractions can be listed too. Sort them by the sum of top and bottom: first the sum 2, then the sum 3, and so on, and inside a group by the top.

$$\frac{1}{1};\quad \frac{1}{2}, \frac{2}{1};\quad \frac{1}{3}, \frac{2}{2}, \frac{3}{1};\quad \frac{1}{4}, \frac{2}{3}, \frac{3}{2}, \frac{4}{1};\quad \dots$$

(a) At which position is $$\frac{2}{3}$$? (b) Why does every fraction $$\frac{p}{q}$$ get a finite position? (c) Find a formula for the position of $$\frac{p}{q}$$, and use it for $$\frac{3}{7}$$. *Hint:* $$1 + 2 + \dots + n = \frac{n(n + 1)}{2}$$. To see why, write the sum twice, once forwards and once backwards below it. Each of the n columns adds up to $$n + 1$$. (d) Some values appear more than once, such as $$\frac{1}{1}$$ and $$\frac{2}{2}$$. Does that spoil the list?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The groups with the sums 2, 3 and 4 hold $$1 + 2 + 3 = 6$$ fractions. In the group with the sum 5, $$\frac{2}{3}$$ is the second. Position 8.

(b) $$\frac{p}{q}$$ is in the group with the sum $$s = p + q$$. Before that group come finitely many groups, and each is finite. So only finitely many fractions stand in front of it.

(c) The groups before the sum s hold 1, 2, 3 and so on up to $$s - 2$$ fractions. By the hint, with $$n = s - 2$$, that is $$\frac{(s - 2)(s - 1)}{2}$$ together. And inside its group $$\frac{p}{q}$$ is number p. So the position is $$\frac{(s - 2)(s - 1)}{2} + p$$. For $$\frac{3}{7}$$: $$s = 10$$, so $$\frac{8 \times 9}{2} + 3 = 39$$.

(d) No. Skip every fraction whose value has already appeared. Each value then comes earlier than before, or at the same place, and still at a finite position.

**Check.** The formula for $$\frac{2}{3}$$: $$s = 5$$, $$\frac{3 \times 4}{2} + 2 = 8$$, as counted in (a).

**Answer:** (a) position 8. (c) Position $$\frac{(s-2)(s-1)}{2} + p$$ with $$s = p + q$$, which is 39 for $$\frac{3}{7}$$.

</details>

So the integers can be listed, and even the fractions, although between any two fractions there are infinitely many more. After these two problems it is natural to think that every infinite set can be listed with enough cleverness. Cantor shows that this is false.

## Part 2: Cantor's argument

Cantor looks at the set M of all infinite sequences that are made of two letters, m and w. His own first examples:

$$
\begin{aligned}
E^{\mathrm{I}} &= (m, m, m, m, \dots) \\[4pt]
E^{\mathrm{II}} &= (w, w, w, w, \dots) \\[4pt]
E^{\mathrm{III}} &= (m, w, m, w, \dots)
\end{aligned}
$$

> **Theorem (Cantor, in today's words).** For every list $$E_1, E_2, E_3, \dots$$ of sequences from M, there is a sequence $$E_0$$ in M that is not on the list.

The proof is a recipe for $$E_0$$. Write the list as a table, one sequence in each row. Walk down the diagonal: the first letter of the first row, the second letter of the second row, and so on. Change every letter that you meet: m becomes w, and w becomes m. The changed letters, in order, are $$E_0$$.

{% include figure.html name="lab-diagonal" caption="The first six rows of a list, and the first six letters of each. The letters on the diagonal are changed to give the new sequence." %}

**3.** The figure shows the start of one possible list. (a) Read off the six letters on the diagonal. (b) Write down the first six letters of $$E_0$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Row 1, letter 1: m. Row 2, letter 2: w. Row 3, letter 3: m. Row 4, letter 4: w. Row 5, letter 5: m. Row 6, letter 6: m. The diagonal reads m, w, m, w, m, m.

(b) Change each: $$E_0 = (w, m, w, m, w, w, \dots)$$.

**Check.** Compare $$E_0$$ with row 3, which is m, w, m, w, m, w. At position 3 the row has m and $$E_0$$ has w.

**Answer:** (a) m, w, m, w, m, m. (b) $$E_0$$ starts with w, m, w, m, w, w.

</details>

**4.** (a) Why is $$E_0$$ not equal to $$E_4$$? (b) Why is $$E_0$$ not equal to $$E_n$$, for any n? (c) Two sequences can agree in a million places and still be different. How many places does the argument need? (d) Which step of the proof uses that the list is a list in the sense of Part 1?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At position 4 the sequence $$E_4$$ has some letter, and $$E_0$$ was given the other one.

(b) The same sentence with n in place of 4: at position n, $$E_0$$ has the letter that $$E_n$$ does not have. This is the form of a direct proof: an arbitrary n, and a reason that uses nothing special about it.

(c) One. Two sequences are equal only if they agree at every position, so one position at which they differ is enough. Against each row the proof uses a different position.

(d) The recipe needs a row number n for every sequence on the list, because row n is beaten at position n. A sequence "after all the others", like the 0 in problem 1 (b), would have no row number, and the recipe would never deal with it.

**Answer:** $$E_0$$ differs from the nth sequence at the nth position, for every n. So $$E_0$$ is in M and not on the list.

</details>

**5.** The first objection that everybody raises: "Then put $$E_0$$ on the list. Make it the new first row, and move the others down by one." (a) Do that with the list of the figure, and work out the first six letters of the sequence that the recipe now produces. (b) Has the objection repaired the list? (c) Write the theorem with quantifiers, and write the statement that the objection would need.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The new rows are $$E_0$$ and then the old rows 1 to 5:

| Row | Letters | On the diagonal |
| --- | --- | --- |
| 1 | **w** m w m w w | w |
| 2 | m **m** m m m m | m |
| 3 | w w **w** w w w | w |
| 4 | m w m **w** m w | w |
| 5 | w m m w **m** m | m |
| 6 | m m w w m **w** | w |

The diagonal reads w, m, w, w, m, w. Changed: m, w, m, m, w, m. That is the start of a sequence which is not on the new list.

(b) No. The new list is a list, the theorem speaks about every list, and so it has its own missing sequence. Adding that one gives a third list, with a third missing sequence, and so on without end.

(c) The theorem: $$\forall\ \text{list}\ \ \exists\ \text{sequence}:$$ the sequence is not on the list. The objection would need to refute: $$\exists\ \text{sequence}\ \ \forall\ \text{list}:$$ the sequence is on no list. That second statement is false, and nobody claimed it: every single sequence can be put on some list. It is the lock-and-key difference of [lesson 2.4](/math/reading-and-reasoning/quantifiers/): for every list there is a missing sequence, and it is a different one each time.

**Check.** The new sequence m, w, m, m, w, m against the new row 1, which is w, m, w, m, w, w: they differ at position 1.

**Answer:** (a) m, w, m, m, w, m. (b) No. (c) "For every list there is a missing sequence", and not "there is a sequence missing from every list".

</details>

**6.** The second objection is better: "The recipe is so simple. Would it not 'prove' in the same way that a set which *can* be listed cannot be listed?" Test it. Let F be the set of those sequences in M that are all m from some point on. Each is given by a finite start, followed by m forever. So F can be listed by its starts, shortest first:

$$\begin{aligned} &m, \quad w, \quad mm, \quad mw, \quad wm, \quad ww, \\[4pt] &mmm, \quad mmw, \quad \dots \end{aligned}$$

(a) At which position is the start $$wmw$$? (b) Apply the diagonal recipe to this list. Which sequence comes out? (Row n is its start, and then m forever.) (c) Is there a contradiction with the fact that F is listed completely?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) There are 2 starts of length 1 and 4 of length 2. The starts of length 3 in order are mmm, mmw, mwm, mww, wmm, wmw. So $$wmw$$ is at position $$2 + 4 + 6 = 12$$.

(b) Row 1 is m, m, m, ...: its first letter is m, changed to w. Row 2 is w, m, m, ...: its second letter is m, changed to w. For every later row n, the start is much shorter than n letters, so letter n is one of the m's that follow, changed to w. The recipe produces $$(w, w, w, w, \dots)$$, Cantor's $$E^{\mathrm{II}}$$.

(c) No. The recipe did its work: the sequence of all w is not on the list. But it is also not in F, because it is never all m. A sequence outside F that is missing from a list of F contradicts nothing.

**Check.** Row 12 is w, m, w and then m forever. Its 12th letter is m, and the new sequence has w there.

**Answer:** (a) position 12. (b) The sequence of all w. (c) No contradiction: the new sequence does not belong to the set.

</details>

Problem 6 is the most useful move in this lab. It ran a proof on a case in which the conclusion is known to be false, and watched where the proof stops working. The diagonal recipe always produces a sequence that is missing from the list. Only one further line makes that a contradiction: **the new sequence must belong to the set that the list claims to cover.** For M that line is true without any work, because any sequence of m and w is in M. For F it is false. Keep that line in mind for Part 3.

**7.** From sequences to numbers. Take the ten digits in place of the two letters, and read a sequence as the decimal digits of a number between 0 and 1. The recipe works as before, with "write another digit" in place of "write the other letter". Then the theorem says: the real numbers between 0 and 1 cannot be listed. One detail needs care, because two different sequences of digits can be the same number. (a) Show with the algebra of Stage 1 that the decimal $$0.4999\dots$$ is equal to 0.5. (b) Why would that be a problem for the diagonal recipe, and how does a recipe that only ever writes the digits 4 and 5 avoid it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let $$x = 0.4999\dots$$ Then $$10x = 4.999\dots$$ Subtract: $$10x - x = 4.999\dots - 0.4999\dots = 4.5$$. So $$9x = 4.5$$ and $$x = 0.5$$.

(b) The recipe makes a sequence of digits that differs from every row in one digit. To be a new *number* it must differ from every row as a number, and two sequences can differ in their digits and still be the same number, as in (a). That only happens when one of the two ends in 9 forever and the other in 0 forever. A recipe that writes a 5 where the diagonal has a 4, and a 4 everywhere else, produces a decimal with no 0 and no 9 in it. Such a decimal is written in only one way, so "another digit at position n" does mean "another number than row n".

**Check.** (a) once more with fractions: $$0.4999\dots = 0.4 + 0.0999\dots = \frac{4}{10} + \frac{1}{10} = \frac{5}{10}$$, using $$0.0999\dots = 0.1$$, which the same subtraction shows.

**Answer:** (a) $$9x = 4.5$$, so $$x = 0.5$$. (b) Digits that differ must be made to mean numbers that differ, and avoiding 0 and 9 does that.

</details>

The integers can be listed, and the fractions can. The real numbers cannot. There are different sizes of infinity, and the half-page argument that shows it is a proof by contradiction with a recipe inside.

## Part 3: Turing asks the same question about machines

Turing's paper begins:

> The "computable" numbers may be described briefly as the real numbers whose expressions as a decimal are calculable by finite means.

And a few lines later: "According to my definition, a number is computable if its decimal can be written down by a machine."

His machines are what are now called Turing machines. For this lab it is enough to think of a **program that runs for ever and prints digit after digit** of a sequence of 0s and 1s. Turing calls the digits "figures". A sequence that some such program prints is a **computable sequence**.

Not every program does its job. Some get stuck after a few digits and never print another. Turing has names for both kinds:

> If a computing machine never writes down more than a finite number of symbols of the first kind it will be called circular. Otherwise it is said to be circle-free.

The "symbols of the first kind" are the figures 0 and 1. So a **circle-free** machine keeps printing figures for ever, and only such a machine computes a sequence.

A program is a finite text. Turing shows how to write the text of any of his machines as one whole number, which he calls its description number, D.N for short. Then he draws the conclusion:

> To each computable sequence there corresponds at least one description number, while to no description number does there correspond more than one computable sequence. The computable sequences and numbers are therefore enumerable.

**8.** (a) Explain in your own words why the computable sequences can be listed. Problem 6 has the idea. (b) By Part 2, the set M of all sequences cannot be listed. Put (a) and Part 2 together: what follows about sequences and machines? (c) Does that argument show you a sequence that no machine can print?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Every machine has a description that is a finite text, or a whole number. Finite texts can be listed, shortest first, exactly like the finite starts in problem 6. Strike out every description that does not belong to a circle-free machine. What is left is still a list, and each computable sequence is printed by at least one machine on it, so each gets a finite position. (Whether a *machine* could do the striking out is another question. It is the question of problem 10.)

(b) If every sequence were computable, the list of the computable sequences would be a list of all of M. Part 2 says that there is no such list. So **there are sequences that no machine can print**. In fact almost all sequences are of that kind: the computable ones fit on a list, and all of them together do not.

(c) Not as it stands: it compares two sets and names no sequence. But Part 2 is more than a comparison. It is a recipe, and the rest of this part runs it on the list of (a). Watch for the sequence that comes out.

**Answer:** (a) Machines are finite texts, and finite texts can be listed. (b) Some sequences are not computable. (c) Not by itself. But the recipe of Part 2 can.

</details>

Now comes the trap. The computable sequences can be listed. So write down the list, and run Cantor's recipe on it. Turing states the argument that results. He puts it in quotation marks, because he is about to reject it:

> "If the computable sequences are enumerable, let $$\alpha_n$$ be the n-th computable sequence, and let $$\phi_n(m)$$ be the m-th figure in $$\alpha_n$$. Let $$\beta$$ be the sequence with $$1 - \phi_n(n)$$ as its n-th figure. Since $$\beta$$ is computable, there exists a number K such that $$1 - \phi_n(n) = \phi_K(n)$$ all n. Putting $$n = K$$, we have $$1 = 2\phi_K(K)$$, i.e. 1 is even. This is impossible. The computable sequences are therefore not enumerable."

**9.** Read the quoted argument with a pen. (a) Say what $$\alpha_n$$, $$\phi_n(m)$$ and $$\beta$$ are, in the language of Part 2. (b) Suppose the list began with these five sequences. Work out the first five figures of $$\beta$$.

| | figures |
| --- | --- |
| $$\alpha_1$$ | 0 0 0 0 0 0 ... |
| $$\alpha_2$$ | 1 1 1 1 1 1 ... |
| $$\alpha_3$$ | 0 1 0 1 0 1 ... |
| $$\alpha_4$$ | 1 1 0 1 1 0 ... |
| $$\alpha_5$$ | 0 0 1 0 0 1 ... |

(c) Do the algebra of "Putting $$n = K$$". Why is "1 is even" the right name for what comes out? (d) The argument ends with a statement that contradicts the sentence of Turing's that was quoted just before problem 8. So one line of it has no valid reason. Which one? Decide before you read on.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\alpha_n$$ is row n of the list, Cantor's $$E_n$$. $$\phi_n(m)$$ is the figure in row n and column m. (Here m is a number, and no longer Cantor's letter.) So $$\phi_n(n)$$ is the diagonal. $$\beta$$ is the changed diagonal, Cantor's $$E_0$$: for figures 0 and 1, the change is "1 minus the figure", which turns 0 into 1 and 1 into 0.

(b) The diagonal: $$\phi_1(1) = 0$$, $$\phi_2(2) = 1$$, $$\phi_3(3) = 0$$, $$\phi_4(4) = 1$$, $$\phi_5(5) = 0$$. One minus each: $$\beta$$ begins 1, 0, 1, 0, 1.

(c) If $$\beta$$ is on the list, it is some row, say row K. Then its n-th figure is $$\phi_K(n)$$, for all n. Its n-th figure is also $$1 - \phi_n(n)$$, by its definition. So $$1 - \phi_n(n) = \phi_K(n)$$ for all n. Put $$n = K$$: $$1 - \phi_K(K) = \phi_K(K)$$, so $$1 = 2\,\phi_K(K)$$. A figure is a whole number, 0 or 1, so the right side is 0 or 2: an even number. The equation says that 1 is even.

(d) "Since $$\beta$$ is computable". Every other line is a definition or a step of algebra. This line is a claim, and no reason is given for it. It is the line that problem 6 told you to watch: **the new sequence must belong to the set.** The list is a list of *computable* sequences. $$\beta$$ is certainly a sequence. Whether a machine can print it is another matter.

**Check.** (b): $$\beta$$ against $$\alpha_3$$: at position 3, $$\alpha_3$$ has 0 and $$\beta$$ has 1.

**Answer:** (b) 1, 0, 1, 0, 1. (c) $$1 = 2\,\phi_K(K)$$, with an even right side. (d) The line "Since $$\beta$$ is computable".

</details>

Turing's own verdict, straight after the quotation:

> The fallacy in this argument lies in the assumption that $$\beta$$ is computable. It would be true if we could enumerate the computable sequences by finite means, but the problem of enumerating computable sequences is equivalent to the problem of finding out whether a given number is the D.N of a circle-free machine, and we have no general process for doing this in a finite number of steps. In fact, by applying the diagonal process argument correctly, we can show that there cannot be any such general process.

Read it slowly. The first sentence names the faulty line. The second says what would be needed to repair it. The third turns the failure into a claim.

**10.** (a) To print the n-th figure of $$\beta$$, a machine would have to find the n-th computable sequence $$\alpha_n$$. The list of *all* machine descriptions is easy to produce. What else must the machine be able to do with it? (b) Call a machine that can do this $$\mathcal{D}$$: given the description of any machine, $$\mathcal{D}$$ answers after finitely many steps whether that machine is circle-free. Write the skeleton of a proof by contradiction that no such $$\mathcal{D}$$ exists. Use the quoted argument as its middle part. (c) In your proof, what exactly is supposed, and what collides with what?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) It must pick out, from all descriptions, those of circle-free machines. A circular machine prints only finitely many figures and computes no sequence. If the machine that builds $$\beta$$ tried to take a figure from a circular machine, it could wait for ever for a figure that never comes. So it needs a test that says, for each description, "circle-free" or "circular", and that always answers.

(b) *Claim:* there is no machine $$\mathcal{D}$$ that decides, for every machine description, whether the machine is circle-free.

1. Suppose, for a contradiction, that there is such a $$\mathcal{D}$$.
2. Then a machine can go through all descriptions in order, use $$\mathcal{D}$$ to keep the circle-free ones, and so produce the list $$\alpha_1, \alpha_2, \alpha_3, \dots$$ of the computable sequences.
3. Then a machine can print $$\beta$$: for the n-th figure, find $$\alpha_n$$, run its machine until it has printed n figures (it will, because it is circle-free), and print 1 minus the n-th.
4. So $$\beta$$ is computable.
5. So $$\beta$$ is on the list: $$\beta = \alpha_K$$ for some K.
6. Putting $$n = K$$: $$1 = 2\,\phi_K(K)$$. So 1 is even.
7. That is impossible. So there is no such $$\mathcal{D}$$. ∎

(c) The supposition is line 1, the existence of $$\mathcal{D}$$. The collision is in line 6: an odd number equal to an even one. Lines 2 to 6 are the argument that Turing quoted. As a proof that the computable sequences cannot be listed it was wrong, because line 4 had no reason. Here line 4 has one, and it is the supposition. The same argument now proves a different statement.

**Answer:** (a) decide which machines are circle-free. (b) The seven lines above. (c) Supposed: $$\mathcal{D}$$ exists. Collision: 1 is even.

</details>

This is what Turing means by "applying the diagonal process argument correctly". Earlier in the paper he had already announced the result: "A number which is a description number of a circle-free machine will be called a satisfactory number. In §8 it is shown that there can be no general process for determining whether a given number is satisfactory or not."

One more thing has come out on the way. The computable sequences can be listed, so $$\beta$$ is a definite sequence, and it is not on the list. **$$\beta$$ is a sequence that no machine can print.** The quoted argument had its hands on this result and drew the wrong conclusion from it.

There is a second thing to learn from this page of the paper, and it is about honesty in proofs. Turing says of the proof in problem 10:

> This proof, although perfectly sound, has the disadvantage that it may leave the reader with a feeling that "there must be something wrong".

So he gives another. He supposes that $$\mathcal{D}$$ exists and builds from it one definite machine, $$\mathcal{H}$$. It goes through the numbers 1, 2, 3, ... in order. It tests each number N with $$\mathcal{D}$$. If N describes a circle-free machine, $$\mathcal{H}$$ runs that machine far enough to obtain one more figure of the diagonal, and prints it. $$\mathcal{D}$$ always answers, and a circle-free machine always delivers its next figure, so $$\mathcal{H}$$ never gets stuck. And there is no end of circle-free machines: one prints only 0s, one prints a single 1 and then only 0s, one prints two 1s and then only 0s, and so on. So $$\mathcal{H}$$ gets a new figure again and again, and it is circle-free. But $$\mathcal{H}$$ is a machine, so it has a description number of its own. Call it K.

**11.** What happens when $$\mathcal{H}$$ reaches its own number K? $$\mathcal{D}$$ must give one of two verdicts on K: "circular" or "circle-free". Turing writes "u" and "s" for them, for unsatisfactory and satisfactory. (a) Why can the verdict not be "circular"? (b) Suppose the verdict is "circle-free". Then $$\mathcal{H}$$ must obtain the next figure of the diagonal from the machine with the number K. What is it asking for, and from whom? (c) Complete the proof by cases.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) K is the number of $$\mathcal{H}$$, and $$\mathcal{H}$$ is circle-free, as was shown from its construction. $$\mathcal{D}$$ is supposed to answer correctly. So it cannot say "circular".

(b) The machine with the number K is $$\mathcal{H}$$ itself. To print its next figure, $$\mathcal{H}$$ must first find out what that next figure of $$\mathcal{H}$$ is, by running $$\mathcal{H}$$ from the start up to this very point, where it will again need the same figure. Turing says that the instructions would amount to "calculate the first R(K) figures computed by $$\mathcal{H}$$ and write down the R(K)-th", and that this figure "would never be found". (R(K) is his count of the circle-free machines met up to number K, so the R(K)-th figure is the one that is due now.) $$\mathcal{H}$$ waits for itself for ever and prints no further figure. So $$\mathcal{H}$$ is circular.

(c) *Case "circular":* contradicts the fact that $$\mathcal{H}$$ is circle-free. *Case "circle-free":* then $$\mathcal{H}$$ gets stuck at K and is circular. That contradicts the verdict, and it also contradicts the fact that $$\mathcal{H}$$ is circle-free. The two cases cover every answer that $$\mathcal{D}$$ could give. Turing's last line: "Thus both verdicts are impossible and we conclude that there can be no machine $$\mathcal{D}$$."

**Answer:** (a) $$\mathcal{H}$$ was built to be circle-free. (b) It asks itself for a figure that it has not printed yet. (c) Both verdicts lead to a contradiction, so $$\mathcal{D}$$ does not exist.

</details>

The word "circular" now explains itself: a machine that goes round in a circle. The second proof has the same skeleton as the first, a supposition and a collision. It replaces "1 is even" with a picture that is easier to believe: a machine that is waiting for its own answer.

## Part 4: The same proof in today's words

Turing's machines were meant to run for ever. Today's programs are meant to stop with a result, and the question that programmers ask is the opposite one: will this program ever stop, or does it hang? The modern form of Turing's theorem is about that question. Its usual name, the *halting problem*, is not in the paper. It came later.

> **Theorem (in today's words).** There is no program `halts` that takes the text of any program p and any input x, always answers after finitely many steps, and answers "yes" exactly when p stops on the input x.

The proof builds one small program from the supposed `halts`:

```text
contrary(p):
    if halts(p, p) answers "yes":  loop for ever
    otherwise:                     stop
```

It asks whether the program p would stop when it is given its own text as input, and then does the opposite.

**12.** (a) Run `contrary` on its own text. Suppose `halts(contrary, contrary)` answers "yes". What does `contrary(contrary)` do? Suppose it answers "no". What happens then? (b) Write out the proof: the supposition, the cases, the collision. (c) Where is the diagonal?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *Answer "yes"*, which claims that `contrary(contrary)` stops: then the first line sends `contrary(contrary)` into a loop for ever. It does not stop. The answer was wrong. *Answer "no"*, which claims that it does not stop: then `contrary(contrary)` takes the second line and stops. The answer was wrong again.

(b) Suppose, for a contradiction, that a program `halts` exists as described. Then `contrary` is a program too. Since `halts` always answers, it gives an answer for the program `contrary` with the input `contrary`. By (a), if the answer is "yes" it is wrong, and if the answer is "no" it is wrong. But `halts` was supposed to answer correctly for every program and every input. Contradiction. So there is no such program. ∎

(c) Make a table with a row for every program and a column for every input text. Write "stops" or "runs for ever" in each cell. Programs are texts, so each program is also one of the inputs, and the cells "program p on input p" form the diagonal. `contrary` is built to differ from every program p in the cell for input p: it stops where p on p runs for ever, and the other way round. So `contrary` can be no row of the table. But it is a program, and every program has a row. It is Cantor's $$E_0$$ once more, and this time it does belong to the set, if `halts` exists.

**Answer:** both answers of `halts` are wrong for `contrary` on itself, so `halts` cannot exist.

</details>

## Part 5: Out of the lab

**13.** A company advertises a tool: "It examines any program, always finishes with a clear yes or no, finds every infinite loop, and never raises a false alarm." (a) What does the theorem say about this claim? (b) Real tools of this kind exist and are useful. Which of the promises does each of these give up? Tool A stops its analysis after one minute and reports "do not know". Tool B warns about every loop for which it cannot show that it ends. Tool C only reports loops that it can prove to be endless. (c) Does the theorem say that nobody can tell whether a particular program stops?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The claim is the program `halts` (write the input into the program as a first line): an answer for every program, after finitely many steps, and always right. The theorem says that no such program exists. The advertisement cannot be true as it stands.

(b) Tool A gives up the clear yes or no: sometimes it says "do not know". Tool B gives up "never a false alarm": it will warn about some loops that do end. Tool C gives up "finds every infinite loop": it stays silent about the endless loops that it cannot prove endless. The theorem says that at least one of the three promises must go. It leaves the choice open.

(c) No. That would be a mistake about quantifiers. The theorem says: there is no *single* program that answers correctly for *every* program and input. It does not say that there is a program for which the question cannot be answered. For a great many programs the answer is easy: a program without loops, in which nothing calls itself, stops. The statement refuted is "there is one method for all cases", and not "for each case there is a method".

**Answer:** (a) The claim is impossible. (b) A: always answering. B: no false alarms. C: finding every loop. (c) No, only that no one method works for all.

</details>

## What to take from this lab

- **A proof by contradiction is read in three questions.** What exactly is supposed? What is built from it? What collides with what? You answered them for Cantor's claim of a complete list, for the argument that Turing rejects, and for both of Turing's proofs.
- **A recipe that produces a new object proves something only if the object belongs where it must.** The diagonal recipe always gives a sequence that is missing from the list. That is a contradiction for all sequences, no contradiction for the sequences that end in m, and a contradiction for computable sequences only under an extra supposition. One line decided each case.
- **Test an argument where it ought to fail.** Problem 6 ran Cantor's proof on a set that can be listed. If a proof "works" there as well, it is wrong. If it stops, you learn which line carries it.
- **A faulty proof can be turned round.** The argument that Turing quotes fails as a proof of its own conclusion. With its unjustified line made into the supposition, it becomes a sound proof that the supposition is false.
- **Watch the order of the quantifiers.** "For every list a missing sequence" is not "a sequence missing from every list". "No one method for all programs" is not "a program for which there is no method".

## Read the originals

Cantor's paper is four pages. The argument with m and w comes first in it, and you now know all of it. English translations are printed in collections of sources on the history of mathematics.

Turing's paper is long, and most of it is the careful construction of his machines. With this lab you can read the first two pages of section 8, "Application of the diagonal process", from "It may be thought that arguments which prove that the real numbers are not enumerable" to "we conclude that there can be no machine $$\mathcal{D}$$". Turing uses a few abbreviations: D.N for the description number of a machine, S.D for its "standard description", which is the same thing written with letters, and $$\mathcal{U}$$ for his universal machine, a machine that can run any other machine from its description.

## In code

Optional. Nothing later depends on it.

Cantor's recipe is a single line of code. The program applies it to the six rows of the figure.

```python
def diagonal(rows):
    """A string that differs from row n at position n, for every row."""
    return "".join("w" if row[n] == "m" else "m" for n, row in enumerate(rows))


if __name__ == "__main__":
    rows = ["mmmmmm", "wwwwww", "mwmwmw", "wmmwmm", "mmwwmw", "wmwwwm"]
    new = diagonal(rows)
    print(new)
    print(all(new != row for row in rows))
    print(diagonal([new] + rows[:5]))
```

It prints `wmwmww`, then `True`, then `mwmmwm`: problems 3 and 5.

**A small task.** Write a function `position(p, q)` for the list of fractions in problem 2, and a function `fraction_at(n)` that goes the other way. Check them on $$\frac{2}{3}$$ and $$\frac{3}{7}$$.

<details class="check" markdown="1">
<summary>Answer</summary>

```python
def position(p, q):
    s = p + q
    return (s - 2) * (s - 1) // 2 + p


def fraction_at(n):
    s = 2
    while n > s - 1:  # the group with the sum s holds s - 1 fractions
        n -= s - 1
        s += 1
    return n, s - n


if __name__ == "__main__":
    print(position(2, 3), position(3, 7))
    print(fraction_at(8), fraction_at(39))
    print(all(position(*fraction_at(n)) == n for n in range(1, 10_000)))
```

It prints `8 39`, then `(2, 3) (3, 7)`, then `True`. The last line checks that the two functions undo each other for the first ten thousand positions. That is a test, and not a proof. The proof is the formula of problem 2 (c).

</details>
