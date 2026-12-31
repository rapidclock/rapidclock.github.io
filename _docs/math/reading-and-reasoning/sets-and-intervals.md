---
title: "Sets and Intervals"
description: "The vocabulary for collections: membership, subsets, union, intersection and difference, the number sets, set-builder notation and intervals. Afterwards you can write a described collection as a set, count without counting twice, and read lines such as 'let x be in R^d'."
level: Beginner
time: 100 min
math: true
prereqs:
  - /math/reading-and-reasoning/reading-a-formula-aloud/
  - /math/algebra-refresher/inequalities-and-absolute-value/
next:
  - /math/reading-and-reasoning/statements/
---

## The problem

A clinic looks at 200 patient records from one week of the flu season. 90 patients had a cough. 70 had a fever. 40 had both. How many had neither?

The quick answer: take the patients with a cough and the patients with a fever away from the total. $$200 - 90 - 70 = 40$$.

Test it. If 40 patients had neither, then 160 had at least one of the two. But look at who they are:

```text
cough only        90 − 40  =   50
cough and fever               40
fever only        70 − 40  =   30
                              ---
at least one                  120     and not 160
```

The 40 patients with both symptoms are in the 90 and also in the 70. The quick answer took them away twice. The true number with neither is $$200 - 120 = 80$$, twice the quick answer.

Words such as "and", "or", "both" and "neither" describe collections of things, and collections overlap. Everyday language handles overlaps badly. Mathematics has a small, exact vocabulary for them, and nearly every text from here on is written in it.

**How do you describe a collection exactly, so that you can combine collections and count what is in them without counting anything twice?**

## Building the idea

### Step 1: A set is a collection, and all that matters is what is in it

A **set** is a collection of things, taken as one object. The things are its **elements**. The simplest way to write a set is to list its elements between curly brackets:

$$A = \{2, 3, 5, 7\}$$

"3 is an element of A" is written $$3 \in A$$, and "4 is not" is written $$4 \notin A$$. Read $$\in$$ as "is in".

Only one question can be asked of a set: is this thing in it or not? Two things follow.

- **Order does not matter.** $$\{2, 3, 5, 7\}$$ and $$\{7, 5, 3, 2\}$$ are the same set.
- **Repeats do not matter.** $$\{2, 2, 3\}$$ and $$\{2, 3\}$$ are the same set. A thing is in or out. It cannot be in twice.

The number of elements is written with bars: $$\lvert A \rvert = 4$$. They are the same bars as for the absolute value. What stands between them decides: around a set they count, around a number they measure its distance from 0. The set with no elements at all is the **empty set**, written $$\varnothing$$ or $$\{\}$$. It is to sets what 0 is to numbers, and it is just as useful: "the set of patients with a temperature above 45 °C" is a perfectly good set. It is empty.

Elements can be anything: numbers, people, points, even other sets. Sets are usually named with capital letters and their elements with small ones, as in $$x \in A$$.

### Step 2: A set inside a set

B is a **subset** of A if every element of B is also in A. Written: $$B \subseteq A$$. For example $$\{3, 7\} \subseteq \{2, 3, 5, 7\}$$.

Every set is a subset of itself, and the empty set is a subset of every set. That second fact sounds odd. Read the definition: "every element of $$\varnothing$$ is in A" can only fail if you can show an element of $$\varnothing$$ that is missing from A. There is none to show.

You will also meet the sign $$\subset$$ without the lower line. Authors disagree about it. For some it means the same as $$\subseteq$$. For others it means "a subset, but not equal". Look for the place where the text says which. This track writes $$\subseteq$$.

Keep "is in" and "is a subset of" apart. $$3 \in \{2, 3, 5\}$$ is about a thing. $$\{3\} \subseteq \{2, 3, 5\}$$ is about a collection that happens to hold one thing. A bag with one apple in it is not an apple.

Two sets are **equal** when they have the same elements, that is, when each is a subset of the other.

### Step 3: Making new sets from old ones

Draw each set as a region. Overlapping regions show every case at once. Such a drawing is called a Venn diagram.

{% include figure.html name="sets-operations" caption="Four ways to make a new set. Each one corresponds to a small word: or, and, but not, not." %}

| Written | Say | It contains | The small word |
| --- | --- | --- | --- |
| $$A \cup B$$ | A union B | everything that is in A or in B, or in both | or |
| $$A \cap B$$ | A intersect B | everything that is in A and also in B | and |
| $$A \setminus B$$ | A without B | everything that is in A but not in B | but not |
| $$A^c$$ | the complement of A | everything that is not in A | not |

The complement needs a frame. "Everything that is not a patient with a cough" could include the moon. So the text fixes a **universe** first, here the 200 records, and the complement is taken inside it.

To remember which sign is which: $$\cup$$ looks like a cup that collects everything, and like the U of union. If two sets share nothing, $$A \cap B = \varnothing$$, they are called **disjoint**.

With $$A = \{1, 2, 3, 4\}$$ and $$B = \{3, 4, 5\}$$:

$$\begin{aligned} A \cup B &= \{1, 2, 3, 4, 5\}, & A \cap B &= \{3, 4\}, \\[4pt] A \setminus B &= \{1, 2\}, & B \setminus A &= \{5\} \end{aligned}$$

### Step 4: Counting without counting twice

Now the clinic. Let C be the set of patients with a cough and F the set with a fever. The problem gives $$\lvert C \rvert = 90$$, $$\lvert F \rvert = 70$$ and $$\lvert C \cap F \rvert = 40$$, and asks for the number outside $$C \cup F$$.

{% include figure.html name="sets-clinic" caption="Fill in the overlap first, then work outwards. The three regions inside the circles do not overlap, so their numbers may be added." %}

The picture has three regions inside the circles, and they are disjoint. Their numbers add up to $$50 + 40 + 30 = 120$$. The same number comes out in one line if you add the two sets and take the overlap away once, because adding counted it twice:

$$\begin{aligned} \lvert C \cup F \rvert &= \lvert C \rvert + \lvert F \rvert - \lvert C \cap F \rvert \\[4pt] &= 90 + 70 - 40 \\[4pt] &= 120 \end{aligned}$$

So $$200 - 120 = 80$$ patients had neither.

### Step 5: The sets of numbers

Four sets of numbers have fixed names, written in a letter with a double stroke.

| Sign | Name | What is in it |
| --- | --- | --- |
| $$\mathbb{N}$$ | the natural numbers | 1, 2, 3, ..., the numbers for counting |
| $$\mathbb{Z}$$ | the integers | ..., −2, −1, 0, 1, 2, ..., the whole numbers (Z for German *Zahlen*, numbers) |
| $$\mathbb{Q}$$ | the rational numbers | all fractions $$\frac{p}{q}$$ of integers with $$q \neq 0$$ (Q for quotient) |
| $$\mathbb{R}$$ | the real numbers | every point of the number line |

{% include figure.html name="sets-numbers" caption="Each set of numbers lies inside the next. The numbers shown are in the box where they first appear." %}

Each lies inside the next: $$\mathbb{N} \subseteq \mathbb{Z} \subseteq \mathbb{Q} \subseteq \mathbb{R}$$. Every integer is a fraction with denominator 1, and every fraction is a point of the line. The real numbers that are not fractions, such as $$\sqrt{2}$$ and $$\pi$$, are called **irrational**. That $$\sqrt{2}$$ really is not a fraction is proved in [lesson 2.7](/math/reading-and-reasoning/contradiction-and-contrapositive/). A fifth set, the complex numbers $$\mathbb{C}$$, is the subject of Stage 7.

One warning. **Authors disagree about whether 0 belongs to the natural numbers.** In this track $$\mathbb{N}$$ starts at 1, and $$\mathbb{N}_0$$ means "with 0". Many texts, above all in computer science, start $$\mathbb{N}$$ at 0. When it matters, look for the place where the text says which.

### Step 6: Describing a set by a condition

Most sets are too large to list. Then you describe them: take a known set and keep the elements that pass a test.

$$\{x \in \mathbb{R} : x^2 < 4\}$$

Read it: "the set of all real numbers x **such that** x squared is less than 4". The part before the colon says where the candidates come from. The part after it is the test. Some authors write a vertical bar in place of the colon. It means the same. This way of writing is called **set-builder notation**.

There is a second form, in which the first part is an expression and the second part says where its letters run:

$$\{2k + 1 : k \in \mathbb{Z}\}$$

Read it: "the set of all numbers $$2k + 1$$, where k runs through the integers". Those are the odd numbers. The first form filters a set. The second form produces a set: put in every allowed value of k and collect the results. Two values of k may give the same result. Then it is in the set once, as always: $$\{k^2 : k \in \{-1, 0, 1\}\} = \{0, 1\}$$.

To understand a set written in either form, do what the last lesson said to do with any formula: put small numbers in. Is 1 in the first set? $$1^2 = 1 < 4$$: yes. Is −3? $$9 < 4$$ is false: no. For the second set, $$k = 0, 1, -1$$ give 1, 3 and −1.

### Step 7: Intervals

The set $$\{x \in \mathbb{R} : x^2 < 4\}$$ is all numbers between −2 and 2, without the two ends. Stretches of the number line like this one are so common that they have a notation of their own. A square bracket means "this end belongs to the set". A round bracket means "it does not".

| Interval | As a condition | On the line |
| --- | --- | --- |
| $$[a, b]$$ | $$a \le x \le b$$ | both ends filled: a **closed** interval |
| $$(a, b)$$ | $$a < x < b$$ | both ends hollow: an **open** interval |
| $$[a, b)$$ | $$a \le x < b$$ | left end filled, right end hollow |
| $$(a, \infty)$$ | $$x > a$$ | runs off to the right without end |
| $$(-\infty, b]$$ | $$x \le b$$ | runs off to the left without end |

The sign $$\infty$$, "infinity", is not a number. It says that the interval has no end on that side. Because there is no last number there to include, infinity always gets a round bracket.

{% include figure.html name="sets-intervals" caption="Two intervals and what the set operations make of them. Watch the ends: 3 belongs to A but not to B, and 5 belongs to B but not to A." %}

