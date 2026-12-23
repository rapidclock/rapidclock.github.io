---
title: "Load balancers"
description: Spread the work over many machines, survive the death of one of them, and learn who is really speaking when you see a 502.
level: Advanced
time: 25 min
prereqs:
  - /networking/services/http/
  - /networking/transport/tcp-connections/
  - /networking/ip/nat/
next:
  - /networking/design/topologies/
papers:
  - eisenbud-2016
---

## The problem

Your web server manages 400 requests per second. Next week there will be 1,000. You buy two more. Now you have three servers with three addresses, and your users know only one name.

And there is a second problem, which will turn out to be the more important one. On Thursday night one of the three crashes. **How do users reach a machine that is alive, without anyone having to get up?**

## Building the idea

### Step 1: DNS alone is not enough

The first idea: give the name three addresses. DNS returns all of them, and each browser takes one.

That does spread the work. But when a server dies, its address stays in everyone's [notes](/networking/services/dns-in-practice/) until the TTL runs out. A third of the users see an error for minutes. And DNS does not know how busy a server is.

So you need someone in between who makes the decision anew **for each connection**.

### Step 2: One address, many machines behind it

A **load balancer** owns the address that everybody knows. Behind it stands a group of servers, the **pool**. There are two ways to pass on work, and they are named after the [layers](/networking/foundations/layers/):

**Layer 4** looks only at addresses and ports. It rewrites the destination and passes the packets on, like [NAT](/networking/ip/nat/) in the other direction. The TCP connection exists between the user and the server. It is fast, and works for every protocol. It cannot say "this path to that server", because it does not read any paths.

**Layer 7** speaks the protocol itself, nearly always HTTP. The user's connection ends here, TLS included. The balancer reads the request, decides, and asks a server through a connection of its own. So it is a **reverse proxy**. It can do a lot: different paths to different servers, a second try, compression, error pages.

The price: the servers see the *balancer's* address as the sender. So it writes the real one into a header, `X-Forwarded-For`. Only believe this header if it comes from your own balancer, because any user can send one too.

### Step 3: Who gets the next one?

- **In turn** (round robin): a, b, c, a, b, c. Good if all servers and all requests are about equal.
- **Fewest open requests** (least connections): whoever has the least to do. If one server is slow, its requests stay open longer, and it automatically gets fewer.
- **By user**: the same user always goes to the same server. This is needed if the server keeps something in its memory, such as a shopping basket. It is called a **sticky session**, and it makes everything harder. Better to keep the basket in a shared database.

If you assign by user, *how* you calculate matters. "User number modulo number of servers" has a nasty property. If you go from four servers to three, three quarters of all users get a different one, and not just the quarter whose server is gone. There are better methods that move only this quarter. The [consistent hashing page](/distributed-systems/scaling/consistent-hashing/) explains them.

### Step 4: Who is alive?

Every few seconds the balancer asks each server: "Are you well?" This is the **health check**. If it fails several times in a row, the server is taken out of the pool.

What should it ask?

- **Is the port open?** Then a program that hangs still counts as healthy.
- **Does `/health` give a 200?** Better. But if `/health` itself asks the database, and the database is slow for three seconds, then **all** servers are taken out at the same moment. A small problem has become a total failure.

So ask whether *this server* can work, not whether the whole world is in order.

Between the crash and the decision there is a gap: with a check every 5 seconds and three failures, 10 to 15 seconds. During this time, a third of the users see an error. A second try on another server closes this gap, but only for requests that you may repeat. "Show the page" yes, "transfer 100 euros" no.

### Step 5: The remaining ones must be able to carry it

If one of three servers fails, the other two get half as much again. At 60 % load before, that makes 90 %. At 70 % it makes 105 %, and the next one falls, and then the last one.

So plan like this: *n* servers must be enough even when one is missing. With three, each may carry at most 66 %. With ten, 90 %.

### Step 6: And who watches the watchman?

Now everything hangs on the balancer. So there are two of them, which share one address. They send each other a sign of life every second. If the first is silent, the second takes over the address and tells the network with a [gratuitous ARP](/networking/link/arp/): "192.0.2.80 is now with me." The best known protocol for this is **VRRP**.

Really large sites give many balancers the same address in many places, by [anycast](/networking/ip/broadcast-multicast-anycast/).

## What people get wrong

- **"The balancer makes the site faster."** It makes it bigger and tougher. A single request takes a little longer.
- **"502 comes from my server."** It comes from the balancer, and it is *about* your server. The table below shows the difference.
- **"All servers are at 50 %, so we have room."** Not if one of only two fails.
- **"The user's address is in the connection."** Behind a layer 7 balancer it is the balancer's address. If you block it, you block everyone.
- **"The health check is green, so all is well."** It is green for the question that it asks.

