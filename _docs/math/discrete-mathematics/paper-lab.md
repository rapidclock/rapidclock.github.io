---
title: "Paper Lab 19: Discrete Mathematics. Diffie and Hellman 1976, Rivest, Shamir and Adleman 1978, and Karatsuba and Ofman 1962"
description: "Three short papers that work together in your pocket every day. In 1976 Whitfield Diffie and Martin Hellman ask for a lock that anybody can close, and cannot build it. A year later Ronald Rivest, Adi Shamir and Leonard Adleman have one. And in 1960 Anatoly Karatsuba finds in one week that everybody has multiplied in too complicated a way for four thousand years. You repeat all of it by hand, find a percentage that is ten times too large, break the example of the second paper with nothing but its public key, and repair the formula at the heart of the third, which was printed wrong."
kind: practice
level: Beginner
time: 12 h
math: true
prereqs:
  - /math/discrete-mathematics/mixed-practice/
next:
  - /math/reading-papers/
---

Eike sits in a crowded train and buys a ticket with the telephone. It takes a second. In this second three things happen that nobody could do in 1959.

The telephone and a computer that it has never met before agree on a secret. They do it by radio, and the whole carriage could listen. *How can two strangers have a secret after they have said everything aloud?*

The computer proves that it belongs to the railway. The telephone can check the proof, but it could not have written it. *How can one recognise a signature that one cannot copy?*

And both of them multiply numbers with hundreds of digits, thousands of times. *How can that be done before the train is in the tunnel?*

Each question has its paper. The first one was asked and half answered in 1976. The second was answered a year later. The third had been answered long before, by a student who had only wanted to prove that there is no answer.

Diffie and Hellman are Parts 1 to 5, Rivest, Shamir and Adleman are Parts 6 to 8, Karatsuba and Ofman are Parts 9 to 11, and Part 12 needs all three. Take two sittings for each of the first two papers and one for the third. You need a pocket calculator and patience with remainders.

## The papers

- Whitfield Diffie and Martin E. Hellman, "New Directions in Cryptography", IEEE Transactions on Information Theory, volume 22, number 6, November 1976, pages 644 to 654.
- R. L. Rivest, A. Shamir and L. Adleman, "A Method for Obtaining Digital Signatures and Public-Key Cryptosystems", Communications of the ACM, volume 21, number 2, February 1978, pages 120 to 126.
- А. Карацуба and Ю. Офман, "Умножение многозначных чисел на автоматах" (A. Karatsuba and Yu. Ofman, "Multiplication of many-digit numbers on automata"), Doklady Akademii Nauk SSSR, volume 145, number 2, 1962, pages 293 and 294. We read the Russian original, and the translations here are ours. Next to it lies what Karatsuba wrote about it 33 years later: "The Complexity of Computations", Proceedings of the Steklov Institute of Mathematics, volume 211, 1995, pages 169 to 183.

The words of the first two papers, in the words of this stage:

- **mod q** means: on the dial of q. **GF(q)** is this dial, when q is a prime number.
- **Plaintext** is what somebody wants to say, **ciphertext** or **cryptogram** is what goes over the line. **E** closes the lock and **D** opens it.
- The **cryptanalyst** is the thief.
- **Computationally infeasible** means: possible, but it takes too long. The authors say it themselves: "finite but impossibly large".
- A **bit** is a binary digit.

## The question

*What did everybody believe in 1975?* That a secret needs an earlier secret. Whoever wants to write in cipher must first bring the other one a key, in a suitcase, by a courier. That had been so for as long as there had been secret writing, and it seemed to be a law of nature. Diffie and Hellman ask whether it is one.

*And what did everybody believe about multiplying?* That two numbers with n digits need about n² small steps, because each digit must meet each other digit once. Andrey Kolmogorov, one of the great mathematicians of the century, said so around 1956. The reason was probably this one, and it is a good one: if there were a shorter way, somebody would have found it in the last few thousand years.

Both beliefs have the same form: *it has always been so, so it cannot be otherwise.* A count would settle it. Nobody had made the count.

## Part 1: The end of the courier

The first paper begins with a sentence that turned out to be true:

> We stand today on the brink of a revolution in cryptography.

Then comes the problem. Any two people who want to talk in secret need a key that nobody else has:

> A large number of users n results in an even larger number, (n² − n)/2 potential pairs who may wish to communicate privately from all others.

**1.** A town has 10,000 people who want to write to each other in secret.

- (a) Derive the authors' number. How many keys does the town need, and how many must each person keep?
- (b) One new person moves in. How many couriers must run?
- (c) Somebody proposes a star: everyone has one key only, shared with a trusted office. The office opens each letter and closes it again for the receiver. How many keys are there now? What is the price?
- (d) The authors' proposal: "Each user of the network can, therefore, place his enciphering key in a public directory." How many entries does the directory have? Who has to meet whom?
- (e) About the directory they say: "Read protection is unnecessary". Which protection is necessary, and what happens without it?

{% include figure.html name="lab19-pairs" caption="Seven people. On the left one key for each pair, on the right one entry for each person in a book that everybody may read." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each of the n people has n − 1 partners. That counts each pair twice, once from each end, as in lesson 19.7. So n(n − 1)/2 = (n² − n)/2. For the town: 10,000 · 9,999/2 = **49,995,000 keys**, and each person keeps 9,999 of them.

(b) **10,000**, one to everybody who is there already.

(c) **10,000** keys. The price: the office can read everything. If it is bribed, robbed or closed, all are helpless on the same day.

(d) **10,000 entries.** Two people who want to write to each other never have to meet. Each of them meets the keeper of the directory once. *What used to grow like n² grows like n.*

(e) **Nobody may change it.** If a stranger puts a lock of their own next to Eike's name, all letters to Eike will be closed with the stranger's lock, and the stranger reads them. The directory may be public, but it must be true.

**Check.** For n = 7: 7 · 6/2 = 21 lines in the figure on the left ✓.

**Answer:** (a) 49,995,000; 9,999 each. (b) 10,000. (c) 10,000, and the office reads along. (d) 10,000; everybody meets the keeper once. (e) Protection against changes.

</details>

Before they build anything, the authors say what "secure" may mean. There are two kinds. A cipher is *unconditionally* secure if even a thief with unlimited time learns nothing. It is *computationally* secure if the thief would need too much time. They give an example with three letters:

> the simple substitution cryptogram XMD resulting from English text can represent the plaintext messages: now, and, the, etc.

("Simple substitution" means that each letter is always replaced by the same other letter.)

**2.** You find the cryptogram XMD.

- (a) Which of these words can it be: *the*, *cat*, *see*, *eve*, *you*? How many of the 26³ strings of three letters are possible?
- (b) Now a long text is enciphered in the same way. How many keys are there? Assume that only $$2^{1.5n}$$ of the $$26^n$$ strings of n letters make sense. How many wrong keys would also give a text that makes sense, on average? From which n on is this fewer than 1?
- (c) For the "one time pad" each letter has its own shift from 0 to 25, drawn by lot and never used again. How many of the 26³ strings can XMD be now? What does the thief learn?
- (d) Why does (c) never become (b), however long the text is?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) X, M and D are different, so the three letters of the word must be different: **the, cat and you**. Not *see* and not *eve*. Possible are 26 · 25 · 24 = **15,600** of 17,576 strings.

(b) There are 26! keys, about $$2^{88.4}$$. A wrong key gives a more or less random string. The chance that it makes sense is $$2^{1.5n}/26^n$$, and since 26 = $$2^{4.70}$$ this is $$2^{-3.2n}$$. So on average $$2^{88.4-3.2n}$$ wrong keys pass. This is below 1 as soon as n > 88.4/3.2 = 27.6, so **from 28 letters on**. After that only the true text is left. *It is not hidden. It is only laborious to find*, and for this cipher it is not even that.

(c) **All 17,576.** For each word there is exactly one triple of shifts that gives XMD. And all triples were equally likely. So the thief learns *nothing* but the length.

(d) Because the key grows with the text. In (b) one key serves the whole text, and at 28 letters the text knows more than the key can hide. With a pad, n letters have $$26^n$$ keys. The count never tips. That is also why it is hardly ever used: "the large amount of key required makes it impractical for most applications". The key would have to be brought by a courier, and it is as long as everything one wants to say.

**Check.** (a) Of the 17,576 strings 26 have three equal letters, and 3 · 26 · 25 = 1,950 exactly two. 15,600 + 1,950 + 26 = 17,576 ✓.

**Answer:** (a) the, cat, you; 15,600. (b) 26!; $$2^{88.4-3.2n}$$; from 28 letters on. (c) All; nothing but the length. (d) The key grows with the text.

</details>

From here on everything is of the second kind. The authors know it, and they say why it cannot be otherwise for a public lock: "the public information always determines the secret information uniquely among the members of a finite set". With unlimited time one could try them all.

## Part 2: A lock that is useless, and says so

What must a public lock be able to do? Two things that belong together, E and D. Both are quick to carry out. D undoes E. And whoever sees E does not find D, although D is determined by it.

The authors do not have one. But they show an example that fails, and that is rare in a paper. They call it "suggestive, although unfortunately useless". It lives on the dial of 2, where 1 + 1 = 0. A message is a column m of n bits, the public key is a table E with n rows and n columns, and the cryptogram is Em. The secret key is the inverse table D.

**3.** Take n = 3 and

$$E=\begin{pmatrix}0&1&1\\1&1&0\\1&1&1\end{pmatrix}$$

- (a) Encipher m = (1, 0, 1).
- (b) How does one get such a pair? "Start with the identity matrix I and do elementary row and column operations". Begin with I and do three moves: add row 1 to row 2, then row 2 to row 3, then row 3 to row 1. Which table do you get? Now begin with I again and do the same three moves in the reverse order. What is this table?
- (c) Open the cryptogram of (a).
- (d) Closing takes about n² steps, and finding D from E about n³. By which factor does the thief work more than the owner? How large must n be for the factor $$10^6$$, and how long is one public key then?
- (e) What would one have to find instead?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Row by row, on the dial of 2: 0 + 0 + 1 = 1, then 1 + 0 + 0 = 1, then 1 + 0 + 1 = 0. The cryptogram is **(1, 1, 0)**.

(b) After the first move row 2 is 110. After the second, row 3 is 111. After the third, row 1 is 100 + 111 = 011. That is **E**. Each move undoes itself, because adding twice is adding nothing. So the moves in the reverse order lead back, and they turn I into the inverse:

$$D=\begin{pmatrix}1&0&1\\1&1&1\\0&1&1\end{pmatrix}$$

(c) D times (1, 1, 0): 1 + 0 + 0 = 1, then 1 + 1 + 0 = 0, then 0 + 1 + 0 = 1. That is **(1, 0, 1)**, the message.

(d) By **the factor n**. For a million, n = $$10^6$$, and E has $$10^{12}$$ entries: 125 gigabytes for the key of a single person. The authors: "enormous block sizes would be required to obtain ratios of $$10^6$$ or greater".

(e) A way there that is quick and a way back that is not slower by a *factor*, but by an *exponent*: twice as many digits must square the work of the thief, and not only double it.

