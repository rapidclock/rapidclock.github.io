---
title: "NAT"
description: A hundred machines share one public address. See the small table that makes it work, why it lets answers in and strangers not, and why quiet connections die.
level: Beginner
time: 25 min
prereqs:
  - /networking/ip/routing/
next:
  - /networking/transport/ports-and-udp/
  - /networking/machines/firewalls/
---

## The problem

The office has a hundred machines and has been given one public address by its provider. There are about 3.7 billion usable IPv4 addresses, and there are far more devices than that. Nobody will give the office a hundred.

Inside, the machines use private addresses like 192.168.10.20. Millions of other homes and offices use the very same ones. A packet can leave the office with that source address, but no answer can ever come back to it. **How can a hundred machines with addresses that do not work share one that does?**

## Building the idea

### Step 1: Write another address on the envelope

The router at the edge has both: an inside address, and the public one, 203.0.113.2. So when a packet leaves, it **rewrites the source address** to its own. The answer then comes to the router. It writes the original address back in and passes the packet on.

This is **NAT**, network address translation. Linux calls this form *masquerade*, since the router puts its own mask on everybody.

### Step 2: Whose answer is it?

The laptop and the desk both talk to the same website. Both sets of answers arrive at 203.0.113.2. The router needs something in the packet that tells them apart. The address cannot be it, because it is the same for both.

But every packet also carries **port numbers**. The laptop's program uses port 40000 on its side, say. The website sends its answers to port 40000. So the router can keep a note:

```text
inside                    outside            talking to
192.168.10.20 : 40000  =  port 40000    with 192.0.2.80 : 80
```

An answer for port 40000 belongs to the laptop. Now the desk happens to choose 40000 as well. The router sees that the port is taken, picks another one for the outside, and notes that:

```text
192.168.10.30 : 40000  =  port 31503    with 192.0.2.80 : 80
```

So what everybody calls NAT really translates addresses **and ports**. The table is the heart of it, and everything else on this page follows from the table.

### Step 3: Why nobody can come in

A packet arrives from the internet that is not an answer. There is no note for it. The router has no idea which of the hundred machines should get it. It ends there.

This is why NAT feels like a firewall. It is a side effect and not a protection that somebody designed. A real [firewall](/networking/machines/firewalls/) refuses because of a rule. NAT just does not know where to deliver.

### Step 4: Opening a door

Sometimes you want people to come in, for a server in the office. Then you write a permanent note by hand: *whatever arrives at port 2222 goes to 192.168.20.5, port 22*. This is **port forwarding**, or destination NAT.

Now the *destination* is rewritten on the way in, and the source on the way out. The machine behind it is on the internet, with everything that follows from that.

### Step 5: The notes expire

The table lives in the router's memory. It cannot keep every note for ever, because most programs never say goodbye. So a note that nobody uses is deleted: UDP after half a minute to a few minutes, open TCP connections after a time between some minutes and some days.

Nobody is told. And here is a fault that puzzles people for weeks. A program keeps a database connection open overnight. In the morning it sends a query, and gets no answer. The connection looks fine on both sides. Only the note in the middle is gone.

The cure is a **keepalive**: a tiny message every minute or so that keeps the note fresh.

### Step 6: What it breaks

Some things do not survive translation:

- **Protocols that write addresses into their data.** FTP tells the other side "connect to me at 192.168.10.20". NAT changes the envelope and not the letter. Such protocols need a helper in the router that reads along.
- **Two people behind NAT who want to talk directly,** as in a call or a game. Neither can receive the first packet. The trick is that both send at the same time, so that both routers make a note. It is called hole punching, and it needs a third machine to introduce them.
- **Knowing who it was.** A server's log shows 203.0.113.2 for all hundred people. If you block that address, you block all of them.

Many providers now do NAT once more, for whole towns, because they too have run out of addresses. This is **carrier-grade NAT**. If your router's outside address begins with 100.64 to 100.127, you are behind one, and port forwarding on your own router will not help you.

The real solution is more addresses. That is [IPv6](/networking/ip/ipv6-addresses/), which gives each machine its own again.

## What people get wrong

