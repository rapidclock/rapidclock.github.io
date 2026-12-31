---
title: "Statements: And, Or, Not, If-Then"
description: "The exact meaning of the small words that hold every argument together. You learn to negate 'and' and 'or', to read 'if-then' as a promise, to tell a statement from its converse and its contrapositive, and to use 'only if', 'necessary' and 'sufficient' without guessing."
level: Beginner
time: 110 min
math: true
prereqs:
  - /math/reading-and-reasoning/sets-and-intervals/
next:
  - /math/reading-and-reasoning/quantifiers/
---

## The problem

Four cards lie on a table. Each card has a letter on one side and a number on the other. You can see one side of each.

{% include figure.html name="statements-cards" caption="Four cards. Each has a letter on one side and a number on the other." %}

Somebody makes a claim about these four cards:

> If a card has a vowel on one side, then it has an even number on the other side.

Which cards must you turn over to find out whether the claim is true? Turn as few as possible. Decide before you read on.

The most common choice is E and 4. The psychologist Peter Wason gave this puzzle to students in the 1960s, and fewer than one in ten got it right. The right answer is **E and 7**.

The card with the 4 does not matter. Turn it over: if there is a vowel behind it, the claim holds for this card. If there is a consonant behind it, the claim also holds, because it says nothing about consonants. Nothing behind the 4 can break the claim. The card with the 7 does matter. If there is a vowel behind it, here is a vowel card with an odd number, and the claim is false.

The claim is one plain sentence in everyday words, and nine out of ten people do not find what would refute it. Every theorem, every specification and every line of a proof is built from sentences of this kind.

**What exactly does "if ... then ..." claim, and what follows from it, and what does not?**

## Building the idea

### Step 1: A statement is a sentence that is true or false

A **statement** is a sentence that is either true or false. "7 is a prime number" is a statement, and it is true. "2 + 2 = 5" is a statement, and it is false. "Is 7 prime?" and "Close the door" are not statements. Nothing about them could be true or false.

Whether you *know* which of the two it is does not matter. "Somewhere in the decimals of $$\pi$$ there are fifty 9s in a row" is a statement, although nobody knows whether it is true.

"$$x > 3$$" is not a statement as it stands, because it depends on x. It becomes one when x is given a value, or when you say "for every x" or "for some x". The next lesson is about that. In this lesson, statements get capital letters such as P and Q, and all that matters about each one is whether it is true or false.

### Step 2: Not, and, or

Three small words build new statements from old ones. The tables list every case. T stands for true, F for false.

| P | Q | not P | P and Q | P or Q |
| --- | --- | --- | --- | --- |
| T | T | F | T | T |
| T | F | F | F | T |
| F | T | T | F | T |
| F | F | T | F | F |

- **not P** is true exactly when P is false.
- **P and Q** is true only when both are true.
- **P or Q** is true when at least one is true. That includes the case that both are.

The last line is where mathematics and everyday speech part. "Soup or salad?" on a menu means one of the two and not both. In mathematics "or" **always includes "both"**. "$$x < 2$$ or x is even" is true for $$x = 0$$, which is both. When a text means "one but not both", it says so in those words.

These are the same three words that built sets in the last lesson. x is in $$A \cup B$$ when "x is in A **or** x is in B". It is in $$A \cap B$$ when "x is in A **and** x is in B". It is in the complement of A when "x is **not** in A". Sets and statements are two views of one thing.

### Step 3: Saying no to "and" and to "or"

The **negation** of a statement P is the statement "not P". It is true exactly when P is false. On these pages "the opposite of P" always means this. Everyday language uses "opposite" for the other extreme: hot and cold, tall and short. The negation of "it is hot" is "it is not hot", and that includes lukewarm.

A website demands: "The password must contain a digit **and** a capital letter." When is a password rejected?

Not **only** when it lacks a digit and also lacks a capital. That is just the worst case. It is rejected as soon as one of the two demands fails:

$$\begin{aligned} &\text{not } (D \text{ and } C) \\[4pt] &\text{is the same as}\quad (\text{not } D) \text{ or } (\text{not } C) \end{aligned}$$

And the other way round. "This car park is for residents **or** for visitors with a permit, and for nobody else." You may *not* park when you are not a resident **and** not a visitor with a permit:

$$\begin{aligned} &\text{not } (R \text{ or } V) \\[4pt] &\text{is the same as}\quad (\text{not } R) \text{ and } (\text{not } V) \end{aligned}$$

So **negating swaps "and" with "or"**, and each part gets its own "not". These two rules are called De Morgan's laws. You have met the second one already: in the clinic of the last lesson, the 80 patients with "neither a cough nor a fever" were those with no cough *and* no fever, the complement of $$C \cup F$$.