**Check.** First row of E times D: row 2 plus row 3 of D, 111 + 011 = 100 ✓. Second row: 101 + 111 = 010 ✓. Third: 101 + 111 + 011 = 001 ✓.

**Answer:** (a) (1, 1, 0). (b) E, and its inverse D. (c) (1, 0, 1). (d) n; a million; 125 gigabytes. (e) A gap that grows exponentially.

</details>

*An example that fails is worth a page if one can see from it what is missing.* Remember this when you write about your own work.

## Part 3: Two powers and one secret

For a second kind of system, where two people do not send a message but agree on a key, the authors do have a proposal. You know it from [lesson 19.4](/math/discrete-mathematics/public-key-by-hand/), where Aiko and Bram shouted numbers over the water. Here it is in the original:

$$\begin{aligned} Y&=\alpha^X \bmod q \\[4pt] &\text{for } 1\le X\le q-1 \end{aligned} \tag{4}$$

> Calculation of Y from X is easy, taking at most 2 × $$\log_2 q$$ multiplications

They give an example:

$$\alpha^{18}=(((\alpha^2)^2)^2)^2\times\alpha^2 \tag{6}$$

And the way back "requires on the order of $$q^{1/2}$$ operations, using the best known algorithm".

**4.** Check the claims.

- (a) How many multiplications does (6) need? How many would it be if one multiplied by α again and again?
- (b) X has b binary digits, and w of them are 1. How many multiplications do you need? Show that it is never more than 2b.
- (c) "If b = 200, then at most 400 multiplications are required", and the thief needs "$$2^{100}$$ or approximately $$10^{30}$$ operations". Check both.
- (d) The thief buys a machine that is a thousand times faster. How many digits must you add to be as safe as before, and what does it cost you?
- (e) The sentence with the thief contains the words "by hypothesis". Which two things are *not* proved in this paper?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\alpha^2$$ is one, and it is used twice. Squaring it three times gives $$\alpha^{16}$$, and the last product makes **5**. Step by step it would be **17**.

(b) b − 1 squarings reach the highest power, and w − 1 products put the pieces together: **b + w − 2**. Since w is at most b, this is at most 2b − 2.

(c) At most **398**, so 400 is right. $$2^{100}$$ = 1.27 · $$10^{30}$$ ✓.

(d) The thief needs $$2^{b/2}$$ steps. A thousand is about $$2^{10}$$, so b must grow by **20**. For you that is **40 multiplications more**, ten per cent. *The thief pays a thousandfold, and you answer with ten per cent.* That is the whole business.

(e) First, that there is no quicker way to the logarithm: "For now we assume that the best known algorithm … is in fact close to optimal". Second, that one needs the logarithm at all. Perhaps there is a road from the two public numbers to the key that does not lead through X. The authors: "neither do we see any way".

**Check.** (b) for 18 = 10010 in binary: b = 5, w = 2, so 5 + 2 − 2 = 5 ✓.

**Answer:** (a) 5; 17. (b) b + w − 2. (c) 398; 1.27 · $$10^{30}$$. (d) 20 digits, 40 multiplications. (e) That logarithms are hard, and that nobody gets by without them.

</details>

The first assumption did not hold. For dials of primes better methods were found in the years that followed, and today b is not 200 but 2,048 or more. For the curves of lesson 19.4 it is still what everybody relies on.

In this paper the two people do not even have to speak. Everybody puts their number Y into a public file, once. The key of the users i and j is

$$K_{ij}=\alpha^{X_iX_j} \bmod q \tag{8}$$

**5.** The file belongs to a club with the dial q = 107 and α = 2. Nika has chosen X = 10, Tamme 25 and Rieke 47.

- (a) What stands in the file?
- (b) Calculate the key of Nika and Tamme from both ends, and the other two keys.
- (c) The file has n entries. How many different pairs can talk in secret, without a single message before? How many numbers does each person have to keep secret?
- (d) Nika and Tamme write to each other every day for ten years. What is the weak side of this file, compared with the shouting of lesson 19.4?
- (e) "By making the public file essentially a read only memory, one personal appearance allows a user to authenticate his identity many times to many users." What does Tamme know after the first letter that Aiko and Bram did not know?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$2^{10}$$ = 1,024 is at **61**. $$2^{25}$$ is at **88**, and $$2^{47}$$ at **5**. (For $$2^{47}$$: $$2^{20}$$ is at 61² = 3,721, at 83. $$2^{40}$$ is at 83² = 6,889, at 41. $$2^7$$ = 128 is at 21, and 41 · 21 = 861 is at 5.)

(b) Nika takes Tamme's number: $$88^{10}$$. 88 is −19, and (−19)² = 361 is at 40. 40² = 1,600 is at 102, which is −5, and (−5)² = 25. So $$88^8$$ is at 25, and $$88^{10}$$ at 25 · 40 = 1,000, at **37**. Tamme takes $$61^{25}$$ and gets 37 as well. The others: Nika and Rieke $$5^{10}$$, at **56**. Tamme and Rieke $$5^{25}$$, at **84**.

(c) All (n² − n)/2 pairs, and each person keeps **one** number. *n entries carry n²/2 secrets.*

(d) The key is always the same. If Tamme's X is stolen after ten years, the thief who has kept the old letters reads all ten years. Whoever draws new numbers for each conversation and forgets them loses only the present. That is how it is done today.

(e) *With whom.* If the file is true, only Nika can have made the key that opens the letter. In lesson 19.4 a stranger could stand in the middle (Problem 7 there).

**Check.** $$61^{25}$$ from Tamme's side: 61² is at 83, $$61^4$$ at 41, $$61^8$$ at 1,681, at 76. $$61^{16}$$ is at 76² = 5,776, at 105, so −2. Then 25 = 16 + 8 + 1: −2 · 76 · 61 = −9,272 is at 37 ✓.

**Answer:** (a) 61, 88, 5. (b) 37, 56, 84. (c) All pairs; one number each. (d) The key never changes. (e) Who is at the other end.

</details>

## Part 4: To recognise without knowing

The second half of the paper is about signatures, and it begins with a riddle. A computer must check passwords. So it must know them, and whoever steals its list has them all. The authors want a "login procedure capable of judging the authenticity of passwords without actually knowing them. While appearing to be a logical impossibility, this proposal is easily satisfied."

The solution: when you choose the password PW, the computer calculates f(PW), writes *that* into the list and forgets PW. When you come back, it calculates f again and compares. The function f is public. It must be quick forward, "a million instructions", and hopeless backward, "$$10^{30}$$ or more instructions". They call such a thing a **one-way function**.

**6.** Somebody has stolen the list.

- (a) Can the thief log in with the number f(PW) from the list?
- (b) The thief tries passwords: calculate f for each one, and look whether the result is in the list. How many instructions does this take for all passwords of six small letters? In 1976 a million instructions cost "approximately $0.10". What would the thief have paid? How long does it take with $$10^{12}$$ instructions a second?
- (c) Compare with "$$10^{30}$$ or more". How long must a password of random small letters be so that the claim is true for this f?
- (d) There are 10,000 users. Must the thief do the work of (b) once for each of them? What could one change?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) No. The computer would calculate f(f(PW)), and that is not in the list.

(b) 26⁶ = 3.09 · 10⁸ passwords, times 10⁶ is **3.1 · 10¹⁴ instructions**. In 1976: 3.09 · 10⁸ · $0.10, about **31 million dollars**. Today: 309 seconds, **five minutes**.

(c) One needs 10³⁰/10⁶ = 10²⁴ passwords. $$26^k = 10^{24}$$ gives k = $$24/\log_{10}26$$ = 24/1.415 = 17.0, so **17 letters**. *A function can be as hard as one likes: nobody has to go backward if there are only a few things that can go in.* The quality of f is one thing, the number of possible inputs is another, and the smaller of the two counts. The paper speaks only of the first.

(d) No, **once for all**. Each guess is calculated once and compared with all 10,000 entries. But the computer can draw a random number for each user, write it openly into the list, and store f(number, password). Then a guess is good for one user only, and the work grows by the factor 10,000. Careful systems do this today, and the number is called a **salt**.

**Check.** (c) 26¹⁷ = 1.1 · 10²⁴, and 26¹⁶ = 4.4 · 10²² is too few ✓.

**Answer:** (a) No. (b) 3.1 · 10¹⁴; 31 million dollars; five minutes. (c) 17 letters. (d) No; a random number for each user.

</details>

The password still travels over the line, and somebody could listen. The authors have a second idea. You choose X. Then f is applied T times, and the computer gets the end of the chain, $$f^T(X)$$. At the time t you say $$f^{T-t}(X)$$. The computer applies f t times more and must arrive at the end.

{% include figure.html name="lab19-chain" caption="A chain with T = 6. The number in a circle says how often f has been applied. The chain is made from left to right and used up from right to left. Whoever hears a link can only go on to the right, and all links there have been used." %}

**7.** Take the function f(x) = $$5^x$$ on the dial of 23, T = 6 and X = 3.

- (a) Calculate the chain. What does the computer store? What do you say at t = 1 and at t = 2, and how does the computer check it?
- (b) Somebody has heard what you said at t = 1. What would they have to find in order to log in at t = 2?
- (c) The paper: t goes up by 1 every second, and the system must work for a month. "T = 2.6 million. Both the user and the system must then iterate f an average of 1.3 million times per login. While not insurmountable, this problem obviously limits use of the technique." Check the two numbers.
- (d) The authors overlook something. What could the *computer* write down after each login, so that its work for the whole month is at most 2.6 million, however often you log in?
- (e) And *you*? You have room for a list of s links from the chain, at equal distances. How many steps do you need at most for one answer? Which s makes s + T/s smallest?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 5³ = 125 is at 10. Going on: $$5^{10}$$ at 9, $$5^9$$ at 11, $$5^{11}$$ at 22, $$5^{22}$$ at 1, $$5^1$$ = 5. The chain is **3, 10, 9, 11, 22, 1, 5**. The computer stores **5**. At t = 1 you say **1**, and the computer finds f(1) = 5. At t = 2 you say **22**: f(22) = 1, f(1) = 5 ✓.

(b) An x with $$5^x$$ at 1. That is a logarithm on the dial, the way back of Part 3. (On the dial of 23 one simply looks. On an honest dial one does not.)

(c) 30 · 86,400 = **2,592,000** ✓. The user goes T − t steps, the computer t. Over the month both have the average T/2 = **1.3 million** ✓.

(d) **The last link that was accepted.** If you were there at the time t′ and come back at t, your new word leads to the old one after t − t′ steps. So only the time since the last visit has to be walked. All these pieces together are the month: at most 2.6 million steps *in all*. By the way, whoever steals this memory finds only a link that is used up.

(e) From the nearest earlier mark in the list there are at most **T/s** steps. By the inequality of the means (lesson 5.10) s + T/s is at least 2√T, and it is smallest at **s = √T = 1,610**. A list with 1,610 numbers, and never more than 1,610 steps. *The "problem" was not in the idea. It was in the way it was carried out.*

