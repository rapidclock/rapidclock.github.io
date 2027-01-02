---
title: "VLANs, Trunks and Bonding"
description: Turn one switch into several separate networks, carry them all over one cable, and join several cables into one. Read a tag in a real recording and find the port that is in the wrong network.
level: Intermediate
time: 35 min
prereqs:
  - /networking/link/switching/
next:
  - /networking/link/arp/
  - /networking/ip/addresses-and-subnets/
---

## The problem

An office has staff, guests, and forty security cameras. Guests should not be able to reach the staff's computers. The cameras should not be able to reach anything. The simplest way is three networks: three sets of switches, three sets of cables. On every floor.

Nobody will pay for that. You have one switch per floor with 48 ports, and the people of all three groups sit mixed in the same rooms. **How do you get three separate networks out of one set of boxes?**

And a second question, about the same cables. The server has a 1 Gbit/s connection that is full, and a second, identical cable that [spanning tree](/networking/link/switching/) keeps blocked. **How do you use both?**

## Building the idea

### Step 1: Colour the ports

A switch decides which ports a frame may leave on. So give each port a number, and add one rule: **a frame may only leave on ports with the same number as the port it came in on.**

The groups are called **VLANs**, virtual local area networks. Port 1 is in VLAN 10 (staff), port 2 in VLAN 20 (guests). A broadcast from port 1 goes to all the other ports in VLAN 10 and to no one else. The switch even keeps a separate address table for each.

To the devices, it is exactly as if there were two switches with no cable between them. They cannot reach each other, and they do not know that the other exists. A guest who asks "who has 10.0.10.11?" gets silence.

### Step 2: One cable for all of them

Now a second floor, with a second switch. Staff and guests on both floors. Do you need one cable between the switches for each VLAN? With three groups that is annoying, with forty it is hopeless.

Use one cable. But then a frame arrives at the other switch, and which VLAN is it from? The frame does not say. So the sending switch writes it in.

It puts four bytes into the Ethernet header, between the source address and the type. This is the **VLAN tag**, defined in a standard called **802.1Q**: two bytes, `81 00`, that mean "a tag follows", and two bytes with the number. There are 12 bits for the number, which gives 4,094 usable VLANs.

A port that carries tagged frames for several VLANs is a **trunk**. A port for an ordinary device is an **access port**: frames go in and out without a tag, and the switch adds and removes it. The laptop never learns that VLANs exist.

Many switches let one VLAN cross a trunk **without** a tag. It is called the **native VLAN** of that trunk, and on most products it is VLAN 1 until somebody changes it. Both ends have to name the same number. If one end says 1 and the other says 10, frames go in on one side as VLAN 1 and come out on the other as VLAN 10, and two networks that were meant to be separate are joined. The trunks on this page carry no untagged frames at all, which is the safest choice.

### Step 3: Getting from one to another

Staff need the printer, which is in VLAN 30. How does a frame get from VLAN 10 to VLAN 30?

It does not. That was the point. **VLANs are separate networks, and the way between networks is a router.** Each VLAN gets its own range of IP addresses, and the router has an address in each.

The router does not need one cable per VLAN either. It takes a trunk, and creates one virtual card for each number: `eth0.10`, `eth0.20`. A packet from staff to the printer goes up the cable with tag 10, through the routing table, and back down the same cable with tag 30. People call this a router on a stick.

Here is why this is worth the trouble: everything between the groups now passes through one place, and that place can have rules. "Staff may print. Guests may not. Cameras may talk to the recorder and to nothing else."

Which VLANs does a company need, and who may cross from one into another? That is a question about people and not about cables, and it has [a page of its own](/networking/design/who-may-talk-to-whom/).

### Step 4: Two cables that act as one

Now the second question. Spanning tree blocks the second cable, because two paths between switches make a loop. The way out is to make both ends treat the two cables as a single one. A frame that comes in on one half is never sent out on the other half, and the loop is gone.

This has many names: **bonding** on Linux, link aggregation or LAG in general, port channel or team in products. The two ends check with each other that they agree, using a small protocol called **LACP**. Without it, one end may believe in the bond and the other may not, and then half of the traffic disappears.

### Step 5: Why one download does not get faster

So with two 1 Gbit/s cables you have 2 Gbit/s? Together, yes. For one download, no.

Suppose the server sent packet 1 on the left cable, packet 2 on the right, and so on. The cables are never equally busy, so packets would overtake each other. TCP takes that for loss and slows down. So the sender does something else. It calculates a number from the addresses and ports of the packet, a **hash**, and lets the number choose the cable. All packets of a connection have the same addresses and ports, so they all take the same cable, in order.

With 1,000 connections that is close to even: 520 and 480 in the program below. With a single large backup, all of it goes over one cable and the other stays empty. **A bond makes a network wider for many, not faster for one.** What it gives you every day is that a cable can break and nobody notices.

## What people get wrong

- **"A VLAN is a kind of encryption."** Nothing is hidden. Whoever can record on the trunk sees all of them.
- **"The device has to support VLANs."** Only if it is connected to a trunk. On an access port, it sees nothing unusual.
- **"VLAN 10 must have the addresses 10.0.10.x."** The number and the addresses have nothing to do with each other. People match them so that their heads do not explode.
- **"Two machines on the same switch can always reach each other."** Not in different VLANs. The nearest box on the desk may be ten hops away.
- **"Two cables of 1 Gbit/s make one of 2."** They make two of 1.

## Try it yourself

{% include viz.html type="net-scene" group="vlan" title="One set of cables, several networks" %}

1. Play **Same VLAN, across the trunk**. Watch the tag appear at the first switch and disappear at the second.
2. Play **From one VLAN to another**. The packet crosses the same cable twice, with different tags.
3. Play **Two cables as one**, and see which download gets a whole cable. Then the cable breaks.

## See it for real

The office in the lab has no VLANs, so the lab builds a small network beside it: `pc1` and `pc3` in VLAN 10, `pc2` in VLAN 20, all on the switch `swv`, and a router `rtr` on a trunk.

```text
$ sudo ./netlab.sh extra vlans
A switch swv with pc1 (10.0.10.11) and pc3 (10.0.10.13) in VLAN 10, pc2 (10.0.20.12)
in VLAN 20, and the router rtr on a trunk. Try: run swv bridge vlan show
```

The switch's ports:

```text
swv$ bridge vlan show
port              vlan-id
port1             10 PVID Egress Untagged
port2             20 PVID Egress Untagged
port3             10 PVID Egress Untagged
port4             10
                  20
```

