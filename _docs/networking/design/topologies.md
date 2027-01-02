---
title: "Shapes of networks"
description: Look at a network diagram and say within a minute what happens if any box or cable in it breaks.
level: Intermediate
time: 80 min
prereqs:
  - /networking/link/switching/
  - /networking/ip/routing/
  - /networking/link/vlans-and-bonding/
next:
  - /networking/design/attacks-and-defences/
  - /networking/diagnosis/map-a-network/
papers:
  - al-fares-2008
---

## The problem

It is your second week in the job. Somebody hands you a drawing with forty boxes and says: "Tonight we replace the switch in the middle. **Who will call us?**"

The person who drew it has left. In the drawing, every box looks equally important. You have until this evening.

A drawing answers this question, if you know how to ask it. After this page you will.

## Building the idea

### Step 1: Take something away

Do not try to understand all forty boxes. Do this instead: put your finger on **one** thing and imagine that it is gone. Who can no longer reach whom?

If the answer is "somebody", you have found a **single point of failure**: one part whose failure is noticed.

Now do this with a few simple shapes. Every large network is put together from them.

| Shape | What it looks like | One cable breaks | One box breaks |
| --- | --- | --- | --- |
| **Star** | Everybody to one box in the middle | One person is alone | The middle: everybody |
| **Ring** | Everybody has two neighbours | Nobody notices | Only that one is missing |
| **Tree** | A star of stars | A whole branch | The higher up, the more |
| **Mesh** | Everybody to everybody | Nobody notices | Only that one is missing |

The word for such a shape is **topology**. It means only: what is connected to what. Whether a cable is one metre or 500 km long does not matter for it.

Why does not everybody build a mesh? Count the cables. Six computers in a star need 6, in a mesh 15. A hundred need 100 and 4,950.

And if one cable may break without anybody noticing, what is the cheapest shape? Every place then needs at least two ways out, so two cable ends. Six places have twelve ends, and that is six cables: the **ring**. With five you get a tree, and then every single cable is the only one for somebody. So a ring costs *one* cable more than the cheapest network that exists at all. This is why cities, railway lines and companies with four or five sites so often have rings. The price comes later: after the first broken cable it is a line, and the next one cuts it in two. And in a ring of 30, the farthest place is 15 cables away, and everybody in between has to pass your packets on.

### Step 2: Follow the people

A tree with a router, a switch in the middle (the **core**) and one switch on each floor. 48 people work on the first floor and 40 on the second.

If the first floor's switch breaks, 48 are cut off. If the core breaks, 88 are. So you know already where to put your money: not where the parts are the most expensive or the oldest, but **where the most people hang on one thing**.

### Step 3: Twice, and at once a new question

You buy a second core, a second router and a second line. Every floor switch gets a cable to each of the two cores. Now any one of the upper parts may break, and nobody notices.

Or do they? Each "twice" brings a question with it, and somebody has to answer it.

**Two cables between switches make a loop.** Without protection, a single broadcast frame would circle there for ever. [Spanning tree](/networking/link/switching/) switches off one of the ways and keeps it for emergencies, or [bonding](/networking/link/vlans-and-bonding/) makes one thick cable out of two. (For a bond, both cables must end at the *same* switch. If they end at two cores, these two must behave like one. Makers sell that as a *stack* or as *MLAG*. Otherwise the bond uses only one of the cables.)

**Two routers, but every computer knows only one default router.** What happens if exactly this one dies? The computers go on sending to a dead address.

The solution is a trick: **the address belongs to neither of them.** Router 1 is .2 and router 2 is .3. In addition there is .1, and this is the one that all computers know. Router 1 carries it, and calls out every second: "I am here." If router 2 has not heard anything for three seconds, it takes the address over and tells the switches where it lives now. This is called **VRRP** (Virtual Router Redundancy Protocol).

**Two lines to the internet.** Who decides where the packets go? Going out, this is simple. For the way back, the world has to know both ways, with [BGP](/networking/ip/bgp/), or each line has its own address, with [NAT](/networking/ip/nat/) in front.

### Step 4: What breaks together

Both lines to the internet run through the same pipe under the street. A digger comes.

Both cores are plugged into the same power strip. Both routers got the same faulty update last night.

On the drawing there are two of everything. In reality it was one. This is called **shared fate**, and no diagram shows it. So ask about each pair: *what do these two have in common?* Pipe, room, power, cooling, provider, software version, the person who configures them.

And a second trap: a spare that nobody has tried. Router 2 has been standing there for three years. Has it ever carried the traffic? **A spare you have never switched to is a hope.** Pull the plug yourself, on a quiet Tuesday morning, before somebody else does it on a Friday evening.

### Step 5: Where it gets tight

So far we asked "does it still work". The second question is "is it wide enough".

On the first floor there are 48 cables with 1 Gbit/s each. Two cables with 10 Gbit/s each lead up. 48 want to go through 20: **2.4 to 1**. This ratio is called **oversubscription**.

Is that bad? In an office, no. The 48 never all send at the same time. Even 20 to 1 often works. In a data centre, where servers copy data to each other all day, they do. There, 3 to 1 is common, and for storage and AI training people pay for 1 to 1.

If one of the two cables breaks, it is 4.8 to 1. Everything still works, but it is slow, and nobody knows why. So a redundant network needs an alarm for the *first* failure. Otherwise you notice only the second. (If spanning tree keeps one of the two cables switched off, as in Step 3, you have 4.8 to 1 on every normal day. So also ask whether both are really in use.)

### Step 6: Three shapes you will meet

**The office: access, distribution, core.** A tree with the upper parts doubled. People are plugged into the *access* switches. Several of these are gathered by a *distribution* pair, which is usually also the router between the VLANs. In large places a *core* joins the distributions. Small places leave a layer out. Most traffic goes up and out, to the internet.

**The data centre: leaf and spine.** Servers mostly talk to each other. In a tree, all of this would have to squeeze through the top. So every *leaf* switch (one for each rack) is connected to **every** *spine* switch. Between two racks there are always exactly two cables and one spine, never more. Every link is a small [routed](/networking/ip/ospf/) network, so there are no loops to switch off, and all ways are used at the same time. More speed? Add another spine. One breaks? With four of them, you lose a quarter of the speed.

**Many places: hub and spoke.** Every branch has a [tunnel](/networking/machines/tunnels-and-vpns/) to the head office. Simple, but two branches 10 km apart talk to each other through a building 500 km away. If this hurts, the branches build direct tunnels to each other. Products that do this automatically are sold as **SD-WAN**.

### Step 7: Read a diagram in six questions

There are two kinds of drawing. The **physical** one shows cables, plugs and rooms. The **logical** one shows networks, addresses and routers. Ten computers in three VLANs on one switch are a star in the first and three separate islands in the second. You need both, and you should always know which one you are holding.

Then ask in this order:

1. **Where is the way out?** Find the internet, and mark the way there.
2. **Where do the networks end?** Every router, and every layer 3 switch, is a border. Write the address range into each area.
3. **Where is something rewritten or refused?** NAT, firewall, VPN, proxy, load balancer. Most riddles live here.
4. **Which way does *this* packet take, and which way does the answer take?** Trace both with your finger. They may be different.
5. **What is there only once?** Take it away and count people.
6. **Where is it narrow?** Look for the point where many wide lines meet a thin one.

With this, forty boxes become five or six that matter.

## What people get wrong

