---
title: "Byzantine Faults: When Nodes Lie"
description: Agreement when some participants send wrong or contradictory messages. The generals story, why you need more than two thirds to be honest, PBFT, and how blockchains extend the idea to strangers.
kind: concept
level: Advanced
time: 75 min
as_of: 2026-12
prereqs:
  - /distributed-systems/consensus/the-problem/
next:
  - /distributed-systems/consensus/after-raft/
papers:
  - lamport-1982
  - castro-1999
  - nakamoto-2008
---

## The problem

[Paxos](/distributed-systems/consensus/paxos/) and [Raft](/distributed-systems/consensus/raft-leader-election/) assume that a failed node stops. It may crash, pause or lose messages, but whatever it does say is true.

Drop that assumption. A node might send "yes" to one peer and "no" to another. It might be buggy, have corrupted memory, or be run by someone who profits if the others disagree. A fault where a node behaves arbitrarily, including lying, is a **Byzantine fault**.

Inside one company's data center this is usually ignored. Between banks, between countries, or on a public network where anyone can join and money is at stake, it is the main problem.

## Building the idea

### Step 1: The story

Several generals surround a city. They must all attack or all retreat. A split attack is a disaster. They communicate by messenger. Some generals are traitors who will say different things to different colleagues to cause a split.

One general is the commander and issues the order. The others are lieutenants. Two things must hold:

- All **loyal** lieutenants reach the same decision.
- If the commander is loyal, they follow the commander's order.

### Step 2: Three generals cannot cope with one traitor

Lieutenant 1 hears "attack" from the commander. To check, the lieutenants tell each other what they were told. Lieutenant 2 reports: "the commander told me retreat".

What should Lieutenant 1 do? Let us look at three possible worlds.

```text
World  Commander tells 1 / 2  Liar       1 holds          2 holds
A      attack  / attack       L2         attack, retreat  -
B      attack  / retreat      Commander  attack, retreat  retreat, attack
C      retreat / retreat      L1         -                retreat, attack
```

(Each lieutenant writes down first what the commander said, then what the other one reports.)

- In world A the commander is loyal and wants an attack. Lieutenant 1 must **attack**.
- In world C, the mirror image, the commander is loyal and wants a retreat. Lieutenant 2 must **retreat**.
- In world B the commander is the traitor. The two lieutenants only have to do the same thing, whatever it is.

Now look at what they hold. Lieutenant 1 holds exactly the same in A and in B. It cannot tell which world it is in, so it must do the same in both: attack. Lieutenant 2 holds exactly the same in B and in C, so it must do the same in both: retreat. And so in world B one attacks and the other retreats.

There is no cleverer rule. Whatever rule you invent, it gets these messages and nothing else, and one of the three worlds breaks it. In Build 5 a program tries all of them.

### Step 3: Four generals can

Add one more lieutenant. Each lieutenant now collects three reports: its own order and what two others say they received. It takes the majority.

One liar can corrupt one of the three reports. The other two outvote it. If the commander is the traitor, all the loyal lieutenants still gather the same set of reports and reach the same majority.

### Step 4: The general rule

To tolerate `f` traitors you need at least `3f + 1` participants. Fewer than a third may be faulty. Compare crash faults, where `2f + 1` is enough.

Where does this number come from? As always, a decision needs the votes of enough nodes, a **quorum**. How many are enough? Two demands pull in opposite directions.

1. **A quorum must be large.** Two quorums that decide differently must be impossible. So any two of them must share a node that would have to vote for both, and refuses. With crashes, one shared node does. Here, `f` of the shared nodes may be liars, who happily vote for both. So the overlap must be at least `f + 1`.
2. **A quorum must be reachable.** A liar can also say nothing at all. If you wait for its vote, you wait for ever. So the honest nodes alone, `n - f` of them, must be enough for a quorum.

Try it with four nodes and one liar. Two quorums of 3 out of 4 share at least 2 nodes, and one of the two is honest. And the three honest ones can form a quorum without the liar. Both demands are met. Now with three nodes and one liar: only 2 nodes are sure to answer, so a quorum can have at most 2. Two quorums of 2 out of 3 may share just one node, the liar. It does not work.

| Nodes | Liars it can bear | Votes for a decision |
| --- | --- | --- |
| 3 | 0 | 2 |
| 4 | 1 | 3 |
| 5 | 1 | 4 |
| 6 | 1 | 4 |
| 7 | 2 | 5 |
| 10 | 3 | 7 |

The rule behind the last column is *more than half of `n + f`*. With exactly `3f + 1` nodes that is `2f + 1`, the number you find in most books. But look at five nodes: three votes are not enough there. Two groups of three may have only the liar in common.

### Step 5: Signatures help

If every message is digitally signed, a traitor cannot forge what someone else said. A node caught sending two conflicting signed messages can be proved guilty.

With signatures, even three generals can cope with one traitor, *if* every message arrives within a known time. Then "nothing has come from Lieutenant 2" is a fact you can act on. On a real network you cannot tell a silent liar from an honest node that is slow, and the second demand of Step 4 comes back with all its force. That is why practical protocols use signatures and still need `3f + 1` nodes. The signatures make them far simpler, and make cheating provable.

### Step 6: PBFT makes it practical

Until 1999, Byzantine agreement was seen as theory. **Practical Byzantine Fault Tolerance** showed it could run a real service with modest overhead. It is a [replicated log](/distributed-systems/consensus/replicated-log/) with a leader, like Multi-Paxos, with one extra phase so that honest nodes can be sure enough other honest nodes saw the same proposal:

1. **Pre-prepare.** The leader proposes a command for a slot.
2. **Prepare.** Replicas tell each other what they received. `2f + 1` matching messages prove the leader did not send different proposals to different replicas.
3. **Commit.** Replicas tell each other they are ready. `2f + 1` matching messages make the decision final.

