---
title: "Exponentials and Logarithms"
description: "What happens when you multiply again and again, why the number e turns up everywhere, and how a logarithm turns multiplication into addition so that a computer can cope."
level: Beginner
time: 15 min
math: true
prereqs:
  - /ai/math/functions-and-notation/
next:
  - /ai/math/numpy/
  - /ai/math/probability/
  - /ai/math/derivatives/
---

## The problem

A language model reads a document of 1,000 words. For each word it had a guess, and suppose it gave every correct word a probability of 0.1. How likely did it think the whole document was?

Multiply: 0.1 × 0.1 × 0.1, a thousand times. Python's answer:

```text
product of 1000 probabilities: 0.0
```

Exactly zero. The true answer is a decimal point, 999 zeros and a 1, and the smallest number an ordinary computer float can hold has about 320 zeros. Every long document gets the same score: impossible.

Repeated multiplication is everywhere in this field. Signals are multiplied at every layer of a network, blame is multiplied on the way back, probabilities are multiplied along a sentence. And repeated multiplication does one of two things: it vanishes or it explodes. How do you work with numbers like that?

## Building the idea

### Step 1: Powers, and what the odd ones mean

$$2^3$$ is 2 × 2 × 2 = 8. The small number, the **exponent**, counts the 2s.

One rule generates everything else. $$2^3 \times 2^4$$ is three 2s followed by four 2s, which is seven: $$2^7$$. **Multiplying powers adds the exponents.**

$$a^m \times a^n = a^{m+n}$$

Now use the rule to find out what strange exponents must mean.

- $$2^0$$: multiplying by it must add 0 to the exponent, so it must change nothing. It is **1**.
- $$2^{-1}$$: it must cancel one factor of 2. It is **1/2**. A minus sign means "divide instead".
- $$2^{1/2}$$: two of them multiplied must give $$2^1$$. It is the number that times itself is 2, the **square root**, about 1.41.

### Step 2: Vanish or explode

Multiply by the same factor fifty times, as a fifty-layer network does:

```text
0.5 multiplied by itself 50 times: 8.88e-16
0.9 multiplied by itself 50 times: 0.00515
1.0 multiplied by itself 50 times: 1
1.1 multiplied by itself 50 times: 117
1.5 multiplied by itself 50 times: 6.38e+08
```

A factor of 0.9 sounds close to 1, and after fifty steps half a percent is left. A factor of 1.1 grows more than a hundredfold. Only exactly 1 stays put.

This is **exponential** growth or decay: each step multiplies by a fixed factor, where ordinary growth adds a fixed amount. Those five lines explain why recurrent networks forget ([Recurrent Networks](/ai/neural-networks/recurrent-networks/)), why starting weights must be scaled carefully ([Training in Practice](/ai/neural-networks/training-in-practice/)) and why deep networks need residual connections.

### Step 3: The number e

Any factor could be the base: 2, 10, 0.9. Machine learning nearly always uses one called **e**, about 2.718. It is not arbitrary.

Suppose something grows by 100% in a year. Pay the growth once, at the end, and 1 becomes 2. Pay 50% twice and the second payment grows the first: 1.5 × 1.5 = 2.25. Split it finer:

```text
100% growth split into         1 steps: 2.00000
100% growth split into         2 steps: 2.25000
100% growth split into        12 steps: 2.61304
100% growth split into       365 steps: 2.71457
100% growth split into 1,000,000 steps: 2.71828
```

It does not run away. It settles on e. So **e is what 1 becomes when it grows by 100% continuously**, with every bit of growth itself growing at once.

There is a more useful reason, which [Derivatives](/ai/math/derivatives/) will show: the curve $$e^x$$ is the one whose steepness at every point equals its height. That makes its slope free to compute, and training is all slopes.

### Step 4: Three facts about eˣ that softmax relies on

The function $$e^x$$ is also written `exp(x)`.

| x | −5 | −1 | 0 | 1 | 2 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| $$e^x$$ | 0.007 | 0.37 | 1 | 2.72 | 7.39 | 148 |

