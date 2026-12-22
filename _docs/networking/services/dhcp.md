---
title: "DHCP"
description: You plug in, and seconds later your laptop has an address, a way out and a name server. See the four messages that do it, and recognise at a glance when they went missing.
level: Beginner
time: 25 min
prereqs:
  - /networking/ip/routing/
  - /networking/transport/ports-and-udp/
next:
  - /networking/services/dns/
---

## The problem

A machine needs four things before it can do anything useful: an address, the network's size, the router, and a name server. In the early days somebody walked from desk to desk and typed them in. They had a paper list, so that no address was given out twice.

Now two hundred people come and go every day with laptops and phones. Nobody types anything, and it works. But look closer, and there is a riddle. **How can a machine that has no address ask for one? Whom does it ask, and where is the answer sent?**

## Building the idea

### Step 1: Shout, because you know nobody

The new device knows no address, not even its own. So it writes 0.0.0.0 as the sender and 255.255.255.255, "everybody here", as the destination. The question travels as a broadcast to all machines on the cable. One of them runs a **DHCP** server and answers.

How does the server reach a machine without an address? By its hardware address. That is written in the question.

### Step 2: Four messages

1. **Discover**: "I am new. Is there anyone who hands out addresses?"
2. **Offer**: "You could have 192.168.10.110."
3. **Request**: "I would like 192.168.10.110, from the server 192.168.10.1."
4. **Acknowledge**: "It is yours for an hour. Here are the router and the name server."

People remember it as **DORA**. Why ask twice? There may be several servers, and each makes an offer. The request is also a broadcast, so that all of them hear which one was chosen, and the others take their offers back.

The server uses UDP port 67, and the client port 68. DHCP is the rare case in which the client's port is fixed too, since the answers may come as a broadcast.

### Step 3: Lent, not given

The address is only lent, for a time that is called the **lease**. A guest's phone leaves the building without saying goodbye. If addresses were given away for good, the network would be out of addresses after a few weeks.

When **half of the time** is over, the device asks the server directly for an extension. This is a quiet request and answer, and nobody notices. If the server does not reply, the device tries again later, and after 7/8 of the time it asks everybody. Only when the time is really over must it stop using the address.

This has a consequence that you should remember: **if the DHCP server fails, nothing happens at first.** All devices go on working. The trouble starts hours later, one device after the other, and those who come in new are the first to have it.

### Step 4: Nobody answers

A device that hears nothing makes an address up: something that begins with **169.254**. It is called a link-local address. With it, devices on the same cable can talk to each other, and nothing more.

If you see 169.254 anywhere, you know at once what is wrong: **this machine asked for an address and got no answer.** Do not look at routing, DNS or the browser.

### Step 5: Always the same address

A printer should always be found at the same place. You could type its address in at the device. It is better to tell the server: "this hardware address always gets 192.168.10.9." This is a **reservation**. All addresses are then still in one list, and changes are made in one place.

If you do type addresses in by hand, take them from *outside* the range that the server gives out. Otherwise, one day it will give the same address to somebody else.

### Step 6: One server for many networks

Broadcasts end at the router. Does every VLAN need its own server? No. The router can help. It listens for DHCP questions, and passes them on as ordinary packets to a server in another network. It adds its own address in that network, so that the server knows from which range to choose. This is a **DHCP relay**.

"DHCP works in all VLANs except the new one" nearly always means: the relay has not been set up there.

### Step 7: Whoever answers first wins

DHCP has no protection. The device believes the first answer. If someone plugs a home router into a socket in the wall, with the cable in the wrong port, it answers too, and often faster. Then some machines get an address from a foreign network, and that box as their router.

Good switches can be told: DHCP answers may only come from this one port. The feature is called **DHCP snooping**.

## What people get wrong