A table settles such a rule for good, because it tries every case:

| D | C | D and C | not (D and C) | not D | not C | (not D) or (not C) |
| --- | --- | --- | --- | --- | --- | --- |
| T | T | T | F | F | F | F |
| T | F | F | T | F | T | T |
| F | T | F | T | T | F | T |
| F | F | F | T | T | T | T |

The fourth column and the last column agree in every row. Two statements that agree in every case are called **equivalent**: they say the same thing in different words.

### Step 4: If-then is a promise

Your manager says: "If you finish the report today, then you get Friday off." Call "you finish the report today" P, and "you get Friday off" Q. In which of the four cases has the manager broken the promise?

| You finish today (P) | You get Friday off (Q) | Was the promise kept? |
| --- | --- | --- |
| yes | yes | kept |
| yes | no | **broken** |
| no | yes | kept: nobody said that this could not happen |
| no | no | kept: the promise was about finishing, and you did not |

The promise is broken in one case only: you did your part, and the reward did not come. If you do not finish, the manager can do anything at all without having lied.

Mathematics reads every "if P, then Q" exactly like this. It is written $$P \Rightarrow Q$$ and read "P implies Q". P is the **if-part** and Q the **then-part**.

| P | Q | $$P \Rightarrow Q$$ |
| --- | --- | --- |
| T | T | T |
| T | F | F |
| F | T | T |
| F | F | T |

Three things are worth saying aloud.

- $$P \Rightarrow Q$$ does **not** say that P is true. It says what happens *if* it is.
- When the if-part is false, the whole statement is true, whatever the then-part is. "If 5 is even, then the moon is made of cheese" is a true statement, in the same way in which the manager kept the promise when you did not finish.
- The only way to show that $$P \Rightarrow Q$$ is false is to show a case in which P holds and Q fails.

One thing is never written and always meant. An if-then about "a card", "a whole number" or x speaks about **every** card, every whole number, every x. "If $$x > 2$$, then $$x^2 > 4$$" means "for every x: if $$x > 2$$, then $$x^2 > 4$$". So a single case in which P holds and Q fails makes it false, and its opposite is "there is at least one case with P and without Q". The next lesson has signs for this.

### Step 5: One picture, and three statements that are not the same

"If a card has a vowel, then it has an even number" says: every vowel card is also an even-number card. Draw the cases as regions, as in the last lesson. The region of P lies **inside** the region of Q.

{% include figure.html name="statements-inside" caption="If P, then Q: wherever P holds, Q holds too, so the region of P lies inside the region of Q. The ring between them is not empty in general: Q can hold without P." %}

From the picture you can read off what follows and what does not.

| Name | Statement | Does it follow from $$P \Rightarrow Q$$? |
| --- | --- | --- |
| the **converse** | $$Q \Rightarrow P$$ | No. A point can lie in Q without lying in P: in the ring |
| the **inverse** | $$(\text{not } P) \Rightarrow (\text{not } Q)$$ | No. A point outside P can still lie in Q: again the ring |
| the **contrapositive** | $$(\text{not } Q) \Rightarrow (\text{not } P)$$ | **Yes, always.** A point outside Q is certainly outside P |

The contrapositive is the same statement as the original, turned round. The converse is a different statement. It may happen to be true as well, but that needs its own reason.

Now the four cards solve themselves. The claim is "vowel implies even". Its contrapositive is "odd implies consonant", and it says the same thing. The only way to break the claim is a card with a vowel **and** an odd number. So you must look behind every card that could be such a card.

{% include figure.html name="statements-cards-solved" caption="Only a card that could have a vowel together with an odd number can break the claim. The 4 cannot: whatever is behind it, the claim survives." %}

People who pick the 4 are testing the converse, "even implies vowel". The claim never said that.

### Step 6: Many wordings, one arrow

English has a dozen ways to say $$P \Rightarrow Q$$, and texts use all of them. Each line of this table says the same as "if P, then Q".

| Wording | Example |
| --- | --- |
| if P, then Q | if it is a square, then it is a rectangle |
| Q if P | it is a rectangle if it is a square |
| P implies Q | being a square implies being a rectangle |
| P **only if** Q | it is a square only if it is a rectangle |
| P is **sufficient** for Q | being a square is sufficient for being a rectangle |
| Q is **necessary** for P | being a rectangle is necessary for being a square |
| Q whenever P | it is a rectangle whenever it is a square |
| every P is a Q | every square is a rectangle |

Two of these trip people up.