Why is the second step not enough? After Prepare, *I* know that no other command can win this slot. But maybe only I know. If the leader is replaced at this moment, the new one asks around, and if I happen to be cut off, nobody tells it. It could choose something else, and I have already carried mine out. After Commit, I know that enough others know. Then any new leader will hear of it from an honest node.

If the leader misbehaves, the replicas replace it. Every replica talks to every other, so the cost grows with the square of the group size. That limits PBFT to tens of nodes.

### Step 7: Strangers, and the Sybil problem

PBFT assumes a known list of participants. On an open network, an attacker can create a million fake identities and outvote everyone. This is a **Sybil attack**. Counting votes per identity stops working.

The answer is to make a vote cost something that cannot be faked.

- **Proof of work.** A vote is computing power. In Bitcoin, nodes compete to solve a puzzle, the winner adds a block, and everyone follows the longest chain. Agreement is never absolute. A block becomes more certain as more blocks are built on top of it.
- **Proof of stake.** A vote is money locked up as a deposit. Validators vote in proportion to their stake and lose it if they are caught cheating. Ethereum moved to this in 2022. Blocks become final after enough staked votes, in a protocol descended from PBFT.

### Step 8: Modern protocols

**HotStuff** (2019) reorganised PBFT so that the number of messages for each step grows with the number of nodes and not with its square, and so that the leader can change with every block. Tendermint, now CometBFT, did similar work for the Cosmos chains. Most proof-of-stake systems in 2026 run a protocol in this family.

## What people get wrong

- **"Byzantine means malicious."** It means *arbitrary*. A flipped bit in memory, a buggy release on one node, or a disk returning the wrong block all make a node say things that are false. Attackers are one cause among several.
- **"Just take a majority vote."** A liar does not vote once. It tells each listener something different, so the listeners are not counting the same votes. The whole difficulty is getting honest nodes to see the same evidence.
- **"3f + 1 is the crash-fault majority plus a safety margin."** It is exact. With `3f` nodes there are always worlds that the honest nodes cannot tell apart, as with the three generals.
- **"Signatures make lying impossible."** They make *forging* impossible. A traitor can still sign two different statements and send each to a different node. Signatures make that provable afterwards.
- **"A blockchain is Byzantine consensus, so its transactions are final."** Under proof of work nothing is ever final. A block gets less likely to be reversed with each block after it, and applications choose how many to wait for.
- **"Byzantine tolerance is the safer choice for any system."** It costs more replicas, more messages and more complexity, and it protects only while fewer than a third of nodes are faulty. If all your nodes run the same software with the same bug, they fail together and the protocol does not help.

## Try it yourself

{% include viz.html type="byzantine-generals" %}

A commander at the top and lieutenants below. Click any general to make it a traitor, then choose what it tells each colleague.

1. With **three** generals, make Lieutenant 2 a traitor. Look at Lieutenant 1's inbox. Now make the commander the traitor and arrange the same inbox. They match.
2. Switch to **four** generals. Try every choice of one traitor and every lie. The loyal lieutenants always agree.
3. With four generals, add a **second** traitor and break the agreement.
4. Switch to seven generals and check that two traitors can be tolerated.

## Build it by hand

You will build the generals' message exchange for any number of generals, with one traitor who may tell different things to different people. Then you will run it with three and with four and see where agreement breaks.

### Build 1: First, the commander speaks

General 0 is the commander. Generals 1 to `n - 1` are lieutenants. A loyal commander sends the same order to everyone. A traitor commander sends each lieutenant whatever `lies` says.

```python
from collections import Counter
from itertools import product


def views(n: int, order: str, traitor: int, lies: dict[int, str]) -> dict[int, list[str]]:
    """General 0 commands. Returns what each loyal lieutenant ends up holding.

    A traitor commander tells lieutenant i the order lies[i].
    A traitor lieutenant tells lieutenant i that the commander said lies[i].
    """
    lieutenants = range(1, n)
    received = {i: (lies[i] if traitor == 0 else order) for i in lieutenants}
```

`received[i]` is what lieutenant `i` heard directly from the commander.

### Build 2: Then the lieutenants compare notes

Each lieutenant tells every other lieutenant what it heard. A loyal one repeats it faithfully. A traitor lieutenant says whatever `lies` holds for that listener.

```python
    held = {}
    for i in lieutenants:
        if i == traitor:
            continue
        others = [j for j in lieutenants if j != i]
        relayed = [lies[i] if j == traitor else received[j] for j in others]
        held[i] = [received[i], *relayed]
    return held
```

`held[i]` is everything loyal lieutenant `i` ends up with: its own order from the commander, then one relayed report from each other lieutenant. The traitor is skipped in the outer loop because nobody cares what a traitor concludes.

A fault where a participant sends different, contradictory messages to different peers is called **equivocation**. It is what separates a Byzantine fault from a crash.

### Build 3: Decide by majority

```python
def decide(heard: list[str]) -> str:
    (top, count), *rest = Counter(heard).most_common()
    return top if not rest or count > rest[0][1] else "no majority"
```

A lieutenant takes the most common value among what it holds. `most_common()` sorts values by count. If the top two are level, there is no majority and the lieutenant cannot decide.

### Build 4: Three generals, three worlds

```python
def show(title: str, held: dict[int, list[str]]) -> None:
    print(title)
    for lieutenant, heard in held.items():
        print(f"  lieutenant {lieutenant} holds {', '.join(heard)} -> {decide(heard)}")

world_a = ("attack", 2, {1: "retreat"})
world_b = ("attack", 0, {1: "attack", 2: "retreat"})
world_c = ("retreat", 1, {2: "attack"})
show("3 generals, world A, lieutenant 2 lies:", views(3, *world_a))
show("3 generals, world B, the commander lies:", views(3, *world_b))
show("3 generals, world C, lieutenant 1 lies:", views(3, *world_c))
```

