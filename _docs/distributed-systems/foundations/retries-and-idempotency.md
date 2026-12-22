---
title: Timeouts, Retries and Idempotency
description: How to call another machine safely when you can never be sure the call arrived. Delivery guarantees, idempotency keys, backoff with jitter, and why "exactly once" is something you build at the ends.
kind: concept
level: Beginner
time: 19 min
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

## Building the idea

### Step 1: Three delivery guarantees

- **At most once.** Send it and never retry. The request may be lost.
- **At least once.** Retry until you get an answer. The request may run several times.
- **Exactly once.** The one everybody wants. The two generals problem says you cannot have it at the level of message delivery.

What you can have is **exactly-once effect**: deliver at least once, and make repeats harmless.

### Step 2: Some operations are already harmless to repeat

An operation is **idempotent** if doing it twice leaves the same result as doing it once.

| Idempotent | Not idempotent |
| --- | --- |
| `set balance = 50` | `balance = balance - 50` |
| `delete order 17` | `append "paid" to the log` |
| `PUT /users/7` | `POST /payments` |

If you can phrase the request as "make it so" instead of "change it by", you are done.

### Step 3: Make anything idempotent with a key

For the rest, the client invents a unique **idempotency key** for the action (not for the attempt) and sends it with every retry. The server keeps a table of keys it has completed, with the reply it gave.

```text
first time it sees key K:   do the work, store (K, reply), send reply
any later time:             skip the work, send the stored reply
```

One rule makes or breaks this: **the work and the key must be saved together, atomically.** If the server charges the card and crashes before recording the key, the retry charges again. In practice that means one database transaction for both.

### Step 4: Pick the timeout on purpose

Too short, and healthy-but-busy servers are treated as dead, which adds retries exactly when the server is struggling. Too long, and users stare at a spinner. A reasonable start is a little above the slowest normal response you see (for example the 99.9th percentile, the time that only one request in a thousand exceeds). Pass a **deadline** along with the request so downstream services stop working on something the caller has already given up on.

### Step 5: Retry politely

A thousand clients that all retry after exactly one second hit the server as a synchronized wave, again and again.

- **Exponential backoff.** Wait 100 ms, then 200, then 400, up to a cap.
- **Jitter.** Wait a random time between zero and that value, so clients spread out.
- **Limits.** Cap the number of attempts, and retry only errors that can be transient. A "card declined" will be declined again.

Retries protect one client and endanger the whole system. The page on [overload](/distributed-systems/operations/overload/) shows how they turn a blip into an outage.

### Step 6: Only the ends can know

TCP already retransmits lost packets. Why isn't that enough? Because TCP's job ends when bytes reach the other machine's operating system. It knows nothing about whether your application charged the card, or crashed one line before. Only the two applications at the ends know what "done" means, so only they can guarantee it. This is the **end-to-end argument**, and it is why every layer of reliability below you still leaves you needing idempotency keys.

## What people get wrong

- **"Our queue guarantees exactly-once delivery."** Read the small print. It delivers at least once and deduplicates within its own boundary. The moment your handler does something outside that boundary, a redelivery does it again.
- **"A new key for every attempt."** The key identifies what the user meant, one purchase, and must be chosen before the first attempt. A fresh key per retry tells the server that each retry is a new purchase.
- **"Record the key, then do the work."** Or the other way round. Either order has a crash point between the two that leaves them disagreeing. They must be saved in one atomic step.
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

You will build a payment server, a network that loses replies, and a client that retries. Then you will add a few lines to the server that make retrying safe. The whole thing is under forty lines.

### Build 1: A server with a side effect

Start with the server at its simplest: it adds to a running total and returns a receipt. The total stands for money taken from a customer.

```python
class PaymentServer:
    def __init__(self) -> None:
        self.charged = 0
        self.completed: dict[str, str] = {}  # idempotency key -> stored reply
```

`charged` is the side effect, the thing that must not happen twice. `completed` is empty for now. It becomes the table of requests already handled.

### Build 2: A network that loses the reply

The dangerous failure is the one where the work happens and the answer does not come back. Model exactly that: always run the request, then maybe throw the reply away.

```python
def call(server: PaymentServer, amount: int, key: str | None, reply_lost: bool) -> str | None:
    reply = server.charge(amount, key)  # the request arrived and ran
    return None if reply_lost else reply  # None is what a timeout looks like
```

Returning `None` stands for a timeout. The caller cannot tell it apart from a lost request, even though here the request always ran.

### Build 3: A client that retries

A caller that hears nothing has one sensible move: ask again. Loop until a reply arrives and count the attempts.

```python
def charge_with_retries(server: PaymentServer, amount: int, key: str | None, lost_replies: int) -> int:
    """Retry until a reply gets through. Returns the number of attempts."""
    attempt = 0
    while True:
        attempt += 1
        reply = call(server, amount, key, reply_lost=attempt <= lost_replies)
        if reply is not None:
            return attempt
```

`lost_replies=2` means the first two replies vanish and the third gets through. Run this against the simple server with no key and the customer pays three times.

### Build 4: Make the server remember

The fix is on the server. The client attaches a unique name to the request, an **idempotency key**, and sends the same key on every retry. The server looks the key up before doing anything.

```python
    def charge(self, amount: int, key: str | None = None) -> str:
        if key is not None and key in self.completed:
            return self.completed[key]  # a repeat: answer without charging
        self.charged += amount  # the side effect
        reply = f"receipt for {amount}"
        if key is not None:
            self.completed[key] = reply  # saved together with the charge
        return reply
```

Two lines do the work. The lookup at the top answers a repeat from the table without charging. The save at the bottom records the reply under the key. In a real system those two writes, the charge and the key, must commit in one database transaction. If the server could crash between them, a retry would find no key and charge again.

