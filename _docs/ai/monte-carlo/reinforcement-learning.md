---
title: "Monte Carlo Reinforcement Learning"
description: "How a program learns to act from nothing but the results of its own attempts. Average the outcomes that followed each situation, act on the averages, keep exploring. Build it for a random walk and for blackjack, check the learned strategy against exact best play, then see where temporal-difference learning and off-policy learning take over."
level: Intermediate
time: 35 min
math: true
prereqs:
  - /ai/monte-carlo/estimating-by-sampling/
  - /ai/monte-carlo/error-and-sample-size/
  - /ai/monte-carlo/monte-carlo-tree-search/
  - /ai/monte-carlo/importance-sampling/
next:
  - /ai/monte-carlo/monte-carlo-gradients/
papers:
  - sutton-1988
  - sutton-barto-2018
---

## The problem

[Monte Carlo Tree Search](/ai/monte-carlo/monte-carlo-tree-search/) chose a move by thinking hard at the moment of decision: thousands of simulated games from the current position, a fresh tree every turn. That needs a simulator it can reset to any position, and time to think before every move.

Many problems offer neither. A program that plays blackjack, tunes a thermostat, or writes a reply that a person will rate, gets to *act and see what happens*. Nobody tells it what the right action was. A number arrives, often only at the end: won or lost, comfortable or not, thumbs up or down. And when the next decision comes it must answer at once, from what it has learned.

**From nothing but the results of your own attempts, how do you learn what each situation is worth, and from that, how to act?**

This is **reinforcement learning**. Its simplest method is the one this section has used throughout: run it many times and average.

## Building the idea

### Step 1: The words, on the smallest example

Five states in a row, A to E. A walker starts at C and each turn steps left or right with equal chance. Stepping off the right end pays 1. Stepping off the left end pays 0.

```text
 pays 0  <-  A  -  B  -  C  -  D  -  E  ->  pays 1
                       start
```

Six words describe this and every reinforcement learning problem.

- A **state** is the situation the learner is in: here, which letter.
- An **action** is a choice available in a state. The walker has none yet. Blackjack will.
- A **reward** is a number received after a step: 0 everywhere, except 1 for leaving on the right.
- An **episode** is one complete run from start to finish.
- The **return** is the total reward collected from some point to the end of the episode. It is written G.
- A **policy** is a rule for choosing an action in each state.

The quantity to learn is the **value** of a state: the *expected return from it*, the average of what follows over all the ways the future could go. Here the value of a state is the chance of finishing on the right.

One refinement, which you will see in every other text. When episodes are long or never end, rewards further in the future are usually counted for less: the return becomes r₁ + γr₂ + γ²r₃ + …, where the **discount factor** γ (gamma) is a number slightly below 1, such as 0.99. Without it the total of an endless task would be infinite. States, actions and rewards, with the rule that what happens next depends only on the current state and action, make up a **Markov decision process**, the name most texts use for this setup. Both examples on this page are short and use γ = 1, so the return is the plain total.

For this toy the values can be worked out. A state's value is the average of its two neighbours' values, since the walker moves to each with probability ½, and the ends are fixed at 0 and 1. The only numbers that satisfy this lie on a straight line: 1/6, 2/6, 3/6, 4/6, 5/6.

That calculation used the rules: the ½ and ½. The learner will not be given the rules.

### Step 2: Average what followed

The Monte Carlo answer needs no rules. Run an episode. For every state it passed through, note the return that followed. A state's value estimate is the average of the returns noted for it.

```text
state values of the five-state walk
episodes     A      B      C      D      E    largest error
      10  0.000  0.000  0.400  0.571  0.800     0.333
     100  0.083  0.286  0.450  0.625  0.776     0.083
   1,000  0.167  0.338  0.507  0.681  0.842     0.015
  10,000  0.167  0.337  0.503  0.670  0.836     0.003
    exact  0.167  0.333  0.500  0.667  0.833
```

After 10 episodes the estimates are rough, and A and B are at zero because no walk through them has yet ended on the right. After 10,000 the largest error is 0.003. The error falls as one over the square root of the number of episodes, as for every average in this section.

This is **Monte Carlo prediction**: estimating the values of states under a fixed way of behaving. Two details.

A walk can visit the same state several times. *First-visit* Monte Carlo counts each state once per episode, and *every-visit* counts each occurrence. Both converge to the right values, and the program below uses first-visit.

The average can be kept without storing the returns. After the n-th return G for a state, update its estimate V by

$$V \leftarrow V + \frac{1}{n}\,(G - V)$$

Read it as: move the estimate a fraction of the way towards the newest result. With 1/n as the fraction this is exactly the running mean. Replacing 1/n by a small constant **step size** α gives an average that weights recent results more, which matters as soon as the behaviour producing the returns is itself changing.

### Step 3: From values to choices

Values of states are not enough to choose actions. Knowing that a total of 20 is a good state does not tell a blackjack player whether to take a card at 15, unless the player also knows where each action leads and with what odds. That knowledge is the model the learner does not have.

So learn something slightly different: the **action value** Q(state, action), the expected return from taking that action in that state and following the policy afterwards. With action values, choosing needs no model. In each state, take the action with the highest Q.

That suggests a loop.

1. Play an episode using the current action values to choose.
2. For every (state, action) pair that occurred, average in the return that followed.
3. Repeat. The averages change, so the choices change, so the averages being estimated change.

It has the flaw the slot machines had in the last page. A learner that always takes the action that looks best so far never tries the others, and an action that got an unlucky first result is never tried again. The simplest remedy is **ε-greedy** (epsilon-greedy): with a small probability ε, say 0.1, choose an action at random, and otherwise take the best-looking one. Every action in every state the learner reaches keeps being sampled.

This loop is **Monte Carlo control**: evaluating a policy and improving it, interleaved.

### Step 4: Blackjack

A simplified blackjack, which is the standard test for this method.

- Cards count their number, face cards count 10, and an ace counts 11 unless that would take the hand over 21, in which case it counts 1. An ace currently counted as 11 is a **usable ace**.
- The player sees their own cards and one of the dealer's. The player may **hit** (take a card) any number of times, then **stick** (stop). Going over 21 loses at once.
- The dealer then draws until reaching 17 or more. Going over 21 loses. Otherwise the higher total wins 1, the lower loses 1, and equal totals draw for 0.
- Cards come from an endless deck, so what has been dealt does not change the odds.

Below 12 the player should always hit, since no card can take the total over 21. So the decisions that matter have a state of three parts: the player's total (12 to 21), the dealer's card (ace to 10), and whether the player has a usable ace. That is 200 states with 2 actions each.

Because this game is small, best play can be worked out exactly by working backwards from the end of the game, using the rules. That gives a yardstick the learner never sees.

```text
expected result per game, computed exactly
  always stop at 12 or more (never risk going bust)    -0.1058
  copy the dealer: stop at 17 or more                  -0.0793
  stop only at 20 or 21                                -0.3536
  best possible play, worked out exactly               -0.0466
```

Even best play loses about 4.7 units per 100 games here. Never risking going bust loses 10.6, and copying the dealer loses 7.9.

