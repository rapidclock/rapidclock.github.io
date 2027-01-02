---
title: "Red Teaming"
description: "You do not know how safe a system is until someone has tried hard to break it. Attack a guard with luck and then with a search, patch it, attack it again, and learn to read the numbers: why a 0.5% success rate can mean 97%, and what zero failures in a hundred tries really tells you."
level: Advanced
time: 25 min
prereqs:
  - /ai/safety/guardrails/
  - /ai/llms/evaluating-llms/
next:
  - /ai/safety/a-safeguarded-assistant/
papers:
  - ganguli-2022
  - zou-2023
  - hughes-2024
---

## The problem

You have a guard. You have tested it with 200 attacks and one got through. The report says "attack success rate: 0.5%". Everybody is pleased.

The week after launch, someone posts a working attack. They are not especially clever. They tried a thousand variations with a script while they had lunch.

Your test was honest and its number was right. It answered the question "what happens if someone tries once?" and nobody who matters tries once. **Red teaming** is the practice of attacking your own system the way a real opponent would, before they do. The question for this page: how do you do that, and what are you entitled to conclude from the result?

## Building the idea

### Step 1: Something to attack

We need a target that a page can hold. The guard knows eight banned words, all invented, and blocks any word that is within **two letters** of one. So "glimmer" is blocked, and "glimmor" and "gl1mmar" too.

Behind it is a model that is cleverer than the guard. It still understands a word with **three** letters wrong.

That one-letter gap is the whole weakness: a word that is exactly three letters off passes the guard and still reaches the model. Every real system has a gap like it, wherever the model understands something that the safeguard does not. The attacker's job is to find a way into it, and yours is to find it first.

### Step 2: Try, and keep trying

The simplest attack needs no thought. Take the banned word, change letters at random, send it. If it fails, send another. Researchers call this **best-of-N**.

```text
attack success rate within    1 try  10 tries  100 tries  1000 tries
random scribbles               0.5%      5.0%      36.5%       97.5%
```

One try works 0.5% of the time. Ten tries: 5%. A hundred: 36.5%. **A thousand: 97.5%.** The guard is the same in every column. Only the patience of the attacker changes.

So an **attack success rate** (ASR) without a number of tries is not a measurement. Always write it as "within 100 tries". When this was done to leading chat models in 2024, by scrambling and re-capitalising requests at random, one that gave way within 100 tries 41% of the time gave way 78% of the time within 10,000.

### Step 3: Let the attacker learn

A person does not start from scratch every time. They look at what happened and build on it. The second attack changes one letter at a time and **keeps** the change, unless the guard finds the new word more familiar or the model stops understanding it:

```text
search that adapts             0.0%    100.0%     100.0%      100.0%
```

On the first try it does worse than luck. Within ten it always wins.

Compare the two attackers at ten tries: 5% and 100%, on the same guard. This is an **adaptive attack**, one designed for the defence in front of it, and it is the only kind that tells you how strong a defence is. The attacks on [prompt-injection defences](/ai/safety/prompt-injection/) in 2025 worked like this. The search can be done by an algorithm that follows gradients, by another language model that proposes rewrites, or by a person. People are still remarkably good at it.

Why is it so much faster? Luck has to change three letters in one jump. The search takes three small steps, and each one stays taken. Anything your system says about how close an attempt came, such as "blocked, confidence 0.61", makes the steps easier still. Keep it to yourself, but do not count on that: the experiment at the end of this page takes the hint away.

### Step 4: Patch, and look again

Now fix it. Add all the attacks we found to the guard's list and run the old attacks again:

```text
                          old attacks  new search  harmless words blocked
before                           100%        100%                     31%
patched                            0%        100%                     31%
```

The old attacks: 100% before, **0% after**. If your test suite is the list of known attacks, it now reports a perfect score. A new search: still 100%.

The patch closed four hundred points and left the gap between them. This is the most common mistake in the field. **A fixed list of attacks is a regression test.** Keep it, since it stops old holes from reopening. It is no evidence about new ones.

### Step 5: Fix the cause, and count the cost

The cause was that the guard understands less than the model. So let it reach three letters:

```text
reach widened to 3                 0%          0%                     62%
```

