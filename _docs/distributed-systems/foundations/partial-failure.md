---
title: Partial Failure and the Unreliable Network
description: What a network can do to a message, what a machine can do behind your back, and why a timeout never tells you what happened. The vocabulary every later page relies on.
kind: concept
level: Beginner
time: 52 min
prereqs:
  - /distributed-systems/foundations/why-distributed/
next:
  - /distributed-systems/foundations/retries-and-idempotency/
  - /distributed-systems/time/physical-clocks/
papers:
  - gray-1978
---

## The problem

Your checkout service calls the payment service: `charge(card, $50)`. Five seconds pass and nothing comes back. What happened?

1. The request was lost on the way. Nothing was charged.
2. The payment server crashed before charging. Nothing was charged.
3. The card was charged, and the reply was lost on the way back.
4. The server is slow. It will charge the card in ten seconds.

From where you stand, all four look identical: silence. **A timeout tells you that you don't know.** This one fact shapes the whole field.

## Building the idea

### Step 1: All you have is messages and a clock

Machines share no memory. The only way to learn anything about another machine is to receive a message from it. The only way to notice a missing message is to wait and give up. Every protocol in this track is built from those two tools.

### Step 2: What the network may do to a message

- **Lose it.** A router drops it, a cable is unplugged, a queue overflows.
- **Delay it.** Usually a millisecond. Sometimes a minute.
- **Duplicate it.** A retry at a lower layer delivers it twice.
- **Reorder it.** Two messages take different paths and arrive swapped.

Most programs talk over TCP, a protocol in the operating system that numbers everything it sends and repeats what got lost. So TCP hides loss, duplicates and reordering inside one connection. It cannot hide a connection that breaks, and it cannot tell you whether the other side acted on what you sent.

### Step 3: What a machine may do

- **Crash and stay down.** The simple case.
- **Crash and come back.** Memory is gone. Whatever was written to disk remains.
- **Pause.** A garbage collector, a virtual machine migration or a swapped-out process can freeze a program for seconds. When it resumes, it does not know time has passed. To everyone else it looked dead.
- **Lie.** Send wrong or contradictory messages, through a bug or an attacker. This is a **Byzantine** fault. Most systems inside one company assume it doesn't happen. It gets [its own page](/distributed-systems/consensus/byzantine-faults/).
- **Be half broken.** This one is the most common and the most annoying. A disk is dying, and every answer takes four seconds in place of four milliseconds. Or a firewall rule is wrong, and the machine can be reached from one side and not from the other. It answers the health check with "I am fine", because the health check is tiny and comes from the good side.

A dead machine answers nobody, so everybody soon treats it as dead, and it is replaced within seconds. A half broken one can hurt you for hours. So judge a server by the answers that its real callers get, and how long they take. Do not judge it by what it says about itself.

### Step 4: Slow and dead look the same

A crashed machine sends nothing. A slow or cut-off machine also sends nothing, for a while. No test can separate them, because the test is itself a message that may be delayed. So a "failure detector" is always a guess with a timeout attached. Guess too quickly and you declare healthy machines dead. Guess too slowly and you wait on corpses.

For a signal that comes regularly, you can put numbers on both mistakes. A machine says "I am alive" every 30 seconds. Such a signal is called a **heartbeat**. One in twenty gets lost on the way. You raise the alarm when so many are missing in a row:

| Alarm after | A dead machine is noticed after | False alarms a day, if each loss comes alone | If they come ten in a row |
| --- | --- | --- | --- |
| 1 missing | 30 seconds | 137 | 14 |
| 2 missing | 60 seconds | 7 | 14 |
| 3 missing | 90 seconds | 0.34, one in three days | 14 |
| 4 missing | 2 minutes | 0.02, one in two months | 14 |
| 12 missing | 6 minutes | none | 0.08, one in two weeks |

