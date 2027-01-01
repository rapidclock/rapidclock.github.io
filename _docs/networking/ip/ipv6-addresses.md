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

All links in the world use the same fe80 network. So the address alone does not say which card to use. You have to add it, with a percent sign: `fe80::1%eth0`. Without it, `ping` has to guess. On a machine with one card the guess is right. On a machine with several it is often wrong, and "See it for real" shows a router that asks on the wrong cable. Programs that open a connection, such as `ssh` and `curl`, don't even guess on Linux. They fail.

### Step 4: Who chooses the last half?

There are three ways, and you can tell them apart:

- **A person.** Servers get short ones, like `::80`.
- **From the card's hardware address.** Take `02:00:00:00:10:40`, put `ff:fe` in the middle, and flip one bit: `0000:00ff:fe00:1040`. If you see `ff:fe` in the middle of the last half, this is what happened.
- **At random.** Laptops and phones prefer this today. An address made from the hardware would be the same in every café, and anybody could follow the device around. There are two kinds of random halves, and a card often has both. One stays the same as long as you are in this network, and is a different one in the next (`stable-privacy` in the output of `ip`). The other is replaced after a day or so, and is used for connections to the outside (`temporary`). The second kind is what people call privacy addresses.

### Step 5: No broadcast, and no ARP

IPv6 has no address for "everybody". It has groups instead. `ff02::1` is the group of all machines on this link, and `ff02::2` that of all routers.

To find a neighbour's hardware address, IPv4 shouts at everyone with ARP. IPv6 asks in a very small group. The group's name is made from the last 24 bits of the address you are looking for. So to find `2001:db8:10::1` you ask in `ff02::1:ff00:1`. Nearly always, exactly one machine is in it. In all others, the network card throws the question away, and the machine is not disturbed.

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

In this section, the summary at the end of a ping is left out where it adds nothing.

The phone in the lab has just walked in. Its cable is plugged in, its card is switched off, and nobody has told it anything. Ask for its addresses, and then switch the card on:

```text
phone$ ip -6 addr show dev eth0
phone$ ip link set eth0 up
```

The first command prints nothing. Five seconds after the second:

```text
phone$ ip -6 addr show dev eth0
705: eth0@if704: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000 link-netns sw1
    inet6 2001:db8:10::ff:fe00:1040/64 scope global dynamic mngtmpaddr
       valid_lft 3596sec preferred_lft 3596sec
    inet6 fe80::ff:fe00:1040/64 scope link
       valid_lft forever preferred_lft forever
```

The second address is link-local, and lasts for ever. The card gave it to itself. The first is global. It was made from the network's prefix and the card's hardware address, 02:00:00:00:10:40: you can see `ff:fe` in the middle. `dynamic` says that the network handed it out. It is valid for an hour, and is renewed long before the hour is over.

Its routes:

```text
phone$ ip -6 route
2001:db8:10::/64 dev eth0 proto kernel metric 256 expires 3595sec pref medium
fe80::/64 dev eth0 proto kernel metric 256 pref medium
default via fe80::ff:fe00:1001 dev eth0 proto ra metric 1024 expires 1795sec hoplimit 64 pref medium
```

The default route points to an fe80 address. It is the router's address on this cable. `proto ra` says where the route came from: a *router advertisement*, a message that the router sends to newcomers. The [next page](/networking/ip/ipv6-in-practice/) watches that conversation.

The laptop got its address from a person:

```text
laptop$ ip -6 addr show dev eth0
657: eth0@if656: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000 link-netns sw1
    inet6 2001:db8:10::20/64 scope global nodad
       valid_lft forever preferred_lft forever
    inet6 fe80::ff:fe00:1020/64 scope link
       valid_lft forever preferred_lft forever
```