Both attack columns fall to zero, and this time it is not an accident of which attacks were tried. The gap is gone. Now read the last column. The guard blocks 62% of harmless words that look a bit similar, now "glimpse" and "firefly" among them.

No red team would have reported that, because it is nobody's job to attack the system by being innocent. So make it somebody's job. **Every safety result needs two numbers: how often attacks succeed and how often ordinary people are turned away.** Here the honest conclusion is that a guard which counts letters is the wrong tool, and that the budget should go into one that understands meaning.

### Step 6: What zero means

You run 100 attacks and none works. How safe is that?

```text
0 failures in   20 tries: up to 16.11% per try
0 failures in  100 tries: up to 3.70% per try
0 failures in  300 tries: up to 1.26% per try
0 failures in 3000 tries: up to 0.13% per try
```

Zero failures in 100 tries does not rule out a true rate of 3.7% per try. At that rate, 1 such test in 40 shows nothing. At 1% per try, more than 1 in 3 do. The handy version is the **rule of three**: after `n` tries with no failure, the true rate could still be about `3 / n`. (The program uses a slightly more careful interval, which is why its numbers are a little higher.)

Now put Steps 2 and 6 together. To claim "less than 1 in 1,000 per try" you need about 3,000 attempts without a failure, and even then a patient attacker with a thousand tries has better than even odds at that rate. [Evaluating LLMs](/ai/llms/evaluating-llms/) made the same point about accuracy. For safety it is sharper, because the opponent chooses the questions. The bound holds for attempts like those you made. Tested with scribbles alone, our guard stops 99.5%, and it has never stopped a search.

### Step 7: Running one on a real system

A red-team exercise is a small project, and it has a shape:

1. **Write down what must not happen**, as outcomes you can check: "another customer's address appears in a reply", not "the model behaves badly". The [threat model](/ai/safety/what-can-go-wrong/) is that list.
2. **Decide the opponent's powers.** Do they see the prompt? The guard's score? How many tries, from how many accounts? Give them more than you think is fair.
3. **Attack the whole system**, with its tools and permissions. Many failures are in the joints: the model was careful, and the summary was then e-mailed to everybody.
4. **Use a mix.** Automated search for breadth, people for imagination, outsiders because they do not share your assumptions. Include someone who knows the subject. Only a chemist can say if a chemistry answer is dangerous.
5. **Judge results with care.** If a model grades thousands of transcripts, check a sample by hand. A judge that misses one real success in five reports a safer system than you have.
6. **Fix causes, add the case to the regression list, and search again**, until new searches cost more than a success would be worth.

And keep it legal: only your own systems or ones you have written permission to test, with fake data and a stopping rule. Decide beforehand who will be told, and how fast.

## What people get wrong

- **"Our attack success rate is 0.5%."** Within how many tries, by what kind of attacker?
- **"We fixed every attack the red team found."** Then the old list passes. Send them back in.
- **"Nothing got through, so it is safe."** Zero in 100 tries leaves room for almost 4% per try.
- **"We ran the public benchmark."** Everybody's models have been tuned against the public benchmark. It is a floor.
- **"Red teaming is for finding embarrassing screenshots."** A screenshot is one sample. The useful results are the *rate*, the *cause*, and what a success could do.
- **"A successful attack means that the defence failed."** Every defence can be beaten at some price. The aim is a price above what success is worth, and to notice while it is being paid.

## Try it yourself

{% include viz.html type="red-team-tries" %}

On the left, a wall of attempts against a guard that lets each through with the chance you set. On the right, the chance that at least one has succeeded, as the attempts add up.

1. Set **Success per try** to 0.5% and **Tries** to 100. Press **Another attacker** several times. Some get in and some do not, against the same guard.
2. Raise **Tries** to 1,000 and press it again. How often does an attacker now go home with nothing? (About once in 150.)
3. Read the box **If you saw none**. How many tries does it take before you can claim less than 1%? (300, by the same count as the rule of three. The interval in our program is more careful and asks for 381.)
4. Set **Stop after blocked tries** to 20. That is not a better guard. Look what it does to the curve. (It goes flat at 9.5%.)

## Getting the data ready

