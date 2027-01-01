---
title: "IPv6 in practice"
description: Plug in a device and it gets an address, a router and a way out without asking any server. Then two versions of the internet run side by side, and some of the strangest faults are born.
level: Intermediate
time: 35 min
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

A card that comes up gives itself a link-local address, `fe80::` plus its own machine part. Before it uses the address, it asks the neighbours: *does anybody have this one?* If there is silence for a second, the address is its own.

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

The owner of the network loses something: there is no list of who had which address. If you need one, there is **DHCPv6**, which hands out addresses in the way you know from IPv4. Two flags in the router advertisement say what is on offer. `auto` stands behind a prefix and means "make your own address in it". `managed` means "a DHCPv6 server hands out addresses". They do not exclude each other: if both are set, most machines take one address of each kind, and the server's list has holes. Android devices take no single address from DHCPv6, so most networks with phones in them stay with SLAAC. (Since 2025, Android can ask a DHCPv6 server for a whole prefix of its own, and then makes its addresses in that. This is called *prefix delegation*.)

The router always comes from the advertisement, never from DHCPv6. Remember that, because a DHCPv6 server that works perfectly does not help if the router keeps quiet.

### Step 4: Two internets at once

A machine that has both is called **dual stack**. A name like `web.harbor.example` can have an IPv4 address (an A record) and an IPv6 address (an AAAA record). Which one does your program take?

The system sorts them, and usually puts IPv6 first. Suppose now that your IPv6 is broken somewhere behind your router. You have an address, you have a router, everything looks right. Your browser tries IPv6, waits, and waits. After a long time, up to two minutes, it gives up and tries IPv4, which works at once.

So the user says: "The internet is slow." Not "IPv6 is broken", because nobody can see that.

### Step 5: A race

Browsers have solved this with a race that has the name **happy eyeballs**. They start with IPv6. If the connection does not stand after about 250 milliseconds, they start IPv4 as well, without giving up the first. The one that is ready first wins.

It works so well that a broken IPv6 can go unnoticed for years. The price is that your browser is fine, while a simple script without the race hangs. When *one* program is slow and the browser is fast, think of this.

### Step 6: Only IPv6

Some mobile networks give their phones no IPv4 at all. How do they reach a website that has only an IPv4 address? The provider's DNS server invents an IPv6 address for it, with the IPv4 address hidden in the last 32 bits: `64:ff9b::192.0.2.80`. Packets for that prefix go to a translator, which turns them into IPv4. This is **NAT64** with **DNS64**. Programs that use names do not notice. Programs with an IPv4 address written into their code need a second translator, on the phone itself, which turns their IPv4 packets into IPv6. The pair is called **464XLAT**, and Android has it built in. On a device without it, such a program fails.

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

### A device is plugged in

When the lab starts, the phone's cable is in and its card is switched off. Start a capture on the office router. Then switch the phone's card on, in a second terminal, with `sudo ./netlab.sh run phone ip link set eth0 up`.

```text
gw$ tcpdump -t -n -i eth0 icmp6
IP6 :: > ff02::1:ff00:1040: ICMP6, neighbor solicitation, who has fe80::ff:fe00:1040, length 32
IP6 fe80::ff:fe00:1040 > ff02::2: ICMP6, router solicitation, length 16
IP6 fe80::ff:fe00:1001 > fe80::ff:fe00:1040: ICMP6, router advertisement, length 88
IP6 :: > ff02::1:ff00:1040: ICMP6, neighbor solicitation, who has 2001:db8:10::ff:fe00:1040, length 32
IP6 fe80::ff:fe00:1001 > fe80::ff:fe00:1040: ICMP6, neighbor solicitation, who has fe80::ff:fe00:1040, length 32
IP6 fe80::ff:fe00:1040 > fe80::ff:fe00:1001: ICMP6, neighbor advertisement, tgt is fe80::ff:fe00:1040, length 24
```

