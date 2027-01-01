---
title: "Broadcast, multicast, anycast"
description: Not every packet is for one machine. Send to everybody, to those who asked, or to the nearest of many, and learn why the second needs help from the switch.
level: Intermediate
time: 20 min
prereqs:
  - /networking/ip/routing/
next:
  - /networking/services/dhcp/
  - /networking/services/dns/
---

## The problem

A camera at the entrance makes a video stream of 5 Mbit/s. Twenty screens in the building show it. If the camera sends to each of them separately, it has to send 100 Mbit/s, and at two hundred screens its cable is full. Yet on that cable the same picture passes again and again, once for each screen.

Another problem: a new device wants to ask "is there a printer here?", and has nobody's address.

And a third: a name server is used by the whole world, and must be near everyone. But it has one address, and one address means one machine. Or does it?

**How do you send one packet to many, and how can many machines share one address?**

## Building the idea

### Step 1: Four ways to address

| Way | Who gets it | Example |
| --- | --- | --- |
| **Unicast** | One particular machine | Nearly everything you do |
| **Broadcast** | Everybody on this network | ARP, DHCP's first question |
| **Multicast** | All who have asked for it | Finding printers, video in a building, routers among themselves |
| **Anycast** | The nearest of several with the same address | Large DNS services, content networks |

### Step 2: Broadcast is a shout

The last address of a network, 192.168.10.255 in ours, means "all of you". So does 255.255.255.255. The switch copies such a frame to every port.

It is the simplest way to reach somebody whose address you do not know. But every machine has to stop, read, and decide that it is not concerned. So a router never passes broadcasts on. **A broadcast ends at the router.** That is the reason why DHCP needs a helper when the server is in another network.

IPv6 has no broadcast at all.

### Step 3: Multicast is a radio channel

A multicast address belongs to nobody. It is the name of a channel. In IPv4 these are the addresses 224.0.0.0 to 239.255.255.255, and in IPv6 everything that begins with `ff`.

The sender sends each packet once to the channel's address, and does not know who is listening. Whoever wants it tells the network: *I want 239.1.2.3*. This message is an **IGMP** report (MLD in IPv6).

On the cable, too, the frame needs a destination that is not a machine. It is made from the group's address: `01:00:5e` and then the last 23 bits. The network card is told to accept this one as well. Everybody else's card throws it away before the processor hears of it.

### Step 4: The switch has to listen in

A plain switch does not know such an address and floods the frame to all ports. Then multicast is no better than broadcast, and the camera's 5 Mbit/s reach every PC in the building.

A better switch reads the IGMP reports that pass through, although they are not addressed to it. It notes which port wants which group, and copies the stream only there. This is **IGMP snooping**.

And here is the trap. Entries expire after some minutes, so somebody must keep asking "who still wants what?". A router does it if multicast is switched on in it. (The office router in the lab has it off and never asks.) If there is no router that asks, the entries expire, and the switch stops sending. **"The video works for four minutes and then freezes"** is the best known fault with multicast, and now you know what is missing: a querier.

Multicast across several networks needs routers that take part, with a protocol called PIM. On the internet it does not work at all. That is why television over the internet is sent to every viewer separately.

### Step 5: Finding things nearby

Your laptop finds the printer with multicast. It asks in the group 224.0.0.251: "who is a printer?" The printer answers in the same group. This is **mDNS**, and names that end in `.local` come from it.

A question in a multicast group stays on its own network, like a broadcast. So a laptop in the guest Wi-Fi does not see the printer in the office network, although it could reach it by its address. That is not a fault. It is what the separation was for.

### Step 6: Anycast is a trick with routes

Put two servers in Madrid and Osaka, and give both the address 192.0.2.53. At both places, the router announces: "192.0.2.53 is here."

Now each router in the world hears of two ways to the same address, and chooses one by its rules, as it always does. In the good case, people in Lisbon arrive in Madrid, and people in Tokyo in Osaka. But these rules know contracts and the number of networks on the way, and no kilometres (see [BGP](/networking/ip/bgp/)). So some people are served from another continent, although a server stands near them. Nobody notices that there are two.

