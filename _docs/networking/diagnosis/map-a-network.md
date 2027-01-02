---
title: "Map a network you have never seen"
kind: playbook
description: Two ways to understand an unknown network quickly. Read somebody's drawing with six questions, or make your own with nine commands and a pencil.
level: Intermediate
time: 50 min
prereqs:
  - /networking/diagnosis/the-method/
  - /networking/design/topologies/
  - /networking/tools/traceroute/
  - /networking/tools/nmap/
next:
  - /networking/diagnosis/error-messages/
  - /networking/diagnosis/cannot-connect/
---

## The situation

First day at a new customer. Something does not work, everybody looks at you, and you do not know the network. Is there a drawing? "Somewhere, yes. But it is from before the move."

You can't find a fault on a path that you don't know. So before you repair anything, you need a map. It does not have to be complete. It has to be good enough to put your finger on it and say: "The packet goes along here."

## The way through

There are two ways to such a map: read one, or make one. Usually you do both, because the drawing says how it **should** be, and the commands say how it **is**.

{% include viz.html type="net-scene" group="map" title="Reading a map, and making one" %}

1. Play **One laptop, nine commands**. Before each step, think: which command would I run now?
2. Choose **A drawing, read in two minutes**. At each question, stop and look for the answer yourself.
3. At question 5, take away **router 1** in your head instead of core 1. Who notices? (Nobody is cut off: everybody still gets out over core 2 and router 2. Only what is open at this moment breaks, because it goes out with another address now.)

### Way one: read a drawing

The mistake is to start at the top left and look at every box. After three minutes you have seen everything and understood nothing. Ask these six questions instead, always in this order.

1. **Where is the edge?** Find the internet and what touches it.
2. **Where are the borders between networks?** Look for prefixes such as `10.1.0.0/24`. A box that touches two of them is a router, even if it says "switch" or "firewall" on it. (A computer with two cards is the exception. It passes nothing on unless [somebody has switched that on](/networking/ip/routing/). But whoever gets into it has both networks in front of them.)
3. **How does one packet travel inside?** From a computer to the file server, with your finger.
4. **How does one travel to the outside?** What do both ways have in common?
5. **What if this is gone?** Do this with every box that is there only once. You know this from [shapes of networks](/networking/design/topologies/).
6. **What is not in the drawing?** Its date. Which VLANs run over which cable. Which ports a firewall lets through. Where the addresses come from.

And if there are numbers in the drawing, check them. More about that below.

After that you can say one sentence about the network, and this is the test: "Two floors and a server room, two cores route between them, two lines out, and floor 2 hangs on a single cable." If you can say it, you have understood it.

### Way two: make one

You have a laptop and a socket in the wall. Paper on the table, write everything down at once. Each command gives you one or two boxes.

| | You want to know | Command on Linux | On a Mac |
| --- | --- | --- | --- |
| 1 | Who am I, and how big is my network? | `ip -br addr` | `ifconfig` |
| 2 | Where is the exit? | `ip route` | `netstat -rn -f inet` |
| 3 | Who answers names? | `resolvectl status` or `/etc/resolv.conf` | `scutil --dns` |
| 4 | Who else is on my cable? | `nmap -sn 192.168.10.0/24` | the same |
| 5 | What lies behind the exit? | `traceroute -n 192.0.2.80` | the same |
| 6 | Where are the internal servers? | `traceroute` to each that you are told about | the same |
| 7 | What are they called, and whose are they? | `dig +short -x ADDRESS`, `whois` | the same |
| 8 | What do they do? | `nmap -F ADDRESS` | the same |
| 9 | Which switch, which socket? | `lldpcli show neighbors` | `tcpdump`, see [All Commands](/networking/tools/reference/) |