- **"The DHCP server is part of the router."** At home, yes. In a company it is usually a separate server.
- **"DHCP only gives an address."** It gives the router and the name server as well. A wrong name server from DHCP looks as if "the internet is down".
- **"Restart the machine, then it gets a new address."** It asks for its old one again and usually gets it.
- **"Two servers are safer than one."** Only if their ranges do not overlap, or they know of each other.
- **"The server pushes changes to the devices."** It cannot. If you change the name server, a device learns of it at its next renewal. So shorten the lease *before* a planned change.

## Try it yourself

{% include viz.html type="message-ladder" group="dhcp" title="A phone arrives" %}

1. In the first conversation, find the messages that everybody receives.
2. The offer already contains everything. What does the third message add?
3. In the second, what does the phone's owner see? What would you ask them to read out to you over the telephone?

## See it for real

The phone in the lab is plugged in:

```text
phone$ dhclient -4 -v eth0
DHCPREQUEST for 192.168.10.110 on eth0 to 255.255.255.255 port 67 (xid=0x762f8015)
DHCPACK of 192.168.10.110 from 192.168.10.1 (xid=0x15802f76)
bound to 192.168.10.110 -- renewal in 1421 seconds.
```

(The first question went unanswered for a moment. The server first checks with ARP and a ping whether somebody is already using the address.) And this is what it has now:

```text
phone$ ip -4 addr show dev eth0
262: eth0@if261: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000 link-netns sw1
    inet 192.168.10.110/24 scope global dynamic eth0
       valid_lft 3596sec preferred_lft 3596sec
```

```text
phone$ ip route
default via 192.168.10.1 dev eth0
192.168.10.0/24 dev eth0 proto kernel scope link src 192.168.10.110
```

`dynamic` and `valid_lft 3596sec` show that it comes from DHCP and how long it is still good.

On the wire, the acknowledgement looks like this. Look at the options, which are the real content:

```text
phone$ tcpdump -t -n -v -i eth0 'udp port 67 or udp port 68'
IP (tos 0xc0, ttl 64, id 22896, offset 0, flags [none], proto UDP (17), length 342)
    192.168.10.1.67 > 192.168.10.110.68: BOOTP/DHCP, Reply, length 314, xid 0xc7228418, secs 3, Flags [none]
  Your-IP 192.168.10.110
  Server-IP 192.168.10.1
  Client-Ethernet-Address 02:00:00:00:10:40
  Vendor-rfc1048 Extensions
    Magic Cookie 0x63825363
    DHCP-Message (53), length 1: ACK
    Server-ID (54), length 4: 192.168.10.1
    Lease-Time (51), length 4: 3600
    RN (58), length 4: 1800
    RB (59), length 4: 3150
    Subnet-Mask (1), length 4: 255.255.255.0
    BR (28), length 4: 192.168.10.255
    Domain-Name (15), length 15: "harbor.internal"
    Hostname (12), length 3: "lab"
    Domain-Name-Server (6), length 4: 192.168.10.1
    Default-Gateway (3), length 4: 192.168.10.1
```

What the server has in its list:

```text
gw$ cat /run/netlab/leases
1797984691 02:00:00:00:10:40 192.168.10.110 lab *
```

The first number is the time at which the lease ends, in seconds since 1970. Then come the hardware address, the address and the name.

When the phone comes back later, it does not start from the beginning. It asks for its old address, and two messages are enough:

```text
phone$ tcpdump -t -n -i eth0 'udp port 67 or udp port 68'
IP 0.0.0.0.68 > 255.255.255.255.67: BOOTP/DHCP, Request from 02:00:00:00:10:40, length 300
IP 192.168.10.1.67 > 192.168.10.110.68: BOOTP/DHCP, Reply, length 314
```

And without a server:

```text
phone$ dhclient -4 -v eth0
DHCPDISCOVER on eth0 to 255.255.255.255 port 67 interval 3 (xid=0xbb967837)
DHCPDISCOVER on eth0 to 255.255.255.255 port 67 interval 6 (xid=0xbb967837)
DHCPDISCOVER on eth0 to 255.255.255.255 port 67 interval 4 (xid=0xbb967837)
No DHCPOFFERS received.
No working leases in persistent database - sleeping.
```