Intervals are sets, so they can be combined with $$\cup$$, $$\cap$$ and $$\setminus$$. The solutions of the inequalities in [lesson 1.5](/math/algebra-refresher/inequalities-and-absolute-value/) are intervals, or unions of intervals:

$$\begin{aligned} \lvert x - 3 \rvert \le 2 \ &\text{ describes } \ [1, 5] \\[4pt] \lvert x - 3 \rvert > 2 \ &\text{ describes } \ (-\infty, 1) \cup (5, \infty) \end{aligned}$$

### Step 8: Pairs, the plane, and lists of numbers

Sometimes order does matter: a point in the plane is "3 across, 2 up", and that is not the same point as "2 across, 3 up". An **ordered pair** $$(3, 2)$$ records two things and their order. Unlike in a set, $$(3, 2) \neq (2, 3)$$.

The set of all pairs with the first entry from A and the second from B is written $$A \times B$$, "A cross B". With $$A = \{1, 2\}$$ and $$B = \{x, y, z\}$$ it has $$2 \times 3 = 6$$ elements: $$(1, x), (1, y), (1, z), (2, x), (2, y), (2, z)$$.

The most important case is $$\mathbb{R} \times \mathbb{R}$$, written $$\mathbb{R}^2$$: all pairs of real numbers, which is the coordinate plane of [lesson 1.6](/math/algebra-refresher/lines/). In the same way $$\mathbb{R}^3$$ is all triples, which is space, and $$\mathbb{R}^n$$ is the set of all lists of n real numbers. So the line "let $$x \in \mathbb{R}^{768}$$", which opens many a paper on machine learning, says nothing more than: x is a list of 768 real numbers.

The notation $$(3, 5)$$ can mean a pair or an open interval. Mathematics has only so many brackets. The text around it always decides: "the point $$(3, 5)$$" or "for x in $$(3, 5)$$".

## Why it works

**Why the overlap is subtracted exactly once.** Cut $$A \cup B$$ into its three disjoint regions, and call their sizes p (only A), q (both) and r (only B). Then

$$\begin{aligned} \lvert A \rvert + \lvert B \rvert &= (p + q) + (q + r) \\[4pt] &= (p + q + r) + q \\[4pt] &= \lvert A \cup B \rvert + \lvert A \cap B \rvert \end{aligned}$$

Adding the two sets counts the overlap q twice. Taking it away once repairs that:

$$\lvert A \cup B \rvert = \lvert A \rvert + \lvert B \rvert - \lvert A \cap B \rvert$$

The quick answer in the problem did the opposite of repairing. It subtracted both sets from the total and so removed q twice.

The formula holds whenever the sets are finite, and it has a useful special case: if A and B are disjoint, then q is 0 and the sizes simply add. Counting by cutting into disjoint pieces and adding is the idea behind all of the counting in Stage 5, and behind the rules for probabilities in Stage 14, where "size" becomes "chance".

**Why two brackets are needed for intervals.** Between any two different real numbers there are more real numbers. So the set of all x with $$x < 5$$ has no largest element: whichever number below 5 you name, the number halfway between it and 5 is larger and still below 5. The stretch ends at 5 without containing its end. The round bracket is the way to write down an end that is not there.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** For any question about overlapping collections, draw the regions, write a number into the innermost one first, and work outwards. Only numbers of regions that do not overlap may be added. Every counting formula for sets is this picture written in one line.
</div>

## Worked by hand

### Example 1: Two intervals, and every way to combine them

Let $$A = [-2, 5)$$ and $$B = (3, 8]$$. Find $$A \cap B$$, $$A \cup B$$, $$A \setminus B$$ and $$B \setminus A$$.

**Asked.** Four sets, each written as an interval.

**Plan.** Draw both on one number line, as in the figure of Step 7. Then read off each stretch. The inner parts are easy. The work is at the four ends, −2, 3, 5 and 8, and for each end and each result the question is the same: does this number pass the test?

**Work.** Write the two tests: x is in A if $$-2 \le x < 5$$, and x is in B if $$3 < x \le 8$$.

- $$A \cap B$$, in both: the stretches overlap between 3 and 5. Is 3 in both? It is in A, but B excludes it: no. Is 5 in both? A excludes it: no. So $$A \cap B = (3, 5)$$.
- $$A \cup B$$, in at least one: everything from −2 to 8. Both ends belong to one of the sets. The points 3 and 5 in the middle are each in one of the sets as well. So $$A \cup B = [-2, 8]$$.
- $$A \setminus B$$, in A but not in B: from −2 up to where B begins. Is 3 itself included? It is in A and not in B: yes. So $$A \setminus B = [-2, 3]$$.
- $$B \setminus A$$, in B but not in A: from where A ends up to 8. Is 5 included? It is in B and not in A: yes. So $$B \setminus A = [5, 8]$$.

**Close.** Test a few numbers against the original tests. $$x = 4$$: in A and in B, so it must be in the intersection $$(3, 5)$$, and it is. $$x = 3$$: in A only, so it must be in $$A \setminus B = [-2, 3]$$, and it is. $$x = 5$$: in B only, and it is in $$[5, 8]$$. A second check is that the three pieces fit together without gap or overlap: $$[-2, 3]$$, then $$(3, 5)$$, then $$[5, 8]$$ make up $$[-2, 8]$$, the union.