- **"NAT is a firewall."** It stops strangers by accident. It does not stop anything that goes out, nor anything on the inside.
- **"IPv6 without NAT is unsafe."** Then every machine can be *addressed*. Whether it can be *reached* is decided by the firewall, where it belongs.
- **"One public address allows 65,535 connections."** Per destination. The note contains the other side too, so the same port can serve for a thousand different servers at once.
- **"The server sees my address."** It sees your router's. Websites that show "your IP address" show that one.
- **"I can reach our own server by its public address from inside."** Often not. Your packet goes to the router and comes back in, and many routers do not translate that properly. It works from outside and fails in the office.

## Try it yourself

{% include viz.html type="net-scene" group="nat" title="One address for everybody" %}

1. In the first story, stop when the desk's packet has reached gw. What would go wrong if its port were not changed?
2. In the second, find the difference between a stranger's packet and an answer.
3. In the third, who could have prevented the trouble, and how?

## See it for real

The laptop and the desk are both connected to web. The office router's table, with the tool `conntrack`:

```text
gw$ conntrack -L -p tcp
tcp      6 431998 ESTABLISHED src=192.168.10.20 dst=192.0.2.80 sport=53926 dport=80 src=192.0.2.80 dst=203.0.113.2 sport=80 dport=53926 [ASSURED] mark=0 use=1
tcp      6 431998 ESTABLISHED src=192.168.10.30 dst=192.0.2.80 sport=50078 dport=80 src=192.0.2.80 dst=203.0.113.2 sport=80 dport=50078 [ASSURED] mark=0 use=1
```

Each line has two halves. The first is how the packet looks inside: from 192.168.10.20 to 192.0.2.80. The second is what the answer will look like: from 192.0.2.80 to **203.0.113.2**. `431998` is the number of seconds until the note is deleted. Linux allows an open TCP connection five days.

Web sees one visitor with two connections:

```text
web$ ss -tn
State Recv-Q Send-Q Local Address:Port Peer Address:Port Process
ESTAB 0      0         192.0.2.80:80    203.0.113.2:50078
ESTAB 0      0         192.0.2.80:80    203.0.113.2:53926
```

Now both machines use port 40000. Look at the last port of the second line:

```text
gw$ conntrack -L -p tcp
tcp      6 59 CLOSE_WAIT src=192.168.10.30 dst=192.0.2.80 sport=40000 dport=80 src=192.0.2.80 dst=203.0.113.2 sport=80 dport=40000 [ASSURED] mark=0 use=58
tcp      6 59 CLOSE_WAIT src=192.168.10.20 dst=192.0.2.80 sport=40000 dport=80 src=192.0.2.80 dst=203.0.113.2 sport=80 dport=31503 [ASSURED] mark=0 use=72
```

`sport=40000` inside has become `dport=31503` outside.

The rule that does all this is a single line:

```text
gw$ nft list table ip nat
table ip nat {
	chain postrouting {
		type nat hook postrouting priority srcnat; policy accept;
		ip saddr 192.168.0.0/16 oifname "eth2" masquerade
	}
}
```

In words: whatever comes from 192.168.0.0/16 and leaves through eth2, put your own address on it.

And a door that was opened: port 2222 outside leads to port 22 on the file server. Web can see an SSH server there:

```text
web$ nc -w 2 203.0.113.2 2222 </dev/null | head -1
SSH-2.0-OpenSSH_9.6p1 Ubuntu-3ubuntu13.20
```

```text
gw$ conntrack -L -p tcp --dport 2222
tcp      6 118 TIME_WAIT src=192.0.2.80 dst=203.0.113.2 sport=35000 dport=2222 src=192.168.20.5 dst=192.0.2.80 sport=22 dport=35000 [ASSURED] mark=0 use=1
```

Web talked to 203.0.113.2, port 2222. The answer comes from 192.168.20.5, port 22, and has to be translated back.

## Build it by hand

You will build a translating router that shares one address, lets answers in, turns strangers away and forgets. It is about 40 lines without the tests.

### Build 1: What gets rewritten

```python
@dataclass(frozen=True)
class Packet:
    src: str
    sport: int
    dst: str
    dport: int

    def __str__(self) -> str:
        return f"{self.src}:{self.sport} > {self.dst}:{self.dport}"
```

Four numbers are enough to describe a conversation. They have a name: with the protocol, they are the *five-tuple*.

### Build 2: The table

