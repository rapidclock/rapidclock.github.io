---
title: "Byzantine Faults: When Nodes Lie"
description: Agreement when some participants send wrong or contradictory messages. The generals story, why you need more than two thirds to be honest, PBFT, and how blockchains extend the idea to strangers.
kind: concept
level: Advanced
time: 21 min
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

Lieutenant 1 now faces two possible worlds:

- **The commander is loyal** and said "attack" to both. Lieutenant 2 is the traitor and is lying.
- **The commander is the traitor** and said "attack" to one and "retreat" to the other. Lieutenant 2 is honest.

The messages Lieutenant 1 holds are **identical in both worlds**. In the first it must attack. In the second it must do whatever Lieutenant 2 does. It cannot tell which world it is in, so no rule works for both.

### Step 3: Four generals can

Add one more lieutenant. Each lieutenant now collects three reports: its own order and what two others say they received. It takes the majority.

One liar can corrupt one of the three reports. The other two outvote it. If the commander is the traitor, all the loyal lieutenants still gather the same set of reports and reach the same majority.

### Step 4: The general rule

To tolerate `f` traitors you need at least `3f + 1` participants. Fewer than a third may be faulty. Compare crash faults, where `2f + 1` is enough.

The reason is the overlap argument again, made stricter. Decisions need a quorum of `2f + 1`. Any two such quorums share at least `f + 1` nodes. At most `f` of those are liars, so at least one **honest** node is in both and will not vouch for two conflicting decisions.

### Step 5: Signatures help

If every message is digitally signed, a traitor cannot forge what someone else said. A node caught sending two conflicting signed messages can be proved guilty. Signatures do not remove the `3f + 1` requirement in practical protocols, but they make the protocols far simpler and make cheating provable.

### Step 6: PBFT makes it practical

Until 1999, Byzantine agreement was seen as theory. **Practical Byzantine Fault Tolerance** showed it could run a real service with modest overhead. It is a [replicated log](/distributed-systems/consensus/replicated-log/) with a leader, like Multi-Paxos, with one extra phase so that honest nodes can be sure enough other honest nodes saw the same proposal:

1. **Pre-prepare.** The leader proposes a command for a slot.
2. **Prepare.** Replicas tell each other what they received. `2f + 1` matching messages prove the leader did not send different proposals to different replicas.
3. **Commit.** Replicas tell each other they are ready. `2f + 1` matching messages make the decision final.

If the leader misbehaves, the replicas replace it. Every replica talks to every other, so the cost grows with the square of the group size. That limits PBFT to tens of nodes.

### Step 7: Strangers, and the Sybil problem

PBFT assumes a known list of participants. On an open network, an attacker can create a million fake identities and outvote everyone. This is a **Sybil attack**. Counting votes per identity stops working.

The answer is to make a vote cost something that cannot be faked.

- **Proof of work.** A vote is computing power. In Bitcoin, nodes compete to solve a puzzle, the winner adds a block, and everyone follows the longest chain. Agreement is never absolute. A block becomes more certain as more blocks are built on top of it.
- **Proof of stake.** A vote is money locked up as a deposit. Validators vote in proportion to their stake and lose it if they are caught cheating. Ethereum moved to this in 2022. Blocks become final after enough staked votes, in a protocol descended from PBFT.

### Step 8: Modern protocols

**HotStuff** (2019) reorganised PBFT so that each step costs a linear number of messages and the leader can rotate on every block. Tendermint, now CometBFT, did similar work for the Cosmos chains. Most proof-of-stake systems in 2026 run a protocol in this family.

## What people get wrong

- **"Byzantine means malicious."** It means *arbitrary*. A flipped bit in memory, a buggy release on one node, or a disk returning the wrong block all make a node say things that are false. Attackers are one cause among several.
- **"Just take a majority vote."** A liar does not vote once. It tells each listener something different, so the listeners are not counting the same votes. The whole difficulty is getting honest nodes to see the same evidence.
- **"3f + 1 is the crash-fault majority plus a safety margin."** It is exact. With `3f` nodes there is always a pair of worlds that some honest node cannot tell apart, as with the three generals.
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

