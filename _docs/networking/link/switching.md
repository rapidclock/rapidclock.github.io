---
title: "Switches"
description: How a box with no configuration learns where everybody is, why it sometimes shouts, and how one wrong cable can stop a whole building. Build a switch, loop it, and fix it with a spanning tree.
level: Beginner
time: 40 min
prereqs:
  - /networking/link/ethernet/
next:
  - /networking/link/vlans-and-bonding/
  - /networking/link/arp/
papers:
  - perlman-1985
---

## The problem

Ethernet began as one long cable that ran through the whole building, with every computer tapped into it. Everyone heard everything, and two that spoke at the same time garbled each other. It worked for thirty machines and fell apart at three hundred.

You want each frame to reach the machine it is for, and to leave everyone else in peace. That needs a box in the middle which knows who is on which cable. But who tells it? Nobody wants to type in the address of each laptop, and change the list whenever someone moves desks. **Can a box find out by itself, without asking anybody, where every device is?**

It can, and the trick is one sentence long.

## Building the idea

### Step 1: The box that knows nothing

Start with the simplest box that works: whatever comes in on one port goes out on all the others. That is a **hub**. Every frame reaches its receiver, because it reaches everybody. It is wasteful, but it never goes wrong. Keep it in mind as the fallback.

### Step 2: Learn from the sender

Every frame carries the address of its sender. So when a frame from A comes in on port 1, the box has just learned something for free: **A is reached through port 1.** It writes that into a table.

The next time a frame *for* A arrives, it looks in the table, and sends it out on port 1 only. That is a **switch**. The table is called the MAC address table or forwarding table.

Note what it learns from: the source address, never the destination. A machine that never sends anything is never learned.

### Step 3: If in doubt, shout

And if the destination is not in the table? Then the switch does what the hub did. It sends the frame out on every port except the one it came in on. This is **flooding**.

Flooding is not an error. The frame arrives, the right machine answers, and the answer teaches the switch where that machine is. From then on it is quiet. So a switch works perfectly from the first second, with an empty table, and gets better.

Broadcast frames, to `ff:ff:ff:ff:ff:ff`, are always flooded. They are meant for everybody.

### Step 4: Forget

People move. If A unplugs and plugs in on port 7, the old entry is wrong. Two things repair it. A's first frame on port 7 overwrites the entry. And entries that nobody has confirmed for a while, by default 300 seconds, are deleted.

That is the whole switch: **learn the source, forward to the known port, flood the unknown, forget the old.** No configuration, no addresses of its own, and it does not change a single byte of the frame.

### Step 5: Two cables are worse than one

You join two switches with a cable. Then someone worries that the cable might break and adds a second one. Or somebody finds a loose end under a desk and helpfully plugs it into the wall.

Follow one broadcast. Switch 1 floods it, so it goes to switch 2 on both cables. Switch 2 gets two copies. It floods the first to all other ports, which includes the second cable, back to switch 1. It floods the second back over the first cable. Switch 1 now has two copies and floods both.

It never ends. An IP packet has a TTL that runs out. **An Ethernet frame has nothing of the sort.** In the program below, one broadcast on two cables is still going round after 1,000 forwardings, and D has heard it 167 times. With three cables, the number of copies doubles each time round.

This is a **broadcast storm**. In a fraction of a second every cable is full. All lights blink in unison, nothing responds, and restarting things does not help. It is one of the few faults that can take down a whole building at once, and its cause is usually one cable.

### Step 6: A tree has no loops

You do want the second cable, for the day on which the first one breaks. You just must not use both at the same time.

So the switches talk to each other and agree on a shape without loops, which is a tree. This is the **Spanning Tree Protocol**, STP:

1. They choose one switch as the **root**. The lowest priority number wins, and if all are equal, the lowest MAC address. (A switch that takes part has one of its own for this.)
2. Every other switch finds its shortest way to the root, and keeps that port open.
3. Any port that would close a loop is **blocked**. It still listens, but it carries no traffic.

When a cable breaks, the switches notice within seconds, and a blocked port is opened. The original protocol took 30 to 50 seconds. The current one, **RSTP**, usually needs less than one.

Two practical points. If nobody sets a priority, the root is the switch with the lowest MAC address, which is often the oldest one in a cupboard, and much of the traffic between the other switches then flows through it. Set the priority on purpose. And ports for desks should have a guard switched on that shuts the port if another switch speaks there. It is usually called **BPDU guard**, after the messages that switches exchange, and it catches the helpful person with the loose cable.

## What people get wrong

- **"A switch asks devices for their addresses."** It never asks. It only listens.
- **"A switch has to be configured to work."** The simplest ones have no settings at all.
- **"With a switch, nobody else can see my traffic."** Mostly true, and not a security feature. Flooded frames go to everybody, and an attacker can fill the table with made-up addresses so that everything is flooded.
- **"A blocked port is broken."** It is a spare wheel.
- **"A switch is a small router."** A switch moves frames within one network and does not look at IP addresses. A box that is sold as a "layer 3 switch" is a switch and a router in one housing.

## Try it yourself

{% include viz.html type="switch-learn" title="A switch at work" %}

1. Press **Send a frame**, from A to D. The switch knows nobody, so everyone gets it.
2. Now set From to D and To to A, and send the answer. This time only A gets it. Why does the switch know where A is?
3. Send from A to D again. Quiet.
4. Press **Wait five minutes** and send again. It floods, once.
5. Set **Network** to two switches with three cables, and To to **everyone**. Send, and watch the number of copies.
6. Choose the version **with spanning tree** and send the same frame.

