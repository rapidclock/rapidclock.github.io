---
title: "Attacks and defences"
description: The network believes what it is told. Which lies work, how you notice them, and what stops them.
level: Advanced
time: 30 min
prereqs:
  - /networking/link/arp/
  - /networking/transport/tcp-connections/
  - /networking/machines/firewalls/
next:
  - /networking/design/where-networking-stands/
  - /networking/diagnosis/
---

## The problem

Nine in the morning. The web shop does not answer. The server is running, its processor is bored, and the line is only 3 % full. But no customer gets in.

`ss` shows 512 connections from 512 addresses all over the world, all in the same strange state: SYN-RECV. "Somebody has knocked and never came in."

Nobody has broken in anywhere. No password was stolen. Somebody has only sent tiny, perfectly correct packets. **How can a server die of good manners?**

## Building the idea

### Step 1: Everything here was built among friends

The protocols you have learned come from a time when everybody on the network knew each other. So they *believe*:

| Who believes what? | And what if it is a lie? |
| --- | --- |
| [ARP](/networking/link/arp/): whoever answers has the address | Somebody sits between you and the router |
| [DHCP](/networking/services/dhcp/): whoever offers is the server | You get a wrong router and a wrong DNS server |
| [IP](/networking/ip/the-ip-packet/): the sender is who it says | The answer goes to somebody who never asked |
| [TCP](/networking/transport/tcp-connections/): who knocks will also come in | The list of guests is full of ghosts |
| [DNS](/networking/services/dns/): the first answer with the right number counts | A name leads to somebody else's server |
| [BGP](/networking/ip/bgp/): whoever announces a network owns it | Half a continent sends its packets to the wrong place |

Almost all attacks on networks are one of these lies. So you do not have to learn a hundred attacks. Ask of each protocol: *what does it believe without checking?*

And there are only three things that an attacker can want: **read along**, **pretend to be somebody**, or **stop it from working**.

### Step 2: The stranger in the same network

Somebody plugs a computer into a socket in the meeting room. It calls out: "192.168.10.1 lives at my place." This is **ARP spoofing** (to spoof: to fake a sender). The other computers believe it and send it everything that should go to the router. It reads along and passes it on. Nobody notices anything.

What helps?

- **Encryption.** With [TLS](/networking/services/tls/) or SSH, the stranger sees only noise. And if they pretend to be the server, their certificate is wrong. This is the most important defence of all, because it works even when all the others have failed.
- **A switch that listens.** It watches the DHCP server handing out addresses, and so knows which address belongs to which port (**DHCP snooping**). ARP answers that do not fit are thrown away (**dynamic ARP inspection**).
- **Small networks.** ARP does not go past a router. A stranger in the guests' [VLAN](/networking/link/vlans-and-bonding/) cannot lie to the accountants.
- **Show your badge.** With **802.1X**, a socket stays dead until the computer has logged in.

### Step 3: Somebody rattles at the doors

An attacker from outside does not know what you are running. So they try: port 21, 22, 23, 25 … This is a **port scan**. It is not a break-in. It is a burglar walking through the street and looking at the windows.

You cannot forbid it, and every public address is scanned within minutes, all day long. The defence is boring and works: **do not have any open doors that you do not need.** Scan yourself with [nmap](/networking/tools/nmap/), from outside, before others do. Everything it finds and you cannot explain is your homework.

### Step 4: The list of ghosts

Now to our web shop. When a SYN arrives, the server notes the caller on a list, answers, and waits for the third packet. For a real user, this takes 20 ms.

An attacker sends SYNs with invented senders. The answers go to people who know nothing about it. The third packet never comes, and the server waits for up to a minute. The list has 512 places. For real users there is no room. This is a **SYN flood**.

A longer list? Then they send more. Shorter waiting? Then users with slow lines lose. Both only move the problem.

