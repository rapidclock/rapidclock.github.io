---
title: "IPv6 in practice"
description: Plug in a device and it gets an address, a router and a way out without asking any server. Then two versions of the internet run side by side, and some of the strangest faults are born.
level: Intermediate
time: 25 min
prereqs:
  - /networking/ip/ipv6-addresses/
next:
  - /networking/ip/broadcast-multicast-anycast/
  - /networking/services/dhcp/
---

## The problem

You plug in a phone. It has no address, knows no router, and nobody has set it up. In IPv4, a [DHCP](/networking/services/dhcp/) server would have to be there, know which addresses are free, and keep a list.

An IPv6 network has 18 million million million addresses. Keeping a list of free ones makes no sense. Couldn't the phone just take one?

And there is a second problem. The internet still speaks IPv4, and will for years. So nearly every machine now runs both at once. **If one of the two is broken, will you notice? And what will it look like?**

## Building the idea

### Step 1: Start with an address for the cable

A card that comes up gives itself a link-local address, `fe80::` plus its own machine part. Before it uses the address, it asks the neighbours: *does anybody have this one?* If there is silence for a second, it is taken.

This question is **duplicate address detection**. IPv4 can do it too, and often leaves it out. In IPv6 it is part of the rules.

The phone can now talk to its neighbours. It still knows nothing about the world.

### Step 2: "Is there a router?"

It asks the group of all routers, `ff02::2`. The question is called a **router solicitation**. A router answers with a **router advertisement**, which says:

- The network here is `2001:db8:10::/64`.
- You may make your own address in it.
- I am a router, and you can send me everything that goes further. I am good for 30 minutes.
- (If the owner wants) here is a DNS server.

Routers also send this to everybody every few minutes, without being asked.

### Step 3: Make your own address

The phone takes the network's prefix, puts its own machine part behind it, asks once more whether somebody has it, and is done. No server gave it out, and no list was kept. This is **SLAAC**, stateless address autoconfiguration.

The owner of the network loses something: there is no list of who had which address. If you need one, there is **DHCPv6**, which hands out addresses in the way you know from IPv4. The router advertisement contains a flag that says which of the two to use. Android devices do not use DHCPv6 for their addresses, so most networks with phones in them stay with SLAAC.

The router always comes from the advertisement, never from DHCPv6. Remember that, because a DHCPv6 server that works perfectly does not help if the router keeps quiet.

### Step 4: Two internets at once

A machine that has both is called **dual stack**. A name like `web.harbor.example` can have an IPv4 address (an A record) and an IPv6 address (an AAAA record). Which one does your program take?

The system sorts them, and usually puts IPv6 first. Suppose now that your IPv6 is broken somewhere behind your router. You have an address, you have a router, everything looks right. Your browser tries IPv6, waits, and waits. After a long time, up to two minutes, it gives up and tries IPv4, which works at once.

So the user says: "The internet is slow." Not "IPv6 is broken", because nobody can see that.

### Step 5: A race

Browsers have solved this with a race that has the name **happy eyeballs**. They start with IPv6. If the connection does not stand after about 250 milliseconds, they start IPv4 as well, without giving up the first. The one that is ready first wins.

It works so well that a broken IPv6 can go unnoticed for years. The price is that your browser is fine, while a simple script without the race hangs. When *one* program is slow and the browser is fast, think of this.

### Step 6: Only IPv6

Some mobile networks give their phones no IPv4 at all. How do they reach a website that has only an IPv4 address? The provider's DNS server invents an IPv6 address for it, with the IPv4 address hidden in the last 32 bits: `64:ff9b::192.0.2.80`. Packets for that prefix go to a translator, which turns them into IPv4. This is **NAT64** with **DNS64**. Programs that use names do not notice. Programs with an IPv4 address written into their code fail.

## What people get wrong