### Build 1: Round one, the commander speaks

General 0 is the commander. Generals 1 to `n - 1` are lieutenants. A loyal commander sends the same order to everyone. A traitor commander sends each lieutenant whatever `lies` says.

```python
def views(n: int, order: str, traitor: int, lies: dict[int, str]) -> dict[int, list[str]]:
    """General 0 commands. Returns what each loyal lieutenant ends up holding.

    A traitor commander tells lieutenant i the order lies[i].
    A traitor lieutenant tells lieutenant i that the commander said lies[i].
    """
    lieutenants = range(1, n)
    received = {i: (lies[i] if traitor == 0 else order) for i in lieutenants}
```

`received[i]` is what lieutenant `i` heard directly from the commander.

### Build 2: Round two, the lieutenants compare notes

Each lieutenant tells every other lieutenant what it heard. A loyal one repeats it faithfully. A traitor lieutenant says whatever `lies` holds for that listener.

```python
    held = {}
    for i in lieutenants:
        if i == traitor:
            continue
        relayed = [lies[i] if j == traitor else received[j] for j in lieutenants if j != i]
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

### Build 4: Three generals

```python
def show(title: str, held: dict[int, list[str]]) -> None:
    print(title)
    for lieutenant, heard in held.items():
        print(f"  lieutenant {lieutenant} holds {heard} -> {decide(heard)}")

show("3 generals, lieutenant 2 lies:", views(3, "attack", 2, {1: "retreat"}))
show("3 generals, commander lies:", views(3, "attack", 0, {1: "attack", 2: "retreat"}))
```

Look at lieutenant 1 in both runs. When lieutenant 2 is the traitor, lieutenant 1 holds `[attack, retreat]`. When the commander is the traitor, lieutenant 1 holds `[attack, retreat]` again. The two situations are identical from where it stands, and they need opposite responses: obey the commander in the first, distrust the commander in the second. No rule can get both right.

### Build 5: Four generals

```python
show("4 generals, lieutenant 3 lies:", views(4, "attack", 3, {1: "retreat", 2: "retreat"}))
show("4 generals, commander lies:", views(4, "attack", 0, {1: "attack", 2: "retreat", 3: "retreat"}))
```

With a traitor lieutenant, each loyal lieutenant holds two honest "attack" reports against one lie, and the majority is right. With a traitor commander who sends attack, retreat, retreat, all three loyal lieutenants hold the same three values in some order, so all compute the same majority. They may not do what the commander "wanted", but they all do the same thing, which is the requirement.

### Check it

- Three generals: lieutenant 1's held values must be equal in both runs.
- Four generals, any single traitor, any lies: all loyal lieutenants must decide the same value. Test it exhaustively by looping over every traitor and every combination of lies.
- Break it on purpose: run four generals with two traitors. This function supports only one, so extend `traitor` to a set first. Find lies that make two loyal lieutenants decide differently.

### Take it further

1. Implement the full recursive algorithm from the paper, OM(m), which tolerates `m` traitors with `3m + 1` generals by relaying for `m + 1` rounds. Check seven generals against every pair of traitors.
2. Add signatures: each message carries the chain of generals who signed it, and a traitor cannot alter a signed order without detection. Use Python's `hmac` module with one key per general. Show that three generals now cope with one traitor.
3. Count messages as `n` grows for the unsigned algorithm. The growth explains why PBFT's three-phase design was a breakthrough and why blockchains use other approaches.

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
        relayed = [lies[i] if j == traitor else received[j] for j in lieutenants if j != i]
        held[i] = [received[i], *relayed]
    return held


def decide(heard: list[str]) -> str:
    (top, count), *rest = Counter(heard).most_common()
    return top if not rest or count > rest[0][1] else "no majority"


def show(title: str, held: dict[int, list[str]]) -> None:
    print(title)
    for lieutenant, heard in held.items():
        print(f"  lieutenant {lieutenant} holds {heard} -> {decide(heard)}")


if __name__ == "__main__":
    show("3 generals, lieutenant 2 lies:", views(3, "attack", 2, {1: "retreat"}))
    show("3 generals, commander lies:", views(3, "attack", 0, {1: "attack", 2: "retreat"}))
    show("4 generals, lieutenant 3 lies:", views(4, "attack", 3, {1: "retreat", 2: "retreat"}))
    show("4 generals, commander lies:", views(4, "attack", 0, {1: "attack", 2: "retreat", 3: "retreat"}))
```