**"Only if."** "You may enter only if you have a ticket" says: entering implies having a ticket. Without a ticket you stay out. It does not say that a ticket gets you in: the hall may be full. So "P only if Q" is $$P \Rightarrow Q$$, while "P if Q" is $$Q \Rightarrow P$$. The word "only" turns the arrow round.

**Necessary and sufficient.** Q is *necessary* for P when P cannot happen without Q: $$P \Rightarrow Q$$. P is *sufficient* for Q when P is enough to guarantee Q: also $$P \Rightarrow Q$$. Having a ticket is necessary for entering and not sufficient. Being a square is sufficient for being a rectangle and not necessary.

When both directions hold, $$P \Rightarrow Q$$ and $$Q \Rightarrow P$$, the text says "P **if and only if** Q", written $$P \Leftrightarrow Q$$ and often shortened to "iff". Then P and Q are equivalent: true together and false together. "Necessary and sufficient" says the same. For example, a whole number is divisible by 10 if and only if its last digit is 0.

### Step 7: Every step of a calculation is an if-then

When you solve an equation, each line follows from the line above. "Follows from" is an arrow. Some arrows point both ways, and some do not.

$$\begin{aligned} &x = 3 \ \Rightarrow\ x^2 = 9 \\[4pt] &\text{but not}\quad x^2 = 9 \ \Rightarrow\ x = 3 \end{aligned}$$

The second fails because of $$x = -3$$. Squaring both sides is a one-way step. Adding 5 to both sides is a two-way step, because subtracting 5 brings you back.

This explains the false solutions of [lesson 1.9](/math/algebra-refresher/algebraic-fractions-and-roots/). Solve $$\sqrt{x + 2} = x$$:

$$\begin{aligned} \sqrt{x + 2} = x \ &\Rightarrow\ x + 2 = x^2 && \text{squaring: one way only} \\ &\Leftrightarrow\ x^2 - x - 2 = 0 && \\ &\Leftrightarrow\ (x - 2)(x + 1) = 0 && \\ &\Leftrightarrow\ x = 2 \text{ or } x = -1 && \end{aligned}$$

Read the chain from top to bottom: **if** x solves the equation, **then** x is 2 or −1. That is all it says. It does not say that 2 and −1 are solutions. That would be the converse, and the first arrow does not point back. So the candidates must be tested: $$\sqrt{4} = 2$$ is right, and $$\sqrt{1} = -1$$ is wrong. The only solution is 2.

A chain of two-way arrows needs no test at the end. A chain with an arrow that points only **down** gives candidates: it may have gained false solutions, and you test each one. An arrow that points only **up** is worse. Divide $$x^2 = 3x$$ by x and you get $$x = 3$$. That line implies the one above it, and not the other way round, because $$x = 0$$ solves the first and not the second. Now a solution is lost, and no test of the results can bring it back. So never take a step whose arrow points only up.

## Why it works

**Why a false if-part makes the statement true.** It can look like an arbitrary rule. It is forced. Take a statement that everybody wants to call true:

> For every whole number n: if n is divisible by 4, then n is even.

If it is true for every n, it must be true for each single n. Try three.

| n | divisible by 4? | even? | the row of the table |
| --- | --- | --- | --- |
| 8 | T | T | T, T |
| 6 | F | T | F, T |
| 7 | F | F | F, F |

All three kinds of rows occur, and none of them is a reason to doubt the statement. So all three rows must count as "true". The only row that never occurs, and the only one that would refute the statement, is "divisible by 4 and odd": T, F. The table of Step 4 is the only one under which "for every n" works as it should.

**Why the contrapositive says the same.** One table, every case:

| P | Q | $$P \Rightarrow Q$$ | not Q | not P | $$(\text{not } Q) \Rightarrow (\text{not } P)$$ | $$Q \Rightarrow P$$ |
| --- | --- | --- | --- | --- | --- | --- |
| T | T | T | F | F | T | T |
| T | F | F | T | F | F | T |
| F | T | T | F | T | T | F |
| F | F | T | T | T | T | T |

The third and the sixth column agree in every row: the statement and its contrapositive are equivalent. The last column, the converse, differs from the third in two rows. It is another statement.

**What the opposite of an if-then is.** $$P \Rightarrow Q$$ is false in exactly one row: P true and Q false. So

$$\text{not } (P \Rightarrow Q) \quad \text{is the same as} \quad P \text{ and } (\text{not } Q)$$

The opposite of "if you finish, you get Friday off" is not another if-then. It is a plain fact: "you finished, and you did not get Friday off".

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** An if-then is a promise, and a promise is broken in exactly one case: the if-part holds and the then-part fails. To test an if-then, look for that case. To see what follows from one, draw the region of P inside the region of Q.
</div>

## Worked by hand