- **"We don't use IPv6 here."** Your machines do. They have link-local addresses, and they believe any router advertisement. If someone plugs in a box that sends one, all of them will send their traffic to it. A firewall for IPv4 only leaves that door open.
- **"An IPv6 address means IPv6 works."** It means that a router said hello. Whether anything comes back from the internet is another question.
- **"Turn IPv6 off, then it is fast."** The delay goes away, and the fault stays. Find it. It is often a missing route back, or a firewall that drops ICMPv6.
- **"DHCPv6 gives you everything, as in IPv4."** It gives no default route.
- **"If ping works, the website will work."** `ping` may have used one version and the browser the other. Say which: `ping -4` and `ping -6`.

## Try it yourself

{% include viz.html type="message-ladder" group="ipv6" title="A phone finds its place" %}

1. Follow the phone from nothing to a default route. Count the messages that ask, and those that tell.
2. Two of them ask whether an address is free. What would happen if somebody answered?

{% include viz.html type="packet-bytes" packet="ndp" title="Who has this address? The IPv6 way" %}

Find the destination in the packet. It is a group in which only one machine is likely to be. Compare it with an ARP request, which goes to everyone.

## See it for real

The laptop has both versions. This is what it learns about web's name:

```text
laptop$ getent ahosts web.harbor.example
2001:db8:80::80 STREAM web.harbor.example
2001:db8:80::80 DGRAM
2001:db8:80::80 RAW
192.0.2.80      STREAM
192.0.2.80      DGRAM
192.0.2.80      RAW
```

IPv6 comes first. And that is the one that gets used:

```text
laptop$ curl -s -o /dev/null -w '%{remote_ip}\n' http://web.harbor.example/
2001:db8:80::80
```

The path looks the same as in IPv4, with other numbers:

```text
laptop$ traceroute -6 -n -q 1 2001:db8:80::80
traceroute to 2001:db8:80::80 (2001:db8:80::80), 30 hops max, 80 byte packets
 1  2001:db8:10::1  7.517 ms
 2  2001:db8:ff::1  5.344 ms
 3  2001:db8:fe::2  23.349 ms
 4  2001:db8:80::80  23.884 ms
```

Now break it, with `break ipv6-only-broken`. The laptop keeps its address and its router. Pings:

```text
laptop$ ping -c 3 -W 1 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.
64 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=46.9 ms
64 bytes from 192.0.2.80: icmp_seq=2 ttl=61 time=23.9 ms
64 bytes from 192.0.2.80: icmp_seq=3 ttl=61 time=24.7 ms

--- 192.0.2.80 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2004ms
rtt min/avg/max/mdev = 23.871/31.813/46.877/10.656 ms
```

```text
laptop$ ping -6 -c 3 -W 1 2001:db8:80::80
PING 2001:db8:80::80 (2001:db8:80::80) 56 data bytes

--- 2001:db8:80::80 ping statistics ---
3 packets transmitted, 0 received, 100% packet loss, time 2067ms
```

What does the user see? `curl` has the race built in, with a head start of 200 ms for IPv6. 
`curl` can report when each stage was reached, in seconds:

```text
laptop$ curl -s -o /dev/null -w "$FORMAT" https://web.harbor.example/
dns 0.048548
connect 0.283598
tls 0.575386
first byte 0.637879
total 0.643259
from 192.0.2.80
```

The page came, over IPv4. Between the name and the connection lie 235 ms, for a server that is 25 ms away. This is the only trace of the fault. Force the version, and the fault stands in the open:

```text
laptop$ curl -6 -sS -m 10 --cacert ca.crt https://web.harbor.example/
curl: (28) Connection timed out after 10003 milliseconds
```

```text
laptop$ curl -4 -sS -m 10 --cacert ca.crt https://web.harbor.example/
<h1>Harbor</h1>
```

**Test both versions, one at a time.** It takes ten seconds and rules out half of the strange cases.

## Build it by hand

You will build a cable, let machines make their own addresses on it, and then let two versions of the internet race. It is about 65 lines.

### Build 1: A cable and its machines

```python
@dataclass
class Machine:
    name: str
    tail: str                                            # the second half of its addresses
    addresses: list[str] = field(default_factory=list)
    gateway: str | None = None


class Cable:
    """Everyone who is plugged in. A question goes to all of them."""

    def __init__(self) -> None:
        self.machines: list[Machine] = []

    def anyone_using(self, address: str) -> bool:
        return any(address in m.addresses for m in self.machines)
```