To see the same thing on your own machine, run `sudo tcpdump -n -v 'port 67 or port 68'`, turn the Wi-Fi off and on again, and read.

## Build it by hand

You will build a server with a small pool, devices that borrow from it, and then the two classic accidents: the pool runs out, and a second server appears. It is about 75 lines.

### Build 1: One kind of message for everything

```python
@dataclass
class Message:
    kind: str                       # DISCOVER, OFFER, REQUEST, ACK or NAK
    card: str                       # hardware address of the device
    number: int                     # so that a device knows the answers to its own questions
    address: str = ""
    server: str = ""
    router: str = ""
    seconds: int = 0
    came_through: str = ""          # filled in by a relay in another network
```

### Build 2: Which address?

```python
class Server:
    def __init__(self, me: str, router: str, pool: list[str], seconds: int = 3600) -> None:
        self.me, self.router, self.pool, self.seconds = me, router, pool, seconds
        self.leases: dict[str, tuple[str, int]] = {}             # card -> (address, valid until)
        self.fixed: dict[str, str] = {}                          # card -> its reserved address

    def choose(self, card: str, now: int) -> str | None:
        if card in self.fixed:
            return self.fixed[card]
        if card in self.leases:                                  # the same one as last time
            return self.leases[card][0]
        taken = {a for a, _ in self.leases.values()} | set(self.fixed.values())
        for a in self.pool:
            if a not in taken:
                return a
        for old, (a, until) in self.leases.items():              # nothing new left: reuse an expired one
            if until < now:
                del self.leases[old]
                return a
        return None
```

The order says a lot about how real servers behave: a reservation first, then the old address, then one never used, and only as the last resort one that has expired. So devices keep their address for as long as possible.

### Build 3: Answer

```python
def handle(self, m: Message, now: int) -> Message | None:
    if m.kind == "DISCOVER":
        a = self.choose(m.card, now)
        return a and Message("OFFER", m.card, m.number, a, self.me, self.router, self.seconds)
    if m.kind == "REQUEST":
        if m.server and m.server != self.me:                 # the device has chosen somebody else
            return None
        if self.choose(m.card, now) != m.address:
            return Message("NAK", m.card, m.number, m.address, self.me)
        self.leases[m.card] = (m.address, now + self.seconds)
        return Message("ACK", m.card, m.number, m.address, self.me, self.router, self.seconds)
    return None
```

A **NAK** says: "No, not this address." A laptop gets one when it wakes up in another network and asks for the address from the last one.

### Build 4: The device

```python
class Device:
    def __init__(self, card: str) -> None:
        self.card, self.address, self.router, self.until, self.count = card, "", "", 0, 0

    def join(self, servers: list[Server], now: int) -> None:
        self.count += 1
        offers = [o for s in servers if (o := s.handle(Message("DISCOVER", self.card, self.count), now))]
        if not offers:
            self.address, self.router = "169.254.7.7", ""        # nobody answers: make one up
            return
        first = offers[0]                                        # the first one wins
        for s in servers:
            self.take(s.handle(Message("REQUEST", self.card, self.count, first.address, first.server), now), now)

    def take(self, m: Message | None, now: int) -> None:
        if m and m.kind == "ACK":
            self.address, self.router, self.until = m.address, m.router, now + m.seconds

    def renew(self, server: Server | None, now: int) -> str:
        """Half of the time is over: ask quietly for more."""
        if server:
            self.take(server.handle(Message("REQUEST", self.card, self.count, self.address), now), now)
            return f"extended until {self.until}"
        return "no answer, but still valid" if now < self.until else "expired: I must give it back"
```

### Check it