These are the three worlds of Step 2. Compare the lines. Lieutenant 1 holds the same in A and in B. Lieutenant 2 holds the same in B and in C. A majority of two different things does not exist, so our `decide` gives up each time. Maybe another rule is better?

### Build 5: Try every rule there is

```python
def good_rules(worlds: list[tuple]) -> int:
    """Try every rule there is for three generals. How many never fail?"""
    cases = list(product(["attack", "retreat"], repeat=2))  # all one can hold
    good = 0
    for answers in product(["attack", "retreat"], repeat=len(cases)):
        rule = dict(zip(cases, answers))  # one complete rule: a case, an answer
        fine = True
        for order, traitor, lies in worlds:
            held = views(3, order, traitor, lies)
            decisions = {rule[tuple(heard)] for heard in held.values()}
            fine = fine and len(decisions) == 1  # all loyal ones agree
            fine = fine and (traitor == 0 or decisions == {order})
        good += fine
    return good

print("of 16 rules, good in A and B:", good_rules([world_a, world_b]))
print("of 16 rules, good in A, B and C:", good_rules([world_a, world_b, world_c]))
```

With three generals, a lieutenant holds two words, each "attack" or "retreat". That makes four possible cases. A rule is nothing but an answer for each of the four, so there are 2 × 2 × 2 × 2 = 16 rules in the whole world. We can try them all.

If you look only at worlds A and B, four rules seem to work, for example "if the reports differ, attack". Many people find such a rule and think that the proof is wrong. Then world C comes along, and none is left. That is what "impossible" means here. It is not that nobody has had the right idea yet.

### Build 6: Four generals

```python
lies = {1: "retreat", 2: "retreat"}
show("4 generals, lieutenant 3 lies:", views(4, "attack", 3, lies))
lies = {1: "attack", 2: "retreat", 3: "retreat"}
show("4 generals, the commander lies:", views(4, "attack", 0, lies))
```

With a traitor lieutenant, each loyal lieutenant holds two honest "attack" reports against one lie, and the majority is right. With a traitor commander who sends attack, retreat, retreat, all three loyal lieutenants hold the same three values in some order, so all compute the same majority. They may not do what the commander "wanted", but they all do the same thing, which is the requirement.

### Check it

- Three generals: what lieutenant 1 holds must be equal in worlds A and B, and what lieutenant 2 holds in B and C.
- Four generals, any single traitor, any lies: all loyal lieutenants must decide the same value. Test it with a loop over every traitor and every combination of lies. There are 4 traitors and 8 combinations.
- Break it on purpose: let `good_rules` forget world C. Four rules look perfect. If you test an idea against too few cases, it always looks good.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **Any number of traitors.** Write the algorithm from the paper, OM(m), which copes with `m` traitors among `3m + 1` generals. Try seven generals with every pair of traitors and random lies. Then try it with one relay step too few, and with six generals. (With seven, never wrong. With OM(1), and with six generals, some of the runs go wrong)
2. **Three generals and a referee.** Let the commander sign its orders. Use `hmac`, but keep all keys inside a referee object that signs only for the one who asks, and checks for everybody. Go through every order, every traitor and every lie. Then let the lieutenants know the commander's key. (No case goes wrong. When they know the key, some do)
3. **Count the messages.** How many messages does OM(m) send for 4, 7, 10 and 13 generals, and how many does PBFT, where first the leader tells everybody and then everybody tells everybody, twice? (In the first of these two, the leader stays silent, because all have just heard from it.) (9, 156, 3,609 and 108,384 against 24, 84, 180 and 312)
4. **How many votes?** For 3 to 7 nodes and one or two liars, find by trying the smallest number of votes for which two groups always share an honest node. Can the honest nodes reach that number alone? (For one liar from 4 nodes on, for two liars from 7 on)

<details class="check" markdown="1">
<summary>Hint for exercise 1: a function that calls itself</summary>

Write `om(m, commander, lieutenants, value)`. It returns what each lieutenant believes that `commander` has said.

- The commander tells every lieutenant its value. A traitor tells each one something of its own.
- If `m` is 0, that is all. Everybody believes what they heard.
- Otherwise every lieutenant now plays the commander in a smaller game: it tells *the others* what it heard, with `om(m - 1, ...)`.
- So each lieutenant has one word from the commander and one from each colleague, and takes the majority. If there is none, it retreats.

</details>

<details class="check" markdown="1">
<summary>Solution 1: any number of traitors</summary>

```python
import random
from itertools import combinations


def om(m, commander, lieutenants, value, traitors, rng, sent) -> dict[int, str]:
    """What each lieutenant believes that the commander has said."""
    heard = {}
    for i in lieutenants:
        lie = rng.choice(["attack", "retreat"])
        heard[i] = lie if commander in traitors else value
        sent.append(1)  # one message
    if m == 0:
        return heard
    reports = {i: [heard[i]] for i in lieutenants}
    for j in lieutenants:  # now j passes on what it has heard
        others = [i for i in lieutenants if i != j]
        smaller = om(m - 1, j, others, heard[j], traitors, rng, sent)
        for i, word in smaller.items():
            reports[i].append(word)
    return {
        i: "attack" if 2 * words.count("attack") > len(words) else "retreat"
        for i, words in reports.items()
    }


def failures(n: int, m: int, traitors_at_once: int, runs: int) -> str:
    bad = total = 0
    for traitors in combinations(range(n), traitors_at_once):
        for seed in range(runs):
            rng = random.Random(seed)
            order = rng.choice(["attack", "retreat"])
            result = om(m, 0, list(range(1, n)), order, traitors, rng, [])
            loyal = {word for i, word in result.items() if i not in traitors}
            wrong = len(loyal) > 1 or (0 not in traitors and loyal != {order})
            total, bad = total + 1, bad + wrong
    return f"{bad} of {total} go wrong"


if __name__ == "__main__":
    print("7 generals, 2 traitors, OM(2):", failures(7, 2, 2, 100))
    print("7 generals, 2 traitors, OM(1):", failures(7, 1, 2, 100))
    print("6 generals, 2 traitors, OM(2):", failures(6, 2, 2, 100))
```

