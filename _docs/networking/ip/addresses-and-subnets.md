---
title: "IP Addresses and Subnets"
description: Read 192.168.10.20/24 as one number with a line through it. Decide in your head whether two machines are neighbours, divide a block between groups, and recognise the symptoms of a wrong mask.
level: Beginner
time: 30 min
prereqs:
  - /networking/link/arp/
next:
  - /networking/ip/the-ip-packet/
  - /networking/ip/routing/
---

## The problem

A hardware address identifies a card anywhere in the world, so why not send everything to hardware addresses?

Because they say nothing about *where* the card is. There are billions of them, and every router on earth would need a list with a line for each. It would be like a postal service in which every letter carries only the receiver's passport number.

A postal address works because it has two parts. A sorting office in Lisbon looks at "Japan" and stops reading. Only the last postman needs the house number. **Addresses that machines can use to find each other have to be built the same way: a part that says which network, and a part that says which machine in it.**

Then a router needs one line for each network instead of one for each machine. The question is where to draw the line between the two parts.

## Building the idea

### Step 1: An address is one number

`192.168.10.20` is a 32-bit number. The dots are only there for people: the 32 bits are cut into four groups of eight, and each group is written as a number from 0 to 255.

```text
192      .168      .10       .20
11000000  10101000  00001010  00010100
```

Thirty-two bits allow about 4.3 billion addresses.

### Step 2: Draw a line

Now cut the number in two. Everything to the left of the cut names the **network**, everything to the right names the **machine** in it. All machines on one network have the same left part.

Where is the cut? It can be anywhere, so it has to be written down: `192.168.10.20/24` means that the first 24 bits are the network. This is called the **prefix length**. With /24 the cut falls on a dot, which makes it easy: `192.168.10` is the network, and `.20` is the machine.

The older way to write the same thing is a **subnet mask**: a number that has ones where the network is and zeros where the machine is. For /24 it is `255.255.255.0`. You will meet both.

### Step 3: The question before every packet

This is what the cut is for. Before your machine sends anything, it asks:

> Is the network part of that address the same as mine?

If yes, the other machine is a **neighbour**. It is on the same cable or the same switches, so find its hardware address with [ARP](/networking/link/arp/) and send to it directly. If no, it is somewhere else, so give the packet to the router.

That is the whole decision, and it is made for every packet you send. Notice what it does not ask. It does not check whether the other machine is *really* there. The machine believes its own mask. **If the mask is wrong, the machine makes wrong decisions with full confidence.**

### Step 4: When the mask is wrong

Take the laptop, 192.168.10.20, and the file server, 192.168.20.5. They are in different networks with a router between them, and the correct prefix is /24.

Someone types /16 by mistake. Now the laptop compares only the first 16 bits. `192.168` equals `192.168`, so it concludes that the file server is a neighbour. It shouts "who has 192.168.20.5?" into its own network. The file server is not there. Nobody answers. "Destination Host Unreachable".

And everything else works. The internet works. The neighbours in 192.168.10.x work. The router is fine, the server is fine, other people reach it. Only this laptop cannot reach only that network. **A machine that can reach the whole world but not the next room has a wrong mask until proven otherwise.**

### Step 5: Two addresses are taken

In every subnet, two addresses are not for machines:

- the first, with all machine bits 0, is the name of the network itself: `192.168.10.0`
- the last, with all machine bits 1, is the **broadcast address**: `192.168.10.255`, which means everyone here

So a /24 has 256 addresses and room for 254 machines. Learn a few sizes by heart, and count from them. One bit more in the prefix halves the size.

| Prefix | Mask | Addresses | Machines | Typical use |
| --- | --- | --- | --- | --- |
| /16 | 255.255.0.0 | 65,536 | 65,534 | A whole company |
| /24 | 255.255.255.0 | 256 | 254 | A floor, a home |
| /25 | 255.255.255.128 | 128 | 126 | |
| /26 | 255.255.255.192 | 64 | 62 | |
| /27 | 255.255.255.224 | 32 | 30 | A small group |
| /30 | 255.255.255.252 | 4 | 2 | A cable between two routers |
| /32 | 255.255.255.255 | 1 | 1 | One single machine |

### Step 6: When the cut is not on a dot

`192.168.10.20/27`. Which network is that, and is `192.168.10.40` in it?

You do not need binary for this. A /27 has 32 addresses. So in the last group, the networks begin at multiples of 32: 0, 32, 64, 96. 20 lies between 0 and 31, so the network is `192.168.10.0/27`, and 40 is in the next one. They are not neighbours, although the first three numbers are the same.

That is the method for every case: **find the size of the block, count in steps of that size, and see between which two steps the address lies.**

