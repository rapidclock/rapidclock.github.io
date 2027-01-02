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

The opposite mistake, a prefix that is too long, turns neighbours into strangers. The laptop then gives their packets to the router. What happens next depends on where the router is:

- If the router is still inside the laptop's small network, it passes the packets on to the neighbour and tells the laptop "you could have sent that yourself". Everything works, by a detour, and you may never notice.
- If the router itself is outside, the laptop cannot use it. It reaches the few neighbours inside its small network and nothing else.

"See it for real" shows both.

### Step 5: Two addresses are taken

In every subnet up to /30, two addresses are not for machines:

- the first, with all machine bits 0, is the name of the network itself: `192.168.10.0`
- the last, with all machine bits 1, is the **broadcast address**: `192.168.10.255`, which means everyone here

So a /24 has 256 addresses and room for 254 machines. Learn a few sizes by heart, and count from them. One bit more in the prefix halves the size. The two smallest sizes keep nothing back. On a cable with two ends nobody needs a broadcast, so both addresses of a /31 go to machines. A /32 is one single address.

| Prefix | Mask | Addresses | Machines | Typical use |
| --- | --- | --- | --- | --- |
| /16 | 255.255.0.0 | 65,536 | 65,534 | A whole company |
| /22 | 255.255.252.0 | 1,024 | 1,022 | A building |
| /24 | 255.255.255.0 | 256 | 254 | A floor, a home |
| /25 | 255.255.255.128 | 128 | 126 | |
| /26 | 255.255.255.192 | 64 | 62 | |
| /27 | 255.255.255.224 | 32 | 30 | A small group |
| /28 | 255.255.255.240 | 16 | 14 | A few servers |
| /29 | 255.255.255.248 | 8 | 6 | A handful of public addresses from a provider |
| /30 | 255.255.255.252 | 4 | 2 | A cable between two routers |
| /31 | 255.255.255.254 | 2 | 2 | The same cable, with no address to spare |
| /32 | 255.255.255.255 | 1 | 1 | One single machine |

### Step 6: When the cut is not on a dot

`192.168.10.20/27`. Which network is that, and is `192.168.10.40` in it?

You do not need binary for this. A /27 has 32 addresses. So in the last group, the networks begin at multiples of 32: 0, 32, 64, 96. 20 lies between 0 and 31, so the network is `192.168.10.0/27`, and 40 is in the next one. They are not neighbours, although the first three numbers are the same.

That is the method for every case: **find the size of the block, count in steps of that size, and see between which two steps the address lies.**

When the prefix is shorter than /24, the same steps happen in another number. First find the number in which the cut falls:

| Prefix | The cut is in | The numbers to the right of it |
| --- | --- | --- |
| /1 to /8 | the first number | belong to the machine |
| /9 to /16 | the second | belong to the machine |
| /17 to /24 | the third | belong to the machine |
| /25 to /32 | the fourth | |

Then count in that number. The step is 2 to the power of the bits that the cut leaves in it.

- `10.4.9.200/22`. The cut is in the third number. 24 minus 22 leaves 2 bits, so the third number counts in steps of 4: 0, 4, 8, 12. 9 lies between 8 and 11. The network is `10.4.8.0/22`, and it holds everything from 10.4.8.0 to 10.4.11.255.
- `172.20.200.9/12`. The cut is in the second number. 16 minus 12 leaves 4 bits, so it counts in steps of 16: 0, 16, 32. 20 lies between 16 and 31. The network is `172.16.0.0/12`, from 172.16.0.0 to 172.31.255.255.

A mask in the old notation tells you the step directly: 256 minus the number that is neither 255 nor 0. For `255.255.252.0` that is 4, in the third number.

### Step 7: Dividing a block

You are given 192.168.40.0/24, and have 100 staff, 50 phones, 12 cameras, and a cable that joins two routers and nothing else. Each group should be its own network, and the cable is one too: its two ends need an address each.

Count what needs an address in each group, and do not forget the router: it has one address in every network that it serves. That makes 101, 51 and 13, and 2 for the cable.

Give each group the smallest block that fits, and begin with the largest group. 101 addresses for machines need 103 in all, and the next power of two is 128, a /25. Then the 51 for the phones get 64 (/26), the 13 for the cameras get 16 (/28), and the cable gets 4 (/30). Largest first matters, because a block of 128 may only begin at a multiple of 128. If the small ones come first, they get in the way.

The program below does this. Leave room to grow: 126 places for 100 people is a plan for one year.

