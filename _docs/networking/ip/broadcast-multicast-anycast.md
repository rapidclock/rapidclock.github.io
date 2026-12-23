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

A camera at the entrance makes a video stream of 5 Mbit/s. Twenty screens in the building show it. If the camera sends to each of them separately, it has to send 100 Mbit/s, and at two hundred screens its cable is full. Yet on every cable the same picture passes again and again.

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

And here is the trap. Entries expire after some minutes, so somebody must keep asking "who still wants what?". The router normally does. If there is no router that asks, the entries expire, and the switch stops sending. **"The video works for four minutes and then freezes"** is the best known fault with multicast, and now you know what is missing: a querier.

Multicast across several networks needs routers that take part, with a protocol called PIM. On the internet it does not work at all. That is why television over the internet is sent to every viewer separately.

### Step 5: Finding things nearby

Your laptop finds the printer with multicast. It asks in the group 224.0.0.251: "who is a printer?" The printer answers in the same group. This is **mDNS**, and names that end in `.local` come from it.

A question in a multicast group stays on its own network, like a broadcast. So a laptop in the guest Wi-Fi does not see the printer in the office network, although it could reach it by its address. That is not a fault. It is what the separation was for.

### Step 6: Anycast is a trick with routes

Put two servers in Madrid and Osaka, and give both the address 192.0.2.53. At both places, the router announces: "192.0.2.53 is here."

Now each router in the world hears of two ways to the same address, and takes the shorter one, as it always does. People in Lisbon arrive in Madrid, and people in Tokyo in Osaka. Nobody notices that there are two.

Nothing new was invented for it. There is no anycast bit in the packet. If Madrid fails, its announcement disappears, and everyone goes to Osaka.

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

The desk joins the group 239.1.2.3. Its card gets one more address to listen for:

```text
desk$ ip maddr show dev eth0
279:	eth0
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

`inet 239.1.2.3` is the group, and `01:00:5e:01:02:03` is its frame address. You can see how one is made from the other.

On the switch, you see the report first and then the video, sent by the laptop:

```text
sw1$ tcpdump -t -e -n igmp or udp
02:00:00:00:10:30 > 01:00:5e:00:00:16, ethertype IPv4 (0x0800), length 54: 192.168.10.30 > 224.0.0.22: igmp v3 report, 1 group record(s)
02:00:00:00:10:20 > 01:00:5e:01:02:03, ethertype IPv4 (0x0800), length 49: 192.168.10.20.53927 > 239.1.2.3.5000: UDP, length 7
```

The frame is not addressed to the desk. The laptop never learned that the desk exists.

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
    """Anycast needs no new machinery: routing already prefers the shortest way."""
    return min(alive, key=lambda site: distances[place][site])
```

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

1. Connect two switches. The camera is on one, the screens on the other. What does the first switch have to know?
2. Let the "distance" to Madrid change in the middle of a series of packets, and see which server gets which. When would that hurt?
3. Find out which groups your own machine is in, with `ip maddr` or `netstat -g`, and what each of them is for.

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
    """Anycast needs no new machinery: routing already prefers the shortest way."""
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

| What you see | Likely cause | How to check |
| --- | --- | --- |
| Video works for a few minutes, then freezes for everybody | Snooping without a querier | `tcpdump igmp`: does anyone ask? |
| The whole network is slow while the video runs | Snooping is off, or the switch cannot do it | tcpdump on a machine that did not join |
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