1. **It is always positive**, whatever goes in. A very negative input gives almost zero and never quite zero.
2. **It keeps the order.** A bigger x gives a bigger $$e^x$$.
3. **It turns differences into ratios.** Go up by 1, anywhere, and the output is multiplied by 2.718. From the rule in Step 1: $$e^{a} / e^{b} = e^{a-b}$$.

A model's raw scores can be any numbers, negative ones included, and it needs positive ones that keep the order. That is a job description for $$e^x$$, and [Softmax and Likelihood](/ai/math/softmax-and-likelihood/) hires it.

### Step 5: A logarithm asks "which power?"

$$2^3 = 8$$ answers "what is 2 to the 3?". Turn the question round: *2 to which power is 8?* The answer, 3, is the **logarithm** of 8 in base 2.

$$\log_2 8 = 3 \qquad \log_{10} 1000 = 3 \qquad \ln e^5 = 5$$

It undoes the exponential, as subtraction undoes addition. The one in base e is the **natural logarithm**, written `ln`. In papers and in code (`np.log`, `math.log`), a plain "log" means this one.

Some values worth knowing:

```text
ln(1) = 0, ln(0.5) = -0.693, ln(0.1) = -2.303, ln(0.001) = -6.908
```

The log of 1 is 0. Below 1, logs are negative. Each time you divide the number by ten, the log drops by the same 2.303. As the number approaches zero, the log heads for minus infinity, without ever arriving. There is no log of zero or of a negative number, because no power of e produces one.

Probabilities lie between 0 and 1, so **their logs are always zero or negative**. That is why losses carry a minus sign: $$-\ln p$$ is a positive number that grows as p shrinks.

### Step 6: Logs turn multiplication into addition

The exponent rule, read backwards. If multiplying powers adds exponents, and a log *is* an exponent, then:

$$\ln(a \times b) = \ln a + \ln b$$

Two more follow. Division becomes subtraction, $$\ln(a/b) = \ln a - \ln b$$. A power becomes a multiplication, $$\ln(a^k) = k \ln a$$, because a power is a repeated product.

Now go back to the document. Do not multiply a thousand probabilities. Add a thousand logs:

```text
sum of 1000 logs: -2302.6
```

An ordinary number, which can be compared with any other document's. Nothing was lost: a larger product always has a larger log. This one trick is why language models report a "log probability" for each word, and why you will meet that term again.

### Step 7: On a log scale, multiplying is a steady step

Mark a ruler so that each centimetre multiplies by ten: 1, 10, 100, 1,000. That is a **log scale**, and it does for pictures what Step 6 did for arithmetic. Growth by a constant factor becomes a straight line. Tiny and huge values fit on the same chart. Loss curves are usually drawn this way.

It also reveals **power laws**, of the form $$y = c\,x^k$$. Take logs of both sides and use the rules:

$$\ln y = \ln c + k \ln x$$

That is the equation of a straight line, with slope k. In 2020 researchers plotted language-model loss against model size with both axes logarithmic and got a straight line with slope −0.076 ([GPT-1, 2 and 3](/ai/llms/gpt-1-2-3/)). So each *doubling* of size multiplies the loss by $$2^{-0.076} = 0.95$$. The program checks it on a made-up curve with this slope, $$5 \times \text{size}^{-0.076}$$. Its losses are 1.233, 1.170 and 1.110, each 5% below the last. A straight line can be extended, and that line is why companies were willing to pay for a model a hundred times larger before knowing it would work.

## What people get wrong

- **"Exponential means very fast."** It means *by a constant factor*. 0.9 to the power n is exponential, and it shrinks. Growth of 0.1% per step is exponential too, and slow at first.
- **"0.9 is nearly 1, so it hardly matters."** Once, it hardly matters. Fifty times, 99.5% is gone.
- **"$$\log(a + b) = \log a + \log b$$."** No. Logs simplify *products*. There is no shortcut for the log of a sum.
- **"A negative log-probability means something went wrong."** Every probability below 1 has a negative log. −0.1 is a confident prediction and −7 is a poor one.
- **"log, ln and log2 are different ideas."** The same idea in different units. $$\log_2 x = \ln x / 0.693$$, always.
- **"e is mysterious."** It is the growth factor you get when growth is continuous. It is chosen because its slope is easy.