```python
class Nat:
    def __init__(self, public: str, lifetime: int = 120) -> None:
        self.public, self.lifetime = public, lifetime
        self.out: dict[Packet, int] = {}                         # what went out -> the port we used
        self.back: dict[tuple[int, str, int], Packet] = {}       # (our port, who, their port) -> original
        self.seen: dict[Packet, int] = {}                        # when it was last used
        self.forward: dict[int, tuple[str, int]] = {}            # doors opened on purpose
        self.next_port = 1024
```

Two dictionaries for the two directions. `back` is the important one. It answers the question "whose is this?".

### Build 3: On the way out

```python
def outbound(self, p: Packet, now: int = 0) -> Packet:
    if p not in self.out:
        port = p.sport                                       # keep the port if it is free
        while (port, p.dst, p.dport) in self.back:
            port, self.next_port = self.next_port, self.next_port + 1
        self.out[p] = port
        self.back[port, p.dst, p.dport] = p
    self.seen[p] = now
    return Packet(self.public, self.out[p], p.dst, p.dport)
```

The key contains the other side as well. So two machines may use port 40000 outside at the same time, as long as they talk to different servers.

### Build 4: On the way in

```python
def inbound(self, p: Packet, now: int = 0) -> Packet | None:
    original = self.back.get((p.dport, p.src, p.sport))
    if original and now - self.seen[original] <= self.lifetime:
        self.seen[original] = now
        return Packet(p.src, p.sport, original.src, original.sport)
    if p.dport in self.forward:
        return Packet(p.src, p.sport, *self.forward[p.dport])
    return None                                              # nobody asked for this
```

There are three cases: an answer, a door that is open, and nobody. There is no rule in here that says "refuse strangers". It is what is left over.

### Check it

```text
going out
  192.168.10.20:40000 > 192.0.2.80:80   becomes   203.0.113.2:40000 > 192.0.2.80:80
  192.168.10.30:40000 > 192.0.2.80:80   becomes   203.0.113.2:1024 > 192.0.2.80:80
the answers
  192.0.2.80:80 > 203.0.113.2:40000   becomes   192.0.2.80:80 > 192.168.10.20:40000
  192.0.2.80:80 > 203.0.113.2:1024   becomes   192.0.2.80:80 > 192.168.10.30:40000
a stranger knocks
  198.51.100.66:5555 > 203.0.113.2:22   becomes   None
  with a forwarded port: 198.51.100.66:5555 > 192.168.20.5:22
silence for five minutes, then the server speaks
  after 60 s:  192.0.2.80:80 > 192.168.10.20:40000
  after 360 s: None
5,000 machines, all from port 40000, to one server: 5000 different ports used
```

- The desk's port has changed, and its answer still finds it.
- After 360 seconds of silence the same packet that was welcome before is turned away.
- **Break it on purpose:** remove the `while` loop, so that every connection keeps its port. The desk's packet then goes out from port 40000 like the laptop's, and both answers at port 40000 go to the desk, because its note has overwritten the other.

### Take it further

1. When does it run out? Let the ports go from 1024 to 65535 only, and send 70,000 connections to one server, and then to two.
2. Add *hairpin*: a machine inside talks to the public address, port 2222. What has to be rewritten so that it works?
3. Write the hole-punching trick: two `Nat` objects, a machine behind each, and a third that tells each of them the other's outside port.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
a packet goes out:
  if this conversation is not in the table:
    take its own port, or another if that is taken for this destination
    note: inside address and port, outside port, other side
  source = my public address and the outside port

a packet comes in:
  if (its port, its sender) is in the table and not too old: destination = the note's inside address
  else if this port is forwarded by hand: destination = what the rule says
  else: nobody knows whose it is
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Packet:
    src: str
    sport: int
    dst: str
    dport: int

    def __str__(self) -> str:
        return f"{self.src}:{self.sport} > {self.dst}:{self.dport}"