- **"We have two of them, so it is redundant."** Only if they do not share a pipe, a plug or a bug, and if switching over has been tried.
- **"More connections are always safer."** Every additional one brings loops and more possible ways. A network that nobody understands breaks more often than a simple one.
- **"The cable plan shows how packets go."** It shows how they *could* go. Spanning tree, routes and VLANs decide.
- **"Redundancy gives us double the speed."** Only if both ways are used. And then one alone has to be enough for everything.
- **"A failover takes no time."** VRRP needs three to four seconds, spanning tree up to 50, and BGP can take minutes. Ask how long.

## Try it yourself

{% include viz.html type="topo-fail" title="What if this breaks?" %}

1. For each shape, press "Break the worst part". Which shape is hurt the least by its worst failure?
2. Ring: how many cables do you have to click until somebody is cut off? Does it depend on which ones?
3. In the tree with everything twice, find **two** parts that together cut off everybody from both providers.
4. In the same tree, which single failures are still noticed? What would it cost to get rid of them too?

## See it for real

### The table of who reaches whom

In our [lab](/networking/foundations/the-lab/), one command lets every machine ping every other. The row is the one who asks.

```text
$ sudo ./netlab.sh reach
        laptop  desk    files   gw      isp1    isp2    web     dns
laptop  .       yes     yes     yes     yes     yes     yes     yes
desk    yes     .       yes     yes     yes     yes     yes     yes
files   yes     yes     .       yes     yes     yes     yes     yes
gw      yes     yes     yes     .       yes     yes     yes     yes
isp1    -       -       -       -       .       yes     yes     yes
isp2    -       -       -       -       yes     .       yes     yes
web     -       -       -       -       yes     yes     .       yes
dns     -       -       -       -       yes     yes     yes     .
```

You can read a topology from such a table without having seen a drawing. The lower left corner is empty: nobody from outside reaches the office. The office can ask, but not be asked. Why? Ask from the web server:

```text
web$ ping -c 1 -W 1 192.168.10.20
From 192.0.2.1 icmp_seq=1 Destination Net Unreachable
1 packets transmitted, 0 received, +1 errors, 100% packet loss, time 1ms
web$ ping -c 1 -W 1 203.0.113.2
64 bytes from 203.0.113.2: icmp_seq=1 ttl=62 time=49.8 ms
1 packets transmitted, 1 received, 0% packet loss, time 0ms
```

"I have no road to 192.168.10.20." It is not the firewall that says no. The provider's router has never heard of this address, because it is a [private](/networking/ip/addresses-and-subnets/) one. From outside, the whole office is one single address, 203.0.113.2, the one of its router, and this one does answer. With IPv6 it is different. There, every computer has an address that the whole world knows a road to:

```text
web$ ping -c 1 -W 1 2001:db8:10::20
64 bytes from 2001:db8:10::20: icmp_seq=1 ttl=61 time=82.6 ms
1 packets transmitted, 1 received, 0% packet loss, time 0ms
web$ curl -sS -m 3 'http://[2001:db8:10::20]/'
curl: (28) Connection timed out after 3002 milliseconds
```

Here the ping gets through, and only now it is the *firewall* that stops the web request. Remember this difference: "no road" is not a lock.

Now somebody unplugs the cable between the switch `sw1` and the router. (In the lab: `sudo ./netlab.sh run sw1 ip link set gw down`. With `up` it is plugged in again.)

```text
$ sudo ./netlab.sh reach
        laptop  desk    files   gw      isp1    isp2    web     dns
laptop  .       yes     -       -       -       -       -       -
desk    yes     .       -       -       -       -       -       -
files   -       -       .       yes     yes     yes     yes     yes
gw      -       -       yes     .       yes     yes     yes     yes
isp1    -       -       -       -       .       yes     yes     yes
isp2    -       -       -       -       yes     .       yes     yes
web     -       -       -       -       yes     yes     .       yes
dns     -       -       -       -       yes     yes     yes     .
```

Two islands: {laptop, desk} and the rest. `files` still reaches everything. So the problem is not the router and not the line, but something between the first office network and the router. **The pattern of who can and who cannot tells you the place.** You will use this again and again in [diagnosis](/networking/diagnosis/).

### Practise: read the pattern

This hides one of six faults in the lab. Save it as `hide-plan.sh` next to `netlab.sh`, run it with `bash hide-plan.sh`, and then look *only* at the table. Say which box or cable it is, and why. Then prove it with one or two commands, repair it, and prove that too (`sudo ./netlab.sh check`).

```bash
run="sudo ./netlab.sh run"
case $((RANDOM % 6)) in
  0) $run sw1 ip link set desk down ;;
  1) $run sw2 ip link set gw down ;;
  2) $run gw sysctl -w net.ipv4.ip_forward=0 ;;
  3) $run sw3 ip link set isp2 down ;;
  4) $run isp2 sysctl -w net.ipv4.ip_forward=0 ;;
  5) $run web ip route del default ;;
esac > /dev/null
```

No lab at hand? Here are two of the six tables. Read them first.

```text
Table 1
        laptop  desk    files   gw      isp1    isp2    web     dns
laptop  .       yes     yes     yes     yes     yes     -       -
desk    yes     .       yes     yes     yes     yes     -       -
files   yes     yes     .       yes     yes     yes     -       -
gw      yes     yes     yes     .       yes     yes     -       -
isp1    -       -       -       -       .       yes     -       -
isp2    -       -       -       -       yes     .       -       -
web     -       -       -       -       -       -       .       yes
dns     -       -       -       -       -       -       yes     .

Table 2
        laptop  desk    files   gw      isp1    isp2    web     dns
laptop  .       yes     yes     yes     yes     yes     -       -
desk    yes     .       yes     yes     yes     yes     -       -
files   yes     yes     .       yes     yes     yes     -       -
gw      yes     yes     yes     .       yes     yes     -       -
isp1    -       -       -       -       .       yes     -       -
isp2    -       -       -       -       yes     .       yes     yes
web     -       -       -       -       -       yes     .       yes
dns     -       -       -       -       -       yes     yes     .
```

<details class="solution" markdown="1">
<summary>The six patterns, and how to repair them</summary>

First ask: what do the missing ones have in common? One row *and* one column point to one machine or its cable. A whole corner points to a place in between.

| What is missing | The place | The repair |
| --- | --- | --- |
| Row and column of `desk`, everything else is fine | `desk` or its cable | `run sw1 ip link set desk up` |
| Row and column of `files`. The router is fine | The second office network: `files`, `sw2`, or its cable to the router | `run sw2 ip link set gw up` |
| Office machines reach only their own network and `gw`. But `gw` reaches **everybody** | All cables are good, because `gw` can use them. It just does not pass on anything for others | `run gw sysctl -w net.ipv4.ip_forward=1` |
| **Table 1**: two islands, {web, dns} and the rest. `isp2` is on the side of the rest | The cable between `isp2` and the data centre's switch | `run sw3 ip link set isp2 up` |
| **Table 2**: the same, but `isp2` reaches **both** sides, and both reach `isp2` | The cables are good. `isp2` does not pass on | `run isp2 sysctl -w net.ipv4.ip_forward=1` |
| Only `web`, and `dns` and `isp2` still reach it | `web` is alive and talks to its neighbours. It has no way *out* of its network | `run web ip route add default via 192.0.2.1` |