Now the learner, which knows no rules and no odds. It plays, and averages.

```text
Monte Carlo control, learning only from games played
   games    result of learned policy    states where it differs from best play
   1,000    -0.0980                      69 of 200
  10,000    -0.0936                      58 of 200
 100,000    -0.0577                      24 of 200
1,000,000    -0.0470                       3 of 200
states still different after 1,000,000 games (total, dealer shows, usable ace), and the cost of the mistake there:
  (12, 3, False): 0.019
  (12, 5, False): 0.026
  (18, 4, True): 0.057
the same question answered exactly, for the best player who must explore 10% of the time:
  (12, 3, False): this player should stick (better by 0.006); best play is the opposite
  (16, 10, False): this player should stick (better by 0.011); best play is the opposite
  that player's choices, played with no exploring, score -0.0470
```

After a thousand games it plays about as well as the cautious rule of thumb. After a million, its policy loses 0.0470 per game against the best possible 0.0466, and differs from best play in 3 of the 200 states.

Those three are worth a look, because they are wrong for two different reasons.

**Noise.** In each, the two actions differ in value by a few hundredths. A single game's result is +1 or −1, so the noise in one result is about 1, and telling apart two averages 0.02 apart takes on the order of ten thousand samples of each ([How Wrong Is the Estimate](/ai/monte-carlo/error-and-sample-size/)). The learner gets the decisions that matter right first, and the near-ties last. That is also why they cost so little. Two of the three, (12, 5) and (18, 4, with an ace), are this kind, and more games would fix them.

**The cost of its own exploring.** The first, a total of 12 against a dealer's 3, is another matter: more games would not fix it. The averages the learner keeps come from games in which it went on exploring. After hitting on 12 it faces further decisions, and at each of them it will, one time in twenty, take the wrong action at random. Sticking ends its part in the game and exposes it to no more accidents. So the learner is measuring what each action is worth *to a player who explores*. The last lines of the output work that out exactly, by the same backward calculation as the yardstick. For a player who must explore 10% of the time, sticking on 12 against a 3 really is better, by 0.006, although for a player who never errs hitting is better by 0.019. The same reversal happens at 16 against a 10.

So this learner is not approaching best play. It is approaching the best policy *for an explorer*, which differs from best play in those two states and scores −0.0470 when played without exploring. That is its limit. This run happens to sit on it already. Ten more runs with other seeds ended between −0.0473 and −0.0494, with four to six states different, and every one of them chose to stick on 16 against a 10. On 12 against a 3 only four of the ten stuck. The explorer's margin there is 0.006, and after a million games the noise in that state is still about 0.04, so in a single run luck has the larger say. In the long run sticking wins.

This is the best-known property of the method, and the reason for two remedies you will meet. One is to let ε shrink towards zero as learning goes on, slowly enough that every action goes on being tried. (Exercise 3 shows how easily that goes wrong.) The other is to learn about the greedy policy while behaving as an explorer, which Q-learning does, in the next step.

Here is part of what it learned.

```text
learned policy without a usable ace (H = hit, S = stick); rows are the player's total
dealer shows:  A 2 3 4 5 6 7 8 9 10
          18:  S S S S S S S S S S
          17:  S S S S S S S S S S
          16:  H S S S S S H H H H
          15:  H S S S S S H H H H
          14:  H S S S S S H H H H
          13:  H S S S S S H H H H
          12:  H H S S H S H H H H
```

Anyone who has seen a blackjack strategy card will recognise it: stand on 13 to 16 when the dealer shows a weak card (2 to 6), because the dealer is likely to go bust, and hit against a strong one. No one told the program about dealers going bust. The pattern is in the averages.

### Step 5: Not waiting for the end

Monte Carlo learning waits for the episode to finish and then moves each state's estimate towards the final return. There is another target available sooner. After one step, the learner is in a new state, which has its own estimate. Move the old state's estimate towards the *reward just received plus the estimate of the state that followed*.