class Nat:
    def __init__(self, public: str, lifetime: int = 120) -> None:
        self.public, self.lifetime = public, lifetime
        self.out: dict[Packet, int] = {}                         # what went out -> the port we used
        self.back: dict[tuple[int, str, int], Packet] = {}       # (our port, who, their port) -> original
        self.seen: dict[Packet, int] = {}                        # when it was last used
        self.forward: dict[int, tuple[str, int]] = {}            # doors opened on purpose
        self.next_port = 1024

    def outbound(self, p: Packet, now: int = 0) -> Packet:
        if p not in self.out:
            port = p.sport                                       # keep the port if it is free
            while (port, p.dst, p.dport) in self.back:
                port, self.next_port = self.next_port, self.next_port + 1
            self.out[p] = port
            self.back[port, p.dst, p.dport] = p
        self.seen[p] = now
        return Packet(self.public, self.out[p], p.dst, p.dport)

    def inbound(self, p: Packet, now: int = 0) -> Packet | None:
        original = self.back.get((p.dport, p.src, p.sport))
        if original and now - self.seen[original] <= self.lifetime:
            self.seen[original] = now
            return Packet(p.src, p.sport, original.src, original.sport)
        if p.dport in self.forward:
            return Packet(p.src, p.sport, *self.forward[p.dport])
        return None                                              # nobody asked for this


if __name__ == "__main__":
    nat = Nat("203.0.113.2")
    laptop = Packet("192.168.10.20", 40000, "192.0.2.80", 80)
    desk = Packet("192.168.10.30", 40000, "192.0.2.80", 80)

    print("going out")
    for p in (laptop, desk):
        print(f"  {p}   becomes   {nat.outbound(p)}")

    print("the answers")
    for port in (40000, 1024):
        answer = Packet("192.0.2.80", 80, "203.0.113.2", port)
        print(f"  {answer}   becomes   {nat.inbound(answer)}")

    print("a stranger knocks")
    knock = Packet("198.51.100.66", 5555, "203.0.113.2", 22)
    print(f"  {knock}   becomes   {nat.inbound(knock)}")
    nat.forward[22] = ("192.168.20.5", 22)
    print(f"  with a forwarded port: {nat.inbound(knock)}")

    print("silence for five minutes, then the server speaks")
    late = Packet("192.0.2.80", 80, "203.0.113.2", 40000)
    print(f"  after 60 s:  {nat.inbound(late, now=60)}")
    print(f"  after 360 s: {nat.inbound(late, now=360)}")

    crowd = Nat("203.0.113.2")
    ports = {crowd.outbound(Packet(f"10.0.{i // 250}.{i % 250 + 1}", 40000, "192.0.2.80", 443)).sport for i in range(5000)}
    print(f"5,000 machines, all from port 40000, to one server: {len(ports)} different ports used")
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check |
| --- | --- | --- |
| Nobody in the office reaches the internet, but the router does | The NAT rule is missing or names the wrong card | `nft list ruleset`; tcpdump outside shows private source addresses |
| An idle connection is dead after a while | The note expired | Send a keepalive every minute, and see whether it survives |
| Port forwarding does not work from outside | Provider's own NAT, or the server's default route is not this router | Compare the router's outside address with what a website shows |
| It works from outside, not from inside | No hairpin NAT | Use the inside address, or a DNS name that gives it |
| New connections fail at busy times | The table is full | `sysctl net.netfilter.nf_conntrack_count` and `..._max` |
| Calls connect, but there is no sound | Addresses inside the data | Look for private addresses with [tcpdump](/networking/tools/tcpdump/) |

## Check yourself

<details class="check">
<summary>Two laptops in a café open the same website. Its server sees two connections from the same address. How does it keep them apart?</summary>
<p>By the source port. The café's router made sure that the two have different ones. For the server, they are simply two connections from one machine.</p>
</details>

<details class="check">
<summary>You forward port 8080 on your home router to your PC. From a friend's house it does not work. Your router says its outside address is 100.72.3.9. What is the matter?</summary>
<p>100.72.3.9 is in the range that providers use for their own NAT. There is a second translator in front of yours, and it has no note for your friend's packet. You would need a public address from the provider, or IPv6, or a tunnel to a machine that has one.</p>
</details>

<details class="check">
<summary>A chat program works, but messages arrive only when you send something yourself. What do you suspect?</summary>
<p>The note in the NAT table expires between messages. The server's packets are dropped until your program sends something, which makes a new note. The program needs a keepalive that is shorter than the router's time limit.</p>
</details>

<details class="check">
<summary>You run tcpdump on the outside card of your router and see packets with the source 192.168.10.20. What does that tell you?</summary>
<p>They were not translated. The NAT rule is missing or does not match them. No answer will ever come back, because nobody on the internet can route to 192.168.10.20.</p>
</details>