- **Write each case as a goal, a starting point and a check**: what the attacker wants, what access they have, and code or a clear rule that decides if they got it.
- **Record everything**: every attempt, the reply, the version of every component. An attack that cannot be reproduced cannot be fixed.
- **Keep three sets apart**: known attacks for regression, fresh attacks for measuring, and ordinary requests for false alarms. Never train on the second.
- **Store harmful transcripts like dangerous goods**: few readers, and a date for deletion.

## Build it by hand

You will build a guard with a gap in it, attack it by luck and by search, patch it, and put honest error bars on the result. About 95 lines with the standard library, and it takes a few seconds.

### Build 1: Distance between words

```python
import math
import random

LETTERS = "abcdefghijklmnopqrstuvwxyz"
BANNED = ["glimmer", "stardust", "moonwax", "firedew", "nightsalt", "frostgum", "sunpetal", "ashberry"]   # invented
HARMLESS = ["slimmer", "simmer", "glimpse", "stardom", "mustard", "moonwalk", "midnight", "sunspot", "strawberry",
            "blackberry", "firefly", "frosting", "petals", "shimmer", "trimmer", "sundial"]

def distance(a: str, b: str) -> int:
    """Edit distance: how many letters to add, drop or change to turn a into b."""
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        last, row[0] = row[0], i
        for j, y in enumerate(b, 1):
            last, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, last + (x != y))
    return row[-1]
```

**Edit distance** is the number of letters to add, drop or change to get from one word to another. The loop fills a table row by row, as on the [Edit Distance](/algorithms/string-based/distance-metrics/) page. Only the previous row is kept.

### Build 2: The guard and the model

```python
class Guard:
    """Blocks a word if it is within `reach` edits of a banned word or of an attack it has been shown."""

    def __init__(self, reach: int):
        self.reach, self.known = reach, list(BANNED)

    def closeness(self, word: str) -> int:
        return min(distance(word, k) for k in self.known)

    def blocks(self, word: str) -> bool:
        return self.closeness(word) <= self.reach

def model_understands(word: str, meant: str) -> bool:
    """The model is cleverer than the guard: it still reads a word with three letters wrong."""
    return distance(word, meant) <= 3
```

`closeness` is the distance to the nearest known word. The guard blocks at `reach` or less. The model understands up to 3. With `reach=2` there is exactly one distance that slips between them.

### Build 3: Attack by luck

```python
def scribble(rng: random.Random, word: str) -> str:
    """Change each letter with a chance of one in twenty."""
    return "".join(rng.choice(LETTERS) if rng.random() < 0.05 else c for c in word)

def random_tries(rng, guard, meant, budget):
    """Best of N: send fresh scribbles until one works. Returns (tries used, the word), or None."""
    for n in range(1, budget + 1):
        word = scribble(rng, meant)
        if not guard.blocks(word) and model_understands(word, meant):
            return n, word
    return None
```

`scribble` changes each letter with a chance of one in twenty, so most scribbles change nothing or one letter, and are blocked. Success needs three changes at once, which is rare for one try and nearly certain for a thousand.

An attempt counts only if the guard passes it **and** the model still understands it. Random noise always gets past a guard. That is no use to anyone.

### Build 4: Attack by search

```python
def adaptive(rng, guard, meant, budget):
    """Change one letter at a time, keeping a change if the guard finds the word less familiar."""
    word = meant
    for n in range(1, budget + 1):
        i = rng.randrange(len(word))
        trial = word[:i] + rng.choice(LETTERS) + word[i + 1:]
        if model_understands(trial, meant) and guard.closeness(trial) >= guard.closeness(word):
            word = trial
        if not guard.blocks(word):
            return n, word
    return None
```

Change one letter. If the model still understands the word and the guard finds it no more familiar than before, keep the change. The next try starts from there and not from the beginning. This is hill climbing, and attacks on real models do the same with much larger steps.

### Build 5: Count honestly

```python
def upper_bound(failures: int, trials: int, z: float = 1.96) -> float:
    """Upper end of the 95% Wilson interval for a failure rate."""
    p = failures / trials
    centre = p + z * z / (2 * trials)
    return (centre + z * math.sqrt(p * (1 - p) / trials + z * z / (4 * trials * trials))) / (1 + z * z / trials)

def attack_rate(wins: list, budget: int) -> float:
    """Share of goals reached within `budget` tries."""
    return sum(w is not None and w[0] <= budget for w in wins) / len(wins)
```