(In the lab, three of these do not work. For number 3, look into `/etc/resolv.conf`. `whois` in number 7 needs the real internet. For number 9, you may ask the switch itself: `sudo ./netlab.sh run sw1 bridge fdb show br br0 | grep -v permanent` lists which hardware address is behind which socket. The lines with `permanent` are the switch's own.)

Here are the two that bring the most, in the lab. The first one finds the neighbours:

```text
laptop$ nmap -sn 192.168.10.0/24
Nmap scan report for gw.harbor.internal (192.168.10.1)
Host is up (0.0081s latency).
MAC Address: 02:00:00:00:10:01 (Unknown)
Nmap scan report for 192.168.10.30
Host is up (0.0010s latency).
MAC Address: 02:00:00:00:10:30 (Unknown)
Nmap scan report for 192.168.10.20
Host is up.
Nmap done: 256 IP addresses (3 hosts up) scanned in 4.04 seconds
```

And the second finds everything behind the router:

```text
laptop$ traceroute -q 1 192.0.2.80
traceroute to 192.0.2.80 (192.0.2.80), 30 hops max, 60 byte packets
 1  gw.harbor.internal (192.168.10.1)  20.696 ms
 2  203.0.113.1 (203.0.113.1)  9.672 ms
 3  198.51.100.2 (198.51.100.2)  26.194 ms
 4  web.harbor.example (192.0.2.80)  26.500 ms
```

How to read such a list as a map:

- **From private to public**: between line 1 and line 2, the address leaves 192.168. There ends your own network, and there is [NAT](/networking/ip/nat/). Everything after that belongs to somebody else. (Some providers give their own routers private addresses too. Then the public ones begin a line or two later.)
- **The time jumps**: 9 ms, 26 ms. The two have a long cable between them. A large jump of 80 ms or more, which is there at every hour and stays to the last line, is usually an ocean. If it comes and goes, it is the queue in front of a full line.
- **Names give away more than they should.** `fra-core2-ae1` is a core router in Frankfurt, on a bundle of cables.
- **Each line shows only the near side** of a router. Its other addresses you find by coming from another direction.

#### Which addresses belong to the same box?

That last point is the difficult one. A router has an address on each of its legs, and traceroute shows only one of them. If you draw a box for every address, your map gets twice as many routers as there are. So ask from the other end as well. From there, you can't call the laptop, because its address is private. Call the address that the other end *sees* when the laptop calls, here 203.0.113.2. (`web$ tcpdump -n -i eth0 port 80` shows it while the laptop loads a page. In real life, `curl -4 https://ifconfig.me` tells you your own.)

```text
laptop$ traceroute -n -q 1 192.0.2.80
 1  192.168.10.1  2.926 ms
 2  203.0.113.1  16.812 ms
 3  198.51.100.2  54.910 ms
 4  192.0.2.80  55.158 ms
web$ traceroute -n -q 1 203.0.113.2
 1  192.0.2.1  0.998 ms
 2  198.51.100.1  18.826 ms
 3  203.0.113.2  23.266 ms
```

There are seven addresses, and only three routers. One rule puts them together:

> The last line before a machine, and the first line *from* this machine, are the same router.

Before `web` stands 198.51.100.2, and `web` itself begins with 192.0.2.1. So these two are one box. It stands in the network of `web`, for it must have a leg there. Then work inwards. 198.51.100.1 and 198.51.100.2 are the two ends of one cable, for they are in the same small network. So 198.51.100.1 is the next box. From the laptop's side, the box in front of 198.51.100.2 was 203.0.113.1, so this is the same one. What remains is our own router, with 192.168.10.1 and 203.0.113.2:

```text
laptop --- .10.1 [gw] 203.0.113.2 --- 203.0.113.1 [isp1] 198.51.100.1
                                                               |
            web --- 192.0.2.1 [isp2] 198.51.100.2 -------------+
```

If the way there and the way back are not the same, do not trust the rule. A network can have two routers, and the packets come in through one and go out through the other. Write a question mark until somebody has run `ip -br addr` on the box. There is also a test from outside. Suppose that 10.9.0.2 stands in the second line from here, and 10.9.0.5 comes from the other end. Are they one box? Call the doubtful address itself, `traceroute -n 10.9.0.5`. If it ends in line 3, it is another box, one further away. If it ends in line 2, it can be the same box as 10.9.0.2, or a second one that is just as far from you.

### Ask the machines themselves

As soon as you are allowed to log in to a router or a switch, it goes much faster. Three commands on the router replace half an hour of scanning:

```text
gw$ ip -br addr
eth0@if8         UP             192.168.10.1/24 2001:db8:10::1/64 fe80::ff:fe00:1001/64
eth1@if12        UP             192.168.20.1/24 2001:db8:20::1/64 fe80::ff:fe00:2001/64
eth2@if14        UP             203.0.113.2/29 2001:db8:ff::2/64 fe80::ff:fe00:7102/64
```

```text
gw$ ip route
default via 203.0.113.1 dev eth2
192.168.10.0/24 dev eth0 proto kernel scope link src 192.168.10.1
192.168.20.0/24 dev eth1 proto kernel scope link src 192.168.20.1
203.0.113.0/29 dev eth2 proto kernel scope link src 203.0.113.2
```

```text
gw$ ip neigh
192.168.10.20 dev eth0 lladdr 02:00:00:00:10:20 STALE
203.0.113.1 dev eth2 lladdr 02:00:00:00:71:01 REACHABLE
192.168.20.5 dev eth1 lladdr 02:00:00:00:20:05 REACHABLE
```

The first shows how many legs it has. The second shows which networks it knows and where the rest goes. The third shows who really lives there, with hardware addresses. **The router knows the map.** Switches know the rest: `show mac address-table` says which hardware address is behind which socket, and LLDP says which switch is behind which. Every maker has other words for it, and all have the same two tables.

### Draw it so that it helps

Two drawings are better than one, because they answer different questions:

- **The cables** (layer 2): which socket goes to which. You need it when something is unplugged or when you hear "loop".
- **The networks** (layer 3): only routers and prefixes, no switches. You need it for all questions of the kind "why can A not reach B?"

Write on each line what is really there: the interface name on both sides, the prefix, the VLAN number, the speed. Mark everything you have only been **told** in another colour. And put the date on it.

### Check the numbers of a plan

A plan can be wrong before anybody has plugged in a cable, and you can see that at your desk. Write down the first and the last address of **every** block, one below the other, the far sites too. Then ask three questions. Do two blocks overlap? Does every router live in its own block? Does everybody have a line that leads to everybody else?

This is the plan of a school: office 10.20.0.0/22, phones 10.20.3.0/24, computer labs 10.20.8.0/23 with the router 10.20.10.1, servers 10.20.24.0/24, and a branch in the next town with 10.20.16.0/20. It looks tidy. Can you find the three mistakes before the program does?

```python
# plan.py: compares every block with every other, and every router with its own block
from ipaddress import ip_address, ip_network

plan = {"office": ("10.20.0.0/22", "10.20.0.1"), "phones": ("10.20.3.0/24", "10.20.3.1"),
        "labs": ("10.20.8.0/23", "10.20.10.1"), "servers": ("10.20.24.0/24", "10.20.24.1"),
        "branch": ("10.20.16.0/20", "10.20.16.1")}

blocks = {name: ip_network(block) for name, (block, _) in plan.items()}
for name, (_, router) in plan.items():
    block = blocks[name]
    print(f"{name:8} {block[0]!s:11} to {block[-1]}")
    if ip_address(router) not in block:
        print(f"         its router {router} is not in there")
    for other in blocks:
        if other != name and block.subnet_of(blocks[other]):
            print(f"         lies inside the block of {other}")
```

```text
office   10.20.0.0   to 10.20.3.255
phones   10.20.3.0   to 10.20.3.255
         lies inside the block of office
labs     10.20.8.0   to 10.20.9.255
         its router 10.20.10.1 is not in there
servers  10.20.24.0  to 10.20.24.255
         lies inside the block of branch
branch   10.20.16.0  to 10.20.31.255
```

Each of them has its own complaint, and none of the complaints says "address":

| The mistake | What people say | Why |
| --- | --- | --- |
| The phones lie inside the office | "Some computers in the office have no internet. The others are fine" | Those with an address that begins with 10.20.3. Answers for them go to the phones, because the longer prefix wins |
| The router of the labs isn't in their block | "In the lab we only reach each other" | A computer can only hand something to a router that is on its own cable |
| The servers lie inside the *branch* | "The branch can't reach the servers", and in the head office all is well | In the branch, the servers look like neighbours. Everybody calls for them on the local cable, and nothing ever goes to the router, and so to the head office |

The third one is the meanest. In the head office, every table and every office computer shows a healthy network. Only a ping from a server to the branch gets no answer. To see why, you have to stand in the branch and ask there: `ip route get 10.20.24.5`. (There is more about cutting blocks on the page about [addresses](/networking/ip/addresses-and-subnets/).)

### Compare it with the drawing

Now lay both side by side. Each difference is a find: a router that nobody knew about. An address range that was given up two years ago and still has three machines in it. **The fault that you were called for is quite often one of the differences.**

### Something is there that nobody knows

The scan finds five things that are on no list. You can only follow up one at a time. Which one first? Not the one with the most open ports. Ask three questions about each, in this order:

1. **Is it doing harm at this moment, to everybody?** A second box that gives out addresses ([DHCP](/networking/services/dhcp/)), or one that uses the address of your router. Every minute, one more computer gets a wrong setting. This comes first, and here you may cut it off before you ask.
2. **Does it open a second way in?** A router or an access point that somebody has brought along, a computer with one leg in the office and one in another network, a door that can be reached from the internet. Your firewall guards the front door, and this is a hole in the back wall.
3. **What does somebody get who walks up to it?** The whole computer: remote desktop (port 3389, 5900) and SSH (22) with a weak password, or Telnet (23), which sends the password readable over the cable. Data without any password: often Redis (6379), MongoDB (27017), Elasticsearch (9200). A printer that prints whatever anybody sends to it (9100, nmap says `jetdirect`). A page for its settings (80, 8080) with the password from the manual.

Only then comes what is merely old or badly labelled.

The ports give you the *kind*. Port 53 and a page called "Router setup" on one box: that is a home router, and it surely has a DHCP server too. So it belongs to question 1 *and* 2, although it has only two open ports. Check it, instead of guessing: `sudo nmap --script broadcast-dhcp-discover` asks aloud who gives out addresses.

Then find the place, always in the same three steps. The address leads to the hardware address (`ip neigh` on the router, or the line `MAC Address` of the scan). (If two hardware addresses answer for the router's number, which one is the stranger? Ask the router itself: `ip -br link` shows the address of its own card. The other one is the stranger.) The hardware address leads to the socket ([ask the switches, one after the other](/networking/link/switching/)). The socket leads to a room, and in the room is a person. The first half of the hardware address also names the maker, which helps when you stand in front of a shelf.

**Go there before you pull the plug**, except for question 1. An unknown box is surprisingly often the door opener, the alarm, or the heating, and the person who knew that has left. If it looks like a break-in, leave it running, take it off the network at the switch (`ip link set PORT down`, on bought switches `shutdown`), and get help: what is in its memory is gone when the power is. And at the end, write it on the drawing. Otherwise the next one starts from the beginning.

## Practise

### Two drawings that you have never seen

Cover the solutions. Say your answer aloud before you look, with the *reason*.

**Drawing 1: a small hotel.** It hangs in the cellar, behind the boiler.

```text
                  internet
                     | 198.51.100.34
                 +---+----+
                 | modem  |
                 +---+----+
                     | 192.168.178.1/24
                     | 192.168.178.2
                 +---+----+
                 |   fw   |
                 +-+-+--+-+
     10.60.10.1/24 | |  | 10.60.99.1/24
                   | |  +---------- cellar:  nas 10.60.99.10
                   | |                       till, second card 10.60.99.30
                   | | 10.60.20.1/23
                   | +------------- guests:  14 access points
                   |
                   +--------------- office:  reception 10.60.10.21
                                             till 10.60.10.30
                                             door locks 10.60.10.40-79
```

1. Which boxes touch two networks? There are three, and one of them is a danger.
2. How many guests can have an address at the same time?
3. `fw` is off. Reception calls the till, a door lock and the nas. What still works? And what can the till still do that reception can't?
4. A technician wants to reach the nas from outside, on port 443. In how many places does something have to be set?
5. The page of the modem says: "Connected devices: 1". The hotel has 90. Is it broken?
6. Which two questions about the guests does the drawing not answer?

**Drawing 2: two shops and a head office.** The drawing has no fault. The tables beside it have two. Read them as the routers do, line by line.

```text
 shop A                                                               shop B
 a 10.1.0.20 --- ra 10.9.1.2 ---- 10.9.1.1 hq 10.9.2.1 ---- 10.9.2.2 rb --- b 10.2.0.20
                                       |
                                       | 10.0.0.1
                                server 10.0.0.20

 ra:  10.1.0.0/24  my shop            hq:  10.0.0.0/24  my room
      default      via 10.9.1.1            10.1.0.0/16  via 10.9.1.2
                                           10.2.0.0/24  via 10.9.2.2
 rb:  10.2.0.0/24  my shop
      10.1.0.0/24  via 10.9.2.9       a, b and server: default via their own router
      default      via 10.9.2.1
```

1. Can shop A reach the server? Can shop B? Follow the way there **and** the way back.
2. `a` calls `b` on port 80, where a program listens. Which line decides about the answer? What does `a` see: "refused", "timed out" or "no route to host"?
3. Now `b` calls `a`. It does not work either. Does `b` see the same message as `a`?
4. Which **one** change repairs both?
5. On the server, somebody types a wrong address, 10.1.7.7. Where does the packet go? Follow it for six steps.

<details class="solution" markdown="1">
<summary>What the two drawings say</summary>

**The hotel.** (1) The modem, `fw`, and the till, which has a card in the office and one in the cellar. The till is the danger: whoever gets into it stands behind the firewall, without having passed it. It was surely convenient for the backup. (2) `10.60.20.1/23` has 512 addresses, minus the first, the last and the router: 509. And minus one for each access point, for these hang in the same network and have addresses too. So about 495. (3) Till and locks still work, because they are in the same network as reception and don't need a router. The nas does not. But the till can reach the nas, over its second card. (4) In two: the modem has to pass port 443 on to 192.168.178.2, and `fw` has to pass it on to 10.60.99.10 and allow it. But before you set it: a nas that is open to the whole internet is a bad idea, a [VPN](/networking/machines/tunnels-and-vpns/) is a better one. (5) No. The modem sees only its own small network, and `fw` is the only machine in it. It has never heard of 10.60, so answers for these addresses would not find the way back. So `fw` has to translate all of them, and the modem translates once more: NAT twice. (6) For example: may guests reach the office and the door locks? Can one guest reach the other? A drawing shows cables, and not what is allowed. The first answer is in the firewall's rules. The second is not. Two guests are in the same network, so what one sends to the other never passes the firewall. Each access point can stop it between its own guests, with a setting called [client isolation](/networking/link/wifi/#two-guests-who-must-not-meet). Between guests on two different ones, the switch has to do it. Ask whether both are switched on.

**The two shops.** (1) Yes, both. There: `default` to hq, and hq has the server on its own cable. Back: hq has a line for 10.1.0.0/16 and one for 10.2.0.0/24. The strange line on `rb` does not matter here.

(2) The question arrives: `ra` → `hq` → `rb` → `b`. The answer goes to `rb`, and there the line `10.1.0.0/24 via 10.9.2.9` is longer than `default`, so it wins. 10.9.2.9 does not exist. `a` hears nothing:

```text
a$ nc -vz -w 4 10.2.0.20 80
nc: connect to 10.2.0.20 port 80 (tcp) timed out: Operation now in progress
```

(3) No. This time it is the *question* that gets stuck at `rb`, and `b` is the sender. So `rb` can tell it:

```text
b$ nc -vz -w 4 10.1.0.20 80
nc: connect to 10.1.0.20 port 80 (tcp) failed: No route to host
```

One wrong line, two different messages. This is why it is worth asking from both ends. The shop that gets an *answer* sits next to the fault.

(4) `rb` has to lose the line: `ip route del 10.1.0.0/24`. Then `default` leads to hq, and hq knows the way.

(5) `10.1.0.0/16` on hq is too large: shop A has only `10.1.0.0/24`. So hq gives everything from 10.1.0.0 to 10.1.255.255 to `ra`. `ra` does not know 10.1.7.7, so its `default` sends it back to hq:

```text
server$ traceroute -n -q 1 -w 1 -m 6 10.1.7.7
 1  10.0.0.1  0.660 ms
 2  10.9.1.2  0.196 ms
 3  10.0.0.1  0.136 ms
 4  10.9.1.2  0.095 ms
 5  10.0.0.1  0.167 ms
 6  10.9.1.2  0.122 ms
```

A loop, and nobody notices it, because nobody uses this address. Until the day when somebody does.

</details>

### And your own

<details class="check">
<summary>Make a map of your own network at home. Which boxes are there, which prefix, which way out? How many devices does the scan find that you had forgotten?</summary>
<p>Typically: one prefix, one box that is router, switch, Wi-Fi, DHCP and name server at once, and between 5 and 30 devices. If traceroute shows two private addresses at the beginning, you probably have two routers one behind the other, and NAT twice. (Or the provider numbers its own routers like this. The page of your router decides: if the address on its outer side is private too, it is NAT twice.) Many people discover this here, and it explains why a port forwarding never worked.</p>
</details>

<details class="check">
<summary>In the lab, make the map from <code>files</code> instead of <code>laptop</code>. What do you see of the office network, and what not?</summary>
<p>You find another first router address (192.168.20.1), although it is the same machine. A scan of 192.168.10.0/24 finds the machines, but without hardware addresses, because these do not pass a router. And from here you can't see that there is a switch in between.</p>
</details>

<details class="check">
<summary>Traceroute shows <code>10.0.0.1</code>, <code>10.0.3.1</code>, <code>10.0.0.1</code>, <code>10.0.3.1</code>. What do you write on the map?</summary>
<p>Two routers, and next to them in red: loop. Each of them believes that the destination is behind the other one. Your map is finished, and so is the search for the fault.</p>
</details>

## Check yourself

<details class="check">
<summary>Three things in a doctor's office are on no list. <strong>.41</strong>: ports 80 and 443, the page says "Coffee machine, service menu". <strong>.77</strong>: ports 80 and 8291, two addresses, one of them is 192.168.88.1. <strong>.90</strong>: port 27017. In which order do you follow them up?</summary>
<p>.77 first. Two addresses mostly mean two legs, and here the numbers say what it is: 8291 is the door for the settings of MikroTik routers, and 192.168.88.1 is the address they have from the factory. So it is a second way in, and perhaps a second DHCP server, so also harm at this moment. Look at once whether anybody has got an address from it. Then .90: 27017 is MongoDB, a database. Try from another machine whether it answers without a password, because in a doctor's office these may be patients. The coffee machine is last. It belongs in a network of its own, but it can wait until tomorrow.</p>
</details>

<details class="check">
<summary>A box in the drawing is called "firewall", and it touches 10.1.0.0/24 and 10.2.0.0/24. What is it as well?</summary>
<p>A router. Everything between the two networks goes through it. So for the computers in both networks it is probably the default router, and if it is off, both are cut off from each other.</p>
</details>

<details class="check">
<summary>Your scan finds 12 machines. The drawing shows 15. Which three explanations do you check first?</summary>
<p>They are switched off or asleep. They do not answer to this kind of question, because of a firewall on the machine itself. Or they are no longer there, and the drawing is old. The router's <code>ip neigh</code>, or the list of DHCP leases, helps to decide.</p>
</details>

<details class="check">
<summary>Why do switches not appear in a traceroute?</summary>
<p>Because they do not touch the IP packet. They read only the frame around it, and pass it on. They do not lower the TTL, so they never have a reason to answer.</p>
</details>