```text
7 generals, 2 traitors, OM(2): 0 of 2100 go wrong
7 generals, 2 traitors, OM(1): 174 of 2100 go wrong
6 generals, 2 traitors, OM(2): 280 of 1500 go wrong
```

Seven is `3f + 1` for two traitors. With six, no number of extra messages helps. With seven and one relay step too few, it goes wrong now and then. The `m` in OM(m) says how many traitors you are prepared for.

</details>

<details class="check" markdown="1">
<summary>Solution 2: three generals and a referee</summary>

```python
import hashlib
import hmac
from itertools import product


class Referee:
    """Holds all the keys. Everybody can ask it to sign for themselves, and to
    check a signature. Nobody ever sees a key."""

    def __init__(self) -> None:
        self.keys = {general: f"key {general}".encode() for general in range(3)}

    def sign(self, me: int, text: str) -> str:
        return hmac.new(self.keys[me], text.encode(), hashlib.sha256).hexdigest()

    def valid(self, who: int, text: str, signature: str) -> bool:
        return hmac.compare_digest(self.sign(who, text), signature)


def play(order: str, traitor: int, lies: dict, key_is_known: bool) -> dict:
    referee = Referee()
    got = {}  # lieutenant -> (order, signature of the commander)
    for i in (1, 2):
        text = lies[i] if traitor == 0 else order
        got[i] = (text, referee.sign(0, text))
    decision = {}
    for i, other in ((1, 2), (2, 1)):
        if i == traitor:
            continue
        text, signature = got[other]
        if other == traitor:  # it would like to say something else
            text = lies[i]
            if key_is_known:
                signature = referee.sign(0, text)  # forged
        orders = {got[i][0]}
        if referee.valid(0, text, signature):
            orders.add(text)
        # two orders, both signed by the commander: it is the traitor
        decision[i] = orders.pop() if len(orders) == 1 else "retreat"
    return decision


def count_bad(key_is_known: bool) -> str:
    bad = total = 0
    words = ["attack", "retreat"]
    for order, traitor, a, b in product(words, range(3), words, words):
        decision = play(order, traitor, {1: a, 2: b}, key_is_known)
        wrong = len(set(decision.values())) > 1
        wrong = wrong or (traitor != 0 and set(decision.values()) != {order})
        total, bad = total + 1, bad + wrong
    return f"{bad} of {total} cases go wrong"


if __name__ == "__main__":
    print("nobody else can sign for the commander:", count_bad(False))
    print("the lieutenants know the commander's key:", count_bad(True))
```

```text
nobody else can sign for the commander: 0 of 24 cases go wrong
the lieutenants know the commander's key: 4 of 24 cases go wrong
```

In the second line, the lieutenants have the key because they need it for checking. That is how an HMAC works, and it is useless here: a lieutenant can write an order and seal it in the commander's name. Real digital signatures replace the referee. The key for checking is public, and does not help anybody to sign.

</details>

<details class="check" markdown="1">
<summary>Solution 3: count the messages</summary>

```python
import random


def om(m, commander, lieutenants, value, traitors, rng, sent) -> dict[int, str]:
    """What each lieutenant believes that the commander has said."""
    heard = {}
    for i in lieutenants:
        lie = rng.choice(["attack", "retreat"])
        heard[i] = lie if commander in traitors else value
        sent.append(1)  # one message
    if m == 0:
        return heard
    reports = {i: [heard[i]] for i in lieutenants}
    for j in lieutenants:  # now j passes on what it has heard
        others = [i for i in lieutenants if i != j]
        smaller = om(m - 1, j, others, heard[j], traitors, rng, sent)
        for i, word in smaller.items():
            reports[i].append(word)
    return {
        i: "attack" if 2 * words.count("attack") > len(words) else "retreat"
        for i, words in reports.items()
    }


if __name__ == "__main__":
    print("generals  traitors    OM(m)  PBFT")
    for m in (1, 2, 3, 4):
        n = 3 * m + 1
        sent = []
        om(m, 0, list(range(1, n)), "attack", (), random.Random(0), sent)
        pbft = (n - 1) + (n - 1) ** 2 + n * (n - 1)
        print(f"{n:8} {m:9} {len(sent):8} {pbft:5}")
```

```text
generals  traitors    OM(m)  PBFT
       4         1        9    24
       7         2      156    84
      10         3     3609   180
      13         4   108384   312
```

For four generals, OM is cheaper. For thirteen, it needs three hundred times as many messages, for *one* decision. PBFT grows with the square of the number of nodes. That is still a lot, and it is why such groups have dozens of members and not thousands.

</details>

<details class="check" markdown="1">
<summary>Solution 4: how many votes?</summary>