And what if a block is full after all? If the next one is free, one step is enough: 192.168.40.0/26 and 192.168.40.64/26 together are 192.168.40.0/25. Change the prefix on the router, then on the server that hands out the addresses ([DHCP](/networking/services/dhcp/)), then on every machine with a typed-in address, and no address has to change. That works only with the *right* neighbour: a /25 must begin at 0 or 128. So when you make a plan with room to spare, leave the free space next to the groups that will grow. If the neighbour is taken, the group gets a second block somewhere else, with a router between the two.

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
5. Set the prefix to 30. How many machines fit? And is **My address** still one that a machine may have?

### Ten masks to read

Reading a mask is a skill, and it becomes quick only with practice. Work each of these out on paper before you click. Every wrong line tells you which mistake leads to it.

{% include drill.html id="mask-block" %}

{% include drill.html id="mask-third" %}

{% include drill.html id="mask-second" %}

{% include drill.html id="mask-dotted" %}

{% include drill.html id="mask-neighbour" %}

{% include drill.html id="mask-broadcast" %}

{% include drill.html id="mask-count" %}

{% include drill.html id="mask-size" %}

{% include drill.html id="mask-short" %}

{% include drill.html id="mask-long" %}

## See it for real

Everything the laptop knows about itself:

```text
laptop$ ip -br addr
lo               UNKNOWN        127.0.0.1/8 ::1/128
eth0@if282       UP             192.168.10.20/24 2001:db8:10::20/64 fe80::ff:fe00:1020/64
```

`/24` is the important part. From it, Linux has made the second line of the routing table by itself:

```text
laptop$ ip route
default via 192.168.10.1 dev eth0
192.168.10.0/24 dev eth0 proto kernel scope link src 192.168.10.20
```

"192.168.10.0/24 is on eth0, directly." `scope link` is Linux for "these are neighbours", and `proto kernel` says that the kernel wrote this line itself, when the address was set.

You can ask the kernel for its decision without sending anything. A neighbour, and a stranger:

```text
laptop$ ip route get 192.168.10.30
192.168.10.30 dev eth0 src 192.168.10.20 uid 0
    cache
```

```text
laptop$ ip route get 192.0.2.80
192.0.2.80 via 192.168.10.1 dev eth0 src 192.168.10.20 uid 0
    cache
```

The second has `via 192.168.10.1`: through the router. That little word is the answer to Step 3.

### A mask that is too short

Now break it. `sudo ./netlab.sh break mask` gives the laptop a /16:

```text
laptop$ ip -br addr
lo               UNKNOWN        127.0.0.1/8 ::1/128
eth0@if282       UP             192.168.10.20/16 2001:db8:10::20/64 fe80::ff:fe00:1020/64
laptop$ ip route
default via 192.168.10.1 dev eth0
192.168.0.0/16 dev eth0 proto kernel scope link src 192.168.10.20
laptop$ ip route get 192.168.20.5
192.168.20.5 dev eth0 src 192.168.10.20 uid 0
    cache
```

The kernel has made a new second line from the new mask, and the file server has lost its `via`: the laptop now takes it for a neighbour.

```text
laptop$ ping -c 3 192.168.20.5
PING 192.168.20.5 (192.168.20.5) 56(84) bytes of data.
From 192.168.10.20 icmp_seq=1 Destination Host Unreachable
From 192.168.10.20 icmp_seq=2 Destination Host Unreachable
From 192.168.10.20 icmp_seq=3 Destination Host Unreachable

--- 192.168.20.5 ping statistics ---
3 packets transmitted, 0 received, +3 errors, 100% packet loss, time 2091ms
pipe 3
```

```text
laptop$ ping -c 3 -W 1 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.
64 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=57.8 ms
64 bytes from 192.0.2.80: icmp_seq=2 ttl=61 time=24.4 ms
64 bytes from 192.0.2.80: icmp_seq=3 ttl=61 time=25.0 ms

--- 192.0.2.80 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2005ms
rtt min/avg/max/mdev = 24.405/35.713/57.774/15.600 ms
```

The world is reachable, and the next room is not. And look at who reports the error: `From 192.168.10.20`, the laptop itself. It asked with ARP and heard nothing. With the correct mask, a missing server is reported by the router: `From 192.168.10.1`. **The address behind "From" tells you which machine gave up.**

### Repair it

Give the laptop the right address first, and take the wrong one away after that:

```text
laptop$ ip addr add 192.168.10.20/24 dev eth0
laptop$ ip addr del 192.168.10.20/16 dev eth0
laptop$ ip route
default via 192.168.10.1 dev eth0
192.168.10.0/24 dev eth0 proto kernel scope link src 192.168.10.20
laptop$ ping -c 2 192.168.20.5
PING 192.168.20.5 (192.168.20.5) 56(84) bytes of data.
64 bytes from 192.168.20.5: icmp_seq=1 ttl=63 time=16.9 ms
64 bytes from 192.168.20.5: icmp_seq=2 ttl=63 time=0.860 ms

--- 192.168.20.5 ping statistics ---
2 packets transmitted, 2 received, 0% packet loss, time 1004ms
rtt min/avg/max/mdev = 0.860/8.873/16.886/8.013 ms
```

`sudo ./netlab.sh check` ends with `All 18 tests pass, so the fault is repaired.`

The order matters. Do it the other way round, and for a moment the laptop has no IPv4 address at all. Linux then throws away every route that needed it, the default route too:

```text
laptop$ ip addr del 192.168.10.20/24 dev eth0
laptop$ ip route
laptop$ ping -c 1 192.0.2.80
ping: connect: Network is unreachable
laptop$ ip addr add 192.168.10.20/24 dev eth0
laptop$ ip route
192.168.10.0/24 dev eth0 proto kernel scope link src 192.168.10.20
```

The address is back, and the kernel has written its own line again. The way out is still missing, because that line was not the kernel's. Put it back by hand:

```text
laptop$ ip route add default via 192.168.10.1
```

On a server that you reach over this very interface, the wrong order locks you out. If only the *mask* is wrong, as here, add first and delete second.

**Do you want another address in the same network? Then this order is the trap.** Linux marks the second address of a network as `secondary`, and it throws the secondary ones away together with the first:

```text
laptop$ ip addr add 192.168.10.21/24 dev eth0
laptop$ ip -4 addr show dev eth0 | grep inet
    inet 192.168.10.20/24 scope global eth0
    inet 192.168.10.21/24 scope global secondary eth0
laptop$ ip addr del 192.168.10.20/24 dev eth0
laptop$ ip -br -4 addr show dev eth0; ip -4 route
```

The last two commands print nothing. One address was deleted, both are gone, and the routes with them. So write the whole change on one line. It runs to its end, even if your own connection breaks in the middle:

```bash
ip addr del 192.168.10.20/24 dev eth0; ip addr add 192.168.10.21/24 dev eth0; ip route add default via 192.168.10.1
```

(Or tell the kernel before you begin that the next one shall move up: `sysctl -w net.ipv4.conf.all.promote_secondaries=1`. On an Ubuntu server it often does so already, because systemd-networkd, the program that sets the addresses there, switches this on for its cards. `sysctl net.ipv4.conf.eth0.promote_secondaries` tells you: 1 is on.)

What you type with `ip` lasts until the machine restarts. A real machine reads its address from its settings when it starts, or gets it from [DHCP](/networking/services/dhcp/). So after a repair by hand, find the place where the wrong mask is written down, or the fault comes back with the next restart. On an Ubuntu server that is a file in `/etc/netplan/`, put into force with `sudo netplan apply`. On a desktop, NetworkManager keeps it: `nmcli connection show` lists the connections, and `nmcli connection modify` changes one. If the address comes from DHCP, the mask is wrong on the DHCP server, and every machine on that network has it.

### A mask that is too long

The office's machines sit at .1 (the router), .20 and .30. For a neighbour with a higher address, plug in the phone, which gets its address from the router's DHCP server:

```text
phone$ ip link set eth0 up
phone$ dhclient -4 eth0
phone$ ip -br -4 addr show dev eth0
eth0@if286       UP             192.168.10.110/24
```

Now give the laptop a /27. Its network shrinks to .0 to .31. The router is still inside, and the phone is not:

```text
laptop$ ip addr add 192.168.10.20/27 dev eth0
laptop$ ip addr del 192.168.10.20/24 dev eth0
laptop$ ip route get 192.168.10.110
192.168.10.110 via 192.168.10.1 dev eth0 src 192.168.10.20 uid 0
    cache
laptop$ ping -c 3 192.168.10.110
PING 192.168.10.110 (192.168.10.110) 56(84) bytes of data.
64 bytes from 192.168.10.110: icmp_seq=1 ttl=64 time=2.89 ms
From 192.168.10.1: icmp_seq=2 Redirect Host(New nexthop: 192.168.10.110)
64 bytes from 192.168.10.110: icmp_seq=2 ttl=64 time=4.58 ms
64 bytes from 192.168.10.110: icmp_seq=3 ttl=64 time=1.89 ms

--- 192.168.10.110 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2005ms
rtt min/avg/max/mdev = 1.889/3.119/4.581/1.111 ms
```