The way out is a new thought: **write nothing down.** The server must send a number anyway, its first sequence number. It may choose it freely. So it does not take a random one, but a checksum: addresses, ports, the time and a secret, stirred together. Then it forgets the caller.

A real user sends this number back, plus one. The server calculates it again. Does it fit? Then this caller must have received my answer, and so they exist. A liar never sees the answer and would have to guess a number out of four billion. This is a **SYN cookie**. Linux and FreeBSD use it by themselves as soon as the list is full.

You will meet this trick again: in [QUIC](/networking/transport/quic/), and in WireGuard. *Let the caller carry what you would have to remember.*

### Step 5: Shouting with somebody else's voice

An attacker has 10 Mbit/s and wants to flood somebody with 1 Gbit/s. On their own, this does not work. So they write a letter to a thousand people: "Please send me your complete catalogue." Sender: the victim.

On the network this goes over UDP, because there is no handshake there that would uncover the lie. A 64-byte question to a [DNS server](/networking/services/dns/) can bring a 3,000-byte answer. That is **amplification**, 47 times.

If many thousands of machines take part, it is a **DDoS** (distributed denial of service): it comes from everywhere at the same time. Then no firewall at your end helps. The line in front of it is already full. The water has to be stopped before it reaches your house: at your provider, or at a company that has more bandwidth than the attacker and lets only the clean part through to you.

And the root? **A lie about the sender could be noticed at exactly one place: where the packet starts.** The provider knows which addresses live behind this cable. If another one comes out, it is a lie. Throw it away! This is called **source address validation**, or by the number of its rule book, **BCP 38**. Do it in your network too. It does not protect you. It protects everybody else from you.

### Step 6: Several thin walls

No single defence holds. So you put several behind each other, and each one asks a different question. This is **defence in depth**:

1. *Who may come in at all?* Firewall, closed ports.
2. *How far do they get once they are inside?* Small networks. The printer may not talk to the database.
3. *Who are you?* Login, keys, certificates, for every service, also inside. The idea that being "inside" proves nothing is called **zero trust**.
4. *What can they read if they listen?* Nothing, because everything is encrypted.
5. *Would we notice?* Logs, alarms, and somebody who looks at them.

If you have time for only one thing, take the last one. Many break-ins go unnoticed for weeks, although everything was in the log.

## What people get wrong

- **"We have a firewall, so we are safe."** It stops what comes from outside. The stranger in the meeting room and the infected laptop are inside.
- **"Switches prevent listening."** They send frames only to the right port. ARP spoofing changes which one is right.
- **"NAT is a protection."** It is a side effect. Whatever a program inside opens to the outside is open.
- **"I block the attacker's address."** In a flood with invented senders, you block innocent people. And there is a new one with every packet.
- **"A scan means that we are being attacked."** It means that you have a public address. What counts is what it finds.
- **"I will move SSH to port 2222, then nobody finds it."** Your log becomes shorter. That is all. Keys instead of passwords help.

## Try it yourself

{% include viz.html type="net-scene" group="attack" title="Three lies, and what stops them" %}

1. In the first story, which two lines give the stranger away?
2. In the second one, why does the attacker not simply send the third packet too?
3. In the third, why is a DNS server that answers only its own customers no help to the attacker?

## See it for real

All of this happens in the [lab](/networking/foundations/the-lab/), on machines that belong to us. **Never try this in a network that is not yours. In most countries it is a crime**, and even a harmless scan may be against the rules of your employer.

### The stranger in between

The laptop knows its colleague `desk` and its router:

```text
laptop$ ip neigh
192.168.10.30 dev eth0 lladdr 02:00:00:00:10:30 REACHABLE
192.168.10.1 dev eth0 lladdr 02:00:00:00:10:30 REACHABLE
fe80::ff:fe00:1001 dev eth0 lladdr 02:00:00:00:10:01 router STALE
```

A few seconds later, on the laptop's cable:

```text
laptop$ tcpdump -n -e -i eth0 arp
23:46:03.482217 02:00:00:00:10:30 > 02:00:00:00:10:20, ethertype ARP: Reply 192.168.10.1 is-at 02:00:00:00:10:30
23:46:04.485069 02:00:00:00:10:30 > 02:00:00:00:10:20, ethertype ARP: Reply 192.168.10.1 is-at 02:00:00:00:10:30
```

An answer every second, and **nobody has asked**. The hardware address ending in :30 is `desk`. And the laptop?

```text
laptop$ ip neigh
192.168.10.30 dev eth0 lladdr 02:00:00:00:10:30 REACHABLE
192.168.10.1 dev eth0 lladdr 02:00:00:00:10:30 REACHABLE
```

It has believed it. Two addresses, one hardware address. `traceroute` gives it away too. The colleague's computer is now the first router:

```text
laptop$ traceroute -n -q 1 192.0.2.80
traceroute to 192.0.2.80 (192.0.2.80), 30 hops max, 60 byte packets
 1  192.168.10.30  1.979 ms
 2  192.168.10.1  1.245 ms
 3  203.0.113.1  7.012 ms
 4  198.51.100.2  28.243 ms
 5  192.0.2.80  29.037 ms
```

The web page opens as always. On `desk`, meanwhile, every packet runs past in plain sight. A small program called `arpwatch` would have reported it after one second:

```text
Subject: changed ethernet address (gw.harbor.internal) eth0
          ip address: 192.168.10.1
    ethernet address: 02:00:00:00:10:30
old ethernet address: 02:00:00:00:10:01
               delta: 1 second
```

### The scan

`desk` tries the first thousand ports of our web server:

```text
desk$ nmap -n -Pn -sS -p 1-1000 192.0.2.80
Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-12-22 23:46 UTC
Nmap scan report for 192.0.2.80
Host is up (0.031s latency).
Not shown: 998 closed tcp ports (reset)
PORT    STATE SERVICE
80/tcp  open  http
443/tcp open  https

Nmap done: 1 IP address (1 host up) scanned in 1.42 seconds
```

1.4 seconds. This is how the first lines look from the other side:

```text
web$ tcpdump -n -i eth0 'tcp[13] == 2'
23:46:26.181081 IP 203.0.113.2.49603 > 192.0.2.80.21: Flags [S], seq 137874254, win 1024
23:46:26.185166 IP 203.0.113.2.49603 > 192.0.2.80.113: Flags [S], seq 137874254, win 1024
23:46:26.185536 IP 203.0.113.2.49603 > 192.0.2.80.143: Flags [S], seq 137874254, win 1024
23:46:26.185605 IP 203.0.113.2.49603 > 192.0.2.80.139: Flags [S], seq 137874254, win 1024
```

No person does this: one sender, one source port, always the same sequence number, and a different door every time. An nftables rule can recognise this. It remembers each address that sends more than 20 SYNs per second:

```text
web$ nft list table inet watch
table inet watch {
	set knockers {
		type ipv4_addr
		size 65535
		flags dynamic,timeout
		timeout 10m
		elements = { 203.0.113.2 limit rate over 20/second burst 30 packets timeout 10m expires 9m57s608ms }
	}

	chain in {
		type filter hook input priority filter - 10; policy accept;
		tcp flags syn / syn,ack ct state new update @knockers { ip saddr limit rate over 20/second burst 30 packets } log prefix "scan? " counter packets 956 bytes 42064
	}
}
### SYN flood
```

956 packets have been noticed. But be careful with *blocking* automatically: senders can be faked. Whoever sends you SYNs in the name of your most important customer has you block them yourself.

### The flood

500 SYNs per second with random senders, against the web server:

```text
web$ ss -Htn state syn-recv | wc -l
512
```