### Example 1: Writing a rule exactly, and its opposite

A file server has this rule: "A user may delete a file exactly when they are its owner or an administrator, and the file is not locked." The programmers need the exact condition under which a request to delete is **refused**. ("Exactly when" matters. A plain "if" would say when deleting is allowed and would leave the other cases open. Step 6 has the name for it: "if and only if".)

**Asked.** A statement built from simple parts with and, or and not, that is true exactly when deleting is refused.

**Plan.** Name the simple statements. Write "may delete" with them. Then negate it with the two rules of Step 3, one layer at a time, from the outside in. Check with cases.

**Work.** Let O be "the user is the owner", A "the user is an administrator" and L "the file is locked". The comma in the rule shows how the words group:

$$\text{may delete:} \quad (O \text{ or } A) \text{ and } (\text{not } L)$$

Refused is the opposite. The outermost word is "and", so it becomes "or", and each side is negated:

$$\text{not } (O \text{ or } A) \quad \text{or} \quad \text{not } (\text{not } L)$$

The left part is a negated "or", which becomes "and". The right part is a double "not", which cancels:

$$\text{refused:} \quad \big((\text{not } O) \text{ and } (\text{not } A)\big) \text{ or } L$$

In words: a request is refused when the user is neither owner nor administrator, or when the file is locked.

**Close.** Try three users against the original rule and against the result.

| Case | may delete, by the rule | refused, by the formula |
| --- | --- | --- |
| the owner, file locked | no: locked | (F and T) or T = T |
| a guest, file not locked | no: neither owner nor administrator | (T and T) or F = T |
| an administrator, file not locked | yes | (T and F) or F = F |

The formula says "refused" exactly where the rule says "no". With three simple statements there are eight cases in all, and a full table of eight rows would confirm every one of them.

### Example 2: Turning a statement round

Take the statement "If a whole number ends in 0, then it is divisible by 5."

**Asked.** Its converse and its contrapositive, in words, and which of the three statements are true.

**Plan.** Name the parts: P is "ends in 0", Q is "is divisible by 5". The converse swaps them. The contrapositive swaps them and negates both. To show that a statement is false, one number that breaks it is enough.

<details class="check" markdown="1">
<summary>Your move: write the converse. Is it true? Then open.</summary>

Converse: "If a whole number is divisible by 5, then it ends in 0."

It is false. 15 is divisible by 5 and ends in 5. One case with a true if-part and a false then-part is enough.

</details>

<details class="check" markdown="1">
<summary>Your move: write the contrapositive. Is it true? Then open.</summary>

Contrapositive: "If a whole number is not divisible by 5, then it does not end in 0."

It is true, and it has to be: it is equivalent to the original, which is true because a number that ends in 0 is a multiple of 10, and 10 is $$2 \times 5$$.

</details>

**Close.** Check the picture of Step 5. The numbers that end in 0 (10, 20, 30, ...) lie inside the numbers divisible by 5 (5, 10, 15, 20, ...). The ring between them holds 5, 15, 25 and so on. Each number in the ring is a counterexample to the converse.

The original is true, the contrapositive is true, the converse is false. Do the same with "if $$x > 2$$, then $$x^2 > 4$$" for real numbers x. The converse, "if $$x^2 > 4$$, then $$x > 2$$", fails for $$x = -3$$. The contrapositive, "if $$x^2 \le 4$$, then $$x \le 2$$", is true.

### Example 3: What an alarm tells you, and what it does not

The manual of a pumping station has two rules.

- Rule 1: If the pump runs dry, then the motor temperature rises above 90 °C.
- Rule 2: If the motor temperature rises above 90 °C, then the alarm sounds.

On Monday the alarm did not sound. On Tuesday it did. On Wednesday a technician saw the pump run dry, and the alarm stayed silent. What do you know about each day?

Here is the plan. Work it before you open the solution.

**Plan.** Write the rules as arrows. For each day, ask which arrow, or which contrapositive, starts from what was observed. An arrow can only be used from its if-part, or backwards from the failure of its then-part.

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** For each day: what is certain, and what is open.

**Work.** Let D be "the pump runs dry", H "the temperature is above 90 °C" and A "the alarm sounds". The rules are $$D \Rightarrow H$$ and $$H \Rightarrow A$$. Their contrapositives are $$(\text{not } H) \Rightarrow (\text{not } D)$$ and $$(\text{not } A) \Rightarrow (\text{not } H)$$.

**Monday: no alarm.** The contrapositive of rule 2 starts from "not A": the temperature did not rise above 90 °C. The contrapositive of rule 1 starts from "not H": the pump did not run dry. Both are certain, as long as the rules hold.

