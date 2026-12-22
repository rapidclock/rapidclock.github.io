---
title: "Firewalls"
description: Read a list of rules as the machine reads it, let answers in and strangers not, and find out whether it was the firewall.
level: Intermediate
time: 30 min
prereqs:
  - /networking/machines/a-packet-in-the-kernel/
  - /networking/ip/nat/
next:
  - /networking/tools/nft/
  - /networking/design/attacks-and-defences/
---

## The problem

A database listens on port 5432. It should answer the office and nobody else. But its server stands on the internet, and within minutes of being switched on, strangers' programs knock on every port that it has.

You could tell the database to be careful. Then you would have to tell the mail program too, and the printer, and the thing in the cellar whose settings nobody knows. **You want one place that decides who may talk to whom, whatever the programs do.**

That place is a **firewall**. It is a list of rules and a packet that is held up against it.

## Building the idea

### Step 1: From top to bottom, and the first one wins

The firewall reads its rules in order. The first one that fits decides, and the rest is not read any more.

So this list does not do what somebody hoped:

```text
1. port 22: drop
2. port 22 from the office: accept
```

Rule 2 will never be used. Special cases come first, and general ones after that.

### Step 2: Forbid everything, and then allow

What happens at the end of the list, if nothing has fitted? The **policy** decides. There are two attitudes:

- **Allow everything except** ... Then you have to know everything that is dangerous, today and tomorrow.
- **Forbid everything except** ... Then you only have to know what you need.

Take the second. If you forget something, somebody complains, and you add it. With the first, nobody complains, and one day you find out.

### Step 3: What about the answers?

The server asks a DNS question. The answer comes from port 53 to port 40511 of the server. No rule allows port 40511. So the firewall drops the answer to its own question!

Early firewalls therefore allowed "everything from port 53" and "everything to ports above 1024". Any attacker can choose their source port, so this was nearly an open door.

The solution is a **memory**. When a connection is allowed, the firewall notes its four numbers. If a packet belongs to a known connection, in either direction, it passes at once. This is called a **stateful** firewall, and the list of notes is called **connection tracking** (conntrack).

So nearly every good list begins with the same line: `ct state established,related accept`. Everything after that is only about *new* connections. `related` covers things that belong to a connection but are not part of it, such as the ICMP message "your packet is too big".

### Step 4: Drop or reject?

There are two ways to say no:

- **drop**: throw it away and say nothing. The other side waits, for a minute or two.
- **reject**: answer with a reset or an ICMP message. The other side knows at once.

From the outside, use drop. It gives strangers no information and costs nothing. **Inside**, use reject. Your colleagues then see "refused" in a millisecond rather than a program that hangs, and you have one mystery less.

For diagnosis this means: `timed out` smells of a firewall. `refused` smells of a program that is not running, but it may also be a polite firewall.

### Step 5: In which place?

From the [last page](/networking/machines/a-packet-in-the-kernel/) you know the paths. A server protects itself in **input**. A router protects those behind it in **forward**. A rule in the wrong chain is not wrong. It just never sees the packet.

There may be several firewalls one after another: one in the laptop, one in the office router, one with the provider or the cloud (there it is called a **security group**), and one on the server. **All** of them have to say yes.

### Step 6: The notes take up room

The list of connections is limited. If it is full, new connections are thrown away, and old ones go on working. A strange picture: SSH works, and new web pages do not open. The kernel writes `nf_conntrack: table full, dropping packet` into its log.

And the notes grow old. After a long silence they are deleted, five days for TCP in Linux, but in many routers and clouds only a few minutes. You know the consequence from [NAT](/networking/ip/nat/): the connection seems to stand, and nothing goes through. After a restart of the firewall it is the same for everyone at once.

There is a trap with two routers. If the question goes through the first and the answer comes back through the second, then the second has never seen the beginning. It says "I do not know this connection" and drops it. This is called **asymmetric routing**, and it is behind many mysterious failures.

## What people get wrong

