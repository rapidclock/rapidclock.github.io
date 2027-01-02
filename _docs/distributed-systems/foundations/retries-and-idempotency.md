---
title: Timeouts, Retries and Idempotency
description: How to call another machine safely when you can never be sure the call arrived. Delivery guarantees, idempotency keys, backoff with jitter, and why "exactly once" is something you build at the ends.
kind: concept
level: Beginner
time: 65 min
prereqs:
  - /distributed-systems/foundations/partial-failure/
next:
  - /distributed-systems/replication/leader-follower/
  - /distributed-systems/operations/overload/
papers:
  - birrell-1984
  - saltzer-1984
---

## The problem

The `charge(card, $50)` call from the [previous page](/distributed-systems/foundations/partial-failure/) timed out. It was a **remote procedure call**, or **RPC**: a function that runs on another machine and is called as if it were local. You have two choices and both look bad. Retry, and you may charge the customer twice. Don't retry, and you may ship nothing and charge nothing. You want a third choice: retry as often as you like, with the charge happening once.

This page builds that third choice piece by piece. If you take one page of this track to work tomorrow, take this one.

## Building the idea

### Step 1: Three delivery guarantees

- **At most once.** Send it and never retry. The request may be lost.
- **At least once.** Retry until you get an answer. The request may run several times.
- **Exactly once.** The one everybody wants. As a promise about messages, nobody can keep it. The sender cannot tell a lost request from a lost reply. After a lost request it must send again, and after a lost reply it must not. From where it stands, both look the same.

What you can have is **exactly-once effect**: deliver at least once, and make repeats harmless.

### Step 2: Some operations are already harmless to repeat

An operation is **idempotent** if doing it twice leaves things in the same state as doing it once.

| Idempotent | Not idempotent |
| --- | --- |
| `set balance = 50` | `balance = balance - 50` |
| `delete order 17` | `append "paid" to the log` |
| `PUT /users/7` (put this user there) | `POST /payments` (make a new payment) |

If you can phrase the request as "make it so" instead of "change it by", repeats do no harm. Two traps are left.

**The answer is not the same.** Delete order 17 twice, and it is gone, as you wanted. But the second answer is "there is no order 17". At the door of a concert it is worse. "Mark ticket 71 as used, and tell me whether it was unused" leaves the same state however often you send it. If the first answer gets lost, the second one is "already used", and a guest with a good ticket is sent home. So whoever asks again has to get the *first* answer again. That takes a memory of answers, and Step 3 builds it.

**It can come late.** A request that seemed to be lost can arrive after somebody has made another change:

```text
set address = Old Street 1       sent, and it seems to be lost
set address = New Street 9       done
set address = Old Street 1       the first message arrives after all
```

Now the old address is back. If that can happen, send along which version you saw, and let the server refuse a message that is based on an old one. It is the [version check](/distributed-systems/concurrency/atomics-and-cas/) from the concurrency stage.

### Step 3: For everything else, a key

A payment cannot be phrased as "make it so". So give the action a name. The client invents a unique **idempotency key**, for example with `str(uuid.uuid4())` in Python, and sends it with every attempt. The server keeps a table of the keys it has seen, with the reply it gave. It must be a table that *every* server sees. Behind a load balancer, the retry often reaches another server, and a list in the memory of the first one is of no use there, or after a restart.

```text
first time it sees key K:   do the work, store (K, reply), send reply
any later time:             skip the work, send the stored reply
```

Three questions about the key decide whether this works.

**What does it name?** What the user meant: this one purchase. It does not name the attempt. A new key for every attempt tells the server that every retry is a new purchase.

**When is it chosen, and where is it kept?** Before the first attempt, and in a place that survives. If the app chooses the key, sends the request, crashes, and chooses a new key after the restart, the customer pays twice. So write it down first, next to the order.

**What if two machines may do the same job?** A nightly program sends the December invoice for customer 17. If it runs on two machines by mistake, two random keys do not help. Then make the key out of the job itself: `invoice-17-2026-12`. Both machines come up with the same name.

### Step 4: The key and the work belong together

The server does two things, the work and the note in the table. It can crash between the two, whichever comes first:

- Work first, then the note: the customer is charged, no key is stored, and the retry charges again.
- Note first, then the work: the key says "done", nothing was charged, and the retry is told that all is well.