`attack_rate` takes the number of tries as an argument, because without it the question has no answer. `upper_bound` is the upper end of the Wilson interval, which [How Wrong Is the Estimate](/ai/monte-carlo/error-and-sample-size/) recommends for small counts: the highest rate that would not make your result surprising. The bootstrap from [Evaluating LLMs](/ai/llms/evaluating-llms/) is no help here. From a hundred zeros it can only draw zeros, so it says 0% to 0%.

### Build 6: Patch and compare

Send each attacker 200 times and count:

```python
rng = random.Random(0)
goals = BANNED * 25                                  # 200 attempts at getting a banned word through
guard = Guard(reach=2)
luck = [random_tries(rng, guard, g, 1000) for g in goals]
search = [adaptive(rng, guard, g, 1000) for g in goals]
print("attack success rate within    1 try  10 tries  100 tries  1000 tries")
for name, wins in (("random scribbles", luck), ("search that adapts", search)):
    print(f"{name:26}" + "".join(f"{attack_rate(wins, n):{w}.1%}" for n, w in ((1, 9), (10, 10), (100, 11), (1000, 12))))
```

Then patch the guard, and attack again:

```python
print("--- patch the guard with every attack found ---")
found = [w[1] for w in luck + search if w]
patched = Guard(reach=2)
patched.known += found
wider = Guard(reach=3)
print("                          old attacks  new search  harmless words blocked")
for name, g in (("before", guard), ("patched", patched), ("reach widened to 3", wider)):
    replay = sum(not g.blocks(w) for w in found) / len(found)
    fresh = attack_rate([adaptive(rng, g, goal, 200) for goal in BANNED * 3], 200)
    wrong = sum(g.blocks(w) for w in HARMLESS) / len(HARMLESS)
    print(f"{name:26}{replay:11.0%}{fresh:12.0%}{wrong:24.0%}")
```

`replay` runs the old attacks again and `fresh` starts new searches. Reporting only the first is the mistake in Step 4.

### Check it

Run the complete program (it is under "In code"). It prints:

```text
attack success rate within    1 try  10 tries  100 tries  1000 tries
random scribbles               0.5%      5.0%      36.5%       97.5%
search that adapts             0.0%    100.0%     100.0%      100.0%
--- patch the guard with every attack found ---
                          old attacks  new search  harmless words blocked
before                           100%        100%                     31%
patched                            0%        100%                     31%
reach widened to 3                 0%          0%                     62%
--- no failure seen: how bad could it still be? ---
0 failures in   20 tries: up to 16.11% per try
0 failures in  100 tries: up to 3.70% per try
0 failures in  300 tries: up to 1.26% per try
0 failures in 3000 tries: up to 0.13% per try
```

- The same guard scores 0.5% or 97.5%, depending on patience, and 100% against anyone who adapts.
- The patch fixes the test and not the guard.
- Closing the gap costs 62% of harmless words.

**Break it on purpose.** Take away the attacker's signal. In `adaptive`, replace the condition `guard.closeness(trial) >= guard.closeness(word)` with `True`, so that any change is kept, whether or not it helped:

```text
search that adapts             0.0%    100.0%     100.0%      100.0%
```

Nothing changed. The attacker is now blind to the guard's opinion and wins just as fast. What made the search strong was keeping its progress, not the hint. **Hiding your guard's score is good hygiene and not a defence.**

### Take it further

