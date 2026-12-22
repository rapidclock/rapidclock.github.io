---
title: "IPv6 addresses"
description: They look frightening for about ten minutes. Learn to read them, shorten them, and see at once what kind you are looking at, and why every card has several.
level: Intermediate
time: 25 min
prereqs:
  - /networking/ip/addresses-and-subnets/
next:
  - /networking/ip/ipv6-in-practice/
---

## The problem

IPv4 has four billion addresses, and the last free blocks were handed out in 2011. Since then we have been living on tricks: [NAT](/networking/ip/nat/), and NAT behind NAT. Every trick makes something else harder.

IPv6 solves it once and for all, with addresses that are four times as long. But then your screen shows `2001:db8:10::ff:fe00:1040`, and your card has three of them, one of which begins with `fe80` and does not work when you paste it into a browser. **What are you looking at?**

## Building the idea

### Step 1: Eight groups

An IPv6 address has 128 bits. Written in hexadecimal, that is 32 digits, in eight groups of four:

```text
2001:0db8:0010:0000:0000:0000:0000:0020
```

Two rules make it shorter:

1. Zeros at the front of a group may go: `0db8` becomes `db8`, and `0000` becomes `0`.
2. **One** run of zero groups may be replaced by `::`.

```text
2001:db8:10::20
```

To go back, count the groups you see, and fill up with zeros to eight. That is why `::` may appear only once. With two of them, nobody could say how many zeros belong in each.

### Step 2: The cut is in the middle

In IPv4 you had to calculate where the network ends. Here you nearly never do. The first 64 bits are the network, and the last 64 bits are the machine. That is four groups and four groups.

```text
2001:db8:10:0    :    0:0:0:20
network               machine
```

Every ordinary network is a **/64**. It has room for 18 million million million machines. That sounds like a waste, and it is meant to be. Nobody ever again has to ask whether a subnet is big enough.

A company gets a **/48**, which leaves it 16 bits, one whole group, to number its networks: 65,536 of them. A home gets at least a /64, and often a /56, which makes 256 networks.

You can put sense into that fourth group. `2001:db8:abcd:20::/64` for VLAN 20, for example. Then you can read an address aloud and know where it lives.

### Step 3: Several addresses on one card

An IPv4 card has one address. An IPv6 card has several, and it is meant to. The first digits tell you what each one is for:

| It begins with | Kind | Where it is good |
| --- | --- | --- |
| `2` or `3` | Global | Everywhere. Like a public IPv4 address |
| `fe80` | **Link-local** | Only on this cable. Every card has one, always |
| `fd` | Unique local | Inside your organisation. Like 192.168 |
| `ff` | Multicast | A group of machines, not one |
| `::1` | Loopback | This machine itself, like 127.0.0.1 |

The one that surprises people is **link-local**. As soon as a card comes up, it gives itself an address that begins with fe80. No router and no DHCP are needed. With it, machines on the same cable can talk before anybody has told them anything. And the default route of an IPv6 machine usually points to such an address.

All links in the world use the same fe80 network. So the address alone does not say which card to use. You have to add it, with a percent sign: `fe80::1%eth0`. Without it, you get "invalid argument".

### Step 4: Who chooses the last half?

There are three ways, and you can tell them apart:

- **A person.** Servers get short ones, like `::80`.
- **From the card's hardware address.** Take `02:00:00:00:10:40`, put `ff:fe` in the middle, and flip one bit: `0000:00ff:fe00:1040`. If you see `ff:fe` in the middle of the last half, this is what happened.
- **At random.** Laptops and phones prefer this today. An address made from the hardware would be the same in every café, and anybody could follow the device around. The random ones, called privacy addresses, are replaced after a day or so.

### Step 5: No broadcast, and no ARP

IPv6 has no address for "everybody". It has groups instead. `ff02::1` is the group of all machines on this link, and `ff02::2` that of all routers.

To find a neighbour's hardware address, IPv4 shouts at everyone with ARP. IPv6 asks in a very small group. The group's name is made from the last 24 bits of the address you are looking for. So to find `2001:db8:10::1` you ask in `ff02::1:ff00:1`. Nearly always, exactly one machine is in it. All others never even see the question.

The question is called a **neighbour solicitation**, and the answer a **neighbour advertisement**. Both are ICMPv6 messages. So if somebody blocks ICMP on an IPv6 network, machines cannot find each other any more, and *everything* stops.