## Try it yourself

{% include viz.html type="growth-and-logs" %}

**Repeated multiplication** draws a factor multiplied by itself up to 50 times. **The log ruler** multiplies two numbers by laying their logs end to end.

1. Set the factor to 0.9 and then 1.1. Predict where each lands after 50 steps before you look.
2. Set it to 1.5 and look at the first 30 steps. They seem flat. Now switch the vertical axis to **Logarithmic**.
3. On the log axis, sweep the factor through 1.0. What does the line do?
4. On the ruler, multiply 2 by 5, then 4 by 10. Why does the second bar have the same length wherever it is placed?

## Build it by hand

**What you will have at the end.** Seven short experiments using only `math`: a product that vanishes, e emerging from compound growth, the log rules checked, and a power law measured.

**Before you start.** [Functions and Notation](/ai/math/functions-and-notation/).

### Build 1: Watch a product vanish

```python
p = 0.1
product = 1.0
for _ in range(1000):                 # 1,000 words, each with probability 0.1
    product *= p
print("product of 1000 probabilities:", product)
```

The loop is right and the answer is wrong. When a result is too small for the computer to store it becomes 0, which is called **underflow**. The opposite, a number too large to store, is **overflow**.

### Build 2: Fifty layers

```python
for factor in (0.5, 0.9, 1.0, 1.1, 1.5):
    print(f"{factor} multiplied by itself 50 times: {factor ** 50:.3g}")
```

`**` is Python's power operator. `:.3g` prints three significant digits, switching to scientific notation when needed: `8.88e-16` means 8.88 divided by 10 sixteen times.

### Build 3: Find e

```python
for n in (1, 2, 12, 365, 1_000_000):
    print(f"100% growth split into {n:>9,} steps: {(1 + 1 / n) ** n:.5f}")
print("e =", round(math.e, 5), "| e^2 / e^1 =", round(math.exp(2) / math.exp(1), 5))
```

Each step grows by 1/n, and there are n of them. The last line checks fact 3 from Step 4: dividing $$e^2$$ by $$e^1$$ leaves e.

### Build 4: Ask which power

```python
print("log2(8) =", math.log2(8), "| log10(1000) =", round(math.log10(1000), 6), "| ln(e^5) =", math.log(math.exp(5)))
print(f"ln(1) = {math.log(1):.0f}, ln(0.5) = {math.log(0.5):.3f}, ln(0.1) = {math.log(0.1):.3f}, ln(0.001) = {math.log(0.001):.3f}")
```

`math.log` with one argument is the natural log. The second line prints the values from Step 5.

### Build 5: Check the three rules

```python
a, b = 0.2, 0.05
print(f"ln(a*b) = {math.log(a * b):.4f}, ln a + ln b = {math.log(a) + math.log(b):.4f}")
print(f"ln(a/b) = {math.log(a / b):.4f}, ln a - ln b = {math.log(a) - math.log(b):.4f}")
print(f"ln(a^3) = {math.log(a ** 3):.4f}, 3 ln a = {3 * math.log(a):.4f}")
```

Never take a rule on trust when three lines can test it. Each pair must match.

### Build 6: Repair the document

```python
log_product = sum(math.log(p) for _ in range(1000))
print(f"sum of 1000 logs: {log_product:.1f}")
```

The same thousand probabilities as Build 1. Added as logs, they give −2,302.6, which is 1,000 × ln 0.1.

### Build 7: Measure a power law

```python
def scaling(params: float) -> float:
    return 5.0 * params ** -0.076     # a power law: loss against model size

print(f"loss at 1e8, 2e8, 4e8 parameters: {scaling(1e8):.3f}, {scaling(2e8):.3f}, {scaling(4e8):.3f}")
rise = math.log(scaling(1e11)) - math.log(scaling(1e8))
run = math.log(1e11) - math.log(1e8)
print(f"slope of the line on log-log axes: {rise / run:.3f}")
```