Notice how the brackets flipped. B does not contain 3, and that is exactly why "A without B" does contain it.

### Example 2: From a description to a set

Write each collection as a set: (a) the odd whole numbers between 10 and 20, (b) all real numbers x for which $$\dfrac{\sqrt{x - 2}}{x - 5}$$ can be computed.

**Asked.** Two sets, in a notation that leaves no doubt about what is in them.

**Plan.** For (a), list the elements, then find a condition that picks out exactly these. For (b), collect every condition that x must meet, and intersect them.

<details class="check" markdown="1">
<summary>Your move: write (a) as a list, in the filter form and in the producing form. Then open.</summary>

As a list: $$\{11, 13, 15, 17, 19\}$$.

In the filter form: $$\{n \in \mathbb{Z} : 10 < n < 20 \text{ and } n \text{ is odd}\}$$.

In the producing form: odd numbers are $$2k + 1$$. The smallest, 11, needs $$k = 5$$, and the largest, 19, needs $$k = 9$$. So the set is $$\{2k + 1 : k \in \mathbb{Z},\ 5 \le k \le 9\}$$.

All three are the same set, because they have the same elements.

</details>

<details class="check" markdown="1">
<summary>Your move: for (b), which two things can go wrong when you compute the fraction? Write each as a condition, then combine them. Then open.</summary>

The root needs a number that is not negative: $$x - 2 \ge 0$$, so $$x \ge 2$$. That is the interval $$[2, \infty)$$.

The denominator must not be zero: $$x \neq 5$$.

Both must hold, so take the first set without the point 5:

$$[2, \infty) \setminus \{5\} = [2, 5) \cup (5, \infty)$$

</details>

**Close.** Put numbers in. For (a), 15 is in all three forms and 14 is in none. For (b): $$x = 2$$ gives $$\frac{0}{-3} = 0$$, fine. $$x = 1$$ gives the root of −1: not allowed, and 1 is not in the set. $$x = 5$$ gives a division by zero: not allowed, and 5 is not in the set. $$x = 6$$ gives $$\frac{2}{1}$$, fine.

The set in (b) is called the *domain* of the expression. Stage 3 starts with it.

### Example 3: When the numbers do not settle the answer

The statistics page of a website says: 70% of visitors use a phone, and 60% have dark mode switched on. The product manager asks: "So what share of our visitors use a phone with dark mode?"

Here is the plan. Work it before you open the solution.

**Plan.** Let P be the set of visitors on a phone and D the set with dark mode, as shares of all visitors. Write down the formula of Step 4 and see what it can tell you about $$\lvert P \cap D \rvert$$. Ask what the largest and the smallest possible overlap is.

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** The share of visitors in $$P \cap D$$, in percent.

**Work.** The formula of Step 4, solved for the overlap:

$$\begin{aligned} \lvert P \cap D \rvert &= \lvert P \rvert + \lvert D \rvert - \lvert P \cup D \rvert \\[4pt] &= 70 + 60 - \lvert P \cup D \rvert \end{aligned}$$

The page does not say how large the union is. So there is **too little information** for one answer. But the union cannot be just anything:

- It cannot be more than all visitors, 100%. Then the overlap is at least $$130 - 100 = 30$$.
- It cannot be less than the larger of the two sets, 70%. Then the overlap is at most $$130 - 70 = 60$$. That is the case in which every dark-mode user is on a phone.

{% include figure.html name="sets-overlap-range" caption="The same two shares, 70% and 60%, with the smallest and the largest overlap that they allow." %}

Every value from 30% to 60% is possible, and the two numbers on the page cannot tell them apart.

**What would settle it.** One more number. Suppose the page also said: 15% of visitors use neither a phone nor dark mode. Then the union is 85%, and the overlap is $$130 - 85 = 45$$%.

**The wrong turn** is to multiply: 70% of 60% is 42%. Multiplying is right only if dark mode is exactly as common among phone users as among everybody else. Nothing on the page says so, and for real visitors it is rarely true. *How to notice:* the product gives one number where the data allow a whole range. Ask what the extreme cases are before you compute anything.

**Answer:** it cannot be said from these two numbers. The share is somewhere between 30% and 60%. With the extra fact that 15% use neither, it is 45%.

</details>

## What people get wrong