The second column is *misses × the time between two signals*, plus the longest time that a signal may take. That "plus" matters when you type the limit as seconds: for "2 missing", wait a little more than 60 seconds, and not exactly 60. [A program below](#what-does-the-signal-prove-and-when-exactly-is-it-late) shows what exactly 60 does. The third column gets twenty times smaller with each line: three losses in a row have a chance of 0.05 × 0.05 × 0.05, and there are 2,880 signals in a day. So the choice looks easy. Take three or four.

The last column is the warning. It is the same 5%, but the losses come the way real ones do: a cable is out for five minutes, or a machine stands still for a while. Then the third and the fourth missing signal buy you nothing, because a silence that has begun goes on. So before you choose, measure how long *your* silences are, and not only how many signals get lost. Exercise 5 counts all of this.

No number of seconds is right, so good systems do something else as well. **They make a wrong guess harmless.** Suppose that one computer steers a machine, and a second one takes over when the first has been silent for ten seconds. Whoever takes over gets a number that is one higher than the last. The number goes along with every order, and the machine itself refuses any order that carries a lower number than one it has already seen:

```text
computer A, number 7:   "open"      done
A is silent for 10 seconds. B takes over, with number 8.
computer B, number 8:   "close"     done
A was only slow. It wakes up and goes on:
computer A, number 7:   "open"      refused, 8 has been here
```

It is the [version check](/distributed-systems/concurrency/atomics-and-cas/#step-8-compare-a-version-not-the-value) once more: compare a number that only goes up. And it only works because the thing that is steered does the checking. A cannot do it, because A knows nothing of its own sleep. You will build this in [locks and leases](/distributed-systems/consensus/locks-and-leases/).

A network fault that splits machines into groups that cannot reach each other is a **partition**. Each side sees the other as dead.

### Step 5: Three assumptions about timing

Algorithms are designed against a model of how bad timing can get:

- **Synchronous.** Every message arrives within a known limit. Pleasant and unrealistic.
- **Asynchronous.** No limits at all. Realistic about the worst case, but so harsh that some problems become unsolvable. The best known is getting several machines to agree on one value with a guarantee that they ever finish. The [consensus stage](/distributed-systems/consensus/the-problem/) begins with it.
- **Partially synchronous.** The system behaves most of the time and misbehaves for unknown stretches. This matches real networks, and it is what practical algorithms assume.

Good algorithms split their promises in two. **Safety** (nothing bad happens, such as two leaders that both get their orders carried out) must hold always, even during the worst chaos. **Liveness** (something good eventually happens, such as a request finishing) only needs to hold once the network calms down.

### Step 6: The two generals

Two armies camp on either side of a city. They win only if both attack at the same time. They talk by messengers who must cross the city and may be captured.

General A sends "attack at dawn". Did it arrive? A needs a confirmation. B sends one. But did the confirmation arrive? B needs a confirmation of the confirmation. And so on.

Could there be an exchange, however long, after which both can safely attack? Suppose there is one, and look at the last message in it.

1. Its sender gets no answer to it, for it is the last. So the sender never learns whether it arrived, and has to attack in both cases.
2. Then the receiver must attack in both cases too. Otherwise one general would attack alone whenever this message is captured.
3. So this message changes nothing for anybody, and the exchange works just as well without it.
4. Now the message before it is the last one, and the same argument removes it as well. And so on, until no message is left.

But without any message the generals cannot have agreed on anything. So there never was such an exchange. **No protocol over a lossy channel can make both sides certain.**

The lesson is not despair. It is a change of goal: stop trying to know what happened, and make it safe to try again. That is the next page.

## What people get wrong

- **"No reply means it did not happen."** No reply means you do not know. The request, the work and the reply can each fail separately. In the first two cases nothing was done. In the third, everything was, and you cannot tell which case you are in.
- **"A longer timeout gives a surer answer."** It gives fewer false alarms and slower detection of real failures. No length of timeout turns silence into knowledge.
- **"TCP makes the network reliable."** Within a live connection it hides loss, duplication and reordering. It cannot tell you whether the other program acted on your bytes, and when the connection breaks it cannot tell you what got through.
- **"A crashed process is the hard case."** A crash is clean: the process stops acting. The hard case is the process that pauses for twenty seconds and then carries on as if nothing had happened, acting on decisions that are no longer true.
- **"Partitions are rare enough to ignore."** A partition is any time two machines cannot reach each other while both are running. An overloaded switch and a misapplied firewall rule produce one. A long garbage collection pause looks like one from outside.
- **"A good enough protocol lets both sides be sure."** The two generals argument rules that out for any protocol whatever. The way forward is to stop needing certainty: let one side's durable record be the truth, and make every action safe to repeat.

## Try it yourself

{% include viz.html type="two-generals" %}

Send messengers between the two camps and choose which ones are captured.

1. Send "attack at dawn" and let it through. Is general A sure enough to attack?
2. Add an acknowledgement and capture it. Compare what each general now believes.
3. Add more rounds, up to six. Watch the "last messenger" problem move but never go away.

## Build it by hand

You will build a model of one remote call that can fail in three different places, then measure what a timeout tells the caller. The program is short because the point is small and sharp: the caller sees one of two outcomes, and behind them stand four different truths.

### Build 1: Write down the path of a call

A call that charges a card has four stages: the request travels, the server does the work, the reply travels back, the client receives it. Decide where a failure can strike and with what probability. Here: 10% of requests are lost, 5% of the time the server crashes before doing the work, and 10% of replies are lost.

### Build 2: Return what the client sees and what really happened

The function returns a pair. The first item is all the client will ever know. The second is the truth, which only we, standing outside the simulation, can see.

```python
import random
from collections import Counter


def call_charge(rng: random.Random) -> tuple[str, bool]:
    """One remote call. Returns (what the client sees, was the card charged)."""
    if rng.random() < 0.10:
        return "timeout", False  # request lost on the way
    if rng.random() < 0.05:
        return "timeout", False  # server crashed before charging
    charged = True  # the side effect happens here
    if rng.random() < 0.10:
        return "timeout", charged  # reply lost on the way back
    return "ok", charged
```

Read the function top to bottom as a timeline. Everything above `charged = True` fails before the card is touched. The third failure comes after it. From the client's side, all three produce the same string, `"timeout"`.

The charge is a **side effect**: a change in the outside world that stays done whether or not anyone hears about it.

### Build 3: Run it many times and count

One call proves nothing. Ten thousand calls give stable proportions. `Counter` tallies how many times each (seen, truth) pair occurred.

```python
rng = random.Random(7)
seen = Counter(call_charge(rng) for _ in range(10_000))
for (result, charged), count in sorted(seen.items()):
    truth = "charged" if charged else "not charged"
    print(f"client sees {result:8} card {truth:12} {count:5}")
timeouts = seen["timeout", True] + seen["timeout", False]
share = seen["timeout", True] / timeouts
print(f"of {timeouts} timeouts, {share:.0%} had charged the card")
```

The last three lines answer the question that matters to the caller: given that I saw a timeout, how likely is it that the work was done anyway?

### Check it

- There must be no row reading "ok, not charged". Success as seen by the client always means the work happened.
- There must be two timeout rows, one charged and one not. (A lost request and a crash before the charge end up in the same row, since nothing was charged in either case.) If you only get one row, a failure branch is missing.
- Break it on purpose: set the reply-loss probability to 0. Every timeout now means "not charged" and retrying becomes safe. In this small model, lost replies are the whole problem. Exercise 1 adds a server that is only slow, and the doubt is back.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **A server that is only slow.** Let one server in twenty answer after the client has given up. The client sees a timeout, and the card is charged all the same. (About 2,700 timeouts, and 45% of them had charged)
2. **One more try.** Take the first program again, without the slow server, and let the client try once more after a timeout. How many customers are charged twice, how many not at all, and how many have paid and still see an error? (Of 10,000: about 720 twice and 210 not at all. About 300 see a timeout and have paid)
3. **How long to wait?** Forget lost messages. Let the way there and the way back each take a random time between 0 and 100 milliseconds, and let the client give up after 190, 150, 100, 50 or 10. Print three things: how often it gives up, how many of those cards are charged at that moment, and how many are charged in the end. (At 190 ms it hardly ever gives up, and then the card is already charged. At 10 ms it nearly always gives up, and only 10% are charged at that moment. In the end it is always 100%)
4. **Choose a timeout from what you have measured.** Make 1,000 answer times: 980 of them random between 50 and 150 milliseconds, 18 between 300 and 800, and 2 between 4,000 and 9,000. Print the average, and for timeouts of 100, 200, 1,000 and 10,000 milliseconds the share of healthy answers that you would throw away. Which one do you take? (The average is about 120. The false alarms are about 50%, 2%, 0.2% and none)
5. **How many missing signals?** A machine sends a signal every 30 seconds, and 5% of them get lost. Count the false alarms a day if you raise the alarm after 1, 2, 3, 4 or 12 missing signals in a row. Do it twice: once with losses that come alone, and once with the same 5% in runs of ten. Use 1,000 days. (Alone: about 137, 7, 0.34, 0.02 and none. In runs: 14 each time, and 0.08 for twelve)

<details class="check" markdown="1">
<summary>Solutions 1 and 2: a slow server, and one more try</summary>

```python
# Goes below the program from "In code".
def call_slow(rng: random.Random) -> tuple[str, bool]:
    """Like call_charge, and one server in twenty answers too late."""
    result, charged = call_charge(rng)
    if result == "ok" and rng.random() < 0.05:
        return "timeout", True  # the work is done, after the client has left
    return result, charged


if __name__ == "__main__":
    rng = random.Random(7)
    seen = Counter(call_slow(rng) for _ in range(10_000))
    timeouts = seen["timeout", True] + seen["timeout", False]
    share = seen["timeout", True] / timeouts
    print(f"with slow servers: {timeouts} timeouts, {share:.0%} had charged")

    ends = Counter()
    for _ in range(10_000):
        result, charged = call_charge(rng)
        times = int(charged)
        if result == "timeout":  # try once more
            result, charged = call_charge(rng)
            times += charged
        ends[result, times] += 1
    print("one more try:")
    for (result, times), count in sorted(ends.items()):
        print(f"  client sees {result:8} charged {times} times  {count:5}")
```

```text
with slow servers: 2708 timeouts, 45% had charged
one more try:
  client sees ok       charged 1 times   8833
  client sees ok       charged 2 times    655
  client sees timeout  charged 0 times    213
  client sees timeout  charged 1 times    235
  client sees timeout  charged 2 times     64
```

One more try helps most customers whose request was lost. It also charges about 7 customers in every 100 twice. And 299 have paid and still see an error. More tries make the last group smaller and the first one larger. The [next page](/distributed-systems/foundations/retries-and-idempotency/) removes both.

</details>

<details class="check" markdown="1">
<summary>Solution 3: how long to wait?</summary>

```python
# Goes below the program from "In code".
def one_call(rng: random.Random, timeout: float) -> tuple[bool, bool]:
    """Returns (did the client give up, was the card charged by then)."""
    there, back = rng.uniform(0, 100), rng.uniform(0, 100)  # milliseconds
    return there + back > timeout, there < timeout


if __name__ == "__main__":
    rng = random.Random(7)
    print("timeout  gave up  of these: charged by then   charged in the end")
    for timeout in (190, 150, 100, 50, 10):
        calls = [one_call(rng, timeout) for _ in range(20_000)]
        gave_up = [charged for late, charged in calls if late]
        print(f"{timeout:4} ms {len(gave_up) / len(calls):8.0%}"
              f"{sum(gave_up) / len(gave_up):19.0%}{1:23.0%}")
```

```text
timeout  gave up  of these: charged by then   charged in the end
 190 ms       0%               100%                   100%
 150 ms      12%               100%                   100%
 100 ms      50%               100%                   100%
  50 ms      88%                42%                   100%
  10 ms      99%                10%                   100%
```

In this exercise no message is ever lost. Every single timeout is a false alarm, and every card is charged in the end. A short timeout does not change that. It only means that you give up more often, and often before the server has even begun. If you look at that moment, the card has not been charged, and you may feel safe. A little later it is.

That is why "I checked, and nothing had happened" is no proof either, as long as the request may still be on its way.

</details>

<details class="check" markdown="1">
<summary>Solution 4: a timeout from what you have measured</summary>

```python
import random

if __name__ == "__main__":
    rng = random.Random(1)
    times = [rng.uniform(50, 150) for _ in range(980)]
    times += [rng.uniform(300, 800) for _ in range(18)]
    times += [rng.uniform(4_000, 9_000) for _ in range(2)]
    print(f"average: {sum(times) / len(times):.0f} ms")
    for timeout in (100, 200, 1_000, 10_000):
        late = sum(t > timeout for t in times)
        print(f"timeout {timeout:6} ms: {late / 10:4.1f}% false alarms")
```

```text
average: 123 ms
timeout    100 ms: 53.6% false alarms
timeout    200 ms:  2.0% false alarms
timeout   1000 ms:  0.2% false alarms
timeout  10000 ms:  0.0% false alarms
```

A timeout near the average throws away every second healthy answer. 200 milliseconds loses one in fifty, and each of them comes back as a retry. One second loses 2 in 1,000 and still notices a dead server after a second. Ten seconds loses nothing, and everybody waits ten seconds for a corpse. So one second is a good choice here. If a person is waiting who gets nervous after half a second, take less and accept the retries.

You find the number quickly on real data. Decide first how many good answers you can afford to throw away, for example 2 in 1,000. Sort the times, leave out the two slowest, and go a little above the slowest one that is left. Here that one is just under 800 milliseconds, so one second fits. And look at the slowest few yourself. A fixed rule such as "the time that 99.9% stay below" would land on one of the two stragglers here, at more than four seconds.

</details>

<details class="check" markdown="1">
<summary>Solution 5: how many missing signals?</summary>

```python
import random

DAY = 24 * 60 * 60
EVERY = 30  # seconds between two signals


def lost_alone(rng: random.Random, n: int) -> list[bool]:
    """Each signal is lost with a chance of 5%, whatever happened before."""
    return [rng.random() < 0.05 for _ in range(n)]


def lost_in_runs(rng: random.Random, n: int) -> list[bool]:
    """Also 5% in all, but they come ten in a row: a cable that is out."""
    lost, left = [], 0
    for _ in range(n):
        if left == 0 and rng.random() < 0.05 / 10 / 0.95:
            left = 10
        lost.append(left > 0)
        left = max(0, left - 1)
    return lost


def false_alarms(lost: list[bool], misses: int) -> int:
    """How often are `misses` signals in a row missing, although all is well?"""
    alarms = row = 0
    for gone in lost:
        row = row + 1 if gone else 0
        alarms += row == misses  # the alarm goes off once for each silence
    return alarms


if __name__ == "__main__":
    days = 1000
    n = days * DAY // EVERY
    print("alarm after   noticed after   false alarms a day")
    print("                              lost alone   lost in runs")
    for misses in (1, 2, 3, 4, 12):
        alone = false_alarms(lost_alone(random.Random(3), n), misses) / days
        runs = false_alarms(lost_in_runs(random.Random(3), n), misses) / days
        print(f"{misses:2} missing    {misses * EVERY:4} seconds   "
              f"{alone:10.2f}   {runs:10.2f}")
```

```text
alarm after   noticed after   false alarms a day
                              lost alone   lost in runs
 1 missing      30 seconds       136.83        14.34
 2 missing      60 seconds         6.96        14.34
 3 missing      90 seconds         0.34        14.34
 4 missing     120 seconds         0.02        14.34
12 missing     360 seconds         0.00         0.08
```

With losses that come alone, each further signal that you wait for makes false alarms twenty times rarer, and costs 30 seconds. Three or four is a good trade.

With runs, waiting for the second, third and fourth signal changes nothing at all. Every silence lasts ten signals, so it passes each of these limits. Only a limit that is longer than the silence helps, and then a machine that is really dead goes unnoticed for six minutes.

That is why no number is right for everybody. If your network loses single messages, a few missing signals are enough. If it has outages of minutes, you have to choose: live with false alarms, and make them harmless as the page shows, or notice late.

</details>

## In code

The same request, sent ten thousand times through a network that sometimes drops things. Count what the client sees against what really happened.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
call charge():
    send request              may be lost
    server charges the card   server may crash first
    send reply                may be lost
    if no reply in time:
        report "timeout"      true state: unknown
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import random
from collections import Counter


def call_charge(rng: random.Random) -> tuple[str, bool]:
    """One remote call. Returns (what the client sees, was the card charged)."""
    if rng.random() < 0.10:
        return "timeout", False  # request lost on the way
    if rng.random() < 0.05:
        return "timeout", False  # server crashed before charging
    charged = True  # the side effect happens here
    if rng.random() < 0.10:
        return "timeout", charged  # reply lost on the way back
    return "ok", charged


if __name__ == "__main__":
    rng = random.Random(7)
    seen = Counter(call_charge(rng) for _ in range(10_000))
    for (result, charged), count in sorted(seen.items()):
        truth = "charged" if charged else "not charged"
        print(f"client sees {result:8} card {truth:12} {count:5}")
    timeouts = seen["timeout", True] + seen["timeout", False]
    share = seen["timeout", True] / timeouts
    print(f"of {timeouts} timeouts, {share:.0%} had charged the card")
```

</div>
</div>

Output:

```text
client sees ok       card charged       7734
client sees timeout  card not charged   1425
client sees timeout  card charged        841
of 2266 timeouts, 37% had charged the card
```

Roughly four in ten timeouts hide a successful charge. A client that treats timeout as "failed" and a client that treats it as "worked" are both wrong a large part of the time.

## At work: what an error tells you

Here is the ambiguity with a real server and a real client, both in one program. The server charges the card. Then it answers at once, or late, or not at all.

The server is Python's own. `ThreadingHTTPServer` listens on a port. For every request that comes in, it makes a `Payments` object and calls its `do_POST`, because the client sent a POST. `self.path` is the part of the address behind the port, such as `/slow`. `send_response` and `end_headers` write the answer.

```python
import threading
import time
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

charged: set[str] = set()


class Payments(BaseHTTPRequestHandler):
    def do_POST(self) -> None:
        if self.path == "/slow":
            time.sleep(0.3)  # busy, not dead
        charged.add(self.path)
        if self.path == "/no-answer":
            return  # crashes after the charge, before the reply
        if self.path == "/error":
            self.send_response(500)  # charged, and then something else failed
            self.end_headers()
            return
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"ok")

    def log_message(self, *_) -> None:
        pass  # keep the screen quiet


def call(url: str) -> str:
    try:
        with urllib.request.urlopen(url, data=b"", timeout=0.1) as reply:
            return reply.read().decode()
    except urllib.error.HTTPError as error:  # an answer came, and it says no
        return f"status {error.code}"
    except urllib.error.URLError as error:  # trouble before all of it was sent
        return "not all sent: " + type(error.reason).__name__
    except OSError as error:  # all was sent, and the answer did not come
        return type(error).__name__


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 0), Payments)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    address = f"http://127.0.0.1:{server.server_port}"
    paths = ("/ok", "/slow", "/no-answer", "/error")
    results = {path: call(address + path) for path in paths}
    time.sleep(0.5)  # look again a little later
    server.shutdown()
    server.server_close()
    results["/server-gone"] = call(address + "/server-gone")
    for path, seen in results.items():
        print(f"{path:13} {seen:36} card charged: {path in charged}")