Nothing new was invented for it. There is no anycast bit in the packet. If Madrid disappears from the net, its announcement disappears too, and everyone goes to Osaka. If only the server in Madrid crashes, the router goes on announcing it, and everyone near Madrid gets no answer. So a small program beside the server tests it all the time, and takes the announcement back when the test fails.

It has one weakness. If the routes change in the middle of a conversation, the next packet may arrive at the other server, which knows nothing about it. For DNS, with one question and one answer, that does not matter. For long connections one has to be more careful.

## What people get wrong

- **"Multicast saves bandwidth by itself."** Only with switches that listen in. Without that, it is broadcast under another name.
- **"I'll find the machine by pinging the broadcast address."** Most systems ignore such pings today. In IPv6, `ping ff02::1%eth0` still works well.
- **"Two machines with the same address is always a mistake."** On one cable, yes. At two places in the routing, it can be the plan.
- **"I can ping the printer, so discovery should work."** Discovery uses multicast, and that does not cross a router.
- **"`.local` is a fine name for our company's domain."** It belongs to mDNS. Mixing the two gives slow and strange lookups.

## Try it yourself

{% include viz.html type="net-scene" group="cast" title="Four ways to send" %}

1. Compare what the camera sends in the first and in the third story.
2. In the broadcast story, who has work without wanting it?
3. In the anycast story, find the moment at which somebody decides between the two servers. Who is it?

## See it for real

### A shout

Ping the last address of the office network. `ping` asks whether you mean it:

```text
laptop$ ping -c 1 192.168.10.255
ping: Do you want to ping broadcast? Then -b. If not, check your local firewall rules
```

You do. Watch on the desk, which is in the same network:

```text
desk$ tcpdump -t -e -n -i eth0 -c 1 icmp
02:00:00:00:10:20 > ff:ff:ff:ff:ff:ff, ethertype IPv4 (0x0800), length 98: 192.168.10.20 > 192.168.10.255: ICMP echo request, id 16855, seq 1, length 64
laptop$ ping -b -c 1 -W 1 192.168.10.255
WARNING: pinging broadcast address
PING 192.168.10.255 (192.168.10.255) 56(84) bytes of data.

--- 192.168.10.255 ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
```

The frame goes to `ff:ff:ff:ff:ff:ff`, to everybody, and the desk receives it. Nobody answers. Linux does not answer a ping that was shouted (its setting `net.ipv4.icmp_echo_ignore_broadcasts` is 1), because one forged shout could otherwise make a whole network answer a victim.

The same capture on the file server, which is behind the router, prints nothing:

```text
files$ tcpdump -t -e -n -i eth0 -c 1 icmp
```

The shout ended at the router.

### Joining a group

A program joins a group by asking the kernel for it. By hand, `ip` does the same with the word `autojoin`. Watch the switch while the desk joins the group 239.1.2.3:

```text
desk$ ip addr add 239.1.2.3/32 dev eth0 autojoin
sw1$ tcpdump -t -e -n -i br0 igmp
02:00:00:00:10:30 > 01:00:5e:00:00:16, ethertype IPv4 (0x0800), length 54: 192.168.10.30 > 224.0.0.22: igmp v3 report, 1 group record(s)
02:00:00:00:10:30 > 01:00:5e:00:00:16, ethertype IPv4 (0x0800), length 54: 192.168.10.30 > 224.0.0.22: igmp v3 report, 1 group record(s)
```

This is the IGMP report: "I want a group." It goes to 224.0.0.22, the group to which all such reports are sent, and the desk sends it twice, in case one gets lost. Now the desk's card listens for more:

```text
desk$ ip maddr show dev eth0
747:	eth0
	link  33:33:00:00:00:01
	link  01:00:5e:00:00:01
	link  33:33:ff:00:10:30
	link  33:33:ff:00:00:30
	link  01:00:5e:01:02:03
	inet  239.1.2.3
	inet  224.0.0.1
	inet6 ff02::1:ff00:30
	inet6 ff02::1:ff00:1030
	inet6 ff02::1
	inet6 ff01::1
```

