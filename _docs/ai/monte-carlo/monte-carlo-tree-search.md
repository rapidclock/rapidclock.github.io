---
title: "Monte Carlo Tree Search"
description: "When a game is too big to search and nobody can write a function that judges a position, play random games and count. Monte Carlo tree search decides which moves deserve the next random game, and grows a tree that converges on best play. Build it, catch plain sampling walking into a trap, and follow the idea to AlphaGo and beyond."
level: Intermediate
time: 30 min
math: true
prereqs:
  - /ai/search/game-trees/
  - /ai/monte-carlo/estimating-by-sampling/
  - /ai/monte-carlo/error-and-sample-size/
next:
  - /ai/monte-carlo/reinforcement-learning/
papers:
  - coulom-2006
  - kocsis-2006
  - silver-2016
  - silver-2018
---

## The problem

[Game Trees](/ai/search/game-trees/) ended with two ways to choose a move, and a wall.

**Minimax** looks at every reply to every move, to the end of the game. It is exact, and for anything larger than a toy the tree is too big. **Alpha-beta with an evaluation function** searches a few moves deep and then *scores* the position with a hand-written formula. That needs someone to write the formula. For chess, people did. For Go, with 250 legal moves a turn and positions that experts judge by feel, nobody could.

There is a third way to judge a position, which needs neither a complete search nor any knowledge of the game: **play it out**. From the position, let both sides make random legal moves until the game ends, and note who won. Do it a thousand times. A position from which random play wins 70% of the time is probably better than one from which it wins 40%. That is a Monte Carlo estimate of the position's worth, of exactly the kind this section began with.

But a budget of random games has to be divided among the candidate moves, and how you divide it turns out to matter a great deal.

So the question for this page: **given a limited number of random play-outs, which moves should get them, and how do you turn the results into a choice you can trust?**

## Building the idea

### Step 1: The simple way, and its trap

The simplest scheme: for each legal move, play the same number of random games, and choose the move with the best average result. Call it **flat Monte Carlo**.

Use tic-tac-toe, where {% include term.html t="minimax" %} can check every answer. Number the squares 0 to 8, left to right and top to bottom. Here is a position with O to move.

```text
 O | X | .        0 | 1 | 2
---+---+---      ---+---+---
 . | X | .        3 | 4 | 5
---+---+---      ---+---+---
 . | . | .        6 | 7 | 8
```

Any child sees it. X has two in the middle column and will complete it at square 7. O must block.

```text
true value of each move for O (0 = draw, -1 = loss): {2: -1, 3: -1, 5: -1, 6: -1, 7: 0, 8: -1}
flat Monte Carlo, 10,000 play-outs per move:         {2: -0.67, 3: -0.41, 5: -0.67, 6: -0.26, 7: -0.37, 8: -0.73} -> plays 6
```

Minimax agrees: square 7 draws and every other move loses. Flat Monte Carlo, with ten thousand random games behind each move, confidently plays **square 6**, and loses.

This is not bad luck or too few samples. More play-outs would only sharpen the same wrong numbers. Flat Monte Carlo estimates how a move fares when *both sides play at random afterwards*. After O plays square 6, a random X finds the winning reply only one time in five, and when it misses, O's two corners threaten the left column. The method measures the wrong thing: the average over all replies, where the game is decided by the *best* reply.

There is a second, lesser fault. Square 8 scored −0.73 and received exactly as many play-outs as the leading moves. Most of the budget was spent measuring moves that were never contenders.

### Step 2: Which slot machine?

Take the second fault first, in its purest form. You face several slot machines. Each pays out with its own unknown probability. You have a fixed number of pulls and want to win as much as possible. This is the **multi-armed bandit** problem.

Every pull has two purposes that conflict. Pulling the machine that has paid best so far **exploits** what you know. Pulling another **explores**: it may be better than its few results suggest. Only exploit, and an unlucky start on the best machine means you never return to it. Only explore, and you throw away pulls on machines you know are poor.

A rule called **UCB1** settles it with one formula. For each machine compute

$$\text{score} = \underbrace{\frac{\text{wins}}{\text{pulls}}}_{\text{how good it looks}} + \underbrace{c\,\sqrt{\frac{\ln(\text{total pulls})}{\text{pulls of this machine}}}}_{\text{how unsure you are}}$$

and pull the machine with the highest score. The first term is the observed win rate. The second is a bonus for uncertainty: large for a machine tried few times, shrinking as it is tried more. It has the shape of the standard error from [How Wrong Is the Estimate](/ai/monte-carlo/error-and-sample-size/), one over the square root of the sample size. The score is an optimistic estimate, roughly the top of a confidence interval, which gives the rule its name: **upper confidence bound**.

A machine that has never been pulled has no score, because the formula would divide by zero. So pull every machine once before applying the rule.

Work one case by hand, with c = 1.4. After 17 pulls:

| machine | wins / pulls | win rate | bonus | score |
| --- | --- | --- | --- | --- |
| A | 6 / 10 | 0.60 | 1.4 × √(2.83/10) = 0.75 | 1.35 |
| B | 3 / 5 | 0.60 | 1.4 × √(2.83/5) = 1.05 | 1.65 |
| C | 1 / 2 | 0.50 | 1.4 × √(2.83/2) = 1.67 | 2.17 |