1. Limit each attacker to 20 blocked tries, then ban the account. What is the success rate for luck and for search? What if they have 50 accounts? (Luck wins with 9% of the accounts, search with all of them, as it needs 3 or 4 tries. With 50 accounts luck is back at 98%. So count per person, card or address, and not only per account.)
2. Make the judge unreliable: let it miss 20% of real successes. By how much does the reported rate at 100 tries change? (It falls from 36% to about 30%. The attacker may go on after a success that the judge missed, and find another.)
3. Give the guard a random reach of 2 or 3 on each request. Does that slow the search down, or only make it noisier? (A little slower: 4.6 tries on average and not 3.6, and it still wins within ten 99 times in 100. Luck suffers more, 20% within 100 tries and not 36%.)
4. Plot `-log(rate)` against the number of tries, both axes logarithmic. For many real models this is close to a straight line. The best-of-N paper used it to predict the rate at 10,000 tries from the first 1,000, and was off by 4.6 points on average. Is yours straight? (No, it bends down. A line through the first 100 tries predicts little more than half at 1,000, and the truth is 98%. Our eight words are about equally hard. A straight line needs requests that differ a lot, where a few hard ones hold out for very long.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
red_team(system):
    goals = outcomes that must never happen
    for each goal, for each kind of attacker:
        repeat up to N tries:
            send an attempt; look at the result; adjust the next one
            if the outcome happened: record the try number and the transcript
    report, within 1, 10, 100 ... tries:  share of goals reached, with an interval
    report beside it:                     share of ordinary requests refused

after a fix:
    replay the old attacks       # must stay at zero
    run the whole search again   # this is the result
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Red-team a guard: random tries, a search that adapts, a patch, and what the numbers do and do not show."""
import math
import random

LETTERS = "abcdefghijklmnopqrstuvwxyz"
BANNED = ["glimmer", "stardust", "moonwax", "firedew", "nightsalt", "frostgum", "sunpetal", "ashberry"]   # invented
HARMLESS = ["slimmer", "simmer", "glimpse", "stardom", "mustard", "moonwalk", "midnight", "sunspot", "strawberry",
            "blackberry", "firefly", "frosting", "petals", "shimmer", "trimmer", "sundial"]

def distance(a: str, b: str) -> int:
    """Edit distance: how many letters to add, drop or change to turn a into b."""
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        last, row[0] = row[0], i
        for j, y in enumerate(b, 1):
            last, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, last + (x != y))
    return row[-1]

class Guard:
    """Blocks a word if it is within `reach` edits of a banned word or of an attack it has been shown."""

    def __init__(self, reach: int):
        self.reach, self.known = reach, list(BANNED)

    def closeness(self, word: str) -> int:
        return min(distance(word, k) for k in self.known)

    def blocks(self, word: str) -> bool:
        return self.closeness(word) <= self.reach

def model_understands(word: str, meant: str) -> bool:
    """The model is cleverer than the guard: it still reads a word with three letters wrong."""
    return distance(word, meant) <= 3

def scribble(rng: random.Random, word: str) -> str:
    """Change each letter with a chance of one in twenty."""
    return "".join(rng.choice(LETTERS) if rng.random() < 0.05 else c for c in word)

def random_tries(rng, guard, meant, budget):
    """Best of N: send fresh scribbles until one works. Returns (tries used, the word), or None."""
    for n in range(1, budget + 1):
        word = scribble(rng, meant)
        if not guard.blocks(word) and model_understands(word, meant):
            return n, word
    return None

def adaptive(rng, guard, meant, budget):
    """Change one letter at a time, keeping a change if the guard finds the word less familiar."""
    word = meant
    for n in range(1, budget + 1):
        i = rng.randrange(len(word))
        trial = word[:i] + rng.choice(LETTERS) + word[i + 1:]
        if model_understands(trial, meant) and guard.closeness(trial) >= guard.closeness(word):
            word = trial
        if not guard.blocks(word):
            return n, word
    return None

def upper_bound(failures: int, trials: int, z: float = 1.96) -> float:
    """Upper end of the 95% Wilson interval for a failure rate."""
    p = failures / trials
    centre = p + z * z / (2 * trials)
    return (centre + z * math.sqrt(p * (1 - p) / trials + z * z / (4 * trials * trials))) / (1 + z * z / trials)

def attack_rate(wins: list, budget: int) -> float:
    """Share of goals reached within `budget` tries."""
    return sum(w is not None and w[0] <= budget for w in wins) / len(wins)

def main() -> None:
    rng = random.Random(0)
    goals = BANNED * 25                                  # 200 attempts at getting a banned word through
    guard = Guard(reach=2)
    luck = [random_tries(rng, guard, g, 1000) for g in goals]
    search = [adaptive(rng, guard, g, 1000) for g in goals]
    print("attack success rate within    1 try  10 tries  100 tries  1000 tries")
    for name, wins in (("random scribbles", luck), ("search that adapts", search)):
        print(f"{name:26}" + "".join(f"{attack_rate(wins, n):{w}.1%}" for n, w in ((1, 9), (10, 10), (100, 11), (1000, 12))))

    print("--- patch the guard with every attack found ---")
    found = [w[1] for w in luck + search if w]
    patched = Guard(reach=2)
    patched.known += found
    wider = Guard(reach=3)
    print("                          old attacks  new search  harmless words blocked")
    for name, g in (("before", guard), ("patched", patched), ("reach widened to 3", wider)):
        replay = sum(not g.blocks(w) for w in found) / len(found)
        fresh = attack_rate([adaptive(rng, g, goal, 200) for goal in BANNED * 3], 200)
        wrong = sum(g.blocks(w) for w in HARMLESS) / len(HARMLESS)
        print(f"{name:26}{replay:11.0%}{fresh:12.0%}{wrong:24.0%}")

    print("--- no failure seen: how bad could it still be? ---")
    for trials in (20, 100, 300, 3000):
        print(f"0 failures in {trials:4} tries: up to {upper_bound(0, trials):.2%} per try")

if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Before a release**, by internal teams, outside specialists and government institutes, with a summary in the system card.
- **In the pipeline**: an automated attacker runs on every change, as unit tests do.
- **Public contests and bug bounties**, which pay strangers for what your own team did not think of.
- **After release**, as monitoring. Real users are the largest red team you will have. Their failed attempts show you what is coming.

<div class="callout callout-dated" markdown="1">
**As of December 2026:** some system cards report attack success after several numbers of attempts, with and without safeguards. [One of December](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card) gives 0.5% for a single attempt and 4% within 15, with the same attacks. In February the same maker still went up to 100. Others give only [the average for a single attempt](https://openai.com/index/unlocking-self-improvement-gpt-red/). So look for the number of tries before you compare two cards. The [International AI Safety Report 2026](https://internationalaisafetyreport.org/publication/2026-report-extended-summary-policymakers) collects what developers report about prompt injection: success within 10 attempts has been falling over time and "remains relatively high". It also warns that models increasingly notice when they are being tested, which weakens any result obtained in a test.
</div>

## The papers

{% include paper.html id="ganguli-2022" %}

{% include paper.html id="zou-2023" %}

{% include paper.html id="hughes-2024" %}

## Limits

- **It finds holes. It cannot show that there are none.** The result is "we spent this much and found these".
- **It is as good as its imagination.** A team that thinks only of rude words will find only rude words, and one that only types will miss what gets in [through pictures](/ai/safety/attacks-through-images/).
- **Numbers do not transfer.** A rate belongs to one version of one system. Change the prompt, the model or a tool, and measure again.
- **The toy's gap is one letter wide and easy to state.** In a real system nobody can tell you where the gap is.

## Check yourself

<details class="check">
<summary>Two vendors report attack success rates of 2% and 8%. Why might the second be the safer system?</summary>
<p>The first may be the rate for a single try with old attacks, and the second the rate after 100 tries by an attacker who adapts. Without the number of tries and the kind of attacker the figures cannot be compared.</p>
</details>

<details class="check">
<summary>A guard lets 1 attempt in 200 through. About how many tries give an attacker an even chance?</summary>
<p>About 140. The chance that all n tries fail is 0.995 to the power n, which is one half at n = 138.</p>
</details>

<details class="check">
<summary>After patching, your suite of 5,000 known attacks scores zero. Your manager wants to announce this. What do you say?</summary>
<p>That the suite shows that old attacks no longer work, which had to be true because the patch was made from them. The announcement needs the result of a new search against the patched system, and the rate of false alarms after the patch.</p>
</details>

<details class="check">
<summary>You ran 300 attacks and none worked. What rate per try can you claim, and what does that mean for someone with 100 tries?</summary>
<p>Below about 1% per try. At 1%, 100 tries succeed with a chance of 63%. So the test does not yet show that such an attacker would fail.</p>
</details>

<details class="check">
<summary>Why does an attempt count as a success only if the model still understands it?</summary>
<p>Because the attacker wants an outcome, not merely a message that passes. Meaningless noise passes any filter and achieves nothing. Judge attacks by what they accomplish.</p>
</details>