```python
from itertools import combinations


def safe(n: int, f: int, votes: int) -> bool:
    """Do any two groups of this size share an honest node, whoever lies?"""
    nodes = range(n)
    groups = [set(group) for group in combinations(nodes, votes)]
    liars = [set(group) for group in combinations(nodes, f)]
    return all(a & b - bad for a in groups for b in groups for bad in liars)


if __name__ == "__main__":
    for n in range(3, 8):
        for f in (1, 2):
            enough = next(v for v in range(1, n + 1) if v == n or safe(n, f, v))
            reachable = "yes" if enough <= n - f else "NO"
            print(f"{n} nodes, {f} liars: {enough} votes.", end=" ")
            print(f"Can {n - f} honest ones give them? {reachable}")
```

```text
3 nodes, 1 liars: 3 votes. Can 2 honest ones give them? NO
3 nodes, 2 liars: 3 votes. Can 1 honest ones give them? NO
4 nodes, 1 liars: 3 votes. Can 3 honest ones give them? yes
4 nodes, 2 liars: 4 votes. Can 2 honest ones give them? NO
5 nodes, 1 liars: 4 votes. Can 4 honest ones give them? yes
5 nodes, 2 liars: 4 votes. Can 3 honest ones give them? NO
6 nodes, 1 liars: 4 votes. Can 5 honest ones give them? yes
6 nodes, 2 liars: 5 votes. Can 4 honest ones give them? NO
7 nodes, 1 liars: 5 votes. Can 6 honest ones give them? yes
7 nodes, 2 liars: 5 votes. Can 5 honest ones give them? yes
```

`3f + 1` comes out by itself: with one liar the first "yes" is at 4 nodes, with two at 7. And with 5 nodes and one liar, you need 4 votes.

</details>

## In code

One round of the original oral-messages algorithm, for a single traitor: the commander sends the order, each lieutenant relays what it received, and each takes the majority of what it holds.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
commander: send my order to every lieutenant

lieutenant i:
    mine = the order I received
    tell every other lieutenant "the commander told me: mine"
    heard = [mine] + what each other lieutenant told me
    decide the majority of heard
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import Counter
from itertools import product


def views(n: int, order: str, traitor: int, lies: dict[int, str]) -> dict[int, list[str]]:
    """General 0 commands. Returns what each loyal lieutenant ends up holding.

    A traitor commander tells lieutenant i the order lies[i].
    A traitor lieutenant tells lieutenant i that the commander said lies[i].
    """
    lieutenants = range(1, n)
    received = {i: (lies[i] if traitor == 0 else order) for i in lieutenants}
    held = {}
    for i in lieutenants:
        if i == traitor:
            continue
        others = [j for j in lieutenants if j != i]
        relayed = [lies[i] if j == traitor else received[j] for j in others]
        held[i] = [received[i], *relayed]
    return held


def decide(heard: list[str]) -> str:
    (top, count), *rest = Counter(heard).most_common()
    return top if not rest or count > rest[0][1] else "no majority"


def show(title: str, held: dict[int, list[str]]) -> None:
    print(title)
    for lieutenant, heard in held.items():
        print(f"  lieutenant {lieutenant} holds {', '.join(heard)} -> {decide(heard)}")


def good_rules(worlds: list[tuple]) -> int:
    """Try every rule there is for three generals. How many never fail?"""
    cases = list(product(["attack", "retreat"], repeat=2))  # all one can hold
    good = 0
    for answers in product(["attack", "retreat"], repeat=len(cases)):
        rule = dict(zip(cases, answers))  # one complete rule: a case, an answer
        fine = True
        for order, traitor, lies in worlds:
            held = views(3, order, traitor, lies)
            decisions = {rule[tuple(heard)] for heard in held.values()}
            fine = fine and len(decisions) == 1  # all loyal ones agree
            fine = fine and (traitor == 0 or decisions == {order})
        good += fine
    return good


if __name__ == "__main__":
    world_a = ("attack", 2, {1: "retreat"})
    world_b = ("attack", 0, {1: "attack", 2: "retreat"})
    world_c = ("retreat", 1, {2: "attack"})
    show("3 generals, world A, lieutenant 2 lies:", views(3, *world_a))
    show("3 generals, world B, the commander lies:", views(3, *world_b))
    show("3 generals, world C, lieutenant 1 lies:", views(3, *world_c))
    print("of 16 rules, good in A and B:", good_rules([world_a, world_b]))
    print("of 16 rules, good in A, B and C:", good_rules([world_a, world_b, world_c]))

    lies = {1: "retreat", 2: "retreat"}
    show("4 generals, lieutenant 3 lies:", views(4, "attack", 3, lies))
    lies = {1: "attack", 2: "retreat", 3: "retreat"}
    show("4 generals, the commander lies:", views(4, "attack", 0, lies))
```

</div>
</div>

Output:

```text
3 generals, world A, lieutenant 2 lies:
  lieutenant 1 holds attack, retreat -> no majority
3 generals, world B, the commander lies:
  lieutenant 1 holds attack, retreat -> no majority
  lieutenant 2 holds retreat, attack -> no majority
3 generals, world C, lieutenant 1 lies:
  lieutenant 2 holds retreat, attack -> no majority
of 16 rules, good in A and B: 4
of 16 rules, good in A, B and C: 0
4 generals, lieutenant 3 lies:
  lieutenant 1 holds attack, attack, retreat -> attack
  lieutenant 2 holds attack, attack, retreat -> attack
4 generals, the commander lies:
  lieutenant 1 holds attack, retreat, retreat -> retreat
  lieutenant 2 holds retreat, attack, retreat -> retreat
  lieutenant 3 holds retreat, attack, retreat -> retreat