### Step 7: Dividing a block

You are given 192.168.40.0/24, and have 100 staff, 50 phones, 12 cameras, and a cable between two routers. Each group should be its own network.

Give each group the smallest block that fits, and begin with the largest group. 100 machines need 102 addresses, and the next power of two is 128, a /25. Then 50 phones get 64 (/26), 12 cameras get 16 (/28), the cable gets 4 (/30). Largest first matters, because a block of 128 may only begin at a multiple of 128. If the small ones come first, they get in the way.

The program below does this. Leave room to grow: 126 places for 100 people is a plan for one year.

### Step 8: Special ranges

A few ranges have a fixed meaning, and to recognise them is half of a diagnosis.

| Range | Meaning |
| --- | --- |
| `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16` | **Private**. Anyone may use them inside, and no router on the internet will carry them |
| `127.0.0.0/8` | This machine itself |
| `169.254.0.0/16` | The machine made it up, because no DHCP server answered. Read it as "DHCP failed" |
| `100.64.0.0/10` | Between a provider and its customers. You share a public address with others |
| `224.0.0.0/4` | A [group of machines](/networking/ip/broadcast-multicast-anycast/), not one |
| `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24` | For examples in books, and in this practice network |

You may read elsewhere about classes A, B and C. That was the system before 1993, in which the first number decided where the cut was. It wasted so many addresses that it was replaced by the prefix length, called **CIDR**. If someone says "a class C", they mean a /24.

## What people get wrong

- **"The machine knows who is on its network."** It only knows its own address and mask, and calculates.
- **"192.168.10.x and 192.168.10.y are on the same network."** With a /24. With a /27, perhaps not.
- **"An address ending in .0 or .255 is always invalid."** In a /16, `10.1.0.255` is an ordinary machine.
- **"A bigger subnet is simpler, so use /16 everywhere."** It puts everyone into one broadcast domain, and there is no router between groups that could have rules.
- **"Private addresses are protected."** They cannot be reached from the internet directly. That is a side effect and not a guard.

## Try it yourself

{% include viz.html type="subnet-bits" title="Where the network ends" %}

1. Look at the two addresses as given. With /24, all 24 network bits match.
2. Change **The other address** to `192.168.20.5` and press **Work it out**. At which bit do they first differ?
3. Now drag **Prefix length** down until the answer changes to "yes, directly". You have just made the mistake of Step 4.
4. Go back to `192.168.10.30`, and drag the prefix up. Are the two still neighbours at /28? At /29? Say it before you look.
5. Set the prefix to 30. How many machines fit?

## See it for real

Everything the laptop knows about itself:

```text
laptop$ ip -br addr
eth0@if46        UP             192.168.10.20/24 2001:db8:10::20/64 fe80::ff:fe00:1020/64
```

`/24` is the important part. From it, Linux has made the second line of the routing table by itself:

```text
laptop$ ip route
default via 192.168.10.1 dev eth0
192.168.10.0/24 dev eth0 proto kernel scope link src 192.168.10.20
```

"192.168.10.0/24 is on eth0, directly." `scope link` is Linux for "these are neighbours".

You can ask the kernel for its decision without sending anything. A neighbour, and a stranger:

```text
laptop$ ip route get 192.168.10.30
192.168.10.30 dev eth0 src 192.168.10.20 uid 0
```

```text
laptop$ ip route get 192.0.2.80
192.0.2.80 via 192.168.10.1 dev eth0 src 192.168.10.20 uid 0
```

The second has `via 192.168.10.1`: through the router. That little word is the answer to Step 3.

Now break it. In the practice network, `break mask` gives the laptop a /16:

```text
laptop$ ip -br addr
lo               UNKNOWN        127.0.0.1/8 ::1/128
eth0@if46        UP             192.168.10.20/16 fe80::ff:fe00:1020/64
```

```text
laptop$ ping -c 3 192.168.20.5
PING 192.168.20.5 (192.168.20.5) 56(84) bytes of data.
From 192.168.10.20 icmp_seq=1 Destination Host Unreachable
From 192.168.10.20 icmp_seq=2 Destination Host Unreachable
From 192.168.10.20 icmp_seq=3 Destination Host Unreachable

--- 192.168.20.5 ping statistics ---
3 packets transmitted, 0 received, +3 errors, 100% packet loss, time 2092ms
pipe 3
```

```text
laptop$ ping -c 3 -W 1 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.
64 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=39.0 ms
64 bytes from 192.0.2.80: icmp_seq=2 ttl=61 time=25.0 ms
```