- **"I have blocked ping, so I am safe."** You are not safer, and you have made every search for a fault harder. If you block *all* ICMP, you also break path MTU discovery, and with IPv6 nearly everything.
- **"I have added the rule, and it does nothing."** Is there one above it that already fits? Is it in the right chain? Was the connection already known?
- **"We have a firewall, so we do not need passwords inside."** One infected laptop is *inside*.
- **"NAT is a firewall."** It stops strangers as a side effect. With IPv6 there is no NAT, and then you find out who had relied on it.
- **"`iptables -L` is empty, so there is no firewall."** The rules may be in nftables, in another table, in the cloud or in the router in front.

## Try it yourself

{% include viz.html type="firewall-rules" title="Hold a packet against the list" %}

1. Take the sensible list and go through all six packets. Before you press Run, say which rule will decide.
2. Which packet suffers from "the wrong order"?
3. "Without a memory" looks shorter and cleaner. What does not work any more?

## See it for real

These are the rules of the lab's office router, in the language of **nftables**, the firewall of today's Linux:

```text
gw$ nft list ruleset
table inet filter {
	chain forward {
		type filter hook forward priority filter; policy drop;
		ct state established,related accept
		ct state invalid drop
		iifname { "eth0", "eth1" } accept
		meta l4proto ipv6-icmp accept
		limit rate 5/second burst 5 packets log prefix "gw-drop: "
	}
}
table ip nat {
	chain postrouting {
		type nat hook postrouting priority srcnat; policy accept;
		ip saddr 192.168.0.0/16 oifname "eth2" masquerade
	}
}
```

Read it aloud. "In the forward path, the policy is drop. What belongs to a known connection is accepted. What is broken is dropped. What comes in from the two office networks (`eth0` and `eth1`) is accepted. ICMP for IPv6 is accepted. Everything else is written into the log, but at most five per second." And then the policy applies.

Now put one on the file server:

```text
files$ nft list table inet guard
table inet guard {
	chain input {
		type filter hook input priority filter; policy drop;
		ct state established,related accept
		iifname "lo" accept
		meta l4proto { icmp, ipv6-icmp } accept
		ip saddr 192.168.10.0/24 tcp dport 22 accept
		tcp dport 80 reject with tcp reset
		counter packets 0 bytes 0
	}
}
```

There is a program on port 8000, and there is a rule for port 80. What does the laptop see?

```text
laptop$ nc -zv -w 2 192.168.20.5 22
Connection to 192.168.20.5 22 port [tcp/ssh] succeeded!
```

```text
laptop$ nc -zv -w 2 192.168.20.5 80
nc: connect to 192.168.20.5 port 80 (tcp) failed: Connection refused
```

```text
laptop$ nc -zv -w 3 192.168.20.5 8000
nc: connect to 192.168.20.5 port 8000 (tcp) timed out: Operation now in progress
```

Allowed, rejected, dropped. Port 80 is refused by the firewall. From here you cannot tell that from a program that is not running. But the firewall itself knows:

```text
files$ nft list chain inet guard input | tail -4
		tcp dport 80 reject with tcp reset
		counter packets 3 bytes 180
	}
}
```

One attempt of `nc` was three packets: the SYN, and two repetitions. All three got as far as the last line, and it counted them. A `counter` at the end of your list costs nothing and answers the question "was it the firewall?" in one second.

This is its memory, during an SSH connection:

```text
files$ conntrack -L -p tcp
tcp      6 431999 ESTABLISHED src=192.168.10.20 dst=192.168.20.5 sport=34860 dport=22 src=192.168.20.5 dst=192.168.10.20 sport=22 dport=34860 [ASSURED] mark=0 use=1
```

`ESTABLISHED`, and still 431,999 seconds to live, almost five days. After it, the same four numbers the other way round: this is how the answer will look.

## Build it by hand

You will build a firewall with rules and a memory, take the memory away, and then write a small checker that finds useless rules. It is about 65 lines.

### Build 1: A packet and its way back