```

```text
/ok           ok                                   card charged: True
/slow         TimeoutError                         card charged: True
/no-answer    RemoteDisconnected                   card charged: True
/error        status 500                           card charged: True
/server-gone  not all sent: ConnectionRefusedError card charged: False
```

(You may also see a long complaint that ends in `BrokenPipeError`. That is the server, which tried to answer a client that had already hung up. Nothing is wrong with your program.)

Three of these answers look like failures, and the card was charged. The last one is different: nobody was there to receive the request, so nothing can have happened. This is the question to ask of every error: **could the other side have got my request before this went wrong?**

| What you see | Did it happen? |
| --- | --- |
| Connection refused, unknown host name, timeout while connecting | No. The request was never sent. |
| Timeout while waiting for the answer | You do not know. |
| The connection broke before the answer | You do not know. This is also true when it broke while you were still sending: the server may have acted on the first part. |
| Status 500, "internal error" | You do not know. The server failed somewhere in the middle. |
| Status 502 or 504, "bad gateway", "gateway timeout" | You do not know. A machine in front of the server tried to pass your request on, and got no usable answer. |
| Status 400 or 404, "I do not accept this" | No, and trying again will not help. One exception: when you repeat a deletion, 404 may mean that your first try did it. |
| Status 429 or 503, "too busy" | Almost always no. Try again later. |

**Always set a timeout.** Many clients have none unless you ask for it, among them `urllib` and the popular library `requests`. Without one, a single server that never answers holds your thread for ever, and soon all your threads. (Read what the number means, too. With `urllib` and `requests` it limits each single wait. A server that sends one byte every now and then can keep you much longer.)

**How long?** Look at how long good answers take. If 999 of 1,000 arrive within 300 milliseconds, a timeout of one second gives few false alarms and still notices a dead server quickly. Do not take the average. Exercise 4 lets you choose one. And ask who is waiting: if a person gives up after five seconds, a timeout of thirty helps nobody.

## Pitfalls at work

The steps above show what silence can mean. This section is about the code that people write all the same. Each heading is a question that somebody with experience asks when they read a program that talks to another machine. Ask it of your own program first. Then read what it finds.

### Where does "I don't know" go in this code?

**It shows itself like this.** About twenty customers a week write to a shop: "Your site said that the payment failed. My bank says that I paid." Each of them is right.

The page said that silence is not a no. Nobody on the team disagrees. And still the code says `paid = charge(card)`, with a function that answers `True` or `False`. A function with two answers has no place for the third, so somewhere inside, a timeout has to become one of the two. It becomes `False`, because that looks careful.

```python
# This one stands alone.
import random


