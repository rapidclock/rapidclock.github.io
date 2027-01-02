---
title: "arp: Who Is Really Next Door?"
description: The list of hardware addresses that your machine has learned is a list of who really answered. Learn to read it, to ask the question yourself, and to catch two machines that share one address.
kind: tool
tool: arp
level: Beginner
time: 20 min
prereqs:
  - /networking/link/arp/
next:
  - /networking/tools/ethtool/
  - /networking/tools/tcpdump/
---

## What it is for

A printer does not answer. Ping says nothing. Is it switched off? Is it on another network? Does it just ignore pings? Has it got another address since Friday?

One table on your own machine answers most of this, and you do not have to ask the printer's permission. Before two machines on one network can exchange anything, one of them must ask "who has this address?", and the other one must answer with its hardware address. That is [ARP](/networking/link/arp/). A firewall can hide from ping. **Nothing that wants to talk to its neighbours can hide from ARP.**

So the table of learned addresses is a list of witnesses. An entry with a hardware address says: this machine was alive, on this cable, a moment ago. An entry without one says: I called, and nobody answered.

This page is about three small tools. `arp` shows the table and exists on every system. (On a new Linux it is not installed any more: `sudo apt install net-tools`.) `ip neigh` is its modern form on Linux. `arping` asks the question by itself.

## Your first run

First ping a machine that exists and one that does not. Then look at the table:

{% capture out %}

```text
laptop$ arp -n
Address                  HWtype  HWaddress           Flags Mask            Iface
[[192.168.10.30]]            ether   [[02:00:00:00:10:30]]   [[C]]                     eth0
192.168.10.77                    [[(incomplete)]]                              [[eth0]]
```

{% endcapture %}
{% capture notes %}

1. The neighbour's IP address. Only machines on your own network ever appear here. You will never see a web server on the internet, only your router.
2. Its hardware address, exactly as it answered. The first half usually says who made the card.
3. The entry is complete. An `M` here means that somebody entered it by hand, and it will never be corrected by itself.
4. The laptop has asked, and nobody has answered. **This is proof**, and much stronger than a missing ping reply.
5. On which card. On a machine with two cards, look here first: it may be asking on the wrong side.
{% endcapture %}
{% include anatomy.html out=out notes=notes %}

`-n` means: no names. Without it, `arp` looks up a name for each address. If DNS is broken, and it often is when you are looking at this table, the command hangs for a long time.

On Linux, prefer the newer form. It also covers IPv6, and it tells you how sure the kernel is:

```text
laptop$ ip neigh
192.168.10.30 dev eth0 lladdr 02:00:00:00:10:30 REACHABLE
192.168.10.77 dev eth0 INCOMPLETE
fe80::ff:fe00:1001 dev eth0 lladdr 02:00:00:00:10:01 router STALE
```

## What happens underneath

Every entry begins with a shout and an answer. Watch both of them, and see which machines hear what.

{% include viz.html type="packet-walk" to="desk" what="ping" title="The question before the first packet" %}

1. Set **Tables** to **empty, first contact** and press **Send**. The question goes to `ff:ff:ff:ff:ff:ff`, which means everybody. The switch copies it to every port. Only the desk answers, and only to the laptop.
2. Set **Tables** to **already filled** and send again. There is no question this time. The answer is in the table.
3. Set **Fault** to **Laptop has a stale ARP entry**, and **Laptop sends to** to **web, far away**. The table has an entry, so the laptop does not ask. It writes the wrong address on every frame, with full confidence.

The third case shows the weak point. The kernel trusts what the table says. So when the table is wrong, everything looks right, except that nothing arrives.

## Level by level

### Level 1: Read the state

An entry is not simply there or not there. It gets older, and `ip neigh` tells you how old it is:

| State | In words |
| --- | --- |
| `REACHABLE` | It has answered within the last half minute or so |
| `STALE` | It was right once. I will use it, and check it when I do |
| `DELAY`, `PROBE` | I am just checking it |
| `INCOMPLETE` | I am asking right now, and have no answer yet |
| `FAILED` | I have asked three times. Nobody there |
| `PERMANENT` | Somebody typed this in. I don't check it, ever |

`STALE` looks like a fault and is not one. It is the normal state of an entry that has not been used for a minute. The two to look out for are `FAILED` and `PERMANENT`.

On a Mac, `arp -an` shows no states: an entry is either complete or `(incomplete)`. `ndp -an`, for IPv6, has a column `St` with the state as one letter.

### Level 2: Ask by yourself