Pull C. Its record is the worst, and it has been tried only twice, so it might easily be the best. If it keeps losing, its win rate falls and its bonus shrinks, and it will be left alone. A machine is abandoned only after enough evidence, and the amount of evidence demanded grows slowly (through the logarithm) so that no machine is ever written off for good.

```text
three slot machines with win rates 0.4, 0.5, 0.6; pulls given to each
     100 pulls: [24, 36, 40]
   1,000 pulls: [178, 200, 622]
  10,000 pulls: [449, 671, 8880]
```

With true win rates of 0.4, 0.5 and 0.6, the rule starts by spreading its pulls and ends by giving 89% of 10,000 pulls to the best machine. The poor machines keep receiving an occasional check.

### Step 3: A bandit at every position

Now the first and deeper fault: judging a move by random replies instead of best replies.

The fix is to notice that the opponent faces the same problem one level down. After O's move, X must choose a reply, and X's choice is a bandit problem too. So is O's choice after that. Put a bandit at *every* position, each using UCB1 to allocate the simulations that pass through it. This is **UCT**, upper confidence bounds applied to trees, published by Kocsis and Szepesvári in 2006. It is the standard form of **Monte Carlo tree search** (MCTS).

The search keeps a tree of the positions it has visited, each storing two numbers: how many simulations have passed through it, and their total reward. The tree starts as the current position alone. Each simulation has four phases.

1. **Select.** Start at the root. At each position, move to the child with the highest UCB1 score. Continue until reaching a position that has a move not yet tried.
2. **Expand.** Try one such move, and add the resulting position to the tree.
3. **Simulate.** From the new position, play random moves to the end of the game. This is the **play-out**, or rollout.
4. **Back up.** Walk back to the root. At every position on the path, add one to its visit count and add the result to its total, scored from the point of view of the player who moved into that position.

That last clause does the work. At O's positions, the search favours moves that have turned out well for O. At X's positions, it favours moves that have turned out well for X. So when the search considers O's corner move, the simulations passing through it soon concentrate on X's winning reply, because at that position X's bandit learns that completing the column always wins. The corner's average collapses, and O's bandit at the root turns away from it.

```text
tree search, 6,000 simulations, visits per move:     {2: 112, 3: 145, 5: 124, 6: 150, 7: 5362, 8: 107} -> plays 7
tree search's value for each move (0.5 = draw):      {2: 0.12, 3: 0.17, 5: 0.14, 6: 0.17, 7: 0.46, 8: 0.11}
```

Of 6,000 simulations, 5,362 went to square 7, the only move that does not lose. Its value is 0.46, close to the 0.5 of a draw. (The scale has changed. Flat Monte Carlo scored a game −1, 0 or +1. The tree scores it 0, 0.5 or 1, the range the bandit rule's constant is sized for. A flat score of s is a tree score of (s + 1)/2.) The five losing moves got about 130 simulations each, enough to establish that they lose, and no more.

As simulations accumulate, the tree deepens along the lines that matter, each bandit's favoured child approaches its best child, and the averages at the root approach the minimax values. **The random play-outs are only the evaluation at the frontier of the tree. The tree itself is what makes the answer right.**

When the budget is spent, play the root move with the **most visits**. Visit counts are more stable than averages: a move's high average might rest on a handful of lucky play-outs, and a high visit count cannot.

### Step 4: Does it play well?

Test both methods on 150 different positions in which some moves are better than others, against minimax's verdict.

```text
share of 150 positions where the chosen move is a best move
simulations   flat Monte Carlo   tree search
         30                71%           76%
        100                77%           84%
        300                85%           93%
      1,000                87%           99%
flat Monte Carlo  against a perfect player, 40 games: 0 wins, 32 draws, 8 losses
tree search       against a perfect player, 40 games: 0 wins, 40 draws, 0 losses
```

At every budget the tree search picks a best move more often, and the gap widens: with 1,000 simulations it is right in 99% of positions, against 87%. The errors that flat Monte Carlo still makes at 1,000 are not noise that more samples would cure: with endless play-outs it would be right in 86%. They are the positions, like the one above, where the answer depends on the opponent's best reply.

Then play whole games against a perfect opponent, which with best play should always be drawn. Flat Monte Carlo loses 8 games of 40. Tree search draws all 40. It is not perfect either: over 4,000 such games it lost 95, about one in 40.

### Step 5: The exploration constant

The constant c in the UCB1 score sets the balance between exploiting and exploring.

```text
exploration constant, 300 simulations: share of best moves over the 150 positions, average of 5 passes (worst and best pass)
  c = 0.0: 79%   (75% to 82%)
  c = 0.3: 95%   (93% to 96%)
  c = 0.7: 95%   (91% to 98%)
  c = 1.4: 92%   (90% to 95%)
  c = 5.0: 89%   (87% to 90%)
```

Each row is the average of five passes over the 150 positions, with the worst and best pass beside it. The spread within a row is the lesson before the lesson: one pass is only good to about three points either way, which is why the same setting, c = 1.4 with 300 simulations, scored 93% in the previous table and averages 92% here. Compare settings by their averages, not by one run of each.

With c = 0 there is no exploration bonus: a move whose first play-out happened to be lost is never tried again while another has a better average. The search is wrong in a fifth of the positions, and with 1,000 simulations it does no better. With c = 5 it explores so much that it is close to flat sampling. The value from the theory for rewards between 0 and 1 is √2 ≈ 1.4. On this small game a somewhat smaller value does slightly better, 95% against 92%, which is typical: c is tuned by experiment for each application.

Two things about c and the score carry over to problems that are not two-player games. First, c is sized for results between 0 and 1, and the search looks for the highest. If your results are costs in thousands, turn them round so that cheap is high, and rescale them to that range, or scale c with them, or the bonus will be invisible beside the average. Second, in a one-player problem, such as planning a sequence of actions, there is no opponent and no change of viewpoint: every node on the path adds the same result.

### Step 6: From random play-outs to AlphaZero

MCTS transformed computer Go within a few years. Before 2006, programs played like weak amateurs. By 2012, MCTS programs whose play-outs followed hand-tuned patterns instead of uniformly random moves were strong amateurs, on ordinary hardware, with no evaluation function. Two weaknesses remained: random play-outs are a noisy and biased judge of a position, and UCB1 must try every move at a position before it can prefer any.

**AlphaGo** (2016) attacked both with neural networks. A *policy network* predicts which moves a strong player would consider, and the search multiplies the exploration bonus by that prediction, so that it tries promising moves first and may never try absurd ones. A *value network* estimates the winner directly from a position. AlphaGo averaged that estimate with the result of a fast play-out.

**AlphaGo Zero** (2017) removed the play-outs and the human games altogether, and **AlphaZero** (2018) showed the same design mastering chess and shogi as well as Go. When the search reaches a new position it asks one network for a value and for move probabilities, backs the value up, and continues. Its score for a move is the average value plus c × the network's probability for the move × √(parent visits) / (1 + the move's visits). The tree search is this page's select, expand and back up, with phase 3 replaced by a network call. The network in turn is trained on the search's own results from games against itself. It reached superhuman strength at Go, chess and shogi, given only the rules.