Tables 1 and 2 differ in four fields, all of them in the row and the column of `isp2`. This is the general rule: **a router that reaches everybody, while nobody gets through it, is not cut off. It has stopped being a router.** In the last case, the neighbours are the clue. If only the people next door can talk to a machine, look at its default route.

</details>

### Two routers share one address

For this, the lab builds a second small network: a computer `pc`, two routers, and a server behind them. On both routers runs `keepalived`, a program for VRRP.

```bash
sudo apt install keepalived
sudo ./netlab.sh extra pair
```

```text
                      .---- router1 ----.
   pc ---- swin ------+                 +------ swout ---- server
   172.16.1.20        '---- router2 ----'                 172.16.2.80
```

This is what `router1` has been told about the side of the `pc`. `router2` has the same, with priority 100. The other side has a second part like this.

```text
router1$ sed -n '1,/^}/p' /run/netlab/pair/router1.conf
vrrp_instance inside {
  interface lan
  virtual_router_id 10
  priority 200
  advert_int 1
  virtual_ipaddress {
    172.16.1.1/24
  }
}
```

Who carries the shared address, .1, in addition to its own?

```text
router1$ ip -4 -br addr
lan  UP             172.16.1.2/24 172.16.1.1/24
wan  UP             172.16.2.2/24 172.16.2.1/24
router2$ ip -4 -br addr
lan  UP             172.16.1.3/24
wan  UP             172.16.2.3/24
```

`router1` does, on both sides, because it has the higher priority. It calls out every second:

```text
pc$ tcpdump -n -c 3 -i eth0 vrrp
14:00:29.229306 IP 172.16.1.2 > 224.0.0.18: VRRPv2, Advertisement, vrid 10, prio 200, length 20
14:00:30.232726 IP 172.16.1.2 > 224.0.0.18: VRRPv2, Advertisement, vrid 10, prio 200, length 20
14:00:31.234350 IP 172.16.1.2 > 224.0.0.18: VRRPv2, Advertisement, vrid 10, prio 200, length 20
pc$ ip neigh show 172.16.1.1
172.16.1.1 dev eth0 lladdr 02:00:00:00:21:01 REACHABLE
pc$ traceroute -n -q 1 172.16.2.80
traceroute to 172.16.2.80 (172.16.2.80), 30 hops max, 60 byte packets
 1  172.16.1.2  1.719 ms
 2  172.16.2.80  0.494 ms
```

The `pc` only knows 172.16.1.1. `traceroute` shows who is behind it, because routers answer with their *own* address: .2.

**Pull the plug.** The `pc` pings the server five times a second, and in the middle of it we pull both of `router1`'s cables (`run swin ip link set router1 down`, `run swout ip link set router1 down`). This is what happens on the wire (shortened):

```text
14:00:34.241 172.16.1.2 > 224.0.0.18: VRRPv2, Advertisement, vrid 10, prio 200     router1, for the last time
              ... silence ...
14:00:37.855 172.16.1.3 > 224.0.0.18: VRRPv2, Advertisement, vrid 10, prio 100     router2 takes over
14:00:37.870  02:00:00:00:21:02 > ff:ff:ff:ff:ff:ff ARP, who-has 172.16.1.1 tell 172.16.1.1
```

3.6 seconds: three missed calls and a little extra, so that two spares never start at the same moment. The last line is a [gratuitous ARP](/networking/link/arp/). "172.16.1.1 lives at :21:02 now", for all switches and all computers.

```text
pc$ ping -i 0.2 -w 11 172.16.2.80 | tail -n 3
--- 172.16.2.80 ping statistics ---
55 packets transmitted, 41 received, 25.4545% packet loss, time 10975ms
rtt min/avg/max/mdev = 0.421/0.822/1.815/0.274 ms
pc$ ip neigh show 172.16.1.1
172.16.1.1 dev eth0 lladdr 02:00:00:00:21:02 REACHABLE
pc$ traceroute -n -q 1 172.16.2.80
traceroute to 172.16.2.80 (172.16.2.80), 30 hops max, 60 byte packets
 1  172.16.1.3  0.672 ms
 2  172.16.2.80  0.299 ms
```