(The lab made this switch with the word `vlan_filtering 1`. More about this word below, because everything depends on it.)

`port4` is the trunk: two numbers, and none is `Untagged`. `PVID` marks the VLAN that untagged frames are put into, and `Egress Untagged` says that frames leave without a tag. A port with one number and both words is an access port.

The router has one cable and three interfaces:

```text
rtr$ ip -br addr
lo               UNKNOWN        127.0.0.1/8 ::1/128
eth0.10@eth0     UP             10.0.10.1/24 fe80::ff:fe00:1/64
eth0.20@eth0     UP             10.0.20.1/24 fe80::ff:fe00:1/64
eth0@if150       UP             fe80::ff:fe00:1/64
```

pc1 reaches pc2 only through it. Two hops, although both are plugged into the same switch:

```text
pc1$ traceroute -n -q 1 10.0.20.12
traceroute to 10.0.20.12 (10.0.20.12), 30 hops max, 60 byte packets
 1  10.0.10.1  5.921 ms
 2  10.0.20.12  2.795 ms
```

And this is that cable while one ping crosses it. Start the recording on `rtr`, then run `ping -c 1 10.0.20.12` on `pc1`:

```text
rtr$ tcpdump -t -e -n -i eth0 icmp
02:00:00:00:00:11 > 02:00:00:00:00:01, ethertype 802.1Q (0x8100), length 102: vlan 10, p 0, ethertype IPv4 (0x0800), 10.0.10.11 > 10.0.20.12: ICMP echo request, id 2604, seq 1, length 64
02:00:00:00:00:01 > 02:00:00:00:00:12, ethertype 802.1Q (0x8100), length 102: vlan 20, p 0, ethertype IPv4 (0x0800), 10.0.10.11 > 10.0.20.12: ICMP echo request, id 2604, seq 1, length 64
02:00:00:00:00:12 > 02:00:00:00:00:01, ethertype 802.1Q (0x8100), length 102: vlan 20, p 0, ethertype IPv4 (0x0800), 10.0.20.12 > 10.0.10.11: ICMP echo reply, id 2604, seq 1, length 64
02:00:00:00:00:01 > 02:00:00:00:00:11, ethertype 802.1Q (0x8100), length 102: vlan 10, p 0, ethertype IPv4 (0x0800), 10.0.20.12 > 10.0.10.11: ICMP echo reply, id 2604, seq 1, length 64
```

The first two lines are the same packet, once up and once down, and the last two are the answer. `ethertype 802.1Q (0x8100)` is the mark of the tag. For the question it says `vlan 10` on the way to the router and `vlan 20` on the way back, and for the answer the other way round. The length is 102 instead of 98, because of the four bytes.

### Change it yourself

Reading a switch is half of the work. Here is the other half: four changes that people who run networks make again and again, with the proof for each.

**Move a device to another VLAN.** pc3 is to become a guest. Take its port out of VLAN 10 and put it into VLAN 20:

```text
swv$ bridge vlan del dev port3 vid 10
swv$ bridge vlan add dev port3 vid 20 pvid untagged
swv$ bridge vlan show
port              vlan-id
port1             10 PVID Egress Untagged
port2             20 PVID Egress Untagged
port3             20 PVID Egress Untagged
port4             10
                  20
```

The switch is right now, and pc3 is cut off:

```text
pc3$ ping -c 2 -W 1 10.0.10.11
PING 10.0.10.11 (10.0.10.11) 56(84) bytes of data.

--- 10.0.10.11 ping statistics ---
2 packets transmitted, 0 received, 100% packet loss, time 1069ms
```

Its address still belongs to the staff network, and its router, 10.0.10.1, is on the other side of the wall now. A device that moves to another VLAN needs an address from that VLAN's range. With [DHCP](/networking/services/dhcp/) that happens by itself. Here you do it by hand:

```text
pc3$ ip addr flush dev eth0
pc3$ ip addr add 10.0.20.13/24 dev eth0
pc3$ ip route add default via 10.0.20.1
pc3$ ping -c 1 10.0.20.12
64 bytes from 10.0.20.12: icmp_seq=1 ttl=64 time=0.948 ms
pc3$ ping -c 1 10.0.10.11
64 bytes from 10.0.10.11: icmp_seq=1 ttl=63 time=1.70 ms
```

(Only the line with the answer is shown.) pc2 is a neighbour now, `ttl=64`. pc1 is reached through the router, `ttl=63`. That is the proof: the same two machines, and the hop count has changed places.

**Add a VLAN.** Printers are to get VLAN 30. A new VLAN has to be allowed on every trunk on its way, and the router needs an interface and an address in it:

```text
swv$ bridge vlan add dev port4 vid 30
rtr$ ip link add link eth0 name eth0.30 type vlan id 30
rtr$ ip addr add 10.0.30.1/24 dev eth0.30
rtr$ ip link set eth0.30 up
swv$ bridge vlan show dev port4
port              vlan-id
port4             10
                  20
                  30
```

Forget the first line, and you have the most common VLAN fault there is: the VLAN works on one switch and ends at the trunk. The table under "When it breaks" has it.

**The same VLAN, and still apart.** Sometimes a VLAN is not enough. All guests of a hotel are in one VLAN, and the rules of the router keep them away from the office. But between two guests, there is no router. They are neighbours, and one of them can try every door of the other's laptop. The same is true for fifty cameras, of which one has been broken into. They all have to reach the router, and none of them has to reach another one.

A switch can do that without a VLAN for each device. You mark ports as *isolated*. An isolated port exchanges frames with every port that is not isolated, and with no other isolated one. Undo the last changes with `sudo ./netlab.sh fix` and `sudo ./netlab.sh extra vlans`, and mark the ports of pc1 and pc3, which are both in VLAN 10:

```text
pc1$ ping -c 1 -W 1 10.0.10.13
64 bytes from 10.0.10.13: icmp_seq=1 ttl=64 time=1.62 ms
swv$ bridge link set dev port1 isolated on; bridge link set dev port3 isolated on
swv$ bridge -d link show dev port1 | grep -o 'isolated [a-z]*'
isolated on
pc1$ ping -c 1 -W 1 10.0.10.13
1 packets transmitted, 0 received, 100% packet loss, time 1ms
pc1$ ping -c 1 -W 1 10.0.10.1
64 bytes from 10.0.10.1: icmp_seq=1 ttl=64 time=0.744 ms
```