**Tuesday: alarm.** No arrow starts from A. Rule 2 has A as its then-part, and a then-part can be true for any reason: a hot day, a blocked fan, a faulty sensor. **Nothing is known** about the temperature or the pump. The alarm is a reason to go and look. It is not a diagnosis.

**Wednesday: the pump ran dry, and no alarm.** From D, rule 1 gives H, and then rule 2 gives A. But A is false. A true if-part with a false then-part is the one case that breaks a promise, so **one of the two rules is false on that day**: the motor did not get hot after all, or the alarm did not do its job. The observation tells you nothing new about the pump. It tells you that the manual, or the alarm, is wrong.

**The wrong turn** is the reading on Tuesday: "The alarm means over 90 °C, and over 90 °C means the pump ran dry." That uses both rules backwards. It is the converse error twice, the same mistake as turning over the card with the 4. *How to notice:* ask of each rule, "could the then-part happen without the if-part?" If you can think of one way, the arrow does not point back.

**Answer:** Monday: certainly not dry. Tuesday: unknown. Wednesday: a rule is broken, so the alarm or the manual needs repair.

</details>

## What people get wrong

- **The converse error.** From "if P, then Q" and "Q is true", concluding P. *How to notice:* look for a way in which Q can be true without P. The street is wet, and it did not rain: somebody washed a car.
- **The inverse error.** From "if P, then Q" and "P is false", concluding that Q is false. The same ring in the picture, seen from the other side.
- **"Or" read as "one but not both".** In mathematics "or" includes "both".
- **"And" negated with "and".** The opposite of "tall and rich" is "not tall or not rich". *How to notice:* a truth table, or one example: a tall poor person is not "tall and rich" and is also not "not tall and not rich".
- **"Only if" read as "if".** "You may vote only if you are 18 or older" does not promise a vote to everybody who is 18 or older.
- **An if-then with a false if-part called false, or meaningless.** It is true. The promise was not put to the test.
- **An if-then read as a claim that the if-part is true.** "If the data are normally distributed, then ..." does not say that they are.
- **One-way steps in a calculation treated as two-way.** After squaring, after multiplying by an expression that may be zero, the results are candidates. *How to notice:* test each one in the original.

## Your turn

For each if-then, find the if-part and the then-part before you do anything else.

### Warm-up

**1.** Which of these are statements? For those that are, say whether they are true or false, if you can.
(a) 7 is a prime number. (b) Is 7 a prime number? (c) $$x > 3$$ (d) $$2 + 2 = 5$$ (e) Close the door. (f) Every even number greater than 2 is the sum of two prime numbers.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A statement, and true.

(b) Not a statement. A question is not true or false.

(c) Not a statement as it stands. It depends on x. With $$x = 5$$ it becomes a true statement, with $$x = 1$$ a false one.

(d) A statement, and false.

(e) Not a statement. A command is not true or false.

(f) A statement. It is either true or false. Nobody knows which: it has been checked for every even number up to enormous sizes, and nobody has found a reason why it must hold for all of them. It is known as Goldbach's conjecture.

**Answer:** (a), (d) and (f) are statements. (a) is true, (d) is false, and (f) is undecided to this day.

</details>

**2.** Let P be true, Q false and R true. Find the truth value of each.
(a) P and Q (b) P or Q (c) (not P) or Q (d) $$P \Rightarrow Q$$ (e) $$Q \Rightarrow P$$ (f) $$(P \text{ and } R) \Rightarrow Q$$ (g) $$(\text{not } Q) \Rightarrow R$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) T and F: false.

(b) T or F: true.

(c) F or F: false.

(d) True if-part, false then-part: false. This is the broken promise.

(e) False if-part: true, whatever the then-part is.

(f) The if-part is T and T, which is true. The then-part is false: false.

(g) The if-part "not Q" is true, and the then-part is true: true.

**Check.** (c) and (d) must agree, because "if P, then Q" fails exactly when P holds and Q does not, which is exactly when "(not P) or Q" fails. Both are false.

**Answer:** F, T, F, F, T, F, T.

</details>

**3.** Write the opposite of each statement in plain words, without "it is not true that".
(a) $$x > 3$$ and $$x < 7$$. (b) The file is open or the disk is full. (c) n is even and $$n > 10$$. (d) If it rains, the match is cancelled.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) "And" becomes "or", and each part is negated: $$x \le 3$$ or $$x \ge 7$$. The opposite of "greater than" is "at most", and not "less than".

(b) "Or" becomes "and": the file is not open and the disk is not full.

(c) n is odd or $$n \le 10$$.

(d) The opposite of an if-then is the broken promise: it rains and the match is not cancelled.