### Build 5: Compare

Same client, same lost replies, with and without a key.

```python
for label, key in [("no key", None), ("with key", "order-42")]:
    server = PaymentServer()
    attempts = charge_with_retries(server, 50, key, lost_replies=2)
    print(f"{label:9} attempts: {attempts}  customer charged: {server.charged}")
```

### Check it

- Without a key: 3 attempts, charged 150. With a key: 3 attempts, charged 50.
- Call `charge` twice with the same key and different amounts. The second call returns the first receipt. Decide whether that is right. Real services reject a reused key whose request body differs, and you can add that check in two lines.
- Break it on purpose: generate a fresh key inside the retry loop. Each attempt now looks new and the protection is gone. The key must be chosen once, before the first attempt.

### Take it further

1. Add the sleep the comment describes: exponential backoff with jitter. "Backoff" means waiting longer after each failure, and "jitter" means adding randomness so that many clients do not retry at the same instant.
2. Give keys an expiry time and a clock. Show a retry that arrives after expiry being charged again, and think about how long is long enough.
3. Split `charge` into two steps with a crash point between "add to total" and "save key". Show the double charge, then make the two steps atomic by building the new state first and swapping it in with one assignment.
4. Put it on a real socket: `http.server` for the server, `urllib` with a timeout for the client, and an `Idempotency-Key` header.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
client:
    key = new unique id for this purchase
    for attempt in 1..max_attempts:
        reply = send(charge, amount, key) with timeout
        if reply arrived: return reply
        sleep random(0, min(cap, base * 2^attempt))
    give up and report "unknown"

server, on charge(amount, key):
    in one transaction:
        if key in completed: return completed[key]
        take the money
        completed[key] = reply
    return reply
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
class PaymentServer:
    def __init__(self) -> None:
        self.charged = 0
        self.completed: dict[str, str] = {}  # idempotency key -> stored reply

    def charge(self, amount: int, key: str | None = None) -> str:
        if key is not None and key in self.completed:
            return self.completed[key]  # a repeat: answer without charging
        self.charged += amount  # the side effect
        reply = f"receipt for {amount}"
        if key is not None:
            self.completed[key] = reply  # saved together with the charge
        return reply


def call(server: PaymentServer, amount: int, key: str | None, reply_lost: bool) -> str | None:
    reply = server.charge(amount, key)  # the request arrived and ran
    return None if reply_lost else reply  # None is what a timeout looks like


def charge_with_retries(server: PaymentServer, amount: int, key: str | None, lost_replies: int) -> int:
    """Retry until a reply gets through. Returns the number of attempts."""
    attempt = 0
    while True:
        attempt += 1
        reply = call(server, amount, key, reply_lost=attempt <= lost_replies)
        if reply is not None:
            return attempt
        # Timed out. We cannot know whether it ran, so we try again.
        # Real code sleeps here: random.uniform(0, min(cap, base * 2**attempt))


if __name__ == "__main__":
    for label, key in [("no key", None), ("with key", "order-42")]:
        server = PaymentServer()
        attempts = charge_with_retries(server, 50, key, lost_replies=2)
        print(f"{label:9} attempts: {attempts}  customer charged: {server.charged}")
```

</div>
</div>

Output:

```text
no key    attempts: 3  customer charged: 150
with key  attempts: 3  customer charged: 50
```

Two replies were lost, so the client sent the request three times. Without a key the customer paid three times. With a key the second and third attempts were recognised and answered from the table.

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
- **Check-then-act races.** Two retries arriving together can both find the key missing. The lookup and the insert must be one atomic step, such as a unique constraint. This is the [check-then-act race](/distributed-systems/concurrency/threads-and-races/) from the concurrency stage in a new place.
- **Same key, different request.** A client bug that reuses a key for a different amount should get an error, not the old reply.
- **Retries multiply.** Three layers that each retry three times turn one failure into 27 requests.
- **Side effects outside your database.** Sending an email or calling a third party cannot join your transaction. Pass your key through to them, or accept that the effect may happen more than once.

## Check yourself

<details class="check">
<summary>Why should the idempotency key identify the purchase and not the HTTP request?</summary>
<p>Each retry is a new HTTP request. If the key changed per request, the server could not tell a retry from a second purchase. The key must stay the same across every attempt at one logical action.</p>
</details>

<details class="check">
<summary>A server charges the card, then crashes before saving the idempotency key. What does the client's retry do, and how do you prevent it?</summary>
<p>The retry finds no key and charges again. Prevent it by saving the charge and the key in one atomic transaction, so that after a crash either both exist or neither does.</p>
</details>

<details class="check">
<summary>All clients retry after a fixed 1 second. The server was down for 30 seconds and comes back. What happens, and what fixes it?</summary>
<p>Every waiting client retries in the same instant, and again one second later, in synchronized waves that can knock the server over again. Exponential backoff with random jitter spreads the retries out in time.</p>
</details>

<details class="check">
<summary>TCP guarantees delivery. Why do you still need application-level retries and keys?</summary>
<p>TCP guarantees bytes reach the other machine's network stack while the connection lives. It says nothing if the connection breaks, and nothing about whether the application processed the request. Only the application can confirm that, which is the end-to-end argument.</p>
</details>

<details class="check">
<summary>With exponential backoff starting at 100 ms and doubling, capped at 5 attempts, how long after the first failure is the last retry sent, at most? What does full jitter change?</summary>
<p>The waits are 100, 200, 400 and 800 ms before the second to fifth attempts: 1.5 seconds in total. With full jitter each wait is a random time between zero and that value, so on average the total is about half, and, more to the point, a thousand clients that failed together no longer retry together.</p>
</details>