```python
@dataclass(frozen=True)
class Packet:
    src: str
    dst: str
    dport: int
    sport: int = 40000
    first: bool = True                               # TCP: is this a SYN?

    def flow(self) -> tuple:
        return self.src, self.sport, self.dst, self.dport

    def way_back(self) -> tuple:
        return self.dst, self.dport, self.src, self.sport
```

### Build 2: A rule

```python
@dataclass
class Rule:
    verdict: str                                     # accept, drop or reject
    src: str = "0.0.0.0/0"
    dst: str = "0.0.0.0/0"
    dport: int | None = None
    hits: int = 0

    def fits(self, p: Packet) -> bool:
        return (ip_address(p.src) in ip_network(self.src) and ip_address(p.dst) in ip_network(self.dst)
                and self.dport in (None, p.dport))
```

### Build 3: The firewall

```python
class Firewall:
    def __init__(self, rules: list[Rule], policy: str = "drop", remembers: bool = True) -> None:
        self.rules, self.policy, self.remembers = rules, policy, remembers
        self.known: set[tuple] = set()               # connections, in the direction in which they began

    def see(self, p: Packet) -> tuple[str, str]:
        if self.remembers:
            if p.flow() in self.known or p.way_back() in self.known:
                return "accept", "belongs to a known connection"
            if not p.first:
                return "drop", "in the middle of a connection that I do not know"
        for n, rule in enumerate(self.rules, 1):
            if rule.fits(p):
                rule.hits += 1
                if rule.verdict == "accept":
                    self.known.add(p.flow())
                return rule.verdict, f"rule {n}"
        return self.policy, "policy"
```

### Build 4: Rules that never do anything

```python
def never_used(rules: list[Rule]) -> list[int]:
    """A rule is useless if one before it already covers everything that it could catch."""
    def covers(a: Rule, b: Rule) -> bool:
        return (ip_network(b.src).subnet_of(ip_network(a.src)) and ip_network(b.dst).subnet_of(ip_network(a.dst))
                and a.dport in (None, b.dport))
    return [i + 1 for i, r in enumerate(rules) if any(covers(before, r) for before in rules[:i])]
```

### Build 5: Five packets, twice

```python
OFFICE, SERVER, WORLD = "192.168.10.20", "192.168.20.5", "198.51.100.66"

    def rules() -> list[Rule]:
        return [Rule("accept", src="192.168.10.0/24", dst="192.168.20.0/24", dport=22),
                Rule("accept", src="192.168.10.0/24", dport=443),
                Rule("reject", src="192.168.10.0/24")]

    ask = Packet(OFFICE, WORLD, 443)
    answer = Packet(WORLD, OFFICE, 40000, sport=443, first=False)
    tests = [("office to a web site", ask), ("the site answers", answer), ("office to the server, SSH", Packet(OFFICE, SERVER, 22)),
             ("office to the server, port 5432", Packet(OFFICE, SERVER, 5432)), ("a stranger to the server, SSH", Packet(WORLD, SERVER, 22))]

    for title, fw in (("with a memory", Firewall(rules())), ("without a memory", Firewall(rules(), remembers=False))):
        print(title)
        for label, p in tests:
            verdict, why = fw.see(p)
            print(f"  {label:34}{verdict:8}{why}")

    fw = Firewall(rules())
    fw.see(ask)
    fw.known.clear()
    print("\nthe firewall was restarted, and forgot everything")
    print(f"  {'the site goes on sending':34}{' '.join(fw.see(answer))}")

    messy = [Rule("drop", dport=22), Rule("accept", src="192.168.10.0/24", dport=22), Rule("accept", dport=443), Rule("accept", src="192.168.10.7/32", dport=443)]
    print("\nrules that can never do anything:", never_used(messy))
```

### Check it