The router still answers, and the neighbour doesn't. (The port to the router must not be isolated, or nobody gets anywhere.) On bought switches, look for *protected port*, *port isolation* or *private VLAN*. On an access point it is called *client isolation*, and [the Wi-Fi page](/networking/link/wifi/) shows it.

**One word that decides everything.** A Linux bridge only looks at the numbers if you have told it to. The switch of the lab's *office*, `sw1`, doesn't. Put `desk` into another VLAN there, and look at the table. It is perfect:

```text
sw1$ bridge vlan del dev desk vid 1; bridge vlan add dev desk vid 20 pvid untagged; bridge vlan show dev desk; bridge vlan show dev laptop
port              vlan-id
desk              20 PVID Egress Untagged
port              vlan-id
laptop            1 PVID Egress Untagged
laptop$ ping -c 1 192.168.10.30
64 bytes from 192.168.10.30: icmp_seq=1 ttl=64 time=4.97 ms
```

VLAN 1 and VLAN 20, and the ping goes straight through. Nothing is separated. The switch accepts the numbers, shows them, and ignores them:

```text
sw1$ ip -d link show br0 | grep -o 'vlan_filtering [01]'
vlan_filtering 0
sw1$ ip link set br0 type bridge vlan_filtering 1
laptop$ ping -c 1 -W 1 192.168.10.30
1 packets transmitted, 0 received, 100% packet loss, time 0ms
```

Now there is a wall. That is why you never prove a VLAN with the table. Prove it with a ping that **must fail**.

**The two ends of a trunk disagree.** Remember the native VLAN from Step 2, the one that travels without a tag. Make VLAN 10 the native one, but only on the switch's end:

```text
swv$ bridge vlan add dev port4 vid 10 pvid untagged
swv$ bridge vlan show dev port4
port              vlan-id
port4             10 PVID Egress Untagged
                  20
rtr$ ip neigh flush dev eth0.10
pc1$ ping -c 2 -W 1 10.0.10.1
2 packets transmitted, 0 received, 100% packet loss, time 1033ms
pc2$ ping -c 1 -W 1 10.0.20.1
64 bytes from 10.0.20.1: icmp_seq=1 ttl=64 time=0.963 ms
```