### Build 2: Ask before you take

```python
def claim(cable: Cable, me: Machine, address: str) -> bool:
    """Ask first whether anybody has it. Silence means yes, take it."""
    if cable.anyone_using(address):
        print(f"  {me.name}: {address} is taken")
        return False
    me.addresses.append(address)
    print(f"  {me.name}: {address} is mine")
    return True
```

### Build 3: Join the network

```python
def join(cable: Cable, me: Machine, router: dict | None) -> None:
    claim(cable, me, f"fe80::{me.tail}")
    if router is None:
        print(f"  {me.name}: no router answers, so I stay on this cable")
    elif claim(cable, me, f"{router['prefix']}::{me.tail}"):
        me.gateway = router["address"]
        print(f"  {me.name}: my way out is {me.gateway}")
    cable.machines.append(me)
```

First the address for the cable, then the router, then the address for the world. In that order, because the second needs the first.

### Build 4: The race

```python
def connect(v6: float | None, v4: float | None, head_start: float | None) -> tuple[str, float]:
    """v6, v4: milliseconds until the connection stands, or None if nothing ever answers."""
    if head_start is None:                               # the old way: one after the other
        return ("IPv6", v6) if v6 is not None else ("IPv4", 21_000 + v4)
    runners = []
    if v6 is not None:
        runners.append((v6, "IPv6"))
    if v4 is not None:
        runners.append((head_start + v4, "IPv4"))
    when, who = min(runners)
    return who, when
```

`21_000` is the time that Windows waits before it gives up on a connection. Other systems wait longer.

### Check it

```text
a phone is plugged in
  phone: fe80::ff:fe00:1040 is mine
  phone: 2001:db8:10::ff:fe00:1040 is mine
  phone: my way out is fe80::ff:fe00:1001
a copy of it is plugged in
  clone: fe80::ff:fe00:1040 is taken
  clone: 2001:db8:10::ff:fe00:1040 is taken
on a cable without a router
  printer: fe80::ff:fe00:1050 is mine
  printer: no router answers, so I stay on this cable

opening a website                       old way         with a head start of 250 ms
  both work                   IPv6 after     30 ms       IPv6 after   30 ms
  IPv6 is slow                IPv6 after    900 ms       IPv4 after  282 ms
  IPv6 is broken              IPv4 after  21032 ms       IPv4 after  282 ms
  only IPv6                   IPv6 after     30 ms       IPv6 after   30 ms
```

- The clone has the same hardware address as the phone. This happens with copied virtual machines. Both of its addresses are refused, so it stays without any.
- The race turns 21 seconds into a quarter of a second.
- **Break it on purpose:** give IPv6 a head start of 0. When both work, the two are nearly tied, and IPv6 wins only by luck. Set IPv4 to 28 ms, and IPv6 is never used again, although it works. The head start is there to prefer the new version.

### Take it further

1. Let the clone try a random machine part when its own is refused. That is what privacy addresses do.
2. Add a second router that announces a different prefix. How many addresses does the phone have now, and which way out does it take?
3. Write NAT64 in two functions: from `192.0.2.80` to `64:ff9b::c000:250`, and back.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
when a card comes up:
  a = fe80:: + my machine part
  ask the neighbours for a; if nobody answers within a second, take it
  ask all routers: "is anyone there?"
  for each prefix that a router announces with "make your own":
    b = prefix + my machine part; ask, and take it
  default route = the router's fe80 address

connect to a name:
  look up both kinds of address
  start IPv6
  if it does not stand after 250 ms: start IPv4 as well
  use the first that stands, and close the other
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass, field


@dataclass
class Machine:
    name: str
    tail: str                                            # the second half of its addresses
    addresses: list[str] = field(default_factory=list)
    gateway: str | None = None


class Cable:
    """Everyone who is plugged in. A question goes to all of them."""

    def __init__(self) -> None:
        self.machines: list[Machine] = []

    def anyone_using(self, address: str) -> bool:
        return any(address in m.addresses for m in self.machines)