**Check.** (a) on the number line: the original describes the interval $$(3, 7)$$, and the opposite describes $$(-\infty, 3] \cup [7, \infty)$$, its complement. The ends 3 and 7 are outside the first set and inside the second, as they must be.

**Answer:** (a) $$x \le 3$$ or $$x \ge 7$$, (b) the file is closed and the disk is not full, (c) n is odd or $$n \le 10$$, (d) it rains and the match takes place.

</details>

**4.** Take "If a whole number is divisible by 6, then it is divisible by 3." Write its converse, its inverse and its contrapositive. Which of the four statements are true?

<details class="check" markdown="1">
<summary>Solution</summary>

Original: true. A multiple of 6 is $$6k = 3 \times 2k$$, a multiple of 3.

Converse: "If a whole number is divisible by 3, then it is divisible by 6." False: 9.

Inverse: "If a whole number is not divisible by 6, then it is not divisible by 3." False: 9 again.

Contrapositive: "If a whole number is not divisible by 3, then it is not divisible by 6." True, like the original.

**Check.** The converse and the inverse are contrapositives of each other, so they are true together or false together. Here both are false, and the same number breaks both.

**Answer:** the original and the contrapositive are true. The converse and the inverse are false, with 9 as a counterexample.

</details>

**5.** Rewrite each sentence in the form "if ..., then ...".
(a) You can enter only if you have a ticket. (b) Being a square is sufficient for being a rectangle. (c) Water is necessary for life. (d) The alarm rings whenever the door opens. (e) $$x^2 = 4$$ if $$x = 2$$. (f) No ticket, no entry.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) If you can enter, then you have a ticket.

(b) If it is a square, then it is a rectangle.

(c) If there is life, then there is water.

(d) If the door opens, then the alarm rings.

(e) If $$x = 2$$, then $$x^2 = 4$$.

(f) If you have no ticket, then you do not enter. This is the contrapositive of (a), so (a) and (f) say the same.

**Check.** For (a) and (c), test the direction with a case. A person with a ticket in front of a full hall: (a) is not broken, because nobody entered. A planet with water and no life: (c) is not broken, because there is no life there that would lack water.

**Answer:** as above. In (a), (b) and (f) the arrow runs in the order of the words. In (c), (d) and (e) it runs against it. "Only if" goes with the words. A plain "if" in the middle of a sentence goes against them.

</details>

**6.** In each case, is the first condition necessary for the second, sufficient for it, both, or neither? x is a real number, n a whole number, and a and b are real numbers.
(a) $$x > 5$$, for $$x > 3$$ (b) $$x^2 = 4$$, for $$x = 2$$ (c) "n ends in 0 or 5", for "n is divisible by 5" (d) $$x > 0$$, for $$x^2 > 0$$ (e) $$ab = 0$$, for $$a = 0$$ (f) "n is odd", for "n is prime"

<details class="check" markdown="1">
<summary>Solution</summary>

Sufficient means: first implies second. Necessary means: second implies first.

(a) Sufficient: above 5 is above 3. Not necessary: 4 is above 3 and not above 5.

(b) Necessary: if x is 2, then its square is 4. Not sufficient: $$x = -2$$.

(c) Both. A whole number is divisible by 5 if and only if it ends in 0 or 5.

(d) Sufficient: a positive number has a positive square. Not necessary: $$x = -1$$.

(e) Necessary: if a is 0, then ab is 0. Not sufficient: $$a = 3$$, $$b = 0$$.

(f) Neither. Not necessary: 2 is prime and not odd. Not sufficient: 9 is odd and not prime.

**Answer:** (a) sufficient, (b) necessary, (c) both, (d) sufficient, (e) necessary, (f) neither.

</details>

### In the wild

**7.** A bar has the rule: "If a guest drinks beer, then the guest is at least 18 years old." Four guests sit at a table. You know of the first that she drinks beer, of the second that he drinks cola, of the third that she is 25, and of the fourth that he is 16. Whose age or glass must be checked? Then say which card of the opening problem each guest is.

<details class="check" markdown="1">
<summary>Solution</summary>

The rule is broken only by a guest who drinks beer **and** is under 18. Look for the guests who could be such a guest.

- The beer drinker: could be under 18. Check her age.
- The cola drinker: cannot break the rule, whatever his age.
- The 25-year-old: cannot break the rule, whatever she drinks.
- The 16-year-old: could be drinking beer. Check his glass.

It is the card problem again. "Drinks beer" is the vowel, "at least 18" is the even number. The beer drinker is the E, the cola drinker the K, the 25-year-old the 4, and the 16-year-old the 7.