(The second line makes the router forget where pc1 is. Without it, the ping goes on working for up to a minute, until the router's note is too old. That is what makes this fault so confusing in real life: it begins some time after the change.)

VLAN 20 works, VLAN 10 is dead, and both numbers are on the trunk. The recording on the router's cable shows why. The router wants to answer and asks where pc1 is. It writes the tag. pc1 answers at once, and the switch sends this answer out *without* a tag:

```text
rtr$ tcpdump -t -e -n -i eth0 arp
02:00:00:00:00:01 > ff:ff:ff:ff:ff:ff, ethertype 802.1Q (0x8100), length 46: vlan 10, p 0, ethertype ARP (0x0806), Request who-has 10.0.10.11 tell 10.0.10.1, length 28
02:00:00:00:00:11 > 02:00:00:00:00:01, ethertype ARP (0x0806), length 42: Reply 10.0.10.11 is-at 02:00:00:00:00:11, length 28
```

The router waits for the answer on `eth0.10`, and it arrives on `eth0`. So it asks again, second after second. Two languages on one cable. The repair makes both ends equal: `bridge vlan add dev port4 vid 10`, without the last two words. In a building, where the other end is a second switch with another native number, those frames don't just disappear. They come out in the *wrong VLAN*.

**Undo it.** `bridge vlan del dev port4 vid 30` takes the VLAN off the trunk, and `ip link del eth0.30` removes the router's interface. `sudo ./netlab.sh fix` puts everything back, the office too.

### Which port is it? Find it, repair it, prove it

So far you have repaired what you had broken yourself. Now something is hidden. Save this as `hide-vlan.sh` next to `netlab.sh`, and run it with `bash hide-vlan.sh`. It builds the small network, hides one of five faults, and prints four pings. In a healthy network, all four say `yes`:

```bash
lab="sudo ./netlab.sh"; sw() { $lab run swv bridge vlan "$@"; }
$lab fix > /dev/null 2>&1; $lab extra vlans > /dev/null 2>&1
case $((RANDOM % 5)) in
0) sw del dev port3 vid 10; sw add dev port3 vid 20 pvid untagged ;;
1) sw del dev port4 vid 20 ;;
2) $lab run pc3 ip addr del 10.0.10.13/24 dev eth0
   $lab run pc3 ip addr add 10.0.20.13/24 dev eth0 ;;
3) $lab run swv ip link set port1 down ;;
4) sw add dev port4 vid 10 pvid untagged ;;
esac > /dev/null 2>&1
reach() {
  $lab run "$1" ping -c 1 -W 1 "$2" > /dev/null 2>&1 && r=yes || r=NO
  echo "  $1 reaches $2 ($3): $r"
}
reach pc1 10.0.10.13 pc3
reach pc1 10.0.10.1 'its router'
reach pc2 10.0.20.1 'its router'
reach pc1 10.0.20.12 pc2
```

1. Say from the four lines alone which cable or port you suspect.
2. Confirm it with **one** command: `bridge vlan show` or `bridge link` on `swv`, or `ip -br addr` on a machine.
3. Repair it, and run the four pings again by hand.

<details class="solution" markdown="1">
<summary>The five faults, and what gives them away</summary>

**Only `pc3` can't be reached.** Its port, or its address. There are two faults with this picture, and both put pc3 into the wrong network, once on the switch and once on the machine. Compare the two:

```text
swv$ bridge vlan show dev port3
port3             20 PVID Egress Untagged
pc3$ ip -br addr show eth0
eth0@if59        UP             10.0.10.13/24
```

Here the machine says "10" and the switch says "20". The port is wrong:

```bash
sudo ./netlab.sh run swv bridge vlan del dev port3 vid 20
sudo ./netlab.sh run swv bridge vlan add dev port3 vid 10 pvid untagged
```

In the other fault, the port is right (10), and the machine has 10.0.**20**.13. Then change the machine: `ip addr del 10.0.20.13/24 dev eth0`, `ip addr add 10.0.10.13/24 dev eth0`, and its default route, which was lost with the address: `ip route add default via 10.0.10.1`. The four pings do not notice if you forget this route, because pc3 is only asked by a neighbour. So prove this repair with a fifth one, which has to pass the router: `pc3$ ping -c 1 10.0.20.12`.

**`pc2` doesn't reach its router, and VLAN 10 is fine.** One VLAN ends at the trunk. `bridge vlan show dev port4` lists only the 10.

```bash
sudo ./netlab.sh run swv bridge vlan add dev port4 vid 20
```

**`pc1` reaches nobody, and `pc2` is fine.** Everything that fails begins at pc1. In `bridge link`, the line of `port1` is missing the word `UP`: somebody has switched the port off.

```bash
sudo ./netlab.sh run swv ip link set port1 up
```

**`pc1` reaches `pc3` and not its router, and VLAN 20 is fine.** So VLAN 10 works on the switch and not on the trunk. But the 10 is on the trunk! Look at the words behind it: `PVID Egress Untagged`. This is the native VLAN from above, on one end only.

```bash
sudo ./netlab.sh run swv bridge vlan add dev port4 vid 10
```

</details>

### Check every socket, once a year

Every fault up to now had a complaint: somebody couldn't work. The dangerous ones have none. A port that carries one VLAN too many disturbs nobody. A socket in the corridor that is on, and that nobody uses, disturbs nobody. A trunk to an old switch that still carries the VLAN of the servers disturbs nobody, until somebody plugs something in.

So you have to go and look. The question is not "does it work?". It is: **what could somebody reach from this socket, if they wanted to?** Spoil the small network first, so that there is something to find:

```bash
sudo ./netlab.sh fix; sudo ./netlab.sh extra vlans
sudo ./netlab.sh run swv bridge vlan add dev port1 vid 20
sudo ./netlab.sh run swv bridge vlan add dev port4 vid 30
sudo ./netlab.sh run swv bridge vlan add dev port4 vid 99
sudo ./netlab.sh run swv ip link add name port5 type dummy
sudo ./netlab.sh run swv ip link set port5 master br0 up
```

The four pings from above all say `yes`. And the table says this:

```text
swv$ bridge vlan show
port              vlan-id
port1             10 PVID Egress Untagged
                  20
port2             20 PVID Egress Untagged
port3             10 PVID Egress Untagged
port4             10
                  20
                  30
                  99
port5             1 PVID Egress Untagged
```

Read it line by line, and ask of each line: what is behind this port, and what does it need?

- **`port1`** is a desk in VLAN 10. But it also has the number 20, with a tag. A normal computer doesn't notice. Somebody at this desk who gives their network card a second interface with the tag 20 stands in the other network:

  ```text
  pc1$ ip link add link eth0 name eth0.20 type vlan id 20; ip addr add 10.0.20.99/24 dev eth0.20; ip link set eth0.20 up
  pc1$ ping -c 1 -W 1 10.0.20.12 | grep -E "ttl|loss"
  64 bytes from 10.0.20.12: icmp_seq=1 ttl=64 time=7.98 ms
  1 packets transmitted, 1 received, 0% packet loss, time 1ms
  ```

  An answer from `pc2`, which is in the other VLAN, and no router and no firewall was asked. Both commands are [from this very page](#change-it-yourself), and need no secret. This line usually has an innocent history: there was a telephone or an access point at this socket once.
- **`port4`** is the trunk to the router. The router has interfaces for 10 and 20. What are 30 and 99 for? Perhaps somebody wrote `all` once, because it was quick. Each number that nobody needs is a way that nobody watches.
- **`port5`** has no plan at all. It is on, and it is in VLAN 1, where a new port of nearly every switch begins. So whoever finds this socket is in the same network as the switches themselves, if you never moved them.

With five ports, you see this. With 200, you don't. So let a program compare the switch with your plan. The plan is a file with one line for each port. This is `wanted-ports.txt`:

```text
port1 access 10
port2 access 20
port3 access 10
port4 trunk 10,20
port5 off
```

And this is `audit.sh`. It needs `jq`, and it changes nothing:

```bash
# audit.sh: compare every port of the switch with the plan
for port in $(ip -o link show master br0 | awk -F '[ :@]+' '{ print $2 }'); do
  read -r _ kind want < <(grep "^$port " wanted-ports.txt)
  ip link show "$port" | grep -q '[<,]UP[,>]' && state=on || state=off
  vlans=$(bridge -j vlan show dev "$port" | jq -c '.[0].vlans // []')
  has=$(echo "$vlans" | jq -r 'map(if .vlanEnd then "\(.vlan)-\(.vlanEnd)" else "\(.vlan)" end) | join(",")')
  own=$(echo "$vlans" | jq -r 'map(select(.flags // [] | index("PVID")) | .vlan) | join(",")')
  case $kind in
    "")     echo "$port: is not in the plan. It is $state, in VLAN $has" ;;
    off)    [ $state = off ] || echo "$port: should be off, and is on (VLAN $has)" ;;
    access) [ "$has" = "$want" ] || echo "$port: should be in VLAN $want only, and has $has"
            [ "$own" = "$want" ] || echo "$port: a normal computer lands in VLAN ${own:-none}, not in $want" ;;
    trunk)  [ "$has" = "$want" ] || echo "$port: should carry $want, and carries $has"
            [ -z "$own" ] || echo "$port: carries VLAN $own without a tag" ;;
  esac
done
```

It goes through the ports of the *switch* and not through the lines of the plan. Otherwise you would never hear of a port that is missing in the plan, and that is the most interesting kind. `has` is every VLAN of the port, and `own` is the one in which a computer without tags lands (`PVID`). A trunk should have none, because that would be a native VLAN. A port counts as on when somebody has switched it on, even if no cable is in it. An empty socket that is waiting for somebody is what you are looking for.

Put both beside `netlab.sh`, and run it on the switch:

```text
swv$ bash audit.sh
port5: should be off, and is on (VLAN 1)
port1: should be in VLAN 10 only, and has 10,20
port4: should carry 10,20, and carries 10,20,30,99
```

Three findings, and all three are repaired with commands that you know. An unused port is switched **off**, and not only moved:

```text
swv$ bridge vlan del dev port1 vid 20
swv$ bridge vlan del dev port4 vid 30; bridge vlan del dev port4 vid 99
swv$ ip link set port5 down
swv$ bash audit.sh && echo done
done
```

No line, so every port is as planned. But does the program see the other faults, too? Test it, like every alarm. Make a port that is not in the plan, and leave `port3` its VLAN 10 only *with* a tag, so that the computer behind it is dead:

```text
swv$ ip link add name port6 type dummy; ip link set port6 master br0 up; bridge vlan add dev port3 vid 10
swv$ bash audit.sh
port6: is not in the plan. It is on, in VLAN 1
port3: a normal computer lands in VLAN none, not in 10
```

It finds both. Put it back by hand:

```text
swv$ ip link del port6; bridge vlan add dev port3 vid 10 pvid untagged; bash audit.sh && echo done
done
```

Now prove both halves. The way into the other network is closed, and nobody has lost anything:

```text
pc1$ ping -c 1 -W 1 10.0.20.12 | grep -E "ttl|loss"
1 packets transmitted, 0 received, 100% packet loss, time 0ms
pc1$ ping -c 1 -W 1 10.0.10.13 | grep -E "ttl|loss"
64 bytes from 10.0.10.13: icmp_seq=1 ttl=64 time=6.60 ms
1 packets transmitted, 1 received, 0% packet loss, time 0ms
pc2$ ping -c 1 -W 1 10.0.20.1 | grep -E "ttl|loss"
64 bytes from 10.0.20.1: icmp_seq=1 ttl=64 time=1.25 ms
1 packets transmitted, 1 received, 0% packet loss, time 0ms
```

**On a bought switch**, you get the same three lists with `show vlan brief` (which port is in which VLAN), `show interfaces trunk` (what each trunk carries) and `show interfaces status` (which ports are connected; look for the ones that have been `notconnect` for months). Save the output with a date, and compare it with last year's.

**What to be careful with.** Switch a port off only when you know that it is unused. "Nothing connected" on a Sunday can be a computer that is switched off at the weekend. Look at the counters over some weeks, or ask, and write the date on the plan. And say in the plan *why* a port has more than it seems to need: a telephone with a computer behind it really does need two VLANs. An exception without a reason will be removed by the next person who runs `audit.sh`.

### So that it is still there tomorrow

What you type with `ip` and `bridge` is gone after a restart. On a bought switch, save your changes (`copy running-config startup-config`, or the button "Save"). On a Linux machine, they go into a file. On Ubuntu that is [netplan](/networking/tools/nmcli/), with a file such as `/etc/netplan/60-bond.yaml`, and this is a server with two cables that act as one, and with a VLAN on top of them:

```yaml
network:
  version: 2
  ethernets:
    eth0: {}
    eth1: {}
  bonds:
    bond0:
      interfaces: [eth0, eth1]
      addresses: [10.0.40.1/24]
      parameters:
        mode: 802.3ad
        lacp-rate: fast
        transmit-hash-policy: layer3+4
        mii-monitor-interval: 100
  vlans:
    bond0.30:
      id: 30
      link: bond0
      addresses: [10.0.30.1/24]
```

`sudo netplan try` tests such a file and takes the change back by itself if you lose the connection. But not with this one. A bond with `parameters:` makes it refuse:

```text
$ sudo netplan try
bond0: reverting custom parameters for bridges and bonds is not supported

Please carefully review the configuration and use 'netplan apply' directly.
```

`netplan apply` has no way back. So make your own rope first: a timer that puts the old file back after three minutes (it may take a minute longer), whatever happens to your connection.

```bash
sudo cp /etc/netplan/60-bond.yaml /root/60-bond.old
# now write the new file, and then:
sudo systemd-run --unit=rope --on-active=3min \
    bash -c 'cp /root/60-bond.old /etc/netplan/60-bond.yaml; netplan apply'
sudo netplan apply
# from a second window: can you still log in? Then cut the rope.
sudo systemctl stop rope.timer
```

(If there was no such file before, let the timer delete the new one, with `rm` in place of `cp`. The next section shows what a bond is. The numbers on the ports of a Linux *switch* can't be said in netplan. For these, use the files of `systemd-networkd`, or a small script that runs at the start.)

### Two cables that act as one

The second small network is two machines, `b1` and `b2`, with two cables between them:

```text
$ sudo ./netlab.sh extra bond
b1 (10.0.40.1) and b2 (10.0.40.2), joined by two cables that act as one.
Try: run b1 cat /proc/net/bonding/bond0
```

This is how the lab made the bond on each of the two. The bond is a new interface, the two cables are handed to it, and the address belongs to the bond and no longer to a cable:

```bash
ip link add bond0 type bond mode 802.3ad lacp_rate fast xmit_hash_policy layer3+4 miimon 100
ip link set eth0 master bond0
ip link set eth1 master bond0
ip link set bond0 up
ip address add 10.0.40.1/24 dev bond0
```

`802.3ad` is the mode with LACP, `layer3+4` lets addresses **and** ports choose the cable, and `miimon 100` looks at each cable ten times a second. Linux describes the result like this. The part about the second cable, and the details of LACP, are left out:

```text
b1$ cat /proc/net/bonding/bond0
Ethernet Channel Bonding Driver: v6.8.0-163-generic

Bonding Mode: IEEE 802.3ad Dynamic link aggregation
Transmit Hash Policy: layer3+4 (1)
MII Status: up
MII Polling Interval (ms): 100
Up Delay (ms): 0
Down Delay (ms): 0
Peer Notification Delay (ms): 0

802.3ad info
LACP active: on
LACP rate: fast
Min links: 0
Aggregator selection policy (ad_select): stable
System priority: 65535
System MAC address: 02:00:00:00:30:11
Active Aggregator Info:
	Aggregator ID: 1
	Number of ports: 2
	Actor Key: 15
	Partner Key: 15
	Partner Mac Address: 02:00:00:00:30:21

Slave Interface: eth0
MII Status: up
Speed: 10000 Mbps
Duplex: full
Link Failure Count: 0
Permanent HW addr: 02:00:00:00:30:11
Slave queue ID: 0
Aggregator ID: 1
```

Check three things: the mode, `MII Status: up` for each cable, and that `Number of ports` is as many as you plugged in.

**One download, and eight.** Start a server on b2 (`iperf3 -s -D`), send one stream from b1 for three seconds (`iperf3 -c 10.0.40.2 -t 3`), and look at how many bytes left on each cable. It is the first number in the last line of `ip -s link show`:

```text
b1$ ip -s link show eth0
          1852      17      0       0       0       0
b1$ ip -s link show eth1
     260992775    5088      0       0       0       0
```

The whole download took `eth1`, and `eth0` carried 17 small frames of housekeeping, LACP among them. Now eight streams at once, `iperf3 -c 10.0.40.2 -t 3 -P 8`:

```text
b1$ ip -s link show eth0
     486860776   10700      0       0       0       0
b1$ ip -s link show eth1
     547147812   11395      0       0       0       0
```

`eth0` has 487 million bytes more than before, and `eth1` 286 million. Eight connections were spread over two cables, not evenly, and each one stayed on its cable. That is Step 5 in real counters.

**A cable breaks.** Let a ping run from b1, `ping -c 12 -i 0.5 -W 1 10.0.40.2`, and pull a cable while it runs: `sudo ./netlab.sh run b1 ip link set eth0 down`.

```text
12 packets transmitted, 12 received, 0% packet loss, time 5532ms
b1$ grep -E "Number of ports|Slave Interface|MII Status|Link Failure" /proc/net/bonding/bond0
MII Status: up
	Number of ports: 1
Slave Interface: eth0
MII Status: down
Link Failure Count: 1
Slave Interface: eth1
MII Status: up
Link Failure Count: 0
```

Nothing was lost, and that is the danger. A bond with one dead cable works, so nobody looks, until the second cable breaks. `Link Failure Count` and `Number of ports` are what a monitoring system should watch. Put the cable back with `ip link set eth0 up`.

**One end does not take part.** Take the second cable out of the bond on b2, and leave it plugged in:

```text
b2$ ip link set eth1 nomaster
b2$ ip link set eth1 up
b1$ grep -E "Number of ports|Slave Interface|MII Status|Aggregator ID" /proc/net/bonding/bond0
MII Status: up
	Aggregator ID: 1
	Number of ports: 1
Slave Interface: eth0
MII Status: up
Aggregator ID: 1
Slave Interface: eth1
MII Status: up
Aggregator ID: 2
```

Both cables are up, and the number of ports is 1. LACP has noticed that nobody on the second cable answers for the bond, and has set it aside in a group of its own, `Aggregator ID: 2`. Without LACP, b1 would go on sending half of its traffic into that cable. The repair is on the other end, and a cable has to be down while it joins:

```text
b2$ ip link set eth1 down
b2$ ip link set eth1 master bond0
b1$ grep "Number of ports" /proc/net/bonding/bond0
	Number of ports: 2
```

## Build it by hand

You will extend the switch from the last page with tags, and build the function that spreads connections over cables. It is about 70 lines.

### Build 1: The tag

```python
import struct
import zlib


def tag(frame: bytes, vlan: int) -> bytes:
    """Put the four-byte 802.1Q tag between the source address and the type."""
    return frame[:12] + struct.pack("!HH", 0x8100, vlan) + frame[12:]


def untag(frame: bytes) -> tuple[int | None, bytes]:
    if frame[12:14] != b"\x81\x00":
        return None, frame
    return struct.unpack("!H", frame[14:16])[0] & 0x0FFF, frame[:12] + frame[16:]
```

The two imports are for packing numbers into bytes, and for a check sum that Build 4 uses as a hash. Four bytes cut into the header at position 12. `& 0x0FFF` keeps the lowest 12 bits. The upper ones hold a priority, which switches can use to let phone calls go first.

### Build 2: Two kinds of port

```python
class Port:
    def __init__(self, access: int | None = None, trunk: tuple[int, ...] = ()) -> None:
        self.access, self.trunk = access, set(trunk)

    def allows(self, vlan: int) -> bool:
        return vlan == self.access or vlan in self.trunk
```

### Build 3: The switch

```python
class VlanSwitch:
    def __init__(self, ports: dict[str, Port]) -> None:
        self.ports = ports
        self.table: dict[tuple[int, bytes], str] = {}       # one table per VLAN

    def receive(self, name: str, frame: bytes) -> dict[str, bytes]:
        port = self.ports[name]
        vlan, plain = untag(frame)
        vlan = vlan if vlan is not None else port.access
        if vlan is None or not port.allows(vlan):
            return {}                                        # not welcome on this port
        dst, src = plain[:6], plain[6:12]
        self.table[vlan, src] = name
        known = self.table.get((vlan, dst))
        outs = [known] if known else [n for n, p in self.ports.items() if p.allows(vlan)]
        return {n: tag(plain, vlan) if vlan in self.ports[n].trunk else plain for n in outs if n != name}
```

It is the same switch as before, with three changes. It works out the VLAN of each frame. It uses the pair (VLAN, address) as the key of its table. And it floods only to ports that allow this VLAN. The last line adds a tag on trunks and leaves it off elsewhere.

### Build 4: Spread the connections

```python
def cable_for(connection: tuple[str, int, str, int], cables: list[str]) -> str:
    """The same connection always takes the same cable."""
    return cables[zlib.crc32(repr(connection).encode()) % len(cables)]
```

### Build 5: Try it

```python
mac = lambda n: bytes([2, 0, 0, 0, 0, n])
everyone = b"\xff" * 6
switch = VlanSwitch({"desk1": Port(10), "desk2": Port(20), "desk3": Port(10), "uplink": Port(trunk=(10, 20))})

def report(what: str, out: dict[str, bytes]) -> None:
    print(f"{what:34}", {n: "untagged" if untag(f)[0] is None else f"tag {untag(f)[0]}" for n, f in out.items()})

question = everyone + mac(1) + b"\x08\x06" + b"who has 10.0.10.13?"
report("broadcast from desk1 (VLAN 10)", switch.receive("desk1", question))
report("broadcast from desk2 (VLAN 20)", switch.receive("desk2", everyone + mac(2) + b"\x08\x06..."))
report("answer from desk3 to desk1", switch.receive("desk3", mac(1) + mac(3) + b"\x08\x06..."))
report("from the trunk, tag 20, to desk2", switch.receive("uplink", tag(mac(2) + mac(9) + b"\x08\x00...", 20)))
report("desk2 to desk1's address", switch.receive("desk2", mac(1) + mac(2) + b"\x08\x00..."))
report("desk1 sends a frame tagged 20", switch.receive("desk1", tag(mac(2) + mac(1) + b"\x08\x00...", 20)))
print("the tag on the wire:", tag(question, 10)[12:16].hex(" "))

print()
flows = [("10.0.10.11", 50000 + i, "192.0.2.80", 443) for i in range(1000)]
for cables in (["a", "b"], ["a", "b", "c"], ["a"]):
    share = [cable_for(f, cables) for f in flows]
    print(f"{len(cables)} cable(s):", {c: share.count(c) for c in cables})
print("one big download over 2 cables:", {cable_for(flows[0], ["a", "b"]) for _ in range(1000)})
```

Put the five pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 5 inside `if __name__ == "__main__":`.

### Check it

```text
broadcast from desk1 (VLAN 10)     {'desk3': 'untagged', 'uplink': 'tag 10'}
broadcast from desk2 (VLAN 20)     {'uplink': 'tag 20'}
answer from desk3 to desk1         {'desk1': 'untagged'}
from the trunk, tag 20, to desk2   {'desk2': 'untagged'}
desk2 to desk1's address           {'uplink': 'tag 20'}
desk1 sends a frame tagged 20      {}
the tag on the wire: 81 00 00 0a

2 cable(s): {'a': 520, 'b': 480}
3 cable(s): {'a': 346, 'b': 340, 'c': 314}
1 cable(s): {'a': 1000}
one big download over 2 cables: {'a'}
```

- desk2 is on the same switch and never appears in the first line. That is the separation.
- In the fifth line, desk2 sends to an address in VLAN 10. The switch does not know it *in VLAN 20*, so it floods, and only inside VLAN 20.
- In the sixth, desk1 tries to sneak in a frame with the tag of another VLAN. The access port refuses it.
- The last line: a thousand packets of one connection, all on one cable.
- **Break it on purpose:** make the key of the table only `src` instead of `(vlan, src)`, and look it up with only `dst`. Now desk2's frame for desk1 goes straight to desk1's port. The table has torn a hole in the wall.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Give a port an access VLAN and a trunk at once: `Port(access=10, trunk=(30,))`. That is how a desk phone with a computer plugged into it works: the phone is tagged, the computer is not. Send a broadcast without a tag and one with tag 30 into that port. (With a second port in VLAN 10 and an uplink for both, the computer's broadcast leaves as `{'desk': 'untagged', 'uplink': 'tag 10'}`, and the phone's as `{'uplink': 'tag 30'}`. The class can do it already.)
2. Change `cable_for` to use only the two IP addresses, without ports. What happens when all your traffic goes to a single server? (All 1,000 connections take the same cable: `{'a': 1000, 'b': 0}`. That is the setting `layer2+3`, and why the lab's bond uses `layer3+4`.)
3. Take the third cable away, and count how many of the 1,000 connections change cables although their own did not break. Look up "consistent hashing" for a way to move fewer. (With the remainder of a division, 327 connections on the two healthy cables move. Let every cable draw a number for each connection, and take the highest: then none of them moves, and the three cables get about a third each. Use `hashlib.sha256` for the draw. The CRCs of two texts that are nearly equal are not independent enough, and one cable would get half.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
import hashlib


def by_addresses(connection: tuple[str, int, str, int],
                 cables: list[str]) -> str:
    """2. Only the two IP addresses choose the cable."""
    src, _, dst, _ = connection
    return cables[zlib.crc32(repr((src, dst)).encode()) % len(cables)]


def moved(choose, flows: list, before: list[str], after: list[str]) -> int:
    """3. Connections that change cable although their own is still there."""
    count = 0
    for flow in flows:
        old, new = choose(flow, before), choose(flow, after)
        count += old in after and old != new
    return count


def highest_number(connection: tuple[str, int, str, int],
                   cables: list[str]) -> str:
    """3. Every cable draws a number for this connection. The highest wins."""
    draw = lambda c: hashlib.sha256(repr((connection, c)).encode()).digest()
    return max(cables, key=draw)


if __name__ == "__main__":
    mac = lambda n: bytes([2, 0, 0, 0, 0, n])
    everyone = b"\xff" * 6
    switch = VlanSwitch({"phone": Port(access=10, trunk=(30,)),
                         "desk": Port(10), "uplink": Port(trunk=(10, 30))})
    show = lambda out: {n: "untagged" if untag(f)[0] is None
                        else f"tag {untag(f)[0]}" for n, f in out.items()}
    computer = everyone + mac(1) + b"\x08\x06..."
    print("1. the computer, no tag:", show(switch.receive("phone", computer)))
    phone = tag(everyone + mac(7) + b"\x08\x06...", 30)
    print("   the phone, tag 30:   ", show(switch.receive("phone", phone)))

    flows = [("10.0.10.11", 50000 + i, "192.0.2.80", 443) for i in range(1000)]
    share = [by_addresses(f, ["a", "b"]) for f in flows]
    print("2. one server:", {c: share.count(c) for c in ("a", "b")})

    three, two = ["a", "b", "c"], ["a", "b"]
    print("3. cable c breaks. Moved without need:",
          moved(cable_for, flows, three, two), "with the remainder,",
          moved(highest_number, flows, three, two), "with the highest number")
    share = [highest_number(f, three) for f in flows]
    print("   highest number, 3 cables:", {c: share.count(c) for c in three})
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
switch, when a frame arrives on a port:
  vlan = the tag, or the port's own VLAN if there is no tag
  if the port may not carry that vlan: drop it
  table[vlan, source] = port
  out = table[vlan, destination], or every port that carries vlan
  for each port in out, except the one it came from:
    trunk:  send it with the tag
    access: send it without

bond, for each packet:
  cable = hash(addresses, ports) modulo number of working cables
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import struct
import zlib


def tag(frame: bytes, vlan: int) -> bytes:
    """Put the four-byte 802.1Q tag between the source address and the type."""
    return frame[:12] + struct.pack("!HH", 0x8100, vlan) + frame[12:]


def untag(frame: bytes) -> tuple[int | None, bytes]:
    if frame[12:14] != b"\x81\x00":
        return None, frame
    return struct.unpack("!H", frame[14:16])[0] & 0x0FFF, frame[:12] + frame[16:]


class Port:
    def __init__(self, access: int | None = None, trunk: tuple[int, ...] = ()) -> None:
        self.access, self.trunk = access, set(trunk)

    def allows(self, vlan: int) -> bool:
        return vlan == self.access or vlan in self.trunk


class VlanSwitch:
    def __init__(self, ports: dict[str, Port]) -> None:
        self.ports = ports
        self.table: dict[tuple[int, bytes], str] = {}       # one table per VLAN

    def receive(self, name: str, frame: bytes) -> dict[str, bytes]:
        port = self.ports[name]
        vlan, plain = untag(frame)
        vlan = vlan if vlan is not None else port.access
        if vlan is None or not port.allows(vlan):
            return {}                                        # not welcome on this port
        dst, src = plain[:6], plain[6:12]
        self.table[vlan, src] = name
        known = self.table.get((vlan, dst))
        outs = [known] if known else [n for n, p in self.ports.items() if p.allows(vlan)]
        return {n: tag(plain, vlan) if vlan in self.ports[n].trunk else plain for n in outs if n != name}


def cable_for(connection: tuple[str, int, str, int], cables: list[str]) -> str:
    """The same connection always takes the same cable."""
    return cables[zlib.crc32(repr(connection).encode()) % len(cables)]


if __name__ == "__main__":
    mac = lambda n: bytes([2, 0, 0, 0, 0, n])
    everyone = b"\xff" * 6
    switch = VlanSwitch({"desk1": Port(10), "desk2": Port(20), "desk3": Port(10), "uplink": Port(trunk=(10, 20))})

    def report(what: str, out: dict[str, bytes]) -> None:
        print(f"{what:34}", {n: "untagged" if untag(f)[0] is None else f"tag {untag(f)[0]}" for n, f in out.items()})

    question = everyone + mac(1) + b"\x08\x06" + b"who has 10.0.10.13?"
    report("broadcast from desk1 (VLAN 10)", switch.receive("desk1", question))
    report("broadcast from desk2 (VLAN 20)", switch.receive("desk2", everyone + mac(2) + b"\x08\x06..."))
    report("answer from desk3 to desk1", switch.receive("desk3", mac(1) + mac(3) + b"\x08\x06..."))
    report("from the trunk, tag 20, to desk2", switch.receive("uplink", tag(mac(2) + mac(9) + b"\x08\x00...", 20)))
    report("desk2 to desk1's address", switch.receive("desk2", mac(1) + mac(2) + b"\x08\x00..."))
    report("desk1 sends a frame tagged 20", switch.receive("desk1", tag(mac(2) + mac(1) + b"\x08\x00...", 20)))
    print("the tag on the wire:", tag(question, 10)[12:16].hex(" "))

    print()
    flows = [("10.0.10.11", 50000 + i, "192.0.2.80", 443) for i in range(1000)]
    for cables in (["a", "b"], ["a", "b", "c"], ["a"]):
        share = [cable_for(f, cables) for f in flows]
        print(f"{len(cables)} cable(s):", {c: share.count(c) for c in cables})
    print("one big download over 2 cables:", {cable_for(flows[0], ["a", "b"]) for _ in range(1000)})
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check |
| --- | --- | --- |
| A device gets an address from the wrong range | Its port is in the wrong VLAN | The addresses say "same network", and the switch says "different". Compare its address with the plan, and then look at `bridge vlan show`, or the switch's port list. Repair: `bridge vlan del` and `bridge vlan add ... pvid untagged`, as above |
| One VLAN works on this floor and not on the next | The number is missing on a trunk | List the allowed VLANs at **both** ends of every trunk on the way. Repair: `bridge vlan add dev PORT vid NUMBER` |
| One VLAN is dead across the trunk, although its number is on it. The others work | It is the native VLAN at one end only: one side writes the tag, the other does not | The words behind the number: `PVID Egress Untagged` at one end. Repair: `bridge vlan add dev PORT vid NUMBER`, without these words |
| Two VLANs that should be separate can see each other | The two ends of a trunk name different native VLANs | Compare the untagged VLAN (`PVID`) of the trunk port at both ends |
| The table is right, and nothing is separated | The Linux bridge ignores the numbers | `ip -d link show br0` must say `vlan_filtering 1` |
| A device gets no address at all | Port in a VLAN that has no DHCP server | Record at the port: do requests go out, does anything come back? |
| About half of all connections fail, or nothing works at all | One end spreads its connections over both cables without asking the other. The other one does not know of a bond, or it waits for LACP and uses one cable only | `/proc/net/bonding/bond0`: `Bonding Mode` is not `802.3ad` at one of the ends. Repair: LACP at both ends |
| All works, but only one of the two cables is used | LACP at one end, and no bond at all at the other. The first notices that nobody answers, and uses one cable | In the same file, `Number of ports` is 1, or the `Partner Mac Address` is all zeros. Switch LACP on at the other end |
| Two machines in the same VLAN can't reach each other, and both reach the router | Their ports are isolated, perhaps on purpose | `bridge -d link show dev PORT`, the word `isolated`. On an access point: client isolation |
| Nobody complains, and a desk can still reach the network of the servers | A number too many on its port, left from an old telephone or access point | Compare every port with the plan. See "Check every socket, once a year" |
| Large packets fail across a trunk | An old device counts the tag as part of the 1,500 bytes | `ping -M do -s 1472` |

## Check yourself

<details class="check">
<summary>A port has VLAN 10 untagged and VLAN 40 tagged. The computer there works well. Is there anything to do?</summary>
<p>Find out who needs the 40. If a telephone stands there, nothing: write it into the plan. If nobody needs it, remove it. A computer ignores frames with a tag, so nobody would ever complain, and still everybody who sits at this desk can enter VLAN 40 with one command. No complaint doesn't mean no fault.</p>
</details>

<details class="check">
<summary>A visitor plugs a laptop into a wall socket, and gets the address 10.0.30.57. The cameras are 10.0.30.x. What happened, and why does it matter?</summary>
<p>That socket's port is still in the camera VLAN, perhaps because a camera used to be there. The visitor is now on the camera network and can reach every camera directly, without passing the router and its rules. Put unused ports in a VLAN that leads nowhere, or switch them off.</p>
</details>

<details class="check">
<summary>Two computers are on the same switch, with the addresses 10.0.10.5 and 10.0.10.9. A ping from one to the other says "Destination Host Unreachable". What do you suspect?</summary>
<p>By their addresses they are neighbours, so the sender asks with ARP, and no one answers. Either the second is off, or one of the two ports is in another VLAN: the addresses say "same network" and the switch says "different". Look at the VLAN of both ports.</p>
</details>

<details class="check">
<summary>A nightly backup between two servers uses one connection and runs at 940 Mbit/s over a bond of four 1 Gbit/s cables. How would you make it faster?</summary>
<p>One connection always hashes to one cable, so 1 Gbit/s is its ceiling. Use a backup program that opens several connections, and make sure that the hash includes the ports, or replace the cables with one 10 Gbit/s link.</p>
</details>

<details class="check">
<summary>Why does a trunk need the tag, when an access port does not?</summary>
<p>An access port belongs to exactly one VLAN, so the port itself says where a frame belongs. A trunk carries many, and the frames look alike. Without the tag, the receiving switch would have to guess.</p>
</details>