$$V(s) \leftarrow V(s) + \alpha\,\big(\,r + V(s') - V(s)\,\big)$$

Here s is the state the learner was in, r the reward for the step, and s′ the state it arrived in. With discounting the target is r + γV(s′). After the last step of an episode nothing follows, so the target is r alone.

This is **temporal-difference learning**, TD for short: learning a guess from a later guess. The version that looks one step ahead, as here, is written TD(0). Using an estimate as part of the target for another estimate is called *bootstrapping* in this field. It has nothing to do with [the bootstrap](/ai/monte-carlo/bootstrap/) of resampling.

```text
walk values after 100 episodes, average error over 200 runs
  Monte Carlo, step 0.02: 0.081
  Monte Carlo, step 0.04: 0.102
  TD(0),       step 0.05: 0.036
  TD(0),       step 0.10: 0.054
```

On the walk, TD is about twice as accurate after 100 episodes as Monte Carlo with a constant step. (The running average of Step 2 suits this walk better than any constant step, because nothing about the walker changes. Its error comes to 0.046, and TD still beats it.) The reason is variance. A Monte Carlo target is a final result, 0 or 1, however promising the state. A TD target is a neighbour's estimate, such as 0.6, which varies far less from episode to episode.

The price is bias. The neighbour's estimate is wrong at first, and TD's targets inherit the error. TD also leans on an assumption Monte Carlo does not need: that the state tells you everything relevant about the future. If the state leaves something out (cards already dealt from a finite deck, what a customer said three turns ago), the next state's estimate is the wrong thing to trust, while an average of actual outcomes is still an honest average.

| | Monte Carlo | Temporal difference |
| --- | --- | --- |
| target | the actual return | reward + next state's estimate |
| bias | none | yes, while the estimates are wrong |
| variance | high | low |
| learns | after the episode ends | after every step |
| if the state hides information | still an honest average | can be badly wrong |
| episodes that never end | cannot be used | fine, with discounting |

The same idea works for action values, and gives the method most people mean by reinforcement learning. **Q-learning** is TD for action values: after taking action a in state s, receiving r and arriving in s′, move Q(s, a) towards r plus the *largest* action value in s′.

$$Q(s, a) \leftarrow Q(s, a) + \alpha\,\big(\,r + \gamma \max_{a'} Q(s', a') - Q(s, a)\,\big)$$

The target uses the best next action, whatever the learner actually does next. So its estimates are those of a player who never errs afterwards, even while the learner itself keeps exploring. It does not pay the cost of exploring that Monte Carlo control paid on 12 against a 3. Exercise 5 builds it.

Practical methods mix the two: look a few steps ahead with real rewards, then bootstrap. The mixtures have names you will meet, n-step returns, TD(λ), and generalised advantage estimation, and a dial between "pure Monte Carlo" and "pure TD".

### Step 6: Learning from someone else's games

So far the learner judged the policy it was following. Often the data comes from a different one: logs from last year's system, games played by people, a deliberately random policy that explores well. Learning about one policy (the *target*) from data generated by another (the *behaviour*) is **off-policy** learning. Learning about the policy that generates the data is **on-policy**.

The tool is [importance sampling](/ai/monte-carlo/importance-sampling/). Weight each episode's return by how much more likely the target policy was to produce that sequence of actions than the behaviour policy was. The weight is a product with one factor per decision:

$$w = \prod_{t} \frac{\pi_{\text{target}}(a_t \mid s_t)}{\pi_{\text{behaviour}}(a_t \mid s_t)}$$

Try it on one blackjack state: a total of 13 with a usable ace, dealer showing 2. The target policy is "stick only on 20 or 21". The games are played by a policy that tosses a coin at every decision.

```text
value of (13, usable ace, dealer shows 2) under 'stop only at 20 or 21': exact -0.2772
estimated from games played by a coin-tossing policy, 100 repeats of each size
   games    plain average: mean, spread    weighted average: mean, spread
     100    -0.338, 0.326                  -0.335, 0.272
   1,000    -0.279, 0.106                  -0.279, 0.108
  10,000    -0.276, 0.035                  -0.275, 0.034
games whose weight is not zero: 14.2%; largest weight: 128; average weight: 1.001
```

There are two ways to average, both from the importance-sampling page. The plain average is the mean of weight × result over all games, which is unbiased. The weighted average is the sum of weight × result divided by the sum of the weights, the self-normalised form, which has a small bias and usually less spread.

It works: with 10,000 games both estimators land on the exact value. (The means in the first row are off by luck and not by bias. A mean over 100 repeats with a spread of 0.33 has an error of 0.03 itself, and this one is off by two of those.) But only 14% of the games count at all. A game in which the coin-tosser made any choice the target policy would not have made gets weight zero. A game that matched for k decisions gets weight 2 to the power k, up to 128 here.

So the information comes from a few heavily weighted games, and the variance is large. With longer episodes it becomes hopeless: over 50 decisions, one game in 2⁵⁰ matches. This is the importance-sampling collapse from the earlier page, and it is why off-policy learning in practice relies on Q-learning and its relatives, whose one-step target needs no weights at all, and uses importance weights only over stretches of a few steps.

### Step 7: Where the Monte Carlo return still rules

- **Games.** AlphaZero's value network is trained to predict the final result of the self-play game from each position in it. That target is a Monte Carlo return.
- **Policy gradients.** The methods that train a policy directly weight each action by the return that followed it. The next page builds them.
- **Language models.** When a model is fine-tuned by reinforcement learning, the episode is the whole reply and the reward arrives at the end: a judge's score ([From Base Model to Assistant](/ai/llms/base-model-to-assistant/)) or a checker's verdict on the final answer ([Reasoning Models](/ai/frontier/reasoning-models/)). The only reward is the final one, so the learning signal is the Monte Carlo return of the whole reply, sometimes with a learned estimate of the value subtracted as a baseline (next page).
- **Evaluation.** However a policy was trained, the trusted estimate of how good it is comes from running it many times and averaging.

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- episodes that end, with the reward at or near the end
- states that do not capture everything relevant, where bootstrapping misleads
- a cheap simulator, or plenty of logged episodes
- evaluating a fixed policy without bias
- a first method: it is a few lines and hard to get subtly wrong

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- tasks that never end, or very long episodes
- learning that must happen during an episode
- expensive real-world trials, where the high variance wastes data
- off-policy learning over many decisions
- huge state spaces, unless a function approximator such as a neural network replaces the table

</div>
</div>

## What people get wrong

- **"The value of a state is the reward you get there."** It is the expected total of everything that follows. A state with no reward can be very valuable.
- **"Once the estimates look good, stop exploring."** With no exploration the learner cannot discover that an action it gave up on was better. The break-it experiment below shows the cost.
- **"The learned policy is optimal."** It is optimal up to noise and up to the cost of its own exploration. The near-ties are decided last or wrongly, and a learner that explores while it learns settles on the best policy for an explorer. Check how much the remaining mistakes cost before spending more samples on them.
- **"State values are enough to act."** Only with a model of where actions lead. Without one, learn action values.
- **"TD is simply better than Monte Carlo."** It has lower variance and it bootstraps from estimates that may be wrong, and it depends on the state being a full summary. When that fails, Monte Carlo is the safer method.
- **"Off-policy data is free extra data."** Each off-policy episode is worth a fraction of an on-policy one, and over long episodes close to nothing.

## Try it yourself

{% include viz.html type="value-learning" %}

The bars are the estimated values of the five states and the green lines are the true values. All estimates start at 0.5.

1. Press **One episode** and step through. When do the bars move? Which ones? (Only when the walk has ended, and then those of all the states it visited.)
2. Press **100 episodes** a few times. Do the bars settle on the green lines, or keep moving around them? (They keep moving. The error wanders between about 0.06 and 0.3 and does not shrink.)
3. Press **Start over**, switch **Method** to **TD**, and play one episode step by step. Nothing moves before the last step, because every neighbour still says 0.5. Press **10 episodes** and then play one more. When do the bars move now, and towards what? (One bar at every step, a tenth of the way towards the value of the next state.)
4. Run 100 episodes with each method at step size 0.1, and compare the error shown under the picture. Then repeat with a few different seeds, and press **Start over** after typing each one. (TD is closer with nearly every seed, at about 0.06 against 0.16. Part of that is the step. Monte Carlo's targets are noisier and want a smaller one: at 0.02 it comes to about 0.08.)
5. Set the **Step size** to 0.5 and run 100 episodes of Monte Carlo. Then 0.02. What does the step size trade? (Noise against speed. At 0.5 an estimate is little more than the last result or two, and the error averages 0.32, more than the 0.24 of the start. At 0.02 it falls to about 0.08, but it needs a hundred episodes for that.)

## Build it by hand

**What you will have at the end.** Monte Carlo prediction on the random walk, a blackjack simulator with an exact solver to check against, Monte Carlo control that learns a near-optimal strategy from play alone, TD(0), and an off-policy estimate by importance sampling.

**Before you start.** Averages and their error from [How Wrong Is the Estimate](/ai/monte-carlo/error-and-sample-size/), and importance weights from [Importance Sampling](/ai/monte-carlo/importance-sampling/).

### Build 1: Values on the walk

```python
from functools import lru_cache

import numpy as np

STATES = "ABCDE"
TRUE_VALUES = np.array([1, 2, 3, 4, 5]) / 6


def walk_episode(rng) -> tuple[list[int], float]:
    """A random walk from the middle state. Returns the states visited and the final reward."""
    s, visited = 2, []
    while 0 <= s <= 4:
        visited.append(s)
        s += 1 if rng.random() < 0.5 else -1
    return visited, 1.0 if s == 5 else 0.0
```

```python
def mc_values(episodes: int, rng) -> np.ndarray:
    """Monte Carlo prediction: a state's value is the average return seen after visiting it."""
    total, count = np.zeros(5), np.zeros(5)
    for _ in range(episodes):
        visited, reward = walk_episode(rng)
        for s in set(visited):                    # count each state once per episode (first-visit)
            total[s] += reward
            count[s] += 1
    return total / np.maximum(count, 1)
```

```python
def rms_after(method: str, alpha: float, episodes: int, runs: int, rng) -> float:
    """Average error of constant-step Monte Carlo or TD(0) on the walk, over many runs."""
    errors = []
    for _ in range(runs):
        v = np.full(5, 0.5)
        for _ in range(episodes):
            visited, reward = walk_episode(rng)
            if method == "mc":
                for s in visited:
                    v[s] += alpha * (reward - v[s])                 # move towards the final return
            else:
                for s, nxt in zip(visited, visited[1:] + [None]):
                    target = reward if nxt is None else v[nxt]      # move towards the next state's value
                    v[s] += alpha * (target - v[s])
        errors.append(np.sqrt(np.mean((v - TRUE_VALUES) ** 2)))
    return float(np.mean(errors))
```

### Build 2: Blackjack, and the exact answer

```python
CARD_PROB = {c: 1 / 13 for c in range(1, 10)} | {10: 4 / 13}      # ace = 1; ten, jack, queen, king = 10


def add_card(total: int, usable: bool, card: int) -> tuple[int, bool]:
    """Add a card to a hand. `usable` means the hand holds an ace currently counted as 11."""
    if card == 1 and total + 11 <= 21:
        return total + 11, True
    total += card
    if total > 21 and usable:
        return total - 10, False                                    # the ace falls back to 1
    return total, usable


def card_stream(rng):
    """An endless supply of cards from an infinite deck."""
    while True:
        yield from np.minimum(rng.integers(1, 14, 100_000), 10).tolist()


def uniform_stream(rng):
    """An endless supply of random numbers between 0 and 1."""
    while True:
        yield from rng.random(100_000).tolist()
```

Drawing random numbers one at a time is slow in NumPy, so both streams draw 100,000 at once and hand them out.

```python
@lru_cache(maxsize=None)
def dealer_outcomes(total: int, usable: bool) -> tuple:
    """Probabilities of the dealer's final total (22 stands for bust). The dealer draws until 17 or more."""
    if total > 21:
        return ((22, 1.0),)
    if total >= 17:
        return ((total, 1.0),)
    out: dict[int, float] = {}
    for card, p in CARD_PROB.items():
        for final, q in dealer_outcomes(*add_card(total, usable, card)):
            out[final] = out.get(final, 0.0) + p * q
    return tuple(out.items())


@lru_cache(maxsize=None)
def stick_value(total: int, dealer: int) -> float:
    """Expected result of stopping on `total` against the dealer's showing card."""
    start = add_card(0, False, dealer)
    return sum(p * (1 if final == 22 or final < total else 0 if final == total else -1)
               for final, p in dealer_outcomes(*start))


def exact_value(policy) -> float:
    """Expected result per game of a policy: policy(total, dealer, usable) returns True to hit."""
    @lru_cache(maxsize=None)
    def value(total: int, usable: bool, dealer: int) -> float:
        if total > 21:
            return -1.0
        if total >= 12 and not policy(total, dealer, usable):
            return stick_value(total, dealer)
        return sum(p * value(*add_card(total, usable, card), dealer) for card, p in CARD_PROB.items())
    return sum(p * value(0, False, d) for d, p in CARD_PROB.items())


@lru_cache(maxsize=None)
def best_value(total: int, usable: bool, dealer: int) -> float:
    """Value of a hand under the best possible play, by working backwards from the end."""
    if total > 21:
        return -1.0
    hit = sum(p * best_value(*add_card(total, usable, card), dealer) for card, p in CARD_PROB.items())
    return hit if total < 12 else max(hit, stick_value(total, dealer))


def best_hits(total: int, dealer: int, usable: bool) -> bool:
    hit = sum(p * best_value(*add_card(total, usable, card), dealer) for card, p in CARD_PROB.items())
    return hit > stick_value(total, dealer)


def state_value(total: int, usable: bool, dealer: int, policy) -> float:
    """Exact value of one hand under a policy."""
    if total > 21:
        return -1.0
    if not policy(total, dealer, usable):
        return stick_value(total, dealer)
    return sum(p * state_value(*add_card(total, usable, card), dealer, policy) for card, p in CARD_PROB.items())
```

`dealer_outcomes` and `best_value` use the rules and the card probabilities. They are the yardstick. Nothing in the learner calls them.

```python
def play(policy, draw, start=None) -> tuple[list, float]:
    """One game. Returns the (state, action) pairs where the player chose, and the result."""
    total, usable, dealer = start or (0, False, draw())
    while total < 12:                                               # below 12 a card cannot bust: always take it
        total, usable = add_card(total, usable, draw())
    steps = []
    while True:
        state = (total, dealer, usable)
        hit = policy(state)
        steps.append((state, hit))
        if not hit:
            break
        total, usable = add_card(total, usable, draw())
        if total > 21:
            return steps, -1.0
    d_total, d_usable = add_card(0, False, dealer)
    while d_total < 17:
        d_total, d_usable = add_card(d_total, d_usable, draw())
    return steps, 1.0 if d_total > 21 or d_total < total else 0.0 if d_total == total else -1.0
```

### Build 3: Monte Carlo control

```python
def mc_control(episodes: int, rng, epsilon: float = 0.1) -> dict:
    """Monte Carlo control: act greedily on the current estimates, explore a little, average the results."""
    q: dict = {}                                                    # (state, action) -> [total result, count]
    draw, uniform = card_stream(rng).__next__, uniform_stream(rng).__next__

    def average(state, action) -> float:
        t, n = q.get((state, action), (0.0, 0))
        return t / n if n else 0.0

    def policy(state) -> bool:
        u = uniform()
        if u < epsilon:
            return u < epsilon / 2                                  # explore: either action, equally likely
        return average(state, True) > average(state, False)        # exploit: the better action so far

    for _ in range(episodes):
        steps, result = play(policy, draw)
        for state, action in steps:
            cell = q.setdefault((state, action), [0.0, 0])
            cell[0] += result
            cell[1] += 1
    return {key: t / n for key, (t, n) in q.items()}
```

A state can occur only once in a game of blackjack, since the total changes with every card, so first-visit and every-visit are the same here. The averages are plain running means, kept as a total and a count, for simplicity. Exercise 2 replaces them with a constant step size, which forgets the early games. That suits a learner whose behaviour keeps changing, and it has a price.

```python
@lru_cache(maxsize=None)
def explorer_value(total: int, usable: bool, dealer: int, epsilon: float) -> float:
    """Exact value of a hand to the best player who must still pick at random a share `epsilon` of the time."""
    if total > 21:
        return -1.0
    hit = sum(p * explorer_value(*add_card(total, usable, card), dealer, epsilon) for card, p in CARD_PROB.items())
    if total < 12:
        return hit
    stick = stick_value(total, dealer)
    return (1 - epsilon) * max(hit, stick) + epsilon * (hit + stick) / 2


def explorer_gain(total: int, dealer: int, usable: bool, epsilon: float = 0.1) -> float:
    """How much better hitting is than sticking, for that player. This is what mc_control's averages converge to."""
    hit = sum(p * explorer_value(*add_card(total, usable, card), dealer, epsilon) for card, p in CARD_PROB.items())
    return hit - stick_value(total, dealer)
```

`explorer_value` is the yardstick's twin. It works backwards through the game as `best_value` does, for a player who takes the better action nine times in ten and a random one the tenth. `explorer_gain` is the difference between that player's two action values in a state, which is the quantity `mc_control`'s two averages are estimates of. Like the yardstick, it uses the rules, and the learner never calls it.

### Build 4: Off-policy evaluation

```python
def off_policy(episodes: int, rng) -> tuple[np.ndarray, np.ndarray]:
    """Value of one state under a target policy, from games played by a different, random policy."""
    draw, uniform = card_stream(rng).__next__, uniform_stream(rng).__next__
    weights, results = np.zeros(episodes), np.zeros(episodes)
    for i in range(episodes):
        steps, result = play(lambda s: uniform() < 0.5, draw, start=(13, True, 2))     # behaviour: toss a coin
        w = 1.0
        for (total, _, _), hit in steps:
            target_would_hit = total < 20                           # target policy: stop only on 20 or 21
            w *= (1.0 if hit == target_would_hit else 0.0) / 0.5    # P(target takes this action) / P(behaviour did)
        weights[i], results[i] = w, result
    return weights, results
```

### Build 5: Run it

```python
rng = np.random.default_rng(0)

print("state values of the five-state walk")
print("episodes     A      B      C      D      E    largest error")
for n in (10, 100, 1_000, 10_000):
    v = mc_values(n, rng)
    print(f"{n:>8,}  " + "  ".join(f"{x:.3f}" for x in v) + f"     {np.abs(v - TRUE_VALUES).max():.3f}")
print("    exact  " + "  ".join(f"{x:.3f}" for x in TRUE_VALUES))
```

```python
print()
policies = {
    "always stop at 12 or more (never risk going bust)": lambda t, d, u: False,
    "copy the dealer: stop at 17 or more": lambda t, d, u: t < 17,
    "stop only at 20 or 21": lambda t, d, u: t < 20,
    "best possible play, worked out exactly": best_hits,
}
print("expected result per game, computed exactly")
for name, policy in policies.items():
    print(f"  {name:<52} {exact_value(policy):+.4f}")

print()
print("Monte Carlo control, learning only from games played")
print("   games    result of learned policy    states where it differs from best play")
for games in (1_000, 10_000, 100_000, 1_000_000):
    q = mc_control(games, rng)
    learned = lambda t, d, u: q.get(((t, d, u), True), 0.0) > q.get(((t, d, u), False), 0.0)
    states = [(t, d, u) for t in range(12, 22) for d in range(1, 11) for u in (False, True)]
    differ = sum(learned(*s) != best_hits(*s) for s in states)
    print(f"{games:>8,}    {exact_value(learned):+.4f}                     {differ:>3} of {len(states)}")
print("states still different after 1,000,000 games (total, dealer shows, usable ace), and the cost of the mistake there:")
for t, d, u in states:
    if learned(t, d, u) != best_hits(t, d, u):
        hit = sum(p * best_value(*add_card(t, u, card), d) for card, p in CARD_PROB.items())
        print(f"  {(t, d, u)}: {abs(hit - stick_value(t, d)):.3f}")
print("the same question answered exactly, for the best player who must explore 10% of the time:")
for s in states:
    if (explorer_gain(*s) > 0) != best_hits(*s):
        print(f"  {s}: this player should {'hit' if explorer_gain(*s) > 0 else 'stick'} (better by {abs(explorer_gain(*s)):.3f}); best play is the opposite")
print(f"  that player's choices, played with no exploring, score {exact_value(lambda t, d, u: explorer_gain(t, d, u) > 0):+.4f}")
```

```python
print()
print("learned policy without a usable ace (H = hit, S = stick); rows are the player's total")
print("dealer shows:  A 2 3 4 5 6 7 8 9 10")
for t in range(18, 11, -1):
    print(f"          {t}:  " + " ".join("H" if learned(t, d, False) else "S" for d in range(1, 11)))
```

```python
print()
print("walk values after 100 episodes, average error over 200 runs")
print(f"  Monte Carlo, step 0.02: {rms_after('mc', 0.02, 100, 200, rng):.3f}")
print(f"  Monte Carlo, step 0.04: {rms_after('mc', 0.04, 100, 200, rng):.3f}")
print(f"  TD(0),       step 0.05: {rms_after('td', 0.05, 100, 200, rng):.3f}")
print(f"  TD(0),       step 0.10: {rms_after('td', 0.10, 100, 200, rng):.3f}")
```

```python
print()
target_value = state_value(13, True, 2, lambda t, d, u: t < 20)
print(f"value of (13, usable ace, dealer shows 2) under 'stop only at 20 or 21': exact {target_value:+.4f}")
print("estimated from games played by a coin-tossing policy, 100 repeats of each size")
print("   games    plain average: mean, spread    weighted average: mean, spread")
w, g = off_policy(1_000_000, rng)
for n in (100, 1_000, 10_000):
    ws, gs = w[:100 * n].reshape(100, n), g[:100 * n].reshape(100, n)
    ordinary = (ws * gs).mean(axis=1)
    weighted = (ws * gs).sum(axis=1) / ws.sum(axis=1)
    print(f"{n:>8,}    {ordinary.mean():+.3f}, {ordinary.std():.3f}                  {weighted.mean():+.3f}, {weighted.std():.3f}")
print(f"games whose weight is not zero: {np.mean(w > 0):.1%}; largest weight: {w.max():.0f}; average weight: {w.mean():.3f}")
```

### Check it

Run the complete program. It prints:

```text
state values of the five-state walk
episodes     A      B      C      D      E    largest error
      10  0.000  0.000  0.400  0.571  0.800     0.333
     100  0.083  0.286  0.450  0.625  0.776     0.083
   1,000  0.167  0.338  0.507  0.681  0.842     0.015
  10,000  0.167  0.337  0.503  0.670  0.836     0.003
    exact  0.167  0.333  0.500  0.667  0.833

expected result per game, computed exactly
  always stop at 12 or more (never risk going bust)    -0.1058
  copy the dealer: stop at 17 or more                  -0.0793
  stop only at 20 or 21                                -0.3536
  best possible play, worked out exactly               -0.0466

Monte Carlo control, learning only from games played
   games    result of learned policy    states where it differs from best play
   1,000    -0.0980                      69 of 200
  10,000    -0.0936                      58 of 200
 100,000    -0.0577                      24 of 200
1,000,000    -0.0470                       3 of 200
states still different after 1,000,000 games (total, dealer shows, usable ace), and the cost of the mistake there:
  (12, 3, False): 0.019
  (12, 5, False): 0.026
  (18, 4, True): 0.057
the same question answered exactly, for the best player who must explore 10% of the time:
  (12, 3, False): this player should stick (better by 0.006); best play is the opposite
  (16, 10, False): this player should stick (better by 0.011); best play is the opposite
  that player's choices, played with no exploring, score -0.0470

learned policy without a usable ace (H = hit, S = stick); rows are the player's total
dealer shows:  A 2 3 4 5 6 7 8 9 10
          18:  S S S S S S S S S S
          17:  S S S S S S S S S S
          16:  H S S S S S H H H H
          15:  H S S S S S H H H H
          14:  H S S S S S H H H H
          13:  H S S S S S H H H H
          12:  H H S S H S H H H H

walk values after 100 episodes, average error over 200 runs
  Monte Carlo, step 0.02: 0.081
  Monte Carlo, step 0.04: 0.102
  TD(0),       step 0.05: 0.036
  TD(0),       step 0.10: 0.054

value of (13, usable ace, dealer shows 2) under 'stop only at 20 or 21': exact -0.2772
estimated from games played by a coin-tossing policy, 100 repeats of each size
   games    plain average: mean, spread    weighted average: mean, spread
     100    -0.338, 0.326                  -0.335, 0.272
   1,000    -0.279, 0.106                  -0.279, 0.108
  10,000    -0.276, 0.035                  -0.275, 0.034
games whose weight is not zero: 14.2%; largest weight: 128; average weight: 1.001
```

- The walk's estimates approach 1/6 to 5/6, and the largest error falls from 0.333 after 10 episodes to 0.003 after 10,000.
- The learned blackjack policy's result approaches −0.0470, the value of the policy on which a learner that explores 10% of the time settles. That is just short of the exact optimum of −0.0466, which no policy can beat.
- The exact calculation for an exploring player names two states where it should stick and best play hits: 12 against a 3, and 16 against a 10.
- The average importance weight is close to 1. If it is not, the weights are wrong.

**Break it on purpose.** Turn off exploration: call `mc_control(1_000_000, rng, epsilon=0.0)` with a generator seeded 0. After the same million games the learned policy loses 0.100 per game, about the same as never risking a bust, and differs from best play in 63 of the 200 states. In 60 of these 63 states it tried the better action exactly once, and lost. An action whose first result was a loss looks worse than the alternative, is never chosen again, and so never gets the second sample that would have corrected the record. The amount of data is the same, and almost all of it went to confirming first impressions.

### Take it further

1. **Your turn.** A support system logs four conversations, each a sequence of stages and whether the customer's issue was resolved (1) or not (0): greeting → refund → resolved (1); greeting → refund → escalated (0); greeting → FAQ → resolved (1); greeting → refund → resolved (1). Estimate the value of the stages *greeting*, *refund* and *FAQ* by Monte Carlo, and say which estimate you trust least. *Answer: greeting 3/4, refund 2/3, FAQ 1/1. The FAQ estimate rests on a single episode, so its "100%" carries almost no information: one more unresolved FAQ conversation would halve it.*
2. Change `mc_control` to use a constant step size of 0.01 in place of the running average. Does it learn faster early on? What happens to the near-tie states? (It does not: up to 100,000 games the two are level. At a million the constant step is behind, with 0.052 lost per game against 0.048. Its averages rest on the last hundred results or so and never settle, so the near-ties go on flipping.)
3. Let ε shrink over time, for example ε = 1,000 / (1,000 + games played). Compare the learned policy's exact result after a million games. (It is worse: about 0.062 lost per game against 0.048 with a constant ε of 0.1, and some 33 states wrong against 6. After 50,000 games ε is below 0.02, and states that come up rarely are hardly explored any more. With 30,000 in place of 1,000 the loss is 0.051: now the averages still carry the results of the first games, in which nearly every action was random.)
4. Add **exploring starts**: begin each game from a random decision state with a random first action, then follow the greedy policy with no ε. This is possible only when you can set up any state, as in a simulator. (It is the best learner on this page: 0.068 lost per game after 10,000 games against 0.086, and 0.0469 after a million, with about two states wrong. Without ε there is no cost of exploring.)
5. Replace the Monte Carlo update in `mc_control` with a TD update, Q-learning: after each hit that does not go bust, move Q(state, hit) towards the larger of the two action values in the new state. After a stick or a bust, move the action's value towards the result. Compare the learning curves. (It learns faster: 0.074 lost per game after 10,000 games against 0.086, and 0.047 after a million. And four runs in five hit on 12 against a 3, which is right.)
6. Add the rule that a two-card 21 wins 1.5 units unless the dealer also has one. The state needs one more part. Which? (Whether the hand is still the first two cards. Against a dealer's 6, a two-card 21 is now worth 1.5 and a 21 from three cards 0.90, and one average for both would be wrong for each. Best play does not change: you stop on 21 either way.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
Monte Carlo prediction (values of states under a fixed policy)
    repeat: play an episode
            for each state visited:
                G = total reward from that state to the end
                V[state] = average of all G seen for it

Monte Carlo control (learn to act)
    Q[state, action] = 0 everywhere
    repeat: play an episode, choosing in each state
                a random action       with probability epsilon
                the action with highest Q      otherwise
            for each (state, action) that occurred:
                G = total reward that followed
                Q[state, action] = average of all G seen for the pair

TD(0), for comparison: after every step from s to s2 with reward r
    V[s] = V[s] + step * (r + V[s2] - V[s])

Off-policy evaluation
    weight of an episode = product over its decisions of
        P(target policy takes the action) / P(behaviour policy took it)
    value = sum(weight * G) / sum(weight)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Monte Carlo reinforcement learning: values from episodes, a policy for blackjack, and two extensions."""
from functools import lru_cache

import numpy as np

STATES = "ABCDE"
TRUE_VALUES = np.array([1, 2, 3, 4, 5]) / 6


def walk_episode(rng) -> tuple[list[int], float]:
    """A random walk from the middle state. Returns the states visited and the final reward."""
    s, visited = 2, []
    while 0 <= s <= 4:
        visited.append(s)
        s += 1 if rng.random() < 0.5 else -1
    return visited, 1.0 if s == 5 else 0.0

def mc_values(episodes: int, rng) -> np.ndarray:
    """Monte Carlo prediction: a state's value is the average return seen after visiting it."""
    total, count = np.zeros(5), np.zeros(5)
    for _ in range(episodes):
        visited, reward = walk_episode(rng)
        for s in set(visited):                    # count each state once per episode (first-visit)
            total[s] += reward
            count[s] += 1
    return total / np.maximum(count, 1)

def rms_after(method: str, alpha: float, episodes: int, runs: int, rng) -> float:
    """Average error of constant-step Monte Carlo or TD(0) on the walk, over many runs."""
    errors = []
    for _ in range(runs):
        v = np.full(5, 0.5)
        for _ in range(episodes):
            visited, reward = walk_episode(rng)
            if method == "mc":
                for s in visited:
                    v[s] += alpha * (reward - v[s])                 # move towards the final return
            else:
                for s, nxt in zip(visited, visited[1:] + [None]):
                    target = reward if nxt is None else v[nxt]      # move towards the next state's value
                    v[s] += alpha * (target - v[s])
        errors.append(np.sqrt(np.mean((v - TRUE_VALUES) ** 2)))
    return float(np.mean(errors))

CARD_PROB = {c: 1 / 13 for c in range(1, 10)} | {10: 4 / 13}      # ace = 1; ten, jack, queen, king = 10


def add_card(total: int, usable: bool, card: int) -> tuple[int, bool]:
    """Add a card to a hand. `usable` means the hand holds an ace currently counted as 11."""
    if card == 1 and total + 11 <= 21:
        return total + 11, True
    total += card
    if total > 21 and usable:
        return total - 10, False                                    # the ace falls back to 1
    return total, usable


def card_stream(rng):
    """An endless supply of cards from an infinite deck."""
    while True:
        yield from np.minimum(rng.integers(1, 14, 100_000), 10).tolist()


def uniform_stream(rng):
    """An endless supply of random numbers between 0 and 1."""
    while True:
        yield from rng.random(100_000).tolist()

@lru_cache(maxsize=None)
def dealer_outcomes(total: int, usable: bool) -> tuple:
    """Probabilities of the dealer's final total (22 stands for bust). The dealer draws until 17 or more."""
    if total > 21:
        return ((22, 1.0),)
    if total >= 17:
        return ((total, 1.0),)
    out: dict[int, float] = {}
    for card, p in CARD_PROB.items():
        for final, q in dealer_outcomes(*add_card(total, usable, card)):
            out[final] = out.get(final, 0.0) + p * q
    return tuple(out.items())


@lru_cache(maxsize=None)
def stick_value(total: int, dealer: int) -> float:
    """Expected result of stopping on `total` against the dealer's showing card."""
    start = add_card(0, False, dealer)
    return sum(p * (1 if final == 22 or final < total else 0 if final == total else -1)
               for final, p in dealer_outcomes(*start))


def exact_value(policy) -> float:
    """Expected result per game of a policy: policy(total, dealer, usable) returns True to hit."""
    @lru_cache(maxsize=None)
    def value(total: int, usable: bool, dealer: int) -> float:
        if total > 21:
            return -1.0
        if total >= 12 and not policy(total, dealer, usable):
            return stick_value(total, dealer)
        return sum(p * value(*add_card(total, usable, card), dealer) for card, p in CARD_PROB.items())
    return sum(p * value(0, False, d) for d, p in CARD_PROB.items())


@lru_cache(maxsize=None)
def best_value(total: int, usable: bool, dealer: int) -> float:
    """Value of a hand under the best possible play, by working backwards from the end."""
    if total > 21:
        return -1.0
    hit = sum(p * best_value(*add_card(total, usable, card), dealer) for card, p in CARD_PROB.items())
    return hit if total < 12 else max(hit, stick_value(total, dealer))


def best_hits(total: int, dealer: int, usable: bool) -> bool:
    hit = sum(p * best_value(*add_card(total, usable, card), dealer) for card, p in CARD_PROB.items())
    return hit > stick_value(total, dealer)


def state_value(total: int, usable: bool, dealer: int, policy) -> float:
    """Exact value of one hand under a policy."""
    if total > 21:
        return -1.0
    if not policy(total, dealer, usable):
        return stick_value(total, dealer)
    return sum(p * state_value(*add_card(total, usable, card), dealer, policy) for card, p in CARD_PROB.items())

def play(policy, draw, start=None) -> tuple[list, float]:
    """One game. Returns the (state, action) pairs where the player chose, and the result."""
    total, usable, dealer = start or (0, False, draw())
    while total < 12:                                               # below 12 a card cannot bust: always take it
        total, usable = add_card(total, usable, draw())
    steps = []
    while True:
        state = (total, dealer, usable)
        hit = policy(state)
        steps.append((state, hit))
        if not hit:
            break
        total, usable = add_card(total, usable, draw())
        if total > 21:
            return steps, -1.0
    d_total, d_usable = add_card(0, False, dealer)
    while d_total < 17:
        d_total, d_usable = add_card(d_total, d_usable, draw())
    return steps, 1.0 if d_total > 21 or d_total < total else 0.0 if d_total == total else -1.0

def mc_control(episodes: int, rng, epsilon: float = 0.1) -> dict:
    """Monte Carlo control: act greedily on the current estimates, explore a little, average the results."""
    q: dict = {}                                                    # (state, action) -> [total result, count]
    draw, uniform = card_stream(rng).__next__, uniform_stream(rng).__next__

    def average(state, action) -> float:
        t, n = q.get((state, action), (0.0, 0))
        return t / n if n else 0.0

    def policy(state) -> bool:
        u = uniform()
        if u < epsilon:
            return u < epsilon / 2                                  # explore: either action, equally likely
        return average(state, True) > average(state, False)        # exploit: the better action so far

    for _ in range(episodes):
        steps, result = play(policy, draw)
        for state, action in steps:
            cell = q.setdefault((state, action), [0.0, 0])
            cell[0] += result
            cell[1] += 1
    return {key: t / n for key, (t, n) in q.items()}

@lru_cache(maxsize=None)
def explorer_value(total: int, usable: bool, dealer: int, epsilon: float) -> float:
    """Exact value of a hand to the best player who must still pick at random a share `epsilon` of the time."""
    if total > 21:
        return -1.0
    hit = sum(p * explorer_value(*add_card(total, usable, card), dealer, epsilon) for card, p in CARD_PROB.items())
    if total < 12:
        return hit
    stick = stick_value(total, dealer)
    return (1 - epsilon) * max(hit, stick) + epsilon * (hit + stick) / 2


def explorer_gain(total: int, dealer: int, usable: bool, epsilon: float = 0.1) -> float:
    """How much better hitting is than sticking, for that player. This is what mc_control's averages converge to."""
    hit = sum(p * explorer_value(*add_card(total, usable, card), dealer, epsilon) for card, p in CARD_PROB.items())
    return hit - stick_value(total, dealer)

def off_policy(episodes: int, rng) -> tuple[np.ndarray, np.ndarray]:
    """Value of one state under a target policy, from games played by a different, random policy."""
    draw, uniform = card_stream(rng).__next__, uniform_stream(rng).__next__
    weights, results = np.zeros(episodes), np.zeros(episodes)
    for i in range(episodes):
        steps, result = play(lambda s: uniform() < 0.5, draw, start=(13, True, 2))     # behaviour: toss a coin
        w = 1.0
        for (total, _, _), hit in steps:
            target_would_hit = total < 20                           # target policy: stop only on 20 or 21
            w *= (1.0 if hit == target_would_hit else 0.0) / 0.5    # P(target takes this action) / P(behaviour did)
        weights[i], results[i] = w, result
    return weights, results


def main() -> None:
    rng = np.random.default_rng(0)

    print("state values of the five-state walk")
    print("episodes     A      B      C      D      E    largest error")
    for n in (10, 100, 1_000, 10_000):
        v = mc_values(n, rng)
        print(f"{n:>8,}  " + "  ".join(f"{x:.3f}" for x in v) + f"     {np.abs(v - TRUE_VALUES).max():.3f}")
    print("    exact  " + "  ".join(f"{x:.3f}" for x in TRUE_VALUES))

    print()
    policies = {
        "always stop at 12 or more (never risk going bust)": lambda t, d, u: False,
        "copy the dealer: stop at 17 or more": lambda t, d, u: t < 17,
        "stop only at 20 or 21": lambda t, d, u: t < 20,
        "best possible play, worked out exactly": best_hits,
    }
    print("expected result per game, computed exactly")
    for name, policy in policies.items():
        print(f"  {name:<52} {exact_value(policy):+.4f}")

    print()
    print("Monte Carlo control, learning only from games played")
    print("   games    result of learned policy    states where it differs from best play")
    for games in (1_000, 10_000, 100_000, 1_000_000):
        q = mc_control(games, rng)
        learned = lambda t, d, u: q.get(((t, d, u), True), 0.0) > q.get(((t, d, u), False), 0.0)
        states = [(t, d, u) for t in range(12, 22) for d in range(1, 11) for u in (False, True)]
        differ = sum(learned(*s) != best_hits(*s) for s in states)
        print(f"{games:>8,}    {exact_value(learned):+.4f}                     {differ:>3} of {len(states)}")
    print("states still different after 1,000,000 games (total, dealer shows, usable ace), and the cost of the mistake there:")
    for t, d, u in states:
        if learned(t, d, u) != best_hits(t, d, u):
            hit = sum(p * best_value(*add_card(t, u, card), d) for card, p in CARD_PROB.items())
            print(f"  {(t, d, u)}: {abs(hit - stick_value(t, d)):.3f}")
    print("the same question answered exactly, for the best player who must explore 10% of the time:")
    for s in states:
        if (explorer_gain(*s) > 0) != best_hits(*s):
            print(f"  {s}: this player should {'hit' if explorer_gain(*s) > 0 else 'stick'} (better by {abs(explorer_gain(*s)):.3f}); best play is the opposite")
    print(f"  that player's choices, played with no exploring, score {exact_value(lambda t, d, u: explorer_gain(t, d, u) > 0):+.4f}")

    print()
    print("learned policy without a usable ace (H = hit, S = stick); rows are the player's total")
    print("dealer shows:  A 2 3 4 5 6 7 8 9 10")
    for t in range(18, 11, -1):
        print(f"          {t}:  " + " ".join("H" if learned(t, d, False) else "S" for d in range(1, 11)))

    print()
    print("walk values after 100 episodes, average error over 200 runs")
    print(f"  Monte Carlo, step 0.02: {rms_after('mc', 0.02, 100, 200, rng):.3f}")
    print(f"  Monte Carlo, step 0.04: {rms_after('mc', 0.04, 100, 200, rng):.3f}")
    print(f"  TD(0),       step 0.05: {rms_after('td', 0.05, 100, 200, rng):.3f}")
    print(f"  TD(0),       step 0.10: {rms_after('td', 0.10, 100, 200, rng):.3f}")

    print()
    target_value = state_value(13, True, 2, lambda t, d, u: t < 20)
    print(f"value of (13, usable ace, dealer shows 2) under 'stop only at 20 or 21': exact {target_value:+.4f}")
    print("estimated from games played by a coin-tossing policy, 100 repeats of each size")
    print("   games    plain average: mean, spread    weighted average: mean, spread")
    w, g = off_policy(1_000_000, rng)
    for n in (100, 1_000, 10_000):
        ws, gs = w[:100 * n].reshape(100, n), g[:100 * n].reshape(100, n)
        ordinary = (ws * gs).mean(axis=1)
        weighted = (ws * gs).sum(axis=1) / ws.sum(axis=1)
        print(f"{n:>8,}    {ordinary.mean():+.3f}, {ordinary.std():.3f}                  {weighted.mean():+.3f}, {weighted.std():.3f}")
    print(f"games whose weight is not zero: {np.mean(w > 0):.1%}; largest weight: {w.max():.0f}; average weight: {w.mean():.3f}")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Game-playing systems.** TD-Gammon learned backgammon to world-class level by self-play in the early 1990s. AlphaZero and its descendants train their value networks on the final results of self-play games.
- **Fine-tuning language models.** Reinforcement learning from human feedback, and training on tasks a program can check, both score a complete reply and learn from that single end-of-episode number.
- **Robotics.** Policies are trained in simulation over millions of episodes with policy-gradient methods that use Monte Carlo returns, mixed with bootstrapped estimates to cut the variance.
- **Recommendation and advertising.** Whether a new policy would have done better is estimated from logs of the old one by importance weighting, under the name off-policy evaluation.
- **Operations.** Inventory, pricing and scheduling rules are evaluated by running them through a simulator many times and averaging, which is Monte Carlo prediction under another name.

### The papers

{% include paper.html id="sutton-1988" %}

{% include paper.html id="sutton-barto-2018" %}

## Limits

- **Slow.** A million games to learn 200 states. The noise in a single return is large, and each episode yields one sample per state visited.
- **Needs episodes that end.** No return exists until the episode is over.
- **A table does not scale.** With more than a few thousand states, most are never visited. Real systems replace the table with a function, usually a neural network, that generalises between similar states, and that brings its own instabilities.
- **Exploration is crude.** Random actions with probability ε explore poorly when a reward needs a long, specific sequence of actions to reach.
- **Credit is spread evenly.** Every action in an episode is credited with the whole return, whether or not it mattered. Sorting out which action deserved the credit takes many episodes.

## Check yourself

<details class="check">
<summary>What is the value of a state, and how does Monte Carlo estimate it?</summary>
<p>The expected total reward from that state to the end of the episode. Monte Carlo runs many episodes and averages the returns that actually followed each visit to the state.</p>
</details>

<details class="check">
<summary>Why learn action values Q(state, action) and not state values, when the goal is to choose actions?</summary>
<p>Choosing from state values requires knowing which state each action leads to, with what probabilities: a model. Action values store the expected return of each action directly, so the best action is the one with the highest value and no model is needed.</p>
</details>

<details class="check">
<summary>Three episodes passed through state S and the returns that followed were 1, 0 and 1. A fourth gives 0. Using the running-mean update, what is the estimate before and after?</summary>
<p>Before: 2/3 ≈ 0.667. After: 0.667 + (1/4)(0 − 0.667) = 0.5, which is the average of 1, 0, 1, 0.</p>
</details>

<details class="check">
<summary>After a million games the learned blackjack policy still differed from best play in three states. Why those, and does it matter?</summary>
<p>For two reasons. Two of them are states where the two actions are worth almost the same, so the difference between their averages is smaller than the sampling noise and takes far more games to resolve. The third, 12 against a dealer's 3, has the cost of exploring behind it: the learner's averages come from games in which it kept choosing at random a tenth of the time, and for such a player sticking really is slightly better there. More games will not change that one. Either way the mistakes cost almost nothing: 0.0470 against 0.0466 per game.</p>
</details>

<details class="check">
<summary>What does TD use as its target in place of the final return, and what does it gain and lose?</summary>
<p>The reward received plus the current estimate of the next state's value. It gains lower variance and the ability to learn before the episode ends. It loses unbiasedness while the estimates are wrong, and it relies on the state being a complete summary of the situation.</p>
</details>

<details class="check">
<summary>A behaviour policy chooses between two actions with a coin toss. The target policy is deterministic. What weight does a five-decision episode get?</summary>
<p>If every action matches what the target policy would do: (1 / 0.5)⁵ = 32. If any action differs: 0. Only one episode in 32 matches, which is why the variance grows so quickly with episode length.</p>
</details>