**Check.** (d) Two logins, at t = 1 and at t = 4: 1 step, then 3 steps, together 4. The method of the paper: 1 + 4 = 5 ✓.

**Answer:** (a) 3, 10, 9, 11, 22, 1, 5; it stores 5; you say 1, then 22. (b) A logarithm. (c) Both right. (d) The last word accepted. (e) T/s; s = 1,610.

</details>

Leslie Lamport published just this in 1981, with the memory of the last word.

Now to the real signature. If there were a public lock with D and E, it would be easy: sign with your secret D, and everybody can check with E. But the authors have no such lock. So they show what one can do with a one-way function alone. The idea is Lamport's as well, "suggested to the authors by Leslie Lamport of Massachusetts Computer Associates".

For each bit of the message the signer draws two secret numbers, one for a 0 and one for a 1. The images of all of them under f are published. To sign, one *shows* for each bit the secret that belongs to it.

**8.** Again f(x) = $$5^x$$ on the dial of 23. A message has three bits. These are the secrets of the signer:

| bit | for 0 | for 1 |
| --- | --- | --- |
| 1st | 7 | 12 |
| 2nd | 14 | 6 |
| 3rd | 20 | 8 |

- (a) Which table is published? What is the signature for the message 101, and how does one check it?
- (b) The signer uses the same secrets a second time, for 011. Which messages can a stranger sign now?
- (c) The numbers of the paper: the message has N = $$10^6$$ bits. It is first shortened by a one-way function g to n = 50 bits, and each secret has k = 100 bits. "This adds kn = 5000 authentication bits to the message. It thus entails only a 5 percent data expansion during transmission (or 15 percent if the initial exchange … is included)." Check both percentages.
- (d) The sender of a contract finds 26 places in it where two wordings are equally good. They do the same with a second contract that says the opposite. How many versions of each contract are there? How many pairs with the same 50 bits are to be expected, and what can the sender do with one?
- (e) So how long must n be, if a cheat can calculate $$2^{80}$$ versions?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The images: 7 → 17 and 12 → 18, then 14 → 13 and 6 → 8, then 20 → 12 and 8 → 16.

| bit | for 0 | for 1 |
| --- | --- | --- |
| 1st | 17 | 18 |
| 2nd | 13 | 8 |
| 3rd | 12 | 16 |

The signature for 101 is **12, 14, 8**. Everybody can calculate f: 18, 13, 16. These stand in the public table at 1, 0, 1 ✓.

(b) For 011 the numbers 7, 6 and 8 are shown. Now both secrets of the first and of the second bit are known, and of the third only the one for 1. So all messages that end in 1: besides 101 and 011 also **001 and 111**. *One table is good for one message.*

(c) 5,000 of 1,000,000 is **0.5 per cent**, not 5. The initial exchange has two images for each of the 50 bits, 2 · 50 · 100 = 10,000 bits. Together that is 15,000, and **1.5 per cent**, not 15. *Both percentages are ten times too large.* The proposal is better than its inventors say. (With N = $$10^5$$ their numbers would be right.)

(d) $$2^{26}$$ = 67 million versions of each. That makes $$2^{52}$$ pairs of one honest and one dishonest contract, and each has the chance $$2^{-50}$$. **About 4 pairs** are to be expected. The sender lets the honest version be signed and later shows the dishonest one. It has the same 50 bits, so the signature fits. The authors ask that it must be hard "even given m to find a different inverse image of m′". Here nobody was given an m. The cheat chose both.

(e) $$2^{160}$$ pairs, so n should be **well over 160**. In general twice as many bits as one thinks. 256 are usual today.

**Check.** (a) $$5^{11}$$ is at 22, which is −1, so $$5^{12}$$ is at −5, at 18 ✓. (d) is the count of pairs from lesson 14.4, with two heaps in place of one.

**Answer:** (a) 17, 18; 13, 8; 12, 16; signature 12, 14, 8. (b) 001 and 111. (c) 0.5 and 1.5 per cent. (d) $$2^{26}$$; about 4; swap the contracts. (e) Over 160.

</details>

In (c) nobody was hurt. A zero was lost on the way, and the paper is still one of the great ones of its century. *But look how you found it: you did the division.* It took ten seconds.

## Part 5: Two counts about functions

One-way functions raise two questions that have nothing to do with secrets. They belong to lesson 19.8.

A cipher gives a function from keys to cryptograms: fix one plaintext, and look at what each key makes of it. Different keys can give the same cryptogram. How many keys fit a cryptogram that one has seen? The authors assume that f is like a function drawn by lot, that there are as many keys as cryptograms, and that X is drawn by lot:

> the probability that the resultant Y has k + 1 inverses is approximately $$e^{-1}/k!$$ for k = 0, 1, 2, 3, …

And then:

> The expected number of inverses is thus only 2.

**9.** Why 2? Surely it should be 1 on average, if there are as many keys as cryptograms.

- (a) A small function: 1 → b, 2 → d, 3 → b, 4 → a, 5 → b, 6 → d, and the possible values are a, b, c, d, e, f. Draw a *value* by lot. How many inverses does it have on average? Now draw an *x* by lot, and count the inverses of f(x).
- (b) Let there be N keys and N values. X has been drawn, and Y = f(X). With which chance does one of the *other* keys also land at Y? How many inverses does Y have on average?
- (c) Derive the formula with $$e^{-1}/k!$$ from lesson 14.3.
- (d) How large is the share of the values that have no inverse at all?
- (e) Does it help the thief much that several keys fit?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) By values: a has 1, b has 3, d has 2, and c, e, f have none. Average 6/6 = **1**. By x: three of the six x land at b and see 3, two land at d and see 2, one lands at a and sees 1. Average (9 + 4 + 1)/6 = **2.33**. *Whoever sits in a full bus counts many people in it. Most people sit in the full buses.*

(b) 1/N each, and there are N − 1 others. So on average 1 + (N − 1)/N, **nearly 2**. X itself is always there. That is the whole secret of the 2.

(c) The number of others is a count of many rare chances with the mean (N − 1)/N ≈ 1. So it follows the Poisson distribution with the mean 1: k others with the chance $$e^{-1}/k!$$. With X itself that makes k + 1 inverses.

(d) For a *fixed* value the number of all inverses is Poisson with the mean 1, so $$e^{-1}$$ = **37 per cent** have none.

(e) It depends on what the thief wants. For the login of Problem 6 any fitting input will do, not only the one that was used, and this is what the authors have in mind here. But with 2 of them on average that is a small gain, and against $$2^{100}$$ it is none. Whoever wants to read *other* letters with the key gains nothing at all: a wrong key that fits this one cryptogram by accident does not open the next one. (The next problem gives the exact number: on average one needs as many tries as there are *different* values that come up. By (d) these are 63 per cent of N.)

**Check.** The mean from (c): k + 1 averaged over a Poisson distribution with the mean 1 is 1 + 1 = 2 ✓.

**Answer:** (a) 1; 2.33. (b) 1/N; nearly 2. (c) k others, Poisson with the mean 1. (d) 37 per cent. (e) For a login a small factor, for reading other letters nothing.

</details>

At the end of the paper stands another one-way function, from a puzzle. Given are n whole numbers $$a_1, \dots, a_n$$. x is a list of n bits and says which of them are packed. y is the sum of those. From x to y is an addition. From y back to x is the **knapsack problem**: which of these numbers add up to exactly y? With n = 100 there are $$2^{100}$$ possible packings. But the authors warn:

> if n = 100 and each $$a_i$$ is 32 bits long, y is at most 39 bits long, and f is highly degenerate; requiring on the average only $$2^{38}$$ tries to find a solution.

**10.** Where does $$2^{38}$$ come from?

- (a) Take 2, 3, 5 and 7. Write down all 16 sums. How many *different* ones are there?
- (b) Somebody has packed x by lot and tells you only y. You try packings by lot until the sum is y. How many tries does that take on average, if the chance of y is p(y)? Average over all y that may come up, and be surprised.
- (c) Now 100 numbers of 32 bits. How large is y at most, and how many different y are there at most? Compare with the paper.
- (d) What does lesson 19.8 say about the number of packings that fit one y?
- (e) "Somewhat more trivially, if $$a_i = 2^{i-1}$$ then inverting f is equivalent to finding the binary decomposition of y." Here all $$2^n$$ sums are different. By (b) that takes $$2^n$$ tries on average. Why is it easy all the same? Unpack y = 40 and y = 28 from the list 2, 3, 7, 15, 31 as well.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 0, 2, 3, 5, 7, 8, 9, 10, 12, 14, 15 and 17: **12** different sums. 5, 7, 10 and 12 come up twice (5 = 2 + 3, 7 = 2 + 5, 10 = 3 + 7 = 2 + 3 + 5, 12 = 5 + 7 = 2 + 3 + 7).

(b) Waiting for something with the chance p takes 1/p tries on average (lesson 14.4). And y itself comes up with the chance p(y). So the average over all is

$$\sum_y p(y)\cdot\frac{1}{p(y)}=\sum_y 1$$

**the number of different sums**, here 12. How the chances are spread does not matter at all. What is rare takes long, but it rarely comes up, and the two cancel exactly.

(c) y is below 100 · $$2^{32}$$ = $$2^{38.6}$$. So y has at most 39 binary digits ✓, and there are at most $$2^{38.6}$$ different values. By (b) that is the average number of tries. The authors round it to $$2^{38}$$. In place of $$2^{100}$$ it is a matter of minutes.

(d) $$2^{100}$$ things in $$2^{38.6}$$ boxes: at least one y has $$2^{61.4}$$ packings or more. "Highly degenerate" is this crowd.

(e) (b) speaks about *blind* trying. Here one can see where to begin: the largest number that fits must be in it, because all the smaller ones together are not enough. The same holds for 2, 3, 7, 15, 31, where each number is larger than the sum of those before it. For 40: take 31, and 9 is left. 15 is too large. Take 7, 2 is left. 3 is too large. Take 2. So **40 = 31 + 7 + 2**. For 28: 15, then 7, then 3, then 2, and 1 is left. So **28 cannot be packed**. *For such a list one finds the packing at once, or knows at once that there is none.*

**Check.** (b) by hand for (a): 8 of the 12 sums have p = 1/16, and 4 have p = 2/16. 8 · (1/16) · 16 + 4 · (2/16) · 8 = 8 + 4 = 12 ✓.

**Answer:** (a) 12. (b) As many tries as there are different sums. (c) $$2^{38.6}$$. (d) Some y has at least $$2^{61.4}$$. (e) Begin with the largest; 40 = 31 + 7 + 2, and 28 cannot be packed.

</details>

The warning went unheard. Two years later Ralph Merkle and Hellman built a public lock from a list like the last one, in disguise. In 1982 Shamir took the disguise off. *"Hard in the worst case" says nothing about the case that you have built.* The authors had written that too: "There is no indication of its difficulty for any particular array."

## Part 6: Somebody builds it

"New Directions" ends with an invitation to others. It was read in Cambridge, Massachusetts. Rivest, Shamir and Adleman write about it: "Their article motivated our research, since they presented the concept but not any practical implementation of such a system."

You know the lock from lesson 19.4. Here is the original, in the authors' words:

> The encryption key is thus the pair of positive integers (e, n). Similarly, the decryption key is the pair of positive integers (d, n).

n is the product of two secret primes p and q. d has no common divisor with φ(n) = (p − 1)(q − 1), and e is the inverse of d on the dial of φ(n). One closes with $$C\equiv M^e$$ and opens with $$M\equiv C^d$$, both mod n.

Their example is small enough for one evening: p = 47, q = 59, n = 2,773 and d = 157. Letters become numbers, blank = 00, A = 01, up to Z = 26, and two letters make a block. The message is, "paraphrased", from Julius Caesar:

> ITS ALL GREEK TO ME

In numbers:

> 0920 1900 0112 1200 0718 0505 1100 2015 0013 0500

**11.** Follow the authors.

- (a) φ(n) = 2,668. Find e with the table of lesson 19.1.
- (b) The first block is 920. Calculate $$920^e$$ on the dial of 2,773.
- (c) The last block of the cryptogram is 1655. Open it. Use the two small dials of 47 and 59 as in lesson 19.4, and put the two places together.
- (d) The paper says that the power "requires at most 2 · $$\log_2(e)$$ multiplications". Its recipe begins with C = 1. For each binary digit of e, from the left, it squares C, and if the digit is 1, it multiplies by M as well. Count for e = 17 and for e = 15. Is the claim true?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2,668 = 16 · 157 + 156, and 157 = 1 · 156 + 1. So 156 = 2,668 − 16 · 157, and 1 = 157 − 156 = 17 · 157 − 2,668. The inverse of 157 is **e = 17**.

(b) Four squarings, then once more times 920:

| power | place |
| --- | --- |
| 2 | 635 |
| 4 | 1,140 |
| 8 | 1,836 |
| 16 | 1,701 |

1,701 · 920 = 1,564,920 is at **948**. The paper has 0948 ✓.

(c) On the dial of 47, 1,655 is at 10, and the exponent 157 is at 19 on the dial of 46. 10² is at 6, $$10^4$$ at 36, that is −11, $$10^8$$ at 27, $$10^{16}$$ at 24. 24 · 6 · 10 = 1,440 is at **30**.

On the dial of 59, 1,655 is at 3, and 157 is at 41 on the dial of 58. $$3^5$$ = 243 is at 7, 7² at −10, $$7^4$$ at −18, $$7^8$$ at 324, at 29. So $$3^{40}$$ is at 29, and $$3^{41}$$ at 87, at **28**.

Which number is at 30 and at 28? 30 + 47k: 30, 77, 124, … On the dial of 59 one needs 47k ≡ −2, so −12k ≡ −2, and k = 10 fits, since 120 is at 2. 30 + 470 = **500**. That is 0500, "E" and a blank. ✓

(d) For 17 = 10001 there are 5 squarings and 2 products, together 7. 2 · $$\log_2 17$$ = 8.2 ✓. For 15 = 1111 there are 4 and 4, together **8**, but 2 · $$\log_2 15$$ = **7.8**. *So taken literally it is false.* The first squaring is 1² and the first product 1 · M. If one does not count these two, there are k squarings and at most k products, where $$2^k \le e$$, and that is at most 2 · $$\log_2 e$$.

**Check.** (c) 500 = 10 · 47 + 30 and 500 = 8 · 59 + 28 ✓.

**Answer:** (a) 17. (b) 948. (c) 0500. (d) 7 and 8; true if the two empty steps are not counted.

</details>

The first line of the message goes well. But did you notice the blank?

**12.** What does a message look like that this lock does *not* change?

- (a) Two blanks are the block 0000. What is its cryptogram? And that of 0001?
- (b) Find all M with $$M^{17}\equiv M$$, first on the dial of 47, then on the dial of 59. Put them together. How many are there on the dial of 2,773?
- (c) One of them is 471. Somebody sees that 471 goes over the line and comes out as 471. Show that this person can now open every letter.
- (d) Show that *every* key of this kind leaves at least nine messages unchanged.
- (e) The authors saw something of this. If e is less than $$\log_2(n)$$, they say, choose another d. "This guarantees that every encrypted message (except M = 0 or M = 1) undergoes some 'wrap-around'". Now take d = 1,335. Is it allowed, by all rules of the paper? What is e? And what does this lock do?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) **0000 and 0001.** 0 and 1 are their own powers.

(b) On the dial of 47: M is at 0, or $$M^{16}$$ is at 1. The ring lengths divide 46 = 2 · 23, and they must divide 16, so only 1 and 2 are left. That is M at 1 or at −1. On the dial of 59 = 2 · 29 + 1 it is the same. So three places on each dial, 0, 1 and −1, and **3 · 3 = 9** addresses:

| on 47 | 59: 0 | 59: 1 | 59: −1 |
| --- | --- | --- | --- |
| 0 | 0 | 2,538 | 235 |
| 1 | 236 | 1 | 471 |
| −1 | 2,537 | 2,302 | 2,772 |

{% include figure.html name="lab19-nine" caption="The messages around 0, as places on the two dials. The nine in the middle stand still. All others jump somewhere else." %}

(c) 471 is at 1 on one dial and at −1 on the other. So 470 is a multiple of one of the primes and not of the other, and gcd(470, 2,773) = **47**. Then q = 59, and φ and d follow. The other five that are not 0, 1 or 2,772 give it away as well, but not always with M − 1. Look at which place is at 0: for 235 it is M itself, gcd(235, 2,773) = 47. One of M − 1, M and M + 1 always does it.

(d) e has no divisor in common with (p − 1)(q − 1), which is even. So e is odd, and (−1)ᵉ = −1. On each of the two dials 0, 1 and −1 stay, whatever e is, and that makes at least nine addresses.

(e) 1,335 = 3 · 5 · 89 and 2,668 = 4 · 23 · 29: no common divisor. It is not small. So it is allowed. 1,335 = 1 + 1,334, and 1,335² = 1 + 2,668 + 1,334². Since 1,334² = 2,668 · 667, this is at 1. So **e = 1,335** as well, far above $$\log_2 2773$$ = 11.4. But 1,334 is a multiple of 46 and of 58. On both dials $$M^{1334}$$ is at 1 (or M is at 0), so $$M^{1335}\equiv M$$ **for every M. This lock changes nothing.** There is a lot of "wrap-around", and it wraps every message round onto itself.

**Check.** (b) 236 = 5 · 47 + 1 = 4 · 59 ✓. 471 = 10 · 47 + 1 = 8 · 59 − 1 ✓.

**Answer:** (a) 0000, 0001. (b) 0, 1, 235, 236, 471, 2,302, 2,537, 2,538, 2,772. (c) gcd(470, 2,773) = 47. (d) 0, 1 and −1 on both dials. (e) Allowed; e = 1,335; it changes nothing.

</details>

The nine were found in 1978 by Bob Blakley and G. R. Blakley, with this very example. "Six of these nine messages constitute a definite weakness, but their discovery by a cryptanalyst or transmission by a sender is unlikely." With 600 digits it is so unlikely that nobody waits for it. *But a rule that is meant to exclude something bad should be tested on the worst thing that it lets through.*

## Part 7: What was promised, and what holds

The paper promises signatures. With the secret d somebody writes $$S = M^d$$, and everybody can check that $$S^e$$ is M. In the authors' words: "Signatures cannot be forged", and about Alice, who has received a signed message from Bob: "(Nor can she forge his signature for any other message.)"

**13.** Wiebke runs a school library and signs vouchers with the key of the paper. A voucher is a pair (m, s) of a number and its signature, and it is good if $$s^{17}\equiv m$$.

- (a) A pupil wants the voucher number 1,000, and Wiebke refuses. But when somebody asks for the numbers 8 and 125, Wiebke signs without a second thought. The signatures are 1,249 and 953. How does the pupil get the 1,000?
- (b) Another pupil wants the number 1,234 signed so that Wiebke does not see it. The pupil chooses r = 2 and sends $$1234\cdot 2^{17}$$. Which number does Wiebke see? The answer is 1,452. What is the signature for 1,234?
- (c) What does Wiebke learn from the number that arrived? Compare with the one time pad.
- (d) A signature that one gives without seeing the message: where would one want that? And how can Wiebke avoid signing something terrible, given 100 closed numbers at once that are all supposed to say the same harmless thing?
- (e) Which tool of the *first* paper repairs (a)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 8 · 125 = 1,000, and powers multiply: $$8^d\cdot125^d=1000^d$$. 1,249 · 953 = 1,190,297 is at **680**. This is Wiebke's signature under a number that Wiebke refused to sign.

(b) $$2^{17}$$ = 131,072 is at 741, and 1,234 · 741 = 914,394 is at **2,077**. That is what Wiebke sees. The signature under it is $$1234^d\cdot 2^{17d}$$, and $$2^{17d}$$ is at 2. So one divides by 2: 1,452/2 = **726**.

(c) **Nothing, if r was drawn by lot from the whole dial.** For each m that one can think of there is exactly one place of $$r^{17}$$, and so one r, that would give 2,077, and all r were equally likely. (Leave aside the few numbers that contain 47 or 59.) It is a pad of the size of the dial, used for one number only. The 2 of this pupil was chosen for easy calculation, and it is a bad pad: Wiebke tries r = 2, 3, 4 and so on, and finds the 1,234 at the first attempt.

(d) For a vote, for example: the office checks who you are, signs your closed ballot and does not know what is in it. Later the ballot is counted, because the signature is good, and nobody knows whose it is. Coins that nobody can trace were the first purpose. Against the danger Wiebke has 99 of the 100 opened, chosen by lot, and signs the last one unseen. *Whoever has hidden one bad number among them gets through with the chance 1/100.*

(e) **The one-way function g** that shortens a message. Sign g(m) and not m. Then the product of two signatures belongs to the number $$g(m_1)\cdot g(m_2)$$, and nobody knows a message with this g.

**Check.** (b) $$726^{17}$$: 726² is at 206, $$726^4$$ at 841, $$726^8$$ at 166, $$726^{16}$$ at 2,599, and 2,599 · 726 = 1,886,874 is at 1,234 ✓.

**Answer:** (a) 680. (b) 2,077; 726. (c) Nothing. (d) Votes and coins; open 99 of 100. (e) Sign g(m).

</details>

David Chaum described the blind signature in 1983. *What is a hole in one place is a tool in another.*

In Section X the authors have to solve a practical problem. A message is a number below some limit h, but the dial has n places, and n lies between h and 2h. What if a cryptogram comes out too large? "It is repeatedly re-enciphered until it is less than h." And they add: "(Infinite looping is not possible, since at worst a message is enciphered as itself.)"

**14.** Two uses of a ring.

