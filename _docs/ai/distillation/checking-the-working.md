---
title: "Workshop: Can You Trust the Teacher’s Working?"
description: "Build a verifier for generated worked examples. Train a student from the accepted steps and catch a filter that gives perfect labels while deleting an entire skill."
kind: list
level: Advanced
time: 40 min
prereqs:
  - /ai/distillation/learning-from-mistakes/
  - /ai/ml/evaluating-models/
next:
  - /ai/distillation/different-feedback/
  - /ai/distillation/auditing-a-corpus/
  - /ai/distillation/handwritten-digits/
  - /ai/capstone/thinking/
papers:
  - guo-2025
---

You pay for 100 worked answers. Every final answer passes an independent check. A small model learns from the intermediate steps and fails 45 out of 100 new problems. The team wants to buy another thousand samples from the same source. Decide whether to pay.

Until now you have seen the teacher's scores or hidden states. Here the only thing you can save is a completed answer, including a short, explicit calculation. This is one form of **reasoning distillation**. The calculation is a supervised example. Its presence does not prove that it describes how the teacher reached the answer.

## Read one example before writing the filter

For 17 + 18, a teacher returns three fields. The first is the carry out of the units column, the second is the units digit, and the last is the result. Which of these would you keep?

| Candidate | Carry | Units | Result |
| --- | --- | --- | --- |
| A | 0 | 5 | 35 |
| B | 1 | 5 | 36 |
| C | 1 | 5 | 35 |

<details class="check" markdown="1">
<summary>Check each transition</summary>

Seven plus eight makes 15. One ten goes into the next column and five units remain. A has the right answer and an impossible step. B gets the first part right and the final sum wrong. C satisfies both equations. If we wanted only answers, A could supply 35. For teaching the carry, the very same example gives a wrong label.

</details>

The point of using addition is that you can check every transition with a second program. No human has to decide whether a paragraph of prose sounds plausible. We will deliberately give the student a small job, learning **when to carry**. All the other arithmetic is supplied. This isolates the effect of the teacher's examples.

## Write a judge that can disagree

Start `working.py` using Python 3.10 or newer. It needs only the standard library. The first function supplies a reference answer for making fixtures. Write a separate `judge` from two equalities. Do not just call `solve` again. A shared bug could then pass both sides.

```python
from collections import Counter
from itertools import product


def solve(a: int, b: int) -> tuple[int, int, int]:
    carry, ones = divmod(a % 10 + b % 10, 10)
    return carry, ones, a + b
```

For a and b, the two units digits must add up to ten times the carry plus the reported units. The result must equal `10 * (a // 10 + b // 10 + carry) + ones`. Here `// 10` keeps the whole tens. Are those equations sufficient?

<details class="check" markdown="1">
<summary>Find a counterexample before you open the code below</summary>

Try (0, 15, 35) on 17 + 18. Both sums work but 15 cannot go in a single digit. Check ranges as well as equations. Our generator already supplies tuples of three integers. A service receiving text must first check the schema, field count and types.

</details>

<details class="check" markdown="1">
<summary>Compare your judge</summary>

```python
def judge(a: int, b: int, trace: tuple[int, int, int]) -> bool:
    carry, ones, result = trace
    return (carry in (0, 1) and 0 <= ones < 10
            and 10 * carry + ones == a % 10 + b % 10
            and result == 10 * (a // 10 + b // 10 + carry) + ones)
```

The second equality checks the entire result using the proposed carry. Test it by changing one field at a time. The original, untouched operands are the judge's input. Never let a generated example quietly change the question.

</details>

## Give the generator a repeatable fault

Append this fixture generator. The same three patterns appear in the same order for every problem. When a carry is unnecessary the first candidate is already correct. When it is necessary only the third passes.

```python
def candidates(a: int, b: int) -> list[tuple[int, int, int]]:
    carry, ones, answer = solve(a, b)
    return [(0, ones, answer), (carry, ones, answer + 1),
            (carry, ones, answer)]
```

We will try one candidate, then allow a second, then a third. Stop at the first valid working for each question. This is **rejection sampling** in the sense used for generating training data, keeping proposals that pass a test. These deterministic fixtures make no claim to be independent random samples.

Predict which kinds of questions disappear on a tight budget. With ten possible last digits for each operand, how many sums are less than ten?

<details class="check" markdown="1">
<summary>Count the missing examples</summary>

If the first digit is 0 there are ten possible partners. If it is 1 there are nine. Continue down to one partner for 9. That gives 10 + 9 + … + 1 = 55 without a carry. All other 45 need one. With one or two attempts, every accepted step is correct and none demonstrates a carry.

</details>

## Train the smallest student that can expose the fault