## Try it yourself

{% include viz.html type="lb-queue" title="Who gets the next request?" %}

1. Take turns, with one slow server. What happens to a third of the users?
2. Now choose "fewest open requests". Who told the balancer that c is slow?
3. "Always the same server per user", with equal servers. Why is b still overloaded?

And this is what goes on in the two kinds of balancers:

{% include viz.html type="net-scene" group="balance" title="Layer 4, layer 7, and a dead server" %}

## See it for real

In the lab, three small servers stand behind web. Each says its name, and what it knows about the visitor. First through nginx as a layer 7 balancer:

```text
laptop$ for i in 1 2 3 4; do curl -s http://192.0.2.80:8080/; done
server a, connection from 10.0.0.254, X-Forwarded-For: 203.0.113.2
server b, connection from 10.0.0.254, X-Forwarded-For: 203.0.113.2
server c, connection from 10.0.0.254, X-Forwarded-For: 203.0.113.2
server a, connection from 10.0.0.254, X-Forwarded-For: 203.0.113.2
```

a, b, c, in turn. For the servers, the connection comes from 10.0.0.254, the balancer. The laptop's address (or rather the office's NAT) is only in the header.

And now at layer 4, with a single line of nftables:

```text
web$ nft list table ip lb
table ip lb {
	chain pre {
		type nat hook prerouting priority dstnat; policy accept;
		tcp dport 8081 dnat to numgen inc mod 2 map { 0 : 10.0.0.1, 1 : 10.0.0.3 }:8000
	}
}
laptop$ for i in 1 2 3 4; do curl -s http://192.0.2.80:8081/; done
server a, connection from 203.0.113.2, X-Forwarded-For: None
server c, connection from 203.0.113.2, X-Forwarded-For: None
server a, connection from 203.0.113.2, X-Forwarded-For: None
server c, connection from 203.0.113.2, X-Forwarded-For: None
```

Here the server sees the real address, and there is no header, because nobody has read the request. The notes of the kernel show who was given to whom:

```text
web$ conntrack -L -p tcp --dport 8081
tcp 6 117 TIME_WAIT src=203.0.113.2 dst=192.0.2.80 sport=57100 dport=8081 src=10.0.0.1 dst=203.0.113.2 sport=8000 dport=57100 [ASSURED] mark=0 use=1
tcp 6 114 TIME_WAIT src=203.0.113.2 dst=192.0.2.80 sport=57080 dport=8081 src=10.0.0.1 dst=203.0.113.2 sport=8000 dport=57080 [ASSURED] mark=0 use=1
```

The first half is what the user sent, and the second half is who really answered.

Now the errors. A pool whose only server has nothing listening, and a server that thinks for 5 seconds while the balancer waits for only 2:

```text
laptop$ curl -s -o /dev/null -w "%{http_code} after %{time_total} s\n" http://192.0.2.80:8080/dead
502 after 0.111846 s
laptop$ curl -s -o /dev/null -w "%{http_code} after %{time_total} s\n" http://192.0.2.80:8080/slow
504 after 2.099900 s
```

502 at once, 504 after two seconds. The two numbers tell different stories, and the balancer's own log says it in words:

```text
web$ tail -2 /var/log/nginx/error.log
[error] connect() failed (111: Connection refused) while connecting to upstream, upstream: "http://10.0.0.1:9999/dead"
[error] upstream timed out (110: Connection timed out) while reading response header from upstream, upstream: "http://10.0.0.2:8000/slow"
```

(Shortened.)

## Build it by hand

You will build a balancer with two ways to choose, health checks, a second try and a gentle way to take a server out. Then you will compare two ways of assigning users. It is about 80 lines.

### Build 1: A server, and what is believed about it

```python
@dataclass
class Server:
    name: str
    works: bool = True
    open: int = 0                                    # requests being worked on
    failed: int = 0                                  # health checks in a row
    healthy: bool = True                             # what the balancer believes
    draining: bool = False                           # finish what you have, and get nothing new
```

`works` is the truth, and `healthy` is the balancer's belief. The whole difficulty lies in the time between them.

### Build 2: Who is next?

```python
@dataclass
class Balancer:
    servers: list[Server]
    turn: int = 0
    notes: dict[str, str] = field(default_factory=dict)

    def usable(self) -> list[Server]:
        return [s for s in self.servers if s.healthy and not s.draining]

    def in_turn(self) -> Server | None:
        up = self.usable()
        self.turn += 1
        return up[self.turn % len(up)] if up else None

    def least_open(self) -> Server | None:
        return min(self.usable(), key=lambda s: s.open, default=None)
```

### Build 3: A request and a check