## What people get wrong

- **"I must remember these."** Nobody does. You use names. IPv6 needs DNS more than IPv4 did.
- **"More addresses means strangers can scan me."** At a million tries per second, one /64 takes over half a million years. But machines still give themselves away by talking.
- **"fe80 addresses mean that IPv6 works."** They are there even with no router in sight. For the internet, you need one that begins with 2 or 3.
- **"`2001:db8::` is a real network."** It is reserved for documentation, and that is why it is on this page.
- **"You write it with a port like in IPv4."** The colons would clash, so it needs brackets: `http://[2001:db8:80::80]:8080/`.

## Try it yourself

{% include viz.html type="v6-parts" title="Take an address apart" %}

1. Open the phone's address. Which card did it come from?
2. Try `2001:db8:80::80`, a server's. Compare the last halves.
3. Try `fe80::1`, `fd12:3456:789a::5` and `ff02::1`. Name each kind before you press the button.
4. Try `2001::db8::1`. Why is it refused?

## See it for real

The phone in the lab has been told nothing. These are its addresses a few seconds after it was plugged in:

```text
phone$ ip -6 addr show dev eth0
196: eth0@if195: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000 link-netns sw1
    inet6 2001:db8:10::ff:fe00:1040/64 scope global dynamic mngtmpaddr
       valid_lft 3597sec preferred_lft 3597sec
    inet6 fe80::ff:fe00:1040/64 scope link
       valid_lft forever preferred_lft forever
```

The first is global and was made from the network's prefix and the card's hardware address. You can see `ff:fe`. It is valid for an hour and will be renewed. The second is link-local and lasts for ever.

Its routes:

```text
phone$ ip -6 route
2001:db8:10::/64 dev eth0 proto kernel metric 256 expires 3595sec pref medium
fe80::/64 dev eth0 proto kernel metric 256 pref medium
default via fe80::ff:fe00:1001 dev eth0 proto ra metric 1024 expires 1795sec hoplimit 64 pref medium
```

The default route points to an fe80 address. It is the router's address on this cable. For the next step, that is all one has to know.

Which groups does the laptop belong to?

```text
laptop$ ip -6 maddr show dev eth0
245:	eth0
	inet6 ff02::1:ff00:20
	inet6 ff02::1:ff00:1020
	inet6 ff02::1
	inet6 ff01::1
```

`ff02::1` is "all machines". The two with `ff00` are the question groups for its two addresses. Compare their ends with `2001:db8:10::20` and `fe80::ff:fe00:1020`.

And now something that has no equal in IPv4. One ping to the group of all machines, and everyone on the cable answers:

```text
laptop$ ping -c 2 -w 2 ff02::1%eth0
PING ff02::1%eth0 (ff02::1%eth0) 56 data bytes
64 bytes from fe80::ff:fe00:1020%eth0: icmp_seq=1 ttl=64 time=3.38 ms
64 bytes from fe80::38a9:85ff:fe2c:1978%eth0: icmp_seq=1 ttl=64 time=11.5 ms
64 bytes from fe80::ff:fe00:1001%eth0: icmp_seq=1 ttl=64 time=12.0 ms
64 bytes from fe80::ff:fe00:1030%eth0: icmp_seq=1 ttl=64 time=12.0 ms
```

This is the fastest way to see who else is on your cable. No scanner is needed.

## Build it by hand

You will build the arithmetic that your system does with these addresses: read, shorten, make one from a hardware address, name its kind, and find its question group. It is about 70 lines.

### Build 1: Read

```python
def groups(text: str) -> list[int]:
    """'2001:db8::1' to eight numbers. '::' stands for as many zeros as are missing."""
    if "::" in text:
        left, right = text.split("::")
        a = [int(g, 16) for g in left.split(":") if g]
        b = [int(g, 16) for g in right.split(":") if g]
        return a + [0] * (8 - len(a) - len(b)) + b
    return [int(g, 16) for g in text.split(":")]
```

### Build 2: Shorten

```python
def short(gs: list[int]) -> str:
    """Drop leading zeros, and replace the longest run of zero groups with '::'."""
    best_at, best_len, i = -1, 1, 0
    while i < 8:
        j = i
        while j < 8 and gs[j] == 0:
            j += 1
        if j - i > best_len:
            best_at, best_len = i, j - i
        i = max(j, i + 1)
    text = [f"{g:x}" for g in gs]
    if best_at < 0:
        return ":".join(text)
    return ":".join(text[:best_at]) + "::" + ":".join(text[best_at + best_len:])
```