The world is reachable, and the next room is not. And look at who reports the error: `From 192.168.10.20`, the laptop itself. It asked with ARP and heard nothing. With the correct mask, a missing server is reported by the router: `From 192.168.10.1`. **The address behind "From" tells you which machine gave up.**

## Build it by hand

You will write the arithmetic behind every subnet calculator, about 55 lines, and check it against Python's own `ipaddress`.

### Build 1: Text to number and back

```python
def number(text: str) -> int:
    a, b, c, d = (int(part) for part in text.split("."))
    return a << 24 | b << 16 | c << 8 | d


def text(n: int) -> str:
    return ".".join(str(n >> shift & 255) for shift in (24, 16, 8, 0))
```

The operator `<<` with 24 moves the first number 24 bits to the left, to its place. `|` puts the parts together.

### Build 2: The mask

```python
def mask(length: int) -> int:
    return (0xFFFFFFFF << (32 - length)) & 0xFFFFFFFF


def network(address: str, length: int) -> int:
    return number(address) & mask(length)
```

The mask is a row of ones pushed to the left. `&` keeps the bits where both have a one, so `number & mask` erases the machine part. What is left is the network.

### Build 3: The question

```python
def neighbour(me: str, length: int, other: str) -> bool:
    """The question a machine asks before it sends anything."""
    return network(me, length) == network(other, length)
```

One line, and every machine on the internet runs it for every packet.

### Build 4: First, last, count

```python
def describe(address: str, length: int) -> str:
    first = network(address, length)
    last = first | ~mask(length) & 0xFFFFFFFF
    return f"{text(first)}/{length}: machines {text(first + 1)} to {text(last - 1)}, broadcast {text(last)}, {last - first - 1} in all"
```

`~mask` is the mask turned round, with ones where the machine part is. Put them into the network, and you have the last address.

### Build 5: Divide a block

```python
def carve(block: str, length: int, needs: dict[str, int]) -> list[tuple[str, str]]:
    """Give each group the smallest subnet that fits. Largest group first."""
    at, end = network(block, length), network(block, length) + (1 << 32 - length)
    plan = []
    for name, machines in sorted(needs.items(), key=lambda kv: -kv[1]):
        size = 1
        while size < machines + 2:                 # two addresses are taken in every subnet
            size *= 2
        plan.append((name, f"{text(at)}/{33 - size.bit_length()}"))
        at += size
    if at > end:
        raise ValueError("the block is too small")
    return plan
```

### Build 6: Use it

```python
print("192.168.10.20 is", number("192.168.10.20"), "or", f"{number('192.168.10.20'):032b}")
print(describe("192.168.10.20", 24))
print(describe("192.168.10.20", 27))
assert str(ipaddress.ip_network("192.168.10.20/27", strict=False)) == f"{text(network('192.168.10.20', 27))}/27"

print("\nis it my neighbour?")
for length, other in [(24, "192.168.10.30"), (24, "192.168.20.5"), (16, "192.168.20.5"), (27, "192.168.10.40")]:
    print(f"  192.168.10.20/{length} and {other:14} {neighbour('192.168.10.20', length, other)}")

print("\none block, four groups")
for name, subnet in carve("192.168.40.0", 24, {"staff": 100, "phones": 50, "cameras": 12, "link to router": 2}):
    print(f"  {name:15} {subnet}")
```

### Check it

```text
192.168.10.20 is 3232238100 or 11000000101010000000101000010100
192.168.10.0/24: machines 192.168.10.1 to 192.168.10.254, broadcast 192.168.10.255, 254 in all
192.168.10.0/27: machines 192.168.10.1 to 192.168.10.30, broadcast 192.168.10.31, 30 in all

is it my neighbour?
  192.168.10.20/24 and 192.168.10.30  True
  192.168.10.20/24 and 192.168.20.5   False
  192.168.10.20/16 and 192.168.20.5   True
  192.168.10.20/27 and 192.168.10.40  False

one block, four groups
  staff           192.168.40.0/25
  phones          192.168.40.128/26
  cameras         192.168.40.192/28
  link to router  192.168.40.208/30
```

- The third answer is the mistake of Step 4: with /16, the file server looks like a neighbour.
- The plan leaves 192.168.40.212 to .255 free.
- **Break it on purpose:** sort the groups from small to large. The cable gets .0 to .3, and the cameras get a block that starts at .4. Print `text(network("192.168.40.4", 28))`: a /28 that starts at .4 does not exist. The blocks overlap, and two groups would think that they own the same addresses.

### Take it further