These six lines are Steps 1 to 3:

1. The phone asks whether anybody has `fe80::ff:fe00:1040`. The sender is `::`, which means "no address", because it has none yet. The question goes to the question group of that address.
2. Nobody objected for a second, so the address is the phone's. From it, the phone asks the group of all routers, `ff02::2`: a router solicitation.
3. The router answers with a router advertisement, to the phone alone.
4. The phone has made its global address from the advertisement, and asks whether anybody has that one.
5. The router checks that the phone can be reached at the hardware address that it gave.
6. The phone says yes.

Five seconds after the card came up, the phone is on the internet:

```text
phone$ ip -6 addr show dev eth0
727: eth0@if726: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000 link-netns sw1
    inet6 2001:db8:10::ff:fe00:1040/64 scope global dynamic mngtmpaddr
       valid_lft 3596sec preferred_lft 3596sec
    inet6 fe80::ff:fe00:1040/64 scope link
       valid_lft forever preferred_lft forever
```

What did the router say? With `-v`, tcpdump prints a message in full. The filter `ip6[40] == 134` picks the ICMPv6 messages of type 134, which are the router advertisements. (The IPv6 header is always 40 bytes long, so byte 40 is the first one behind it, and an ICMPv6 message begins with its type.) Switch the phone's card off and on again to get one:

```text
gw$ tcpdump -t -v -n -i eth0 -c 1 'icmp6 and ip6[40] == 134'
IP6 (class 0xc0, flowlabel 0x9e45d, hlim 255, next-header ICMPv6 (58) payload length: 88) fe80::ff:fe00:1001 > fe80::ff:fe00:1040: [icmp6 sum ok] ICMP6, router advertisement, length 88
	hop limit 64, Flags [other stateful], pref medium, router lifetime 1800s, reachable time 0ms, retrans timer 0ms
	  prefix info option (3), length 32 (4): 2001:db8:10::/64, Flags [onlink, auto], valid time 3600s, pref. time 3600s
	  mtu option (5), length 8 (1):  1500
	  source link-address option (1), length 8 (1): 02:00:00:00:10:01
	  rdnss option (25), length 24 (3):  lifetime 3600s, addr: fe80::ff:fe00:1001
```

Read it against the list in Step 2:

- `prefix info option`: the network here is 2001:db8:10::/64. `auto` means "you may make your own address in it", and it is valid for 3,600 seconds.
- `router lifetime 1800s`: I am a router, for the next 30 minutes.
- `rdnss option`: a DNS server, here the router itself.
- `Flags [other stateful]`: "ask DHCPv6 for other settings". If addresses came from DHCPv6, the word `managed` would be here.
- `source link-address option`: the router's hardware address, so the phone need not ask for it.

### Two internets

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
 1  2001:db8:10::1  2.740 ms
 2  2001:db8:ff::1  5.117 ms
 3  2001:db8:fe::2  23.260 ms
 4  2001:db8:80::80  24.339 ms
```

How long does a page take? `curl` can print when each stage was reached, in seconds:

```text
laptop$ curl -s -o /dev/null -w 'dns %{time_namelookup}\nconnect %{time_connect}\ntls %{time_appconnect}\nfirst byte %{time_starttransfer}\ntotal %{time_total}\nfrom %{remote_ip}\n' https://web.harbor.example/
dns 0.039858
connect 0.070398
tls 0.409194
first byte 0.480105
total 0.486618
from 2001:db8:80::80
```

The connection stood 30 ms after the name was known (0.070 minus 0.040). Keep these numbers for the comparison.

### The fault that hides

Now break it with `sudo ./netlab.sh break ipv6-only-broken`. The laptop keeps its address and its router. Pings:

```text
laptop$ ping -c 3 -W 1 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.
64 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=29.5 ms
64 bytes from 192.0.2.80: icmp_seq=2 ttl=61 time=24.8 ms
64 bytes from 192.0.2.80: icmp_seq=3 ttl=61 time=24.3 ms