- **"Or" taken to exclude "both".** $$A \cup B$$ contains what is in A, in B, or in both. *How to notice:* the overlap region is part of the union in the picture.
- **Adding the sizes of overlapping sets.** 90 with a cough and 70 with a fever are not 160 patients. *How to notice:* a total larger than the universe, or a region that gets a negative number.
- **$$\in$$ and $$\subseteq$$ mixed up.** $$3 \in \{1, 2, 3\}$$, but $$\{3\} \subseteq \{1, 2, 3\}$$. Elements are in a set. Sets are subsets of a set.
- **$$\{0, 1\}$$, $$[0, 1]$$ and $$(0, 1)$$ taken for the same thing.** The first has two elements. The second is a whole stretch of the line with its ends. The third is the stretch without its ends, or, in another context, a point of the plane.
- **A square bracket next to infinity.** $$[2, \infty]$$ is not an interval of real numbers, because $$\infty$$ is not a number that could be included.
- **The empty set written as $$\{\varnothing\}$$ or as $$\{0\}$$.** $$\varnothing$$ has no elements. $$\{\varnothing\}$$ has one, namely the empty set, and $$\{0\}$$ has one, the number 0. An empty bag is not the same as a bag with an empty bag in it.
- **Half of the solutions of a condition forgotten.** $$\{x \in \mathbb{R} : x^2 > 4\}$$ is not $$(2, \infty)$$. *How to notice:* test a negative number.
- **Assuming that 0 is, or is not, a natural number.** Check what the text in front of you says.

## Your turn

Draw a picture for every problem that has an overlap or a number line in it.

### Warm-up

**1.** List the elements of each set.
(a) $$\{x \in \mathbb{Z} : x^2 \le 9\}$$ (b) $$\{n \in \mathbb{N} : n \text{ divides } 12\}$$ (c) $$\{2^k : k \in \{0, 1, 2, 3\}\}$$ (d) $$\{x \in \mathbb{R} : x^2 = -1\}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The integers whose square is at most 9: $$\{-3, -2, -1, 0, 1, 2, 3\}$$. Seven elements. The negative ones are easy to forget.

(b) $$\{1, 2, 3, 4, 6, 12\}$$

(c) Put each k in: $$\{1, 2, 4, 8\}$$

(d) No real number has a negative square: $$\varnothing$$

**Check.** (a) Test the ends: $$(-3)^2 = 9 \le 9$$ passes, and $$4^2 = 16$$ fails. (b) $$12 = 1 \times 12 = 2 \times 6 = 3 \times 4$$: the divisors come in pairs, three pairs, six divisors.

**Answer:** (a) $$\{-3, -2, -1, 0, 1, 2, 3\}$$, (b) $$\{1, 2, 3, 4, 6, 12\}$$, (c) $$\{1, 2, 4, 8\}$$, (d) the empty set.

</details>

**2.** True or false?
(a) $$3 \in \{1, 2, 3\}$$ (b) $$\{3\} \in \{1, 2, 3\}$$ (c) $$\{3\} \subseteq \{1, 2, 3\}$$ (d) $$\varnothing \subseteq \{1, 2, 3\}$$ (e) $$0 \in \varnothing$$ (f) $$\{1, 2\} = \{2, 1, 1\}$$ (g) $$\lvert \{5, 5, 7\} \rvert = 3$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. 3 is one of the listed elements.

(b) False. The elements of the set are the numbers 1, 2 and 3. The set $$\{3\}$$ is not one of them.

(c) True. Every element of $$\{3\}$$, and there is only one, is in $$\{1, 2, 3\}$$.

(d) True. The empty set is a subset of every set.

(e) False. The empty set has no elements, so 0 is not one.

(f) True. Order and repeats do not matter. Both sets have exactly the elements 1 and 2.

(g) False. The set is $$\{5, 7\}$$ and has 2 elements.

**Answer:** true, false, true, true, false, true, false.

</details>

**3.** Let $$A = \{1, 2, 3, 4, 5, 6\}$$, $$B = \{4, 5, 6, 7, 8\}$$ and $$C = \{2, 4, 6, 8\}$$. Find (a) $$A \cap B$$, (b) $$A \cup C$$, (c) $$A \setminus B$$, (d) $$(A \cap B) \cup C$$, (e) $$B \setminus (A \cup C)$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) In both: $$\{4, 5, 6\}$$

(b) In at least one: $$\{1, 2, 3, 4, 5, 6, 8\}$$

(c) In A but not in B: $$\{1, 2, 3\}$$

(d) Brackets first. $$A \cap B = \{4, 5, 6\}$$, and its union with C is $$\{2, 4, 5, 6, 8\}$$.

(e) Brackets first. $$A \cup C = \{1, 2, 3, 4, 5, 6, 8\}$$. The only element of B that is missing from it is 7: $$\{7\}$$.

**Check.** Count with the formula: $$\lvert A \cup C \rvert = \lvert A \rvert + \lvert C \rvert - \lvert A \cap C \rvert = 6 + 4 - 3 = 7$$, and the list in (b) has 7 elements.

**Answer:** (a) $$\{4, 5, 6\}$$, (b) $$\{1, 2, 3, 4, 5, 6, 8\}$$, (c) $$\{1, 2, 3\}$$, (d) $$\{2, 4, 5, 6, 8\}$$, (e) $$\{7\}$$.

</details>

**4.** Write each set of real numbers as an interval, or as a union of intervals.
(a) $$-1 \le x < 4$$ (b) $$x > 2$$ (c) $$\lvert x - 3 \rvert \le 2$$ (d) $$\lvert x + 1 \rvert > 3$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$[-1, 4)$$

(b) $$(2, \infty)$$