It looks for the *longest* run of zeros. A single zero group is left as `0`, since `::` would not save anything.

### Build 3: From the card's address

```python
def from_mac(prefix: str, mac: str) -> str:
    """The second half of the address, made from the card's own address."""
    b = [int(x, 16) for x in mac.split(":")]
    b[0] ^= 2                                             # turn the 'made up' bit round
    b = b[:3] + [0xFF, 0xFE] + b[3:]                      # and stretch six bytes to eight
    return short(groups(prefix)[:4] + [b[i] << 8 | b[i + 1] for i in range(0, 8, 2)])
```

The bit that is flipped says "this address was made up by a person, not by the maker of the card". In IPv6 its meaning is turned round, so that hand-written addresses like `::20` are easy to type.

### Build 4: What kind is it?

```python
def kind(text: str) -> str:
    first = groups(text)[0]
    if groups(text) == [0] * 7 + [1]:
        return "this machine itself"
    if first & 0xFFC0 == 0xFE80:
        return "link-local: only on this cable"
    if first & 0xFE00 == 0xFC00:
        return "unique local: private"
    if first & 0xFF00 == 0xFF00:
        return "multicast: a group"
    if first & 0xE000 == 0x2000:
        return "global: public"
    return "something else"
```

Each kind is a prefix, and testing a prefix is the same mask operation as in IPv4.

### Build 5: The question group

```python
def question_group(text: str) -> str:
    """The small group in which a machine listens for questions about this address."""
    last = groups(text)
    return short([0xFF02, 0, 0, 0, 0, 1, 0xFF00 | last[6] & 0xFF, last[7]])
```

### Check it

```text
2001:0db8:0010:0000:0000:0000:0000:0020  2001:db8:10::20
fe80:0:0:0:0:ff:fe00:1020                fe80::ff:fe00:1020
2001:db8:0:1:0:0:0:1                     2001:db8:0:1::1
::1                                      ::1

the phone makes its own addresses
   fe80::ff:fe00:1040
   2001:db8:10::ff:fe00:1040

what kind is it?
  2001:db8:80::80      global: public
  fe80::ff:fe00:1040   link-local: only on this cable
  fd12:3456:789a::5    unique local: private
  ff02::1              multicast: a group
  ::1                  this machine itself

to find 2001:db8:10::1, ask in the group ff02::1:ff00:1
networks in one /48: 65,536   addresses in one /64: 18,446,744,073,709,551,616
```

- The two addresses that the program makes for the phone are exactly the ones you saw above.
- **Break it on purpose:** change `best_len` from 1 to 0 at the start, so that a single zero group is shortened too. The `assert` still passes for these four addresses. Add `2001:db8:1:2:3:4:0:6` to the list, and Python's own library disagrees. The standard says that `::` must not stand for one group only.

### Take it further