The first print shows equal doublings giving equal *ratios*. Then the slope is measured the usual way, change in output over change in input, with logs of both. It comes out as the exponent. This is how a scaling law is read off a chart.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
product of 1000 probabilities: 0.0
0.5 multiplied by itself 50 times: 8.88e-16
0.9 multiplied by itself 50 times: 0.00515
1.0 multiplied by itself 50 times: 1
1.1 multiplied by itself 50 times: 117
1.5 multiplied by itself 50 times: 6.38e+08
100% growth split into         1 steps: 2.00000
100% growth split into         2 steps: 2.25000
100% growth split into        12 steps: 2.61304
100% growth split into       365 steps: 2.71457
100% growth split into 1,000,000 steps: 2.71828
e = 2.71828 | e^2 / e^1 = 2.71828
log2(8) = 3.0 | log10(1000) = 3.0 | ln(e^5) = 5.0
ln(1) = 0, ln(0.5) = -0.693, ln(0.1) = -2.303, ln(0.001) = -6.908
ln(a*b) = -4.6052, ln a + ln b = -4.6052
ln(a/b) = 1.3863, ln a - ln b = 1.3863
ln(a^3) = -4.8283, 3 ln a = -4.8283
sum of 1000 logs: -2302.6
loss at 1e8, 2e8, 4e8 parameters: 1.233, 1.170, 1.110
slope of the line on log-log axes: -0.076
```

The pairs in the three rule lines must agree, and the last line must give back the −0.076 you put in.

**Break it on purpose.** Change `p = 0.1` to `p = 0.0` and run it again. It prints most of its output and then stops:

```text
ValueError: math domain error
```

(From Python 3.14 on, the message is `expected a positive input, got 0.0`.)

There is no log of zero. A model that gives probability 0 to something that then happens has an infinite loss. Real code avoids it by making sure probabilities never reach 0.

### Take it further

- What factor per layer leaves half the signal after 50 layers? Solve $$f^{50} = 0.5$$ by taking logs of both sides, and check your answer.
- Compute $$\log_2$$ of 50,000. It is the number of yes-or-no questions needed to pick one word from a 50,000-word vocabulary, and [Entropy](/ai/math/entropy-and-cross-entropy/) starts there.
- Try `math.exp(710)`. Overflow is a real bug in naive softmax code. [Softmax and Likelihood](/ai/math/softmax-and-likelihood/) shows the standard repair.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
probability of a long document, the wrong way:
    product = 1
    for each word: product = product * p(word)      # becomes 0

the right way:
    total = 0
    for each word: total = total + log(p(word))     # an ordinary number

exponent of a power law, from two points:
    k = (log y2 - log y1) / (log x2 - log x1)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Exponentials and logarithms: growth, shrinkage, and turning products into sums."""
import math

def main() -> None:
    p = 0.1
    product = 1.0
    for _ in range(1000):                 # 1,000 words, each with probability 0.1
        product *= p
    print("product of 1000 probabilities:", product)

    for factor in (0.5, 0.9, 1.0, 1.1, 1.5):
        print(f"{factor} multiplied by itself 50 times: {factor ** 50:.3g}")

    for n in (1, 2, 12, 365, 1_000_000):
        print(f"100% growth split into {n:>9,} steps: {(1 + 1 / n) ** n:.5f}")
    print("e =", round(math.e, 5), "| e^2 / e^1 =", round(math.exp(2) / math.exp(1), 5))

    print("log2(8) =", math.log2(8), "| log10(1000) =", round(math.log10(1000), 6), "| ln(e^5) =", math.log(math.exp(5)))
    print(f"ln(1) = {math.log(1):.0f}, ln(0.5) = {math.log(0.5):.3f}, ln(0.1) = {math.log(0.1):.3f}, ln(0.001) = {math.log(0.001):.3f}")

    a, b = 0.2, 0.05
    print(f"ln(a*b) = {math.log(a * b):.4f}, ln a + ln b = {math.log(a) + math.log(b):.4f}")
    print(f"ln(a/b) = {math.log(a / b):.4f}, ln a - ln b = {math.log(a) - math.log(b):.4f}")
    print(f"ln(a^3) = {math.log(a ** 3):.4f}, 3 ln a = {3 * math.log(a):.4f}")

    log_product = sum(math.log(p) for _ in range(1000))
    print(f"sum of 1000 logs: {log_product:.1f}")

    def scaling(params: float) -> float:
        return 5.0 * params ** -0.076     # a power law: loss against model size

    print(f"loss at 1e8, 2e8, 4e8 parameters: {scaling(1e8):.3f}, {scaling(2e8):.3f}, {scaling(4e8):.3f}")
    rise = math.log(scaling(1e11)) - math.log(scaling(1e8))
    run = math.log(1e11) - math.log(1e8)
    print(f"slope of the line on log-log axes: {rise / run:.3f}")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
product of 1000 probabilities: 0.0
0.5 multiplied by itself 50 times: 8.88e-16
0.9 multiplied by itself 50 times: 0.00515
1.0 multiplied by itself 50 times: 1
1.1 multiplied by itself 50 times: 117
1.5 multiplied by itself 50 times: 6.38e+08
100% growth split into         1 steps: 2.00000
100% growth split into         2 steps: 2.25000
100% growth split into        12 steps: 2.61304
100% growth split into       365 steps: 2.71457
100% growth split into 1,000,000 steps: 2.71828
e = 2.71828 | e^2 / e^1 = 2.71828
log2(8) = 3.0 | log10(1000) = 3.0 | ln(e^5) = 5.0
ln(1) = 0, ln(0.5) = -0.693, ln(0.1) = -2.303, ln(0.001) = -6.908
ln(a*b) = -4.6052, ln a + ln b = -4.6052
ln(a/b) = 1.3863, ln a - ln b = 1.3863
ln(a^3) = -4.8283, 3 ln a = -4.8283
sum of 1000 logs: -2302.6
loss at 1e8, 2e8, 4e8 parameters: 1.233, 1.170, 1.110
slope of the line on log-log axes: -0.076
```