(c) x is within 2 of 3: from 1 to 5, ends included. $$[1, 5]$$

(d) x is more than 3 away from −1: below −4 or above 2. $$(-\infty, -4) \cup (2, \infty)$$

**Check.** Test one number inside and one end. (c): $$x = 5$$ gives $$\lvert 2 \rvert = 2 \le 2$$, included. (d): $$x = 2$$ gives $$\lvert 3 \rvert = 3$$, which is not greater than 3, so 2 is excluded, and $$x = -5$$ gives 4, included.

**Answer:** (a) $$[-1, 4)$$, (b) $$(2, \infty)$$, (c) $$[1, 5]$$, (d) $$(-\infty, -4) \cup (2, \infty)$$.

</details>

**5.** Simplify.
(a) $$(-\infty, 4] \cap (1, \infty)$$ (b) $$[0, 2] \cap [2, 5]$$ (c) $$[0, 2) \cap [2, 5]$$ (d) $$(0, 3) \cup [2, 7)$$ (e) $$\mathbb{R} \setminus [-1, 1]$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Above 1 and at most 4: $$(1, 4]$$

(b) The two intervals share exactly one point: $$\{2\}$$

(c) Now the first interval does not contain 2, and nothing else is shared: $$\varnothing$$

(d) The intervals overlap between 2 and 3, so together they are one stretch: $$(0, 7)$$

(e) Everything outside the closed stretch from −1 to 1. The ends belong to what is removed: $$(-\infty, -1) \cup (1, \infty)$$

**Check.** (b) and (c) differ only in one bracket, and the results differ: a set with one point against the empty set. Ends matter.

**Answer:** (a) $$(1, 4]$$, (b) $$\{2\}$$, (c) $$\varnothing$$, (d) $$(0, 7)$$, (e) $$(-\infty, -1) \cup (1, \infty)$$.

</details>

**6.** For each number, name the smallest of the sets $$\mathbb{N}$$, $$\mathbb{Z}$$, $$\mathbb{Q}$$, $$\mathbb{R}$$ that contains it, with $$\mathbb{N}$$ starting at 1.
(a) −5 (b) $$\frac{3}{4}$$ (c) $$\sqrt{2}$$ (d) 0.333... (e) $$\sqrt{16}$$ (f) $$\pi$$ (g) 0 (h) $$2.5 \times 10^3$$ (i) $$-\frac{8}{2}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\mathbb{Z}$$. A negative whole number.

(b) $$\mathbb{Q}$$. A fraction that is not whole.

(c) $$\mathbb{R}$$. Not a fraction.

(d) $$\mathbb{Q}$$. It is $$\frac{1}{3}$$. A decimal that repeats for ever is always a fraction.

(e) $$\mathbb{N}$$. It is 4. What counts is the number, and not how it is written.

(f) $$\mathbb{R}$$. Not a fraction.

(g) $$\mathbb{Z}$$, because here $$\mathbb{N}$$ starts at 1.

(h) $$\mathbb{N}$$. It is 2,500.

(i) $$\mathbb{Z}$$. It is −4.

**Answer:** Z, Q, R, Q, N, R, Z, N, Z.

</details>

### In the wild

**7.** A music service has 1,200 subscribers. In one month 780 of them played at least one pop track, 540 played at least one rock track, and 310 played both. How many played (a) pop or rock, (b) neither, (c) pop but no rock?

<details class="check" markdown="1">
<summary>Solution</summary>

Let P and R be the two sets. Start in the overlap, 310, and work outwards.

(a) $$\lvert P \cup R \rvert = 780 + 540 - 310 = 1{,}010$$

(b) $$1{,}200 - 1{,}010 = 190$$

(c) $$\lvert P \setminus R \rvert = 780 - 310 = 470$$

**Check.** The four disjoint regions must add up to all subscribers: pop only 470, both 310, rock only $$540 - 310 = 230$$, neither 190. $$470 + 310 + 230 + 190 = 1{,}200$$.

**Answer:** (a) 1,010, (b) 190, (c) 470 subscribers.

</details>

**8.** The data sheet of a battery says: charging is allowed at temperatures from 0 °C to 45 °C, and discharging from −20 °C to 60 °C, ends included. (a) Write both ranges as intervals. (b) At which temperatures may the battery be used but not charged? (c) A phone has been lying in a car at −5 °C. Which of your sets contains this temperature?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Charging: $$C = [0, 45]$$. Discharging: $$D = [-20, 60]$$. Note that $$C \subseteq D$$.

(b) In D but not in C:

$$D \setminus C = [-20, 0) \cup (45, 60]$$

The ends 0 and 45 belong to C, so they are removed, and the brackets next to them become round.

(c) −5 is in D and not in C. So it is in D and also in the set of (b), in its first piece $$[-20, 0)$$. The phone may be used, and it must not be charged until it has warmed up.

**Check.** Test the ends against the data sheet. At 0 °C charging is allowed, so 0 must not be in the answer to (b), and it is not. At −20 °C the battery may be discharged and not charged, so −20 must be in it, and it is.