Start a blank function. It receives rows (a, b, accepted carry). Try all thresholds from 0 through 19. Predict a carry when the sum of the units reaches the threshold. Choose the threshold making the fewest mistakes. To make ties visible, prefer the largest threshold.

Why include 19? The biggest possible sum is 18. A threshold of 19 means “never carry”. That model agrees with every example in our first accepted dataset.

<details class="check" markdown="1">
<summary>Fit the threshold and reconstruct a whole answer</summary>

```python
def units(a: int, b: int) -> int:
    return a % 10 + b % 10


def learn(rows: list[tuple[int, int, int]]) -> int:
    def cost(cut: int) -> tuple[int, int]:
        errors = sum((units(a, b) >= cut) != carry for a, b, carry in rows)
        return errors, -cut
    return min(range(20), key=cost)


def predict(a: int, b: int, cut: int) -> int:
    carry = int(units(a, b) >= cut)
    return 10 * (a // 10 + b // 10 + carry) + units(a, b) % 10
```

Python minimises the first element of a tuple, then the second. Minimising negative threshold breaks ties in favour of a larger one. The predictor uses only the fitted cut and the operands. It does not see the teacher's result.

</details>

## Judge the student on the questions the filter threw away

Both training operands are in the teens. In the evaluation set the first operand is in the thirties and the second in the forties. All 100 combinations of units still occur. We test transfer to different tens, without claiming transfer to subtraction or to more columns.

```python
pairs = list(product(range(10, 20), repeat=2))
test = list(product(range(30, 40), range(40, 50)))
for attempts in [1, 2, 3]:
    selected = []
    for a, b in pairs:
        for row in candidates(a, b)[:attempts]:
            if judge(a, b, row):
                selected.append((a, b, row[0]))
                break
    cut = learn(selected)
    mistakes = sum(predict(a, b, cut) != a + b for a, b in test)
    print(attempts, len(selected), sum(t[2] for t in selected), cut, mistakes)
frequencies = Counter(t[2] for t in selected)
assert frequencies == {0: 55, 1: 45}
bad = candidates(17, 18)[0]
print(bad, bad[-1] == 35, judge(17, 18, bad))
```

Run `python working.py`. The columns are allowed attempts, accepted rows, accepted carries, learned threshold and student errors.

```text
1 55 0 19 45
2 55 0 19 45
3 100 45 10 0
(0, 5, 35) True False
```

The second try bought no new skill. With three tries the judge checks 55 × 1 + 45 × 3 = 190 proposals. Our fixture builds all 300 up front. A service that requests one proposal at a time can stop when the judge accepts one, paying for only 190 here. Compare strategies on accepted *coverage* per unit of generation cost. For language models count generated tokens too, since difficult cases can have longer answers.

## Three repairs to defend

1. **The cheap checker.** Replace `if judge(a, b, row):` with `if row[-1] == a + b:`. Predict the accepted count and learned threshold. Which test catches the fault?
2. **The lucky tie.** Restore the judge. Change `return errors, -cut` to `return errors, cut`. What can a perfect test score hide?
3. **The rare example.** You can get one checked carry case from a human. Which single example forces the correct boundary when combined with all 55 easy rows?

**Hint.** For the first edit trace the first proposal on 17 + 18. For the second, list all thresholds that make zero mistakes on the 55 easy rows. For the third, find the smallest units sum absent from those rows.

<details class="check" markdown="1">
<summary>Solutions and an independent check</summary>

The cheap checker keeps the first proposal for all 100 questions. It accepts zero carries. All three rows end in 19 and 45, then the coverage assertion fails. This is the offer from the start of the page. Another thousand samples with the same fault would leave the threshold at 19, so do not pay for them. Pay for further attempts on the 45 questions that `judge` rejects. With the smaller threshold winning ties, the easy examples alone select 10 by luck. Several rules remain equally consistent with the data.

Choose a case on the boundary such as 11 + 19. A positive at 10 rules out every threshold above 10. A negative at 9 already rules out thresholds below 10. A positive at 15 would leave five wrong choices alive.

Replace the main block with this test.

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    easy = [(a, b, 0) for a, b in product(range(10, 20), repeat=2)
            if units(a, b) < 10]
    assert learn(easy + [(11, 19, 1)]) == 10
    for a, b in product(range(10, 100), repeat=2):
        c, u, result = solve(a, b)
        assert judge(a, b, (c, u, result))
        assert not judge(a, b, (1 - c, u, result))
        assert predict(a, b, 10) == result
    print("8100 pairs checked")