def bank(dice: random.Random) -> tuple[bool, str | None]:
    """What really happened, and what the shop heard (None is silence)."""
    roll = dice.random()
    if roll < 0.90:
        return True, "yes"
    if roll < 0.96:
        return False, "no"  # the card was refused
    if roll < 0.98:
        return True, None  # charged, and the answer got lost
    return False, None  # the request got lost


def shop_v1(heard: str | None) -> str:
    paid = heard == "yes"  # True or False, and silence becomes False
    return "sent" if paid else "cancelled"


def shop_v2(heard: str | None) -> str:
    if heard is None:
        return "to look up"  # the third answer has a place to go
    return "sent" if heard == "yes" else "cancelled"


if __name__ == "__main__":
    for shop in (shop_v1, shop_v2):
        dice = random.Random(7)
        ends: dict[str, int] = {}
        for _ in range(10_000):
            charged, heard = bank(dice)
            end = shop(heard) + (", charged" if charged else ", not charged")
            ends[end] = ends.get(end, 0) + 1
        print(shop.__name__)
        for end, count in sorted(ends.items()):
            print(f"   {count:5}  {end}")
```

```text
shop_v1
     201  cancelled, charged
     795  cancelled, not charged
    9004  sent, charged
shop_v2
     594  cancelled, not charged
    9004  sent, charged
     201  to look up, charged
     201  to look up, not charged