Two lines are new. `inet  239.1.2.3` is the group, and `link  01:00:5e:01:02:03` is its frame address. You can see how one is made from the other. (The `inet6` lines are the groups of the [IPv6 page](/networking/ip/ipv6-addresses/), and each of them has a `link` line too, which begins with `33:33`.)

### One packet for the group

The laptop sends eight bytes to the group. It has not joined it, and it does not know who listens:

```text
laptop$ echo picture | nc -u -w 1 239.1.2.3 5000
desk$ tcpdump -t -v -n -i eth0 udp port 5000
IP (tos 0x0, ttl 1, id 8879, offset 0, flags [DF], proto UDP (17), length 36)
    192.168.10.20.48929 > 239.1.2.3.5000: UDP, length 8
```

The packet is not addressed to the desk. The laptop never learned that the desk exists. And `ttl 1`: this packet dies at the first router. The file server, in the other network, gets nothing:

```text
files$ tcpdump -t -n -i eth0 udp port 5000
```

That is the default for a group: it stays on its own network, like a shout.

### A switch that floods, and one that listens in

The phone has not joined. Switch its card on (`ip link set eth0 up`), capture on the desk and on the phone, and send again:

```text
laptop$ echo picture | nc -u -w 1 239.1.2.3 5000
desk$ tcpdump -t -e -n -i eth0 udp port 5000
02:00:00:00:10:20 > 01:00:5e:01:02:03, ethertype IPv4 (0x0800), length 50: 192.168.10.20.48598 > 239.1.2.3.5000: UDP, length 8
phone$ tcpdump -t -e -n -i eth0 udp port 5000
02:00:00:00:10:20 > 01:00:5e:01:02:03, ethertype IPv4 (0x0800), length 50: 192.168.10.20.48598 > 239.1.2.3.5000: UDP, length 8
```

The phone's cable carried the packet too. (Its card would throw the frame away. `tcpdump` sees it because it asks the card for everything.) The lab's switches are plain ones, and treat a group like a shout:

```text
sw1$ ip -d link show br0 | grep -o "mcast_snooping [01]"
mcast_snooping 0
```

Make sw1 a better switch. `mcast_snooping 1` lets it read the reports that pass through. `mcast_querier 1` lets it ask, every now and then, who still wants what. Wait a quarter of a minute, and read its list:

```text
sw1$ ip link set br0 type bridge mcast_snooping 1 mcast_querier 1
sw1$ bridge mdb show
dev br0 port gw grp ff02::1:ff00:1001 temp
dev br0 port phone grp ff02::1:ff00:1040 temp
dev br0 port gw grp ff02::1:ff00:0 temp
dev br0 port gw grp ff02::2 temp
dev br0 port gw grp ff02::1:2 temp
dev br0 port gw grp ff05::2 temp
dev br0 port gw grp ff02::1:ff00:1 temp
dev br0 port laptop grp ff02::1:ff00:1020 temp
dev br0 port desk grp ff02::1:ff00:1030 temp
dev br0 port laptop grp ff02::1:ff00:20 temp
dev br0 port desk grp 239.1.2.3 temp
dev br0 port desk grp ff02::1:ff00:30 temp
dev br0 port gw grp ff05::1:3 temp
dev br0 port br0 grp ff02::1:ff3c:4cc5 temp
dev br0 port br0 grp ff02::6a temp
```

One line is ours: the port `desk` wants 239.1.2.3. The others are groups of IPv6, which are groups like any other: most are question groups, and the rest belong to routers (`ff02::2`) and to DHCPv6 (`ff02::1:2`). Send again:

```text
laptop$ echo picture | nc -u -w 1 239.1.2.3 5000
desk$ tcpdump -t -e -n -i eth0 udp port 5000
02:00:00:00:10:20 > 01:00:5e:01:02:03, ethertype IPv4 (0x0800), length 50: 192.168.10.20.53169 > 239.1.2.3.5000: UDP, length 8
phone$ tcpdump -t -e -n -i eth0 udp port 5000
```

The desk gets the packet. The phone's capture stays empty. This is the whole gain of snooping: the cables of those who did not ask stay quiet.