```text
with a memory
  office to a web site              accept  rule 2
  the site answers                  accept  belongs to a known connection
  office to the server, SSH         accept  rule 1
  office to the server, port 5432   reject  rule 3
  a stranger to the server, SSH     drop    policy
without a memory
  office to a web site              accept  rule 2
  the site answers                  drop    policy
  office to the server, SSH         accept  rule 1
  office to the server, port 5432   reject  rule 3
  a stranger to the server, SSH     drop    policy

the firewall was restarted, and forgot everything
  the site goes on sending          drop in the middle of a connection that I do not know

rules that can never do anything: [2, 4]
```

- With a memory, the answer gets through without any rule for it. Without one, the *policy* throws it away, and nobody in the office can open a web page.
- After the restart, running connections are dead, although all rules are right.
- Rule 2 and rule 4 of the messy list never do anything. One of them is a mistake, and the other is just superfluous. To know which is which, you have to know what was intended.
- **Break it on purpose:** in `see`, remove the check `if not p.first`, so that packets from the middle of an unknown connection go on to the rules. The restarted firewall still stops the web site's answer. Now let the *office* send the next packet of the old connection (`Packet(OFFICE, WORLD, 443, first=False)`). It is accepted, and the connection lives again. Real firewalls have a switch for exactly this.

### Take it further

1. Give each note a time, and delete it after five minutes of silence. Then let a connection be quiet for six.
2. Limit the number of notes to 1,000, and let someone open 2,000 connections without ever finishing one. What do the others notice?
3. Write the list for a mail server: port 25 for all, 587 and 993 for all, SSH only for the office. In which order?

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
for each packet:
  belongs to a known connection (either direction)?   accept
  for each rule, from the top:
    does it fit?   do what it says; if accept, note the connection; stop
  nothing fitted:  the policy (drop)

a good list:
  1. known connections
  2. my own machine (lo), ICMP
  3. what I want to allow, the narrowest first
  4. inside: reject the rest.  outside: count it and drop it
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass
from ipaddress import ip_address, ip_network


@dataclass(frozen=True)
class Packet:
    src: str
    dst: str
    dport: int
    sport: int = 40000
    first: bool = True                               # TCP: is this a SYN?

    def flow(self) -> tuple:
        return self.src, self.sport, self.dst, self.dport

    def way_back(self) -> tuple:
        return self.dst, self.dport, self.src, self.sport


@dataclass
class Rule:
    verdict: str                                     # accept, drop or reject
    src: str = "0.0.0.0/0"
    dst: str = "0.0.0.0/0"
    dport: int | None = None
    hits: int = 0

    def fits(self, p: Packet) -> bool:
        return (ip_address(p.src) in ip_network(self.src) and ip_address(p.dst) in ip_network(self.dst)
                and self.dport in (None, p.dport))


class Firewall:
    def __init__(self, rules: list[Rule], policy: str = "drop", remembers: bool = True) -> None:
        self.rules, self.policy, self.remembers = rules, policy, remembers
        self.known: set[tuple] = set()               # connections, in the direction in which they began

    def see(self, p: Packet) -> tuple[str, str]:
        if self.remembers:
            if p.flow() in self.known or p.way_back() in self.known:
                return "accept", "belongs to a known connection"
            if not p.first:
                return "drop", "in the middle of a connection that I do not know"
        for n, rule in enumerate(self.rules, 1):
            if rule.fits(p):
                rule.hits += 1
                if rule.verdict == "accept":
                    self.known.add(p.flow())
                return rule.verdict, f"rule {n}"
        return self.policy, "policy"


def never_used(rules: list[Rule]) -> list[int]:
    """A rule is useless if one before it already covers everything that it could catch."""
    def covers(a: Rule, b: Rule) -> bool:
        return (ip_network(b.src).subnet_of(ip_network(a.src)) and ip_network(b.dst).subnet_of(ip_network(a.dst))
                and a.dport in (None, b.dport))
    return [i + 1 for i, r in enumerate(rules) if any(covers(before, r) for before in rules[:i])]


OFFICE, SERVER, WORLD = "192.168.10.20", "192.168.20.5", "198.51.100.66"