- (a) Take n = 55, e = 3 and h = 40. Encipher 6, 14 and 20 by this rule.
- (b) Prove the sentence in brackets. Why do two different messages never get the same cryptogram?
- (c) Show that on average over all messages below h one needs at most n/h steps, so fewer than 2.
- (d) Now be the thief. You have the cryptogram 948 and the public key (17, 2773), and nothing else. You encipher 948, then the result, then its result, and so on. Show that after 44 steps you are back at 948. How do you read the message?
- (e) "Additional security is provided by ensuring that (u − 1) also has a large prime factor." Here u is a large prime factor of p − 1. Against what does this help?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 20³ = 8,000 is at **25**, one step. 14³ is at 49, too large. 49 is −6, and −216 is at **4**, two steps. 6³ is at 51, then −64 at 46, then −729 at 41, then −2,744 at 6. So 6 becomes **6**, after four steps. That is the "at worst" of the paper.

(b) E is a one-to-one function on a finite set, so everybody runs round a ring (lesson 19.3). M lies on its ring, and M is below h. So at the latest when one comes back to M, one has met a number below h. And the way back is unique: from the cryptogram go backward to the *first* number below h. That is M, and no other message has this cryptogram.

(c) Count the steps by where they *arrive*. Each message has exactly one arrival below h: h in all. The other arrivals are at numbers from h to n − 1. Each of these is met by at most one message, since the ring has only one way in. So there are at most h + (n − h) = n steps for h messages, **on average at most n/h**. For (a) it is 52/40 = 1.3, and n/h = 1.375. The three numbers 44, 45 and 54 stand alone, and nobody meets them.

(d) After k steps M has become $$M^{17^k}$$. On the dial of 1,334 = 2 · 23 · 29 the exponent 17 has a ring: on the dial of 23 its length is 22, on that of 29 it is 4 (since 17² = 289 = 10 · 29 − 1), on that of 2 it is 1. Together lcm(22, 4) = **44**. So $$17^{44}$$ is at 1 on the dial of 1,334, and $$M^{17^{44}}\equiv M$$ on both dials. The number *just before* 948 is the one that became 948: after **43 steps** you read **920**.

{% include figure.html name="lab19-ring" caption="The ring of the first block, with 44 places. The owner of the key goes one step back. The thief goes the long way round." %}

(e) Exactly against (d). The ring of e on the dial of u has a length that divides u − 1. If u − 1 has a huge prime factor, then the ring is huge, except for a few unlucky e. In the example u is 23 and 29, and u − 1 is 22 and 28.

**Check.** (d) 17 on the dial of 23: the length divides 22. $$17^2$$ is at 13, so not 2. $$17^{11}$$: $$17^4$$ is at 8, $$17^8$$ at 18, 18 · 13 · 17 = 3,978 is at 22, so not 11. So it is 22 ✓.

**Answer:** (a) 6, 4, 25. (b) E runs in rings. (c) Each large number is met at most once. (d) 44; one step before the end stands 920. (e) Against short rings.

</details>

G. J. Simmons and M. J. Norris pointed to this way round in 1977, before the paper was even printed. With honest sizes the ring is so long that the thief would find the factors of n sooner.

The third promise is a proof that you can finish. The authors want to show that the secret d is worth as much as p and q: "once d is known n could be factored easily". They refer to Miller for it. With the tools of this stage it takes half a page.

**15.** You know n = 2,773, e = 17 and d = 157. You do not know p and q.

- (a) ed − 1 is a multiple of φ(n). Write it as a power of 2 times an odd number u.
- (b) $$2^u$$ is at 471, and 471² is at 1. What follows?
- (c) $$3^u$$ is at 1. Why does this not help? For which share of all bases does the method work? (On the dial of 47, $$a^u$$ is at 1 for one half of the places and at −1 for the other half. The same holds for 59.)
- (d) An office has given d to somebody who should not have it. They choose a new e and a new d, and keep n. Is that enough?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 17 · 157 − 1 = 2,668 = **4 · 667**.

(b) 471 is a square root of 1, but neither 1 nor −1. So 471² − 1 = 470 · 472 is a multiple of n, and neither factor is. The two primes are shared out among them: gcd(470, 2,773): 2,773 = 5 · 470 + 423, 470 = 423 + 47, 423 = 9 · 47. So **p = 47**, and q = 59. It is an old friend from Problem 12.

(c) 1 is the root that one had before: gcd(0, n) = n. One needs +1 on one dial and −1 on the other. The four combinations of ±1 are equally frequent (lesson 19.3, two addresses), and two of them help: **one half**. After ten bases one has missed with the chance 1/1,024.

(d) **No.** Whoever has the old d takes n apart and calculates every new d. *n is burnt.* The same is true for a firm in which several people have different keys with the same n: each of them can open the letters of all.

**Check.** 471² = 221,841 = 80 · 2,773 + 1 ✓.

**Answer:** (a) 4 · 667. (b) gcd(470, 2,773) = 47. (c) It is the trivial root; one half. (d) No, n must be new.

</details>

## Part 8: How long is long enough?

"The reader is challenged to find a way to 'break' our method." The most direct way is to take n apart. The authors report how long that takes with the best method they know, due to Richard Schroeppel. For n it needs about

$$\begin{aligned} e^{\sqrt{\ln n\cdot\ln\ln n}} &= n^{\sqrt{\ln\ln n/\ln n}} \\[4pt] &= (\ln n)^{\sqrt{\ln n/\ln\ln n}} \end{aligned}$$

steps. And they give a table, with one millionth of a second for each step:

| digits | steps | time |
| --- | --- | --- |
| 50 | 1.4 · 10¹⁰ | 3.9 hours |
| 75 | 9.0 · 10¹² | 104 days |
| 100 | 2.3 · 10¹⁵ | 74 years |
| 200 | 1.2 · 10²³ | 3.8 · 10⁹ years |
| 300 | 1.5 · 10²⁹ | 4.9 · 10¹⁵ years |
| 500 | 1.3 · 10³⁹ | 4.2 · 10²⁵ years |

**16.** Read the table with a pencil.

- (a) Show that the three forms are the same number.
- (b) Recalculate the line for 200 digits.
- (c) From 100 to 200 digits: by which factor does the work of the thief grow, and by which factor that of the owner, if it grows like the cube of the number of digits? By which factor would it grow for a thief who tries all divisors up to √n?
- (d) A number of 200 digits, the product of two primes with 100 digits each, was taken apart in public in May 2005, 27 years after the table. Which two assumptions of the table did not hold?
- (e) Today's best method needs about $$e^{1.923\,(\ln n)^{1/3}(\ln\ln n)^{2/3}}$$ steps. Compare it with Schroeppel's for 200 digits and for 617 digits. (That is the length of a key with 2,048 binary digits.)

{% include figure.html name="lab19-table" caption="The work to take a number apart, on a scale of powers of ten. Trying all divisors is far above the picture for all but the shortest numbers." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Write L for ln n. The second form is $$e^{L\sqrt{\ln L/L}}$$, and $$L\sqrt{\ln L/L}=\sqrt{L\ln L}$$. The third is $$e^{\ln L\cdot\sqrt{L/\ln L}}$$, and that is $$\sqrt{L\ln L}$$ again ✓.

(b) L = 200 · 2.3026 = 460.5, ln L = 6.132. The product is 2,824, its root 53.14. $$e^{53.14}$$ = $$10^{23.08}$$ = **1.2 · 10²³** ✓. That is 1.2 · 10¹⁷ seconds, and a year has 3.156 · 10⁷ of them: **3.8 · 10⁹ years** ✓.

(c) The thief: 1.2 · 10²³/2.3 · 10¹⁵ = **5 · 10⁷**. The owner: 2³ = **8**. Trying all divisors: from 10⁵⁰ to 10¹⁰⁰, **10⁵⁰**. *Schroeppel's method lies between a power and an exponential.* In the second form one sees it: a power of n, but with an exponent that slowly falls, from 0.154 to 0.115.

(d) First, *one* machine with a millionth of a second for each step. Machines became faster, and one uses many at once. Second, *this* method. Better ones were found. The arithmetic of the table is right.

(e) 200 digits: $$L^{1/3}$$ = 7.72 and $$(\ln L)^{2/3}$$ = 3.35, so the exponent is 49.7, about **4 · 10²¹** steps: 30 times fewer. 617 digits: L = 1,420.7, ln L = 7.259. Schroeppel: $$e^{101.6}$$ = 1.3 · 10⁴⁴. The new one: 1.923 · 11.24 · 3.749 = 81.0, about **1.6 · 10³⁵**. *That is almost a thousand million times fewer.* One third in the exponent makes the difference, and it shows only when the numbers are long.

**Check.** The line for 50 digits: L = 115.1, ln L = 4.746, the root of 546.4 is 23.38, and $$e^{23.38}$$ = 1.4 · 10¹⁰. At a millionth of a second that is 14,000 seconds, 3.9 hours ✓.

**Answer:** (a) All are $$e^{\sqrt{L\ln L}}$$. (b) Right. (c) 5 · 10⁷; 8; 10⁵⁰. (d) One slow machine, and no better method. (e) 30 times fewer; about 10⁹ times fewer.

</details>

In the summer of 1977 a number with 129 digits was printed in the *Scientific American*, with a message in this lock and 100 dollars for the first who could read it. By the table it should have held for 23,000 years. In April 1994 more than 600 volunteers with 1,600 machines had it in two parts. The message was: "The magic words are squeamish ossifrage."

To make a key one needs large primes. The authors draw odd numbers with 100 digits until one is prime: "about (ln 10¹⁰⁰)/2 = 115 numbers will be tested". The test is by Solovay and Strassen. For a number b one draws a from 1 to b − 1 and looks whether two quantities agree on the dial of b (the next problem has them). If b is prime, they always agree. If not, they disagree for at least half of all a. Such an a is a **witness** against b. Then:

> If (6) holds for 100 randomly chosen values of a then b is almost certainly prime; there is a (negligible) chance of one in $$2^{100}$$ that b is composite.

(Composite means: not prime.)

**17.** Read the last sentence once more, slowly.

- (a) Check the 115.
- (b) Suppose one makes not 100 tests but 5. What *is* at most 1/32? Say it as "the chance of … if …".
- (c) Draw 115 odd numbers, among them one prime on average. How many of the others may pass five tests? A number has passed. How likely is it that it is not prime?
- (d) So what is wrong with the sentence? Is it dangerous with 100 tests?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ln 10¹⁰⁰ = 230.26. Near 10¹⁰⁰ one number in 230 is prime, and among the odd ones **one in 115** ✓.

(b) The chance that b *passes*, **if b is composite**.

(c) 114 composite numbers, each with a chance of at most 1/32: up to **3.6** pass. The prime passes for certain. So among 4.6 that have passed, 3.6 may be composite: **up to 78 per cent**. By the pattern of the sentence one would have said 3 per cent.

(d) It turns the condition round. "Passes, if composite" is not "composite, if it has passed". This is the slip of lesson 14.2, and it needs Bayes' rule: how frequent are primes to begin with? With 100 tests the true limit is 114 in $$2^{100}$$. That is a hundred times more than claimed and still nothing at all. *The sentence is wrong and harmless.* With five tests the same sentence would be wrong and expensive.

**Check.** 107 tests would be enough for the claim as it stands, since 114/$$2^{107}$$ is below 1/$$2^{100}$$ ✓.

**Answer:** (a) 230.26/2. (b) Passing, given composite. (c) 3.6; up to 78 per cent. (d) The condition is turned round; no.

</details>

**18.** Why at least half? For odd b, the test compares $$a^{(b-1)/2}$$ on the dial of b with a number J(a, b) that is 1 or −1. The paper gives a recipe for J:

- if a = 1, then J = 1,
- if a is even, then J(a, b) = J(a/2, b) · $$(-1)^{(b^2-1)/8}$$,
- else J(a, b) = J(b mod a, a) · $$(-1)^{(a-1)(b-1)/4}$$.

If a has a divisor in common with b, then b is composite anyway. You may use that J(a, b) · J(a′, b) = J(aa′, b).

- (a) b = 15. Test a = 2 and a = 14.
- (b) Call a a **liar** if a composite b passes the test with it. Show: a liar times a liar is a liar, and a liar times a witness (without a divisor in common with b) is a witness.
- (c) Somebody gives you *one* witness w for b that has no divisor in common with b. Show that at least half of all a are witnesses.
- (d) For 15 the only liars are 1 and 14. Carry out (c) with w = 2. How large is the share of the witnesses among 1 to 14?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) a = 2: $$2^7$$ = 128 is at 8. That is neither 1 nor −1, so 2 is a **witness**. a = 14: 14 is −1, and (−1)⁷ = −1. J(14, 15) = J(7, 15) · $$(-1)^{28}$$. J(7, 15) = J(1, 7) · $$(-1)^{6\cdot14/4}$$ = $$(-1)^{21}$$ = −1. They agree: 14 is a **liar**.