14 pings are missing, and then everything works. The `pc` still has the same default router. Only the hardware address behind it is another one, and the first step is .3 now. (With `keepalived` it is like this. The VRRP standard also shares the *hardware* address: 00:00:5e:00:01:0a, with the number of the group, 10, at the end. Bought routers do this, and `keepalived` does it with the line `use_vmac`. There, `ip neigh` looks the same before and after, and in a split brain `arping` shows the same address twice. What changes is the switch's table and the first step of `traceroute`.) Plug the cables in again (`up`), and after a few seconds `router1` takes its place back, because it has the higher priority.

### The router that is only half dead: find it, repair it, prove it

It worked in the test. Then, one night, only *one* cable of `router1` breaks, the one on the server's side:

```text
swout$ ip link set router1 down
pc$ ping -c 2 -W 1 172.16.2.80
2 packets transmitted, 0 received, 100% packet loss, time 1029ms
pc$ traceroute -n -q 1 -m 3 -w 1 172.16.2.80
traceroute to 172.16.2.80 (172.16.2.80), 3 hops max, 60 byte packets
 1  172.16.1.2  1.855 ms
 2  172.16.1.2  964.030 ms !H
```

Two routers, one broken cable, and **nothing works**. It does not heal, either. **Find it.** The traceroute says that router1 (.2) is still the first step, and that it cannot get any further (`!H`, host unreachable). Who carries what?

```text
router1$ ip -4 -br addr
lan  UP             172.16.1.2/24 172.16.1.1/24
wan  DOWN           172.16.2.2/24
router2$ ip -4 -br addr
lan  UP             172.16.1.3/24
wan  UP             172.16.2.3/24 172.16.2.1/24
```

There it is. Outside, `router2` has taken over. But inside, `router1` is still alive, still calls out "I am here", and still carries .1. It attracts all packets and has nowhere to put them. Each side has made its own decision, and both were right, taken by themselves.

**Repair it**: the two sides have to move together. For this, there is a *sync group*. The same lines go to the top of *both* files, and then both routers read their settings again:

```text
router1$ head -n 7 /run/netlab/pair/router1.conf
vrrp_sync_group both {
  group {
    inside
    outside
  }
}
$ sudo ./netlab.sh reload keepalived1
$ sudo ./netlab.sh reload keepalived2
router1$ ip -4 -br addr
lan  UP             172.16.1.2/24
wan  DOWN           172.16.2.2/24
router2$ ip -4 -br addr
lan  UP             172.16.1.3/24 172.16.1.1/24
wan  UP             172.16.2.3/24 172.16.2.1/24
pc$ ping -c 2 -W 1 172.16.2.80
64 bytes from 172.16.2.80: icmp_seq=1 ttl=63 time=2.08 ms
64 bytes from 172.16.2.80: icmp_seq=2 ttl=63 time=0.490 ms
2 packets transmitted, 2 received, 0% packet loss, time 1006ms
```

**The proof**: the cable is still broken, and the server can be reached. `router2` carries *both* addresses. This is why you test a spare not only by switching something off completely. Machines rarely die completely. (Plug the cable in again: `run swout ip link set router1 up`.)

One more kind of half dead is still open. Each router has its own provider, and `router1`'s provider fails, somewhere behind a cable that is perfectly healthy. Nothing in VRRP notices that. `router1` still calls out, still carries both addresses, and leads everybody into nothing. The two routers only watch *each other*. So one of them must look further, and you tell it where. This goes to the top of both files, and the line `track_script` into the sync group that stands there already. Then both routers read their settings again:

```text
global_defs {
  enable_script_security
  script_user root
}
vrrp_script world {
  script "/usr/bin/ping -c 1 -W 1 172.16.2.80"
  interval 2
  fall 3
  rise 3
}
vrrp_sync_group both {
  track_script { world }
  group {
...
```

Every two seconds, each router pings something that lies *behind* its provider. Here it is the server. After three failures it gives its addresses away, and after three successes it may have them again. **Prove it** by making only this ping fail, on `router1`:

```text
router1$ nft add table ip dead
router1$ nft add chain ip dead out '{ type filter hook output priority 0; }'
router1$ nft add rule ip dead out ip daddr 172.16.2.80 icmp type echo-request drop
(12 seconds later)
router1$ ip -4 -br addr
lan  UP             172.16.1.2/24
wan  UP             172.16.2.2/24
router2$ ip -4 -br addr
lan  UP             172.16.1.3/24 172.16.1.1/24
wan  UP             172.16.2.3/24 172.16.2.1/24
```

All cables are fine, and `router2` has taken over. (`nft delete table ip dead` ends the experiment.) Choose the target with care, and better two or three of them. If you ping one single server and that server is switched off, both routers give up at the same moment, and nobody has the addresses any more.

There is a cure for that too: don't let a router give up, let it only *lose points*. With one more line in `vrrp_script`, `weight -150`, a failed test takes 150 from the priority. (This is why the test stands in the sync group. In the two instances, keepalived ignores it as soon as it has a weight and the instances are tied together: `ignoring tracked script world with weights due to SYNC group`. `keepalived -t` says so. A running program says it only in its log, and then nobody is watching the provider.) `router1` falls from 200 to 50, `router2` has 100, and takes over. If the test then fails on `router2` as well, that one falls to -50, which keepalived counts as 1, and `router1` is ahead again. In the lab, with the ping forbidden first on one and then on both:

```text
(only router1's ping fails)
router2$ ip -4 -br addr
lan  UP             172.16.1.3/24 172.16.1.1/24
wan  UP             172.16.2.3/24 172.16.2.1/24
(both pings fail)
router1$ ip -4 -br addr
lan  UP             172.16.1.2/24 172.16.1.1/24
wan  UP             172.16.2.2/24 172.16.2.1/24
```

On a machine of your own, the file is `/etc/keepalived/keepalived.conf`. Before each restart, `sudo keepalived -t` reads it and complains about mistakes. And the test itself must be over before the next one begins: here it waits one second at most, and starts every two.

### Two in charge: find it, repair it, prove it

Somebody has tidied up the firewall of `router2`:

```bash
sudo ./netlab.sh run router2 nft 'table ip oops { chain in { type filter hook input priority filter; ip protocol vrrp drop; }; }'
```

Since then, nobody has complained about anything.

```text
pc$ ping -i 0.2 -w 20 172.16.2.80 | tail -n 3
--- 172.16.2.80 ping statistics ---
98 packets transmitted, 98 received, 0% packet loss, time 19826ms
rtt min/avg/max/mdev = 0.312/0.907/6.080/0.621 ms
```

98 of 98. And yet something is badly wrong. **Find it** by asking the whole street who has the shared address:

```text
pc$ arping -c 1 -I eth0 172.16.1.1
ARPING 172.16.1.1 from 172.16.1.20 eth0
Unicast reply from 172.16.1.1 [02:00:00:00:21:02]  2.288ms
Unicast reply from 172.16.1.1 [02:00:00:00:21:01]  3.848ms
Sent 1 probes (1 broadcast(s))
Received 2 response(s)
```

**Two answers to one question.** This must never happen. And the routers confirm it:

```text
router1$ ip -4 -br addr show lan
lan  UP             172.16.1.2/24 172.16.1.1/24
router2$ ip -4 -br addr show lan
lan  UP             172.16.1.3/24 172.16.1.1/24
pc$ tcpdump -t -n -c 4 -i eth0 vrrp
IP 172.16.1.3 > 224.0.0.18: VRRPv2, Advertisement, vrid 10, prio 100, length 20
IP 172.16.1.2 > 224.0.0.18: VRRPv2, Advertisement, vrid 10, prio 200, length 20
IP 172.16.1.3 > 224.0.0.18: VRRPv2, Advertisement, vrid 10, prio 100, length 20
IP 172.16.1.2 > 224.0.0.18: VRRPv2, Advertisement, vrid 10, prio 200, length 20
```

Both carry .1. On the wire, both call out every second. `router2`'s calls say "priority 100", and `router1` says "200". So why does `router2` not give in? Because it does not *hear* the other one:

```text
router2$ nft list ruleset
table ip oops {
	chain in {
		type filter hook input priority filter; policy accept;
		ip protocol vrrp drop
	}
}
```

This is called **split brain**. As long as both routers simply pass packets on, it even works. It becomes a riddle as soon as they remember something, like a firewall or NAT. Then half of an answer arrives at the one who has never seen the question. **Repair it, prove it:**

```text
router2$ nft delete table ip oops
router2$ ip -4 -br addr show lan
lan  UP             172.16.1.3/24
pc$ tcpdump -t -n -c 2 -i eth0 vrrp
IP 172.16.1.2 > 224.0.0.18: VRRPv2, Advertisement, vrid 10, prio 200, length 20
IP 172.16.1.2 > 224.0.0.18: VRRPv2, Advertisement, vrid 10, prio 200, length 20
```

Only one voice is left. **The two routers must be able to hear each other**, so every firewall on them needs a line that lets VRRP in: `ip protocol vrrp accept`.

**What does not move.** When router2 takes over, it takes the *address*. Everything that router1 had remembered stays behind: the firewall's list of open connections, the notes of its [NAT](/networking/ip/nat/), the keys of its tunnels. So plain passing on continues after three or four seconds, and new connections work. But a call, a download or a login that went through a NAT or a strict firewall breaks, and has to be opened again.

See it with your own eyes. Build the pair again (`fix`, `extra pair`), and hide the `pc` behind the routers' addresses, on *both* routers. Then let the `pc` send a line every half second over one long connection, and pull both cables of `router1` in the middle of it:

```text
router1$ nft add table ip hide
router1$ nft add chain ip hide post '{ type nat hook postrouting priority srcnat; }'
router1$ nft add rule ip hide post oifname wan masquerade
(the same three lines on router2)
server$ nc -l 9000 > /tmp/lines &
pc$ (for i in $(seq 100); do echo line $i; sleep 0.5; done) | nc 172.16.2.80 9000 &
server$ wc -l < /tmp/lines
8
(pull the cables, as above, and wait ten seconds)
server$ wc -l < /tmp/lines
8
pc$ ping -c 3 -W 1 172.16.2.80 | grep loss
3 packets transmitted, 3 received, 0% packet loss, time 2005ms
```

Every ping arrives, and the connection is dead. Here the `pc` is the one who sends, so it hears of it at once: the server answers its next line with a [reset](/networking/transport/tcp-connections/), and `nc` ends. In a download, the server sends and the `pc` only waits. Then nobody tells it, and it hangs for minutes. The reason is the word `masquerade`. It means "use the address of the card on which the packet leaves". That was .2 on `router1`, and it is .3 on `router2`. For the server, that is a stranger. So give the connection an address that moves with the pair, the *shared* one:

| The rule on both routers | Before | 10 s after | 15 s after |
| --- | --- | --- | --- |
| none, packets are only passed on | 8 lines | 26 | 39 |
| `oifname wan masquerade` | 8 lines | 8 | 8 |
| `ip saddr 172.16.1.0/24 oifname wan snat to 172.16.2.1` | 7 lines | 27 | 36 |

With `snat to` and the shared address, the connection stops for a few seconds and then goes on. Don't leave out `ip saddr 172.16.1.0/24`, the network behind the routers. Without it, the rule also rewrites the routers' own VRRP calls, and they leave with the sender 172.16.2.1. When `router1` comes back, `router2` throws these calls away, because the sender is its own address. Then both carry 172.16.2.1: the split brain from above, made by a NAT rule. This helps with a simple pair and a simple rule. It doesn't help if the rules are strict and only let a connection *begin* in the proper way, because the second router has not seen the beginning. Then the two boxes must tell each other what they know, over a cable of their own (on Linux, `conntrackd` does this). Ask this question about every pair before you buy it. And test it with a download that is running, not only with a ping.

### A third voice: find it, shut it out, prove it

The two routers believe each other without a question: whoever calls out the higher number is in charge. Now somebody brings an old router up from the cellar, and plugs it in beside the `pc`, "to have a look at it". It comes from another branch of the company, and there it was the first of a pair. (Begin afresh: `fix`, `extra pair`, and wait five seconds.)

```text
pc$ ping -c 3 -W 1 172.16.2.80 | grep loss
3 packets transmitted, 3 received, 0% packet loss, time 2007ms
$ sudo ./netlab.sh extra thirdrouter
The street with the two routers. Somebody has found an old router in the cellar, spare
(172.16.1.9), and has plugged it in beside pc to have a look at it. The cable to it is the port
spare of the switch swin.
pc$ ping -c 3 -W 1 172.16.2.80 | grep loss
3 packets transmitted, 0 received, +3 errors, 100% packet loss, time 2007ms
```

From one second to the next, nobody gets out. No cable is broken, both routers are healthy, and nobody has touched their settings. **Find it.** Who calls out in this street?

```text
pc$ tcpdump -t -n -c 3 -i eth0 vrrp
IP 172.16.1.9 > 224.0.0.18: VRRPv2, Advertisement, vrid 10, prio 250, authtype none, intvl 1s, length 20
pc$ ip neigh show 172.16.1.1
172.16.1.1 dev eth0 lladdr 02:00:00:00:21:09 REACHABLE
router1$ grep -i "state\|higher" /run/netlab/pair/router1.log | tail -n 4
Tue Dec 29 05:50:31 2026: (inside) Entering MASTER STATE
Tue Dec 29 05:50:31 2026: (outside) Entering MASTER STATE
Tue Dec 29 05:50:43 2026: (inside) Master received advert from 172.16.1.9 with higher priority 250, ou …
Tue Dec 29 05:50:43 2026: (inside) Entering BACKUP STATE
router1$ ip -4 -br addr show lan
lan@if1098       UP             172.16.1.2/24
```

A third address, .9, with the priority 250. And look at `router1`: it has done everything right. It heard "250", compared it with its own 200, and politely took one step back. The shared address .1 is gone from its card. Now the street sends everything to `:21:09`, and that router has no way out.

Write down the two things that you have now, the sender .9 and the hardware address. The switch knows the socket:

```text
swin$ bridge fdb show br br0 | grep 02:00:00:00:21:09 | grep -v self
02:00:00:00:21:09 dev spare master br0
```

**First aid** is on the switch, not on the routers: this one port off. (`spare` is the name of the port here. On a real switch it is a number.)

```text
swin$ ip link set spare down
pc$ ping -c 3 -W 1 172.16.2.80 | grep loss
3 packets transmitted, 3 received, 0% packet loss, time 2005ms
pc$ tcpdump -t -n -c 2 -i eth0 vrrp
IP 172.16.1.2 > 224.0.0.18: VRRPv2, Advertisement, vrid 10, prio 200, authtype none, intvl 1s, length 20
```

`router1` waited for three missing calls, and took over again. Then go to the socket, and ask kindly. Mostly, it is somebody who wanted to help.

**Now the repair, so that it can't happen again.** The first idea is almost always this one: the routers shall listen only to each other. One rule on both:

```text
router1$ nft 'table ip street { chain in { type filter hook input priority 0; ip protocol vrrp ip saddr != { 172.16.1.2, 172.16.1.3, 172.16.2.2, 172.16.2.3 } counter drop; }; }'
(the same on router2, and the old router is plugged in again)
router1$ ip -4 -br addr show lan
lan@if1616       UP             172.16.1.2/24 172.16.1.1/24
pc$ arping -c 1 -I eth0 172.16.1.1
ARPING 172.16.1.1 from 172.16.1.20 eth0
Unicast reply from 172.16.1.1 [02:00:00:00:21:09]  2.612ms
Unicast reply from 172.16.1.1 [02:00:00:00:21:01]  3.992ms
Sent 1 probes (1 broadcast(s))
Received 2 response(s)
pc$ for i in 1 2 3 4 5 6; do ip neigh flush all; ping -c 1 -W 1 172.16.2.80 | grep loss; done
1 packets transmitted, 0 received, +1 errors, 100% packet loss, time 0ms
1 packets transmitted, 0 received, +1 errors, 100% packet loss, time 0ms
1 packets transmitted, 0 received, 100% packet loss, time 0ms
1 packets transmitted, 0 received, 100% packet loss, time 1ms
1 packets transmitted, 0 received, 100% packet loss, time 0ms
1 packets transmitted, 0 received, 100% packet loss, time 0ms
```

It looks good at first: `router1` is in charge again. But the old router *also* thinks that it is, and nobody has told the `pc` whom to believe. Two answers to one question, and in all six tries the wrong one was faster. **You have made the split brain from above with your own hands.** The routers can only decide what *they* believe. What the whole street hears is decided by the switch.

So the rule belongs there. Only behind two of its ports does a router live, and only from these two may a call for .1 come:

```bash
table bridge door {
  chain in {
    type filter hook prerouting priority 0;
    iifname { "router1", "router2" } accept
    ip protocol vrrp counter drop
    arp saddr ip 172.16.1.1 counter drop
  }
}
```

```text
swin$ nft -f door.nft
pc$ for i in 1 2 3 4 5 6; do ip neigh flush all; ping -c 1 -W 1 172.16.2.80 | grep loss; done
1 packets transmitted, 1 received, 0% packet loss, time 1ms
1 packets transmitted, 1 received, 0% packet loss, time 0ms
1 packets transmitted, 1 received, 0% packet loss, time 0ms
1 packets transmitted, 1 received, 0% packet loss, time 3ms
1 packets transmitted, 1 received, 0% packet loss, time 0ms
1 packets transmitted, 1 received, 0% packet loss, time 0ms
pc$ arping -c 1 -I eth0 172.16.1.1
ARPING 172.16.1.1 from 172.16.1.20 eth0
Unicast reply from 172.16.1.1 [02:00:00:00:21:01]  1.672ms
Sent 1 probes (1 broadcast(s))
Received 1 response(s)
swin$ nft list table bridge door | grep counter
                ip protocol vrrp counter packets 6 bytes 240 drop
                arp saddr ip 172.16.1.1 counter packets 67 bytes 1876 drop
```

The old router is still plugged in, and still shouts. Its calls end at the socket, and the counters show how many there were. Look at the second line of the counters: it isn't only the VRRP calls. The old router also says "172.16.1.1 lives here" by ARP. If you only stop one of the two, the lie comes in through the other. On a bought switch, look for an *access list* on the ports of the desks (no VRRP), and for [dynamic ARP inspection](/networking/design/attacks-and-defences/).

**"But VRRP has a password."** Many instructions show it (`auth_type PASS`). Here is what every computer in the street sees then:

```text
pc$ tcpdump -t -n -v -c 1 -i eth0 vrrp
IP (tos 0xc0, ttl 255, id 8, offset 0, flags [none], proto VRRP (112), length 40)
    172.16.1.2 > 224.0.0.18: VRRPv2, Advertisement, vrid 10, prio 200, authtype simple, intvl 1s,
    length 20, addrs: 172.16.1.1 auth "herring7"
```

`auth "herring7"`, in clear letters, every second. It helps against one thing only: that an old router with *other* settings is taken seriously by accident. Then the two routers ignore it, and you are back at two answers. The newer version of VRRP, number 3, has no password any more for this reason.

## Practise: three drawings

Put your finger on things, and follow packets. Answer first, then open.

**Drawing 1.** Every line is one cable. The two routers share an address, and each one can carry everything.

```text
   provider A              provider B
       |                       |
    router1                 router2
       |                       |
     core1 ================= core2
     |    \                  /   |
   sw-1   sw-2           sw-3   sw-4
  40 PCs  30 PCs       servers  Wi-Fi for all
```

1. Tonight `core2` is replaced. Who will call you?
2. You may lay exactly one new cable. Which one?
3. What does the thick line between the two cores do on a normal day, and what does it do if provider A fails?

**Drawing 2.** This one is a *logical* drawing. In the real cupboard, there is one switch, and the firewall is connected to it by one cable with 1 Gbit/s.

```text
                 internet
                    |
                firewall
      .1 |        .1 |        .1 |
   10.1.10.0/24  10.1.20.0/24  10.1.30.0/24
     office        servers       guests
```

1. 10.1.10.55 copies a large file from 10.1.20.8. Through which boxes and cables do the packets go?
2. Three people do this at the same time, each from another server. What does each of them get, and what is the narrow place?
3. The guests complain that they cannot reach 10.1.20.8. Is anything broken?

**Drawing 3.** Two branches, connected with the head office by tunnels. *All* their traffic goes there first.

```text
   branch A  ~~~~~ tunnel ~~~~~.
   10.2.0.0/16                  \
                                 head office ---- internet
                                / 10.1.0.0/16
   branch B  ~~~~~ tunnel ~~~~~'
   10.3.0.0/16
```

1. Somebody in A has a video call with somebody in B. How often does this call run over the head office's internet line?
2. The internet line of the head office fails. What still works for a person in branch A?
3. A new branch C is given 10.3.128.0/17. What will happen?

<details class="solution" markdown="1">
<summary>The answers</summary>

**Drawing 1.** (1) The Wi-Fi and the servers are gone. And because the servers are gone, the 70 people on `sw-1` and `sw-2` will call as well, although their own network is fine. Follow what people *need*, not only their cables. (2) From `sw-3`, the servers, to `core1`. After that, `core2` may break, and only the Wi-Fi is missing. (3) On a normal day `router1` has the shared address. So the line carries what goes between the left and the right half, such as PCs to servers, and also everything that the Wi-Fi sends to the internet. If provider A fails, and `router1` notices it because it tests its provider as above, `router2` takes the address. Then the internet traffic of the 70 PCs runs over the line instead. So it must be wide enough for either half. (Without such a test, `router1` keeps the address, and nobody gets out.)

**Drawing 2.** (1) From the server to the switch, up the *one* cable to the firewall, down the *same* cable to the switch, and to the PC. In the logical drawing you cannot see this. (2) The cable carries 1 Gbit/s in each direction, and all three copies need it up and down. So each gets a third, about 330 Mbit/s, although every machine has a cable of its own with 1 Gbit/s. (3) Probably not. Look at the firewall's rules. Guests *should* not reach the servers. "It does not work" is sometimes "it works as intended".

**Drawing 3.** (1) Twice: once in from A, and once out to B. (2) Only what is inside branch A. The other branch is gone, the head office is gone, and even the internet, although branch A's own line is perfectly fine. (3) 10.3.128.0/17 lies *inside* 10.3.0.0/16, which is branch B. The longer prefix wins, so half of B's addresses are now sent to C. If any machine in B has an address from 10.3.128.0 upwards, it disappears for everybody else.

</details>

## Build it by hand

You will write the program that answers the question from the beginning: which part hurts the most? It is about 80 lines, and it works on any network that you can write down as a list of cables. (Write two cables between the *same* two boxes as one thick cable. The program knows a cable only by its two ends, so it would break both at once.) Put the six pieces into one file in this order, and it runs. (The functions of Builds 2 to 4 belong to the class `Net`, so they are indented.) The complete program below is the same, with the lines of Build 6 inside `if __name__ == "__main__":`.

### Build 1: Who can be reached?

```python
from collections import deque


class Net:
    """Boxes and cables. `people` says how many users or servers hang directly on a box."""

    def __init__(self, cables: list[tuple[str, str, int]], people: dict[str, int], way_out: str = "internet") -> None:
        self.cables, self.people, self.way_out = cables, people, way_out     # a cable: from, to, Gbit/s

    def reach(self, start: str, broken: tuple[str, ...] = ()) -> dict[str, int]:
        """Every box that can still be reached from here, and how many cables away it is."""
        far, todo = {start: 0}, deque([start])
        while todo:
            here = todo.popleft()
            for a, b, _ in self.cables:
                if here in (a, b) and f"{a}-{b}" not in broken:
                    there = b if here == a else a
                    if there not in broken and there not in far:
                        far[there] = far[here] + 1
                        todo.append(there)
        return far
```

A [breadth-first search](/algorithms/graph/traversals-bfs-dfs/): first all neighbours, then their neighbours. `broken` may contain boxes and cables, and the search simply does not step on them.

### Build 2: Take something away

```python
    def cut_off(self, *broken: str) -> int:
        """How many people no longer get out if all of these break at the same time?"""
        alive = self.reach(self.way_out, broken)
        return sum(n for box, n in self.people.items() if box not in alive)
```

We search from the internet inwards, because "gets out" is the same as "can be reached from outside" on a cable plan. Write each part as it stands in the list: `core1-floor1`. A name that the list doesn't have, such as `floor1-core1`, breaks nothing, and the answer is a comforting 0.

### Build 3: The worst first

```python
    def worst(self) -> list[tuple[str, int]]:
        """Every single part whose failure somebody notices, the worst first."""
        parts = {x for a, b, _ in self.cables for x in (a, b, f"{a}-{b}")} - {self.way_out}
        hurt = {p: self.cut_off(p) for p in parts}
        return sorted(((p, n) for p, n in hurt.items() if n), key=lambda t: (-t[1], t[0]))
```

No clever algorithm. We break every part once and count. For a network with a thousand parts, this takes a moment, and it is easy to believe.

### Build 4: Where does it squeeze?

```python
    def squeeze(self, box: str, *broken: str) -> float:
        """What can come in from below, divided by what fits out at the top. Above 1, it can get tight."""
        far = self.reach(self.way_out, broken)
        up, down = 0, self.people.get(box, 0)                    # everybody has a cable with 1 Gbit/s
        for a, b, speed in self.cables:
            if box in (a, b) and f"{a}-{b}" not in broken:
                other = b if box == a else a
                if other in far and far[other] < far[box]:
                    up += speed
                elif other in far and far[other] > far[box]:
                    down += speed
        return down / up
```

"Up" is every cable that leads to a box closer to the exit.

### Build 5: The report for tonight

```python
def report(title: str, net: Net) -> None:
    print(f"{title}: {len(net.cables)} cables, {sum(net.people.values())} people")
    for part, n in net.worst():
        print(f"  if {part} breaks, {n} are cut off")
```

### Build 6: Use it

```python
simple = Net([("internet", "router", 1), ("router", "core", 10),
              ("core", "floor1", 10), ("core", "floor2", 10)], {"floor1": 48, "floor2": 40})
report("simple", simple)

double = Net([("internet", "router1", 1), ("internet", "router2", 1),
              ("router1", "core1", 10), ("router2", "core2", 10), ("core1", "core2", 10),
              ("core1", "floor1", 10), ("core2", "floor1", 10),
              ("core1", "floor2", 10), ("core2", "floor2", 10)], {"floor1": 48, "floor2": 40})
report("\ndouble", double)
print("  both lines in one duct, and a digger:", double.cut_off("internet-router1", "internet-router2"), "are cut off")
print("  router1 breaks during work on core2:", double.cut_off("router1", "core2"), "are cut off")

print("\nfloor1 squeezes", double.squeeze("floor1"), "to 1, and", double.squeeze("floor1", "core1-floor1"), "to 1 on one cable")

leaves, spines = [f"leaf{i}" for i in range(1, 5)], [f"spine{i}" for i in range(1, 5)]
fabric = Net([(s, leaf, 100) for leaf in leaves for s in spines], {leaf: 480 for leaf in leaves}, way_out="leaf1")
print("\nleaf-spine:", fabric.reach("leaf1"))
print("  leaf2 squeezes", fabric.squeeze("leaf2"), "to 1, and", fabric.squeeze("leaf2", "spine1"), "to 1 without spine1")
```

### Check it

```text
simple: 4 cables, 88 people
  if core breaks, 88 are cut off
  if internet-router breaks, 88 are cut off
  if router breaks, 88 are cut off
  if router-core breaks, 88 are cut off
  if core-floor1 breaks, 48 are cut off
  if floor1 breaks, 48 are cut off
  if core-floor2 breaks, 40 are cut off
  if floor2 breaks, 40 are cut off

double: 9 cables, 88 people
  if floor1 breaks, 48 are cut off
  if floor2 breaks, 40 are cut off
  both lines in one duct, and a digger: 88 are cut off
  router1 breaks during work on core2: 88 are cut off

floor1 squeezes 2.4 to 1, and 4.8 to 1 on one cable

leaf-spine: {'leaf1': 0, 'spine1': 1, 'spine2': 1, 'spine3': 1, 'spine4': 1, 'leaf2': 2, 'leaf3': 2, 'leaf4': 2}
  leaf2 squeezes 1.2 to 1, and 1.6 to 1 without spine1
```

- In the simple network, the four worst parts are all in the upper half. All 88 people hang on each of them.
- The double one has more than twice as many cables, and only the floor switches are left on the list. A second cable to each desk would solve this too, but for that price you can keep a spare switch in the cupboard.
- The digger: two lines, one duct, and 88 people. The list of single points did not show it, because we had not told the program about the duct.
- The most common real disaster is the line below that: something breaks **while** the other half is being worked on.
- In the data centre, every other leaf is exactly two cables away, whichever one you ask.
- **Break it on purpose:** in `double`, somebody has pulled floor2's second cable out and forgotten it. Delete the line `("core2", "floor2", 10)`. Everything still works, and no user notices. What does the report say now? (Two new lines: core1 and its cable to floor2, 40 people each. This is why you run such a report *after* the work, too.)

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Find all *pairs* of parts whose failure at the same time cuts off everybody. (In `double` there are 17. All of them have one part on the left and one on the right, like `core1` and `router2`. Only the two floor switches are an exception.)
2. Add ducts and power strips as named groups, and include them in `worst`. (The list, which had only the two floor switches, now begins with the duct and the power strip: 88 people each.)
3. Give each part a number of hours per year in which it is down, and calculate how long somebody on floor1 is cut off. (With 9 hours for a line, 4 for a box and half an hour for a cable: 22 hours in the simple network, and 4 in the double one. These 4 are the floor switch, all of them.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
# 1: all pairs of parts whose failure at the same time cuts off everybody
from itertools import combinations

double = Net([("internet", "router1", 1), ("internet", "router2", 1),
              ("router1", "core1", 10), ("router2", "core2", 10),
              ("core1", "core2", 10),
              ("core1", "floor1", 10), ("core2", "floor1", 10),
              ("core1", "floor2", 10), ("core2", "floor2", 10)],
             {"floor1": 48, "floor2": 40})


def parts(net: Net) -> list[str]:
    boxes = {x for a, b, _ in net.cables for x in (a, b)} - {net.way_out}
    return sorted(boxes | {f"{a}-{b}" for a, b, _ in net.cables})


def deadly_pairs(net: Net) -> list[tuple[str, str]]:
    all_people = sum(net.people.values())
    return [pair for pair in combinations(parts(net), 2)
            if net.cut_off(*pair) == all_people]


pairs = deadly_pairs(double)
print(f"\n{len(pairs)} pairs cut off everybody:")
for a, b in pairs:
    print(f"  {a} and {b}")


# 2: things that break together have a name of their own
class Shared(Net):
    groups: dict[str, list[str]] = {}

    def cut_off(self, *broken: str) -> int:
        all_broken = [p for x in broken for p in self.groups.get(x, [x])]
        return super().cut_off(*all_broken)

    def worst(self) -> list[tuple[str, int]]:
        groups = [(g, self.cut_off(g)) for g in self.groups]
        both = super().worst() + [(g, n) for g, n in groups if n]
        return sorted(both, key=lambda t: (-t[1], t[0]))


real = Shared(double.cables, double.people)
real.groups = {"duct": ["internet-router1", "internet-router2"],
               "power strip": ["core1", "core2"],
               "cupboard": ["router1", "core1"]}
print()
report("double, as it really is", real)

# 3: hours per year. Every part is down for some hours in a year.
HOURS = 365 * 24
down = {"internet": 9, "router": 4, "core": 4, "floor": 4}


def hours(part: str) -> float:
    if "-" in part:
        return 9 if part.startswith("internet") else 0.5  # a line, a cable
    return down[part.rstrip("0123456789")]


def alone(net: Net, box: str) -> float:
    """Hours per year without a way out: one part down, or two at once."""
    single = [p for p in parts(net) if box not in net.reach(net.way_out, (p,))]
    total = sum(hours(p) for p in single)
    for a, b in combinations([p for p in parts(net) if p not in single], 2):
        if box not in net.reach(net.way_out, (a, b)):
            total += hours(a) * hours(b) / HOURS
    return total


simple = Net([("internet", "router", 1), ("router", "core", 10),
              ("core", "floor1", 10), ("core", "floor2", 10)],
             {"floor1": 48, "floor2": 40})
print(f"\nfloor1 without internet: simple {alone(simple, 'floor1'):.1f} hours "
      f"a year, double {alone(double, 'floor1'):.1f}")
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
who hangs on what:
  for each box and each cable:
    take it away
    search from the exit, neighbour by neighbour
    count the people who were not found
  sort: the largest number first

where does it squeeze:
  for each box:
    down = the speeds of all cables that lead away from the exit
    up   = the speeds of all cables that lead towards it
    down / up is the oversubscription
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque


class Net:
    """Boxes and cables. `people` says how many users or servers hang directly on a box."""

    def __init__(self, cables: list[tuple[str, str, int]], people: dict[str, int], way_out: str = "internet") -> None:
        self.cables, self.people, self.way_out = cables, people, way_out     # a cable: from, to, Gbit/s

    def reach(self, start: str, broken: tuple[str, ...] = ()) -> dict[str, int]:
        """Every box that can still be reached from here, and how many cables away it is."""
        far, todo = {start: 0}, deque([start])
        while todo:
            here = todo.popleft()
            for a, b, _ in self.cables:
                if here in (a, b) and f"{a}-{b}" not in broken:
                    there = b if here == a else a
                    if there not in broken and there not in far:
                        far[there] = far[here] + 1
                        todo.append(there)
        return far


    def cut_off(self, *broken: str) -> int:
        """How many people no longer get out if all of these break at the same time?"""
        alive = self.reach(self.way_out, broken)
        return sum(n for box, n in self.people.items() if box not in alive)


    def worst(self) -> list[tuple[str, int]]:
        """Every single part whose failure somebody notices, the worst first."""
        parts = {x for a, b, _ in self.cables for x in (a, b, f"{a}-{b}")} - {self.way_out}
        hurt = {p: self.cut_off(p) for p in parts}
        return sorted(((p, n) for p, n in hurt.items() if n), key=lambda t: (-t[1], t[0]))


    def squeeze(self, box: str, *broken: str) -> float:
        """What can come in from below, divided by what fits out at the top. Above 1, it can get tight."""
        far = self.reach(self.way_out, broken)
        up, down = 0, self.people.get(box, 0)                    # everybody has a cable with 1 Gbit/s
        for a, b, speed in self.cables:
            if box in (a, b) and f"{a}-{b}" not in broken:
                other = b if box == a else a
                if other in far and far[other] < far[box]:
                    up += speed
                elif other in far and far[other] > far[box]:
                    down += speed
        return down / up


def report(title: str, net: Net) -> None:
    print(f"{title}: {len(net.cables)} cables, {sum(net.people.values())} people")
    for part, n in net.worst():
        print(f"  if {part} breaks, {n} are cut off")


if __name__ == "__main__":
    simple = Net([("internet", "router", 1), ("router", "core", 10),
                  ("core", "floor1", 10), ("core", "floor2", 10)], {"floor1": 48, "floor2": 40})
    report("simple", simple)

    double = Net([("internet", "router1", 1), ("internet", "router2", 1),
                  ("router1", "core1", 10), ("router2", "core2", 10), ("core1", "core2", 10),
                  ("core1", "floor1", 10), ("core2", "floor1", 10),
                  ("core1", "floor2", 10), ("core2", "floor2", 10)], {"floor1": 48, "floor2": 40})
    report("\ndouble", double)
    print("  both lines in one duct, and a digger:", double.cut_off("internet-router1", "internet-router2"), "are cut off")
    print("  router1 breaks during work on core2:", double.cut_off("router1", "core2"), "are cut off")

    print("\nfloor1 squeezes", double.squeeze("floor1"), "to 1, and", double.squeeze("floor1", "core1-floor1"), "to 1 on one cable")

    leaves, spines = [f"leaf{i}" for i in range(1, 5)], [f"spine{i}" for i in range(1, 5)]
    fabric = Net([(s, leaf, 100) for leaf in leaves for s in spines], {leaf: 480 for leaf in leaves}, way_out="leaf1")
    print("\nleaf-spine:", fabric.reach("leaf1"))
    print("  leaf2 squeezes", fabric.squeeze("leaf2"), "to 1, and", fabric.squeeze("leaf2", "spine1"), "to 1 without spine1")
```

</div>
</div>

## When it breaks

First find out the *shape* of the failure: who is affected, and what do they have in common?

| Who is affected? | Look at |
| --- | --- |
| One person | Their cable, their port, their computer. Swap the cable first, then the port |
| One desk island or one floor | The access switch and its uplinks |
| One VLAN on all floors | Its router address, its DHCP server, the trunks |
| Everybody, but only to the internet | Router, line, provider, DNS |
| Everybody, and also internally | The core, or a loop: all lights blink wildly |
| Two places, only to each other | The tunnel or the line between them |
| Nobody, but it is slow | One half of a pair is gone. Look for the first failure |
| All for a few seconds, now and then | Something is switching back and forth: VRRP, spanning tree, a loose cable |
| Everybody in one network, and both routers are healthy | [A third voice](#a-third-voice-find-it-shut-it-out-prove-it): `tcpdump vrrp` shows a sender that you don't know. Or a [second DHCP server](/networking/services/dhcp/) |

Two special cases of redundancy:

- **Both routers think they are in charge** (split brain). Each of them no longer hears the other. `arping` gets two answers to one question. Look at the firewall on both, and at the switches between them.
- **The answer takes another way.** Out through router 1 and back through router 2. For routers this is fine. A firewall that has never seen the question throws the answer away. This is called **asymmetric routing**. `traceroute` from *both* ends shows it. The repair: both directions through the same box, or firewalls that tell each other what they have seen. For the first, look at who decides each direction. If the two sides share an address each, tie them together, so that they move only together (keepalived calls this a sync group). If a routing program decides, give the way back the same cost as the way there ([OSPF](/networking/ip/ospf/) shows how costs work).

## The paper behind this

{% include paper.html id="al-fares-2008" %}

## Check yourself

<details class="check">
<summary>In the log of your first router stands: <code>Master received advert from 172.16.1.9 with higher priority 250, ours 200</code>. Your two routers are .2 and .3. What has happened, and what do you do first?</summary>
<p>A third device in this street says that it is in charge, and your router has stepped back for it. First find its hardware address (<code>ip neigh</code> on any computer there, for the shared address), then its port on the switch, and switch this port off. A rule on the routers alone would only give you two in charge.</p>
</details>

<details class="check">
<summary>An office has two internet lines from two providers, two routers with VRRP and one switch in the middle. What would you buy next?</summary>
<p>A second switch for the middle. Everything passes through the one, so two routers and two lines do not help if it breaks. After that, ask whether the two lines run through the same duct.</p>
</details>

<details class="check">
<summary>A rack has 40 servers with 25 Gbit/s each and 4 uplinks with 100 Gbit/s each. What is the oversubscription, and what is it with one broken uplink?</summary>
<p>40 × 25 = 1,000 to 400, so 2.5 to 1. With three uplinks it is 1,000 to 300, about 3.3 to 1.</p>
</details>

<details class="check">
<summary>A computer loses the internet for four seconds, once. Afterwards <code>ip neigh</code> shows another hardware address for the default router. What has happened, and what do you do?</summary>
<p>The second router has taken over the shared address. So the first one has failed or was not heard. The network works, but without a spare. Find out what is wrong with the first router today, not after the second one has failed too.</p>
</details>

<details class="check">
<summary>You get a drawing in which all 200 computers hang on one line labelled "LAN". Is that a star, a ring or something else?</summary>
<p>You cannot say. It is a logical drawing: it says that they are all in one network. For the question "what if this breaks", you need the physical one, or you go and look.</p>
</details>