The list lives only as long as somebody asks. Here is the question, and the desk's answer. The switch asks every two minutes, so you may have to wait for it. (`v2` is the version of the protocol, IGMP. The switch asked in version 2, so the desk answers in version 2. Without a question from an older switch, Linux speaks version 3, and the line looks a little different.)

```text
sw1$ tcpdump -t -e -n -i br0 -c 3 igmp
0a:93:63:68:2b:d6 > 01:00:5e:00:00:01, ethertype IPv4 (0x0800), length 46: 0.0.0.0 > 224.0.0.1: igmp query v2
02:00:00:00:10:30 > 01:00:5e:01:02:03, ethertype IPv4 (0x0800), length 46: 192.168.10.30 > 239.1.2.3: igmp v2 report 239.1.2.3
0a:93:63:68:2b:d6 > 01:00:5e:00:00:6a, ethertype IPv4 (0x0800), length 46: 0.0.0.0 > 224.0.0.106: igmp v2 report 224.0.0.106
```

`igmp query` goes to 224.0.0.1, all machines: "who wants what?" It comes from 0.0.0.0, because this switch has no IP address. The desk answers for its group. (In the third line the switch answers for a group of its own.)

The desk leaves the group, and the switch becomes a plain one again:

```text
desk$ ip addr del 239.1.2.3/32 dev eth0
sw1$ ip link set br0 type bridge mcast_snooping 0 mcast_querier 0
```

### The switch that nobody asks

And the trap of Step 4, a switch that listens in while nobody asks? Switch on the listening, and not the asking. Then let the desk join once more. The order matters: the desk reports twice, in the first seconds, and then never again, because nobody asks it.

```text
sw1$ ip link set br0 type bridge mcast_snooping 1
desk$ ip addr add 239.1.2.3/32 dev eth0 autojoin
sw1$ bridge mdb show | grep 239
dev br0 port desk grp 239.1.2.3 temp
laptop$ echo picture | nc -u -w 1 239.1.2.3 5000
phone$ tcpdump -t -e -n -i eth0 udp port 5000
02:00:00:00:10:20 > 01:00:5e:01:02:03, ethertype IPv4 (0x0800), length 50: 192.168.10.20.38784 > 239.1.2.3.5000: UDP, length 8
sw1$ ip -d link show br0 | grep -o "mcast_querier [01]"
mcast_querier 0
```

The list has its line for the desk, and the phone gets the packet all the same. Linux is careful: as long as its bridge hears nobody ask, it does not trust its list, and floods. A switch that floods is slow. A switch that goes silent is broken. Many hardware switches are not so careful, and they freeze the video.

Tidy up as before: the desk leaves the group, and `mcast_snooping 0` on sw1.

### One address in two places

And anycast, seen from its result. Large DNS services answer the question "which of your servers am I talking to?". On your own machine, try this from home, and then over a phone's connection:

```bash
dig +short CH TXT id.server @1.1.1.1
```

The answer is a code for the location, often the letters of the nearest airport.

## Build it by hand

You will build a switch that can shout, copy and listen in, and compare what each machine has to receive. Then you will send people to the nearest of two servers, in one line. It is about 60 lines.

### Build 1: The frame's address

```python
def group_mac(group: str) -> str:
    """The lower 23 bits of the group's address go into a fixed frame address."""
    _, b, c, d = (int(x) for x in group.split("."))
    return f"01:00:5e:{b & 0x7F:02x}:{c:02x}:{d:02x}"
```

### Build 2: A switch that takes notes

```python
class Switch:
    def __init__(self, ports: list[str], snooping: bool) -> None:
        self.ports, self.snooping = ports, snooping
        self.members: dict[str, dict[str, int]] = {}       # group -> port -> when last heard
        self.received = {p: 0 for p in ports}

    def report(self, port: str, group: str, now: int = 0) -> None:
        self.members.setdefault(group, {})[port] = now

    def expire(self, now: int, limit: int = 260) -> None:
        for ports in self.members.values():
            for p in [p for p, t in ports.items() if now - t > limit]:
                del ports[p]
```

### Build 3: Where a frame goes

A method for `Switch`. It goes below `expire`, indented in the same way.