(b) Both sides of the test multiply: $$(aa')^{(b-1)/2}$$ is the product of the two powers, and J(aa′, b) the product of the two J. If both agree, the products agree. If one agrees and the other does not, then the products do not agree, because one may cancel the part that does (it is 1 or −1).

(c) Multiply every liar by w. By (b) the results are all witnesses. They are all different, because w can be undone. So **there are at least as many witnesses as liars.** And the a with a common divisor are witnesses on top.

(d) 1 · 2 = 2 and 14 · 2 = 28, at 13. So 2 and 13 are witnesses, against the two liars. In truth 12 of 14 are witnesses, **86 per cent**.

**Check.** 13 is −2: $$(-2)^7$$ = −128 is at 7, neither 1 nor −1 ✓.

**Answer:** (a) Witness; liar. (b) Products of agreements agree. (c) Pair each liar with liar times w. (d) 2 and 13; 12 of 14.

</details>

That there is at least one such w for every composite b is the harder half, and Solovay and Strassen proved it. For b = 561, which fooled the test of Fermat in lesson 19.3 with every honest a, only 80 of 560 are liars here.

## Part 9: Two pages with three slips

Now to the question of the long numbers. It is older than the other two. In the autumn of 1960 Kolmogorov held a seminar at Moscow University, and he put his conjecture before the audience: n² steps, and nobody can do it with fewer. Karatsuba was 23. In 1995 he wrote down what happened:

> I began to think actively about the n² conjecture, and exactly within a week I found that the algorithm with whose aid I hoped to derive a lower estimate for M(n) provided an estimate of the form M(n) = O($$n^{\log_2 3}$$)

He had looked for a proof that it cannot be done, and in his hands lay a way to do it. He told Kolmogorov, and "Kolmogorov was very agitated because this contradicted his very plausible conjecture." At the next meeting Kolmogorov presented the method himself, "and at this point the seminar was terminated".

The paper of 1962 has two pages. Its idea is one line. Multiplying can be done with squares, since ab = ¼[(a + b)² − (a − b)²]. So it is enough to square quickly. Cut a number with 2m binary digits into the front half A and the back half B. Then, in the paper's words, a "formula shows that squaring a 2m-digit number reduces to three squarings of m-digit numbers". Here is the formula as it is printed, with A and B for the two halves:

$$\begin{aligned} &2^{m-4}\,[A+B]^2 \\[4pt] &+(2^{2m}-2^{m-4})\,A^2 \\[4pt] &+(1-2^{m-4})\,B^2 \end{aligned}$$

**19.** Never believe a formula before you have put in a number.

- (a) Take the number 9. In binary it is 1001, so m = 2. What are A and B? What does the printed formula give?
- (b) Which formula is right? Derive it from $$x = 2^mA+B$$.
- (c) How many squarings of halves are needed? How many would it be with $$A^2$$, $$B^2$$ and the product AB, if a product costs two squarings?
- (d) A + B can have m + 1 digits. A footnote says that this does no harm, because of $$(2a+b)^2=4a^2+4ab+b^2$$ "where b = 0, 1". Explain it with A = 13 and B = 14.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A = 10 in binary, that is 2, and B = 01, that is 1. The printed formula has $$2^{-2}$$ = ¼ in it: ¼ · 9 + (16 − ¼) · 4 + (1 − ¼) · 1 = 2.25 + 63 + 0.75 = **66**. But 9² is **81**.

(b) $$x^2=2^{2m}A^2+2^m\cdot2AB+B^2$$, and 2AB = (A + B)² − A² − B². Put it in and collect:

{% include figure.html name="lab19-square" caption="The square over A and B. The two squares on the diagonal are known, and so the two rectangles AB come free with the large square." %}

$$\begin{aligned} x^2 &= 2^m(A+B)^2 \\[4pt] &\quad+(2^{2m}-2^m)A^2 \\[4pt] &\quad+(1-2^m)B^2 \end{aligned}$$

So **at all three places $$2^{m-4}$$ must be $$2^m$$.** Test: 4 · 9 + 12 · 4 − 3 · 1 = 36 + 48 − 3 = 81 ✓.

(c) **Three**: A, B and A + B. With the product it would be **four**. Everything else is adding, and multiplying by a power of 2, which is only a shift of the digits.

(d) A + B = 27 is 11011 in binary, five digits in place of four. Take off the last digit: 27 = 2 · 13 + 1. Then 27² = 4 · 13² + 4 · 13 · 1 + 1 = 676 + 52 + 1 = **729**. Only 13² is a real squaring, and 13 has four digits. The middle term is 0 or a shifted a.

**Check.** 27² = 729 ✓.

**Answer:** (a) 2 and 1; 66 in place of 81. (b) $$2^m$$ at all three places. (c) Three against four. (d) Split off the last digit.

</details>

*The central formula of one of the most famous papers about computing is printed wrong, three times.* And there is more. The first theorem of the paper is by Yuri Ofman. It is about machines made of small parts that work at the same time. N is the number of parts and T the number of beats that they need. The sign ≍ means "grows like", from both sides, the Θ of lesson 8.6. The theorem says that for each s from 1 to m there is a machine for two numbers of m digits with

$$N\asymp\frac{m^2}{3},\qquad T\asymp s\log_2m$$

"For s = 1 we get a machine with N ≍ m², T ≍ $$\log_2 m$$, for s = m one with N ≍ m, T ≍ m log m."

**20.** Two more repairs, and then the proof.

- (a) Look at the two special cases. What must stand in place of the 3?
- (b) What can one buy with s? Calculate N · T.
- (c) The lemma for Karatsuba's theorem reads, as printed: "If the squaring of an r-digit number can be done by a machine with N = $$N_r$$, T = $$T_r$$, then for the squaring of a $$2^{r+1}$$-digit number one can build a machine with $$N_{r+1}=3N_r+c\cdot2^r$$, $$T_{r+1}=T_r+c_1\cdot r$$." Which word is wrong?
- (d) "With the help of the lemma the proof by induction is easy." Do it. Take $$N_0=T_0=1$$ and $$c = c_1 = 1$$, and find formulas for $$N_r$$ and $$T_r$$.
- (e) Compare with the theorem: $$N\asymp m^{\log_2 3}$$ and $$T\asymp\log^2m$$. What is N · T now?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At s = 1 it must be m², at s = m it must be m. So it is **s**: N ≍ m²/s. A handwritten s can look like a 3.

(b) **Time against parts.** With s = 1 each digit has its own row of parts, and all work at once. With s = m there is one row that is used again and again. N · T ≍ m² log m, *whatever s is*. One can choose where to save, but not save.

(c) It must be "a **$$2^r$$-digit** number". Only then does doubling lead to $$2^{r+1}$$.

(d) $$N_r$$: 1, 4, 14, 46, … Divide by $$3^r$$, or guess: **$$N_r=2\cdot3^r-2^r$$**. One step further: 3(2 · 3ʳ − 2ʳ) + 2ʳ = $$2\cdot3^{r+1}-2^{r+1}$$ ✓. $$T_r$$ = 1 + (0 + 1 + … + (r − 1)) = **1 + r(r − 1)/2**.

(e) With m = $$2^r$$ we have $$r = \log_2 m$$ and $$3^r=m^{\log_2 3}$$ (lesson 4.6). So N grows like $$m^{1.585}$$ and T like log² m ✓. The product is $$m^{1.585}\log^2m$$, and in the long run that is less than m² log m. *Here for the first time something is saved, and not only moved.*

**Check.** $$N_2$$ = 3 · 4 + 2 = 14 = 2 · 9 − 4 ✓. $$T_3$$ = 1 + 0 + 1 + 2 = 4 = 1 + 3 ✓.

**Answer:** (a) s. (b) Time against parts; m² log m always. (c) $$2^r$$ digits. (d) $$2\cdot3^r-2^r$$ and 1 + r(r − 1)/2. (e) $$m^{1.585}\log^2m$$.

</details>

How can three slips stand in two pages? Karatsuba's report of 1995 gives a hint. Kolmogorov had written the paper, "probably in collaboration with Ofman", and sent it in under the names of the two. "I learned about the article only when I was given its reprints." *So the one who had found the method never read the proofs.* It is only a hint. But have your own texts read by the person who knows the matter best, before they are printed.

## Part 10: The trick by hand

Today one does it without the detour over squares. Karatsuba gives this form in 1995 as well. Cut both numbers in halves, a into $$a_1$$ in front and $$a_2$$ behind, b into $$b_1$$ and $$b_2$$. Then one needs $$a_1b_1$$, $$a_2b_2$$, and the sum $$a_1b_2+a_2b_1$$, which is

$$(a_1+a_2)(b_1+b_2)-a_1b_1-a_2b_2$$

You saw this line in lesson 1.4, for numbers with two digits. Now it goes to work.

**21.** 5,263 · 2,914.

- (a) Calculate it with three products of numbers of two (or three) digits.
- (b) Do it the way of 1962: ab = ¼[(a + b)² − (a − b)²], and each square with three smaller squares. How many products are there now? Does it matter for large n?
- (c) Go down to single digits, for numbers with 1,024 digits. How many products of single digits does the school need, how many the trick? (Do not count the carries.)
- (d) Could one get by with *two* products in place of three? Think of $$a_1b_1$$, $$a_1b_2+a_2b_1$$ and $$a_2b_2$$ as three unknown quantities, and use lesson 12.9.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 52 · 29 = 1,508. 63 · 14 = 882. (52 + 63)(29 + 14) = 115 · 43 = 4,945. The middle: 4,945 − 1,508 − 882 = 2,555. Now with the zeros: 15,080,000 + 255,500 + 882 = **15,336,382**.

(b) a + b = 8,177 and a − b = 2,349. Two squares, each with three smaller ones: 81, 77, 158 and 23, 49, 72. **Six in place of three.** For large n it is a factor 2, and the exponent stays the same.

(c) 1,024 = $$2^{10}$$. The school: 4¹⁰ = **1,048,576**. The trick: 3¹⁰ = **59,049**, about 18 times fewer.

(d) No, if after the products one only adds, subtracts and multiplies by fixed numbers. The three quantities are independent of each other: with $$a_1=b_1=1$$ and zeros elsewhere only the first is not 0, with $$a_2=b_2=1$$ only the last, and with $$a_1=b_2=1$$ only the middle one. So none can be written with the other two. If all three were sums of multiples of two products P and Q, they would live in a space with only two dimensions. **Three independent things do not fit there.** So with a cut into two halves, three is the end.

**Check.** (a) on the dial of 9: 5,263 is at 7 and 2,914 at 7, and 49 is at 4. 15,336,382 has the digit sum 31, at 4 ✓.

**Answer:** (a) 15,336,382. (b) Six; only a factor 2. (c) 1,048,576 and 59,049. (d) No, three independent quantities need three products.

</details>

How large must the numbers be before the trick pays? In 1995 Karatsuba counts it with care, in single steps with binary digits. The school way of squaring takes at most 8n². For the trick, with φ(n) steps:

$$\begin{aligned} \varphi(n) &\le 3\varphi(n/2)+6n+56n+24 \\[4pt] &\le 3\varphi(n/2)+70n \end{aligned}$$

and from it, with φ(1) = 1, he gets φ(n) < 210 · $$n^{\log_2 3}$$.

**22.** When does it pay?

- (a) For which n is the second step true? Try n = 2.
- (b) Solve φ(n) = 3φ(n/2) + 70n with φ(1) = 1, for n = $$2^m$$. Compare with the 210.
- (c) From which n is 210 · $$n^{1.585}$$ below 8n²? A student concludes: "Below that one should multiply as at school." What do you say?
- (d) Halve only *once*, and square the three halves as at school. From which n does this pay?
- (e) Take n = 2,048. How many steps does the school need? How many does the trick need if one goes down to single digits? And how many if one stops halving at 32 digits?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 62n + 24 ≤ 70n means n ≥ 3. **For n = 2 it is false**: 148 > 140. It does no harm: the square of a number with two digits needs hardly any steps, and one could begin the count at 2.

(b) Each row of the tree costs 1.5 times the row above. The rows add up to 70n(1 + 1.5 + … + 1.5ᵐ⁻¹) = 140(3ᵐ − 2ᵐ), and at the bottom there are 3ᵐ single digits:

$$\varphi(n)=141\cdot3^m-140\cdot2^m$$

So already the same rule gives **141** in place of 210. He says that the constants were "overestimated … intentionally so that all calculations become as simple as possible".

(c) $$n^{2-1.585}$$ > 210/8 = 26.25, so n > $$26.25^{2.41}$$, about **2,626 digits**. The student compares two *ceilings*. That one ceiling is lower does not say that the thing under it is lower. And above all one does not have to choose for ever. One can choose at each halving.

(d) 3 · 8(n/2)² + 70n < 8n² means 70n < 2n², so **n > 35**. Not 2,626.

(e) School: 8 · 2,048² = **33.6 million**. All the way down, by (b) with m = 11: 141 · 177,147 − 140 · 2,048 = **24.7 million**. With the stop at 32 there are six halvings: 3⁶ = 729 squares of 32 digits at 8,192 steps each are 5.97 million, and joining costs 70 · 2,048 · (1 + 1.5 + … + 1.5⁵) = 2.98 million. Together **8.95 million**. *The trick alone saves a quarter. The trick with the right place to stop saves three quarters.*

{% include figure.html name="lab19-mix" caption="Steps for n binary digits, divided by the 8n² of the school. The trick all the way down begins badly. The mixture is never worse than the school." %}

**Check.** (b) for n = 2: 141 · 3 − 280 = 143 = 3 · 1 + 140 ✓.

**Answer:** (a) n ≥ 3. (b) 141 · 3ᵐ − 140 · 2ᵐ. (c) About 2,626; one may choose at each halving. (d) From 36 digits on. (e) 33.6, 24.7 and 8.95 million.

</details>

*The question is not whether a good idea is better than a simple one. The question is where to hand over from one to the other.* Every serious program for long numbers has such a place, and somebody has measured it.

## Part 11: More pieces

> It is quite clear that by splitting a and b into a greater than two number of summands, we can derive a more accurate estimate for M(n).

Is it? With three pieces there are nine products, and we would have to get by with five. Lesson 5.9 shows how. Write the pieces as coefficients of a polynomial.

**23.** 123 · 321. Take A(x) = x² + 2x + 3 and B(x) = 3x² + 2x + 1. Then the numbers are A(10) and B(10), and the product is C(10) with C = A · B.

- (a) Which degree has C? How many values of C determine it?
- (b) Calculate C at 0, 1, −1 and 2, each as *one* product. The fifth value is the first coefficient of C. Find all coefficients, and C(10).
- (c) Which "values" does Karatsuba's trick use?
- (d) With k pieces one needs 2k − 1 products of numbers with n/k digits. Which exponent does that give? Calculate it for k = 2, 3, 10 and 1,000. What happens as k grows?
- (e) So why does nobody cut into a thousand pieces?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Degree 4, and **five** values determine it.

(b) C(0) = 3 · 1 = 3. C(1) = 6 · 6 = 36. C(−1) = 2 · 2 = 4. C(2) = 11 · 17 = 187. The first coefficient is 1 · 3 = 3. Write C = 3x⁴ + px³ + qx² + rx + 3. From C(1): p + q + r = 30. From C(−1): q − p − r = −2. So q = 14 and p + r = 16. From C(2): 48 + 8p + 56 + 2r + 3 = 187, so 8p + 2r = 80, and p = r = 8. **C = 3x⁴ + 8x³ + 14x² + 8x + 3**, and C(10) = 30,000 + 8,000 + 1,400 + 80 + 3 = **39,483**.

(c) $$A(x)=a_1x+a_2$$. The value at **0** is $$a_2b_2$$, the value at **1** is $$(a_1+a_2)(b_1+b_2)$$, and $$a_1b_1$$ is the first coefficient. Three values for degree 2.

(d) $$M(n)=(2k-1)M(n/k)+\dots$$ gives $$\log_k(2k-1)$$ (lesson 19.5):

| k | exponent |
| --- | --- |
| 2 | 1.585 |
| 3 | 1.465 |
| 10 | 1.279 |
| 1,000 | 1.100 |

ln(2k − 1)/ln k is at most 1 + ln 2/ln k, and that goes to **1**. One comes as near to n as one likes.

(e) Because of what the exponent hides: 1,999 values to calculate, and a system with 1,999 unknowns to solve, in every row. The number in front grows with k so quickly that such a method would only pay for numbers that nobody has.

**Check.** 123 · 321 = 39,483 ✓.

**Answer:** (a) 4; five. (b) 3, 36, 4, 187, 3; 39,483. (c) 0, 1 and the first coefficient. (d) $$\log_k(2k-1)$$; it goes to 1. (e) The numbers in front.

</details>

Andrei Toom published this in 1963. The next great step came from Stage 17. If one takes as places not 0, 1, −1 and 2 but the points of a circle, then the values are a Fourier transform, and for that there is the quick way of lesson 17.8.

## Part 12: One second on the train

Back to Eike. A key today has 2,048 binary digits. To sign once, a computer raises a number to a power with 2,048 digits: that takes about 3,072 multiplications with remainder.

**24.** What does Karatsuba bring for Rivest, Shamir and Adleman?

- (a) They say that the time "increases no faster than the cube of the number of digits in n". Why the cube? By which factor does the time grow if the keys get twice as long, at school and with the trick?
- (b) The owner knows p and q and can work on the two small dials (Problem 11 (c)). There the numbers and the exponents have half as many digits. By which factor is this quicker, at school and with the trick?
- (c) In Problem 22 (e) a *square* of 2,048 digits cost 8.95 million steps, and by the same rule one of 1,024 digits costs 2.94 million. Let a product cost as much as a square (in the form of Part 10 it needs three smaller products, too). Let the remainder cost twice as much as the product. How many steps does one signature take in one piece, and how many on the two dials? How long does that last with $$10^{12}$$ steps a second?
- (d) There is a danger in (b). The library signs 920, whose signature is 192: at 4 on the dial of 47 and at 15 on the dial of 59. Because of a fault in the chip, the first place comes out as 5. The computer puts 5 and 15 together and sends 428. Show that anybody who has the public key can now find p and q. How can one prevent it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The number of multiplications grows like n, each costs n², together **n³**. Twice as long: at school 2 · 4 = **8**, with the trick 2 · 3 = **6**.

(b) Half as many multiplications, and each costs ¼ at school or ⅓ with the trick. But there are two dials. School: 2 · ½ · ¼ = ¼, **4 times** quicker. Trick: 2 · ½ · ⅓ = ⅓, **3 times**. *The better one multiplies, the less it brings to have smaller numbers.*

(c) In one piece: 3,072 · 3 · 8.95 million = **8.2 · 10¹⁰** steps, 0.08 seconds. On the two dials: 2 · 1,536 · 3 · 2.94 million = **2.7 · 10¹⁰**, 0.03 seconds.

(d) $$428^{17}$$ is at 743. This must be 920 on the dial of 59, where all went well, but not on the dial of 47. So 743 − 920 = −177 is a multiple of one prime and not of the other: gcd(177, 2,773) = **59**. *One wrong digit, and the key is open.* The remedy costs next to nothing: raise the result to the 17th power before it leaves the house, and send it only if 920 comes out.

**Check.** 428 = 9 · 47 + 5 = 7 · 59 + 15 ✓. 177 = 3 · 59 ✓.

**Answer:** (a) n multiplications of n²; 8 and 6. (b) 4 and 3. (c) 8.2 · 10¹⁰ and 2.7 · 10¹⁰; 0.08 and 0.03 seconds. (d) gcd(177, 2,773) = 59; test the signature first.

</details>

The danger in (d) was found in 1996 by Dan Boneh, Richard DeMillo and Richard Lipton. They compared a right signature with a wrong one. That the wrong one alone is enough, as here, was seen soon after by Arjen Lenstra. It had taken eighteen years, although the mathematics is that of Problem 15.

**25.** Now build the second on the train yourself. Take the dial of q = 107 with α = 2 from Problem 5 for the secret, and the key (17, 2773) with d = 157 for the railway's signature. The telephone draws X = 8, the railway's computer X = 15.

- (a) Which numbers go through the air first? Which secret do both have afterwards?
- (b) In lesson 19.4 a stranger could stand in the middle and agree on a secret with both. So the railway signs. It puts both public numbers into one block, its own first, 2642, and signs this. Calculate the signature on the two small dials or by squaring. How does the telephone check it?
- (c) Why must the number of the *telephone* be in the block as well? What could a stranger do who has recorded the conversation of yesterday?
- (d) The telephone knows that the signature belongs to the key (17, 2773). How does it know that this key belongs to the railway? Look for the answer in Section IV of the second paper: "The user can check the signature with the public file's encryption algorithm $$E_{PF}$$."
- (e) Make a list: what of all this has been proved, what is an assumption, and what is trust?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$2^8$$ = 256 is at **42**, and $$2^{15}$$ = 32,768 at **26**. The secret is $$26^8\equiv42^{15}$$: 26² is at 34, $$26^4$$ at 86, that is −21, and $$26^8$$ at 441, at **13**.

(b) On the dial of 47 the block 2,642 is at 10, and $$10^{19}$$ is at 30 (Problem 11). On the dial of 59 it is at 46, that is −13. Squaring again and again gives −8, 5, 25, 35 and −14 for the powers 2, 4, 8, 16 and 32. And 41 = 32 + 8 + 1, so −14 · 25 · (−13) = 4,550, at 7. Which number is at 30 and at 7? 30 + 47k ≡ 7 on the dial of 59 means −12k ≡ −23, so 12k ≡ 23, and k = 56 fits, since 672 = 11 · 59 + 23. That gives 30 + 47 · 56 = 2,662. **The signature is 2,662.** The telephone calculates $$2662^{17}$$, gets 2,642, cuts it into 26 and 42, and finds its own 42 in it.

{% include figure.html name="lab19-train" caption="The whole conversation. Everything above the last line is said aloud." %}

(c) Without the 42 a signature would be good for ever. A stranger could play yesterday's 26 with yesterday's signature. They do not know the 15 and could not read along. But if this 15 ever became known, they could pretend to be the railway from then on. *With a fresh number of the telephone in it, a signature is an answer to this question only.* It is the challenge for the aircraft in the first paper: "The radar sends a time-varying challenge to the airplane."

(d) Somebody has signed the sentence "(17, 2773) belongs to the railway", and the telephone knows the key of this somebody. It was in the telephone when it was bought. That is the "single secure meeting" of the second paper. The need for a courier has not vanished. *It has shrunk to one for all.*

(e) **Proved:** that both get the same secret, that D undoes E, that the signature fits only this message on this dial, that the trick calculates right. **Assumed:** that logarithms and factors are hard to find, that nobody gets by without them, that the "random" numbers are random. **Trust:** in those who signed the sentence of (d), in the maker of the telephone, and in Eike, who has typed in the right address.

**Check.** 2,662 = 56 · 47 + 30 = 45 · 59 + 7 ✓.

**Answer:** (a) 42 and 26; 13. (b) 2,662; to the 17th power. (c) So that it cannot be used again. (d) By a signature of somebody whose key is in the telephone. (e) See the list.

</details>

## What became of the three papers

Diffie and Hellman were not the first, and neither were Rivest, Shamir and Adleman. James Ellis had asked the same question in 1970, Clifford Cocks had found the lock with two primes in 1973, and Malcolm Williamson soon after that the secret said aloud. All three worked for a British secret service, and nobody was allowed to know. It was told in public in December 1997. It shows how strong the question is: *once somebody asks whether a secret needs an earlier secret, the answer is not far.* The other five received the Turing Award for it, three of them in 2002 and two in 2015.

Both locks still stand, with longer numbers. But a large quantum computer would open both, and so since 2024 there are standards for new ones. One of the new signatures is an old acquaintance. It rests on nothing but one-way functions, and it descends from the table with two secrets for each bit that Lamport had suggested. The table itself has become smaller: in its place stand chains like the one of Problem 7, each for several bits at once, and a tree that holds many of them together. In 1976 it was the emergency exit of the paper.

After 1960 the n² of the school fell again and again: Toom in 1963, Schönhage and Strassen with the Fourier transform in 1971, Harvey and van der Hoeven with n log n in 2019. Is that the end? The first paragraph of the paper of 1962 says: "So far no non-trivial bounds from below exist." For multiplication this is still true today. *Nobody knows whether everybody still multiplies in too complicated a way.*

## What to take from this lab

- **"It has always been so" is an observation and not a proof.** Both the courier and the n² had held for thousands of years.
- **Put a number into every formula.** With the number 9 you found a slip in the central formula of a famous paper, and with one division a lost zero in another.
- **Look at the special cases that the authors give.** s = 1 and s = m were enough to turn a 3 back into an s.
- **A hard function does not help if few things can go in.** Count the inputs as well.
- **Ask who chooses.** A thief who is given a message is weaker than a cheat who may prepare two of them.
- **Read a sentence with "chance" together with its "if".** "Passes, if composite" is not "composite, if it has passed".
- **Test a rule on the worst thing that it lets through.** The key with e = 1,335 obeys all rules and does nothing.
- **A weakness has a second face.** Signatures that multiply made the forgery, and also the secret ballot.
- **Do not choose between two methods. Look for the place where one hands over to the other.**
- **Say what is proved, what is assumed, and whom one trusts.** Then one knows where to look when something breaks.

## Read the original

Diffie and Hellman: read sections I, III and IV. They hardly need any mathematics, and few papers begin with so much courage. Read section V with Problem 9 beside you. In section VI take the definitions of P and NP slowly, and stop at the knapsack. The last paragraph of the paper is about amateurs, and it is meant for you.

Rivest, Shamir and Adleman: read everything. It is one of the best written papers of its field, and there is nothing in it that you cannot follow now. Work through section VIII with a calculator, all ten blocks. The table is in section IX, and the best sentence is in section XI: "The reader is urged to find a way to 'break' the system."

Karatsuba and Ofman: two pages in Russian. Even without the language you can find the formula, the three exponents that are wrong, and the 3 that should be an s. If you want the story in English, read sections 5 to 7 of Karatsuba's report of 1995. They are three pages long, and for once somebody tells how it really was.

## In code

Optional. Nothing later depends on it.

The program has two parts. The first closes the message from Julius Caesar with the public key, opens it, and then reads it a second time as the thief of Problem 14 does, without d. The second squares long numbers with the repaired formula of 1962 and counts the steps by the rules of Problem 22, for several places to stop.

```python
import random

N, E, D = 2773, 17, 157
CAESAR = "ITS ALL GREEK TO ME "
LETTERS = " ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def blocks(text):
    codes = [LETTERS.index(letter) for letter in text]
    return [100 * a + b for a, b in zip(codes[::2], codes[1::2])]


def words(numbers):
    return "".join(LETTERS[m // 100] + LETTERS[m % 100] for m in numbers)


def power(m, e, n):
    """The recipe of Section VII: square for each digit, times m for a 1."""
    c = 1
    for digit in bin(e)[2:]:
        c = c * c % n
        if digit == "1":
            c = c * m % n
    return c


def long_way_round(c):
    """Lock again and again until c comes back. Uses the public key only."""
    m, steps = c, 0
    while power(m, E, N) != c:
        m, steps = power(m, E, N), steps + 1
    return m, steps


def square(x, n, stop):
    """x * x for a number with n binary digits, and the steps it takes."""
    if n <= stop:
        return x * x, 8 * n * n if n > 1 else 1
    h = n // 2
    front, back = x >> h, x & (1 << h) - 1
    half, last = divmod(front + back, 2)
    a, steps_a = square(front, h, stop)
    b, steps_b = square(back, h, stop)
    c, steps_c = square(half, h, stop)
    whole = 4 * c + 4 * half * last + last       # (front + back) squared
    result = (whole << h) + (a << 2 * h) - (a << h) + b - (b << h)
    return result, steps_a + steps_b + steps_c + 70 * n


if __name__ == "__main__":
    sent = [power(m, E, N) for m in blocks(CAESAR)]
    print("sent:  ", " ".join(f"{c:04d}" for c in sent))
    print("owner: ", words(power(c, D, N) for c in sent).rstrip())
    found = [long_way_round(c) for c in sent]
    print("thief: ", words(m for m, steps in found).rstrip())
    print("steps: ", " ".join(str(steps) for m, steps in found))
    print()
    print("digits     school    stop 64    stop 32    stop 16     stop 1")
    random.seed(1962)
    for n in (64, 256, 1024, 2048):
        x = random.getrandbits(n)
        row = [square(x, n, stop) for stop in (n, 64, 32, 16, 1)]
        assert all(result == x * x for result, steps in row)
        print(f"{n:6d}", "".join(f"{steps:11,d}" for result, steps in row))
```

It prints:

```text
sent:   0948 2342 1084 1444 2663 2390 0778 0774 0219 1655
owner:  ITS ALL GREEK TO ME
thief:  ITS ALL GREEK TO ME
steps:  43 43 43 43 43 43 43 43 43 43

digits     school    stop 64    stop 32    stop 16     stop 1
    64      32,768     32,768     29,056     29,632     93,829
   256     524,288    339,712    306,304    311,488    889,261
  1024   8,388,608  3,236,608  2,935,936  2,982,592  8,182,549
  2048  33,554,432  9,853,184  8,951,168  9,091,136 24,691,007
```

The thief needs 43 steps for each block, with 7 multiplications in each, so about 300. The owner needs 13, for one power with d = 157. That is more work, but it is work for one evening, and no secret was needed for it. In the second table look along the last line. Whether one stops at 32 or at 16 digits hardly matters. But who goes down to single digits pays almost three times as much, and that is the part of the work in which the trick only gets in the way.

**Your turn.** For the dial of 2,773 there are 1,232 exponents e that the paper allows, if one leaves out the advice about $$\log_2 n$$. How many messages does each of them leave unchanged? Count how often nine, and how often more. Is e = 1,335 the only one that changes nothing?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
from collections import Counter
from math import gcd

print()
phi = 46 * 58
unchanged = {}
for e in range(1, phi):
    if gcd(e, phi) == 1:
        unchanged[e] = sum(pow(m, e, N) == m for m in range(N))
for number, times in sorted(Counter(unchanged.values()).items()):
    print(f"{number:5d} messages unchanged: {times:5d} exponents")
print("nothing changed by e =", [e for e in unchanged if unchanged[e] == N])
```

It prints, below the lines from above:

```text
    9 messages unchanged:  1134 exponents
  141 messages unchanged:    54 exponents
  177 messages unchanged:    42 exponents
 2773 messages unchanged:     2 exponents
nothing changed by e = [1, 1335]
```

Nine for 1,134 of them, 141 for 54 and 177 for 42. And two leave everything as it is: 1,335, and e = 1, which nobody would take.

Why just these numbers? As in Problem 12 (b), M stays on the dial of 47 if it is at 0 or if $$M^{e-1}$$ is at 1. Since 46 = 2 · 23, that holds for 3 places, or for all 47 if 46 divides e − 1. On the dial of 59 it is 3 places or all 59. So the only possible numbers are 3 · 3 = 9, 47 · 3 = 141, 3 · 59 = 177 and 47 · 59 = 2,773.

And with primes of 300 digits? If p − 1 and q − 1 are each twice a prime number, as here, more than nine is as unlikely as guessing the key. If they have small divisors as well, a few more are quite usual. For example, if 3 divides p − 1, every second e leaves 7 places on the dial of p and not 3. But compared with n that is still nothing.

</details>