```

In `shop_v1`, 201 customers were charged and their order was cancelled. `shop_v2` changes nothing about the network. It only gives the third answer a place of its own, and those 402 orders wait there until somebody has found out. *Finding out* means asking the bank "what became of payment 17?", again and again until it answers. For that the payment needs a name that you chose before the first try, and the [next page](/distributed-systems/foundations/retries-and-idempotency/) is about that name.

**What to do.** Search your code for the places where an error from a remote call is caught. At each one, compare the error with the table [above](#at-work-what-an-error-tells-you). If it is one of the "you do not know" kinds, the code needs a third way out: a state such as "unclear" in the database, and a job that looks these up later. A `bool` can't carry it, and `except Exception: return False` throws it away.

**The question:** "what does this function return when the answer never came?" If the reply is "false" or "an error, like any other", follow that value to the place where somebody acts on it.

### What does the signal prove, and when exactly is it late?

**It shows itself like this.** Two complaints about the same kind of alarm. In one team it rings all day, although nothing is wrong, and by now nobody looks. In the other it has never rung, also not on the day when a worker did nothing for six hours.

**Late.** A signal comes every 30 seconds. Somebody sets the alarm to "30 seconds of silence". The table of Step 4 counted misses. But what you type into a setting is a number of seconds, and the two don't match by themselves.

```python
# This one stands alone.
import random