The phone answers, although the laptop takes it for a stranger. The laptop gave the packet to the router, and the router, which has the right mask, passed it on to the phone on the same cable. The line in the middle is the router's comment: `Redirect Host(New nexthop: 192.168.10.110)`, "that machine is next to you, send to it yourself". Linux follows the advice for five minutes:

```text
laptop$ ip route get 192.168.10.110
192.168.10.110 via 192.168.10.110 dev eth0 src 192.168.10.20 uid 0
    cache <redirected> expires 298sec
```

**A `Redirect` line in a ping is a hint that the mask of your own machine is too long**, or that a network has two routers and you were given the wrong one.

Now a /28. The laptop's network is .16 to .31, and the router at .1 is outside it:

```text
laptop$ ip -4 addr flush dev eth0
laptop$ ip addr add 192.168.10.20/28 dev eth0
laptop$ ip route add default via 192.168.10.1
Error: Nexthop has invalid gateway.
laptop$ ip route
192.168.10.16/28 dev eth0 proto kernel scope link src 192.168.10.20
laptop$ ping -c 1 192.168.10.30
64 bytes from 192.168.10.30: icmp_seq=1 ttl=64 time=1.01 ms
laptop$ ping -c 1 192.168.10.1
ping: connect: Network is unreachable
```

(Of the ping to .30, only the line with the answer is shown.) The desk at .30 is inside the small network and answers. The router is a stranger now, and a stranger cannot be the way out: Linux refuses the route. `sudo ./netlab.sh fix` puts everything back.

## Build it by hand

You will write the arithmetic behind every subnet calculator, about 60 lines, and check it against Python's own `ipaddress`.

### Build 1: Text to number and back

```python
import ipaddress


def number(text: str) -> int:
    a, b, c, d = (int(part) for part in text.split("."))
    return a << 24 | b << 16 | c << 8 | d


def text(n: int) -> str:
    return ".".join(str(n >> shift & 255) for shift in (24, 16, 8, 0))
```

`ipaddress` is Python's own module for addresses. Build 6 uses it once, to check your arithmetic against it. The operator `<<` with 24 moves the first number 24 bits to the left, to its place. `|` puts the parts together.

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
    if length > 30:                                # a /31 and a /32 keep nothing back
        return f"{text(first)}/{length}: machines {text(first)} to {text(last)}, no broadcast, {last - first + 1} in all"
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
for name, subnet in carve("192.168.40.0", 24, {"staff": 101, "phones": 51, "cameras": 13, "link to router": 2}):
    print(f"  {name:15} {subnet}")
```

The numbers for the three groups count the router's address in each of them, as in Step 7. Put the six pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 6 inside `if __name__ == "__main__":`.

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

Try each one before you open the solutions. The results to expect are in brackets.

1. Write `summarise`: given `10.1.0.0/24` and `10.1.1.0/24`, find the single block that covers both. When does it cover too much? (`10.1.0.0/23`, which covers exactly these two. For `10.1.1.0/24` and `10.1.2.0/24` the answer is `10.1.0.0/22`: four blocks for two, and two of them may belong to somebody else.)
2. Write a function that lists all errors in a plan: overlaps, blocks that start in the wrong place, groups that are too large. Try it on this one: staff `192.168.40.0/25` for 101 machines, phones `192.168.40.128/26` for 70, cameras `192.168.40.196/28` for 13, printers `192.168.40.176/28` for 5. (Three errors. The 70 phones have a /26 with room for 62, the cameras' block really starts at .192, and the printers sit inside the phones' block.)
3. How many /27 fit into a /22? Answer in your head, then check. (32. From /22 to /27 are 5 bits, and each bit doubles the number of blocks.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
def summarise(a: str, b: str) -> str:
    """1. The smallest single block that covers both blocks."""
    (addr_a, len_a), (addr_b, len_b) = a.split("/"), b.split("/")
    length = min(int(len_a), int(len_b))
    while network(addr_a, length) != network(addr_b, length):
        length -= 1                       # move the cut one bit to the left
    return f"{text(network(addr_a, length))}/{length}"


def errors(plan: dict[str, tuple[str, int]]) -> list[str]:
    """2. plan: group -> (block, how many addresses its machines need)."""
    found, spans = [], {}
    for name, (block, machines) in plan.items():
        address, cut = block.split("/")
        first = network(address, int(cut))
        size = 1 << 32 - int(cut)
        if first != number(address):
            found.append(f"{name}: {block} starts in the wrong place, "
                         f"that block is {text(first)}/{cut}")
        if machines > size - 2:
            found.append(f"{name}: {machines} machines, room for {size - 2}")
        spans[name] = (first, first + size - 1)
    names = list(spans)
    for i, one in enumerate(names):
        for two in names[i + 1:]:
            (a, b), (c, d) = spans[one], spans[two]
            if a <= d and c <= b:
                found.append(f"{one} and {two} overlap")
    return found


if __name__ == "__main__":
    print("1.", summarise("10.1.0.0/24", "10.1.1.0/24"))
    print("  ", summarise("10.1.1.0/24", "10.1.2.0/24"),
          "for 10.1.1.0/24 and 10.1.2.0/24: four blocks for two")

    print("2.")
    plan = {"staff": ("192.168.40.0/25", 101),
            "phones": ("192.168.40.128/26", 70),
            "cameras": ("192.168.40.196/28", 13),
            "printers": ("192.168.40.176/28", 5)}
    for line in errors(plan):
        print("  ", line)

    print("3.", (1 << 32 - 22) // (1 << 32 - 27), "blocks of /27 in a /22")
```