```text
web$ ss -tn state syn-recv
Recv-Q Send-Q Local Address:Port    Peer Address:PortProcess
0      0         192.0.2.80:80     55.101.42.237:1742
0      0         192.0.2.80:80   139.140.141.237:2043
0      0         192.0.2.80:80      51.25.132.47:1918
0      0         192.0.2.80:80    118.221.60.151:1540
```

The list is full. Can a customer still get in?

```text
desk$ curl -s -o /dev/null -m 5 -w '%{http_code} after %{time_total} s\n' http://192.0.2.80/
200 after 0.120901 s
```

```text
web$ nstat TcpExtSyncookiesSent TcpExtSyncookiesRecv
#kernel
TcpExtSyncookiesSent            1541               0.0
TcpExtSyncookiesRecv            1                  0.0
```

Yes. 1,541 cookies were handed out, and exactly **one** came back: that of our customer. The ghosts never answer. Now the same without cookies:

```text
web$ sysctl net.ipv4.tcp_syncookies
net.ipv4.tcp_syncookies = 0
```

```text
desk$ curl -sS -o /dev/null -m 8 -w '%{http_code} after %{time_total} s\n' http://192.0.2.80/
curl: (28) Connection timed out after 8002 milliseconds
000 after 8.003407 s
```

This is the web shop from the beginning.

### The faked sender

`desk` sends three pings, with 198.51.100.99 as the sender. That is not its address. At the provider they arrive like this:

```text
isp1$ tcpdump -n -i any icmp
23:47:12.106329 eth0  In  IP 198.51.100.99 > 192.0.2.80: ICMP echo request, id 63768, seq 0, length 8
23:47:12.115968 eth1  Out IP 198.51.100.99 > 192.0.2.80: ICMP echo request, id 63768, seq 0, length 8
```

The lie is passed on without any objection. On the office router we switch on the check. *Would I send an answer to this sender through the same card?* If not, throw it away:

```text
gw$ sysctl -w net.ipv4.conf.all.rp_filter=1
```

The same three pings again. At the provider: nothing. And the router has counted:

```text
gw$ nstat -z TcpExtIPReversePathFilter
#kernel
TcpExtIPReversePathFilter       3                  0.0
### AMP
```

## Build it by hand

You will write both sides of the flood, and three small watchdogs. About 100 lines.

### Build 1: The server with a list

```python
class ListServer:
    """Notes every caller who has knocked and not yet come in. The list has only so many places."""

    def __init__(self, places: int = 128) -> None:
        self.places, self.half_open = places, {}

    def syn(self, caller: tuple[str, int], now: int) -> int | None:
        if len(self.half_open) >= self.places:
            return None                                          # full: no answer
        self.half_open[caller] = number = random.getrandbits(32)
        return number

    def ack(self, caller: tuple[str, int], number: int, now: int) -> bool:
        return self.half_open.pop(caller, None) == number
```

### Build 2: The server that forgets

```python
class CookieServer:
    """Notes nothing. Everything it would have to remember is hidden in the number it sends."""

    SECRET = b"only this server knows this"

    def cookie(self, caller: tuple[str, int], minute: int) -> int:
        text = f"{caller}{minute}".encode()
        return int.from_bytes(hashlib.sha256(self.SECRET + text).digest()[:4], "big")

    def syn(self, caller: tuple[str, int], now: int) -> int:
        return self.cookie(caller, now // 60)

    def ack(self, caller: tuple[str, int], number: int, now: int) -> bool:
        return number in (self.cookie(caller, now // 60), self.cookie(caller, now // 60 - 1))
```

There is no list anywhere in this class. That is the whole point.

### Build 3: Ten thousand ghosts

```python
def flood(server: ListServer | CookieServer) -> str:
    rng = random.Random(1)
    for _ in range(10_000):                                      # invented senders: nobody will ever answer
        server.syn((f"100.64.{rng.randrange(256)}.{rng.randrange(256)}", rng.randrange(1024, 65536)), now=100)
    user = ("198.51.100.7", 40000)
    number = server.syn(user, now=101)
    honest = number is not None and server.ack(user, number, now=102)
    liar = server.ack(("100.64.9.9", 5000), 12345, now=102)      # guesses the number
    return f"real user gets in: {honest}, a guesser gets in: {liar}"
```