## See it for real

In the practice network, `sw1` is a Linux bridge, which is a real switch in software. Let the laptop talk to its two neighbours (`ping -c 1 192.168.10.30` and `ping -c 1 192.168.10.1`), and then ask the switch for its table. The line holds a `|`, so type it in a shell on the machine: `sudo ./netlab.sh shell sw1`.

```text
sw1$ bridge fdb show br br0 | grep -v permanent
02:00:00:00:10:20 dev laptop master br0
02:00:00:00:10:30 dev desk master br0
02:00:00:00:10:01 dev gw master br0
```

Three machines, three ports. The ports are named after the machines behind them, so you can read it at a glance. The phone is switched off and is not there. On a large hardware switch you would see the same three columns: address, port, network.

This table also finds a device in a building. Ask the first switch behind which port its address lives. If this port has many addresses, there is no desk behind it, but another switch. Go there and ask again. The device is at the port with a single address. (The address itself comes from [`ip neigh`](/networking/link/arp/) on the router.)

Now a loop. The office has none, so the lab builds a small network beside it: two switches, `swa` and `swb`, with two cables between them and STP turned on. `pca` hangs on one switch and `pcb` on the other.

```text
$ sudo ./netlab.sh extra loop
Two switches, swa and swb, with two cables between them (link1, link2).
pca (10.77.0.1) hangs on swa, pcb (10.77.0.2) on swb. Try: run swa bridge link
```

Wait five seconds, and ask each switch what its ports are doing:

```text
swa$ bridge link
115: link1@if114: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 master br0 state forwarding priority 32 cost 2
117: link2@if116: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 master br0 state blocking priority 32 cost 2
118: pca@if119: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 master br0 state forwarding priority 32 cost 2
```

```text
swb$ bridge link
114: link1@if115: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 master br0 state forwarding priority 32 cost 2
116: link2@if117: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 master br0 state forwarding priority 32 cost 2
120: pcb@if121: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 master br0 state forwarding priority 32 cost 2
```

`swb` won the election and is the root, so all its ports are `forwarding`. `swa` keeps `link1` and has put `link2` in the state `blocking`. One end is enough to break the loop.

A port does not go from `blocking` to `forwarding` at once. It first listens for other switches and then learns addresses, and a real switch with classic STP spends 15 seconds on each, so a new cable carries nothing for half a minute. The lab's two switches are set to 2 seconds each, so that you do not have to wait. Pull the cable of `pcb` and put it back, and ask once a second:

```text
swb$ ip link set pcb down; ip link set pcb up; for i in 1 2 3 4 5 6; do bridge link show dev pcb | grep -o 'state [a-z]*'; sleep 1; done
state listening
state listening
state learning
state learning
state forwarding
state forwarding
```

Now you know what it looks like when somebody says "every morning my computer has no network for half a minute". The port of a desk doesn't have to wait, because there is no switch behind it. On such a port you switch the waiting off. The setting is called *edge port* or `portfast`, and it belongs together with *BPDU guard*, which shuts the port at once if somebody plugs a switch into it after all.

### A stranger at the socket: switch the guard on

Somebody has found an old switch in the cellar and takes it to their desk, because there are not enough sockets. Nobody has cleaned it, and it still has the settings from its last job. One of them says: "I am the root." Without a guard, your whole building would believe it.

Switch the guard on, on the port that leads to `pca`. Then let `pca` play the old switch. A Linux computer can do that: it gets a bridge of its own, with a priority that wins every election, and its network card becomes a port of it.

```text
swa$ bridge link set dev pca guard on
pca$ ip link add br0 type bridge stp_state 1 priority 4096
pca$ ip link set eth0 master br0; ip link set br0 up
swa$ bridge link show dev pca | grep -o 'state [a-z]*'
state disabled
swa$ dmesg | grep br0 | tail -n 2
[  216.109801] br0: BPDU received on blocked port 3(pca)
[  216.110030] br0: port 3(pca) entered disabled state
```

The first call of the stranger was enough, and the port is off. The rest of the building has noticed nothing. Only this one desk calls you: "My network is dead."

**Find it:** the state is `disabled`, although the cable is in, and the log says why. (On Cisco the state is called `err-disabled`.) **Repair it:** first the cause, then the port. The port stays off even when the stranger has gone, because somebody should look at it. **Prove it:**

```text
pca$ ip link del br0
swa$ bridge link show dev pca | grep -o 'state [a-z]*'
state disabled
swa$ ip link set pca down; ip link set pca up; sleep 6; bridge link show dev pca | grep -o 'state [a-z]*'
state forwarding
pca$ ping -c 1 -W 1 10.77.0.2 | grep loss
1 packets transmitted, 1 received, 0% packet loss, time 0ms
```

If you only switch the port on again and leave the stranger there, it goes off again after a second or two. On a Cisco switch, the two settings of a desk port are `spanning-tree portfast` and `spanning-tree bpduguard enable`, and `shutdown` followed by `no shutdown` brings the port back. Never set them on a port that leads to one of your own switches. (A Linux bridge has only the guard. It has no setting that skips the waiting, so the lab makes you wait. `bridge -d link show dev pca` tells you whether the guard is on.)

### When the notebook is full