1. Write `summarise`: given `10.1.0.0/24` and `10.1.1.0/24`, find the single block that covers both. When does it cover too much?
2. Write a function that lists all errors in a plan: overlaps, blocks that start in the wrong place, groups that are too large.
3. How many /27 fit into a /22? Answer in your head, then check.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
network(address, length) = address with its last (32 - length) bits set to 0

before sending to X:
  if network(X, my length) == network(me, my length):
    ask with ARP for X, send directly
  else:
    ask with ARP for the router, send to it
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import ipaddress


def number(text: str) -> int:
    a, b, c, d = (int(part) for part in text.split("."))
    return a << 24 | b << 16 | c << 8 | d


def text(n: int) -> str:
    return ".".join(str(n >> shift & 255) for shift in (24, 16, 8, 0))


def mask(length: int) -> int:
    return (0xFFFFFFFF << (32 - length)) & 0xFFFFFFFF


def network(address: str, length: int) -> int:
    return number(address) & mask(length)


def neighbour(me: str, length: int, other: str) -> bool:
    """The question a machine asks before it sends anything."""
    return network(me, length) == network(other, length)


def describe(address: str, length: int) -> str:
    first = network(address, length)
    last = first | ~mask(length) & 0xFFFFFFFF
    return f"{text(first)}/{length}: machines {text(first + 1)} to {text(last - 1)}, broadcast {text(last)}, {last - first - 1} in all"


def carve(block: str, length: int, needs: dict[str, int]) -> list[tuple[str, str]]:
    """Give each group the smallest subnet that fits. Largest group first."""
    at, end = network(block, length), network(block, length) + (1 << 32 - length)
    plan = []
    for name, machines in sorted(needs.items(), key=lambda kv: -kv[1]):
        size = 1
        while size < machines + 2:                 # two addresses are taken in every subnet
            size *= 2
        plan.append((name, f"{text(at)}/{33 - size.bit_length()}"))
        at += size
    if at > end:
        raise ValueError("the block is too small")
    return plan


if __name__ == "__main__":
    print("192.168.10.20 is", number("192.168.10.20"), "or", f"{number('192.168.10.20'):032b}")
    print(describe("192.168.10.20", 24))
    print(describe("192.168.10.20", 27))
    assert str(ipaddress.ip_network("192.168.10.20/27", strict=False)) == f"{text(network('192.168.10.20', 27))}/27"

    print("\nis it my neighbour?")
    for length, other in [(24, "192.168.10.30"), (24, "192.168.20.5"), (16, "192.168.20.5"), (27, "192.168.10.40")]:
        print(f"  192.168.10.20/{length} and {other:14} {neighbour('192.168.10.20', length, other)}")

    print("\none block, four groups")
    for name, subnet in carve("192.168.40.0", 24, {"staff": 100, "phones": 50, "cameras": 12, "link to router": 2}):
        print(f"  {name:15} {subnet}")
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check |
| --- | --- | --- |
| One machine reaches the internet, but not one other internal network | Its mask is too short | `ip addr`, compare the prefix with a machine that works |
| One machine reaches some neighbours and not others | Its mask is too long | The same |
| `169.254.x.x` | DHCP did not answer | [DHCP](/networking/services/dhcp/) |
| "Network is unreachable", at once | No route covers it, often no default route | `ip route` |
| Two offices cannot be joined by a VPN | Both use 192.168.1.0/24 | Compare the plans. One side has to change |

## Check yourself

<details class="check">
<summary>A machine has the address 10.4.77.130/26. What is its network, its broadcast address, and can it reach 10.4.77.200 directly?</summary>
<p>A /26 has 64 addresses, so blocks start at 0, 64, 128 and 192. 130 lies in 128 to 191. The network is 10.4.77.128/26, the broadcast address 10.4.77.191. 200 is in the next block, so it goes through the router.</p>
</details>

<details class="check">
<summary>A new printer at 192.168.10.40 can print for people at .33 to .62 and for nobody else on the same switch. Its settings say 255.255.255.224. Explain.</summary>
<p>That is a /27. The printer believes that its network is .32 to .63. Requests from .20 arrive, but the printer thinks that .20 is a stranger and sends its answer to the router, if it has one configured, or nowhere. The mask should be 255.255.255.0.</p>
</details>

<details class="check">
<summary>Why does a routing table need one line for a network of 200 machines, and not 200?</summary>
<p>All 200 share the network part, and the router compares only that. It does not need to know which machines exist. The last router finds the individual machine with ARP.</p>
</details>

<details class="check">
<summary>You need a subnet for 30 machines and one router. Is a /27 enough?</summary>
<p>No. A /27 has 32 addresses, minus two, so 30. The router needs one as well, which makes 31. Take a /26. And you would want room for next year's machines anyway.</p>
</details>