EVERY, LOST, DAYS = 30, 0.05, 400  # a signal every 30 s, 1 in 20 is lost


def false_alarms_a_day(limit: float, dice: random.Random) -> float:
    """The machine is healthy. How often is the gap longer than the limit?"""
    alarms, last = 0, 0.0
    for n in range(1, DAYS * 2880 + 1):
        if dice.random() < LOST:
            continue
        arrives = n * EVERY + dice.uniform(0, 3)  # up to 3 s on the way
        alarms += arrives - last > limit
        last = arrives
    return alarms / DAYS


if __name__ == "__main__":
    for limit in (30, 33, 60, 63, 93, 123):
        a_day = false_alarms_a_day(limit, random.Random(10))
        print(f"alarm after {limit:3} s of silence: {a_day:8.2f} false a day")
```

```text
alarm after  30 s of silence:  1437.21 false a day
alarm after  33 s of silence:   137.16 false a day
alarm after  60 s of silence:    71.81 false a day
alarm after  63 s of silence:     7.04 false a day
alarm after  93 s of silence:     0.34 false a day
alarm after 123 s of silence:     0.02 false a day
```

With a limit of exactly 30 seconds, *half of all healthy signals* raise the alarm, because each one arrives a little earlier or later than the one before. Three seconds more and only the lost ones do. The same step is there again at 60 and 63. (The lines for 33, 63, 93 and 123 seconds are the first four rows of the table in [Step 4](#step-4-slow-and-dead-look-the-same).) When `k` signals in a row are lost, the silence lasts `k + 1` times the interval. So the rule is:

**To survive `k` losses in a row, wait a little more than `(k + 1)` × the interval.** "A little" is the most by which a signal can be late. Here, two losses need 93 seconds and not 60.

**Proves.** The second team's worker sent "I am alive" from a thread of its own. This is what the watcher saw while the worker was stuck:

```python
# This one stands alone.
import threading
import time