A switch writes down who is behind which port. This notebook has a size. In a small office switch it is about 8,000 lines, in a large one some hundred thousand. What happens when it is full?

Then the next address can't be written down. And you know what a switch does with a frame for somebody who isn't in its notebook: it sends it to **everybody**. That is not a fault. It is the rule from Step 3. But suddenly everybody hears what is meant for one, and everybody's cable carries everything. An attacker can fill the notebook on purpose, with frames from invented senders. A broken network card can do the same by accident.

A Linux switch has room for very many lines, so you won't fill it. But you can see the effect with one address. Let `sw1` forget where `desk` is, and tell it not to learn it again. Then let `desk` ping the router (`ping 192.168.10.1`). And this is what the **laptop** hears, although none of it is meant for the laptop:

```text
sw1$ bridge link set dev desk learning off; bridge fdb del 02:00:00:00:10:30 dev desk master
laptop$ timeout 5 tcpdump -n -i eth0 icmp and host 192.168.10.30 2> /dev/null | head -n 2
13:25:43.600108 IP 192.168.10.1 > 192.168.10.30: ICMP echo reply, id 18888, seq 3, length 64
13:25:44.102864 IP 192.168.10.1 > 192.168.10.30: ICMP echo reply, id 18888, seq 4, length 64
```

The answers for `desk`, word for word. A full notebook means this, for every new address. (`sudo ./netlab.sh run sw1 bridge link set dev desk learning on` ends it.)

**How do you notice it?** Count the addresses behind each port. On a normal day:

```text
sw1$ bridge fdb show br br0 | grep -v permanent | awk '{ print $3 }' | sort | uniq -c
      1 desk
      1 gw
      1 laptop
```

And here on a bad one. Nobody attacks anything here, but in the switch it looks the same:

```text
$ sudo ./netlab.sh extra manyhosts
Under the desk, somebody is trying out 40 virtual machines on their computer. Each of them has a
hardware address of its own, and all of them speak through one socket of sw1.
sw1$ bridge fdb show br br0 | grep -v permanent | awk '{ print $3 }' | sort | uniq -c
     40 desk
      1 gw
      1 laptop
sw1$ bridge fdb show br br0 | grep "dev desk" | grep -v permanent | head -n 4
b2:17:99:82:2d:6c dev desk master br0
be:54:55:a8:2b:7b dev desk master br0
3e:83:5e:71:1e:31 dev desk master br0
8a:a3:a8:bf:80:ac dev desk master br0
```

One socket, 40 machines. Before you shout, think of the three innocent reasons: **another switch** is behind this port, an **access point** with 40 telephones, or a computer with **virtual machines**. All three should be in your plan. If the plan says that this port belongs to a single desk, go there and look.

**How do you block it?** With a number for each port: "at most three addresses here". Three, because a desk often has a telephone and a computer on one cable. On bought switches this is called **port security**: `switchport port-security maximum 3` on Cisco, and usually you say as well what should happen if there are more (throw away the surplus, or shut the port). On a Linux switch, nftables does it. Save this as `port-limit.nft`:

```text
table bridge ports {
  set known {
    typeof iifname . ether saddr
    flags dynamic, timeout
    timeout 5m
    size 2
  }
  chain in {
    type filter hook prerouting priority filter;
    iifname != "desk" accept
    ether saddr 02:00:00:00:10:30 accept comment "the computer that belongs here"
    update @known { iifname . ether saddr } accept
    counter drop
  }
}
```

The computer that belongs to this desk always gets through. Beside it, the set has room for two more. As long as there is room, a new address is written into it and may pass. When it is full, `update` fails, the line doesn't count, and the next one throws the frame away. Whoever is already in the set gets its five minutes anew with each frame, and after five minutes of silence the place is free again. Load it, clear the old notebook, wait a few seconds, and look again. The 40 go on sending all the time:

```text
sw1$ nft -f port-limit.nft; ip link set br0 type bridge fdb_flush
desk$ ping -c 1 -W 1 192.168.10.1 | grep ttl
64 bytes from 192.168.10.1: icmp_seq=1 ttl=64 time=3.86 ms
sw1$ nft list chain bridge ports in | grep drop; bridge fdb show br br0 | grep -v permanent | grep -c "dev desk"
                counter packets 114 bytes 5244 drop
3
sw1$ nft list set bridge ports known | grep expires
                elements = { "desk" . d6:cc:76:06:21:61 timeout 5m expires 4m58s366ms,
                             "desk" . 36:6f:cd:d6:e3:65 timeout 5m expires 4m58s366ms }
sw1$ nft list set bridge ports known | grep expires
                elements = { "desk" . d6:cc:76:06:21:61 timeout 5m expires 4m58s652ms,
                             "desk" . 36:6f:cd:d6:e3:65 timeout 5m expires 4m58s652ms }
```

Three addresses behind this port and not 40. The rest is thrown away and counted, and the desk still works. Both halves are proven. (And the last two outputs show the five minutes: they have begun again in between.)

**The fault that this causes:** in a year somebody puts a new telephone, a dock and a small printer on this socket, and the fourth device is dead. The cable is good, the light is on, and nothing gets through. So write the limit beside the port in your plan, and look at the counter when a *new* device at an old socket stays silent.

### An address that jumps

An address lives behind one port. If it suddenly appears behind another one, that is always worth a look. First a good day, and then what the lab has prepared. (Before that, `sudo ./netlab.sh fix`, so that the port limit of the last section is gone.)