```python
    def frame(self, sender: str, to: str, size: int = 1) -> None:
        if to == "everyone" or (to[0].isdigit() and not self.snooping):
            out = [p for p in self.ports if p != sender]
        elif to[0].isdigit():
            out = [p for p in self.members.get(to, {}) if p != sender]
        else:
            out = [to]
        for p in out:
            self.received[p] += size
```

Three cases: everybody, those who asked, and one. A plain switch treats the second like the first.

### Build 4: The nearest

```python
def nearest(distances: dict[str, dict[str, int]], place: str, alive: set[str]) -> str:
    """Anycast needs no new machinery: routing picks one of several ways in any case. Here, the shortest."""
    return min(alive, key=lambda site: distances[place][site])
```

### Build 5: Use it

```python
for g in ("239.1.2.3", "224.1.2.3", "224.0.0.251"):
    print(f"group {g:12} travels to {group_mac(g)}")

ports = ["camera"] + [f"screen{i}" for i in range(1, 21)] + [f"pc{i}" for i in range(1, 80)]
watching = ports[1:21]
print("\n5 Mbit/s of video for 20 screens on a switch with 100 ports")
print("                          camera sends   one screen gets   one pc gets")
for name, snooping in (("unicast", True), ("broadcast", True), ("multicast, plain switch", False), ("multicast, snooping", True)):
    sw = Switch(ports, snooping)
    for s in watching:
        sw.report(s, "239.1.2.3")
    sent = 0
    for to in watching if name == "unicast" else ["everyone" if name == "broadcast" else "239.1.2.3"]:
        sw.frame("camera", to, 5)
        sent += 5
    print(f"  {name:24}{sent:9} Mbit/s{sw.received['screen1']:9} Mbit/s{sw.received['pc1']:9} Mbit/s")

sw = Switch(ports, True)
for s in watching:
    sw.report(s, "239.1.2.3", now=0)
sw.expire(now=300)
print("\nnobody asks the screens for 300 s:", len(sw.members["239.1.2.3"]), "of 20 still get the picture")

away = {"Lisbon": {"Madrid": 2, "Osaka": 14}, "Tokyo": {"Madrid": 15, "Osaka": 1}}
print("\none address, two servers")
for alive in ({"Madrid", "Osaka"}, {"Osaka"}):
    print("  alive:", ", ".join(sorted(alive)), " ", {place: nearest(away, place, alive) for place in away})
```

Put the five pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 5 inside `if __name__ == "__main__":`.

### Check it

```text
group 239.1.2.3    travels to 01:00:5e:01:02:03
group 224.1.2.3    travels to 01:00:5e:01:02:03
group 224.0.0.251  travels to 01:00:5e:00:00:fb

5 Mbit/s of video for 20 screens on a switch with 100 ports
                          camera sends   one screen gets   one pc gets
  unicast                       100 Mbit/s        5 Mbit/s        0 Mbit/s
  broadcast                       5 Mbit/s        5 Mbit/s        5 Mbit/s
  multicast, plain switch         5 Mbit/s        5 Mbit/s        5 Mbit/s
  multicast, snooping             5 Mbit/s        5 Mbit/s        0 Mbit/s

nobody asks the screens for 300 s: 0 of 20 still get the picture

one address, two servers
  alive: Madrid, Osaka   {'Lisbon': 'Madrid', 'Tokyo': 'Osaka'}
  alive: Osaka   {'Lisbon': 'Osaka', 'Tokyo': 'Osaka'}
```