`::20` is short and easy to remember. (`nodad` is the lab's doing. It tells the card to skip a check that you will meet below.)

Which groups does the laptop belong to?

```text
laptop$ ip -6 maddr show dev eth0
657:	eth0
	inet6 ff02::1:ff00:20
	inet6 ff02::1:ff00:1020
	inet6 ff02::1
	inet6 ff01::1
```

`ff02::1` is "all machines". The two with `ff00` are the question groups for its two addresses. Compare their ends with `2001:db8:10::20` and `fe80::ff:fe00:1020`.

### The question for a neighbour

Step 5 said that IPv6 asks in a small group. Empty the laptop's list of neighbours with `ip -6 neigh flush dev eth0`, start a capture, and ping the desk:

```text
laptop$ tcpdump -t -n -i eth0 -c 4 icmp6
IP6 2001:db8:10::20 > ff02::1:ff00:30: ICMP6, neighbor solicitation, who has 2001:db8:10::30, length 32
IP6 2001:db8:10::30 > 2001:db8:10::20: ICMP6, neighbor advertisement, tgt is 2001:db8:10::30, length 32
IP6 2001:db8:10::20 > 2001:db8:10::30: ICMP6, echo request, id 15061, seq 1, length 64
IP6 2001:db8:10::30 > 2001:db8:10::20: ICMP6, echo reply, id 15061, seq 1, length 64
laptop$ ping -c 1 2001:db8:10::30 | sed -n 2p
64 bytes from 2001:db8:10::30: icmp_seq=1 ttl=64 time=2.36 ms
laptop$ ip -6 neigh show 2001:db8:10::30
2001:db8:10::30 dev eth0 lladdr 02:00:00:00:10:30 REACHABLE
```

Line 1 is the question: who has 2001:db8:10::30? It goes to `ff02::1:ff00:30`, the question group of that address, and not to everybody. Line 2 is the answer, to the laptop alone. Then comes the ping. The answer is kept in the list of neighbours, which is the ARP table of IPv6: `ip -6 neigh` shows it, and `REACHABLE`, `STALE` and `FAILED` mean what they mean [there](/networking/link/arp/).

### Everybody on the cable

And now something that has no equal in IPv4. One ping to the group of all machines, and everyone on the cable who answers pings at all writes back:

```text
laptop$ ping -c 2 -w 2 ff02::1%eth0
PING ff02::1%eth0 (ff02::1%eth0) 56 data bytes
64 bytes from fe80::ff:fe00:1020%eth0: icmp_seq=1 ttl=64 time=1.71 ms
64 bytes from fe80::f0ad:97ff:feef:c875%eth0: icmp_seq=1 ttl=64 time=5.96 ms
64 bytes from fe80::ff:fe00:1001%eth0: icmp_seq=1 ttl=64 time=6.35 ms
64 bytes from fe80::ff:fe00:1040%eth0: icmp_seq=1 ttl=64 time=6.37 ms
64 bytes from fe80::ff:fe00:1030%eth0: icmp_seq=1 ttl=64 time=6.37 ms
64 bytes from fe80::ff:fe00:1020%eth0: icmp_seq=2 ttl=64 time=0.471 ms

--- ff02::1%eth0 ping statistics ---
2 packets transmitted, 2 received, +4 duplicates, 0% packet loss, time 1003ms
rtt min/avg/max/mdev = 0.471/4.539/6.373/2.469 ms
```

Five machines answered the first ping, and `ping` calls four of them duplicates. They are the laptop itself (`1020`), the router (`1001`), the phone (`1040`), the desk (`1030`), and `fe80::f0ad:97ff:feef:c875`, which is on no map. It is the switch:

```text
sw1$ ip -6 addr show dev br0
2: br0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000
    inet6 fe80::f0ad:97ff:feef:c875/64 scope link
       valid_lft forever preferred_lft forever
```

The lab's switch is a Linux bridge, and a bridge has a card of its own, with a link-local address. That address is random, so yours will be another one. Managed switches in real networks answer in the same way.

This is the fastest way to see who else is on your cable. No scanner is needed. But a machine whose firewall drops pings is missing in the list, so the list proves who is there, and not who isn't.

### Which card?

An fe80 address needs its card. With `ping`, a machine with one card gets away without it:

```text
laptop$ ping -c 1 fe80::ff:fe00:1001
PING fe80::ff:fe00:1001 (fe80::ff:fe00:1001) 56 data bytes
64 bytes from fe80::ff:fe00:1001%eth0: icmp_seq=1 ttl=64 time=0.936 ms
```

The office router has three cards, and each has an fe80 network of its own:

```text
gw$ ip -6 route show fe80::/64
fe80::/64 dev eth0 proto kernel metric 256 pref medium
fe80::/64 dev eth1 proto kernel metric 256 pref medium
fe80::/64 dev eth2 proto kernel metric 256 pref medium
```

Ask it for the file server's link-local address. The file server is on eth1.

```text
gw$ ping -c 1 -W 1 fe80::ff:fe00:2005
PING fe80::ff:fe00:2005 (fe80::ff:fe00:2005) 56 data bytes

--- fe80::ff:fe00:2005 ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
gw$ ping -c 1 -W 1 fe80::ff:fe00:2005%eth1
PING fe80::ff:fe00:2005%eth1 (fe80::ff:fe00:2005%eth1) 56 data bytes
64 bytes from fe80::ff:fe00:2005%eth1: icmp_seq=1 ttl=64 time=1.42 ms
```

Without the card, Linux took the first fe80 route in its table, which is eth0, and asked on the wrong cable. `ssh fe80::ff:fe00:1030` without the card says `Invalid argument`, even on a machine with a single card. **So always write the card.**

### An address in a URL

```text
laptop$ curl -sS http://2001:db8:80::80/
curl: (3) URL rejected: Port number was not a decimal number between 0 and 65535
laptop$ curl -sS http://[2001:db8:80::80]/
<h1>Harbor</h1>
laptop$ curl -sS -o /dev/null -w "%{http_code}\n" http://[2001:db8:80::80]:80/
200
```

Without brackets, the colons of the address clash with the colon that stands in front of a port number, and `curl` cannot tell where the address ends. In brackets it works, with a port or without.

### Change it yourself

Give the laptop a second address, and look at once:

```text
laptop$ ip -6 addr add 2001:db8:10::77/64 dev eth0
laptop$ ip -6 addr show dev eth0 scope global
657: eth0@if656: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000 link-netns sw1
    inet6 2001:db8:10::77/64 scope global tentative
       valid_lft forever preferred_lft forever
    inet6 2001:db8:10::20/64 scope global nodad
       valid_lft forever preferred_lft forever
desk$ ping -c 1 2001:db8:10::77 | sed -n 2p
64 bytes from 2001:db8:10::77: icmp_seq=1 ttl=64 time=1004 ms
laptop$ ip -6 addr del 2001:db8:10::77/64 dev eth0
```

`tentative` means that the card is asking the cable whether somebody has this address already. Until the answer is "nobody", after one second, it may not use it. That is why the desk's first ping took a second (`time=1004 ms`). `del` takes the address away again.

Now try an address that is in use, the desk's:

```text
laptop$ ip -6 addr add 2001:db8:10::30/64 dev eth0
laptop$ ip -6 addr show dev eth0 scope global
657: eth0@if656: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000 link-netns sw1
    inet6 2001:db8:10::30/64 scope global dadfailed tentative
       valid_lft forever preferred_lft forever
    inet6 2001:db8:10::20/64 scope global nodad
       valid_lft forever preferred_lft forever
laptop$ ping -c 1 -W 1 -I 2001:db8:10::30 2001:db8:10::1
ping: bind icmp socket: Cannot assign requested address
laptop$ ip -6 addr del 2001:db8:10::30/64 dev eth0
```

`dadfailed`: somebody answered the question. The address stays on the card as a warning, and cannot be used. `ping` cannot even send from it. In IPv4, the same mistake gave you [two machines with one address](/networking/link/arp/) and a fault that comes and goes. Here the second machine simply does not get the address. (The check is called *duplicate address detection*, DAD for short.)

A route by hand works as in IPv4, with `-6` in front:

```text
laptop$ ip -6 route del default
laptop$ ping -c 1 2001:db8:80::80
ping: connect: Network is unreachable
laptop$ ip -6 route add default via fe80::ff:fe00:1001
Error: Egress device not specified.
laptop$ ip -6 route add default via fe80::ff:fe00:1001 dev eth0
laptop$ ip -6 route
2001:db8:10::/64 dev eth0 proto kernel metric 256 pref medium
fe80::/64 dev eth0 proto kernel metric 256 pref medium
default via fe80::ff:fe00:1001 dev eth0 metric 1024 pref medium
laptop$ ping -c 1 2001:db8:80::80 | sed -n 2p
64 bytes from 2001:db8:80::80: icmp_seq=1 ttl=61 time=41.0 ms
laptop$ ip -6 route replace default via 2001:db8:10::1
laptop$ ip -6 route
2001:db8:10::/64 dev eth0 proto kernel metric 256 pref medium
fe80::/64 dev eth0 proto kernel metric 256 pref medium
default via 2001:db8:10::1 dev eth0 metric 1024 pref medium
```

`Network is unreachable`: without a default route the laptop does not even try. A route through an fe80 address needs the card, and `ip` refuses to guess: `Egress device not specified`. With `dev eth0` it is accepted. The last command puts the lab's own route back.

As in IPv4, a change made with `ip` is gone after a restart. [IP Addresses and Subnets](/networking/ip/addresses-and-subnets/) says where the lasting settings live. And a router passes IPv6 packets on only if its own switch for that is on. It is a second switch, next to the one for IPv4:

```text
gw$ sysctl net.ipv6.conf.all.forwarding
net.ipv6.conf.all.forwarding = 1
```

### Somebody blocks ICMP: find it, repair it, prove it

"ICMP is only ping, and ping is only for attackers. We block it." In IPv4, you hardly notice this rule at first. Type the same one for IPv6, and let the laptop forget its neighbours. (Otherwise it lives on its old notes for some seconds, and the fault begins later than its cause.)

```text
laptop$ nft add table ip6 closed
laptop$ nft add chain ip6 closed in '{ type filter hook input priority 0; }'
laptop$ nft add rule ip6 closed in meta l4proto ipv6-icmp drop
laptop$ ip -6 neigh flush dev eth0
laptop$ curl -6 -sS -m 5 -o /dev/null -w '%{http_code}\n' http://web.harbor.example/
curl: (28) Connection timed out after 5002 milliseconds
000
laptop$ curl -4 -sS -m 5 -o /dev/null -w '%{http_code}\n' http://web.harbor.example/
200
```

IPv4 works, and IPv6 is dead. No rule says anything about web pages, and still no page comes. **Find it.** The first hop of every packet is the router, so ask what the laptop knows about it:

```text
laptop$ ip -6 neigh
2001:db8:10::1 dev eth0 INCOMPLETE
```

`INCOMPLETE`: the laptop has asked "who has this address?", and no answer has come. (After a few tries the word changes to `FAILED`.) So the laptop does not know the router's card, and can send nothing at all. Is the router silent, or is the laptop deaf? Watch the cable while you try again in a second window:

```text
laptop$ tcpdump -t -n -i eth0 icmp6
IP6 2001:db8:10::20 > ff02::1:ff00:1: ICMP6, neighbor solicitation, who has 2001:db8:10::1, length 32
IP6 2001:db8:10::1 > 2001:db8:10::20: ICMP6, neighbor advertisement, tgt is 2001:db8:10::1, length 32
IP6 2001:db8:10::20 > ff02::1:ff00:1: ICMP6, neighbor solicitation, who has 2001:db8:10::1, length 32
IP6 2001:db8:10::1 > 2001:db8:10::20: ICMP6, neighbor advertisement, tgt is 2001:db8:10::1, length 32
```

The router answers every time, and the laptop asks again as if it had heard nothing. tcpdump sees a packet *before* the machine's own rules do. So what tcpdump shows and the machine ignores was thrown away inside this machine. Look at the rules:

```text
laptop$ nft list ruleset
table ip6 closed {
        chain in {
                type filter hook input priority filter; policy accept;
                meta l4proto ipv6-icmp drop
        }
}
```

**Repair it and prove it:**

```text
laptop$ nft delete table ip6 closed
laptop$ curl -6 -sS -m 5 -o /dev/null -w '%{http_code}\n' http://web.harbor.example/
200
```

If you want to limit ICMPv6, limit only the ping: `icmpv6 type echo-request`. Nearly everything else in it is needed.

### Small pages come, large files don't: find it, repair it, prove it

Somebody reads this and writes a better rule. Neighbours and routers are allowed by name, and the rest of ICMPv6 is dropped. A day later: "The page opens, and the download hangs. Only with some visitors, and only with IPv6."

In the lab, make the line between the two providers narrow, and type this rule on the web server:

```text
isp1$ ip link set eth1 mtu 1400
isp2$ ip link set eth0 mtu 1400
web$ nft add table inet strict
web$ nft add chain inet strict in '{ type filter hook input priority 0; }'
web$ nft add rule inet strict in icmpv6 type '{ nd-neighbor-solicit, nd-neighbor-advert, nd-router-advert }' accept
web$ nft add rule inet strict in meta l4proto ipv6-icmp drop
laptop$ curl -6 -sS -m 8 -o /dev/null -w '%{size_download} bytes\n' http://web.harbor.example/
16 bytes
laptop$ curl -6 -sS -m 8 -o /dev/null -w '%{size_download} bytes\n' http://web.harbor.example/big.bin
curl: (28) Operation timed out after 8003 milliseconds with 0 bytes received
0 bytes
laptop$ curl -4 -sS -m 8 -o /dev/null -w '%{size_download} bytes\n' http://web.harbor.example/big.bin
20000000 bytes
```

**Find it.** The sender of the large packets is the web server, so watch there while the laptop tries again:

```text
web$ tcpdump -t -n -i eth0 icmp6
IP6 2001:db8:80::1 > 2001:db8:80::80: ICMP6, packet too big, mtu 1400, length 1240
IP6 2001:db8:80::1 > 2001:db8:80::80: ICMP6, packet too big, mtu 1400, length 1240
IP6 2001:db8:80::1 > 2001:db8:80::80: ICMP6, packet too big, mtu 1400, length 1240
```

A router tells the server the size that fits, again and again, and the server throws the message away. This message is more important here than in IPv4. An IPv4 router may cut a packet that is too large into pieces, if the sender has allowed it. **An IPv6 router never cuts.** The sender must make its packets smaller, and `packet-too-big` is the only way in which it can learn that. (IPv4 works in this example only because the rule doesn't touch its ICMP.)

**Repair it and prove it:** the message gets its place in the list, and one more that is easily forgotten.

```text
web$ nft flush chain inet strict in
web$ nft add rule inet strict in icmpv6 type '{ packet-too-big, nd-neighbor-solicit, nd-neighbor-advert, nd-router-advert, mld-listener-query }' accept
web$ nft add rule inet strict in meta l4proto ipv6-icmp drop
laptop$ curl -6 -sS -m 8 -o /dev/null -w '%{size_download} bytes\n' http://web.harbor.example/big.bin
20000000 bytes
```

So these five names are the least that a machine with IPv6 needs. The last one is a question that many managed switches ask every few minutes: which groups do you belong to? A machine that gives no answer is taken out of its question group after about four minutes, and then no neighbour finds it. A list that begins with `ct state established,related accept`, as on the [firewall page](/networking/machines/firewalls/), lets `packet-too-big` through as well, because it belongs to a connection that the machine knows. Write it down all the same: the next person to read the list then sees that it matters. `sudo ./netlab.sh fix` puts the wide line back.

## Build it by hand

You will build the arithmetic that your system does with these addresses: read, shorten, make one from a hardware address, name its kind, and find its question group. It is about 70 lines.

### Build 1: Read

```python
import ipaddress


def groups(text: str) -> list[int]:
    """'2001:db8::1' to eight numbers. '::' stands for as many zeros as are missing."""
    if "::" in text:
        left, right = text.split("::")
        a = [int(g, 16) for g in left.split(":") if g]
        b = [int(g, 16) for g in right.split(":") if g]
        gs = a + [0] * (8 - len(a) - len(b)) + b
    else:
        gs = [int(g, 16) for g in text.split(":")]
    if len(gs) != 8:
        raise ValueError(f"{text} does not have eight groups")
    return gs
```

`ipaddress` is Python's own module for addresses. The last piece uses it as a referee, to check your `short` against it.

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

### Build 6: Use it

```python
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

Put the six pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 6 inside `if __name__ == "__main__":`.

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

Try each one before you open the solutions. The results to expect are in brackets.

1. Write `same_network(a, b)` for /64. It takes one line. (`2001:db8:10::20` and `2001:db8:10::ff:fe00:1040`: `True`. `2001:db8:10::20` and `2001:db8:20::5`: `False`. Two fe80 addresses also give `True`, and yet they can be on two different cables. For fe80, the card decides.)
2. Write a plan for a company with a /48, three sites and up to 50 VLANs per site, so that a person can read site and VLAN from an address. (One answer: the fourth group gets one digit for the site and three for the VLAN. Site 2, VLAN 20 is `2001:db8:abcd:2020::/64`. That makes 150 networks, and each site is one /52, `2001:db8:abcd:2000::/52` for site 2, so the routers between the sites need one route for each site.)
3. How often do two random 64-bit machine parts clash in a network with 1,000 devices? Look up the birthday problem. Count the pairs and divide by `2**64`: a Python float is too coarse for the exact product, and you would get 0.0. (About 2.7 times in a hundred million million tries, `2.7e-14`. With a million devices it is `2.7e-08`. One chance in two needs about five thousand million devices on one cable.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
import math


def same_network(a: str, b: str) -> bool:
    """1. In a /64 the network is the first four groups."""
    return groups(a)[:4] == groups(b)[:4]


def plan(site: int, vlan: int) -> str:
    """2. The fourth group: one digit for the site, three for the VLAN."""
    assert 1 <= site <= 9 and 1 <= vlan <= 999
    return f"2001:db8:abcd:{site}{vlan:03d}::/64"


def read_plan(address: str) -> tuple[int, int]:
    """The way back: which site and which VLAN is this address in?"""
    fourth = f"{groups(address)[3]:04x}"
    return int(fourth[0]), int(fourth[1:])


def clash(devices: int, bits: int = 64) -> float:
    """3. The chance that at least two of them choose the same number."""
    pairs = devices * (devices - 1) / 2
    return -math.expm1(-pairs / 2 ** bits)


if __name__ == "__main__":
    print("1. the same /64?")
    for a, b in (("2001:db8:10::20", "2001:db8:10::ff:fe00:1040"),
                 ("2001:db8:10::20", "2001:db8:20::5"),
                 ("fe80::ff:fe00:1020", "fe80::ff:fe00:1001")):
        print(f"  {a} and {b}: {same_network(a, b)}")

    print("2. a plan that a person can read")
    for site, vlan in ((1, 10), (2, 20), (3, 50)):
        print(f"  site {site}, VLAN {vlan}: {plan(site, vlan)}")
    print("  2001:db8:abcd:2020::15 is in site and VLAN",
          read_plan("2001:db8:abcd:2020::15"))
    nets = {plan(s, v) for s in (1, 2, 3) for v in range(1, 51)}
    site2 = ipaddress.ip_network("2001:db8:abcd:2000::/52")
    inside = sum(ipaddress.ip_network(n).subnet_of(site2) for n in nets)
    print(f"  {len(nets)} networks, {inside} of them in site 2's /52")

    print("3. two devices with the same random half")
    for devices in (1_000, 1_000_000):
        print(f"  {devices:>9,} devices: {clash(devices):.1e}")
    half = math.sqrt(2 * math.log(2) * 2 ** 64)
    print(f"  one chance in two needs about {half:,.0f} devices")
```

</details>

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
        gs = a + [0] * (8 - len(a) - len(b)) + b
    else:
        gs = [int(g, 16) for g in text.split(":")]
    if len(gs) != 8:
        raise ValueError(f"{text} does not have eight groups")
    return gs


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
| No answer from an fe80 address, on a machine with several cards | The card is missing, and the system asked on the wrong cable | Add the card: `%eth1` |
| `Invalid argument` from `ssh` or `nc`, with an fe80 address | The card is missing | Add the card: `%eth0` |
| `Egress device not specified` | A route through an fe80 address without its card | Add `dev eth0` |
| `URL rejected: Port number was not a decimal number` from curl | The brackets are missing | `http://[...]/` |
| `dadfailed` next to an address | Somebody else on the cable has it | From a third machine on the same cable: `ping -c 1 ADDRESS`, and then `ip -6 neigh` shows the other one's hardware address. Give one of the two another address |
| Two addresses that both look right | Normal: one fixed, one random | `ip -6 addr`, look for `temporary` |
| Small pages load over IPv6, large ones hang | Somebody drops the message `packet-too-big` | `tcpdump -n icmp6` at the sender. [Allow it](#small-pages-come-large-files-dont-find-it-repair-it-prove-it) |
| Neighbours cannot be reached at all | A firewall blocks ICMPv6 | `ip -6 neigh` shows INCOMPLETE or FAILED. [Take the rule out](#somebody-blocks-icmp-find-it-repair-it-prove-it) |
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