The first line is the failure and the sum of logs is the repair. In between, five factors show how unforgiving repeated multiplication is, and compound growth settles on e. The last line recovers the scaling exponent from two points on the curve.

## Where it shows up

- **The usual classification loss** is an average of $$-\ln p$$ ([Entropy and Cross-Entropy](/ai/math/entropy-and-cross-entropy/)).
- **Softmax**, the last step of every language model, is $$e^x$$ and a division ([Softmax and Likelihood](/ai/math/softmax-and-likelihood/)).
- **Vanishing gradients** are Step 2 run backwards through a network ([Recurrent Networks](/ai/neural-networks/recurrent-networks/)).
- **Scaling laws** are straight lines on log-log axes ([GPT-1, 2 and 3](/ai/llms/gpt-1-2-3/)).
- **Quantisation**: each bit you add doubles the number of levels, so b bits give $$2^b$$ ([Efficient Inference](/ai/frontier/efficient-inference/)).

## Limits

- Logs only accept positive numbers. Zeros have to be handled before you take a log, not after.
- Almost anything looks like a straight line on log-log axes over a short range. A power law measured across a factor of ten in size is a guess; the famous ones cover a factor of thousands.
- No real quantity grows exponentially for ever. The formula does not say when it stops.

## Check yourself

<details class="check">
<summary>Without a calculator: what are 10 to the power 0, 10 to the power −2, and log base 10 of 100,000?</summary>
<p>1, 0.01, and 5.</p>
</details>

<details class="check">
<summary>Two words have log-probabilities −1 and −3. What is the log-probability of both, and which word did the model find more likely?</summary>
<p>−4, because multiplying probabilities adds logs. The first was more likely: −1 is the larger number.</p>
</details>

<details class="check">
<summary>One score is 3 higher than another. After applying e^x to both, how do they compare?</summary>
<p>The first is e³, about 20 times as large, whatever the two scores were. Only the difference matters.</p>
</details>

<details class="check">
<summary>A network has 100 layers and each keeps 99% of the signal. Roughly how much arrives?</summary>
<p>0.99 to the power 100 is about 0.37, so just over a third. Vanishing needs a factor further from 1 or many more layers.</p>
</details>

<details class="check">
<summary>A chart with a logarithmic vertical axis shows a loss falling in a straight line. What is happening to the loss?</summary>
<p>It is being multiplied by the same factor at every step, for example falling by 5% each time. On an ordinary axis it would drop steeply and then flatten.</p>
</details>