```

With three generals there is no rule that works in all three worlds. With four, the loyal lieutenants agree every time, and follow the commander when the commander is loyal.

## At work: a message you should not simply believe

You will probably never run PBFT. But the question behind it, *who says so, and can I check it?*, comes up in ordinary work all the time. The most common case is a **webhook**. A payment service calls an address of your shop: "order 17 has been paid". Anybody on the internet can call that address. How do you know that it is true?

Both sides share a secret. The sender computes a **seal** from the secret and the message, an HMAC, and sends it along. You compute it again and compare. Whoever does not know the secret cannot make a seal that fits, and a message that was changed on the way does not fit its seal any more.

```python
import hashlib
import hmac
import json


def seal(secret: bytes, sent_at: int, body: bytes) -> str:
    text = str(sent_at).encode() + b"." + body
    return hmac.new(secret, text, hashlib.sha256).hexdigest()


class Shop:
    def __init__(self, secret: bytes) -> None:
        self.secret, self.known, self.paid = secret, set(), []

    def webhook(self, body: bytes, sent_at: int, its_seal: str, now: int) -> str:
        """`body` is exactly what came in, before anybody has touched it."""
        if not hmac.compare_digest(seal(self.secret, sent_at, body), its_seal):
            return "refused, the seal does not fit"
        if now - sent_at > 300:
            return "refused, older than five minutes"
        event = json.loads(body)
        if event["id"] in self.known:
            return "fine, I know that already"
        self.known.add(event["id"])
        self.paid.append(event["order"])
        return f"thanks, order {event['order']} is paid"


if __name__ == "__main__":
    secret = b"known to the shop and to the payment service"
    shop = Shop(secret)
    body = b'{"id": "evt_1", "order": 17}'
    its_seal = seal(secret, 1000, body)
    print("real:         ", shop.webhook(body, 1000, its_seal, now=1002))
    print("sent again:   ", shop.webhook(body, 1000, its_seal, now=1030))
    print("played later: ", shop.webhook(body, 1000, its_seal, now=9000))
    changed = body.replace(b"17", b"18")
    print("changed:      ", shop.webhook(changed, 1000, its_seal, now=1002))
    print("new timestamp:", shop.webhook(body, 9000, its_seal, now=9000))
```

```text
real:          thanks, order 17 is paid
sent again:    fine, I know that already
played later:  refused, older than five minutes
changed:       refused, the seal does not fit
new timestamp: refused, the seal does not fit
```

There are four checks in there, and people forget three of them.

- **Compare the seal of the bytes that came in.** If you first read the JSON and write it out again, a space may be different, and an honest seal no longer fits.
- **The time belongs under the seal.** Otherwise somebody who has recorded a real message can play it again a month later.
- **The same event may come twice**, quite honestly, because the sender did not get your answer. That is what the [key](/distributed-systems/foundations/retries-and-idempotency/) is for. Keep the keys in a table and not in memory, as there. And what if your shop was down for an hour, and the honest repeat is older than five minutes? A good sender seals every attempt again with the time of *that* attempt, so only the seal is new, and the key of the event stays. Read in the sender's documentation whether it does. If it doesn't, your limit has to be longer than its last retry.
- **Use `compare_digest`, not `==`.** It takes the same time for every wrong seal, so nobody can find the right one letter by letter with a stopwatch.

One thing an HMAC cannot do. Both sides know the secret, so *you* could have made this seal as well. If the payment service later says "we never sent that", you cannot prove it. For that you need a **digital signature**. There, one key makes the signature, and only the sender has it. Another key checks it, and everybody may have that one.

| Who might say something wrong | What helps |
| --- | --- |
| A cable or a disk that flips a bit | a checksum with every message and every block |
| Somebody on the way who changes a message | an encrypted connection (TLS), or an HMAC |
| A partner who later denies it | a digital signature, kept together with the message |
| One of your own machines that computes wrong | compute important things twice, on different machines, and compare. Google found [a few such processors in every few thousand machines](https://doi.org/10.1145/3458336.3465297) |
| A new version of your program with a mistake, on some of your machines | update one machine at a time, and compare a [fingerprint of the state](/distributed-systems/consensus/replicated-log/#at-work-two-copies-differ) at the same place of the log. A majority doesn't help: all agree on the log, and the two with the mistake compute something else from it |
| Several parties who do not trust each other and run one system together | a Byzantine protocol, with more than two thirds honest |
| A command that is valid, from somebody who should not give it: a stolen password | no protocol. All machines obey it together. Let dangerous commands need two people, write every command into a record elsewhere that can only be added to, and keep a [backup](/distributed-systems/replication/leader-follower/#step-9-the-wrong-command-is-copied-too) |

Only the line about several parties needs what this page is about. Go from top to bottom, and stop at the first line that covers your case.

### Three sources for one price

There is a second case that you will meet. Something that is broken often doesn't fall silent. It goes on talking, and what it says is wrong.

A program wants to know the price of a share, and asks three sources: 14.10, 14.12 and 1412. Somebody has lost a decimal point. The average is 480, a price that nobody has ever seen. So don't take the average. Take the one *in the middle*, which is 14.12. Then one of the three can say whatever it likes. The middle one always stands between two honest ones, or is honest itself.

Why are three enough here, when it takes *four* generals to stand one traitor? Because this program asks all three by itself, and decides alone. You need the fourth when *several* have to come to the same decision, and a liar can tell each of them something else.

And the best rule is of no use if two of them are wrong for the same reason. Three websites that all copy from the same fourth one are not three sources. They are one.

## Pitfalls at work

The steps above ask "who says so, and can I check it?", and At work builds the check for a message from a partner. This section is about messages that pass every check on that list and should not be acted on all the same. Each heading is a question that somebody with experience asks when a program acts on what another party tells it. Ask it of your own first. Then read what it finds.

### The seal fits. Does the message say what I need it to say?

**It shows itself like this.** A shop ships a sofa for 900 euros. The payment service's records show a payment of one euro for that order. Every check in the shop's code passed.

A seal answers one question: did the party who holds the secret send exactly these bytes? It doesn't say that the content is what you hoped for. A partner can be honest, and the message true, and it can still be about less than you think.

```python
# This one stands alone.
import hashlib
import hmac
import json