</details>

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
    if length > 30:                                # a /31 and a /32 keep nothing back
        return f"{text(first)}/{length}: machines {text(first)} to {text(last)}, no broadcast, {last - first + 1} in all"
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
    for name, subnet in carve("192.168.40.0", 24, {"staff": 101, "phones": 51, "cameras": 13, "link to router": 2}):
        print(f"  {name:15} {subnet}")
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check |
| --- | --- | --- |
| One machine reaches the internet, but not one other internal network | Its mask is too short | `ip addr`, compare the prefix with a machine that works. Repair: add the address with the right prefix, then delete the wrong one |
| One machine answers its nearest neighbours and nobody else, and everyone else is fine | *Its* mask is too long. Its answers to the others have no way out | Look at that machine, and not at those who complain: `ip addr` there. Repair as above |
| One machine reaches its nearest neighbours and nothing else, with "Network is unreachable" | Its mask is too long, and the router is outside its small network | `ip addr` and `ip route`: there is no default route, and adding it gives `Nexthop has invalid gateway` |
| Everything works, and ping shows `Redirect Host` lines | Its mask is too long, and the router is still inside | `ip addr`. `ip route get` for a neighbour shows `via` the router |
| `169.254.x.x` | DHCP did not answer | [DHCP](/networking/services/dhcp/) |
| "Network is unreachable", at once | No route covers it, often no default route | `ip route` |
| A whole range of addresses is never reached, always the same one, and the rest of that network works | Two blocks overlap. The longer prefix wins, so the shared range goes to the other network | List all blocks with their first and last address. On the router, `ip route get` for one address that works and one that does not: they leave by different cards. One of the two networks has to move |
| Two offices cannot be joined by a VPN, or you reach your own machine instead of theirs | Both use 192.168.1.0/24 | Compare the plans. One side has to change. Until then, [two translations](/networking/ip/nat/#two-networks-with-the-same-addresses) help |

## Check yourself

<details class="check">
<summary>A machine has the address 10.4.77.130/26. What is its network, its broadcast address, and can it reach 10.4.77.200 directly?</summary>
<p>A /26 has 64 addresses, so blocks start at 0, 64, 128 and 192. 130 lies in 128 to 191. The network is 10.4.77.128/26, the broadcast address 10.4.77.191. 200 is in the next block, so it goes through the router.</p>
</details>

<details class="check">
<summary>A new printer at 192.168.10.40 can print for people at .33 to .62 and for nobody else on the same switch. Its settings say 255.255.255.224. Explain.</summary>
<p>That is a /27. The printer believes that its network is .32 to .63. Requests from .20 arrive, but the printer takes .20 for a stranger, and an answer to a stranger needs a router. The office's router, 192.168.10.1, is outside the printer's small network as well, so the printer cannot use it, and the answer goes nowhere. The mask should be 255.255.255.0.</p>
</details>

<details class="check">
<summary>Why does a routing table need one line for a network of 200 machines, and not 200?</summary>
<p>All 200 share the network part, and the router compares only that. It does not need to know which machines exist. The last router finds the individual machine with ARP.</p>
</details>

<details class="check">
<summary>You need a subnet for 30 machines and one router. Is a /27 enough?</summary>
<p>No. A /27 has 32 addresses, minus two, so 30. The router needs one as well, which makes 31. Take a /26. And you would want room for next year's machines anyway.</p>
</details>