</div>
</div>

Output:

```text
3 generals, lieutenant 2 lies:
  lieutenant 1 holds ['attack', 'retreat'] -> no majority
3 generals, commander lies:
  lieutenant 1 holds ['attack', 'retreat'] -> no majority
  lieutenant 2 holds ['retreat', 'attack'] -> no majority
4 generals, lieutenant 3 lies:
  lieutenant 1 holds ['attack', 'attack', 'retreat'] -> attack
  lieutenant 2 holds ['attack', 'attack', 'retreat'] -> attack
4 generals, commander lies:
  lieutenant 1 holds ['attack', 'retreat', 'retreat'] -> retreat
  lieutenant 2 holds ['retreat', 'attack', 'retreat'] -> retreat
  lieutenant 3 holds ['retreat', 'attack', 'retreat'] -> retreat
```

With three generals, lieutenant 1 holds the same two messages in both cases and has no majority to go on. With four, the loyal lieutenants agree every time, and follow the commander when the commander is loyal.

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
<p>3f + 1 = 7 nodes. Quorums are 2f + 1 = 5. Any two quorums of five out of seven share at least three nodes, and at most two of those can be faulty, so at least one honest node is in both.</p>
</details>

<details class="check">
<summary>Why can a crash-tolerant protocol manage with 2f + 1 nodes while a Byzantine one needs 3f + 1?</summary>
<p>With crashes, the single node shared by two majorities can be trusted to tell the truth. With Byzantine faults, up to f of the shared nodes may lie, so the overlap must be at least f + 1 to be sure of containing an honest one. That requires larger quorums and more nodes.</p>
</details>

<details class="check">
<summary>Why can PBFT not be used directly on a public network that anyone can join?</summary>
<p>It counts votes per identity and assumes fewer than a third of identities are faulty. On an open network an attacker can create unlimited identities at no cost and exceed that fraction. Open systems tie voting power to something scarce: computing power or staked money.</p>
</details>

<details class="check">
<summary>Ten validators run a Byzantine protocol. How many faulty ones can it tolerate, and how many votes does a decision need?</summary>
<p>3f + 1 must be at most 10, so f = 3. A quorum is 2f + 1 = 7. The tenth node adds no tolerance over nine: you need 13 before a fourth fault is survivable.</p>
</details>

<details class="check">
<summary>In the three-generals argument, why does asking Lieutenant 2 a second time not help Lieutenant 1?</summary>
<p>Because in both worlds Lieutenant 2 would give the same answer. If it is honest it repeats what the traitorous commander told it. If it is the traitor it repeats its lie. No number of messages between the same three parties produces evidence that differs between the two worlds.</p>
</details>

<details class="check">
<summary>An exchange credits a Bitcoin deposit after six blocks have been built on top of it. What is it relying on?</summary>
<p>That an attacker with a minority of the network's computing power is very unlikely to build a longer competing chain from six blocks behind. The paper works out this probability: for an attacker with a tenth of the power it is already below one in a thousand at five blocks. It is a bet with known odds, not a guarantee.</p>
</details>