So the name now covers two things. In the 2006 sense, Monte Carlo tree search means a tree built from random play-outs. In the modern sense it means the tree-building scheme, selection by confidence bounds and backup of averages, with any evaluator at the leaves. The most famous "Monte Carlo" tree searches no longer contain any random simulation.

The same search has since been pointed at problems that are not games. **MuZero** learns the rules as well, and searches inside its learned model. **AlphaTensor** and **AlphaDev** searched for faster matrix multiplication and sorting routines, treating the construction of an algorithm as a single-player game. And research systems run tree search over a [language model's](/ai/frontier/reasoning-models/) partial reasoning or partial programs: the model proposes next steps, as the policy does, and scores partial solutions, as the value does.

### Step 7: When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- sequential decisions with a simulator: you can try a move and see what follows
- large branching factors, where full-width search is hopeless
- no good hand-written evaluation function
- an "anytime" answer is useful: stop whenever time runs out and take the best so far
- a learned policy and value are available to guide and evaluate

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- small problems that exact search can solve
- "needle" tactics: one precise line wins and every near miss loses, which sampling takes long to find
- no simulator, or one too slow to run thousands of times per decision
- long games with uninformative random play, unless a learned value replaces the play-outs
- hidden information or simultaneous moves, which need substantial extensions

</div>
</div>

## What people get wrong

- **"MCTS judges a move by the win rate of random games."** That is flat Monte Carlo, and it walks into traps. MCTS judges a move by the results of simulations that follow the *tree's* choices as deep as the tree goes, and are random only beyond it.
- **"The move with the highest win rate is played."** The move with the most visits is played. They usually coincide, and when they differ the visit count is the one resting on more evidence.
- **"More exploration is safer."** Too much exploration spreads simulations evenly and returns to flat sampling. The bonus has to shrink as evidence accumulates.
- **"MCTS computes the minimax value."** It converges to it as simulations go to infinity. With a finite budget it can miss a refutation that lies down a line it has barely sampled.
- **"AlphaZero is MCTS with random rollouts plus a neural network."** AlphaZero has no rollouts. A network evaluates each new position, and the search contains no random play at all.
- **"The exploration term comes with a guarantee."** For slot machines whose win rates stand still it does: it is the upper end of a confidence interval, and there is a proof that the pulls wasted on inferior options grow only logarithmically. Inside a tree the averages drift while the replies below them improve, and that proof does not cover them. There the term is a well-tried rule, and c is tuned by experiment.

## Try it yourself

{% include viz.html type="mcts-tree" %}

The board shows the position at the root. In each empty square, the top number is how many simulations that move has received, and the lower one its average result for the player to move. Green squares are best moves and red squares lose, according to exact search, which the algorithm does not see.

1. Press **One simulation** a few times and play the frames. Follow the row of small boards: the path chosen, the position added, and the random finish.
2. Press **2,000 simulations**. Where did the simulations go? Compare the count on square 7 with the others. (It got about 1,400 of the 2,000, and no other move more than 150.)
3. Switch **Method** to **Flat** and run 2,000. Which move would it play? Look at square 6's average and square 7's. (It would play square 6, which has 36% against 32%, and lose.)
4. Back on tree search, set the **Exploration constant** to 0, type 2 into **Seed**, press **Start over** and run 2,000 simulations. Square 3 gets 1,995 of them and loses almost every time, because each other move lost its only play-out and is never tried again. About half of all seeds end on a losing move like this (7, 14 and 19 do). Then set the constant to 3. With 2,000 simulations the search now finds square 7 with every seed. With 100 it mostly does not: so much exploration spreads them almost evenly.
5. Set the constant back to 1.4 and choose the position **X to move: three moves win**. Run flat sampling and tree search for 2,000 each. Flat sampling prefers the centre. What does exact search say about the centre? (It only draws, so its square is neither green nor red. Tree search ends on square 8, which wins.)

## Build it by hand

**What you will have at the end.** Tic-tac-toe with an exact minimax solver, a random play-out, flat Monte Carlo, the UCB1 rule on slot machines, and a complete UCT search, tested position by position and in games against a perfect player.

**Before you start.** Minimax from [Game Trees](/ai/search/game-trees/), and the standard error of an average from [How Wrong Is the Estimate](/ai/monte-carlo/error-and-sample-size/).

### Build 1: The game and the truth

```python
import functools
import math

import numpy as np

LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]


def winner(board: tuple) -> int:
    """+1 if X has three in a row, -1 if O has, 0 otherwise. Squares hold +1 (X), -1 (O) or 0 (empty)."""
    for i, j, k in LINES:
        if board[i] and board[i] == board[j] == board[k]:
            return board[i]
    return 0


def moves(board: tuple) -> list[int]:
    return [] if winner(board) else [i for i in range(9) if board[i] == 0]


def play(board: tuple, move: int, player: int) -> tuple:
    return board[:move] + (player,) + board[move + 1 :]


@functools.lru_cache(maxsize=None)
def minimax(board: tuple, player: int) -> int:
    """The game's true value with best play by both sides, from X's point of view. The reference answer."""
    options = moves(board)
    if not options:
        return winner(board)
    values = [minimax(play(board, m, player), -player) for m in options]
    return max(values) if player == 1 else min(values)
```

A board is a tuple of nine numbers, so that it can be used as a dictionary key. `lru_cache` remembers the value of every position `minimax` has solved, which makes solving all of tic-tac-toe instant.

### Build 2: Play-outs and flat Monte Carlo

```python
def playout(board: tuple, player: int, rng) -> int:
    """Finish the game with uniformly random moves. Returns the result from X's point of view."""
    while True:
        options = moves(board)
        if not options:
            return winner(board)
        board = play(board, options[int(rng.random() * len(options))], player)
        player = -player
```

```python
def flat_monte_carlo(board: tuple, player: int, playouts: int, rng) -> dict[int, float]:
    """Share the play-outs equally among the legal moves. Returns each move's average result for the mover."""
    options = moves(board)
    each = max(1, playouts // len(options))
    return {m: player * sum(playout(play(board, m, player), -player, rng) for _ in range(each)) / each for m in options}
```

Multiplying by `player` turns a result from X's point of view into one from the mover's.

### Build 3: UCB1

```python
def ucb_bandit(rates: list[float], pulls: int, c: float, rng) -> list[int]:
    """Play slot machines with unknown win rates, always choosing the one with the highest upper confidence bound."""
    counts, wins = [0] * len(rates), [0.0] * len(rates)
    for t in range(pulls):
        if t < len(rates):
            arm = t                                                    # try each machine once
        else:
            arm = max(range(len(rates)), key=lambda a: wins[a] / counts[a] + c * math.sqrt(math.log(t) / counts[a]))
        counts[arm] += 1
        wins[arm] += rng.random() < rates[arm]
    return counts
```

### Build 4: The tree search

```python
class Node:
    """One position in the search tree, with the statistics of every simulation that passed through it."""

    def __init__(self, board: tuple, player: int, parent=None):
        self.board, self.player, self.parent = board, player, parent   # player: whose turn it is here
        self.children: dict[int, Node] = {}
        self.untried = moves(board)
        self.visits, self.total = 0, 0.0                               # total: reward for the player who moved INTO this node
```

```python
def mcts(board: tuple, player: int, simulations: int, rng, c: float = 1.4) -> Node:
    """UCT: select by upper confidence bound, expand one node, play out at random, back the result up."""
    root = Node(board, player)
    for _ in range(simulations):
        node = root
        while not node.untried and node.children:                      # 1. select
            log_n = math.log(node.visits)
            node = max(node.children.values(), key=lambda ch: ch.total / ch.visits + c * math.sqrt(log_n / ch.visits))
        if node.untried:                                               # 2. expand
            move = node.untried.pop(int(rng.random() * len(node.untried)))
            child = Node(play(node.board, move, node.player), -node.player, node)
            node.children[move] = child
            node = child
        result = playout(node.board, node.player, rng)                 # 3. simulate
        while node is not None:                                        # 4. back up
            node.visits += 1
            node.total += 0.5 + 0.5 * result * -node.player            # 1 for a win, 0.5 a draw, 0 a loss, for the mover
            node = node.parent
    return root


def best_move(root: Node) -> int:
    """The most visited move: more robust than the highest average."""
    return max(root.children, key=lambda m: root.children[m].visits)
```

The `while` condition in the select phase stops at a node that still has an untried move, or at a finished game. In the back-up, `-node.player` is the player who made the move leading into the node, and the result is converted to that player's reward: 1 for a win, 0.5 for a draw, 0 for a loss. Storing each node's total from its mover's point of view is what lets every level of the tree simply maximise.

### Build 5: Test it

```python
rng = np.random.default_rng(0)

trap = (-1, 1, 0, 0, 1, 0, 0, 0, 0)                                # O top-left; X top-middle and centre; O to move
truth = {m: -minimax(play(trap, m, -1), 1) for m in moves(trap)}   # from O's point of view
print("true value of each move for O (0 = draw, -1 = loss):", truth)
flat = flat_monte_carlo(trap, -1, 60_000, rng)
print("flat Monte Carlo, 10,000 play-outs per move:        ", {m: round(v, 2) for m, v in flat.items()}, "-> plays", max(flat, key=flat.get))
root = mcts(trap, -1, 6_000, rng)
print("tree search, 6,000 simulations, visits per move:    ", {m: root.children[m].visits for m in sorted(root.children)}, "-> plays", best_move(root))
print("tree search's value for each move (0.5 = draw):     ", {m: round(root.children[m].total / root.children[m].visits, 2) for m in sorted(root.children)})
```

```python
print("\nthree slot machines with win rates 0.4, 0.5, 0.6; pulls given to each")
for pulls in (100, 1_000, 10_000):
    print(f"  {pulls:6,d} pulls: {ucb_bandit([0.4, 0.5, 0.6], pulls, 1.4, rng)}")
```

```python
positions, seen = [], set()
while len(positions) < 150:                                        # random positions where the choice matters
    board, player = (0,) * 9, 1
    for _ in range(int(rng.integers(1, 6))):
        if moves(board):
            board, player = play(board, int(rng.choice(moves(board))), player), -player
    values = [player * minimax(play(board, m, player), -player) for m in moves(board)]
    if len(set(values)) > 1 and board not in seen:
        seen.add(board)
        positions.append((board, player, values))
print("\nshare of 150 positions where the chosen move is a best move")
print("simulations   flat Monte Carlo   tree search")
for simulations in (30, 100, 300, 1_000):
    good_flat = good_tree = 0
    for board, player, values in positions:
        options = moves(board)
        flat = flat_monte_carlo(board, player, simulations, rng)
        good_flat += values[options.index(max(flat, key=flat.get))] == max(values)
        good_tree += values[options.index(best_move(mcts(board, player, simulations, rng)))] == max(values)
    print(f"{simulations:11,d}   {good_flat / 150:16.0%}   {good_tree / 150:11.0%}")
```

```python
def game(x_player, o_player) -> int:
    board, player = (0,) * 9, 1
    while moves(board):
        board, player = play(board, (x_player if player == 1 else o_player)(board, player), player), -player
    return winner(board)

def perfect(board, player):
    options = moves(board)
    values = [player * minimax(play(board, m, player), -player) for m in options]
    return options[int(rng.choice([i for i, v in enumerate(values) if v == max(values)]))]

def searcher(board, player):
    return best_move(mcts(board, player, 1_000, rng))

def sampler(board, player):
    flat = flat_monte_carlo(board, player, 1_000, rng)
    return max(flat, key=flat.get)

for name, agent in (("flat Monte Carlo", sampler), ("tree search", searcher)):
    results = [game(agent, perfect) for _ in range(20)] + [-game(perfect, agent) for _ in range(20)]
    print(f"{name:17s} against a perfect player, 40 games: {results.count(1)} wins, {results.count(0)} draws, {results.count(-1)} losses")
```

```python
print("\nexploration constant, 300 simulations: share of best moves over the 150 positions, average of 5 passes (worst and best pass)")
for c in (0.0, 0.3, 0.7, 1.4, 5.0):
    passes = [sum(values[moves(board).index(best_move(mcts(board, player, 300, rng, c)))] == max(values) for board, player, values in positions) / 150 for _ in range(5)]
    print(f"  c = {c:3.1f}: {np.mean(passes):.0%}   ({min(passes):.0%} to {max(passes):.0%})")
```

### Check it

Run the complete program. It prints:

```text
true value of each move for O (0 = draw, -1 = loss): {2: -1, 3: -1, 5: -1, 6: -1, 7: 0, 8: -1}
flat Monte Carlo, 10,000 play-outs per move:         {2: -0.67, 3: -0.41, 5: -0.67, 6: -0.26, 7: -0.37, 8: -0.73} -> plays 6
tree search, 6,000 simulations, visits per move:     {2: 112, 3: 145, 5: 124, 6: 150, 7: 5362, 8: 107} -> plays 7
tree search's value for each move (0.5 = draw):      {2: 0.12, 3: 0.17, 5: 0.14, 6: 0.17, 7: 0.46, 8: 0.11}

three slot machines with win rates 0.4, 0.5, 0.6; pulls given to each
     100 pulls: [24, 36, 40]
   1,000 pulls: [178, 200, 622]
  10,000 pulls: [449, 671, 8880]

share of 150 positions where the chosen move is a best move
simulations   flat Monte Carlo   tree search
         30                71%           76%
        100                77%           84%
        300                85%           93%
      1,000                87%           99%
flat Monte Carlo  against a perfect player, 40 games: 0 wins, 32 draws, 8 losses
tree search       against a perfect player, 40 games: 0 wins, 40 draws, 0 losses

exploration constant, 300 simulations: share of best moves over the 150 positions, average of 5 passes (worst and best pass)
  c = 0.0: 79%   (75% to 82%)
  c = 0.3: 95%   (93% to 96%)
  c = 0.7: 95%   (91% to 98%)
  c = 1.4: 92%   (90% to 95%)
  c = 5.0: 89%   (87% to 90%)
```

- Flat Monte Carlo prefers square 6, which loses, and tree search puts about nine tenths of its simulations on square 7.
- The share of best moves rises with the budget for both methods, and tree search is ahead at each budget.
- Tree search loses none of these 40 games. With another seed you may see a loss or two, always as the second player. With 3,000 simulations a move it lost none of 4,000.

**Break it on purpose.** In `mcts`, back the result up from the wrong point of view: change `result * -node.player` to `result * node.player`. Now every position credits a result to the player about to move instead of the player who chose to come here, so each level steers towards what is good for its opponent. On the trap position, 4,065 of 6,000 simulations go to square 8, which flat sampling rated the worst move on the board, with a reported value of 0.98, and the search plays it. Square 7, the only move that draws, gets 120. Sign errors in the back-up are the classic MCTS bug, and the program still runs and still concentrates its visits confidently. So test the search, and not only where the answers are known: let it play a hundred games against a player who moves at random. This version loses about 92 of them. The correct one loses none.

### Take it further

1. **Your turn.** A build system must choose which of two flaky test shards to re-run first, to find a failure as fast as possible. Shard 3 has failed 2 of the 4 times it was re-run, and shard 5 has failed 20 of 60. With c = 1.4 and 64 re-runs in total so far, which does UCB1 pick, and why is that reasonable? *Answer: shard 3 scores 0.50 + 1.4 × √(ln 64 / 4) = 0.50 + 1.43 = 1.93. Shard 5 scores 0.33 + 1.4 × √(ln 64 / 60) = 0.33 + 0.37 = 0.70. It picks shard 3: its failure rate looks higher and rests on only four trials, so it is both promising and uncertain.*
2. Replace the random play-out with a slightly smarter one: take an immediate win if there is one, otherwise block an immediate loss, otherwise move at random. How does the share of best moves at 100 simulations change? (It rises from about 85% to about 95%, averaged over many sets of positions.)
3. Replace the play-out entirely with the exact minimax value of the new position, as a stand-in for a perfect value network. How many simulations does the search then need on the 150 positions? (About 30 for the 93% that took 300 with random play-outs.)
4. Add a prior, in the style of AlphaZero: give each move a probability, and multiply its exploration bonus by that probability. Try a prior that favours the centre and corners. (With weights of 4 for the centre, 2 for a corner and 1 for an edge, divided by their sum, the share at 100 simulations rises from about 85% to 89%. Not all of that is the prior's merit. Probabilities add up to 1, so they also shrink the bonus. A prior that treats every move alike already reaches 86%.)
5. Apply the same `mcts` to Connect Four on a 6 by 7 board, where minimax is no longer instant. Only `winner`, `moves` and `play` need to change. (In 200 games with 1,000 simulations a move on each side, tree search won 133 against flat Monte Carlo, lost 62 and drew 5.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
tree = { root position }
repeat for each simulation:
    node = root
    while node has no untried move and is not a finished game:      # select
        node = child with the highest
               average reward + c * sqrt(ln(node visits) / child visits)
    if node has an untried move:                                    # expand
        node = new child for that move
    result = play random moves from node to the end                 # simulate
    for each node on the path back to the root:                     # back up
        visits += 1
        total  += result, from the point of view of the player who moved into it

play the root move with the most visits

AlphaZero: replace "simulate" with a value network, and weight
           the exploration bonus by a policy network's probability
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Monte Carlo tree search: decide where to spend random play-outs, and grow a search tree from the results."""
import functools
import math

import numpy as np

LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]


def winner(board: tuple) -> int:
    """+1 if X has three in a row, -1 if O has, 0 otherwise. Squares hold +1 (X), -1 (O) or 0 (empty)."""
    for i, j, k in LINES:
        if board[i] and board[i] == board[j] == board[k]:
            return board[i]
    return 0


def moves(board: tuple) -> list[int]:
    return [] if winner(board) else [i for i in range(9) if board[i] == 0]


def play(board: tuple, move: int, player: int) -> tuple:
    return board[:move] + (player,) + board[move + 1 :]


@functools.lru_cache(maxsize=None)
def minimax(board: tuple, player: int) -> int:
    """The game's true value with best play by both sides, from X's point of view. The reference answer."""
    options = moves(board)
    if not options:
        return winner(board)
    values = [minimax(play(board, m, player), -player) for m in options]
    return max(values) if player == 1 else min(values)


def playout(board: tuple, player: int, rng) -> int:
    """Finish the game with uniformly random moves. Returns the result from X's point of view."""
    while True:
        options = moves(board)
        if not options:
            return winner(board)
        board = play(board, options[int(rng.random() * len(options))], player)
        player = -player


def flat_monte_carlo(board: tuple, player: int, playouts: int, rng) -> dict[int, float]:
    """Share the play-outs equally among the legal moves. Returns each move's average result for the mover."""
    options = moves(board)
    each = max(1, playouts // len(options))
    return {m: player * sum(playout(play(board, m, player), -player, rng) for _ in range(each)) / each for m in options}


def ucb_bandit(rates: list[float], pulls: int, c: float, rng) -> list[int]:
    """Play slot machines with unknown win rates, always choosing the one with the highest upper confidence bound."""
    counts, wins = [0] * len(rates), [0.0] * len(rates)
    for t in range(pulls):
        if t < len(rates):
            arm = t                                                    # try each machine once
        else:
            arm = max(range(len(rates)), key=lambda a: wins[a] / counts[a] + c * math.sqrt(math.log(t) / counts[a]))
        counts[arm] += 1
        wins[arm] += rng.random() < rates[arm]
    return counts


class Node:
    """One position in the search tree, with the statistics of every simulation that passed through it."""

    def __init__(self, board: tuple, player: int, parent=None):
        self.board, self.player, self.parent = board, player, parent   # player: whose turn it is here
        self.children: dict[int, Node] = {}
        self.untried = moves(board)
        self.visits, self.total = 0, 0.0                               # total: reward for the player who moved INTO this node


def mcts(board: tuple, player: int, simulations: int, rng, c: float = 1.4) -> Node:
    """UCT: select by upper confidence bound, expand one node, play out at random, back the result up."""
    root = Node(board, player)
    for _ in range(simulations):
        node = root
        while not node.untried and node.children:                      # 1. select
            log_n = math.log(node.visits)
            node = max(node.children.values(), key=lambda ch: ch.total / ch.visits + c * math.sqrt(log_n / ch.visits))
        if node.untried:                                               # 2. expand
            move = node.untried.pop(int(rng.random() * len(node.untried)))
            child = Node(play(node.board, move, node.player), -node.player, node)
            node.children[move] = child
            node = child
        result = playout(node.board, node.player, rng)                 # 3. simulate
        while node is not None:                                        # 4. back up
            node.visits += 1
            node.total += 0.5 + 0.5 * result * -node.player            # 1 for a win, 0.5 a draw, 0 a loss, for the mover
            node = node.parent
    return root


def best_move(root: Node) -> int:
    """The most visited move: more robust than the highest average."""
    return max(root.children, key=lambda m: root.children[m].visits)


def main() -> None:
    rng = np.random.default_rng(0)

    trap = (-1, 1, 0, 0, 1, 0, 0, 0, 0)                                # O top-left; X top-middle and centre; O to move
    truth = {m: -minimax(play(trap, m, -1), 1) for m in moves(trap)}   # from O's point of view
    print("true value of each move for O (0 = draw, -1 = loss):", truth)
    flat = flat_monte_carlo(trap, -1, 60_000, rng)
    print("flat Monte Carlo, 10,000 play-outs per move:        ", {m: round(v, 2) for m, v in flat.items()}, "-> plays", max(flat, key=flat.get))
    root = mcts(trap, -1, 6_000, rng)
    print("tree search, 6,000 simulations, visits per move:    ", {m: root.children[m].visits for m in sorted(root.children)}, "-> plays", best_move(root))
    print("tree search's value for each move (0.5 = draw):     ", {m: round(root.children[m].total / root.children[m].visits, 2) for m in sorted(root.children)})

    print("\nthree slot machines with win rates 0.4, 0.5, 0.6; pulls given to each")
    for pulls in (100, 1_000, 10_000):
        print(f"  {pulls:6,d} pulls: {ucb_bandit([0.4, 0.5, 0.6], pulls, 1.4, rng)}")

    positions, seen = [], set()
    while len(positions) < 150:                                        # random positions where the choice matters
        board, player = (0,) * 9, 1
        for _ in range(int(rng.integers(1, 6))):
            if moves(board):
                board, player = play(board, int(rng.choice(moves(board))), player), -player
        values = [player * minimax(play(board, m, player), -player) for m in moves(board)]
        if len(set(values)) > 1 and board not in seen:
            seen.add(board)
            positions.append((board, player, values))
    print("\nshare of 150 positions where the chosen move is a best move")
    print("simulations   flat Monte Carlo   tree search")
    for simulations in (30, 100, 300, 1_000):
        good_flat = good_tree = 0
        for board, player, values in positions:
            options = moves(board)
            flat = flat_monte_carlo(board, player, simulations, rng)
            good_flat += values[options.index(max(flat, key=flat.get))] == max(values)
            good_tree += values[options.index(best_move(mcts(board, player, simulations, rng)))] == max(values)
        print(f"{simulations:11,d}   {good_flat / 150:16.0%}   {good_tree / 150:11.0%}")

    def game(x_player, o_player) -> int:
        board, player = (0,) * 9, 1
        while moves(board):
            board, player = play(board, (x_player if player == 1 else o_player)(board, player), player), -player
        return winner(board)

    def perfect(board, player):
        options = moves(board)
        values = [player * minimax(play(board, m, player), -player) for m in options]
        return options[int(rng.choice([i for i, v in enumerate(values) if v == max(values)]))]

    def searcher(board, player):
        return best_move(mcts(board, player, 1_000, rng))

    def sampler(board, player):
        flat = flat_monte_carlo(board, player, 1_000, rng)
        return max(flat, key=flat.get)

    for name, agent in (("flat Monte Carlo", sampler), ("tree search", searcher)):
        results = [game(agent, perfect) for _ in range(20)] + [-game(perfect, agent) for _ in range(20)]
        print(f"{name:17s} against a perfect player, 40 games: {results.count(1)} wins, {results.count(0)} draws, {results.count(-1)} losses")

    print("\nexploration constant, 300 simulations: share of best moves over the 150 positions, average of 5 passes (worst and best pass)")
    for c in (0.0, 0.3, 0.7, 1.4, 5.0):
        passes = [sum(values[moves(board).index(best_move(mcts(board, player, 300, rng, c)))] == max(values) for board, player, values in positions) / 150 for _ in range(5)]
        print(f"  c = {c:3.1f}: {np.mean(passes):.0%}   ({min(passes):.0%} to {max(passes):.0%})")


if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Game-playing programs.** Every strong Go program since about 2008. With learned networks, AlphaGo, AlphaZero and the open-source engines descended from them, KataGo and Leela Chess Zero.
- **Scientific discovery.** Planning the synthesis of molecules by searching backwards from the target compound, discovering matrix-multiplication algorithms (AlphaTensor) and short sorting routines now in a standard C++ library (AlphaDev).
- **Video games.** The campaign AI of the strategy game Total War: Rome II planned with MCTS. A game is its own simulator, and nobody has an evaluation function for it.
- **Planning under uncertainty.** Robots and autonomous systems that must act with incomplete information use variants that sample the hidden state at the root of each simulation.
- **Language models.** Tree search over reasoning steps, proof steps or partial programs, with the model supplying the candidate moves and the evaluation.
- **Bandits on their own.** UCB1 and its relatives decide which advertisement, headline or recommendation to show, wherever every trial has a cost and the best option must be found while using it.

### The papers

{% include paper.html id="coulom-2006" %}

{% include paper.html id="kocsis-2006" %}

{% include paper.html id="silver-2016" %}

{% include paper.html id="silver-2018" %}

## Limits

- **Guaranteed only in the limit.** The proof of convergence allows the number of simulations needed to be astronomically large in bad cases, and in practice the search can be confidently wrong about a position with a hidden refutation.
- **Random play-outs can mislead.** In many games random play bears little relation to good play, and the estimate at the frontier is biased. This is what learned value networks replaced.
- **Every decision is expensive.** Thousands of simulations per move is the price of each choice, which is acceptable for a board game and not for a controller that must act a thousand times a second.
- **It needs a model.** The search must be able to ask "what happens if". Without a simulator, or a learned one, there is nothing to search.
- **Memory.** The tree holds every position visited. Long searches need pruning or reuse of the tree between moves.

## Check yourself

<details class="check">
<summary>Why did flat Monte Carlo choose a losing move in the trap position, even with 10,000 play-outs per move?</summary>
<p>It scores a move by the average result when both sides play randomly afterwards. A random opponent rarely finds the one winning reply, so the losing move looks fine. The game is decided by the opponent's best reply, not the average one, and more play-outs only sharpen the wrong average.</p>
</details>

<details class="check">
<summary>Two moves have records of 30 wins in 50 tries and 3 wins in 4 tries, after 54 simulations in total. With c = 1.4, which does UCB1 choose?</summary>
<p>First: 0.60 + 1.4 × √(ln 54 / 50) = 0.60 + 0.40 = 1.00. Second: 0.75 + 1.4 × √(ln 54 / 4) = 0.75 + 1.40 = 2.15. The second, which has both the better record and far more uncertainty.</p>
</details>

<details class="check">
<summary>Name the four phases of one MCTS simulation and what each does.</summary>
<p>Select: descend the tree choosing the child with the highest confidence bound. Expand: add one new position. Simulate: play at random from it to the end of the game. Back up: update the visit count and total reward of every position on the path.</p>
</details>

<details class="check">
<summary>Why is the result credited at each node from the point of view of the player who moved into it?</summary>
<p>So that each position's statistics say how good its moves are for the player choosing among them. Then selection at every level simply picks the highest score, and the two players' opposed interests are handled automatically: a line that is good for one side is avoided by the other.</p>
</details>

<details class="check">
<summary>After 4,000 simulations, one move has an average of 0.622 from 1,950 visits and another 0.621 from 2,000. Which is played, and why? Could a move have been left behind with 0.80 from 10 visits?</summary>
<p>The one with 2,000 visits. The averages differ by far less than their standard error of 0.01, so the last few play-outs decide which is ahead, while a visit count has the whole search behind it. And no: 0.80 from 10 visits would score 0.80 + 1.4 × √(ln 4000 / 10) = 2.08, against 0.71 for the leader. The search would return to it at once, until its average fell or it had the most visits itself.</p>
</details>

<details class="check">
<summary>What did AlphaZero change in the four phases?</summary>
<p>It replaced the random play-out with a neural network's estimate of the position's value, and it weighted the exploration bonus in selection by the network's probability for each move. Selection, expansion and back-up are otherwise the same.</p>
</details>