if __name__ == "__main__":
    def rules() -> list[Rule]:
        return [Rule("accept", src="192.168.10.0/24", dst="192.168.20.0/24", dport=22),
                Rule("accept", src="192.168.10.0/24", dport=443),
                Rule("reject", src="192.168.10.0/24")]

    ask = Packet(OFFICE, WORLD, 443)
    answer = Packet(WORLD, OFFICE, 40000, sport=443, first=False)
    tests = [("office to a web site", ask), ("the site answers", answer), ("office to the server, SSH", Packet(OFFICE, SERVER, 22)),
             ("office to the server, port 5432", Packet(OFFICE, SERVER, 5432)), ("a stranger to the server, SSH", Packet(WORLD, SERVER, 22))]

    for title, fw in (("with a memory", Firewall(rules())), ("without a memory", Firewall(rules(), remembers=False))):
        print(title)
        for label, p in tests:
            verdict, why = fw.see(p)
            print(f"  {label:34}{verdict:8}{why}")

    fw = Firewall(rules())
    fw.see(ask)
    fw.known.clear()
    print("\nthe firewall was restarted, and forgot everything")
    print(f"  {'the site goes on sending':34}{' '.join(fw.see(answer))}")

    messy = [Rule("drop", dport=22), Rule("accept", src="192.168.10.0/24", dport=22), Rule("accept", dport=443), Rule("accept", src="192.168.10.7/32", dport=443)]
    print("\nrules that can never do anything:", never_used(messy))
```

</div>
</div>

## When it breaks

"Is it the firewall?" can be answered. Do not guess, and do not switch it off to try:

1. Does the packet arrive? `tcpdump` **in front of** the firewall and **behind** it. In front, but not behind: it was the firewall.
2. Which rule? Look at the counters, before and after one attempt.
3. Follow one packet: `nft monitor trace` (Linux), `pfctl -v -s rules` with counters (macOS, FreeBSD).

| What you see | Likely cause |
| --- | --- |
| `timed out` for one port, others work | A drop rule, or no rule for it |
| Existing connections work, new ones do not | The conntrack table is full, or a new rule |
| All connections die at the same moment | The firewall was restarted or has switched to its partner |
| It works in one direction only | A rule for one direction, or asymmetric routing |
| Large transfers hang | ICMP "packet too big" is blocked |
| After 5 minutes of silence, the connection is dead | A short lifetime in a firewall on the way: keepalive |

One rule for your own safety: before you change the rules of a machine that you can only reach by SSH, set a timer that restores the old ones: `(sleep 120; nft -f old.nft) &`. If you have locked yourself out, wait for two minutes.

## Check yourself

<details class="check">
<summary>A server has the policy drop and only one rule: "tcp dport 443 accept". Visitors come in, but updates cannot be downloaded. Why?</summary>
<p>The server's own questions go out, but the answers arrive at high port numbers, for which there is no rule. The first line is missing: accept what belongs to known connections.</p>
</details>

<details class="check">
<summary>From the office, port 5432 is "timed out". On the server, tcpdump shows the SYN arriving, and nothing leaving. <code>ss -ltn</code> shows 0.0.0.0:5432. What is it?</summary>
<p>The server's own firewall. The packet arrives (tcpdump sees it before the rules), somebody is listening, and still there is no answer. Look at the input chain. A second possibility is a missing route back.</p>
</details>

<details class="check">
<summary>You want to block one address, and put "ip saddr 203.0.113.9 drop" at the end of the list. It is still getting in. Give two reasons.</summary>
<p>A rule above it already accepts its packets. Or its connection was open before, and the first line lets known connections through. Move the rule to the front, and delete the notes with <code>conntrack -D -s 203.0.113.9</code>.</p>
</details>

<details class="check">
<summary>Inside the company, one port is blocked with drop and another with reject. Which one will give you more calls from colleagues?</summary>
<p>The one with drop. Their program hangs for two minutes and then says "timed out", and they think that the network is slow. With reject they read "refused" at once.</p>
</details>