**Answer:** (a) $$[0, 45]$$ and $$[-20, 60]$$, (b) $$[-20, 0) \cup (45, 60]$$, (c) D and the set of (b), but not C: use allowed, charging not.

</details>

**9.** For which real numbers x can each expression be computed? Write the answer as a set.
(a) $$\sqrt{9 - x^2}$$ (b) $$\dfrac{1}{x^2 - 4}$$ (c) $$\sqrt{x} + \sqrt{4 - x}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The root needs $$9 - x^2 \ge 0$$, that is $$x^2 \le 9$$, that is $$-3 \le x \le 3$$. The set is $$[-3, 3]$$.

(b) The denominator must not be zero. $$x^2 - 4 = 0$$ for $$x = 2$$ and for $$x = -2$$. The set is $$\mathbb{R} \setminus \{-2, 2\}$$, or $$(-\infty, -2) \cup (-2, 2) \cup (2, \infty)$$.

(c) Two conditions, and both must hold. The first root needs $$x \ge 0$$, the set $$[0, \infty)$$. The second needs $$4 - x \ge 0$$, the set $$(-\infty, 4]$$. "Both" is an intersection: $$[0, \infty) \cap (-\infty, 4] = [0, 4]$$.

**Check.** Ends and one point outside. (a) $$x = 3$$ gives $$\sqrt{0} = 0$$, fine, and $$x = 4$$ gives $$\sqrt{-7}$$, not allowed. (c) $$x = 4$$ gives $$2 + 0$$, fine, and $$x = 5$$ gives $$\sqrt{-1}$$ in the second root.

**Answer:** (a) $$[-3, 3]$$, (b) $$\mathbb{R} \setminus \{-2, 2\}$$, (c) $$[0, 4]$$.

</details>

**10.** Thousands of papers on machine learning start with a line like this one, in today's notation:

$$\text{Let } D = \{(x_i, y_i)\}_{i=1}^{n} \text{ with } x_i \in \mathbb{R}^d \text{ and } y_i \in \{0, 1\}.$$

(a) Say in plain words what D is. (b) Write out one possible D for $$n = 2$$ and $$d = 3$$. (c) May a $$y_i$$ be 0.5? (d) What would change if the line said $$y_i \in [0, 1]$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) D is a set of n pairs. The i below x and y is a counter that runs from 1 to n, as the marks after the closing bracket say. In each pair, the first entry $$x_i$$ is a list of d real numbers, and the second entry $$y_i$$ is either 0 or 1. In plain words: n examples, each a list of d measurements together with a yes-or-no label. Strictly, a set cannot hold the same pair twice, and a data set sometimes does. Then the authors mean a list of n pairs, and the counter i keeps the copies apart.

(b) For example $$D = \{\,((0.2,\ 1.5,\ -3),\ 1),$$ $$((4,\ 0,\ 0.7),\ 0)\,\}$$. Two pairs. In each, the first entry is a list of three numbers.

(c) No. $$\{0, 1\}$$ is the set with exactly two elements, 0 and 1.

(d) $$[0, 1]$$ is the interval: every real number from 0 to 1. Then 0.5 would be allowed, and the labels would be amounts and no longer yes or no. One pair of brackets changes the kind of problem.

**Answer:** D is a data set of n labelled examples. (c) No, (d) the labels could then be any number from 0 to 1.

</details>

**11.** A language school has 40 students. 22 take French, 18 take German and 15 take Spanish. 8 take French and German, 6 take French and Spanish, 5 take German and Spanish. These numbers include the 3 students who take all three. How many take none of the three languages?

<details class="check" markdown="1">
<summary>Solution</summary>

The 8 students with French and German are $$\lvert F \cap G \rvert$$, and that includes those who also take Spanish. Draw three overlapping circles. They make seven regions. Fill in from the inside out.

- All three: 3.
- French and German but not Spanish: $$8 - 3 = 5$$. French and Spanish but not German: $$6 - 3 = 3$$. German and Spanish but not French: $$5 - 3 = 2$$.
- French only: $$22 - 5 - 3 - 3 = 11$$. German only: $$18 - 5 - 2 - 3 = 8$$. Spanish only: $$15 - 3 - 2 - 3 = 7$$.

The seven regions are disjoint, so they add: $$3 + 5 + 3 + 2 + 11 + 8 + 7 = 39$$ students take at least one language. That leaves $$40 - 39 = 1$$.

**Check.** *Second route*, in one line. Add the three sets, take away the three overlaps of two, and add the overlap of all three back, because it was added three times and taken away three times:

$$22 + 18 + 15 - 8 - 6 - 5 + 3 = 39$$

The same.

**Answer:** one student takes none of the three.

</details>

### Stretch

**12.** Find the mistakes.
(a) "$$\{x \in \mathbb{R} : x^2 > 4\} = (2, \infty)$$"
(b) "The interval $$(1, 5)$$ has length 4 and the interval $$(3, 8)$$ has length 5, so $$(1, 5) \cup (3, 8)$$ has length 9."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Test a negative number: $$x = -3$$ gives $$9 > 4$$, so −3 is in the set, and it is not in $$(2, \infty)$$. The condition $$x^2 > 4$$ means $$\lvert x \rvert > 2$$, and that has two parts:

$$\{x \in \mathbb{R} : x^2 > 4\} = (-\infty, -2) \cup (2, \infty)$$

(b) The two intervals overlap in $$(3, 5)$$, which has length 2. The union is $$(1, 8)$$, with length 7. The rule of Step 4 holds for lengths as well as for counts: $$4 + 5 - 2 = 7$$.

**Check.** (b) directly: $$8 - 1 = 7$$.

**Answer:** (a) the negative half $$(-\infty, -2)$$ is missing. (b) The overlap of length 2 was counted twice, and the length is 7.

</details>

**13.** In a class of 30, 20 children play football and 15 play chess. (a) How many play both? Give everything that can be said. (b) Now you learn that 4 children play neither. How many play both?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) There is too little information for one number. The union has at most 30 children, so the overlap is at least $$20 + 15 - 30 = 5$$. The overlap is at most the smaller set, 15. So between 5 and 15 children play both, and every value in between is possible.

(b) Now the union is known: $$30 - 4 = 26$$. The overlap is $$20 + 15 - 26 = 9$$.

**Check.** The four regions for (b): football only 11, both 9, chess only 6, neither 4. $$11 + 9 + 6 + 4 = 30$$.

**Answer:** (a) between 5 and 15, (b) exactly 9.

</details>

**14.** (a) List all subsets of $$\{a, b, c\}$$. Do not forget the smallest and the largest. (b) How many subsets does a set with n elements have, and why? (c) How many subsets does a set with 10 elements have?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) By size: $$\varnothing$$, then $$\{a\}, \{b\}, \{c\}$$, then $$\{a, b\}, \{a, c\}, \{b, c\}$$, then $$\{a, b, c\}$$. That is $$1 + 3 + 3 + 1 = 8$$ subsets.

(b) To build a subset, go through the elements one by one and decide for each: in or out. That is 2 choices for each of n elements, and every combination of choices gives a different subset. So there are $$2 \times 2 \times \dots \times 2 = 2^n$$ subsets.

(c) $$2^{10} = 1{,}024$$

**Check.** The formula on the case that was listed: $$2^3 = 8$$. And on the smallest case: the empty set has no elements. Its only subset is itself, and $$2^0 = 1$$.

**Answer:** (a) 8 subsets, (b) $$2^n$$, because each element is either in or out, (c) 1,024.

</details>

## In a paper

> By an "aggregate" (Menge) we are to understand any collection into a whole (Zusammenfassung zu einem Ganzen) M of definite and separate objects m of our intuition or our thought.

Source: Georg Cantor, *Beiträge zur Begründung der transfiniten Mengenlehre*, Mathematische Annalen, 1895, the first sentence, in the English translation of P. Jourdain from 1915. The translator chose the word "aggregate". Today everybody says "set".

This one sentence is where the central word of this lesson gets its meaning, and each of its words does work.

- **"collection into a whole"**: many things, treated as a single object. That is why a set can get a name, M, and why a set can itself be an element of another set.
- **"definite"**: for every object it is settled whether it belongs to M or not. "The tall people in this room" is not a set until somebody says what counts as tall. "The people in this room who are taller than 1.80 m" is one.
- **"separate"**: the objects are told apart from each other, and each counts once. That is why $$\{2, 2, 3\}$$ and $$\{2, 3\}$$ are the same set.
- **"of our intuition or our thought"**: the elements may be anything that can be thought of, and not only numbers.
- **M and m**: the capital letter for the set and the small letter for its elements. The habit is at least as old as the sentence.

Cantor needed the definition for a question that sounds like a joke and is not: can one infinite set be larger than another? The paper lab of this stage follows his answer.

## In code

Optional. Nothing later depends on it.

Python has sets built in, and its notation is close to the mathematics: `|` is union, `&` is intersection, `-` is difference, and a set comprehension is set-builder notation.

```python
def regions(total, a, b):
    """The sizes of the four regions that two sets cut a universe into."""
    both = a & b
    return {
        "only the first": len(a - b),
        "both": len(both),
        "only the second": len(b - a),
        "neither": total - len(a | b),
    }


if __name__ == "__main__":
    records = range(1, 201)
    cough = set(range(1, 91))  # records 1 to 90
    fever = set(range(51, 121))  # records 51 to 120
    print(regions(len(records), cough, fever))
    print(sorted({x for x in range(-5, 6) if x * x <= 9}))
```

It prints `{'only the first': 50, 'both': 40, 'only the second': 30, 'neither': 80}` and then `[-3, -2, -1, 0, 1, 2, 3]`. Task: check the formula of problem 11 for three sets on sets of your own choice.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
def union_size(a, b, c):
    return len(a) + len(b) + len(c) - len(a & b) - len(a & c) - len(b & c) + len(a & b & c)


if __name__ == "__main__":
    a, b, c = set(range(0, 30, 2)), set(range(0, 30, 3)), set(range(0, 30, 5))
    print(union_size(a, b, c), len(a | b | c))
```

It prints `22 22`: the multiples of 2, 3 or 5 below 30, counted by the formula and counted directly.

</details>