### Build 4: Who is lying about the router?

```python
class ArpWatch:
    """Remembers who said which address is theirs, and shouts when the story changes."""

    def __init__(self) -> None:
        self.seen: dict[str, str] = {}

    def heard(self, ip: str, mac: str) -> str | None:
        old, self.seen[ip] = self.seen.get(ip), mac
        also = [i for i, m in self.seen.items() if m == mac and i != ip]
        if old and old != mac:
            return f"{ip} moved from {old} to {mac}" + (f", which is also {also[0]}" if also else "")
        return None
```

### Build 5: Who is trying all the doors?

```python
class ScanWatch:
    """A normal user wants one or two ports. Somebody who tries many in a short time is looking for a door."""

    def __init__(self, ports: int = 10, seconds: float = 10) -> None:
        self.ports, self.seconds, self.tried = ports, seconds, defaultdict(dict)

    def knock(self, now: float, src: str, port: int) -> bool:
        mine = self.tried[src]
        mine[port] = now
        for p in [p for p, t in mine.items() if now - t > self.seconds]:
            del mine[p]
        return len(mine) > self.ports
```

### Build 6: Who may leave?

```python
def may_leave(src: str, behind: list[str]) -> bool:
    """The rule that would end amplification: only addresses that live behind this cable may come out of it."""
    return any(ip_address(src) in ip_network(net) for net in behind)
```

### Build 7: Try everything

```python
print("with a list:   ", flood(ListServer()))
print("with a cookie: ", flood(CookieServer()))

watch = ArpWatch()
for ip, mac in [("192.168.10.1", ":01"), ("192.168.10.20", ":20"), ("192.168.10.66", ":66"),
                ("192.168.10.1", ":01"), ("192.168.10.1", ":66")]:
    if alarm := watch.heard(ip, mac):
        print("\nARP:", alarm)

fast, slow = ScanWatch(), ScanWatch()
print("\n100 ports in 5 s:   alarm at port", next(p for p in range(1, 101) if fast.knock(p * 0.05, "203.0.113.9", p)))
print("100 ports in 200 s: alarm at port", next((p for p in range(1, 101) if slow.knock(p * 2, "203.0.113.9", p)), None))

home = ["203.0.113.0/29"]
for src in ("203.0.113.2", "192.0.2.80"):
    print(f"from the office, sender {src}:", "passes" if may_leave(src, home) else "thrown away")
question, answer = 64, 3000
print(f"10 Mbit/s of questions become {10 * answer // question} Mbit/s of answers")
```

### Check it

```text
with a list:    real user gets in: False, a guesser gets in: False
with a cookie:  real user gets in: True, a guesser gets in: False

ARP: 192.168.10.1 moved from :01 to :66, which is also 192.168.10.66

100 ports in 5 s:   alarm at port 11
100 ports in 200 s: alarm at port None
from the office, sender 203.0.113.2: passes
from the office, sender 192.0.2.80: thrown away
10 Mbit/s of questions become 468 Mbit/s of answers
```

- With a list, the real user stays outside. With a cookie they get in, and the liar does not.
- The ARP watchdog reports the *change*. That an address is there for the first time is normal.
- The scan watchdog catches the hasty one at the 11th port. The patient one, with a port every two seconds, walks past it. Every threshold has such a gap, and attackers know that.
- **Break it on purpose:** give the cookie server's `ack` the time `now=300` instead of 102. What happens to the real user? (They are refused, because the cookie is more than a minute old. Without this limit, somebody could collect cookies and use them all at once a year later.)

### Take it further