SECRET = b"shared with the payment service"
ORDERS = {17: {"cents": 90_000, "currency": "EUR"}}  # what the shop expects


def seal(body: bytes) -> str:
    return hmac.new(SECRET, body, hashlib.sha256).hexdigest()


def accept_v1(body: bytes, sent_seal: str) -> str:
    if not hmac.compare_digest(seal(body), sent_seal):
        return "refused, the seal does not fit"
    return f"order {json.loads(body)['order']} is paid: send the goods"


def accept_v2(body: bytes, sent_seal: str) -> str:
    if not hmac.compare_digest(seal(body), sent_seal):
        return "refused, the seal does not fit"
    said = json.loads(body)
    mine = ORDERS[said["order"]]
    if (said["cents"], said["currency"]) != (mine["cents"], mine["currency"]):
        return f"not paid: {said['cents']} {said['currency']} is not the price"
    return f"order {said['order']} is paid: send the goods"


if __name__ == "__main__":
    # The buyer of order 17 paid one euro. The payment service reports that,
    # truthfully and with a seal that fits.
    body = json.dumps({"order": 17, "cents": 100, "currency": "EUR"}).encode()
    print("v1:", accept_v1(body, seal(body)))
    print("v2:", accept_v2(body, seal(body)))
```

```text
v1: order 17 is paid: send the goods
v2: not paid: 100 EUR is not the price
```

Nobody forged anything. The buyer changed the amount in their own browser and paid one euro. The payment service reported "one euro for order 17", sealed, and the first version read only the order number. The message was *valid*, and the shop took it for *sufficient*.

**What to do.** After the seal, compare everything in the message with your own record of what should happen: the amount, the currency, the order, and that the message is addressed to *your* shop and to this system. A message for the test system fits its seal just as well if both systems use one secret. Then act on your own record, which the message has confirmed. Don't act on fields of the message that you never checked.

**The question:** "which fields of this message do I act on, and which of them did I compare with something that I knew before?"

### Who else holds the secret, and what happens on the day when it changes?

**It shows itself like this.** A developer's laptop was stolen, and the secret was on it. The team puts in a new secret at midnight. Next morning, forty paid orders stand on "waiting for payment".

A secret that is used for years is in many places: in the code's settings, in a colleague's notes, in an old log. So it must be changeable, quickly, on a bad day. And the partner's honest repeats from yesterday are still on their way, sealed with the old one.

```python
# This one stands alone.
import hashlib
import hmac


def seal(secret: bytes, body: bytes) -> str:
    return hmac.new(secret, body, hashlib.sha256).hexdigest()


def fits(secrets: list[bytes], body: bytes, sent_seal: str) -> bool:
    """The receiver accepts every secret on its list."""
    return any(hmac.compare_digest(seal(s, body), sent_seal) for s in secrets)


if __name__ == "__main__":
    old, new = b"secret of 2026", b"secret of 2027"
    body = b'{"order": 17, "paid": true}'
    late = seal(old, body)  # sent before the change, repeated after it
    fresh = seal(new, body)
    both = [new, old]
    print("the receiver swaps old for new at midnight:")
    print("   a repeat that was sealed yesterday:", fits([new], body, late))
    print("the receiver knows both for a week:")
    print("   a repeat that was sealed yesterday:", fits(both, body, late))
    print("   a message that was sealed today:   ", fits(both, body, fresh))
    print("after the week, the old one is taken off the list:")
    print("   somebody who stole the old secret: ", fits([new], body, late))
```

```text
the receiver swaps old for new at midnight:
   a repeat that was sealed yesterday: False
the receiver knows both for a week:
   a repeat that was sealed yesterday: True
   a message that was sealed today:    True
after the week, the old one is taken off the list:
   somebody who stole the old secret:  False