```

</details>

## Move from arithmetic to generated training data

A support team wants generated examples explaining invoice totals. In a fresh notebook, specify the fields of a proposed solution, the facts the judge must obtain from the original invoice and one impossible intermediate value that can still lead to the right total. Then design the comparison before generating any data.

<details class="check" markdown="1">
<summary>One design to compare with yours</summary>

Use integer cents and a versioned tax and rounding rule. Require line IDs, quantities, unit prices, discounts, tax and final sum. Recompute each subtotal from the trusted invoice. Check for missing and duplicated IDs. Two wrong discounts can cancel in the total.

For example, take two lines costing 500 and 300 cents with authorised discounts of 50 and 20 cents and no tax. Their correct subtotals are 450 and 280. A proposed pair of discounts of 70 and 0 gives 430 and 300. The total is still 730. A test should pass the total-only check and fail both line checks against the original invoice. Reject the proposed steps even though the arithmetic within the proposal is consistent.

Separate merchants and invoice templates before generating variants. For each group record attempted, accepted and corrected counts. Compare a student trained on final amounts alone with one trained on verified steps. Give both the same underlying questions and report both the generation cost and the training token count. At evaluation withhold the teacher's working. Score the independent final result and, where required, each line. Keep a calculator as a baseline.

If you cannot check a step, label it unverified. A fluent explanation alone is weak supervision. If the rule is known exactly, let the calculator own the calculation and test the model on extracting the right fields.

</details>

## The research connection

The R1 paper describes generating and selecting examples for training smaller models. In the linked revision, find the reasons for discarding answers in Appendix B.3.3. Pick one filter and describe a correct answer it might reject. Then check Appendix F. Which part of the teacher’s training did the smaller students skip? Our small experiment isolates one dataset failure. The [capstone on written working](/ai/capstone/thinking/) takes you back to neural sequence training.

<details class="check" markdown="1">
<summary>Audit two different decisions in the paper</summary>

**Hint.** In the paragraph headed “Reasoning Data”, underline the rules about readability separately from the check for correctness. In Appendix F find the sentence describing the smaller models' own training.

The authors kept correct responses and also filtered working containing mixed languages, long paragraphs or code blocks. Imagine a correct explanation of an invoice parser with a short executable example in a code block. A filter could reject that useful example. This example illustrates a possible coverage gap. The paper does not measure this specific failure. To test it, count correct parser examples before and after filtering and evaluate students on new parsers.

The distilled models used supervised fine-tuning (SFT) and skipped the reinforcement learning stage. Training a generator using rewards and then fitting a different model to its selected demonstrations are two separate training runs. Our threshold student sees only accepted labels.

</details>

{% include paper.html id="guo-2025" %}

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
generate attempts in order and keep the first that passes both checks
count which skills are still represented
fit the carry threshold on accepted steps
score entire sums on different operands
check that the final training set covers both cases
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import Counter
from itertools import product


def solve(a: int, b: int) -> tuple[int, int, int]:
    carry, ones = divmod(a % 10 + b % 10, 10)
    return carry, ones, a + b


def judge(a: int, b: int, trace: tuple[int, int, int]) -> bool:
    carry, ones, result = trace
    return (carry in (0, 1) and 0 <= ones < 10
            and 10 * carry + ones == a % 10 + b % 10
            and result == 10 * (a // 10 + b // 10 + carry) + ones)


def candidates(a: int, b: int) -> list[tuple[int, int, int]]:
    carry, ones, answer = solve(a, b)
    return [(0, ones, answer), (carry, ones, answer + 1),
            (carry, ones, answer)]


def units(a: int, b: int) -> int:
    return a % 10 + b % 10


def learn(rows: list[tuple[int, int, int]]) -> int:
    def cost(cut: int) -> tuple[int, int]:
        errors = sum((units(a, b) >= cut) != carry for a, b, carry in rows)
        return errors, -cut
    return min(range(20), key=cost)


def predict(a: int, b: int, cut: int) -> int:
    carry = int(units(a, b) >= cut)
    return 10 * (a // 10 + b // 10 + carry) + units(a, b) % 10


if __name__ == "__main__":
    pairs = list(product(range(10, 20), repeat=2))
    test = list(product(range(30, 40), range(40, 50)))
    for attempts in [1, 2, 3]:
        selected = []
        for a, b in pairs:
            for row in candidates(a, b)[:attempts]:
                if judge(a, b, row):
                    selected.append((a, b, row[0]))
                    break
        cut = learn(selected)
        mistakes = sum(predict(a, b, cut) != a + b for a, b in test)
        print(attempts, len(selected), sum(t[2] for t in selected), cut, mistakes)
    frequencies = Counter(t[2] for t in selected)
    assert frequencies == {0: 55, 1: 45}
    bad = candidates(17, 18)[0]
    print(bad, bad[-1] == 35, judge(17, 18, bad))
```

</div>
</div>