```python
def request(self, choose, retry: bool = False) -> int:
    """Returns what the user sees."""
    s = choose()
    if s is None:
        return 503                               # nobody left to ask
    if s.works:
        return 200
    if retry:                                    # only for requests that may be repeated!
        other = next((o for o in self.usable() if o is not s), None)
        return 200 if other and other.works else 502
    return 502

def check(self, falls: int = 3) -> list[str]:
    """The health check. One failure is an accident, three are a fact."""
    news = []
    for s in self.servers:
        s.failed = 0 if s.works else s.failed + 1
        now = s.failed < falls
        if now != s.healthy:
            s.healthy = now
            news.append(f"{s.name} {'is back' if now else 'taken out'}")
    return news
```

### Build 4: Always the same server

```python
def by_remainder(user: str, servers: list[str]) -> str:
    return servers[number(user) % len(servers)]


def by_score(user: str, servers: list[str]) -> str:
    """Rendezvous hashing: each server gets a score for this user. The best one wins."""
    return max(servers, key=lambda s: number(user + s))


def number(text: str) -> int:
    return int(hashlib.sha256(text.encode()).hexdigest()[:12], 16)


def moved(choose, before: list[str], after: list[str], users: int = 10_000) -> float:
    return sum(choose(f"user{u}", before) != choose(f"user{u}", after) for u in range(users)) / users
```

### Build 5: Server b dies

```python
for retry in (False, True):
    lb = Balancer([Server("a"), Server("b"), Server("c")])
    print(f"b dies at second 7. A check every 5 s, {'with' if retry else 'without'} a second try")
    seen: Counter = Counter()
    for second in range(30):
        if second == 7:
            lb.servers[1].works = False
        if second % 5 == 0 and (news := lb.check()):
            print(f"  second {second}: {', '.join(news)}")
        for _ in range(10):
            seen[lb.request(lb.in_turn, retry)] += 1
    print("  what users saw:", dict(seen))

lb = Balancer([Server("a"), Server("b")])
lb.servers[0].draining = True
print("\na is to be updated:", Counter(lb.in_turn().name for _ in range(6)), "new requests")
for s in lb.servers:
    s.healthy = False
print("all are down:", lb.request(lb.in_turn))

four, three = ["a", "b", "c", "d"], ["a", "b", "c"]
print("\nd is taken out. Users who suddenly have a different server:")
print(f"  by remainder {moved(by_remainder, four, three):.0%}, by score {moved(by_score, four, three):.0%}")
```

### Check it

```text
b dies at second 7. A check every 5 s, without a second try
  second 20: b taken out
  what users saw: {200: 257, 502: 43}
b dies at second 7. A check every 5 s, with a second try
  second 20: b taken out
  what users saw: {200: 300}

a is to be updated: Counter({'b': 6}) new requests
all are down: 503

d is taken out. Users who suddenly have a different server:
  by remainder 74%, by score 25%
```

- b dies at second 7 and is taken out at second 20. In between are 13 seconds, with a third of the requests lost: 43 errors.
- With a second try, users notice nothing.
- `draining` is how you update a server without anyone noticing: no new requests, wait until the old ones are finished, then restart.
- When one of four goes, "by remainder" moves three quarters of the users, and "by score" only the quarter that has to move.
- **Break it on purpose:** in the main part, call `lb.check(falls=1)`. b is out after 3 seconds instead of 13. That looks better. Now let every server fail for a single second now and then. The balancer throws out healthy servers all the time.

### Take it further

1. Let the servers have a limit of 40 requests per second each, and send 100. What happens when b dies?
2. A server that has just been restarted has empty caches and is slow. Give it only a little work at first (**slow start**).
3. If more than half of all servers seem to be ill, it is probably the check that is ill. Some balancers then ignore it and use all of them. Build this rule.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
for each connection (layer 4) or request (layer 7):
  pool = servers that are healthy and not being emptied
  empty?             503
  pick:  in turn, or fewest open, or by user
  refused / broken?  if it may be repeated: once more with another one; else 502
  no answer in time? 504

every 5 seconds, for each server:
  well?  failures = 0        ill?  failures + 1
  3 in a row: take it out.   Well again a few times: let it back in
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import hashlib
from collections import Counter
from dataclasses import dataclass, field


@dataclass
class Server:
    name: str
    works: bool = True
    open: int = 0                                    # requests being worked on
    failed: int = 0                                  # health checks in a row
    healthy: bool = True                             # what the balancer believes
    draining: bool = False                           # finish what you have, and get nothing new