--- 192.0.2.80 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2005ms
rtt min/avg/max/mdev = 24.338/26.188/29.461/2.320 ms
laptop$ ping -6 -c 3 -W 1 2001:db8:80::80
PING 2001:db8:80::80 (2001:db8:80::80) 56 data bytes

--- 2001:db8:80::80 ping statistics ---
3 packets transmitted, 0 received, 100% packet loss, time 2059ms
```

What does the user see? The same `curl` as before:

```text
laptop$ curl -s -o /dev/null -w 'dns %{time_namelookup}\nconnect %{time_connect}\ntls %{time_appconnect}\nfirst byte %{time_starttransfer}\ntotal %{time_total}\nfrom %{remote_ip}\n' https://web.harbor.example/
dns 0.039309
connect 0.276635
tls 0.481440
first byte 0.529801
total 0.534817
from 192.0.2.80
```

The page came, over IPv4. Between the name and the connection lie 237 ms now (0.277 minus 0.039), for a server that is 25 ms away. `curl` has the race built in, with a head start of 200 ms for IPv6. Those 200 ms are the only trace of the fault.

A program without the race shows what the race hides. Python's standard library tries the addresses one after the other:

```text
laptop$ time python3 -c "import urllib.request; print(urllib.request.urlopen('http://web.harbor.example/').read())"
b'<h1>Harbor</h1>\n'

real	2m14.481s
user	0m1.303s
sys	0m0.413s
```

Two minutes and fourteen seconds for one small page. The program tried IPv6, the system repeated its first packet again and again until it gave up, and only then came IPv4. A backup script that "has been slow since Tuesday" looks exactly like this.

Force the version, and the fault stands in the open:

```text
laptop$ curl -6 -sS -m 10 https://web.harbor.example/
curl: (28) Connection timed out after 10003 milliseconds
laptop$ curl -4 -sS -m 10 https://web.harbor.example/
<h1>Harbor</h1>
```

**Test both versions, one at a time.** It takes ten seconds and rules out half of the strange cases.

### Find the place, and repair it

`sudo ./netlab.sh check` fails in two of its 18 tests: `the web server answers ping, IPv6` and `the page arrives by HTTPS, IPv6`. So IPv6 is broken, and only towards web. Where does it stop? Ask the path:

```text
laptop$ traceroute -6 -n -q 1 -w 1 -m 6 2001:db8:80::80
traceroute to 2001:db8:80::80 (2001:db8:80::80), 6 hops max, 80 byte packets
 1  2001:db8:10::1  4.154 ms
 2  *
 3  *
 4  *
 5  *
 6  *
```

The office router answers, and after it nobody does. In the healthy path above, the next one was 2001:db8:ff::1, the first provider's router. Is that router dead? Ping the addresses of the healthy path, one after the other:

```text
laptop$ for a in 2001:db8:10::1 2001:db8:ff::1 2001:db8:fe::2 2001:db8:80::80; do ping -6 -c 1 -W 1 $a >/dev/null && echo "$a answers" || echo "$a is silent"; done
2001:db8:10::1 answers
2001:db8:ff::1 answers
2001:db8:fe::2 answers
2001:db8:80::80 is silent
```

Both providers' routers are alive. Only the last step is silent. So the path is fine as far as the second provider, and what is missing is the way into one network, 2001:db8:80::/64. The first provider's router showed a star in the traceroute because it throws these packets away without a word, which is the same silence as the firewall's `drop` on the [ICMP page](/networking/ip/icmp/).

In real life, your part ends here. The router belongs to the provider, and you send them the traceroute and the four pings. In the lab you may look into it:

```text
isp1$ ip -6 route
2001:db8:10::/64 via 2001:db8:ff::2 dev eth0 metric 1024 pref medium
2001:db8:20::/64 via 2001:db8:ff::2 dev eth0 metric 1024 pref medium
blackhole 2001:db8:80::/64 dev lo metric 1024 pref medium
2001:db8:fe::/64 dev eth1 proto kernel metric 256 pref medium
2001:db8:ff::/64 dev eth0 proto kernel metric 256 pref medium
fe80::/64 dev eth0 proto kernel metric 256 pref medium
fe80::/64 dev eth1 proto kernel metric 256 pref medium
isp1$ ip -6 route get 2001:db8:80::80
RTNETLINK answers: Invalid argument
```

`blackhole 2001:db8:80::/64`: a route that says "throw it away". (`ip -6 route get` has no way to show for it, and says `Invalid argument`.) The healthy traceroute tells you what the route should be: its hop 3 was 2001:db8:fe::2. Put it back, and prove it:

```text
isp1$ ip -6 route replace 2001:db8:80::/64 via 2001:db8:fe::2
laptop$ ping -6 -c 1 2001:db8:80::80
PING 2001:db8:80::80 (2001:db8:80::80) 56 data bytes
64 bytes from 2001:db8:80::80: icmp_seq=1 ttl=61 time=24.7 ms