1. Write `same_network(a, b)` for /64. It takes one line.
2. Write a plan for a company with a /48, three sites and up to 50 VLANs per site, so that a person can read site and VLAN from an address.
3. How often do two random 64-bit machine parts clash in a network with 1,000 devices? (Look up the birthday problem.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
read(text):
  split at "::"; fill the gap with zeros until there are 8 groups

shorten(groups):
  drop leading zeros in each group
  replace the longest run of two or more zero groups with "::"

machine part from a hardware address:
  flip the second lowest bit of the first byte
  insert ff:fe in the middle

question group of an address:
  ff02::1:ff + its last 24 bits
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import ipaddress


def groups(text: str) -> list[int]:
    """'2001:db8::1' to eight numbers. '::' stands for as many zeros as are missing."""
    if "::" in text:
        left, right = text.split("::")
        a = [int(g, 16) for g in left.split(":") if g]
        b = [int(g, 16) for g in right.split(":") if g]
        return a + [0] * (8 - len(a) - len(b)) + b
    return [int(g, 16) for g in text.split(":")]


def short(gs: list[int]) -> str:
    """Drop leading zeros, and replace the longest run of zero groups with '::'."""
    best_at, best_len, i = -1, 1, 0
    while i < 8:
        j = i
        while j < 8 and gs[j] == 0:
            j += 1
        if j - i > best_len:
            best_at, best_len = i, j - i
        i = max(j, i + 1)
    text = [f"{g:x}" for g in gs]
    if best_at < 0:
        return ":".join(text)
    return ":".join(text[:best_at]) + "::" + ":".join(text[best_at + best_len:])


def from_mac(prefix: str, mac: str) -> str:
    """The second half of the address, made from the card's own address."""
    b = [int(x, 16) for x in mac.split(":")]
    b[0] ^= 2                                             # turn the 'made up' bit round
    b = b[:3] + [0xFF, 0xFE] + b[3:]                      # and stretch six bytes to eight
    return short(groups(prefix)[:4] + [b[i] << 8 | b[i + 1] for i in range(0, 8, 2)])


def kind(text: str) -> str:
    first = groups(text)[0]
    if groups(text) == [0] * 7 + [1]:
        return "this machine itself"
    if first & 0xFFC0 == 0xFE80:
        return "link-local: only on this cable"
    if first & 0xFE00 == 0xFC00:
        return "unique local: private"
    if first & 0xFF00 == 0xFF00:
        return "multicast: a group"
    if first & 0xE000 == 0x2000:
        return "global: public"
    return "something else"


def question_group(text: str) -> str:
    """The small group in which a machine listens for questions about this address."""
    last = groups(text)
    return short([0xFF02, 0, 0, 0, 0, 1, 0xFF00 | last[6] & 0xFF, last[7]])


if __name__ == "__main__":
    for text in ("2001:0db8:0010:0000:0000:0000:0000:0020", "fe80:0:0:0:0:ff:fe00:1020", "2001:db8:0:1:0:0:0:1", "::1"):
        assert short(groups(text)) == str(ipaddress.ip_address(text))
        print(f"{text:40} {short(groups(text))}")

    print("\nthe phone makes its own addresses")
    print("  ", from_mac("fe80::", "02:00:00:00:10:40"))
    print("  ", from_mac("2001:db8:10::", "02:00:00:00:10:40"))

    print("\nwhat kind is it?")
    for text in ("2001:db8:80::80", "fe80::ff:fe00:1040", "fd12:3456:789a::5", "ff02::1", "::1"):
        print(f"  {text:20} {kind(text)}")

    print("\nto find 2001:db8:10::1, ask in the group", question_group("2001:db8:10::1"))
    print("networks in one /48:", f"{2 ** (64 - 48):,}", "  addresses in one /64:", f"{2 ** 64:,}")
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check |
| --- | --- | --- |
| Only an `fe80` address | No router announces a network here | [ip](/networking/tools/ip/): `ip -6 addr`, and look for a default route |
| `Invalid argument` when you ping fe80:... | The card is missing | Add `%eth0` |
| `Name or service not known` for an address in a URL | The brackets are missing | `http://[...]/` |
| Two addresses that both look right | Normal: one fixed, one random | `ip -6 addr`, look for `temporary` |
| Neighbours cannot be reached at all | A firewall blocks ICMPv6 | `ip -6 neigh` shows FAILED |
| Access is refused although the address is on the list | The machine uses its random address | Allow the /64, or turn off random addresses on servers |

## Check yourself

<details class="check">
<summary>Write 2001:0db8:0000:0000:0001:0000:0000:0001 as short as possible.</summary>
<p>2001:db8::1:0:0:1. There are two runs of zeros of the same length. Only one may be replaced, and the rule is to take the first.</p>
</details>

<details class="check">
<summary>A colleague asks for "an IPv6 subnet with 500 addresses". What do you give them?</summary>
<p>A /64, like everybody else. The number of machines plays no role any more. Smaller networks break the automatic addresses, which need 64 bits for the machine part.</p>
</details>

<details class="check">
<summary>You see 2001:db8:10::ff:fe00:1040 in a log. What do you know about the device?</summary>
<p>It is in the network 2001:db8:10:0::/64, and its machine part has ff:fe in the middle. So it comes from the hardware address 02:00:00:00:10:40. You could look for that address in the switch's table and find the socket in the wall.</p>
</details>

<details class="check">
<summary>Why does blocking all ICMP hurt more in IPv6 than in IPv4?</summary>
<p>In IPv4, finding neighbours is ARP's job, and ARP is not ICMP. In IPv6, neighbour discovery, router announcements and "packet too big" are all ICMPv6. Without it, machines cannot find each other, get no address and no router, and long packets vanish.</p>
</details>
