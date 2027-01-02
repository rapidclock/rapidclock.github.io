---
title: "ip: What This Machine Believes"
description: Your computer has a small picture of the network in its head. Learn to read that picture in ten seconds, ask the kernel what it would do with one packet, and change things without locking yourself out.
kind: tool
tool: ip
level: Beginner
time: 25 min
prereqs:
  - /networking/ip/addresses-and-subnets/
  - /networking/ip/routing/
next:
  - /networking/tools/arp/
  - /networking/tools/nmcli/
---

## What it is for

You sit down at a machine that "has no network". The cable looks fine. Somebody has already restarted it twice. What do you look at first?

Look at what the machine **believes**. Every computer keeps a small picture of the network in its kernel: which cards it has, which addresses are its own, which destinations are next door, and to whom it hands everything else. It never checks that picture against reality. It simply acts on it. If one line is wrong, packets go to the wrong place, and no error message tells you.

`ip` shows you this picture, and changes it. It sends nothing and measures nothing. That makes it the right first command: it is instant, it cannot make things worse as long as you only look, and very often it already contains the answer.

## Your first run

Three short commands show the whole picture. The first is about cards and addresses:

{% capture out %}

```text
laptop$ ip -br addr
[[lo]]               UNKNOWN        127.0.0.1/8 ::1/128
[[eth0]]@if134       [[UP]]             192.168.10.20[[/24]] 2001:db8:10::20/64 [[fe80::ff:fe00:1020/64]]
```

{% endcapture %}
{% capture notes %}

1. The machine talking to itself. Always there, never the problem. Its state says `UNKNOWN`, and that is normal.
2. The network card. On other machines it is called `enp3s0`, `wlan0` or `eno1`. The part after `@` appears only on virtual cards.
3. The card is switched on **and** there is something at the other end of the cable. `DOWN` means that one of the two is missing.
4. How big the local network is. With `/24`, every address that begins with 192.168.10 is next door. This is the number that people get wrong most often.
5. The IPv6 address that every card makes for itself. It works only on this one cable. If it is the **only** address you see, nobody has given this machine a real one.
{% endcapture %}
{% include anatomy.html out=out notes=notes %}

`-br` means *brief*. Without it you get six to eight lines for each card, and most of them you will never need.

The second command shows the routes, and the third shows the neighbours whose hardware addresses are known:

```text
laptop$ ip route
default via 192.168.10.1 dev eth0
192.168.10.0/24 dev eth0 proto kernel scope link src 192.168.10.20
```

```text
laptop$ ip neigh
192.168.10.1 dev eth0 lladdr 02:00:00:00:10:01 REACHABLE
192.168.10.30 dev eth0 lladdr 02:00:00:00:10:30 REACHABLE
```

Read them aloud, as sentences. "Everything that begins with 192.168.10 is on this cable. Everything else goes to 192.168.10.1. And 192.168.10.1 has this hardware address, and has answered recently." If a sentence sounds wrong, you have found the fault.

## What happens underneath

When a program sends something, the kernel goes through the same three tables, in this order. Follow one packet and watch when each of them is used.

{% include viz.html type="packet-walk" to="files" what="ping" title="Three tables, one packet" %}

1. Set **Tables** to **empty, first contact** and press **Send**. The laptop first asks its **routes**: is 192.168.20.5 next door? It is not, so the packet goes to the router. Only then does it ask its **neighbours** for the router's hardware address.
2. Set **Laptop sends to** to **desk, same network**. Now the answer is "next door", and the router is not involved.
3. Set **Fault** to **Laptop has the wrong prefix (/16)** and send to **files, next network** once more. The laptop now believes that `files` is next door. Which table is wrong, and which table shows the symptom?

## Level by level

### Level 1: Four questions in ten seconds

Whenever a machine has trouble, ask these four, in this order:

1. **Is the card up?** `ip -br link`. It must say `UP`. If it says `DOWN`, the words behind it tell you whose fault that is, as you see below.
2. **Do I have an address, and is it the right kind?** `ip -br addr`. An address that begins with `169.254` means that the machine asked for one by [DHCP](/networking/services/dhcp/) and got no answer.
3. **Is there a way out?** `ip route` must have a line that begins with `default`.
4. **Is that way out inside my own network?** The router's address must fit my own address and its prefix. If I am 192.168.10.20/24, a router at 192.168.1.1 cannot work.

Here is the answer to the first question on a good day, with the cable out, and with the card switched off:

```text
eth0@if3   UP     02:00:00:00:10:20 <BROADCAST,MULTICAST,UP,LOWER_UP>
eth0@if3   DOWN   02:00:00:00:10:20 <NO-CARRIER,BROADCAST,MULTICAST,UP>
eth0@if3   DOWN   02:00:00:00:10:20 <BROADCAST,MULTICAST>
```

`UP` in the brackets means "somebody has switched this card on", and `LOWER_UP` means "there is a signal on the cable". The second line has `UP` and `NO-CARRIER`: the card is on and hears nothing, so look at the cable, or at the port on the other side. (In the lab: `sw1$ ip link set laptop down`.) The third line has no `UP` at all. The cable may be perfect. Somebody has switched the card off here, and `ip link set eth0 up` switches it on. The IPv4 address is still there after that. The IPv6 address and the default routes are gone. On most real machines the network service (NetworkManager, systemd-networkd) puts them back, and in the lab you do it by hand: `ip route add default via 192.168.10.1`. The address and the default route for IPv6 come back with `sudo ./netlab.sh fix`. (Machines that take their IPv6 settings from the router get them back by themselves, with its next announcement. The laptop in the lab does not.)

The fourth question is the one that people skip. The kernel does not let you type such a route by hand:

```text
laptop$ ip route add 10.8.0.0/16 via 10.9.9.9
Error: Nexthop has invalid gateway.
```

"Invalid gateway" means: I am supposed to hand packets to 10.9.9.9, but I don't know how to reach it either. A router must be next door.

### Level 2: Ask for the decision, not for the table

A server can have thirty routes, a VPN and containers. Reading the table and working out in your head which line wins is slow, and you will make mistakes. Let the kernel do it:

```text
laptop$ ip route get 192.168.20.5
192.168.20.5 via 192.168.10.1 dev eth0 src 192.168.10.20 uid 0
    cache
```

Read it as an answer: "To reach 192.168.20.5 I hand the packet to 192.168.10.1, through eth0, and I write 192.168.10.20 as the sender." The last part matters on machines with several addresses. The reply will come to **that** address.

Compare what the same machine says after `netlab.sh break mask`:

```text
laptop$ ip route get 192.168.20.5
192.168.20.5 dev eth0 src 192.168.10.20 uid 0
    cache
```

The word `via` is gone. No `via` means: "This one is next door. I will deliver it myself." But the file server is on another network, behind the router. The laptop will call for it on its own cable, for ever, and nobody will answer. One missing word is the whole fault. This is worth remembering: **no `via`, no router.** (There is one exception. If the card is a tunnel, such as `wg0` or `tun0`, there is only one other end, and no `via` is right.)

### Level 3: Change something, and undo it

Everything that `ip` changes happens at once, and lasts until the next restart. That makes it perfect for trying things out:

```text
laptop$ ip addr add 192.168.10.21/24 dev eth0
laptop$ ip -br addr show dev eth0
eth0@if134       UP             192.168.10.20/24 192.168.10.21/24 2001:db8:10::20/64 fe80::ff:fe00:1020/64
laptop$ ip addr del 192.168.10.21/24 dev eth0
```

A card can have many addresses, and `add` never removes an old one. On a Mac it is different: `ifconfig en0 192.168.10.21` **replaces** the address, unless you write `alias` after it. More than one person has locked themselves out of a server that way.

There is a trap on Linux too. Switch the card off and on again, as people do when nothing works:

```text
laptop$ sh -c "ip link set eth0 down; ip link set eth0 up"
laptop$ ip route
192.168.10.0/24 dev eth0 proto kernel scope link src 192.168.10.20
laptop$ ip -br addr show eth0
eth0@if3         UP             192.168.10.20/24 fe80::ff:fe00:1020/64
```

(The two commands are wrapped in `sh -c "…"` so that both run on the laptop, also when you type them with `netlab.sh run laptop` in front.) Compare it with the healthy state. The default route has gone, and so have the global IPv6 address and the default route for IPv6. When a card goes down, the kernel removes all routes through it and its IPv6 addresses. When it comes up again, the kernel brings back only what it can work out by itself: the route that belongs to the IPv4 address, and the `fe80::` address. Normally a program such as NetworkManager notices and puts the rest back. On a machine where someone typed the route by hand, nobody does. So put it back:

```text
laptop$ ip route add default via 192.168.10.1
```

**Take a route away again.** `add` and `del` are twins: the same words after both.

```text
laptop$ ip route add 192.168.20.0/24 via 192.168.10.1
laptop$ ip route del 192.168.20.0/24
laptop$ ip route del 192.168.20.0/24
RTNETLINK answers: No such process
```