1. Let `ScanWatch` also count how many of the ports were closed. Why is this a better sign than the number alone?
2. A cookie has only 32 bits, and the server forgets everything else in the SYN too, such as the window scaling. Read in `man 7 tcp` where Linux hides it. (In the timestamps.)
3. Build a watchdog for DHCP: who sends offers and is not our server?

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
a SYN arrives:
  number = checksum(both addresses, both ports, the minute, my secret)
  answer with this number, and forget everything

an ACK arrives without a known connection:
  is it number + 1, for this minute or the last one?
    yes: this caller has really read my answer. Now open the connection
    no:  throw it away

a packet wants to leave my network:
  does the sender's address live behind this cable?   no: throw it away
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import hashlib
import random
from collections import defaultdict
from ipaddress import ip_address, ip_network


class ListServer:
    """Notes every caller who has knocked and not yet come in. The list has only so many places."""

    def __init__(self, places: int = 128) -> None:
        self.places, self.half_open = places, {}

    def syn(self, caller: tuple[str, int], now: int) -> int | None:
        if len(self.half_open) >= self.places:
            return None                                          # full: no answer
        self.half_open[caller] = number = random.getrandbits(32)
        return number

    def ack(self, caller: tuple[str, int], number: int, now: int) -> bool:
        return self.half_open.pop(caller, None) == number