```text
gw$ ping -c 20 -i 0.3 -W 1 192.168.10.20 | grep loss
20 packets transmitted, 20 received, 0% packet loss, time 5737ms
$ sudo ./netlab.sh extra sameaddress
The computer desk was set up from a copy of the laptop. The copy holds everything, the hardware
address too. Both of them are switched on now, and both of them talk.
gw$ ping -c 20 -i 0.3 -W 1 192.168.10.20 | grep loss
20 packets transmitted, 1 received, 95% packet loss, time 5778ms
```

From 20 answers to almost none. The laptop is on, its cable is good, its address is right. `bridge monitor fdb` prints every change of the notebook at the moment it happens, and here is the reason:

```text
sw1$ timeout 9 bridge monitor fdb
02:00:00:00:10:20 dev laptop master br0
02:00:00:00:10:20 dev desk master br0
02:00:00:00:10:20 dev laptop master br0
02:00:00:00:10:20 dev desk master br0
```

One address, two ports, back and forth. The switch believes whoever spoke last. Each time the laptop says something, it wins its address back for a moment, so on the laptop itself the network seems slow and moody, and not dead. In the log of a bought switch this is called `MAC address flapping between port 3 and port 7`. What can it be?

| The address jumps | What it is |
| --- | --- |
| Once, and then stays | A laptop was carried to another room. Or two routers have [changed places](/networking/design/topologies/) |
| Many addresses, very fast, between two ports | A loop. See ["Cause a storm, and stop it"](#cause-a-storm-and-stop-it) |
| One address, back and forth, again and again | Follow both cables. **Do they end in one box, or in two?** One box: a machine that uses two cables as one ([bonding](/networking/link/vlans-and-bonding/)), and nobody has told the switch. Two boxes: two machines with the same address. It is a copied computer, as here, or somebody who pretends to be somebody else. How *often* it jumps tells you nothing, only how much both of them talk |

The repair is at the *wrong* port: go there, and look whose machine it is. But which of the two is the wrong one? The address can't tell you, because both have the same. Ask who was there first:

- Where was this address last week? Your plan, the log of the switch, or a saved copy of the table knows it.
- What else does each of them say about itself? A copied computer often still has its old name, and the DHCP server writes the name down.
- If nothing helps, go to both desks. `ip link` (or the settings of the card) shows the address on each machine itself.

Whether it was a copy by accident or somebody who wants to be mistaken for the other: that you learn from a person and not from the switch. A copied computer has an owner who says "oh, yes, I set it up on Monday". If nobody knows the machine, write down the times and both ports first, and then go on as in [Somebody is in the network](/networking/diagnosis/somebody-is-in-the-network/).

**The block**, for the few machines that never move, such as the router and the servers: tell the switch where they live.

```text
sw1$ bridge fdb replace 02:00:00:00:10:20 dev laptop master static sticky
gw$ ping -c 20 -i 0.3 -W 1 192.168.10.20 | grep loss
20 packets transmitted, 20 received, 0% packet loss, time 5744ms
```

The word `sticky` matters. I first tried it with `static` alone, and only 1 of 20 answers arrived: on a Linux switch, `static` means "never forget this line", and a stranger with the same address may still move it. `sticky` means "and never move it". On a bought switch, look for *sticky MAC* or *static MAC address*, and then test it, as here.

The frames of the false one still come in, only the answers no longer go to it. A second line stops them at its own port, and counts them:

```text
sw1$ nft 'add table bridge ports; add chain bridge ports in { type filter hook prerouting priority filter; };
  add rule bridge ports in iifname != laptop ether saddr 02:00:00:00:10:20 counter drop'
gw$ ping -c 20 -i 0.3 -W 1 192.168.10.20 | grep loss
20 packets transmitted, 20 received, 0% packet loss, time 5729ms
sw1$ nft list chain bridge ports in | grep drop
                iifname != "laptop" ether saddr 02:00:00:00:10:20 counter packets 17 bytes 1428 drop
```

This is a wall against one trick, and not a proof of who somebody is. An address can be copied by anybody in ten seconds. If you want to know *who* is at the socket, you need [a login for each port](/networking/services/who-may-plug-in/).

`sudo ./netlab.sh fix` puts everything back, the address of `desk` too.

### Who is the root, and who should be?

All three ports of `swb` were in the state `forwarding`, and that was a hint. This is how you ask:

```text
swa$ ip -d link show br0 | grep -o 'root_port [0-9]*\|priority [0-9]*'
priority 32768
root_port 1
swb$ ip -d link show br0 | grep -o 'root_port [0-9]*\|priority [0-9]*'
priority 32768
root_port 0
```

`root_port` is the port that leads to the root. A switch that says 0 has none, because it *is* the root. And why `swb`? Both have the same priority, 32768, and then the smaller hardware address wins:

```text
swa$ cat /sys/class/net/br0/bridge/root_id /sys/class/net/br0/bridge/bridge_id
8000.020000000b00
8000.02000000aa00
```

The first line is the root, the second is `swa` itself. (8000 is 32768, written in base 16.) If nobody sets a priority, chance decides, and quite often it chooses the *oldest* switch in the building, because small addresses were given out first. Then much of the traffic between the other switches goes through the box in the broom cupboard.

So decide yourself. The smaller number wins, and it goes in steps of 4096:

```text
swa$ ip link set br0 type bridge priority 4096
swa$ ip -d link show br0 | grep -o 'root_port [0-9]*'
root_port 0
swa$ bridge link
25: link1@if24: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 master br0 state forwarding priority 32 cost 2
27: link2@if26: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 master br0 state forwarding priority 32 cost 2
28: pca@if29: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 master br0 state forwarding priority 32 cost 2
swb$ bridge link
24: link1@if25: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 master br0 state forwarding priority 32 cost 2
26: link2@if27: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 master br0 state blocking priority 32 cost 2
30: pcb@if31: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 master br0 state forwarding priority 32 cost 2
```

`swa` is the root now, and the blocked port has moved to the other end of the cable. (It takes a few seconds, and in between you see `listening` and `learning` again.) Before you do this in a real building, choose a quiet hour: when the root changes, the network stands still for a moment. Put it back with `priority 32768` before you go on. That takes longer, about 20 seconds: `swb` has written down that there is a better root, and it believes this note until it has heard nothing of that root for 20 seconds.

On a switch that you have bought, the words are different, and the questions are the same. On Cisco and many others: `show spanning-tree` says "This bridge is the root", `spanning-tree vlan 1 priority 4096` sets it, and `show mac address-table` is the table of addresses. What you type on a Linux bridge is gone after a restart. On a bought switch it is gone too, until you save it (`copy running-config startup-config`).

### Cause a storm, and stop it

Here a storm can do no harm, so make one. Three things are needed. Turn the tree off on both switches. That alone changes nothing, because Linux leaves a blocked port as it is until the port comes up again. So pull the blocked cable out and put it back in:

```text
swa$ ip link set br0 type bridge stp_state 0
swb$ ip link set br0 type bridge stp_state 0
swa$ ip link set link2 down
swa$ ip link set link2 up
```

Both cables forward now. Nothing has happened yet, because nobody has sent a broadcast. Send one:

```text
pca$ arping -c 1 -I eth0 10.77.0.2
ARPING 10.77.0.2 from 10.77.0.1 eth0
Sent 1 probes (1 broadcast(s))
Received 0 response(s)
```

No answer comes. Look at the counters of one of the cables, twice, five seconds apart. These are the last four lines of each answer:

```text
swa$ ip -s link show link1
    RX:  bytes packets errors dropped  missed   mcast
       1945348   29983      0       0       0       0
    TX:  bytes packets errors dropped carrier collsns
       1829020   30512      0       0       0       0
swa$ ip -s link show link1
    RX:  bytes packets errors dropped  missed   mcast
       5348410  101230      0       0       0       0
    TX:  bytes packets errors dropped carrier collsns
       5206426  106947      0       0       0       0
```

Seventy thousand frames in five seconds, and nobody is sending anything. `pcb` hears the same question again and again. In one second, `tcpdump` saw 1,654 frames on its card. Half of them are the question, and the other half are the answers that `pcb` sends to each one. These are the first two:

```text
pcb$ tcpdump -n -e -i eth0 arp
04:53:28.579430 02:00:00:00:77:01 > ff:ff:ff:ff:ff:ff, ethertype ARP (0x0806), length 42: Request who-has 10.77.0.2 (ff:ff:ff:ff:ff:ff) tell 10.77.0.1, length 28
04:53:28.581295 02:00:00:00:77:02 > 02:00:00:00:77:01, ethertype ARP (0x0806), length 42: Reply 10.77.0.2 is-at 02:00:00:00:77:02, length 28
```

And the two machines can no longer talk to each other, although every cable is fine:

```text
pca$ ping -c 3 -W 1 10.77.0.2
PING 10.77.0.2 (10.77.0.2) 56(84) bytes of data.

--- 10.77.0.2 ping statistics ---
3 packets transmitted, 0 received, 100% packet loss, time 2073ms
```

Why not? Ask `swb` once a second where `pca` lives:

```text
swb$ for i in 1 2 3 4 5 6; do bridge fdb show br br0 | grep 77:01; sleep 1; done
02:00:00:00:77:01 dev link2 master br0
02:00:00:00:77:01 dev link2 master br0
02:00:00:00:77:01 dev link1 master br0
02:00:00:00:77:01 dev link2 master br0
02:00:00:00:77:01 dev link2 master br0
02:00:00:00:77:01 dev link1 master br0
```

The circling frames keep telling the switch that `pca` is behind a different port, so the answers are sent the wrong way. The log of a bought switch calls this **MAC flapping**, and it names the two ports. That is the first line to look for in a storm. In the lab each cable takes a millisecond, which holds the storm at some ten thousand frames a second. Real switches forward millions a second, and that is why a real storm takes a building down.

Now the repair. Turn the tree back on, and five seconds later one port is blocked again, the counters stand still, and the ping works:

```text
swa$ ip link set br0 type bridge stp_state 1
swb$ ip link set br0 type bridge stp_state 1
swa$ bridge link
115: link1@if114: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 master br0 state forwarding priority 32 cost 2
117: link2@if116: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 master br0 state blocking priority 32 cost 2
118: pca@if119: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 master br0 state forwarding priority 32 cost 2
```

In a real building you often cannot reach the switches at all during a storm. Then the repair is done by hand: pull cables between switches, one at a time, until the lights stop blinking in step. The last cable you pulled closed the loop.

## Build it by hand

You will write a switch, connect several into a network, loop them, and then calculate a spanning tree. It is about 100 lines, and the switch itself is ten.

### Build 1: What a switch remembers

```python
from collections import deque

EVERYONE = "ff:ff"


class Switch:
    def __init__(self, name: str, priority: int = 32768, lifetime: int = 300) -> None:
        self.name, self.priority, self.lifetime = name, priority, lifetime
        self.ports: dict[str, tuple[str, str]] = {}            # my port -> (device, its port)
        self.table: dict[str, tuple[str, int]] = {}            # address -> (port, when learned)
        self.blocked: set[str] = set()
```

### Build 2: What a switch does

```python
    def receive(self, port: str, src: str, dst: str, now: int) -> list[str]:
        """Learn where src is. Return the ports that the frame leaves on."""
        if port in self.blocked:
            return []
        self.table[src] = (port, now)
        known = self.table.get(dst)
        if known and now - known[1] < self.lifetime:
            return [known[0]] if known[0] != port else []
        return [p for p in self.ports if p != port and p not in self.blocked]
```

This is a method of `Switch`. It is indented because it goes on where the class in Build 1 stopped. Read it slowly, because this is the whole of Steps 2 to 4. The first line learns. The middle forwards. The last one floods. `return []` when the receiver is on the port that the frame came from: both are behind the same cable and have already heard it.

### Build 3: Cables and hosts

```python
class Network:
    def __init__(self) -> None:
        self.switches: dict[str, Switch] = {}
        self.hosts: dict[str, tuple[str, str]] = {}            # host -> (switch, port)

    def cable(self, a: str, port_a: str, b: str, port_b: str) -> None:
        self.switches[a].ports[port_a] = (b, port_b)
        if b in self.switches:
            self.switches[b].ports[port_b] = (a, port_a)
        else:
            self.hosts[b] = (a, port_a)
```

### Build 4: Follow a frame

```python
    def send(self, src: str, dst: str, now: int = 0, limit: int = 1000) -> tuple[list[str], int]:
        """Send one frame. Return who received it, and how many times it was sent on."""
        heard, handled = [], 0
        waiting = deque([self.hosts[src]])
        while waiting and handled < limit:
            name, port = waiting.popleft()
            for out in self.switches[name].receive(port, src, dst, now):
                handled += 1
                device, far = self.switches[name].ports[out]
                if device in self.switches:
                    waiting.append((device, far))
                else:
                    heard.append(device)
        return heard, handled
```

`send` is a method of `Network`, so it is indented like `cable` above it. `limit` is there because we know what is coming. A real network has no such line.

### Build 5: A spanning tree

```python
def spanning_tree(net: Network) -> str:
    """Pick a root, keep each switch's best way to it, block the rest."""
    for s in net.switches.values():
        s.blocked.clear()                  # forget the tree from last time
    rank = {s.name: (s.priority, s.name) for s in net.switches.values()}
    distance, uplink = {}, {}
    for root in sorted(rank, key=rank.get):
        if root in distance:
            continue                       # only a part that is cut off needs a root of its own
        distance[root], waiting = 0, [root]
        while waiting:
            name = min(waiting, key=lambda n: (distance[n], rank[n]))      # the best offer first
            waiting.remove(name)
            for port, (device, far) in sorted(net.switches[name].ports.items()):
                if device in net.switches and device not in distance:
                    distance[device] = distance[name] + 1
                    uplink[device] = far
                    waiting.append(device)
    for s in net.switches.values():
        for port, (device, far) in s.ports.items():
            spare = device in net.switches and uplink.get(s.name) != port and uplink.get(device) != far
            if spare and (distance[s.name], rank[s.name], port) > (distance[device], rank[device], far):
                s.blocked.add(port)            # one end is enough to break the loop
    return min(rank, key=rank.get)
```

The first two lines forget the old tree, so that the function can be called again when a cable has gone. If the network has fallen into two parts, each part gets a root of its own, as with real switches. Real switches have no one who sees the whole network, as this function does. Each tells its neighbours "I know a root, and it is this far away", and believes the best offer it hears. The result is the same.

### Build 6: Try it on an office

```python
def office(cables: int) -> Network:
    net = Network()
    for name in ("s1", "s2"):
        net.switches[name] = Switch(name)
    for host, switch in (("A", "s1"), ("B", "s1"), ("C", "s2"), ("D", "s2")):
        net.cable(switch, f"to-{host}", host, "eth0")
    for i in range(cables):
        net.cable("s1", f"link{i}", "s2", f"link{i}")
    return net


net = office(cables=1)
print("A to D, first time: ", net.send("A", "D"))
print("D to A, the answer: ", net.send("D", "A"))
print("A to D, second time:", net.send("A", "D"))
print("A to D, after 301 s:", net.send("A", "D", now=301))
print("s1 has learned", {a: p for a, (p, _) in net.switches["s1"].table.items()})

for cables in (1, 2, 3):
    heard, handled = office(cables).send("A", EVERYONE)
    print(f"{cables} cable(s): a broadcast was sent on {handled} times, and D heard it {heard.count('D')} times")

net = office(cables=3)
root = spanning_tree(net)
print(f"spanning tree: root {root}, blocked", {s.name: sorted(s.blocked) for s in net.switches.values()})
print("3 cables, tree on: ", net.send("A", EVERYONE))
```

Put the six pieces into one file in this order, and it runs. The complete program below is the same, with the lines after `office` inside `if __name__ == "__main__":`.

### Check it

```text
A to D, first time:  (['B', 'C', 'D'], 4)
D to A, the answer:  (['A'], 2)
A to D, second time: (['D'], 2)
A to D, after 301 s: (['B', 'C', 'D'], 4)
s1 has learned {'A': 'to-A', 'D': 'link0'}
1 cable(s): a broadcast was sent on 4 times, and D heard it 1 times
2 cable(s): a broadcast was sent on 1002 times, and D heard it 167 times
3 cable(s): a broadcast was sent on 1000 times, and D heard it 123 times
spanning tree: root s1, blocked {'s1': [], 's2': ['link1', 'link2']}
3 cables, tree on:  (['B', 'C', 'D'], 6)
```

- The first frame reaches B and C as well. The answer goes to A only, and the second frame to D only. After 301 seconds it is flooded again.
- One extra cable turns 4 forwardings into 1,000, and only because the program stops there.
- With the tree, 6 instead of 4: two copies are sent into blocked ports and ignored. Everyone hears the broadcast exactly once.
- **Break it on purpose:** make `receive` learn from `dst` instead of `src`. Now the very first frame to D is lost. The switch has just noted that D is behind A's port, so it concludes that there is nothing to do.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Build the tree in the office with three cables. Then remove `link0` at both ends, and send from A to D. Call `spanning_tree` again, and send once more. (With the old tree, `s2` still blocks `link1` and `link2`, and the frame reaches only B. With the new tree, `s2` blocks only `link2`, and D is reached. A network must work the tree out again whenever a cable goes.)
2. Give `s2` the priority 4096. Which ports are blocked now? (The root is now `s2`, and `s1` blocks `link1` and `link2`. The lowest number wins, which is how an administrator chooses the root.)
3. In the lab's loop network, let a ping run from `pca` to `pcb`, twice a second: `ping -c 24 -i 0.5 -W 1 10.77.0.2`. While it runs, pull out the cable in use: `sudo ./netlab.sh run swa ip link set link1 down`. How many pings are lost before `link2` has taken over? (Eight of 24, four seconds: two for listening and two for learning. `bridge link` then shows `link1` as `disabled` and `link2` as `forwarding`. With the 15 seconds of a real switch it would be 60 pings. Put the cable back with `ip link set link1 up`.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
def unplug(net: Network, name: str) -> None:
    """1. Take a cable between s1 and s2 away, at both ends."""
    for switch in net.switches.values():
        switch.ports.pop(name, None)
        switch.table = {a: v for a, v in switch.table.items() if v[0] != name}


def blocked(net: Network) -> dict[str, list[str]]:
    return {s.name: sorted(s.blocked) for s in net.switches.values()}


if __name__ == "__main__":
    net = office(cables=3)
    spanning_tree(net)
    unplug(net, "link0")
    print("1. link0 is gone, old tree:  ", blocked(net), net.send("A", "D"))
    spanning_tree(net)
    print("   tree worked out again:    ", blocked(net), net.send("A", "D"))

    net = office(cables=3)
    net.switches["s2"].priority = 4096
    print("2. root", spanning_tree(net), "blocked", blocked(net))
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
switch, when a frame arrives on a port:
  if the port is blocked: ignore the frame
  table[frame.source] = this port, now
  if table knows frame.destination, and the entry is fresh:
    send it out on that port (unless it is this one)
  else:
    send it out on every other open port
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque

EVERYONE = "ff:ff"


class Switch:
    def __init__(self, name: str, priority: int = 32768, lifetime: int = 300) -> None:
        self.name, self.priority, self.lifetime = name, priority, lifetime
        self.ports: dict[str, tuple[str, str]] = {}            # my port -> (device, its port)
        self.table: dict[str, tuple[str, int]] = {}            # address -> (port, when learned)
        self.blocked: set[str] = set()

    def receive(self, port: str, src: str, dst: str, now: int) -> list[str]:
        """Learn where src is. Return the ports that the frame leaves on."""
        if port in self.blocked:
            return []
        self.table[src] = (port, now)
        known = self.table.get(dst)
        if known and now - known[1] < self.lifetime:
            return [known[0]] if known[0] != port else []
        return [p for p in self.ports if p != port and p not in self.blocked]


class Network:
    def __init__(self) -> None:
        self.switches: dict[str, Switch] = {}
        self.hosts: dict[str, tuple[str, str]] = {}            # host -> (switch, port)

    def cable(self, a: str, port_a: str, b: str, port_b: str) -> None:
        self.switches[a].ports[port_a] = (b, port_b)
        if b in self.switches:
            self.switches[b].ports[port_b] = (a, port_a)
        else:
            self.hosts[b] = (a, port_a)

    def send(self, src: str, dst: str, now: int = 0, limit: int = 1000) -> tuple[list[str], int]:
        """Send one frame. Return who received it, and how many times it was sent on."""
        heard, handled = [], 0
        waiting = deque([self.hosts[src]])
        while waiting and handled < limit:
            name, port = waiting.popleft()
            for out in self.switches[name].receive(port, src, dst, now):
                handled += 1
                device, far = self.switches[name].ports[out]
                if device in self.switches:
                    waiting.append((device, far))
                else:
                    heard.append(device)
        return heard, handled


def spanning_tree(net: Network) -> str:
    """Pick a root, keep each switch's best way to it, block the rest."""
    for s in net.switches.values():
        s.blocked.clear()                  # forget the tree from last time
    rank = {s.name: (s.priority, s.name) for s in net.switches.values()}
    distance, uplink = {}, {}
    for root in sorted(rank, key=rank.get):
        if root in distance:
            continue                       # only a part that is cut off needs a root of its own
        distance[root], waiting = 0, [root]
        while waiting:
            name = min(waiting, key=lambda n: (distance[n], rank[n]))      # the best offer first
            waiting.remove(name)
            for port, (device, far) in sorted(net.switches[name].ports.items()):
                if device in net.switches and device not in distance:
                    distance[device] = distance[name] + 1
                    uplink[device] = far
                    waiting.append(device)
    for s in net.switches.values():
        for port, (device, far) in s.ports.items():
            spare = device in net.switches and uplink.get(s.name) != port and uplink.get(device) != far
            if spare and (distance[s.name], rank[s.name], port) > (distance[device], rank[device], far):
                s.blocked.add(port)            # one end is enough to break the loop
    return min(rank, key=rank.get)


def office(cables: int) -> Network:
    net = Network()
    for name in ("s1", "s2"):
        net.switches[name] = Switch(name)
    for host, switch in (("A", "s1"), ("B", "s1"), ("C", "s2"), ("D", "s2")):
        net.cable(switch, f"to-{host}", host, "eth0")
    for i in range(cables):
        net.cable("s1", f"link{i}", "s2", f"link{i}")
    return net


if __name__ == "__main__":
    net = office(cables=1)
    print("A to D, first time: ", net.send("A", "D"))
    print("D to A, the answer: ", net.send("D", "A"))
    print("A to D, second time:", net.send("A", "D"))
    print("A to D, after 301 s:", net.send("A", "D", now=301))
    print("s1 has learned", {a: p for a, (p, _) in net.switches["s1"].table.items()})

    for cables in (1, 2, 3):
        heard, handled = office(cables).send("A", EVERYONE)
        print(f"{cables} cable(s): a broadcast was sent on {handled} times, and D heard it {heard.count('D')} times")

    net = office(cables=3)
    root = spanning_tree(net)
    print(f"spanning tree: root {root}, blocked", {s.name: sorted(s.blocked) for s in net.switches.values()})
    print("3 cables, tree on: ", net.send("A", EVERYONE))
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check |
| --- | --- | --- |
| The whole network stops at once, all lights blink together | A loop | Unplug the cables between switches one by one. Look for a port that changed today |
| A machine is unreachable for some minutes after being moved, then fine | An old entry in a table | `bridge fdb show`, or make the machine send something |
| No network for half a minute after a cable is plugged in | STP makes a new port wait 30 seconds | `bridge link` shows the port as `listening` or `learning`. Repair: mark ports for desks as edge ports (portfast) |
| An address jumps between two ports in the log ("MAC flapping") | A loop, the same address twice, or one machine with two cables | `bridge fdb show`, several times: does the port change? Then find out what is behind both ports |
| Traffic takes a strange detour through an old switch | It was elected root | `ip -d link show br0`: whose `root_port` is 0? Repair: a smaller priority for the switch in the middle |
| Everybody's cable is busy with the traffic of others, and nobody has a loop | The table is full, and the switch sends everything everywhere | Count the addresses for each port. More than two or three behind a desk: a limit for this port |
| A new device at an old socket is silent, the others work | The socket has a limit on addresses, and it is reached | The counter of the limit, or `show port-security interface`. Raise it, and write it into the plan |
| One machine can be reached only now and then, from everywhere | Its address appears at two ports | `bridge monitor fdb` or "MAC flapping" in the log. Find out which of the two ports is the wrong one, and go there |

## The paper behind this

{% include paper.html id="perlman-1985" %}

## Check yourself

<details class="check">
<summary>The switch's list shows 23 hardware addresses behind port 14. What do you do first: shut the port, or ask?</summary>
<p>Ask your plan. Behind port 14 there may be another switch, an access point, or a computer with virtual machines, and then 23 is normal. If the plan says "one desk", go there and look. A limit for the port comes after that, with a number that fits what you found. Shutting the port of the meeting room's access point during a meeting is the worst of the three.</p>
</details>

<details class="check">
<summary>A security camera only receives commands and never sends anything. What does the switch do with frames for it?</summary>
<p>It never learns where the camera is, so it floods every frame to all ports. In practice, a camera answers something sooner or later (ARP, TCP acknowledgements), and then it is learned. A device that is really silent is flooded for ever.</p>
</details>

<details class="check">
<summary>Why does a loop of routers do less damage than a loop of switches?</summary>
<p>Routers lower the TTL of each packet, so it dies after 64 or 128 hops, and after 255 at the latest. And routers do not copy packets. Frames have no TTL, and switches multiply every broadcast.</p>
</details>

<details class="check">
<summary>Two switches are joined by two 10 Gbit/s cables, with spanning tree on. How much traffic can pass between them, and how would you get more?</summary>
<p>10 Gbit/s. One of the cables is blocked. To use both, you have to make them look like a single cable to both switches. That is called bonding or link aggregation, and it is on the next page.</p>
</details>

<details class="check">
<summary>A frame arrives for an address that the table lists on the same port it came in on. Why does the switch drop it?</summary>
<p>Sender and receiver are on the same side, perhaps behind another small switch, and that switch has already delivered it. Sending it back out would only produce a second copy.</p>
</details>