--- 2001:db8:80::80 ping statistics ---
1 packets transmitted, 1 received, 0% packet loss, time 0ms
rtt min/avg/max/mdev = 24.747/24.747/24.747/0.000 ms
laptop$ curl -s -o /dev/null -w 'dns %{time_namelookup}\nconnect %{time_connect}\ntls %{time_appconnect}\nfirst byte %{time_starttransfer}\ntotal %{time_total}\nfrom %{remote_ip}\n' https://web.harbor.example/
dns 0.033316
connect 0.064887
tls 0.259642
first byte 0.305034
total 0.310140
from 2001:db8:80::80
```

The connection stands 32 ms after the name again, and the page comes from the IPv6 address. `sudo ./netlab.sh check` ends with:

```text
All 18 tests pass, so the fault is repaired. It was:
The first provider throws away IPv6 traffic to the data centre. IPv4 is fine.
```

While a provider repairs its side, you can tell your own machines to prefer IPv4. On Linux that is one line in the file `/etc/gai.conf`, where it waits as a comment: `precedence ::ffff:0:0/96  100`. Take it out again afterwards, or the next fault of this kind is hidden from you too.

### A machine that says "I am the router"

On an IPv6 network, a machine doesn't need a server to learn its way out. A router calls into the room "I am the router", and everybody who hears it writes it down. This is comfortable. It also means that **anybody in the room can call it out**.

Mostly it happens by accident. Somebody brings a small Wi-Fi router from home, or switches on "share my internet connection" on a laptop. Let it happen in the lab. First the good state, on the phone, which takes its settings from the air as most devices do. (After `fix`, the phone is switched off. The first line switches it on.)

```text
phone$ ip link set eth0 up; sleep 5
phone$ ip -6 route show default
default via fe80::ff:fe00:1001 dev eth0 proto ra metric 1024 expires 1798sec hoplimit 64 pref medium
phone$ curl -6 -sS -m 5 http://[2001:db8:80::80]/
<h1>Harbor</h1>
$ sudo ./netlab.sh extra box
Somebody has brought a small box from home and plugged it into a socket of the office. Its lamp
is green, and they are happy with it. What does the rest of the office say?
```

**The complaint** comes some seconds later. "The page was there a moment ago, and now it isn't":

```text
phone$ for i in 1 2 3 4; do curl -6 -s -m 3 http://[2001:db8:80::80]/ || echo "no answer"; sleep 5; done
<h1>Harbor</h1>
no answer
no answer
no answer
phone$ traceroute -6 -n -q 1 -w 1 -m 3 2001:db8:80::80
traceroute to 2001:db8:80::80 (2001:db8:80::80), 3 hops max, 80 byte packets
 1  *
 2  *
 3  *