class CookieServer:
    """Notes nothing. Everything it would have to remember is hidden in the number it sends."""

    SECRET = b"only this server knows this"

    def cookie(self, caller: tuple[str, int], minute: int) -> int:
        text = f"{caller}{minute}".encode()
        return int.from_bytes(hashlib.sha256(self.SECRET + text).digest()[:4], "big")

    def syn(self, caller: tuple[str, int], now: int) -> int:
        return self.cookie(caller, now // 60)

    def ack(self, caller: tuple[str, int], number: int, now: int) -> bool:
        return number in (self.cookie(caller, now // 60), self.cookie(caller, now // 60 - 1))


def flood(server: ListServer | CookieServer) -> str:
    rng = random.Random(1)
    for _ in range(10_000):                                      # invented senders: nobody will ever answer
        server.syn((f"100.64.{rng.randrange(256)}.{rng.randrange(256)}", rng.randrange(1024, 65536)), now=100)
    user = ("198.51.100.7", 40000)
    number = server.syn(user, now=101)
    honest = number is not None and server.ack(user, number, now=102)
    liar = server.ack(("100.64.9.9", 5000), 12345, now=102)      # guesses the number
    return f"real user gets in: {honest}, a guesser gets in: {liar}"


class ArpWatch:
    """Remembers who said which address is theirs, and shouts when the story changes."""

    def __init__(self) -> None:
        self.seen: dict[str, str] = {}

    def heard(self, ip: str, mac: str) -> str | None:
        old, self.seen[ip] = self.seen.get(ip), mac
        also = [i for i, m in self.seen.items() if m == mac and i != ip]
        if old and old != mac:
            return f"{ip} moved from {old} to {mac}" + (f", which is also {also[0]}" if also else "")
        return None


class ScanWatch:
    """A normal user wants one or two ports. Somebody who tries many in a short time is looking for a door."""

    def __init__(self, ports: int = 10, seconds: float = 10) -> None:
        self.ports, self.seconds, self.tried = ports, seconds, defaultdict(dict)

    def knock(self, now: float, src: str, port: int) -> bool:
        mine = self.tried[src]
        mine[port] = now
        for p in [p for p, t in mine.items() if now - t > self.seconds]:
            del mine[p]
        return len(mine) > self.ports


def may_leave(src: str, behind: list[str]) -> bool:
    """The rule that would end amplification: only addresses that live behind this cable may come out of it."""
    return any(ip_address(src) in ip_network(net) for net in behind)


if __name__ == "__main__":
    print("with a list:   ", flood(ListServer()))
    print("with a cookie: ", flood(CookieServer()))

    watch = ArpWatch()
    for ip, mac in [("192.168.10.1", ":01"), ("192.168.10.20", ":20"), ("192.168.10.66", ":66"),
                    ("192.168.10.1", ":01"), ("192.168.10.1", ":66")]:
        if alarm := watch.heard(ip, mac):
            print("\nARP:", alarm)

    fast, slow = ScanWatch(), ScanWatch()
    print("\n100 ports in 5 s:   alarm at port", next(p for p in range(1, 101) if fast.knock(p * 0.05, "203.0.113.9", p)))
    print("100 ports in 200 s: alarm at port", next((p for p in range(1, 101) if slow.knock(p * 2, "203.0.113.9", p)), None))

    home = ["203.0.113.0/29"]
    for src in ("203.0.113.2", "192.0.2.80"):
        print(f"from the office, sender {src}:", "passes" if may_leave(src, home) else "thrown away")
    question, answer = 64, 3000
    print(f"10 Mbit/s of questions become {10 * answer // question} Mbit/s of answers")
```

</div>
</div>

## When it breaks

"Are we being attacked?" Usually not. A new version of your own app that asks too often looks exactly the same. So look first:

| What you see | Command | Possible meaning |
| --- | --- | --- |
| Many connections in SYN-RECV | <code>ss -Htn state syn-recv &#124; wc -l</code> | SYN flood, or your answers do not get back |
| Few addresses with very many connections | <code>ss -Htn &#124; awk '{print $4}'</code>, then count | One bad client. You can block it |
| Two addresses with one hardware address | `ip neigh`, on a Mac `arp -an` | ARP spoofing, or a router with several addresses |
| The line is full, and it is UDP from port 53, 123 or 11211 | `tcpdump -n -c 1000 udp` | Amplification. Call your provider |
| New computers get a strange router | `tcpdump -n -e port 67 or port 68` | A second DHCP server. Mostly somebody's own Wi-Fi router |
| Certificate warnings for *all* sites | `openssl s_client`, look at the issuer | Somebody in between: a company proxy, a hotel, or worse |

When it is real:

1. **Write down** what you see, with times. Later you will need it.
2. **Stop the bleeding** as close to the source as possible: provider, router, server, in this order.
3. **Do not switch everything off** when you suspect a break-in. Take the machine off the network, but leave it running. Its memory is evidence.
4. **Then look for the open door**, before you put it back.

Two settings to know: `net.ipv4.tcp_syncookies` is 1 on Linux by default, and should stay so. `rp_filter=1` throws away packets if the way back is a different one. On a machine with two lines, these may be honest packets. The value 2 is milder: it accepts everything for which there is any way back.

## Check yourself

<details class="check">
<summary>In the café, an attacker has successfully placed themselves between you and the router. You open your bank's website. What can they see and do?</summary>
<p>They see that you talk to this address, and usually the name of the bank in the TLS greeting. They cannot read anything, and they cannot pretend to be the bank, because they do not have its certificate. They can only cut the connection. So take a certificate warning in a café seriously.</p>
</details>

<details class="check">
<summary>Why does a SYN cookie not help against 100,000 real computers that all really open a connection?</summary>
<p>The cookie checks only whether the caller exists and receives answers. These do. The list of half-open connections is not the problem any more, but the program itself. Now other things have to help: limits for each address, a cache, more servers.</p>
</details>

<details class="check">
<summary>Your provider filters faked senders, and so do you. Can your DNS server still be misused for amplification against others?</summary>
<p>Yes. The faked questions come from <em>other</em> networks that do not filter. Your server must not answer strangers' general questions (no open resolver) and should limit how many equal answers it sends to one address.</p>
</details>

<details class="check">
<summary>The switches have dynamic ARP inspection. Since then, a printer with a fixed address does not work. Why?</summary>
<p>The switch learns who may have which address from DHCP. The printer never asked, so there is no entry for it, and its ARP answers are thrown away. Enter it by hand, or give it its fixed address through a DHCP reservation.</p>
</details>