class Worker:
    def __init__(self) -> None:
        self.jobs_done = 0
        self.signals: list[tuple[int, int]] = []  # (number, jobs done)
        self.stuck = threading.Event()

    def work(self) -> None:
        while True:
            if self.jobs_done == 3:
                self.stuck.wait()  # waits for a lock that never comes
            self.jobs_done += 1
            time.sleep(0.02)

    def heart(self) -> None:  # a thread of its own, and it is fine
        for number in range(1, 11):
            self.signals.append((number, self.jobs_done))
            time.sleep(0.02)


if __name__ == "__main__":
    worker = Worker()
    threading.Thread(target=worker.work, daemon=True).start()
    heart = threading.Thread(target=worker.heart)
    heart.start()
    heart.join()
    print("signals received:", len(worker.signals), "of 10")
    print("what they said:  ", worker.signals[-4:])
```

```text
signals received: 10 of 10
what they said:   [(7, 3), (8, 3), (9, 3), (10, 3)]
```

All ten signals arrived on time. The thread that sends them was fine. The thread that does the work has stood still since its third job. "The process runs" and "the work gets done" are two different facts, and this signal reports the first.

**What to do.** Put three things into every signal, and let the watcher look at all of them:

- **A running number.** Then the watcher can see that signals were lost, and a number that begins again at 1 says that the sender was restarted.
- **A measurement of the real work:** jobs done, or the age of the oldest job that is waiting. The watcher raises the alarm when that stands still while there is work. In the output above, the second number of each pair is the proof: it stays at 3.
- **Something to compare with.** When a signal is missing, you don't know whether the machine or the line is at fault. A second sender on the same line answers it: if both are silent, look at the line first.

**The question:** "if this machine were stuck, which of its signals would stop?" If the answer is none, you have a signal for the power supply.

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**It is quiet. Is that "nothing to say", or "cut off"?** A program listens on a connection for messages from a harbor. On Monday somebody notices that nothing has come since Thursday. The connection had broken, and on a connection where one side only listens, nobody tells it.

An alarm on silence doesn't work here. The harbor is silent for up to nine hours on a normal night. An alarm after ten quiet minutes would go off every night, and soon nobody would look. An alarm after nine hours comes far too late. Silence can't tell the two cases apart, so stop reading it, and **ask**. Once a minute the program asks the harbor for the number of its newest message, and compares it with the last one that it has handled. If the harbor is ahead and stays ahead, or if the question itself gets no answer within a few seconds, the program connects again and fetches everything from its last number on. If that doesn't help within minutes, it tells a person. The green light on the screen then means something: "a minute ago we asked, got an answer, and have everything up to the newest number". It no longer means "the program is running".

One more thing when the gap is closed. The messages that are fetched late are old. "Gate 4 closes at 18:00" from Friday must not close a gate on Monday. Handle each number once and in order, and decide for each kind of message whether it may still cause an action or is only written down.

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A pump station far from town reports "alive" every 10 seconds over a mobile network that loses about one message in ten. The control room raises an alarm after 20 seconds of silence. There are several false alarms an hour. Somebody proposes 30 seconds.</summary>

*When exactly is it late?* Twenty seconds of silence is exactly what one lost signal makes: `(1 + 1) × 10`. Whether the alarm rings then depends on whether the next signal is a hair late. In a small simulation with up to a second on the way, it rang 18 times an hour. Thirty seconds has the same fault one step later: it sits exactly on two losses in a row, and it rang about twice an hour. So choose the number of losses first and the seconds second. To survive two in a row, wait a little more than `3 × 10` seconds, such as 32. Then only three in a row ring, about once in three hours. With 42 seconds it takes four in a row, about once in a day and a half. And put the pressure and a running number into the signal, so that "alive" also means "pumping".

</details>

<details class="check" markdown="1">
<summary>A mobile app pays for a ticket. On a timeout it shows "Payment failed, please try again." Support hears every day from people who have paid twice.</summary>

*Where does "I don't know" go in this code?* Into "failed". The app tells the customer something that it doesn't know, and the customer does the natural thing. The honest message is "We are checking your payment", and the app then asks the server what became of *this* payment, by its name, until there is an answer. If the customer does press again, the same name must go along, so that the server recognizes the second try. Without the name, no message on the screen can make this safe.

</details>

<details class="check" markdown="1">
<summary>A balancer asks each of eight web servers for <code>/health</code> every five seconds, and each answers "ok" in two milliseconds. For an hour, one request in eight takes six seconds. The dashboard is green.</summary>

*What does the signal prove?* That a tiny request that touches nothing gets an answer. One server has a dying disk, as in [Step 3](#step-3-what-a-machine-may-do), and everything that reads a file there takes seconds. `/health` reads no file. Judge each server by what its real callers get: the balancer already sees every answer and how long it took. Let it take a server out when its real answers are much slower or fail much more often than those of the others. And let `/health` do a little of the real work, such as one small read from the disk and one from the database, with a time limit.

</details>

## Where it shows up

- **Every timeout in your code.** HTTP clients, database drivers and message consumers all face the four-way ambiguity above.
- **Long pauses.** Some language runtimes freeze the whole program while they reclaim unused memory, and such a garbage collection pause can last seconds. A healthy node then misses its heartbeats, the regular "I am alive" messages it sends. The cluster declares it dead, and then it wakes up and carries on as if nothing happened. The page on [locks and leases](/distributed-systems/consensus/locks-and-leases/) deals with the damage.
- **Partitions in real networks.** In October 2018 a network fault of 43 seconds cut off GitHub's main data center. It led to more than 24 hours of degraded service, because the two sides had each accepted writes the other never saw.
- **Health checks.** A load balancer removing a slow server is a failure detector making a guess.

## The paper

The two generals appear where Gray explains why committing a transaction across machines is hard.

{% include paper.html id="gray-1978" %}

## Limits

- **You cannot build a perfect failure detector.** Every choice of timeout trades false alarms against slow detection.
- **Certainty is not available.** The two generals result means that no exchange over a lossy link, however long, ends with both sides sure that they will act together. Each message that arrives answers one doubt ("does the other know?") and leaves the next one open ("does the other know that I know?"). Designs that need this certainty are wrong.
- **The models are simplifications.** Real machines also corrupt data on disk, run out of memory and suffer slow disks. "Crash or pause" covers most cases, not all.
- **Safe during chaos has a cost.** Protocols that never do the wrong thing under partition sometimes have to do nothing at all. The page on [CAP](/distributed-systems/replication/cap-and-pacelc/) makes that precise.

## Check yourself

<details class="check">
<summary>Your call to a remote service times out. A colleague suggests doubling the timeout so you can be sure the call failed. Why doesn't that work?</summary>
<p>No timeout length separates "slow" from "dead" or "request lost" from "reply lost". A longer timeout lowers the number of false alarms but never gives certainty, and it makes real failures slower to notice.</p>
</details>

<details class="check">
<summary>A process is paused for 15 seconds by its garbage collector. From its own point of view, what happened?</summary>
<p>Nothing. It executes one instruction, then the next, with no sign of the gap unless it checks a clock. Meanwhile the rest of the system may have declared it dead and replaced it.</p>
</details>

<details class="check">
<summary>Which promise may an algorithm postpone during a partition: safety or liveness? Give an example of each for a system that elects a leader.</summary>
<p>Liveness may be postponed. Safety: there are never two leaders whose orders are both carried out. Liveness: a leader is eventually elected. During a partition the system may go without a working leader for a while. (An old leader that was cut off may still <em>believe</em> that it leads. That does no harm as long as nobody obeys it, and the consensus pages show how to make sure of that.)</p>
</details>

<details class="check">
<summary>A client sends a request and the network loses 1% of messages in each direction. Of the calls that time out, roughly what share did the work happen for?</summary>
<p>About half. The request is lost 1% of the time, with no work done. Of the 99% that arrive, the reply is lost about 1% of the time, with the work done. The two kinds of timeout are nearly equally likely, which is why "it timed out, so it failed" is wrong about half the time.</p>
</details>

<details class="check">
<summary>Two generals agree to exchange confirmations until each has received five. Does that make a coordinated attack safe? Which message breaks it?</summary>
<p>No. Take the very last message in any run of the protocol. Its sender must act the same way whether or not it arrives, since it gets no reply. So the receiver's decision cannot depend on it either, or the two could differ. The message carries nothing, and the same argument then applies to the one before. More rounds do not even lower the risk. If one messenger in ten is captured, then the last one is captured one time in ten, however many came before. Sending three messengers with the same words does lower it, to one in a thousand, but never to zero.</p>
</details>