laptop$ ping -6 -c 1 -W 1 2001:db8:80::80 | grep loss
1 packets transmitted, 1 received, 0% packet loss, time 0ms
```

Once good, and then never again. In the traceroute, not even the first line has a name: the phone doesn't reach *its own router* any more. But the laptop, on the same switch, is fine. So neither the provider nor the router is broken. What is different about the phone?

**The cause.** Ask the phone for its way out:

```text
phone$ ip -6 route show default
default via fe80::ff:fe00:1001 dev eth0 proto ra metric 1024 expires 1794sec hoplimit 64 pref medium
default via fe80::ff:fe00:1077 dev eth0 proto ra metric 1024 expires 1787sec hoplimit 64 pref high
phone$ ip -6 -br addr show eth0
eth0@if1118  UP  2001:db8:bad::ff:fe00:1040/64 2001:db8:10::ff:fe00:1040/64 fe80::ff:fe00:1040/64
```

Two routers. The first is ours. The second ends in `1077`, and it says `pref high`: "take me first". The phone does. It even has a second address, in a network that you have never given out, `2001:db8:bad::`. Behind the box there is no internet, so everything that goes there is lost. If there *were* one, nobody would notice anything, and all traffic of the office would pass through this box. That is the dangerous version of the same event, and you find it with the same commands.

And why is the laptop fine? It has fixed settings, and doesn't listen:

```text
laptop$ ip -6 route show default; sysctl net.ipv6.conf.eth0.accept_ra
default via 2001:db8:10::1 dev eth0 metric 1024 pref medium
net.ipv6.conf.eth0.accept_ra = 0
```

**Who is it?** Record what is called out in the room, without the voice of our own router. `134` is the number of the message "I am the router":

```text
phone$ tcpdump -t -e -v -n -i eth0 -c 1 "icmp6 and ip6[40] == 134 and not ether src 02:00:00:00:10:01"
02:00:00:00:10:77 > 33:33:00:00:00:01, ethertype IPv6 (0x86dd), length 118: (class 0xc0, flowlabel 0x4 …
        hop limit 64, Flags [none], pref high, router lifetime 1800s, reachable time 0ms, retrans time …
          prefix info option (3), length 32 (4): 2001:db8:bad::/64, Flags [onlink, auto], valid time 3 …
          mtu option (5), length 8 (1):  1500
          source link-address option (1), length 8 (1): 02:00:00:00:10:77
sw1$ bridge fdb show br br0 | grep 10:77
02:00:00:00:10:77 dev box master br0
```

The first address is the hardware address of the box, and the switch knows its port. (Here the port is called `box`. On your switch it is a number, and your plan says which room that is.) Now you could go there and pull the plug, and with a single box that is right. But tomorrow somebody brings the next one.

**The block.** The switch knows better than every phone where the router is: behind *one* port. So it can throw away this message from all the other ports. On bought switches, this is called **RA guard**. On our Linux switch it is one rule:

```text
sw1$ nft 'add table bridge guard; add chain bridge guard in { type filter hook prerouting priority filter; };
  add rule bridge guard in iifname != gw icmpv6 type nd-router-advert counter drop'
phone$ ip -6 route show default
default via fe80::ff:fe00:1001 dev eth0 proto ra metric 1024 expires 1798sec hoplimit 64 pref medium
default via fe80::ff:fe00:1077 dev eth0 proto ra metric 1024 expires 1797sec hoplimit 64 pref high
```

The rule works, and the phone still has two routers! This is the moment where many people think that the rule is wrong, and take it out again. But look at `expires` in the second line, 1797 seconds. The phone has written down the false router for half an hour, and nobody has told it otherwise. So either wait 30 minutes, or make the devices forget: Wi-Fi off and on again, or here:

```text
phone$ ip link set eth0 down; ip link set eth0 up; sleep 5; ip -6 route show default; ip -6 -br addr show eth0
default via fe80::ff:fe00:1001 dev eth0 proto ra metric 1024 expires 1796sec hoplimit 64 pref medium
eth0@if1118  UP  2001:db8:10::ff:fe00:1040/64 fe80::ff:fe00:1040/64
phone$ curl -6 -sS -m 5 http://[2001:db8:80::80]/
<h1>Harbor</h1>
```

One router, one address, and the page is there. **The proof** that the rule does it, and not luck, is its counter. The box still calls, and nobody hears it any more:

```text
sw1$ nft list chain bridge guard in | grep advert
                iifname != "gw" icmpv6 type nd-router-advert counter packets 2 bytes 208 drop
```

Three things to take with you:

- **IPv4 has the same story**, with a false DHCP server. The switch blocks it in the same way, and it is called [DHCP snooping](/networking/services/dhcp/). Many offices have that, and have forgotten the IPv6 one, because "we don't use IPv6". Your computers do. They listen for a router from the first second, also in a network where there is none.
- **The guard must know all ports of the real routers.** If a second router is added next year, at another port, its call is thrown away by your own rule. Write this into the plan of the switch.
- **On a server, don't listen at all.** It has a fixed address and a fixed route: `net.ipv6.conf.eth0.accept_ra = 0`, as on the laptop here.

## Build it by hand

You will build a cable, let machines make their own addresses on it, and then let two versions of the internet race. It is about 65 lines.

### Build 1: A cable and its machines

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
```

`@dataclass` writes the usual methods of `Machine` for you. `field(default_factory=list)` gives every machine a new, empty list of its own.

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

`21_000` is the time that Windows waits before it gives up on a connection. Other systems wait longer: the Linux of the lab took over two minutes in "See it for real".

### Build 5: Use it

```python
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

Put the five pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 5 inside `if __name__ == "__main__":`.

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

Try each one before you open the solutions. The results to expect are in brackets.

1. Let the clone try a random machine part when its own is refused. That is what privacy addresses do. (Both addresses of the clone are refused once, and the second try is accepted, for example `fe80::2265:91b7:d8f1:cd61`. Your random numbers will differ. The clone ends with a way out, like the phone.)
2. Add a second router that announces a different prefix. How many addresses does the phone have now, and which way out does it take? (Three addresses: one for the cable, and one in each router's network. It has two ways out, and they belong in pairs: a packet from the address in the first router's network must leave through the first router. If it leaves through the other one, that router's provider may drop it as a forgery. Many systems do not keep the pairs together, which is why a second router on a cable causes faults that are hard to find.)
3. Write NAT64 in two functions: from `192.0.2.80` to `64:ff9b::c000:250`, and back. (`192.0.2.80` becomes `64:ff9b::c000:250`, and that becomes `192.0.2.80` again. Python's `ipaddress` agrees that `64:ff9b::192.0.2.80` is the same address.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
import ipaddress
import random


def random_tail(rng: random.Random) -> str:
    return ":".join(f"{rng.getrandbits(16):x}" for _ in range(4))


def claim_some(cable: Cable, me: Machine, prefix: str,
               rng: random.Random, tries: int = 3) -> bool:
    """1. Claim prefix + my own half. If it is taken, roll the dice."""
    tail = me.tail
    for _ in range(tries):
        if claim(cable, me, f"{prefix}::{tail}"):
            return True
        tail = random_tail(rng)
    return False


def join_again(cable: Cable, me: Machine, router: dict | None,
               rng: random.Random) -> None:
    claim_some(cable, me, "fe80", rng)
    if router and claim_some(cable, me, router["prefix"], rng):
        me.gateway = router["address"]
        print(f"  {me.name}: my way out is {me.gateway}")
    cable.machines.append(me)


def join_all(cable: Cable, me: Machine, routers: list[dict]) -> dict:
    """2. One address for each router's network, and the router it needs."""
    claim(cable, me, f"fe80::{me.tail}")
    ways = {}
    for r in routers:
        address = f"{r['prefix']}::{me.tail}"
        if claim(cable, me, address):
            ways[address] = r["address"]
    cable.machines.append(me)
    return ways


def to_v6(v4: str) -> str:
    """3. An IPv4 address, hidden in the last 32 bits of 64:ff9b::/96."""
    a, b, c, d = (int(x) for x in v4.split("."))
    return f"64:ff9b::{a << 8 | b:x}:{c << 8 | d:x}"


def to_v4(v6: str) -> str:
    high, low = (int(g, 16) for g in v6.split("::")[1].split(":"))
    return f"{high >> 8}.{high & 255}.{low >> 8}.{low & 255}"


if __name__ == "__main__":
    router = {"prefix": "2001:db8:10", "address": "fe80::ff:fe00:1001"}
    print("1. a copy that may roll the dice")
    cable = Cable()
    join(cable, Machine("phone", "ff:fe00:1040"), router)
    join_again(cable, Machine("clone", "ff:fe00:1040"), router,
               random.Random(1))

    print("2. two routers on one cable")
    second = {"prefix": "2001:db8:99", "address": "fe80::ff:fe00:9901"}
    ways = join_all(Cable(), Machine("phone", "ff:fe00:1040"),
                    [router, second])
    for address, way in ways.items():
        print(f"  from {address} the way out is {way}")

    print("3. an IPv4 address inside an IPv6 address")
    hidden = to_v6("192.0.2.80")
    print(f"  192.0.2.80 becomes {hidden}, and back: {to_v4(hidden)}")
    same = ipaddress.ip_address(hidden) == ipaddress.ip_address(
        "64:ff9b::192.0.2.80")
    print("  the same as 64:ff9b::192.0.2.80:", same)
```

</details>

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

| What you see | Likely cause | How to check, and the repair |
| --- | --- | --- |
| Only fe80 addresses | No router advertisement arrives | `tcpdump -n icmp6` while you switch the card off and on. If the question goes out and no answer comes, look at the router. If the answer comes, look at the machine: `sysctl net.ipv6.conf.eth0.accept_ra` |
| An address, but no default route | The router announces the network and not itself, or its 30 minutes ran out | `ip -6 route`. Look at `router lifetime` in the advertisement |
| Every new connection takes a little too long, or some programs hang for minutes | IPv6 is broken further on | `curl -4` and `curl -6`, with [curl](/networking/tools/curl/). Then `traceroute -6`, and a ping to each address of the path |
| An unknown prefix on all machines, or two default routes, and one of them says `pref high` | Somebody else announces a router | `ip -6 route` shows its fe80 address, and `ip -6 neigh` its hardware address. Look for that card in the switch. Repair: RA guard, and then the devices must forget the false route |
| The false router is blocked, and the devices still use it | They have written it down for up to half an hour | `expires` in `ip -6 route`. Switch the card off and on, or wait |
| `dadfailed` next to an address | Somebody else has it | A copied virtual machine with the same hardware address. Give one of the two another one |
| One app fails on mobile data, and works on Wi-Fi | An IPv4 address in its code, on a network with IPv6 only and a device that does not translate it (Step 6) | Use a name |

## Check yourself

<details class="check">
<summary>An office "doesn't use IPv6". No router announces anything. Somebody plugs in a box that does. What happens to the computers?</summary>
<p>They all take an address and a default route from it, within seconds, because they have been listening the whole time. Every name that has an IPv6 address is now tried through the box first. "We don't use it" is no protection. Block the announcement at the switch for all ports, as long as you have no router for IPv6.</p>
</details>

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
<p>It talks to the router with it: the question comes from this address, and the answer goes back to it. A packet can also leave without a sender, as the very first question did (<code>::</code>), but then the answer has to go to everybody on the cable. The link-local address is the one that the phone can make without knowing anything about the network.</p>
</details>