In experiments most people get the bar right and most get the cards wrong, although they are one problem. In the bar, experience does the logic for you. On the cards, and in a paper, you have to do it yourself.

**Answer:** check the beer drinker's age and the 16-year-old's glass.

</details>

**8.** A warranty card says: "The warranty is void if the seal is broken." (a) Your seal is broken. What follows? (b) Your seal is intact. Does it follow that the warranty is valid? (c) Rewrite the sentence so that an intact seal does guarantee a valid warranty.

<details class="check" markdown="1">
<summary>Solution</summary>

The sentence is "if the seal is broken, then the warranty is void": $$B \Rightarrow V$$.

(a) The if-part holds, so the then-part follows: the warranty is void.

(b) No. "Not B, therefore not V" is the inverse, and it does not follow. The warranty could be void for another reason, such as water damage or its age. The sentence says nothing about intact seals.

(c) "The warranty is void **if and only if** the seal is broken", or "the warranty is void **only if** the seal is broken". The second gives $$V \Rightarrow B$$, whose contrapositive is "seal intact implies warranty valid". The two are not the same. "Only if" alone no longer says that a broken seal makes the warranty void. "If and only if" says both.

**Answer:** (a) void, (b) no, it is left open, (c) "void only if the seal is broken", or "if and only if".

</details>

**9.** A shop's program accepts an order when `stock > 0 and paid` is true, and rejects it otherwise. (a) Write the condition for rejecting, without a "not" in front of a bracket. (b) A programmer writes the rejecting condition as `stock <= 0 and not paid`. Find an order that this version treats wrongly.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Negate "and": it becomes "or", and each part is negated. The opposite of `stock > 0` is `stock <= 0`.

```text
reject when:   stock <= 0 or not paid
```

(b) The programmer negated the parts and kept the "and". Compare the two versions on every kind of order.

| stock | paid | should it be rejected? | the programmer's version rejects? |
| --- | --- | --- | --- |
| 3 | yes | no | no |
| 3 | no | **yes** | **no** |
| 0 | yes | **yes** | **no** |
| 0 | no | yes | yes |

An unpaid order with stock, or a paid order without stock, slips through.

**Check.** The correct version, on the second row: `3 <= 0` is false, `not paid` is true, and false or true is true. Rejected, as it should be.

**Answer:** (a) `stock <= 0 or not paid`. (b) For example an unpaid order for an article that is in stock: the faulty version accepts it.

</details>

**10.** Solve $$\sqrt{2x + 3} = x$$ by squaring. Mark every step as one-way or two-way, and say which of your candidates are solutions.

<details class="check" markdown="1">
<summary>Solution</summary>

$$\begin{aligned} \sqrt{2x + 3} = x \ &\Rightarrow\ 2x + 3 = x^2 && \text{squaring: one way} \\ &\Leftrightarrow\ x^2 - 2x - 3 = 0 && \text{two-way} \\ &\Leftrightarrow\ (x - 3)(x + 1) = 0 && \text{two-way} \\ &\Leftrightarrow\ x = 3 \text{ or } x = -1 && \text{two-way} \end{aligned}$$

The chain says: if x is a solution, then x is 3 or −1. Because of the one-way step, both must be tested in the original.

$$x = 3$$: $$\sqrt{9} = 3$$. Right.

$$x = -1$$: $$\sqrt{1} = 1$$, and that is not −1. Wrong.

**Check.** Why did −1 appear? It solves $$-\sqrt{2x + 3} = x$$, a different equation that has the same square. Squaring cannot tell the two apart.

**Answer:** the only solution is $$x = 3$$.

</details>

### Stretch

**11.** "Exactly one of P and Q is true" is what "or" often means in everyday speech. (a) Write it with and, or and not. (b) Make its truth table. (c) Show that it is equivalent to "$$P \Leftrightarrow (\text{not } Q)$$".

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At least one, but not both: $$(P \text{ or } Q) \text{ and not } (P \text{ and } Q)$$.

(b), (c) One table for both. Recall that $$\Leftrightarrow$$ is true when the two sides have the same truth value.

| P | Q | P or Q | P and Q | (P or Q) and not (P and Q) | not Q | $$P \Leftrightarrow (\text{not } Q)$$ |
| --- | --- | --- | --- | --- | --- | --- |
| T | T | T | T | F | F | F |
| T | F | T | F | T | T | T |
| F | T | T | F | T | F | T |
| F | F | F | F | F | T | F |

The fifth and the last column agree in every row.

**Answer:** $$(P \text{ or } Q) \text{ and not } (P \text{ and } Q)$$. It is true in the two middle rows only, where P and Q differ, and so is "P if and only if not Q".

</details>