def claim(cable: Cable, me: Machine, address: str) -> bool:
    """Ask first whether anybody has it. Silence means yes, take it."""
    if cable.anyone_using(address):
        print(f"  {me.name}: {address} is taken")
        return False
    me.addresses.append(address)
    print(f"  {me.name}: {address} is mine")
    return True


def join(cable: Cable, me: Machine, router: dict | None) -> None:
    claim(cable, me, f"fe80::{me.tail}")
    if router is None:
        print(f"  {me.name}: no router answers, so I stay on this cable")
    elif claim(cable, me, f"{router['prefix']}::{me.tail}"):
        me.gateway = router["address"]
        print(f"  {me.name}: my way out is {me.gateway}")
    cable.machines.append(me)


def connect(v6: float | None, v4: float | None, head_start: float | None) -> tuple[str, float]:
    """v6, v4: milliseconds until the connection stands, or None if nothing ever answers."""
    if head_start is None:                               # the old way: one after the other
        return ("IPv6", v6) if v6 is not None else ("IPv4", 21_000 + v4)
    runners = []
    if v6 is not None:
        runners.append((v6, "IPv6"))
    if v4 is not None:
        runners.append((head_start + v4, "IPv4"))
    when, who = min(runners)
    return who, when


if __name__ == "__main__":
    cable = Cable()
    router = {"prefix": "2001:db8:10", "address": "fe80::ff:fe00:1001"}
    print("a phone is plugged in")
    join(cable, Machine("phone", "ff:fe00:1040"), router)
    print("a copy of it is plugged in")
    join(cable, Machine("clone", "ff:fe00:1040"), router)
    print("on a cable without a router")
    join(Cable(), Machine("printer", "ff:fe00:1050"), None)

    print("\nopening a website                       old way         with a head start of 250 ms")
    for label, v6, v4 in (("both work", 30, 32), ("IPv6 is slow", 900, 32), ("IPv6 is broken", None, 32), ("only IPv6", 30, None)):
        old, new = connect(v6, v4, None), connect(v6, v4, 250)
        print(f"  {label:20}{old[0]:>12} after {old[1]:6.0f} ms   {new[0]:>8} after {new[1]:4.0f} ms")
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check |
| --- | --- | --- |
| Only fe80 addresses | No router advertisement arrives | `tcpdump -n icmp6` while you replug the card |
| An address, but no default route | The router announces the network and not itself, or its 30 minutes ran out | `ip -6 route` |
| Every new connection takes a little too long, or some programs hang | IPv6 is broken further on | `curl -4` and `curl -6`, with [curl](/networking/tools/curl/) |
| An unknown prefix on all machines | Somebody else announces a router | `ip -6 route` shows its fe80 address; look for its card in the switch |
| `dadfailed` next to an address | Somebody else has it | A copied virtual machine with the same hardware address |
| One app fails on mobile data, and works on Wi-Fi | An IPv4 address in its code, on a network with IPv6 only | Use a name |

## Check yourself

<details class="check">
<summary>Your DHCPv6 server works. All machines have good addresses, and none can leave the network. What is missing?</summary>
<p>The router advertisement. DHCPv6 does not hand out a default route. Check whether the router sends advertisements, and whether the machines accept them.</p>
</details>

<details class="check">
<summary>The backup script takes over a minute to start its transfer, but the browser opens the same server at once. What do you try?</summary>
<p>The same connection with IPv4 only and with IPv6 only. If IPv6 hangs, the browser hides it with its race, and the script waits until its first attempt gives up. Then find out where IPv6 breaks. Until then, make the script use IPv4.</p>
</details>

<details class="check">
<summary>Somebody plugs a small home router into the office network, and an hour later half the machines have a second IPv6 address and slow internet. Explain.</summary>
<p>The box sends router advertisements to everyone on the cable, and all machines believe them. They make an address in its network, and some of them use it as their way out. A good switch can be told to accept router advertisements from one port only. The feature is called RA guard.</p>
</details>

<details class="check">
<summary>Why does the phone need its fe80 address before it can get a global one?</summary>
<p>It has to ask for a router, and a packet needs a source address. The link-local address is the one that it can make without knowing anything about the network.</p>
</details>