@dataclass
class Balancer:
    servers: list[Server]
    turn: int = 0
    notes: dict[str, str] = field(default_factory=dict)

    def usable(self) -> list[Server]:
        return [s for s in self.servers if s.healthy and not s.draining]

    def in_turn(self) -> Server | None:
        up = self.usable()
        self.turn += 1
        return up[self.turn % len(up)] if up else None

    def least_open(self) -> Server | None:
        return min(self.usable(), key=lambda s: s.open, default=None)

    def request(self, choose, retry: bool = False) -> int:
        """Returns what the user sees."""
        s = choose()
        if s is None:
            return 503                               # nobody left to ask
        if s.works:
            return 200
        if retry:                                    # only for requests that may be repeated!
            other = next((o for o in self.usable() if o is not s), None)
            return 200 if other and other.works else 502
        return 502

    def check(self, falls: int = 3) -> list[str]:
        """The health check. One failure is an accident, three are a fact."""
        news = []
        for s in self.servers:
            s.failed = 0 if s.works else s.failed + 1
            now = s.failed < falls
            if now != s.healthy:
                s.healthy = now
                news.append(f"{s.name} {'is back' if now else 'taken out'}")
        return news


def by_remainder(user: str, servers: list[str]) -> str:
    return servers[number(user) % len(servers)]


def by_score(user: str, servers: list[str]) -> str:
    """Rendezvous hashing: each server gets a score for this user. The best one wins."""
    return max(servers, key=lambda s: number(user + s))


def number(text: str) -> int:
    return int(hashlib.sha256(text.encode()).hexdigest()[:12], 16)


def moved(choose, before: list[str], after: list[str], users: int = 10_000) -> float:
    return sum(choose(f"user{u}", before) != choose(f"user{u}", after) for u in range(users)) / users


if __name__ == "__main__":
    for retry in (False, True):
        lb = Balancer([Server("a"), Server("b"), Server("c")])
        print(f"b dies at second 7. A check every 5 s, {'with' if retry else 'without'} a second try")
        seen: Counter = Counter()
        for second in range(30):
            if second == 7:
                lb.servers[1].works = False
            if second % 5 == 0 and (news := lb.check()):
                print(f"  second {second}: {', '.join(news)}")
            for _ in range(10):
                seen[lb.request(lb.in_turn, retry)] += 1
        print("  what users saw:", dict(seen))

    lb = Balancer([Server("a"), Server("b")])
    lb.servers[0].draining = True
    print("\na is to be updated:", Counter(lb.in_turn().name for _ in range(6)), "new requests")
    for s in lb.servers:
        s.healthy = False
    print("all are down:", lb.request(lb.in_turn))

    four, three = ["a", "b", "c", "d"], ["a", "b", "c"]
    print("\nd is taken out. Users who suddenly have a different server:")
    print(f"  by remainder {moved(by_remainder, four, three):.0%}, by score {moved(by_score, four, three):.0%}")
```

</div>
</div>

## When it breaks

| What you see | What it means | Where to look |
| --- | --- | --- |
| 502 at once | The server refuses, or hangs up in the middle | Is the program running? `ss -ltn` on the server |
| 503 | The balancer has nobody left | The health checks: why do all of them fail? |
| 504 after exactly 30 or 60 s | The server has not answered in time | The program is slow, or a firewall in between |
| Every third request fails | One of three is broken, and the check does not notice | Ask each server directly, by its address |
| Now and then a 502, under load | The server closes an idle connection just as the balancer uses it | The server's keepalive time must be *longer* than the balancer's |
| All requests go to one server | Sticky, or one large long-lived connection | Layer 7, or shorter connections |
| Users are logged out all the time | Their session lies on another server | Shared sessions |

"Every third" is a wonderful clue. If something fails in a steady pattern, count the machines behind the address.

## The paper behind this

{% include paper.html id="eisenbud-2016" %}

## Check yourself

<details class="check">
<summary>The site is slow for some users. You run <code>curl</code> ten times: 0.05 s, 0.05, 3.1, 0.05, 0.05, 3.1, ... What do you suspect?</summary>
<p>Three servers in turn, one of which is ill. Ask them one by one, directly by address. The health check only wants a 200, and not a fast one.</p>
</details>

<details class="check">
<summary>Two servers at 60 % load each. Is this site safe against the failure of one?</summary>
<p>No. The remaining one would have to do 120 %. You need a third: then each has 40 %, and 60 % if one fails.</p>
</details>

<details class="check">
<summary>After switching to a layer 7 balancer, the login page blocks everyone after five wrong passwords by a single person. Why?</summary>
<p>The page counts wrong attempts per address, and now all of them come from the balancer's address. It has to read <code>X-Forwarded-For</code>, and only if the request really came through the balancer.</p>
</details>

<details class="check">
<summary>The database has a hiccup of four seconds. Your site is down for 30 seconds with 503. Why so long?</summary>
<p>The health check asked the database too, and failed on all servers. The balancer took out everyone at once, and let them back in only after several good checks. The check should test only the server itself.</p>
</details>