**12.** On an island, every person either always tells the truth or always lies. You meet two islanders, A and B. A says: "B and I are both liars." What are A and B?

<details class="check" markdown="1">
<summary>Solution</summary>

Try each possibility for A.

Suppose A tells the truth. Then the sentence is true, so A is a liar. That cannot be: A cannot tell the truth and be a liar. So this possibility is out.

So A is a liar, and the sentence is false. The sentence is "A is a liar **and** B is a liar". Its opposite is "A is not a liar **or** B is not a liar". The first part is false, because A is a liar. So the second part must be true: B tells the truth.

**Check.** Put the result back. A is a liar, B is truthful. Then "both are liars" is false, and a liar may say it. Everything fits.

**Answer:** A is a liar and B tells the truth.

</details>

**13.** Find the mistake in each argument, and name it.
(a) "All prime numbers greater than 2 are odd. 9 is odd and greater than 2. So 9 is prime."
(b) "If a number is divisible by 4, then it is even. 6 is not divisible by 4. So 6 is not even."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The first sentence is "if n is a prime greater than 2, then n is odd". The argument starts from the then-part, "9 is odd", and concludes the if-part. That is the converse error. The odd numbers greater than 2 that are not prime, 9, 15, 21 and so on, are the ring of the picture.

(b) The argument starts from the failure of the if-part and concludes the failure of the then-part. That is the inverse error. A false if-part leaves the then-part open: 6 is even for another reason.

**Check.** Both conclusions are plainly false: $$9 = 3 \times 3$$, and $$6 = 2 \times 3$$. An argument with true starting points and a false conclusion must contain a faulty step.

**Answer:** (a) the converse error, (b) the inverse error.

</details>

## In a paper

> **Clock Condition.** For any events a, b: if a → b then C(a) < C(b).
>
> Note that we cannot expect the converse condition to hold as well, since that would imply that any two concurrent events must occur at the same time.

Source: Leslie Lamport, *Time, Clocks, and the Ordering of Events in a Distributed System*, Communications of the ACM, 1978. The paper is about computers that work together and have no shared clock. It is one of the most cited papers of computer science, and this site's lesson on [Lamport clocks](/distributed-systems/time/lamport-clocks/) builds what it describes.

Read the two symbols first. In this paper, "a → b" does **not** mean "implies". It means "event a happened before event b", in the sense that a could have influenced b. A letter has no meaning of its own, and neither has an arrow. C(a) is the number that a clock gives to the event a. Two events are *concurrent* when neither happened before the other.

The first line is an if-then: happened-before implies a smaller clock value. The second line is this lesson in one sentence. Lamport warns the reader at once against the converse, and gives the reason. Rebuild it. Suppose the converse did hold: "if C(a) < C(b), then a → b". Take two concurrent events p and q. Then

- "p → q" is false. By the contrapositive of the converse, C(p) < C(q) is false.
- "q → p" is false. In the same way, C(q) < C(p) is false.

Two numbers of which neither is smaller are equal. So p and q would have the same clock value, and so would every pair of concurrent events, exactly as the paper says.

What may you do with a Lamport clock, then? Use the condition forwards, or use its contrapositive: **if C(a) is not smaller than C(b), then a did not happen before b.** What you may not do is look at two clock values, see that 5 is less than 8, and conclude that the first event came first. That mistake is the card with the 4 again. Repairing it takes a richer kind of clock, the [vector clock](/distributed-systems/time/vector-clocks/), for which both directions hold.

## In code

Optional. Nothing later depends on it.

A truth table is a loop over all cases, so a program can check an equivalence completely.

```python
from itertools import product


def implies(p, q):
    return (not p) or q


def equivalent(f, g, letters):
    """True if f and g agree in every row of the truth table."""
    return all(f(*row) == g(*row) for row in product([True, False], repeat=letters))


if __name__ == "__main__":
    print(equivalent(lambda p, q: implies(p, q), lambda p, q: implies(not q, not p), 2))
    print(equivalent(lambda p, q: implies(p, q), lambda p, q: implies(q, p), 2))
    print(equivalent(lambda p, q: not (p and q), lambda p, q: (not p) or (not q), 2))
```

It prints `True`, `False`, `True`: the contrapositive is equivalent, the converse is not, and De Morgan's law holds. Task: check the result of Example 1 on all eight cases.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
from itertools import product


def may_delete(owner, admin, locked):
    return (owner or admin) and not locked


def refused(owner, admin, locked):
    return ((not owner) and (not admin)) or locked


if __name__ == "__main__":
    rows = list(product([True, False], repeat=3))
    print(all(refused(*row) == (not may_delete(*row)) for row in rows), len(rows))
```

It prints `True 8`.

</details>