```text
phone:   192.168.10.100 router 192.168.10.1 until 3600
printer: 192.168.10.9 (always the same)

half an hour later: extended until 5400
the server is off:   no answer, but still valid
and still off:       expired: I must give it back

three more guests, and only three addresses in all
  t=1800: guest1 gets 192.168.10.101
  t=1800: guest2 gets 192.168.10.102
  t=1800: guest3 gets 169.254.7.7
  t=9000: guest3 gets 192.168.10.100

someone plugs in a second server
  laptop: 192.168.10.200 and sends everything to 192.168.10.77
```

- When the server is off at 3600, nobody notices. At 6000 the phone has to give its address back.
- `guest3` finds the pool empty, and two hours later it gets the phone's old address.
- The last laptop has a perfectly good address, and sends all of its traffic to a stranger.
- **Break it on purpose:** put `office` before `rogue` in the list. Now the laptop is lucky. In a real network, this order is a matter of milliseconds, so *some* machines have trouble and others do not.

### Take it further

1. Write the relay: a function that takes a DISCOVER from another network, writes its own address into `came_through`, and hands it to the server. The server chooses the pool by it.
2. Give the server a list of ranges to leave out, and let it ping an address before it offers it.
3. How large must the pool be for a café with 40 seats, if guests stay for an hour and the lease is 24 hours? Try it, and then try a lease of one hour.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
device:
  broadcast DISCOVER from 0.0.0.0
  take the first OFFER; broadcast REQUEST for it, naming the server
  on ACK: use it. If nothing comes at all: make up 169.254.x.y
  at 1/2 of the time: ask that server for more
  at 7/8 of the time: ask everybody
  at the end: stop using the address

server:
  on DISCOVER: reservation, else the old address, else a free one, else an expired one; OFFER
  on REQUEST for me: write it down with its end; ACK, or NAK if it is not possible
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass


@dataclass
class Message:
    kind: str                       # DISCOVER, OFFER, REQUEST, ACK or NAK
    card: str                       # hardware address of the device
    number: int                     # so that a device knows the answers to its own questions
    address: str = ""
    server: str = ""
    router: str = ""
    seconds: int = 0
    came_through: str = ""          # filled in by a relay in another network


class Server:
    def __init__(self, me: str, router: str, pool: list[str], seconds: int = 3600) -> None:
        self.me, self.router, self.pool, self.seconds = me, router, pool, seconds
        self.leases: dict[str, tuple[str, int]] = {}             # card -> (address, valid until)
        self.fixed: dict[str, str] = {}                          # card -> its reserved address

    def choose(self, card: str, now: int) -> str | None:
        if card in self.fixed:
            return self.fixed[card]
        if card in self.leases:                                  # the same one as last time
            return self.leases[card][0]
        taken = {a for a, _ in self.leases.values()} | set(self.fixed.values())
        for a in self.pool:
            if a not in taken:
                return a
        for old, (a, until) in self.leases.items():              # nothing new left: reuse an expired one
            if until < now:
                del self.leases[old]
                return a
        return None

    def handle(self, m: Message, now: int) -> Message | None:
        if m.kind == "DISCOVER":
            a = self.choose(m.card, now)
            return a and Message("OFFER", m.card, m.number, a, self.me, self.router, self.seconds)
        if m.kind == "REQUEST":
            if m.server and m.server != self.me:                 # the device has chosen somebody else
                return None
            if self.choose(m.card, now) != m.address:
                return Message("NAK", m.card, m.number, m.address, self.me)
            self.leases[m.card] = (m.address, now + self.seconds)
            return Message("ACK", m.card, m.number, m.address, self.me, self.router, self.seconds)
        return None