- Two different groups share the same frame address. Only 23 of the 28 bits fit. The card lets both through, and the kernel sorts them out by the IP address.
- With a plain switch, multicast costs every PC the full 5 Mbit/s.
- After 300 seconds without a question, nobody gets the picture any more. All 20 screens are still on, and still want it.
- **Break it on purpose:** let the screens report again at 200 seconds, before `expire(now=300)`. All 20 stay. This is the job of the querier.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Connect two switches. The camera is on one, the screens on the other. What does the first switch have to know? (That somebody behind the cable to the second switch wants the group. So the second switch has to pass the screens' reports on. If it keeps them, a screen gets 0 Mbit/s. If it passes them on, a screen gets 5, and the PC next to the camera still gets 0. Real switches pass reports on towards the querier, which is one more reason to have one.)
2. Let the "distance" to Madrid change in the middle of a series of packets, and see which server gets which. When would that hurt? (With six packets from Lisbon and a change after three: `['Madrid', 'Madrid', 'Madrid', 'Osaka', 'Osaka', 'Osaka']`. For six DNS questions it does not matter. For one TCP connection it does: Osaka has never heard of the connection, and answers its fourth packet with a reset.)
3. Find out which groups your own machine is in, with `ip maddr` or `netstat -g`, and what each of them is for. (On the lab's desk: 224.0.0.1 and ff02::1 are "all machines on this cable", ff01::1 is the machine itself, and the two with `ff00` are the question groups of its IPv6 addresses. On your own laptop you will probably also find 224.0.0.251 and ff02::fb, the groups in which printers are found.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
class Linked(Switch):
    """1. A switch with one more port, a cable to another switch."""

    def __init__(self, ports: list[str], pass_on: bool) -> None:
        super().__init__(ports + ["uplink"], snooping=True)
        self.other: "Linked | None" = None
        self.pass_on = pass_on

    def report(self, port: str, group: str, now: int = 0) -> None:
        super().report(port, group, now)
        if self.pass_on and self.other and port != "uplink":
            self.other.report("uplink", group, now)   # tell the neighbour

    def frame(self, sender: str, to: str, size: int = 1) -> None:
        before = self.received["uplink"]
        super().frame(sender, to, size)
        left_by_cable = self.received["uplink"] > before
        if self.other and sender != "uplink" and left_by_cable:
            self.other.frame("uplink", to, size)      # it arrives over there


def two_switches(pass_on: bool) -> tuple[int, int]:
    first = Linked(["camera", "pc1"], pass_on)
    second = Linked([f"screen{i}" for i in range(1, 21)], pass_on)
    first.other, second.other = second, first
    for i in range(1, 21):
        second.report(f"screen{i}", "239.1.2.3")
    first.frame("camera", "239.1.2.3", 5)
    return second.received["screen1"], first.received["pc1"]


def series(distances: dict[str, dict[str, int]], place: str,
           change_at: int, new_distance: int, count: int = 6) -> list[str]:
    """2. The way to Madrid gets longer in the middle of a conversation."""
    got = []
    for i in range(count):
        if i == change_at:
            distances[place]["Madrid"] = new_distance
        got.append(nearest(distances, place, {"Madrid", "Osaka"}))
    return got


if __name__ == "__main__":
    print("1. the camera on one switch, the screens on the other")
    for pass_on in (False, True):
        screen, pc = two_switches(pass_on)
        what = "passed on to the first switch" if pass_on else "kept"
        print(f"  reports {what}: a screen gets {screen} Mbit/s,"
              f" the pc next to the camera {pc}")

    print("2. six packets from Lisbon, and the routes change after three")
    away = {"Lisbon": {"Madrid": 2, "Osaka": 14}}
    print(" ", series(away, "Lisbon", change_at=3, new_distance=20))

    # 3. has no program: run `ip maddr` on your own machine.
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
a switch with IGMP snooping:
  on a report "port p wants group g":  members[g][p] = now
  now and then: forget members that have not reported for 260 s
  on a frame for group g:              copy it to every port in members[g]
  on a frame for everybody:            copy it to every port but the sender's

a querier (usually the router), every 125 s:
  ask everybody: "which groups do you want?"
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
def group_mac(group: str) -> str:
    """The lower 23 bits of the group's address go into a fixed frame address."""
    _, b, c, d = (int(x) for x in group.split("."))
    return f"01:00:5e:{b & 0x7F:02x}:{c:02x}:{d:02x}"


class Switch:
    def __init__(self, ports: list[str], snooping: bool) -> None:
        self.ports, self.snooping = ports, snooping
        self.members: dict[str, dict[str, int]] = {}       # group -> port -> when last heard
        self.received = {p: 0 for p in ports}

    def report(self, port: str, group: str, now: int = 0) -> None:
        self.members.setdefault(group, {})[port] = now

    def expire(self, now: int, limit: int = 260) -> None:
        for ports in self.members.values():
            for p in [p for p, t in ports.items() if now - t > limit]:
                del ports[p]

    def frame(self, sender: str, to: str, size: int = 1) -> None:
        if to == "everyone" or (to[0].isdigit() and not self.snooping):
            out = [p for p in self.ports if p != sender]
        elif to[0].isdigit():
            out = [p for p in self.members.get(to, {}) if p != sender]
        else:
            out = [to]
        for p in out:
            self.received[p] += size


def nearest(distances: dict[str, dict[str, int]], place: str, alive: set[str]) -> str:
    """Anycast needs no new machinery: routing picks one of several ways in any case. Here, the shortest."""
    return min(alive, key=lambda site: distances[place][site])


if __name__ == "__main__":
    for g in ("239.1.2.3", "224.1.2.3", "224.0.0.251"):
        print(f"group {g:12} travels to {group_mac(g)}")

    ports = ["camera"] + [f"screen{i}" for i in range(1, 21)] + [f"pc{i}" for i in range(1, 80)]
    watching = ports[1:21]
    print("\n5 Mbit/s of video for 20 screens on a switch with 100 ports")
    print("                          camera sends   one screen gets   one pc gets")
    for name, snooping in (("unicast", True), ("broadcast", True), ("multicast, plain switch", False), ("multicast, snooping", True)):
        sw = Switch(ports, snooping)
        for s in watching:
            sw.report(s, "239.1.2.3")
        sent = 0
        for to in watching if name == "unicast" else ["everyone" if name == "broadcast" else "239.1.2.3"]:
            sw.frame("camera", to, 5)
            sent += 5
        print(f"  {name:24}{sent:9} Mbit/s{sw.received['screen1']:9} Mbit/s{sw.received['pc1']:9} Mbit/s")

    sw = Switch(ports, True)
    for s in watching:
        sw.report(s, "239.1.2.3", now=0)
    sw.expire(now=300)
    print("\nnobody asks the screens for 300 s:", len(sw.members["239.1.2.3"]), "of 20 still get the picture")

    away = {"Lisbon": {"Madrid": 2, "Osaka": 14}, "Tokyo": {"Madrid": 15, "Osaka": 1}}
    print("\none address, two servers")
    for alive in ({"Madrid", "Osaka"}, {"Osaka"}):
        print("  alive:", ", ".join(sorted(alive)), " ", {place: nearest(away, place, alive) for place in away})
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check, and the repair |
| --- | --- | --- |
| Video works for a few minutes, then freezes for everybody | Snooping without a querier | `tcpdump igmp`: does anyone ask? Switch the querier on, on one switch or on the router |
| The whole network is slow while the video runs | Snooping is off, or the switch cannot do it | tcpdump on a machine that did not join shows the stream. Switch snooping on |
| A program gets nothing from its group | It did not join, or it joined on another card | `ip maddr`: is the group listed for the card where the stream arrives? |
| Printers and screens are not found from the Wi-Fi | Another network, or the access point blocks multicast | Reach the device by address |
| DHCP works in one VLAN and not in another | Broadcast ends at the router | A relay on the router, see [DHCP](/networking/services/dhcp/) |
| The same DNS address answers differently in two cities | Anycast: these are two machines | Ask for the server's identity, as above |

## Check yourself

<details class="check">
<summary>A lecture is streamed inside the building by multicast, and to people at home over the internet. Why can't the second use multicast as well?</summary>
<p>All routers between would have to keep track of who wants which channel, for strangers, for free. Internet providers do not offer that. So each viewer at home gets a separate copy, usually from a server near them.</p>
</details>

<details class="check">
<summary>You put a new switch with snooping into a network that has no router, and the cameras fail after some minutes. Give two ways to repair it.</summary>
<p>Turn on a querier. Many switches can play that role themselves. Or turn snooping off, so that the switch floods the streams to everybody, if the network can carry that.</p>
</details>

<details class="check">
<summary>How is it possible that 1.1.1.1 answers within 5 ms in Lisbon and also in Tokyo?</summary>
<p>It cannot be the same machine: light in glass needs over 50 ms for that distance. There are many machines with this address, and routing brings each person to a near one.</p>
</details>