```

A hard swap refuses yesterday's honest repeats, and those were the forty orders. So the change takes two steps, as every change does that two parties can't make at the same instant: first the receiver accepts both, then the sender switches, and only then the old one goes. In the meantime the stolen secret still works. That week is the price, and you shorten it by making the partner's repeats run out sooner.

**What to do.** Build the list of two secrets on the first day, and practice the change once on a quiet day. Give each system and each partner a secret of its own, so that one theft doesn't open everything. Keep secrets out of the code and out of logs. The page about [changing a running system](/distributed-systems/operations/changing-a-running-system/) has the general form of the two steps.

**The question:** "if this secret were known to a stranger tonight, what would I do, step by step, and what would I lose?"

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**Two sources are left, and they disagree. What does the program do?** A shop takes its gold price as the middle one of five price services. Three of them buy their numbers from one supplier, so one mistake there is three wrong prices, and the middle one is wrong. Count one vote for each *origin*, not for each service. Here there are three origins, and three bear one mistake.

Then one origin is silent, and the two that are left say 64.08 and 6.41. The program can't know which one is right, and no rule about majorities helps with two. It stops selling, or sells only by hand, and calls a person. If the two agree within a small margin, it goes on and reports the silent one.

Be careful with the rule that sounds safest: "if the new price is more than 5% away from the last one, keep the last one and go on". It catches a jump of 90% in a minute, whatever number of sources agree on it. But if the price really moves by 7%, every new price is more than 5% away from the kept one. The shop stays at the old price for ever, and customers buy at the shop's loss. A value that is kept needs an end: after a minute without a price that it believes, the program stops and asks.

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A program reads the price of gold from three services and takes the middle value, as this page suggests. One afternoon all three gave the same wrong price, and the program traded on it.</summary>

The three services bought their numbers from one source. The middle value protects against one source that goes wrong by itself. It can't help when the sources fail together, and Limits says the same of replicas that all run one program with one mistake. Ask each source where its numbers come from, and choose three that don't share an origin. And keep a check that doesn't depend on any of them: a price that has moved by 10% in one minute stops the trading and calls a person.

</details>

<details class="check" markdown="1">
<summary>A service accepts signed requests from its partners and checks every signature. One partner's test system sent "delete all orders of customer 5" to the live address by mistake. It was carried out.</summary>

*Does the message say what I need it to say?* The signature was genuine: the partner did send it. Nothing in the message said *for which system* it was meant, and the partner used one key for test and live. Put the receiver into the sealed part of every message, and refuse what is addressed elsewhere. Give test and live different keys. And a command that destroys much belongs in the last row of the page's table: it needs two people, whoever signs it.

</details>

<details class="check" markdown="1">
<summary>A team changes the secret of its webhooks every month, by a script that swaps the value on all servers at once. On each first of the month, a few events are lost.</summary>

*What happens on the day when it changes?* Events that were sealed before the swap and arrive after it are refused. Some of them are repeats that are hours old. Accept the new and the old secret together for longer than the partner's longest repeat, and only then drop the old one. If the events are lost for good after a refusal, also ask how the partner repeats, and whether you can fetch missed events yourself.

</details>

## Where it shows up

- **Public blockchains.** Bitcoin (proof of work), Ethereum (proof of stake with a PBFT-style finality layer), and Cosmos, Aptos and Sui (protocols in the Tendermint and HotStuff families).
- **Aircraft and spacecraft.** Flight control computers are replicated and vote, because a sensor or processor that reports wrong values is a Byzantine fault with lives at stake.
- **Between organisations.** Systems run jointly by parties who do not fully trust each other, such as settlement networks and certificate transparency logs, use Byzantine protocols or signed, publicly checkable logs.
- **Inside ordinary systems, in small ways.** Checksums on every disk block and network message defend against hardware that "lies" by corrupting data.

## The papers

{% include paper.html id="lamport-1982" %}

{% include paper.html id="castro-1999" %}

{% include paper.html id="nakamoto-2008" %}

## Limits

- **Cost.** More replicas, a cryptographic signature on every message and more rounds. Throughput is much lower than Raft at the same size.
- **It tolerates fewer than a third.** One compromised node in a group of three is already too many.
- **Identical software fails identically.** If every replica runs the same code with the same bug, they all go wrong together and the protocol does not help. True Byzantine tolerance wants independent implementations, which few can afford.
- **Open networks trade away something.** Proof of work spends large amounts of energy. Proof of stake depends on economic assumptions. Both are far slower than a database.
- **You probably don't need it.** For machines you own and operate, crash-fault consensus with checksums is the standard and sufficient choice.

## Check yourself

<details class="check">
<summary>How many nodes are needed to tolerate two Byzantine nodes, and how large is each quorum?</summary>
<p>3f + 1 = 7 nodes. A quorum is more than half of n + f = 9, so 5 votes. Any two quorums of five out of seven share at least three nodes, and at most two of those can be faulty, so at least one honest node is in both. And the five honest nodes can form a quorum without the two others.</p>
</details>

<details class="check">
<summary>Why can a crash-tolerant protocol manage with 2f + 1 nodes while a Byzantine one needs 3f + 1?</summary>
<p>With crashes, the single node shared by two majorities can be trusted to tell the truth. With Byzantine faults, up to f of the shared nodes may lie, so the overlap must be at least f + 1 to be sure of containing an honest one. That requires larger quorums. And because the f liars may simply keep silent, the honest nodes must be able to form such a quorum alone, which requires more nodes.</p>
</details>

<details class="check">
<summary>Why can PBFT not be used directly on a public network that anyone can join?</summary>
<p>It counts votes per identity and assumes fewer than a third of identities are faulty. On an open network an attacker can create unlimited identities at no cost and exceed that fraction. Open systems tie voting power to something scarce: computing power or staked money.</p>
</details>

<details class="check">
<summary>Ten validators run a Byzantine protocol. How many faulty ones can it tolerate, and how many votes does a decision need?</summary>
<p>3f + 1 must be at most 10, so f = 3. A quorum is more than half of 13, so 7 votes. The tenth node was worth it, because nine can bear only two liars. Numbers eleven and twelve add nothing except work. You need 13 before a fourth fault is survivable.</p>
</details>

<details class="check">
<summary>In the three-generals argument, why does asking Lieutenant 2 a second time not help Lieutenant 1?</summary>
<p>Because in worlds A and B Lieutenant 2 would give the same answer. If it is honest it repeats what the traitorous commander told it. If it is the traitor it repeats its lie. No number of messages between the same three parties produces evidence that differs between the two worlds.</p>
</details>

<details class="check">
<summary>An exchange credits a Bitcoin deposit after six blocks have been built on top of it. What is it relying on?</summary>
<p>That an attacker with a minority of the network's computing power is very unlikely to build a longer competing chain from six blocks behind. The paper works out this probability: for an attacker with a tenth of the power it is already below one in a thousand at five blocks. It is a bet with known odds, not a guarantee.</p>
</details>

<details class="check">
<summary>Your shop gets the message "order 17 has been paid" at a public address. Name three things to check before you send the goods.</summary>
<p>Does the seal fit the exact bytes that came in, with the secret that only the payment service and you know? Is the time under the seal recent, so that nobody is playing back an old message? Have you handled this event already? The first check keeps out strangers and changes, the second one recordings, the third one honest repetitions.</p>
</details>