class Device:
    def __init__(self, card: str) -> None:
        self.card, self.address, self.router, self.until, self.count = card, "", "", 0, 0

    def join(self, servers: list[Server], now: int) -> None:
        self.count += 1
        offers = [o for s in servers if (o := s.handle(Message("DISCOVER", self.card, self.count), now))]
        if not offers:
            self.address, self.router = "169.254.7.7", ""        # nobody answers: make one up
            return
        first = offers[0]                                        # the first one wins
        for s in servers:
            self.take(s.handle(Message("REQUEST", self.card, self.count, first.address, first.server), now), now)

    def take(self, m: Message | None, now: int) -> None:
        if m and m.kind == "ACK":
            self.address, self.router, self.until = m.address, m.router, now + m.seconds

    def renew(self, server: Server | None, now: int) -> str:
        """Half of the time is over: ask quietly for more."""
        if server:
            self.take(server.handle(Message("REQUEST", self.card, self.count, self.address), now), now)
            return f"extended until {self.until}"
        return "no answer, but still valid" if now < self.until else "expired: I must give it back"


if __name__ == "__main__":
    office = Server("192.168.10.1", "192.168.10.1", [f"192.168.10.{n}" for n in range(100, 103)])
    office.fixed["printer"] = "192.168.10.9"

    phone = Device("phone")
    phone.join([office], now=0)
    print("phone:  ", phone.address, "router", phone.router, "until", phone.until)
    printer = Device("printer")
    printer.join([office], now=0)
    print("printer:", printer.address, "(always the same)")

    print("\nhalf an hour later:", phone.renew(office, 1800))
    print("the server is off:  ", phone.renew(None, 3600))
    print("and still off:      ", phone.renew(None, 6000))

    print("\nthree more guests, and only three addresses in all")
    for t, name in ((1800, "guest1"), (1800, "guest2"), (1800, "guest3"), (9000, "guest3")):
        d = Device(name)
        d.join([office], now=t)
        print(f"  t={t}: {name} gets {d.address}")

    print("\nsomeone plugs in a second server")
    rogue = Server("192.168.10.77", "192.168.10.77", ["192.168.10.200"])
    victim = Device("laptop")
    victim.join([rogue, office], now=9000)
    print("  laptop:", victim.address, "and sends everything to", victim.router)
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check |
| --- | --- | --- |
| An address that begins with 169.254 | No answer from any server | Cable, VLAN, relay; tcpdump on port 67 on the server |
| Old devices work, and new ones get nothing | The pool is empty, or the server is down | The server's list of leases |
| It fails in one VLAN only | No relay there | tcpdump on the server: do the questions arrive? |
| An address from a completely different range | A second server | `dhclient -v` or the lease file shows the server's address; find it in the switch |
| "Address already in use" | Somebody typed in an address from the pool | [ARP](/networking/link/arp/): two cards for one address |
| Address is fine, and no name works | Wrong name server in the options | `resolvectl status`, or `scutil --dns` on macOS |

## Check yourself

<details class="check">
<summary>Someone calls: "The internet doesn't work." You ask for the address, and they read out 169.254.12.7. What do you know, and what don't you?</summary>
<p>The machine asked for an address and nobody answered. You do not know why. It may be the cable, the socket's VLAN, the relay or the server. Ask whether the colleague at the next desk has the same problem. If yes, it is the network or the server.</p>
</details>

<details class="check">
<summary>The DHCP server failed at 9 o'clock. Leases last 8 hours. When do people start to complain?</summary>
<p>New devices at once. The others keep their address until the lease ends, so between 1 p.m. (those who were just about to renew when it failed) and 5 p.m.</p>
</details>

<details class="check">
<summary>Why is the REQUEST sent to everybody, although the device already knows which server it wants?</summary>
<p>So that the other servers hear it. They had set an address aside, and now know that they can offer it to somebody else. The device also has no confirmed address yet with which it could hold an ordinary conversation.</p>
</details>

<details class="check">
<summary>You want to move the name server to a new address on Sunday. Leases last 7 days. What do you do, and when?</summary>
<p>At least a week before, shorten the lease to an hour, say. By Sunday, all devices have the short one. Then change the name server in DHCP, and within an hour everyone has it. Leave the old one running for a while. Afterwards, lengthen the lease again.</p>
</details>
