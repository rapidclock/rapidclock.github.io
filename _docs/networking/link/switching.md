---
title: "Switches"
description: How a box with no configuration learns where everybody is, why it sometimes shouts, and how one wrong cable can stop a whole building. Build a switch, loop it, and fix it with a spanning tree.
level: Beginner
time: 25 min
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

1. They choose one switch as the **root**. The lowest priority number wins, and if all are equal, the lowest MAC address.
2. Every other switch finds its shortest way to the root, and keeps that port open.
3. Any port that would close a loop is **blocked**. It still listens, but it carries no traffic.

When a cable breaks, the switches notice within seconds, and a blocked port is opened. The original protocol took 30 to 50 seconds. The current one, **RSTP**, usually needs less than one.

Two practical points. If nobody sets a priority, the root is the switch with the lowest MAC address, which is often the oldest one in a cupboard, and all traffic then flows through it. Set the priority on purpose. And ports for desks should have a guard switched on that shuts the port if another switch speaks there. It is usually called **BPDU guard**, after the messages that switches exchange, and it catches the helpful person with the loose cable.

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

In the practice network, `sw1` is a Linux bridge, which is a real switch in software. After a few pings, this is its table:

```text
sw1$ bridge fdb show br br0 | grep -v permanent
02:00:00:00:10:20 dev laptop master br0
02:00:00:00:10:30 dev desk master br0
02:00:00:00:10:01 dev gw master br0
```

Three machines, three ports. The ports are named after the machines behind them, so you can read it at a glance. The phone is switched off and is not there. On a large hardware switch you would see the same three columns: address, port, network.

Now two switches with two cables between them and STP turned on. Wait a few seconds, and ask each what its ports are doing:

```text
swa$ bridge link
133: link1@if132: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 master br0 state forwarding priority 32 cost 2
135: link2@if134: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 master br0 state blocking priority 32 cost 2
```

```text
swb$ bridge link
132: link1@if133: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 master br0 state forwarding priority 32 cost 2
134: link2@if135: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 master br0 state forwarding priority 32 cost 2
```

`swb` won the election, so both its ports are `forwarding`. `swa` keeps `link1` and has put `link2` in the state `blocking`. One end is enough to break the loop.

To see a storm, build the same thing without STP in a place where it can do no harm, which is exactly what namespaces are for. The exercise is under "Take it further".

## Build it by hand

You will write a switch, connect several into a network, loop them, and then calculate a spanning tree. It is about 95 lines, and the switch itself is ten.

### Build 1: What a switch remembers

```python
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

Read it slowly, because this is the whole of Steps 2 to 4. The first line learns. The middle forwards. The last one floods. `return []` when the receiver is on the port that the frame came from: both are behind the same cable and have already heard it.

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

`limit` is there because we know what is coming. A real network has no such line.

### Build 5: A spanning tree

```python
def spanning_tree(net: Network) -> str:
    """Pick a root, keep each switch's best way to it, block the rest."""
    root = min(net.switches.values(), key=lambda s: (s.priority, s.name))
    distance, uplink, queue = {root.name: 0}, {}, deque([root.name])
    while queue:
        name = queue.popleft()
        for port, (device, far) in sorted(net.switches[name].ports.items()):
            if device in net.switches and device not in distance:
                distance[device] = distance[name] + 1
                uplink[device] = far
                queue.append(device)
    for s in net.switches.values():
        for port, (device, far) in s.ports.items():
            spare = device in net.switches and uplink.get(s.name) != port and uplink.get(device) != far
            if spare and (distance[s.name], s.name) > (distance[device], device):
                s.blocked.add(port)            # one end is enough to break the loop
    return root.name
```

Real switches have no one who sees the whole network, as this function does. Each tells its neighbours "I know a root, and it is this far away", and believes the best offer it hears. The result is the same.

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

1. Remove `link0` after the tree is built, call `spanning_tree` again, and check that D can still be reached.
2. Give `s2` the priority 4096. Which ports are blocked now?
3. In the practice network: `ip netns add` two namespaces, join them with two veth pairs, put a bridge in each with `stp_state 0`, and send one `arping`. Watch `ip -s link` count. Then delete one cable, and see how suddenly it is over.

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
    root = min(net.switches.values(), key=lambda s: (s.priority, s.name))
    distance, uplink, queue = {root.name: 0}, {}, deque([root.name])
    while queue:
        name = queue.popleft()
        for port, (device, far) in sorted(net.switches[name].ports.items()):
            if device in net.switches and device not in distance:
                distance[device] = distance[name] + 1
                uplink[device] = far
                queue.append(device)
    for s in net.switches.values():
        for port, (device, far) in s.ports.items():
            spare = device in net.switches and uplink.get(s.name) != port and uplink.get(device) != far
            if spare and (distance[s.name], s.name) > (distance[device], device):
                s.blocked.add(port)            # one end is enough to break the loop
    return root.name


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
| Short outages whenever someone plugs in a laptop | STP makes a new port wait 30 seconds | Mark ports for desks as edge ports (often called portfast) |
| An address jumps between two ports in the log ("MAC flapping") | A loop, or the same address twice | Find out what is behind both ports |
| Traffic takes a strange detour through an old switch | It was elected root | Set the priority on purpose |

## The paper behind this

{% include paper.html id="perlman-1985" %}

## Check yourself

<details class="check">
<summary>A security camera only receives commands and never sends anything. What does the switch do with frames for it?</summary>
<p>It never learns where the camera is, so it floods every frame to all ports. In practice, a camera answers something sooner or later (ARP, TCP acknowledgements), and then it is learned. A device that is really silent is flooded for ever.</p>
</details>

<details class="check">
<summary>Why does a loop of routers do less damage than a loop of switches?</summary>
<p>Routers lower the TTL of each packet, so it dies after 64 rounds at the latest, and routers do not copy packets. Frames have no TTL, and switches multiply every broadcast.</p>
</details>

<details class="check">
<summary>Two switches are joined by two 10 Gbit/s cables, with spanning tree on. How much traffic can pass between them, and how would you get more?</summary>
<p>10 Gbit/s. One of the cables is blocked. To use both, you have to make them look like a single cable to both switches. That is called bonding or link aggregation, and it is on the next page.</p>
</details>

<details class="check">
<summary>A frame arrives for an address that the table lists on the same port it came in on. Why does the switch drop it?</summary>
<p>Sender and receiver are on the same side, perhaps behind another small switch, and that switch has already delivered it. Sending it back out would only produce a second copy.</p>
</details>