The last message means "there is nothing to delete". If you do not know whether a route exists, `ip route replace` is the friendliest of the three: it changes it, or makes it. (`sudo ./netlab.sh fix` brings the laptop's IPv6 back.)

<div class="callout callout-warn" markdown="1">
**Before you change anything over SSH,** ask yourself: is this the card, the address or the route through which I am connected right now? If it is, arrange a way back first: `sudo shutdown -r +2` restarts the machine in two minutes. If everything works, cancel it with `sudo shutdown -c`. If you have locked yourself out, wait.
</div>

To make a change stay, write it down where the system reads it at the start. That is what [nmcli](/networking/tools/nmcli/) and its relatives are for.

### Level 4: Count, and watch it happen

Is the card losing something? Ask for the counters:

```text
laptop$ ip -s link show dev eth0
135: eth0@if134: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP mode DEFAULT group default qlen 1000
    link/ether 02:00:00:00:10:20 brd ff:ff:ff:ff:ff:ff link-netns sw1
    RX:  bytes packets errors dropped  missed   mcast
          2782      27      0       0       0       0
    TX:  bytes packets errors dropped carrier collsns
           706       7      0       0       0       0
```

`RX` is what came in, `TX` what went out. `errors` means damaged frames: a cable, a plug or a [card](/networking/tools/ethtool/). `dropped` means that this machine threw something away, because it had no room or no use for it. The numbers have been growing since the machine was started, so a large one says nothing. Look twice, a minute apart. **Only a number that grows is a problem.**

When something changes the settings behind your back, `ip monitor` catches it. Leave it running in one window:

```text
laptop$ ip monitor
3: eth0    inet 192.168.10.21/24 scope global secondary eth0
       valid_lft forever preferred_lft forever
local 192.168.10.21 dev eth0 table local proto kernel scope host src 192.168.10.20
Deleted 3: eth0    inet 192.168.10.21/24 scope global secondary eth0
       valid_lft forever preferred_lft forever
Deleted local 192.168.10.21 dev eth0 table local proto kernel scope host src 192.168.10.20
10.7.0.0/16 via 192.168.10.30 dev eth0
Deleted 10.7.0.0/16 via 192.168.10.30 dev eth0
```

These are four commands, typed in a second window: `ip addr add 192.168.10.21/24 dev eth0`, the same with `del`, then `ip route add 10.7.0.0/16 via 192.168.10.30`, and this with `del` again. Two changes and their undoing. The lines with `table local` are the kernel's own notes. It keeps a second table with every address that is *this machine*, and writes a line there for each new address.

A VPN that adds a route, a DHCP client that takes an address away: here you see it in the second in which it happens.

### Level 5: The same on a Mac

macOS has no `ip`. It has the old commands that `ip` has replaced on Linux, and they are well looked after there.

| You want | Linux | macOS |
| --- | --- | --- |
| Cards and addresses | `ip -br addr` | `ifconfig` |
| Routes | `ip route` | `netstat -rn -f inet` |
| The decision for one packet | `ip route get 192.0.2.80` | `route -n get 192.0.2.80` |
| Neighbours | `ip neigh` | `arp -an`, and `ndp -an` for IPv6 |

[The page about netstat](/networking/tools/netstat/) shows how to read its table of routes and its counters.

Two things look strange at first. The mask is in hexadecimal: `0xffffff00` is `/24`, because `ff` is 255. And in the output of `netstat -rn`, networks are shortened: `192.168.10` means 192.168.10.0/24.

You will also meet these commands on Linux, in old instructions. Often they are not even installed any more. They cannot show everything that a modern kernel can do, so on Linux use `ip`.

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| `state DOWN`, `NO-CARRIER` | Nothing at the other end of the cable | Cable, plug, switch port. [ethtool](/networking/tools/ethtool/) |
| `state DOWN` without `NO-CARRIER` | Somebody has switched the card off | `ip link set eth0 up` |
| Only an `fe80::` address, or none | Nobody has given this machine an address | Is there a DHCP server? Is the machine in the right [VLAN](/networking/link/vlans-and-bonding/)? |
| An address that begins with `169.254` | It asked by DHCP and nobody answered. It made one up | The same |
| No line that begins with `default` | Only the local network can be reached | Add the route, or ask who should have done it |
| `route get` without `via` for something far away | The machine believes that it is next door. (Behind a tunnel such as `dev wg0` it is right) | Look at the prefix: `/16` instead of `/24`? |
| `RTNETLINK answers: Network is unreachable` | No route fits | The same as a missing default route |
| `Nexthop has invalid gateway` | The router that you typed is not on any of your networks | Compare its address with your own |
| `Operation not permitted` | Changing needs root | `sudo` |
| `File exists`, or `Address already assigned` | That route or address is there already | `replace` instead of `add` |

## What people get wrong

- **"The address is right, so the settings are right."** The part after the slash is just as important. With a wrong prefix, most things work, and a few destinations are unreachable. That is worse than when nothing works, because nobody looks for it here.
- **"`UP` means that the network works."** It means that there is electricity on the cable. The other end can be a switch that leads nowhere.
- **"Restart the network, that can't hurt."** It throws away the state that would have told you the cause. Look first. Save the output of the three commands. Then restart.
- **"I have set the address with `ip`, so it is done."** Until the next restart. Then the old setting comes back, usually months later and in the middle of the night.

## Practise

Build [the lab](/networking/foundations/the-lab/). Run `sudo ./netlab.sh break`, and look only at the output of these three commands on `laptop`. Most of the 19 faults do not show there, because they are on another machine or in a service. Five do: `gateway`, `mask`, and, in the third table, `stale-arp`. Two more show in the third table as soon as you have used the network: `resolver` (the address of the name server is `FAILED`) and `duplicate-ip` (the desk suddenly has another hardware address). To find out quickly that the fault is *not* on this machine is worth just as much. Try these on purpose:

<details class="check">
<summary>Run <code>netlab.sh break gateway</code>. Which line is wrong, and how could you have known without knowing the right address?</summary>
<p><code>ip route</code> says <code>default via 192.168.10.254</code>. That could be a perfectly good router. The proof comes from the third table: after a ping, <code>ip neigh</code> says <code>192.168.10.254 FAILED</code> (or <code>INCOMPLETE</code>, as long as the laptop is still calling). The laptop has called for its router, and nobody has answered.</p>
<p><strong>Repair and proof:</strong> <code>ip route replace default via 192.168.10.1</code>, then <code>netlab.sh check</code>. In real life, ask first where the wrong number came from: typed by hand, or handed out by a DHCP server? If it was the second, all your neighbours will have it tomorrow.</p>
</details>

<details class="check">
<summary>Run <code>netlab.sh break mask</code>. Compare <code>ip route get</code> for <code>192.168.10.30</code>, <code>192.168.20.5</code> and <code>192.0.2.80</code>. Which ones will work?</summary>
<p>The first has no <code>via</code>, and that is right: the desk really is next door. The second has no <code>via</code> either, and that is wrong. The third goes through the router, as it should. So the desk and the web site work, and only the file server is unreachable.</p>
<p><strong>Repair and proof:</strong> <code>ip address add 192.168.10.20/24 dev eth0</code>, then <code>ip address del 192.168.10.20/16 dev eth0</code>. Now <code>ip route get 192.168.20.5</code> shows a <code>via</code>, and <code>netlab.sh check</code> passes.</p>
</details>

<details class="check">
<summary>The phone has no network. <code>ip -br addr</code> on <code>phone</code> shows <code>DOWN</code>. You switch the card on with <code>ip link set eth0 up</code>. What else is missing?</summary>
<p>An IPv4 address and the IPv4 default route. Switching the card on brings the <code>fe80::</code> address and, some seconds later, an IPv6 address and an IPv6 default route, because the router announces its network. For IPv4 nobody does that. It has to come from a DHCP client, for example <code>dhclient eth0</code> in the lab (other systems use <code>dhcpcd eth0</code>), or from your own hands.</p>
</details>

## Check yourself

<details class="check">
<summary>A machine is 10.1.2.3/16. Its router is 10.1.0.1. It cannot reach 10.1.200.7, which is in another building. What do you suspect?</summary>
<p>The /16 says that everything in 10.1.x.x is next door, so the machine never sends this packet to the router. If the other building is a network of its own, the prefix is too short. It should probably be /24, and then the router needs an address in 10.1.2.x too.</p>
</details>

<details class="check">
<summary>A server has two cards, and answers arrive with the wrong sender address. Which command shows which address it will use?</summary>
<p><code>ip route get</code> followed by the destination. The address after <code>src</code> is the one that it writes into the packet.</p>
</details>

<details class="check">
<summary>You add a route, everything works, and on Monday it is gone. Why?</summary>
<p>The machine was restarted, or its network service was, and <code>ip</code> changes only the memory of the running kernel. Write the route down with <code>nmcli</code>, in the netplan file, or with <code>networksetup</code> on a Mac.</p>
</details>