**The two must be saved together, atomically**, which means both or neither. A database offers exactly this under the name of a transaction: a group of changes that is stored as a whole, or, after a crash, not at all. So the key belongs in the *same database* as the work, and both go into *one* transaction. [At work](#at-work-the-key-and-the-work-in-one-transaction) builds it in a few lines.

### Step 5: The retry that comes too early

So far the first request was finished when the retry came. Now let the server be slow, and not dead. The client waits five seconds. The work takes eight.

```text
second 0   request 1:  key 42 is not in the table.  Work begins.
second 5   the client gives up waiting, and tries again
second 5   request 2:  key 42 is not in the table.  Work begins.
second 8   request 1:  charges the card, stores key 42
second 13  request 2:  charges the card, stores key 42
```

Two charges, and no crash anywhere. "Look whether the key is there, then do the work" is the [check-then-act race](/distributed-systems/concurrency/threads-and-races/), and a timeout makes it likely.

The cure is to **claim the key before the work begins**. Write it into the table at once, with the note "in progress". The writing itself has to be a single step that only one request can win, and a database does this too: declare the key to be unique, and a second row with the same key is refused.

How that looks depends on where the work happens, and there are two designs:

| The work is ... | Then ... | An early retry ... |
| --- | --- | --- |
| a change in *your* database | claim, work and reply go into one transaction | waits until the first one is decided |
| a call to somebody else, such as the bank | claim and save, *then* call, then save the reply | finds the note "in progress" |

Don't hold a transaction open while you wait for a bank. Everybody else who needs those rows would wait with you. So the second design saves the claim first, and others can see it. What should request 2 be told in the meantime? The truth: "I have this one, and I am still working on it. Ask again in a moment." (Over HTTP that is usually status 409.) The client then asks again with the same key, and at some point it gets the reply. [At work](#at-work-the-key-and-the-work-in-one-transaction) builds both.

### Step 6: Effects that no transaction can reach

An email cannot be put into your database transaction, and neither can a call to the bank. When it is sent, it is sent. Now you have to choose an order after all, and Step 1 already has the words for the two choices:

- **Note first, then send.** After a crash in between, the email is never sent: at most once.
- **Send first, then note.** After a crash in between, it is sent again: at least once.

Ask which of the two is worse. A second "your parcel is on its way" is a small annoyance, so send first. A second parcel is expensive.

Better than choosing is to hand the problem on. Many services accept an idempotency key of their own. Pass yours along, send as often as you need to, and *their* table drops the repeats.

### Step 7: Pick the timeout on purpose

Too short, and healthy-but-busy servers are treated as dead, which adds retries exactly when the server is struggling. Too long, and users stare at a spinner. A reasonable start is a bit above the time that only one request in a thousand exceeds. (That time is called the 99.9th percentile.) Pass a **deadline** along with the request so downstream services stop working on something the caller has already given up on.

### Step 8: Retry politely

Imagine that a server drops a thousand connections at once. If all those clients retry after exactly one second, they hit it again as one wave, and again after another second.

- **Exponential backoff.** Wait 100 ms, then 200, then 400, up to a cap.
- **Jitter.** Wait a random time between zero and that value, so that clients which failed together do not come back together.
- **Limits.** Cap the number of attempts, and retry only errors that can go away by themselves. A "card declined" will be declined again. And count the timeouts as well as the waits. Five attempts with a timeout of five seconds each keep a person waiting for almost half a minute.

And after the last attempt? The honest result is "unknown", and not "failed". So do not tell the customer that the payment failed, or the customer will pay again somewhere else. Say "we are checking your payment", keep the key, and let a background job ask again later with the *same* key. It will get either the old reply or a new one, and both are fine.

Retries protect one client and endanger the whole system. The page on [overload](/distributed-systems/operations/overload/) shows how they turn a blip into an outage.

### Step 9: Only the ends can know

TCP already retransmits lost packets. Why isn't that enough? Because TCP's job ends when bytes reach the other machine's operating system. It knows nothing about whether your application charged the card, or crashed one line before. Only the two applications at the ends know what "done" means, so only they can guarantee it. This is the **end-to-end argument**, and it is why every layer of reliability below you still leaves you needing idempotency keys.

## What people get wrong

- **"Our queue guarantees exactly-once delivery."** Read the small print. It delivers at least once and deduplicates within its own boundary. The moment your handler does something outside that boundary, a redelivery does it again.
- **"A new key for every attempt."** The key identifies what the user meant, one purchase, and must be chosen before the first attempt. A fresh key per retry tells the server that each retry is a new purchase.
- **"Record the key, then do the work."** Or the other way round. Either order has a crash point between the two that leaves them disagreeing. If both live in one database, save them in one transaction. If the work happens outside, choose on purpose which mistake you prefer.
- **"The key is not in the table, so this is a new request."** Or the first one is still running. Claim the key before you begin, and not when you are done.
- **"Retries are free reliability."** Each retry is extra load, sent at the moment the server is most likely to be struggling. Without backoff, jitter and a cap, retries are how a brief slowdown becomes an outage.
- **"Retry on any error."** Retry what might be different next time: a timeout, a dropped connection, a "try again later". A declined card or a malformed request will fail identically for ever.
- **"GET is safe to retry and POST is not, so the method decides."** The method is a convention. What decides is whether repeating the operation changes the outcome, and you make that true by design, with "set to" operations or with a key.

## Try it yourself

{% include viz.html type="rpc-retry" %}

A client, a server and the network between them. Choose where the fault strikes and whether the request carries an idempotency key.

1. Drop the **request**. Retry. One charge, as hoped.
2. Drop the **reply**, with no key. Retry. Count the charges.
3. Same fault, with a key. The server answers from its table.
4. Crash the server **between charging and saving the key**. See why the two must be atomic.

## Build it by hand

You will build a payment server, a client whose replies get lost, and a table of keys that makes retrying safe. Then you will make the server slow, watch the protection fail, and repair it.

### Build 1: A server with a side effect

Start with the server at its simplest: it adds to a running total and returns a receipt. The total stands for money taken from a customer.

```python
from collections.abc import Generator


class SimpleServer:
    """Charges the card and gives a receipt."""

    def __init__(self) -> None:
        self.charged = 0

    def charge(self, amount: int, key: str) -> str:
        self.charged += amount  # the side effect
        return f"receipt for {amount}"
```

`charged` is the side effect, the thing that must not happen twice. The server gets a key and does nothing with it yet.

### Build 2: A client that retries

A caller that hears nothing has one sensible move: ask again. Loop until a reply arrives and count the attempts.

```python
def charge_with_retries(server: SimpleServer, amount: int, key: str, lost_replies: int) -> int:
    """Retry until a reply gets through. Returns the number of attempts."""
    attempt = 0
    while True:
        attempt += 1
        reply = server.charge(amount, key)  # the request arrived and ran
        if attempt > lost_replies:
            return attempt
        # The reply was lost, and we cannot know that it ran. So we try again.
        # Real code sleeps here: random.uniform(0, min(cap, base * 2 ** (attempt - 1)))
```

`lost_replies=2` means that the first two replies vanish and the third gets through. Note where the harm is done: the request always arrives and always runs, and only the answer gets lost. That is the most dangerous kind of failure, because it looks exactly like a lost request.

Try it: `charge_with_retries(SimpleServer(), 50, "order-42", 2)`. Three attempts, and the customer pays three times.

### Build 3: Make the server remember

```python
class RememberingServer(SimpleServer):
    """Keeps the reply for every key, and answers a repeat from the table."""

    def __init__(self) -> None:
        super().__init__()
        self.completed: dict[str, str] = {}  # idempotency key -> stored reply

    def charge(self, amount: int, key: str) -> str:
        if key not in self.completed:
            self.completed[key] = super().charge(amount, key)
        return self.completed[key]
```

The lookup answers a repeat from the table without charging. A new key is charged once, and the reply is stored under it. (`super().charge` calls the simple server's version.)

### Build 4: Compare

Same client, same lost replies, with and without the table.

```python
print("two replies are lost:")
for server in (SimpleServer(), RememberingServer()):
    attempts = charge_with_retries(server, 50, "order-42", lost_replies=2)
    print(f"  {type(server).__name__:18} {attempts} attempts, customer charged {server.charged}")
```

### Build 5: A server that takes its time

Real work is not done in an instant. This server waits for the bank, and while it waits, other requests come in. It is a generator, as in the concurrency stage: at the `yield` the request pauses, and somebody else gets a turn.

```python
class SlowServer:
    """The same table, but the bank takes eight seconds."""

    def __init__(self, claim_first: bool) -> None:
        self.claim_first = claim_first
        self.charged = 0
        self.table: dict[str, str] = {}  # key -> reply, or "in progress"

    def charge(self, amount: int, key: str) -> Generator[None, None, str]:
        if key in self.table:
            return self.table[key]
        if self.claim_first:
            self.table[key] = "in progress"
        yield  # waiting for the bank, while other requests come in
        self.charged += amount
        self.table[key] = f"receipt for {amount}"
        return self.table[key]
```

With `claim_first` off, it works like the remembering server: the key goes into the table together with the receipt, at the end. With it on, the key goes in *before* the pause.

A generator hands its return value over inside the `StopIteration` that ends it. This helper collects it:

```python
def finish(request: Generator[None, None, str]) -> str:
    """Let a request run to its end, and return its reply."""
    while True:
        try:
            next(request)
        except StopIteration as end:
            return end.value
```

### Build 6: The early retry

```python
print("the retry comes while the first request is still running:")
for claim_first in (False, True):
    server = SlowServer(claim_first)
    first = server.charge(50, "order-42")
    next(first)  # it has looked into the table, and now waits for the bank
    early = finish(server.charge(50, "order-42"))  # the retry
    finish(first)
    late = finish(server.charge(50, "order-42"))  # one more, a little later
    print(f"  claim the key first: {claim_first!s:5}  charged {server.charged}")
    print(f"    the early retry was told: {early!r}, the late one: {late!r}")
```

`next(first)` lets the first request run up to the pause. Then the retry comes, and runs. Then the first one ends, and one more attempt arrives after that.

### Check it

- Two lost replies: 3 attempts both times, charged 150 without the table and 50 with it.
- The early retry: charged 100 if the key is stored at the end, and 50 if it is claimed first. The late retry gets the receipt in both cases, so a test that only looks at late retries finds nothing wrong.
- Break it on purpose: in `charge_with_retries`, send `f"{key}-{attempt}"` in place of `key`. Every attempt now has a key of its own, the table is of no use, and the customer is charged 150 again.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **A thousand clients.** At second 0 a thousand clients lose their connection. The server is back after 2 seconds. Each client waits 0.1 seconds, then 0.2, 0.4 and so on, but never more than 2 seconds, until it succeeds. With jitter, each wait is a random time between zero and that value. Count only the requests that succeed, which is one for each client. How many of them come in the busiest 10 milliseconds, without jitter and with it? (1,000, and about 19)
2. **How long to keep a key?** Let the server forget keys after 24 hours. The same purchase is sent at hour 0, 1, 23 and 25. What is charged? And how long would be long enough? (50, 50, 50, 100)
3. **An email and a crash.** The email cannot be part of a transaction. Try both orders of "note" and "send", with a crash after each step and a retry. How many emails go out? (Note first: 1, 0, 1. Send first: 1, 2, 1. The middle number is the crash between the two)
4. **Over a real network.** Build it with `http.server` and `urllib`, starting from the program on the [previous page](/distributed-systems/foundations/partial-failure/#at-work-what-an-error-tells-you). Send the key in a header called `Idempotency-Key`. Let the first two answers come too late. (3 attempts both times. Without a key 150 is charged, and with it 50)
5. **Two more ways to go wrong.** First, a late copy of "set address" arrives after a newer one. Repair it with a version. Then, a client uses the same key for another amount. What should the server say? (The late copy is refused, and so is the second amount)

<details class="check" markdown="1">
<summary>Hints for 4</summary>

- The server reads the body with `self.rfile.read(int(self.headers["Content-Length"]))` and the key with `self.headers.get("Idempotency-Key")`.
- The client makes `request = urllib.request.Request(url, data=b"50")` and adds the key with `request.add_header("Idempotency-Key", key)`.
- Use `ThreadingHTTPServer`. With the plain `HTTPServer` the late answers queue up behind each other, and you get more attempts than you planned.
- Sleep *after* the charge and before the reply. If you sleep before it, the customer without a key is charged three times as well, but two of the charges come only after you have printed the total.

</details>

<details class="check" markdown="1">
<summary>Solution 1: a thousand clients</summary>

```python
import random
from collections import Counter


def busiest_moment(jitter: bool) -> int:
    """1,000 clients fail at second 0. The server is back after 2 seconds."""
    rng, slots = random.Random(1), Counter()
    for _ in range(1_000):
        now, wait = 0.0, 0.1
        while now < 2:  # still down: fail, wait, try again
            now += rng.uniform(0, wait) if jitter else wait
            wait = min(2.0, wait * 2)
        slots[int(now * 100)] += 1  # the slot of 10 ms in which it succeeds
    return max(slots.values())


if __name__ == "__main__":
    print("backoff alone: ", busiest_moment(False), "requests in 10 ms")
    print("with jitter:   ", busiest_moment(True), "requests in 10 ms")
```

```text
backoff alone:  1000 requests in 10 ms
with jitter:    19 requests in 10 ms
```

Backoff alone makes the waves rarer, and leaves them just as high. Only chance breaks them up.

</details>

<details class="check" markdown="1">
<summary>Solution 2: how long to keep a key</summary>

```python
# Goes below the program from "In code".
class ForgetfulServer(SimpleServer):
    def __init__(self, keep_hours: float) -> None:
        super().__init__()
        self.keep_hours, self.seen = keep_hours, {}  # key -> (hour, reply)

    def charge_at(self, hour: float, amount: int, key: str) -> str:
        stored = self.seen.get(key)
        if stored and hour - stored[0] <= self.keep_hours:
            return stored[1]
        self.seen[key] = (hour, super().charge(amount, key))
        return self.seen[key][1]


if __name__ == "__main__":
    server = ForgetfulServer(keep_hours=24)
    for hour in (0, 1, 23, 25):
        server.charge_at(hour, 50, "order-42")
        print(f"hour {hour:2}: charged {server.charged} so far")
```

```text
hour  0: charged 50 so far
hour  1: charged 50 so far
hour 23: charged 50 so far
hour 25: charged 100 so far
```

How long is long enough? Longer than the longest time after which anybody may still try again. Count everything: the retries of the app, the background job that asks again the next morning, a queue that was stuck over the weekend. If a message can sit in your queue for 14 days, keep the keys for more than 14 days.

</details>

<details class="check" markdown="1">
<summary>Solution 3: an email and a crash</summary>

```python
def emails_sent(note_first: bool, crash_after: int) -> int:
    """One email, a crash after some step, then a retry. How many are sent?"""
    steps = ("note", "send") if note_first else ("send", "note")
    noted, sent = False, 0
    for attempt in (1, 2):
        if noted:
            break  # the table says that it is done
        for number, step in enumerate(steps, start=1):
            if step == "note":
                noted = True
            else:
                sent += 1
            if attempt == 1 and number == crash_after:
                break  # the crash
    return sent


if __name__ == "__main__":
    for note_first in (True, False):
        order = "note, then send" if note_first else "send, then note"
        results = [emails_sent(note_first, step) for step in (0, 1, 2)]
        print(f"{order}: no crash {results[0]}, crash after step 1: "
              f"{results[1]}, after step 2: {results[2]}")
```

```text
note, then send: no crash 1, crash after step 1: 0, after step 2: 1
send, then note: no crash 1, crash after step 1: 2, after step 2: 1
```

Only the crash in the middle shows a difference. Noting first loses the email, and sending first sends it twice. There is no third order.

</details>

<details class="check" markdown="1">
<summary>Solution 4: over a real network</summary>

```python
import random
import threading
import time
import urllib.request
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Payments(BaseHTTPRequestHandler):
    lock = threading.Lock()  # guards everything below
    charged, slow_requests, replies = 0, 2, {}

    def do_POST(self) -> None:
        amount = int(self.rfile.read(int(self.headers["Content-Length"])))
        key = self.headers.get("Idempotency-Key")
        with Payments.lock:  # look, work and store as one step
            if key is None or key not in Payments.replies:
                Payments.charged += amount
                Payments.replies[key] = f"receipt for {amount}"
            reply = Payments.replies[key]
            slow = Payments.slow_requests > 0
            Payments.slow_requests -= 1
        if slow:
            time.sleep(0.4)  # the answer comes after the client has left
        self.send_response(200)
        self.end_headers()
        self.wfile.write(reply.encode())

    def log_message(self, *_) -> None:
        pass


def pay(url: str, amount: int, key: str | None) -> str:
    for attempt in range(1, 6):
        request = urllib.request.Request(url, data=str(amount).encode())
        if key:
            request.add_header("Idempotency-Key", key)
        try:
            with urllib.request.urlopen(request, timeout=0.15) as reply:
                return f"{reply.read().decode()} after {attempt} attempts"
        except OSError:  # a timeout, or a broken connection
            time.sleep(random.uniform(0, 0.05 * 2 ** (attempt - 1)))
    return "unknown"


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 0), Payments)
    server.handle_error = lambda *_: None  # a client that has left is no error
    threading.Thread(target=server.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{server.server_port}/charge"
    for key in (None, str(uuid.uuid4())):
        Payments.charged, Payments.slow_requests, Payments.replies = 0, 2, {}
        print(f"{'with a key' if key else 'no key':10} {pay(url, 50, key)}, "
              f"customer charged {Payments.charged}")
        time.sleep(0.5)
    server.shutdown()
```

```text
no key     receipt for 50 after 3 attempts, customer charged 150
with a key receipt for 50 after 3 attempts, customer charged 50
```

`uuid.uuid4()` makes a random name so long that two people never get the same one. It is the usual way to choose a key.

Here a lock keeps "look, work and store" together. That is enough as long as there is only one server process, and as long as it may forget everything at a restart. For more than that, take the [database version](#at-work-the-key-and-the-work-in-one-transaction) below.

</details>

<details class="check" markdown="1">
<summary>Solution 5: a late copy, and a wrong amount</summary>

```python
# Goes below the program from "In code".
class CustomerRecord:
    def __init__(self) -> None:
        self.address, self.version = "Old Street 1", 1

    def set_if(self, address: str, seen: int) -> str:
        if seen != self.version:
            return f"refused, the version is {self.version} by now"
        self.address, self.version = address, self.version + 1
        return "done"


class StrictServer(RememberingServer):
    def __init__(self) -> None:
        super().__init__()
        self.amounts: dict[str, int] = {}

    def charge(self, amount: int, key: str) -> str:
        if self.amounts.setdefault(key, amount) != amount:
            return "error: this key was used for another amount"
        return super().charge(amount, key)


if __name__ == "__main__":
    record = CustomerRecord()
    print("Hill Road 5: ", record.set_if("Hill Road 5", seen=1))
    print("New Street 9:", record.set_if("New Street 9", seen=2))
    print("late copy:   ", record.set_if("Hill Road 5", seen=1))
    print("address now: ", record.address)

    server = StrictServer()
    print(server.charge(50, "order-42"), "/", server.charge(80, "order-42"))
```

```text
Hill Road 5:  done
New Street 9: done
late copy:    refused, the version is 3 by now
address now:  New Street 9
receipt for 50 / error: this key was used for another amount
```

The version check does two jobs at once. It refuses a late copy of an old change, and it refuses a second copy of the same change, because the version has moved on. For "make it so" requests it is often all you need. But if only the *answer* to your own change got lost, your second try is refused too. So after a refusal, read the record again. If it already says what you wanted, you are done.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
client:
    key = new unique id for this purchase, written down first
    for attempt in 1..max_attempts:
        reply = send(charge, amount, key) with timeout
        if reply is a receipt or a clear no: return it
        sleep random(0, min(cap, base * 2^(attempt - 1)))
    report "unknown", and ask again later with the same key

server, on charge(amount, key):
    if key is in the table:
        return what is stored: a receipt, or "in progress"
    store (key, "in progress")          one request can win this
    take the money
    store (key, reply)
    return reply
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections.abc import Generator


class SimpleServer:
    """Charges the card and gives a receipt."""

    def __init__(self) -> None:
        self.charged = 0

    def charge(self, amount: int, key: str) -> str:
        self.charged += amount  # the side effect
        return f"receipt for {amount}"


class RememberingServer(SimpleServer):
    """Keeps the reply for every key, and answers a repeat from the table."""

    def __init__(self) -> None:
        super().__init__()
        self.completed: dict[str, str] = {}  # idempotency key -> stored reply

    def charge(self, amount: int, key: str) -> str:
        if key not in self.completed:
            self.completed[key] = super().charge(amount, key)
        return self.completed[key]


def charge_with_retries(server: SimpleServer, amount: int, key: str, lost_replies: int) -> int:
    """Retry until a reply gets through. Returns the number of attempts."""
    attempt = 0
    while True:
        attempt += 1
        reply = server.charge(amount, key)  # the request arrived and ran
        if attempt > lost_replies:
            return attempt
        # The reply was lost, and we cannot know that it ran. So we try again.
        # Real code sleeps here: random.uniform(0, min(cap, base * 2 ** (attempt - 1)))


class SlowServer:
    """The same table, but the bank takes eight seconds."""

    def __init__(self, claim_first: bool) -> None:
        self.claim_first = claim_first
        self.charged = 0
        self.table: dict[str, str] = {}  # key -> reply, or "in progress"

    def charge(self, amount: int, key: str) -> Generator[None, None, str]:
        if key in self.table:
            return self.table[key]
        if self.claim_first:
            self.table[key] = "in progress"
        yield  # waiting for the bank, while other requests come in
        self.charged += amount
        self.table[key] = f"receipt for {amount}"
        return self.table[key]


def finish(request: Generator[None, None, str]) -> str:
    """Let a request run to its end, and return its reply."""
    while True:
        try:
            next(request)
        except StopIteration as end:
            return end.value


if __name__ == "__main__":
    print("two replies are lost:")
    for server in (SimpleServer(), RememberingServer()):
        attempts = charge_with_retries(server, 50, "order-42", lost_replies=2)
        print(f"  {type(server).__name__:18} {attempts} attempts, customer charged {server.charged}")

    print("the retry comes while the first request is still running:")
    for claim_first in (False, True):
        server = SlowServer(claim_first)
        first = server.charge(50, "order-42")
        next(first)  # it has looked into the table, and now waits for the bank
        early = finish(server.charge(50, "order-42"))  # the retry
        finish(first)
        late = finish(server.charge(50, "order-42"))  # one more, a little later
        print(f"  claim the key first: {claim_first!s:5}  charged {server.charged}")
        print(f"    the early retry was told: {early!r}, the late one: {late!r}")
```

</div>
</div>

Output:

```text
two replies are lost:
  SimpleServer       3 attempts, customer charged 150
  RememberingServer  3 attempts, customer charged 50
the retry comes while the first request is still running:
  claim the key first: False  charged 100
    the early retry was told: 'receipt for 50', the late one: 'receipt for 50'
  claim the key first: True   charged 50
    the early retry was told: 'in progress', the late one: 'receipt for 50'
```

Lost replies are repaired by the table. A slow server needs more: the key has to be claimed before the work begins, and the early retry has to be told that the work is under way.

## At work: the key and the work in one transaction

Now with a real database. SQLite comes with Python. In PostgreSQL or MySQL the idea is the same, and a few words differ. (PostgreSQL wants `number INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY`, and `RETURNING number` in place of `lastrowid`.) A shop sends parcels. One table holds the parcels, and one holds the keys.

```python
import os
import sqlite3
import tempfile
import threading
import time

FILE = os.path.join(tempfile.mkdtemp(), "shop.db")


def order(key: str, item: str, seconds: float = 0, crash: bool = False) -> str:
    db = sqlite3.connect(FILE, timeout=10)
    try:
        with db:  # one transaction: everything in this block, or nothing of it
            db.execute("INSERT INTO request VALUES (?, NULL)", (key,))  # claim the key
            time.sleep(seconds)  # the work takes a while
            number = db.execute("INSERT INTO parcel (item) VALUES (?)", (item,)).lastrowid
            if crash:
                raise RuntimeError("power cut")
            reply = f"parcel {number}: {item}"
            db.execute("UPDATE request SET reply = ? WHERE key = ?", (reply, key))
        return reply
    except sqlite3.IntegrityError:  # the key is taken: this is a repeat
        return db.execute("SELECT reply FROM request WHERE key = ?", (key,)).fetchone()[0]
    finally:
        db.close()


def count_parcels() -> int:
    return sqlite3.connect(FILE).execute("SELECT count(*) FROM parcel").fetchone()[0]


if __name__ == "__main__":
    with sqlite3.connect(FILE) as db:
        db.execute("CREATE TABLE request (key TEXT PRIMARY KEY, reply TEXT)")
        db.execute("CREATE TABLE parcel (number INTEGER PRIMARY KEY, item TEXT)")

    try:
        order("order-1", "lamp", crash=True)
    except RuntimeError as error:
        print(f"{error} in the middle. Parcels: {count_parcels()}")
    print("try again:  ", order("order-1", "lamp"))
    print("once more:  ", order("order-1", "lamp"))

    replies: list[str] = []
    slow = threading.Thread(target=lambda: replies.append(order("order-2", "chair", 0.3)))
    slow.start()
    time.sleep(0.1)
    replies.append(order("order-2", "chair"))  # the retry comes too early
    slow.join()
    print("early retry:", replies)
    print("parcels sent:", count_parcels())
```

```text
power cut in the middle. Parcels: 0
try again:   parcel 1: lamp
once more:   parcel 1: lamp
early retry: ['parcel 2: chair', 'parcel 2: chair']
parcels sent: 2
```

Three things are at work, and each solves one of the problems above.

- **`with db:`** is the transaction. The power fails after the parcel was written, and afterwards there is neither a parcel nor a key. The retry starts from a clean table.
- **`PRIMARY KEY`** makes the key unique. A second `INSERT` with the same key raises `IntegrityError`, and that is how a repeat is noticed. There is no "look first, then insert", so there is no gap for a race.
- **The early retry waits.** The first transaction is still open, so the second `INSERT` has to wait until it is decided. Then the key is there, and the stored reply is returned. If the first one had failed, the second would have won the key and done the work.

One thing cannot go into this transaction, and that is the email to the customer. Write it into a third table in the same transaction, "email to be sent", and let a separate program send what it finds there. This is called an outbox, and the page on [sagas](/distributed-systems/transactions/sagas/) builds one. That program can crash as well, between sending and noting that it has sent. So an email may go out twice, but none is ever forgotten. That is "send first, then note" from Step 6.

### When the work is a call to somebody else

The shop now charges a card, and the bank is a server far away. No transaction reaches it. So the claim is saved first, with the time. The call comes second, with no transaction open. The reply is saved third.

```python
import os
import sqlite3
import tempfile

FILE = os.path.join(tempfile.mkdtemp(), "shop.db")
PATIENCE = 60  # seconds after which a claim counts as abandoned


class Bank:
    """Somebody else's server. It may know keys, or not."""

    def __init__(self, knows_keys: bool) -> None:
        self.knows_keys, self.taken = knows_keys, 0
        self.seen: dict[str, str] = {}

    def charge(self, amount: int, key: str) -> str:
        if self.knows_keys and key in self.seen:
            return self.seen[key]
        self.taken += amount
        self.seen[key] = f"receipt for {amount}"
        return self.seen[key]


def pay(bank: Bank, key: str, amount: int, now: float, crash: bool = False) -> str:
    db = sqlite3.connect(FILE)
    try:
        try:
            with db:  # 1. claim, and save the claim
                db.execute("INSERT INTO request VALUES (?, NULL, ?)", (key, now))
        except sqlite3.IntegrityError:  # somebody has claimed it before
            reply, since = db.execute(
                "SELECT reply, since FROM request WHERE key = ?", (key,)
            ).fetchone()
            if reply:
                return reply
            if now - since < PATIENCE:
                return "in progress, ask again"
            with db:  # it has been silent for too long: only one may take over
                won = db.execute(
                    "UPDATE request SET since = ? WHERE key = ? AND since = ?"
                    " AND reply IS NULL",  # the reply may have come just now
                    (now, key, since),
                ).rowcount
            if not won:
                return "in progress, ask again"
        reply = bank.charge(amount, key)  # 2. the slow call, nothing is locked
        if crash:
            raise RuntimeError("power cut")
        with db:  # 3. save the reply
            db.execute("UPDATE request SET reply = ? WHERE key = ?", (reply, key))
        return reply
    finally:
        db.close()


if __name__ == "__main__":
    for knows_keys in (True, False):
        with sqlite3.connect(FILE) as db:
            db.execute("DROP TABLE IF EXISTS request")
            db.execute(
                "CREATE TABLE request (key TEXT PRIMARY KEY, reply TEXT, since REAL)"
            )
        bank = Bank(knows_keys)
        try:
            pay(bank, "order-1", 50, now=0, crash=True)
        except RuntimeError as error:
            print(f"the bank knows keys: {knows_keys}. {error} after the charge")
        print("  5 seconds later:  ", pay(bank, "order-1", 50, now=5))
        print("  100 seconds later:", pay(bank, "order-1", 50, now=100))
        print("  the bank has taken", bank.taken)
```

```text
the bank knows keys: True. power cut after the charge
  5 seconds later:   in progress, ask again
  100 seconds later: receipt for 50
  the bank has taken 50
the bank knows keys: False. power cut after the charge
  5 seconds later:   in progress, ask again
  100 seconds later: receipt for 50
  the bank has taken 100
```

The claim keeps two requests from working at the same moment. It cannot say what has become of a claim whose owner is dead. After the patience has run out, somebody takes over and asks the bank again. If the bank knows the key, that is safe. If it doesn't, the customer has paid twice.

So there is one question to ask about every service that you call: **does it accept a key?** If yes, pass yours along. If no, don't take over by yourself. Look first whether the bank has a payment with your order number, or give the case to a person.

**And if the bank says no?** A clear no is an answer as well. In the program above, it isn't treated as one. If `bank.charge` fails with "card declined", nothing is saved, and the claim stays open. Whoever asks again hears "in progress", and after the patience has run out, the bank is asked once more. So tell the two apart, as on [Partial Failure](/distributed-systems/foundations/partial-failure/#at-work-what-an-error-tells-you). A no is saved like a receipt. Only "I don't know", such as a timeout or a broken connection, leaves the claim open.

```python
# Goes below the program from "When the work is a call to somebody else".
class Declined(Exception):
    """The bank has said no, and has taken nothing."""


class StrictBank(Bank):
    def charge(self, amount: int, key: str) -> str:
        if amount > 100:
            raise Declined("card declined")
        return super().charge(amount, key)


def pay_or_no(bank: Bank, key: str, amount: int, now: float) -> str:
    try:
        return pay(bank, key, amount, now)
    except Declined as no:  # a clear no is an answer. Save it like a receipt
        with sqlite3.connect(FILE) as db:
            db.execute(
                "UPDATE request SET reply = ? WHERE key = ?", (str(no), key)
            )
        return str(no)


if __name__ == "__main__":
    with sqlite3.connect(FILE) as db:
        db.execute("DROP TABLE IF EXISTS request")
        db.execute(
            "CREATE TABLE request (key TEXT PRIMARY KEY, reply TEXT, since REAL)"
        )
    bank = StrictBank(knows_keys=True)
    for name, way in ("as above", pay), ("a no is saved", pay_or_no):
        print(name)
        for now in (0, 5, 100):
            try:
                print(f"  second {now:3}:", way(bank, name, 500, now))
            except Declined as no:
                print(f"  second {now:3}: an error, {no}")
```

```text
as above
  second   0: an error, card declined
  second   5: in progress, ask again
  second 100: an error, card declined
a no is saved
  second   0: card declined
  second   5: card declined
  second 100: card declined
```

When you write or review such code, ask these five questions:

1. What does the key name, and is it chosen before the first attempt?
2. Does it survive a restart of the client?
3. Is the key claimed in one step, before the work begins?
4. Are the key and the work in one transaction? If not, does the other side know the key, and who clears up after a crash?
5. What does the customer see when the last attempt has failed?

## Pitfalls at work

The steps above show a key while it works. This section is about the days when it doesn't. Each heading is a question that somebody with experience asks when they read code that tries again. Ask it of your own program first. Then read what it finds.

### What exactly does the key name?

**It shows itself like this.** A shop saves every answer of the bank under the key of the purchase, also a "card declined", exactly as this page said. Since then, support hears a new complaint: "My first card was refused. I typed in another one, and it was refused as well. Then a third. I gave up." The bank has seen only the first card.

A saved no is right. The trouble is what the key names. "This one purchase" was a good answer as long as a purchase had one try. With a second card, there are three things, and they need three names:

- **the order:** what the customer wants, and what must be paid for at most once
- **a payment:** one attempt to pay the order, with one card and one amount
- **a request:** one message over the network, which may be sent five times

The key belongs to the middle one. Every *request* for the same payment carries the same key. A new card is a new *payment*, so it gets a new key. And one rule holds the three together: an order may have at most one payment that is not a no.

```python
# This one stands alone.
def bank(card: str) -> str:
    return "declined" if card == "old card" else "receipt"


class Shop:
    def __init__(self) -> None:
        self.answers: dict[str, str] = {}  # key -> what the bank said
        self.newest: dict[str, str] = {}  # order -> key of its last payment
        self.asked = 0

    def ask_once(self, key: str, card: str) -> str:
        if key not in self.answers:
            self.asked += 1
            self.answers[key] = bank(card)
        return self.answers[key]

    def pay_v1(self, order: str, card: str) -> str:
        return self.ask_once(order, card)  # the key names the order

    def pay_v2(self, order: str, payment: int, card: str) -> str:
        key = f"{order}/payment-{payment}"  # the key names one payment
        before = self.newest.get(order, key)
        if before != key and self.answers.get(before) != "declined":
            return "refused: this order has a payment that is not a no"
        self.newest[order] = key
        return self.ask_once(key, card)


if __name__ == "__main__":
    shop = Shop()
    print("v1, the old card:  ", shop.pay_v1("order-17", "old card"))
    print("v1, another card:  ", shop.pay_v1("order-17", "new card"))
    print("   the bank was asked", shop.asked, "time")

    shop = Shop()
    print("v2, the old card:  ", shop.pay_v2("order-17", 1, "old card"))
    print("v2, another card:  ", shop.pay_v2("order-17", 2, "new card"))
    print("v2, the same again:", shop.pay_v2("order-17", 2, "new card"))
    print("v2, a third card:  ", shop.pay_v2("order-17", 3, "third card"))
    print("   the bank was asked", shop.asked, "times")
```

```text
v1, the old card:   declined
v1, another card:   declined
   the bank was asked 1 time
v2, the old card:   declined
v2, another card:   receipt
v2, the same again: receipt
v2, a third card:   refused: this order has a payment that is not a no
   the bank was asked 2 times
```

In `pay_v1`, the second card got the first card's answer out of the memory, and the bank was never asked. `pay_v2` asks the bank for the new card, answers a repeat from the memory, and refuses a third payment because the order is paid.

Look at the test in `pay_v2` once more: the payment before must be a *no*. An answer that is still missing is not a no. If the first card's request is somewhere on the way, a second payment must wait, or the customer may pay with both cards.

**What to do.** Say for each key which of the three it names, in a comment at the place where it is made. If the answer is "the order", ask what happens when the customer changes something and tries again. If the answer is "the request", you have a new key for every try, and no protection at all.

**The question:** "what may the customer change between two tries, and does the key change with it?"

### How many layers try again, and do they know of each other?

**It shows itself like this.** A database gets slow for a minute, and nine calls in ten fail. After that minute, all should be well again. Instead the database is flooded, fails completely, and stays down for half an hour after its own trouble is long over.

Every layer of the system was written by somebody who had read that a careful program tries again. So the app tries three times. The service that it calls tries three times. The library for the database, which nobody configured, tries three times by default. Each layer tries again only when the layer below has given up, so the tries multiply.

```python
# This one stands alone.
def reach_the_bottom(fails: float, tries: list[int]) -> float:
    """Calls that reach the database for one click, on average.

    fails: the share of calls to the database that fail.
    tries: how often each layer tries, from the bottom layer up.
    """
    calls, chance = 1.0, fails  # one call, and its chance to fail
    for times in tries:
        # a layer tries again only after a failure of the layer below
        calls = calls * sum(chance**n for n in range(times))
        chance = chance**times
    return calls


if __name__ == "__main__":
    print("the database fails   every layer tries 3 times   only the top")
    for fails in (0.0, 0.1, 0.5, 0.9, 1.0):
        each = reach_the_bottom(fails, [3, 3, 3])
        top = reach_the_bottom(fails, [1, 1, 3])
        print(f"   {fails:4.0%} of the time {each:18.1f} {top:22.1f}")
```

```text
the database fails   every layer tries 3 times   only the top
     0% of the time                1.0                    1.0
    10% of the time                1.1                    1.1
    50% of the time                2.0                    1.8
    90% of the time                9.4                    2.7
   100% of the time               27.0                    3.0
```

At 10%, nobody notices anything. At 90%, each click sends nine calls to a database that is already in trouble, and when it is down, 27. The load is highest exactly when the database can bear it least, and that is why it doesn't come back. With one layer that tries, the worst case is three.

**What to do.**

- **One layer tries again:** the one that holds the key and knows what the user is waiting for. All the others fail quickly and pass the error up. Look for layers that you didn't write: the HTTP library, the database driver, the load balancer, and the person, who presses the button once more.
- **Give the tries a budget.** For example: tries may be at most a tenth of all calls in the last minute. Then a healthy system still hides single failures, and a sick one gets at most 10% more load, not 2,600%.
- **Hand the remaining time down.** The first caller knows how long the user will wait. Each layer passes on what is left of it, and nobody starts work for a caller who has already gone.

**The question:** follow one click down to the last machine and write the number of tries beside each arrow. Then multiply them.

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**Is this message a state or a change?** A swimming pool sends its water temperature to a board every 5 seconds over a radio link that loses one message in 200. An adviser wants every message confirmed, numbered and repeated until it arrives.

About 86 of the day's 17,280 messages are lost, and nobody notices: the next one comes 5 seconds later and replaces it. A message that says how something *is*, and that is replaced soon, needs no receipt, no repeat and no line. The adviser's plan makes it worse. After three hours without a link, 2,160 old values wait in the line and go out first, one a second, while a new one joins every 5 seconds. The line shrinks by 0.8 a second, so the board shows old temperatures for 2,160 / 0.8 = 2,700 seconds, which is 45 minutes. Without the plan, the right value is there after 5 seconds. Here, doing nearly nothing is right. The one thing to add is that the board shows how old its value is, because an old number looks like a fresh one.

A message that says what *changed* is another matter. "One person came in" must not be lost, or the count is wrong for the rest of the day. The smallest repair is to turn the change into a state: the gate sends its total, "812 came in so far today", every few seconds. A lost message is healed by the next one, and one that arrives twice does no harm. And something that is said once, such as "too much chlorine", has to be repeated until it is confirmed, or sent as a state all the time, with silence as an alarm of its own.

**The client can't send a key. How wide is my guess?** For old apps that can't be changed, the server can only guess that "same customer, same amount, a moment later" is a repeat. Every guess also swallows real purchases: a second coffee for a friend gets the answer "paid" and costs nothing. So make the window no wider than the client's own repeats. If the old app tries again after 10 and after 20 seconds, 30 seconds cover it, and 5 minutes swallow far more second coffees than they stop double charges. Count both sides in money, and count what the rule still swallows after the change.

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>An app sends "pay for the basket" with a key that it makes when the basket page opens. A customer presses "pay", the answer is slow, they add one more book and press "pay" again. They get the book, and they were charged the old amount.</summary>

*What exactly does the key name?* It names the page, and the basket changed under it. The second request carried the same key, so the server answered it from its memory: "paid, 40 euros". A changed basket is a new payment and needs a new key. And the server should not trust the app on this: keep a fingerprint of the request next to the key, such as the amount and the list of articles. The same key with another fingerprint is an error to report, never an old answer to repeat. Before the new payment starts, the first one needs its final answer, or the customer pays for both baskets.

</details>

<details class="check" markdown="1">
<summary>A service calls a supplier with a time limit of two seconds and three tries. On most days an answer takes half a second. On the day of a sale, an answer takes three seconds. The supplier's load triples, and the service gets no answers at all.</summary>

*How many layers try again?* Only one, and it is enough. Each call needs three seconds and is given up after two. The supplier still finishes the work, for nobody. Then the same work is asked for a second and a third time. So the supplier does three times the work, and no answer is ever heard. A limit below the time that a good answer takes turns every call into three. Set the limit from what you have measured on a busy day, as [Step 7](#step-7-pick-the-timeout-on-purpose) says. Send a key, so that the second try finds the first one's work and waits for it. And stop trying when most calls fail: then more tries can't help.

</details>

<details class="check" markdown="1">
<summary>A phone app keeps messages that could not be sent and tries again when there is a network. The server remembers keys for 24 hours. A user comes back from two weeks in the mountains, and their friends get one message twice: once from before the trip, when only the answer got lost, and once now.</summary>

This is exercise 2 of this page, met at work. The repeat was on its way for fourteen days, and the server forgot the key after one. A key has to be remembered for longer than a repeat can be under way. Count every place where a request can wait: the phone's own store, a queue, a job that is retried for days. Either remember keys for longer than the longest of them, or make the old request die: put its age into the request, and let the server refuse what is older than its memory with "too old, ask the user".

</details>

## Where it shows up

- **Stripe** accepts an `Idempotency-Key` header on POST requests and replays the stored response for repeats.
- **AWS APIs** take a client token on calls that create resources, such as launching an EC2 instance.
- **Kafka's idempotent producer** tags each batch with a producer id and a sequence number, and the broker, Kafka's name for its server, drops duplicates.
- **HTTP itself** defines GET, PUT and DELETE as idempotent and POST as not, which is why browsers warn before re-submitting a form.
- **Consensus systems** deduplicate client commands by client id and sequence number. You will see this in [replicated logs](/distributed-systems/consensus/replicated-log/).

## The papers

{% include paper.html id="birrell-1984" %}

{% include paper.html id="saltzer-1984" %}

## Limits

- **The key table grows.** Keys have to expire eventually (Stripe keeps them for at least 24 hours). A retry after expiry is a new request.
- **A claim whose owner has died.** If the work happens outside a transaction, a server can claim a key and crash. The key then says "in progress" for ever, unless it has a time limit, as in the second program above. And a time limit opens a new question: what if the first one was only slow? The page on [locks and leases](/distributed-systems/consensus/locks-and-leases/) answers it.
- **Same key, different request.** A client bug that reuses a key for a different amount should get an error, not the old reply.
- **Retries multiply.** The app calls a service, which calls a second one, which calls the database. If each of the three tries once and then retries three times, one failure at the bottom becomes 4 × 4 × 4 = 64 requests. Let only one layer retry.
- **Side effects outside your database** cannot join your transaction. Step 6 is the best you can do, and it is a choice between two small evils.

## Check yourself

<details class="check">
<summary>Why should the idempotency key identify the purchase and not the HTTP request?</summary>
<p>Each retry is a new HTTP request. If the key changed per request, the server could not tell a retry from a second purchase. The key must stay the same across every attempt at one logical action.</p>
</details>

<details class="check">
<summary>A server charges the card, then crashes before saving the idempotency key. What does the client's retry do, and how do you prevent it?</summary>
<p>The retry finds no key and charges again. If the charge is a row in your own database, save it and the key in one atomic transaction, so that after a crash either both exist or neither does. If a bank takes the money, no transaction reaches it. Then claim the key first and pass it on to the bank, so that the bank recognizes the repeat.</p>
</details>

<details class="check">
<summary>A server has a table of keys, and stores each key together with the finished work. A customer still gets two parcels, and no machine has crashed. How?</summary>
<p>The first request was slow. The client gave up waiting and sent the same key again, while the first request was still at work and had stored nothing yet. Both found no key, and both did the work. The key must be claimed before the work begins.</p>
</details>

<details class="check">
<summary>All clients retry after a fixed 1 second. The server was down for 30 seconds and comes back. What happens, and what fixes it?</summary>
<p>All the clients whose connections broke at the same moment also retry at the same moment, and again one second later, in waves that can knock the server over again. Exponential backoff with random jitter spreads the retries out in time.</p>
</details>

<details class="check">
<summary>TCP guarantees delivery. Why do you still need application-level retries and keys?</summary>
<p>TCP guarantees bytes reach the other machine's network stack while the connection lives. It says nothing if the connection breaks, and nothing about whether the application processed the request. Only the application can confirm that, which is the end-to-end argument.</p>
</details>

<details class="check">
<summary>With exponential backoff starting at 100 ms and doubling, capped at 5 attempts, and with a timeout of 500 ms for each attempt, how long after the first failure is the last retry sent, at most? What does full jitter change?</summary>
<p>The waits are 100, 200, 400 and 800 ms before the second to fifth attempts: 1.5 seconds in total. Attempts two, three and four may each use up their 500 ms as well, so it is 3 seconds. People often forget the timeouts in this sum. With long timeouts they are the largest part of it. With full jitter each wait is a random time between zero and that value, so on average the waits are about half as long, and, more to the point, a thousand clients that failed together no longer retry together.</p>
</details>