The table contains only machines to which you have sent something. If you want to know about another one, don't wait. Ask:

```text
laptop$ arping -c 2 -I eth0 192.168.10.1
ARPING 192.168.10.1 from 192.168.10.20 eth0
Unicast reply from 192.168.10.1 [02:00:00:00:10:01]  7.061ms
Unicast reply from 192.168.10.1 [02:00:00:00:10:01]  1.289ms
Sent 2 probes (1 broadcast(s))
Received 2 response(s)
```

This is like ping, one layer further down. No IP packet is sent, so no firewall for IP can stop it, and no wrong route can lead it astray. A machine that is silent on ping but answers here is alive and does not want to talk to you. A machine that is silent here is not on this cable. (In a guest Wi-Fi, this rule fails. There the access point often [keeps the guests apart](/networking/link/wifi/), and then every neighbour is silent.)

```text
laptop$ arping -c 2 -w 2 -I eth0 192.168.10.99
ARPING 192.168.10.99 from 192.168.10.20 eth0
Sent 2 probes (2 broadcast(s))
Received 0 response(s)
```

The rule that follows is short, and it will save you hours: **for a neighbour, use `arping` when `ping` is silent.** There are only two things that it cannot do. It cannot cross a router. And it says nothing about IPv6, which finds its neighbours in [another way](/networking/ip/ipv6-in-practice/).

On a Mac, `arping` is not included. `brew install arping` brings another program with the same name, and its options are a little different. Without it, a ping followed by `arp -n 192.168.10.99` gives you the same answer.

### Level 3: Two machines, one address

This is the fault for which `arp` was made. A colleague's laptop was given a fixed address "that was free". It belongs to the desk computer. Now the desk works for a while, then it does not, then it does.

Run `netlab.sh break duplicate-ip` and ask who has the address:

```text
laptop$ arping -c 3 -I eth0 192.168.10.30
ARPING 192.168.10.30 from 192.168.10.20 eth0
Unicast reply from 192.168.10.30 [02:00:00:00:10:40]  5.732ms
Unicast reply from 192.168.10.30 [02:00:00:00:10:30]  8.125ms
Unicast reply from 192.168.10.30 [02:00:00:00:10:30]  1.550ms
Unicast reply from 192.168.10.30 [02:00:00:00:10:30]  1.634ms
Sent 3 probes (1 broadcast(s))
Received 4 response(s)
```

Look at the hardware addresses in the square brackets. **One question, two different answers.** That is the proof. (There is one exception: a single Linux machine with two cards in the same network answers with both of them. So look first whether both addresses belong to one machine.) From now on it depends on chance who gets your packets. On Linux, the answer that comes *first* is taken, and one that follows right behind it is ignored. Other systems take the last. Either way it is a race, and it is run again every few minutes, whenever the entry is renewed.

There is a special form that asks "is this address in use?" without disturbing anyone. Use it **before** you give an address to a machine:

```text
laptop$ arping -D -c 2 -I eth0 192.168.10.30
ARPING 192.168.10.30 from 0.0.0.0 eth0
Unicast reply from 192.168.10.30 [02:00:00:00:10:30]  1.426ms
Sent 1 probes (1 broadcast(s))
Received 1 response(s)
laptop$ echo $?
1
```

It says that somebody is there, so choose another one. The exit code (`echo $?`) is 1 in this case, so a script can use it as well.

Then you want to find the second machine. The hardware address leads you to it. On your switch, look up on which port this address was learned, and follow the cable. On a Linux switch, that is `bridge fdb show`, as on [the page about switches](/networking/link/switching/). The real desk ends in :30, so you are looking for :40. **Repair it, and prove it:**

```text
sw1$ bridge fdb show br br0 | grep 10:40
02:00:00:00:10:40 dev phone master br0
phone$ ip address del 192.168.10.30/24 dev eth0
laptop$ arping -c 1 -I eth0 192.168.10.30
ARPING 192.168.10.30 from 192.168.10.20 eth0
Unicast reply from 192.168.10.30 [02:00:00:00:10:30]  11.996ms
Sent 1 probes (1 broadcast(s))
Received 1 response(s)
```

One question, one answer.

### Level 4: Clean up

Sometimes you know that the table is out of date. You have just replaced the router, and the new one has the same IP address and other hardware. Your machine keeps sending to a card that lies in a cupboard. Most new routers announce themselves for this reason, and after a minute the entry would be checked anyway. If you do not want to wait:

<div class="code-tabs os-tabs">
<div class="tab-panel" data-lang="linux" markdown="1">

