---
title: "VLANs, Trunks and Bonding"
description: Turn one switch into several separate networks, carry them all over one cable, and join several cables into one. Read a tag in a real recording and find the port that is in the wrong network.
level: Intermediate
time: 25 min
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

The first two lines are the same packet, once up and once down, and the last two are the answer. `ethertype 802.1Q (0x8100)` is the mark of the tag. It says `vlan 10` on the way to the router and `vlan 20` on the way back. The length is 102 instead of 98, because of the four bytes.

### Change it yourself

Reading a switch is half of the work. Here is the other half: three changes that people who run networks make every week, with the proof for each.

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

**Undo it.** `bridge vlan del dev port4 vid 30` takes the VLAN off the trunk, and `ip link del eth0.30` removes the router's interface. `sudo ./netlab.sh fix` puts everything back, the office too.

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
- **Break it on purpose:** make the key of the table only `src` instead of `(vlan, src)`. Now desk2's frame for desk1 goes straight to desk1's port. The table has torn a hole in the wall.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Give a port an access VLAN and a trunk at once: `Port(access=10, trunk=(30,))`. That is how a desk phone with a computer plugged into it works: the phone is tagged, the computer is not. Send a broadcast without a tag and one with tag 30 into that port. (With a second port in VLAN 10 and an uplink for both, the computer's broadcast leaves as `{'desk': 'untagged', 'uplink': 'tag 10'}`, and the phone's as `{'uplink': 'tag 30'}`. The class can do it already.)
2. Change `cable_for` to use only the two IP addresses, without ports. What happens when all your traffic goes to a single server? (All 1,000 connections take the same cable: `{'a': 1000, 'b': 0}`. That is the setting `layer2+3`, and why the lab's bond uses `layer3+4`.)
3. Take the third cable away, and count how many of the 1,000 connections change cables although their own did not break. Look up "consistent hashing" for a way to move fewer. (With the remainder of a division, 327 connections on the two healthy cables move. Let every cable draw a number for each connection, and take the highest: then none of them moves, and the three cables get 341, 326 and 333.)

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
| A device gets an address from the wrong range | Its port is in the wrong VLAN | Compare its address with the plan. `bridge vlan show`, or the switch's port list. Repair: `bridge vlan del` and `bridge vlan add ... pvid untagged`, as above |
| One VLAN works on this floor and not on the next | The number is missing on a trunk | List the allowed VLANs at **both** ends of every trunk on the way. Repair: `bridge vlan add dev PORT vid NUMBER` |
| Two VLANs that should be separate can see each other | The two ends of a trunk name different native VLANs | Compare the untagged VLAN (`PVID`) of the trunk port at both ends |
| A device gets no address at all | Port in a VLAN that has no DHCP server | Record at the port: do requests go out, does anything come back? |
| About half of all connections fail | One end has a bond, the other has not | `/proc/net/bonding/bond0`: number of ports, partner address |
| Large packets fail across a trunk | An old device counts the tag as part of the 1,500 bytes | `ping -M do -s 1472` |

## Check yourself

<details class="check">
<summary>A visitor plugs a laptop into a wall socket, and gets the address 10.0.30.57. The cameras are 10.0.30.x. What happened, and why does it matter?</summary>
<p>That socket's port is still in the camera VLAN, perhaps because a camera used to be there. The visitor is now on the camera network and can reach every camera directly, without passing the router and its rules. Put unused ports in a VLAN that leads nowhere, or switch them off.</p>
</details>

<details class="check">
<summary>Two computers on the same switch: one ping works, the other says "Destination Host Unreachable". The addresses are 10.0.10.5 and 10.0.10.9. What do you suspect?</summary>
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