```text
laptop$ sudo ip neigh flush dev eth0
laptop$ sudo ip neigh del 192.168.10.1 dev eth0
```

The first forgets everything on this card, the second only one entry. Entries marked `PERMANENT` survive the first command.

</div>
<div class="tab-panel" data-lang="macos" markdown="1">

```text
sudo arp -a -d
sudo arp -d 192.168.10.1
```

The first forgets everything, the second only one entry.

</div>
</div>

This is harmless. The next packet simply asks again. If a fault disappears after it, don't stop there. Ask who gave the wrong answer. It may be [an attack](/networking/design/attacks-and-defences/), and more often it is a duplicate address.

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| A hardware address, `REACHABLE` | The neighbour is alive and the cable is fine | Look higher up: IP, firewall, the service |
| `STALE` | Normal. Not used for a while | Nothing |
| `(incomplete)`, `INCOMPLETE`, `FAILED` | Nobody answers to this address on this cable | Is it on? Is the address right? Is it in the same VLAN? |
| The **router** is `FAILED` | You cannot get out at all | Check the address of the default route first: a typing mistake looks exactly like this |
| `PERMANENT`, or `M` | Entered by hand | Compare it with what `arping` says. If they differ, delete it |
| An entry for a machine that is **far away** | Your machine thinks that it is next door | The prefix is wrong. See [ip](/networking/tools/ip/) |
| Two different answers from `arping` | Two machines with one address | Find the second one through the switch |
| Many IP addresses with **one** hardware address | A router that answers for others (proxy ARP), a machine with many addresses, or somebody who is listening in | Is it your router's address? Then find out why |

## What people get wrong

- **"It is not in the table, so it is not there."** The table contains only machines with which you have talked lately. Ping or `arping` it, then look.
- **"The web server's hardware address is…"** You never learn it. For everything beyond your router, frames carry the router's address. If you need to identify a remote machine, look at its IP address or its certificate.
- **"A MAC address identifies a machine for certain."** It can be changed with one command, and phones use a different one in each Wi-Fi network, on purpose.
- **"Clearing the ARP cache repairs networks."** It removes a symptom. If the wrong answer comes from a second machine, it will be back in a minute.

## Practise

<details class="check">
<summary>In <a href="/networking/foundations/the-lab/">the lab</a>, run <code>netlab.sh break stale-arp</code>. The laptop reaches the desk but nothing else. Find the fault with <code>ip neigh</code> and <code>arping</code> only.</summary>
<p><code>ip neigh</code> says that 192.168.10.1 has the address ending in <code>10:99</code>, and it is <code>PERMANENT</code>. <code>arping -I eth0 192.168.10.1</code> gets its answer from the address ending in <code>10:01</code>. The table contradicts the witness, and the witness is right. Delete the entry with <code>ip neigh del 192.168.10.1 dev eth0</code>, and the next packet will learn the right one.</p>
</details>

<details class="check">
<summary>Ping an address in your own network that is not in use, and look at the table straight away and again after ten seconds. What changes?</summary>
<p>First the entry is <code>INCOMPLETE</code>: the kernel is still asking, once a second. After three attempts it is <code>FAILED</code>. It stays like that until somebody asks for this address again. (Linux only tidies up when there are 128 entries or more.)</p>
</details>

<details class="check">
<summary>At home, look at your own table: <code>ip neigh</code> or <code>arp -an</code>. How many machines have you talked to? Then ping some more and look again.</summary>
<p>Most people see one or two entries: the router, and perhaps a printer. That is all a laptop needs for a whole day on the internet. Everything else goes through the router's address.</p>
</details>

## Check yourself

<details class="check">
<summary>A server ignores pings. From a machine on the same network, how do you find out whether it is running, without knowing any of its open ports?</summary>
<p>With <code>arping</code>, or by pinging it in vain and looking at the table afterwards. If there is a hardware address, its network software has answered, and so it is running.</p>
</details>

<details class="check">
<summary>From another network, your table never contains an entry for that server. Why not?</summary>
<p>ARP questions are sent to everybody on one cable, and routers do not pass them on. You only need the hardware address of the next machine on the way, and that is your router.</p>
</details>

<details class="check">
<summary>A machine works badly after it was given a new address: about half of all connections hang. Nothing is wrong with its own settings. What do you check, and with which command?</summary>
<p>Whether another machine has the same address: <code>arping -D -c 3 -I eth0 ADDRESS</code> from the machine itself, or <code>arping</code> from a third one. Two different hardware addresses in the answers prove it.</p>
</details>
