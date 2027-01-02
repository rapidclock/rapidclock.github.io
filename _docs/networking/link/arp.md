---
title: "ARP: Finding a Hardware Address"
description: IP addresses pick a machine in the world, but a cable only understands hardware addresses. ARP translates, by asking everybody. Read its table, and spot the three faults that hide in it.
level: Beginner
time: 20 min
prereqs:
  - /networking/link/ethernet/
next:
  - /networking/ip/addresses-and-subnets/
  - /networking/tools/arp/
---

## The problem

The laptop has a packet for the IP address 192.168.10.30. It knows that this machine is somewhere on its own cable. So it builds an Ethernet frame, and gets stuck on the very first field: the destination's **hardware address**. It has never heard of that machine. It has an IP address, and it needs `02:00:00:00:10:30`.

These two addresses have nothing to do with each other. One was given out by whoever runs this network, the other was burnt in by a factory. There is no formula. And there is no central list on an ordinary network, and nobody who would keep one up to date.

**How do you find the hardware address of a machine when all you have is its IP address, and nobody to ask?**

## Building the idea

### Step 1: Ask everybody

You do have a way to reach a machine without knowing its address: the broadcast. So ask everyone, and let the right one answer.

> To everyone: who has 192.168.10.30? Tell 192.168.10.20.
>
> To the laptop: 192.168.10.30 is at 02:00:00:00:10:30.

The question goes to all. The answer comes from one, and goes only to the one who asked. This is **ARP**, the Address Resolution Protocol, and there is nothing more to it. It is so old and simple (1982) that its messages do not even use IP. They sit directly in an Ethernet frame.

### Step 2: Write it down

It would be silly to ask before every packet. So the laptop keeps the answer in a table, the **ARP cache**. In Linux it is called the neighbour table.

The desk learns something as well. The question contained the laptop's IP address and hardware address, and the desk will need them for its answer. So it writes them down, and does not have to ask back.

### Step 3: Do not trust it for ever

Machines are switched off, cards are replaced, addresses move. An old entry means that frames are sent to a card which is no longer there. Nobody reports an error. They just disappear.

So entries get old. Linux gives each entry a state, and you will see these words in the table:

| State | Meaning |
| --- | --- |
| `REACHABLE` | Confirmed within about the last 30 seconds. Use it |
| `STALE` | Not confirmed lately. Still used, and checked at the next use |
| `DELAY`, `PROBE` | Being checked right now |
| `FAILED` | Asked three times, no answer |
| `PERMANENT` | Typed in by a person, never checked |

`STALE` sounds bad and is normal. Most entries of a quiet machine are stale.

macOS and the BSDs do it more simply: an entry is good for 20 minutes, and then it is asked for again.

### Step 4: For far machines, ask for the router

What if the packet is for 192.0.2.80, in a data centre? A broadcast stops at the router, so there is no use in shouting for it.

The laptop never does. It first looks in its routing table, which says "that goes through 192.168.10.1". Then it asks: **who has 192.168.10.1?** The frame goes to the router's hardware address. The packet inside is still addressed to 192.0.2.80.

So ARP is only ever about the *next* machine. If you look at the table of a laptop that has been browsing the web all day, you find one entry: the router.

### Step 5: Nobody checks

Look at the design once more. Anyone can answer. Nobody proves anything. The machine that asked believes what it hears.

That is convenient, and it makes three things possible:

1. **Moving an address on purpose.** A machine can say, without being asked, "192.168.10.1 is at my card now". This is a **gratuitous ARP**. Pairs of servers use it: when the first one dies, the second takes over its IP address and announces it, and everyone follows within a second.
2. **Two machines with the same IP address.** Both answer. Whoever is heard last (or first, depending on the system) wins, and it can change by the minute. From outside, a machine seems to work now and then.
3. **Theft.** A machine on your network claims to be the router. All your traffic goes to it, it reads what it wants and passes it on. This is **ARP spoofing**. It works against anybody on the same network, and it is one reason why everything should be encrypted, even inside the office. Better switches can check ARP messages against the addresses that DHCP gave out.

### Step 6: IPv6 does the same with another name

IPv6 has no ARP. It uses **Neighbour Discovery**, which asks the same question in an ICMPv6 message, and instead of shouting to everyone, it calls a small group that only the right machine is likely to be in. The table, the states and the faults are the same. In Linux, `ip neigh` shows both.

## What people get wrong

- **"ARP finds machines on the internet."** Only on your own network. For everything else it finds the router.
- **"No answer to ARP means that the machine is down."** Down, or in another VLAN, or it has a different address from the one you believe. But **not** a firewall: hosts answer ARP even when their firewall blocks everything. That makes it a very good test.
- **"`STALE` is an error."** It is a note to check at the next use.
- **"Destination Host Unreachable comes from the network."** Look at who says it. If it comes from your own address, it means that your own machine asked with ARP and heard nothing.

## Try it yourself

{% include viz.html type="packet-walk" to="desk" caches="cold" title="First contact" %}

1. Play it with **Tables** set to empty. Count how many frames cross the network before the ping can leave.
2. Set Tables to **already filled** and compare.
3. Set the target to **web, far away**, with empty tables. For which address does the laptop ask? And who asks for web's?
4. Choose the target **192.168.20.9, nobody**. Which machine finds out that nobody is there?

## See it for real

Start with an empty table, so that the laptop has to ask. This command forgets everything the laptop has learned on its interface:

```text
laptop$ ip neigh flush dev eth0
```

Now start `tcpdump` on the laptop in a second terminal, and send two pings to the desk in the first:

```text
laptop$ ping -c 2 192.168.10.30
PING 192.168.10.30 (192.168.10.30) 56(84) bytes of data.
64 bytes from 192.168.10.30: icmp_seq=1 ttl=64 time=11.3 ms
64 bytes from 192.168.10.30: icmp_seq=2 ttl=64 time=1.05 ms

--- 192.168.10.30 ping statistics ---
2 packets transmitted, 2 received, 0% packet loss, time 1003ms
rtt min/avg/max/mdev = 1.049/6.173/11.297/5.124 ms
```

The first reply took 11.3 ms and the second 1.05. The difference is the question. This is what crossed the cable:

```text
laptop$ tcpdump -t -e -n -i eth0 'arp or icmp'
02:00:00:00:10:20 > ff:ff:ff:ff:ff:ff, ethertype ARP (0x0806), length 42: Request who-has 192.168.10.30 tell 192.168.10.20, length 28
02:00:00:00:10:30 > 02:00:00:00:10:20, ethertype ARP (0x0806), length 42: Reply 192.168.10.30 is-at 02:00:00:00:10:30, length 28
02:00:00:00:10:20 > 02:00:00:00:10:30, ethertype IPv4 (0x0800), length 98: 192.168.10.20 > 192.168.10.30: ICMP echo request, id 3994, seq 1, length 64
02:00:00:00:10:30 > 02:00:00:00:10:20, ethertype IPv4 (0x0800), length 98: 192.168.10.30 > 192.168.10.20: ICMP echo reply, id 3994, seq 1, length 64
02:00:00:00:10:20 > 02:00:00:00:10:30, ethertype IPv4 (0x0800), length 98: 192.168.10.20 > 192.168.10.30: ICMP echo request, id 3994, seq 2, length 64
02:00:00:00:10:30 > 02:00:00:00:10:20, ethertype IPv4 (0x0800), length 98: 192.168.10.30 > 192.168.10.20: ICMP echo reply, id 3994, seq 2, length 64
```

The first line goes to `ff:ff:ff:ff:ff:ff`, and everything after it to one card. The second ping needed no question. Now try an address that nobody has, then a machine outside the office, and look at the table:

```text
laptop$ ping -c 1 192.168.10.77
PING 192.168.10.77 (192.168.10.77) 56(84) bytes of data.
From 192.168.10.20 icmp_seq=1 Destination Host Unreachable

--- 192.168.10.77 ping statistics ---
1 packets transmitted, 0 received, +1 errors, 100% packet loss, time 0ms
```

```text
laptop$ ping -c 1 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.
64 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=55.2 ms
```

(The summary of the second ping is left out.)

```text
laptop$ ip neigh
192.168.10.30 dev eth0 lladdr 02:00:00:00:10:30 REACHABLE
192.168.10.1 dev eth0 lladdr 02:00:00:00:10:01 REACHABLE
192.168.10.77 dev eth0 FAILED
fe80::ff:fe00:1001 dev eth0 lladdr 02:00:00:00:10:01 router STALE
```

- `.30` was confirmed a moment ago.
- `.1` is the router. It is there because of the ping to 192.0.2.80, which itself is nowhere in the table.
- `.77` was asked for three times and has `FAILED`. The error message above came from `192.168.10.20`: the laptop's own address.
- The last line is an IPv6 neighbour. The router announces itself, so the laptop knows it without asking.

### Two machines with one address

Let a second machine take the desk's address: `sudo ./netlab.sh break duplicate-ip`. `arping` asks with ARP and shows every answer:

```text
laptop$ arping -c 3 -I eth0 192.168.10.30
ARPING 192.168.10.30 from 192.168.10.20 eth0
Unicast reply from 192.168.10.30 [02:00:00:00:10:40]  4.858ms
Unicast reply from 192.168.10.30 [02:00:00:00:10:30]  6.334ms
Unicast reply from 192.168.10.30 [02:00:00:00:10:30]  1.034ms
Unicast reply from 192.168.10.30 [02:00:00:00:10:30]  0.885ms
Sent 3 probes (1 broadcast(s))
Received 4 response(s)
```

Three questions, four answers. The first question went to everyone, and two cards answered it: `...10:40` and `...10:30`. arping sent the other two questions only to the card that answered last. **If you ever see two different hardware addresses in answers to one question, you have found your fault.**

Which of the two does the laptop talk to? Empty the table, send one ping, and look:

```text
laptop$ ip neigh flush dev eth0
laptop$ ping -c 1 192.168.10.30
64 bytes from 192.168.10.30: icmp_seq=1 ttl=64 time=4.51 ms
laptop$ ip neigh show 192.168.10.30
192.168.10.30 dev eth0 lladdr 02:00:00:00:10:40 REACHABLE
```

(Only the line with the answer is shown.) The ping was answered, and by the wrong machine. Nothing on the laptop reports an error.

In the lab, the map says that `...10:40` is the phone. In a real office you have a hardware address and no idea where that device stands. The switch knows, because it [remembers behind which port it has seen each address](/networking/link/switching/):

```text
sw1$ bridge fdb show | grep 10:40
02:00:00:00:10:40 dev phone master br0
```

It is behind the port `phone`. On a switch that you buy, the command is usually `show mac address-table`, the port has a number, and the number leads you along the cable to a room. The first half of the address helps too: it names the maker of the card, and "that is a printer" is often enough.

The repair is on the machine that took the address. It has to give it back, and the neighbours have to forget what they learned:

```text
phone$ ip addr del 192.168.10.30/24 dev eth0
laptop$ ip neigh flush dev eth0
```

`sudo ./netlab.sh check` says whether the office is healthy again.

A machine can also ask **before** it takes an address. With `-D`, arping asks "does anybody have this?" without claiming to be anyone (`from 0.0.0.0`), and its exit code is 1 when somebody answers:

```text
laptop$ arping -D -c 2 -I eth0 192.168.10.30; echo "exit code $?"
ARPING 192.168.10.30 from 0.0.0.0 eth0
Unicast reply from 192.168.10.30 [02:00:00:00:10:30]  4.748ms
Sent 1 probes (1 broadcast(s))
Received 1 response(s)
exit code 1
```

For a free address such as 192.168.10.99 it prints `Received 0 response(s)` and `exit code 0`. [DHCP](/networking/services/dhcp/) clients ask this question before they use an address that they were given.

### Change the table yourself

Three commands change the table, and each one is the cause or the repair of a real fault. Bring the office back to health first: `sudo ./netlab.sh fix`.

**An entry that never gets old.** Somebody once typed the desk's hardware address in by hand, and then the desk got a new card. Do the same with a wrong address:

```text
laptop$ ip neigh replace 192.168.10.30 lladdr 02:00:00:00:10:99 dev eth0 nud permanent
laptop$ ping -c 2 -W 1 192.168.10.30
PING 192.168.10.30 (192.168.10.30) 56(84) bytes of data.

--- 192.168.10.30 ping statistics ---
2 packets transmitted, 0 received, 100% packet loss, time 1023ms

laptop$ ip neigh show 192.168.10.30
192.168.10.30 dev eth0 lladdr 02:00:00:00:10:99 PERMANENT
```

There is no `Destination Host Unreachable` this time. The laptop has an address, so it sends, and nobody takes the frame. `PERMANENT` is the word to look for: such an entry is never asked for again, and never corrected by what the laptop hears. (If you have deleted it and it is back after a restart, then a file sets it each time. Search for both addresses: `sudo grep -rn '192.168.10.30\|02:00:00:00:10:99' /etc`. In the files of systemd-networkd, such an entry has the heading `[Neighbor]`.) Delete it, and the laptop asks like everyone else:

```text
laptop$ ip neigh del 192.168.10.30 dev eth0
laptop$ ping -c 1 192.168.10.30
64 bytes from 192.168.10.30: icmp_seq=1 ttl=64 time=1.62 ms
laptop$ ip neigh show 192.168.10.30
192.168.10.30 dev eth0 lladdr 02:00:00:00:10:30 REACHABLE
```

**A replaced card.** Let a ping run from the laptop to the desk, one a second for 75 seconds. After five seconds, give the desk's card another hardware address. That is what a replaced card looks like to the neighbours:

```text
desk$ ip link set eth0 address 02:00:00:00:10:31
```

This is what the laptop's ping says at the end:

```text
laptop$ ping -c 75 -i 1 -W 1 192.168.10.30
75 packets transmitted, 44 received, 41.3333% packet loss, time 75254ms
```

(Only the summary is shown.) Pings 1 to 5 were answered, pings 6 to 36 were lost, and from ping 37 on everything worked again. For 31 seconds the laptop sent frames to a card that no longer exists, with no error. Then its entry got old, it asked that card three times, gave up, and asked everyone. Nobody repaired anything. On Linux the wait can be close to a minute: an entry counts as confirmed for 15 to 45 seconds, then come five seconds of patience and three questions to the old card. Some routers keep an entry for four hours.

**The announcement.** The desk can end that wait itself, by saying to everyone, without being asked, where its address is now. Do it once more, and this time let the desk announce itself five seconds after the change:

```text
desk$ ip link set eth0 address 02:00:00:00:10:32
desk$ arping -U -c 1 -I eth0 192.168.10.30
ARPING 192.168.10.30 from 192.168.10.30 eth0
Sent 1 probes (1 broadcast(s))
Received 0 response(s)
```

```text
laptop$ ping -c 16 -i 1 -W 1 192.168.10.30
PING 192.168.10.30 (192.168.10.30) 56(84) bytes of data.
64 bytes from 192.168.10.30: icmp_seq=1 ttl=64 time=0.668 ms
64 bytes from 192.168.10.30: icmp_seq=2 ttl=64 time=0.693 ms
64 bytes from 192.168.10.30: icmp_seq=3 ttl=64 time=0.562 ms
64 bytes from 192.168.10.30: icmp_seq=4 ttl=64 time=0.439 ms
64 bytes from 192.168.10.30: icmp_seq=5 ttl=64 time=0.402 ms
64 bytes from 192.168.10.30: icmp_seq=11 ttl=64 time=1.64 ms
64 bytes from 192.168.10.30: icmp_seq=12 ttl=64 time=1.10 ms
64 bytes from 192.168.10.30: icmp_seq=13 ttl=64 time=0.552 ms
64 bytes from 192.168.10.30: icmp_seq=14 ttl=64 time=0.599 ms
64 bytes from 192.168.10.30: icmp_seq=15 ttl=64 time=0.391 ms
64 bytes from 192.168.10.30: icmp_seq=16 ttl=64 time=0.379 ms

--- 192.168.10.30 ping statistics ---
16 packets transmitted, 11 received, 31.25% packet loss, time 15143ms
rtt min/avg/max/mdev = 0.379/0.674/1.635/0.360 ms
laptop$ ip neigh show 192.168.10.30
192.168.10.30 dev eth0 lladdr 02:00:00:00:10:32 REACHABLE
```

Pings 6 to 10 are missing, and ping 11 is the first one after the announcement. `-U` is the gratuitous ARP from Step 5. `Received 0 response(s)` is right: nobody is meant to answer an announcement. Some systems send one by themselves when an interface comes up. The Linux kernel does not, so there it depends on the program that sets up the network. When a machine is unreachable for a while after a replacement or a move, this command on that machine, or `ip neigh flush dev eth0` on the neighbour that cannot reach it, ends the wait.

`sudo ./netlab.sh fix` gives the desk its old card back.

## Build it by hand

You will build a small network with ARP, and then replace a card, duplicate an address and steal traffic. It is about 90 lines, and half of them are experiments.

### Build 1: A machine

```python
EVERYONE = "ff:ff:ff:ff:ff:ff"


class Machine:
    def __init__(self, name: str, ip: str, mac: str) -> None:
        self.name, self.ip, self.mac = name, ip, mac
        self.cache: dict[str, tuple[str, int]] = {}          # ip -> (mac, when we heard)
        self.received: list[str] = []
```

### Build 2: The question

```python
class Network:
    """One broadcast domain. Everything sent to everyone reaches everyone."""

    def __init__(self, *machines: Machine) -> None:
        self.machines = list(machines)
        self.now = 0
        self.broadcasts = 0

    def ask(self, sender: Machine, ip: str) -> str | None:
        """ARP: who has this address?"""
        self.broadcasts += 1
        answer = None
        for m in self.machines:
            if m is sender:
                continue
            if sender.ip in m.cache:                         # they learn from the question
                m.cache[sender.ip] = (sender.mac, self.now)
            if m.ip == ip:
                m.cache[sender.ip] = (sender.mac, self.now)
                answer = m.mac                               # if two answer, the last one wins
        if answer:
            sender.cache[ip] = (answer, self.now)
        return answer
```

Everyone hears it. The machine with that address answers and learns who asked. Those who already have an entry for the sender update it. Nobody checks whether the answer is true.

### Build 3: Sending

A second method for `Network`. It goes below `ask`, indented in the same way:

```python
    def send(self, sender: Machine, ip: str, text: str, fresh: int = 60) -> str:
        known = sender.cache.get(ip)
        if not known or self.now - known[1] > fresh:
            sender.cache.pop(ip, None)
            if not self.ask(sender, ip):
                return "Destination Host Unreachable"
            known = sender.cache[ip]
        for m in self.machines:
            if m.mac == known[0]:
                m.received.append(text)
                return f"{m.name} received it" + ("" if m.ip == ip else f", but it was for {ip}")
        return "sent, and nobody took it"
```

This is what the kernel does for each packet on the local network: a look in the table, a question if necessary, and then a frame to whatever card the table says. The last lines are the interesting ones. The frame goes to the *card*, whether or not that is the right machine.

### Build 4: An announcement

The third method of `Network`, below `send`:

```python
    def announce(self, sender: Machine, ip: str) -> None:
        """A message nobody asked for: 'this address is at my card'."""
        for m in self.machines:
            if m is not sender and ip in m.cache:
                m.cache[ip] = (sender.mac, self.now)
```

Only machines that already have an entry for the address change it. That is what Linux does with the announcement you sent in the lab.

### Build 5: Five situations

These lines are not part of the class, so they start at the left edge again.

```python
laptop = Machine("laptop", "192.168.10.20", "02:00:00:00:10:20")
desk = Machine("desk", "192.168.10.30", "02:00:00:00:10:30")
router = Machine("router", "192.168.10.1", "02:00:00:00:10:01")
lan = Network(laptop, desk, router)

print("first packet: ", lan.send(laptop, desk.ip, "hello"), "after", lan.broadcasts, "question")
print("second packet:", lan.send(laptop, desk.ip, "again"), "after", lan.broadcasts, "question")
print("the answer:   ", lan.send(desk, laptop.ip, "hi"), "after", lan.broadcasts, "question")
print("nobody there: ", lan.send(laptop, "192.168.10.77", "hello?"))

print("\nthe desk's card is replaced")
desk.mac = "02:00:00:00:10:31"
print("right away:   ", lan.send(laptop, desk.ip, "hello"))
lan.now += 61
print("a minute on:  ", lan.send(laptop, desk.ip, "hello"))

print("\na second machine takes the desk's address")
lan.machines.append(Machine("phone", desk.ip, "02:00:00:00:10:40"))
lan.now += 61
print("the laptop:   ", lan.send(laptop, desk.ip, "for the desk"))

print("\nan attacker announces that it is the router")
lan.machines.pop()
thief = Machine("thief", "192.168.10.66", "02:00:00:00:10:66")
lan.machines.append(thief)
lan.send(laptop, router.ip, "before")
lan.announce(thief, router.ip)
print("the laptop:   ", lan.send(laptop, router.ip, "my password"))
print("the thief has:", thief.received)
```

Put the five pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 5 inside `if __name__ == "__main__":`.

### Check it

```text
first packet:  desk received it after 1 question
second packet: desk received it after 1 question
the answer:    laptop received it after 1 question
nobody there:  Destination Host Unreachable

the desk's card is replaced
right away:    sent, and nobody took it
a minute on:   desk received it

a second machine takes the desk's address
the laptop:    phone received it

an attacker announces that it is the router
the laptop:    thief received it, but it was for 192.168.10.1
the thief has: ['my password']
```

- One question is enough for both directions.
- After the card is replaced, "sent, and nobody took it". There is no error, only silence, until the entry gets old. **An outage that heals itself after a minute or so is often an ARP entry.**
- In the last part, the thief receives a password that was meant for the router, because it said so.
- **Break it on purpose:** change `fresh` to 3600 and run it again. The laptop keeps talking to the dead card for an hour. Caches that never forget are worse than none.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Let the machines refuse an announcement for an address whose entry is less than 30 seconds old. Does that stop the thief? For how long? (For 30 seconds, once. Let the laptop send a packet a second for ten minutes while the thief announces once a second. In every second the thief announces first, and then the laptop sends. Without the rule the router gets 1 packet, the one before the first announcement, and the thief 599. With the rule the router gets 30 and the thief 570, because from then on the rule protects the thief's entry. If your thief announces after the laptop's packet and not before it, the numbers shift by one.)
2. Let the thief pass everything on to the router. Now the laptop notices nothing at all. How could it find out? (The router has `['before', 'my password']` and the thief has `['my password']`. Two things give it away. The laptop's entry for the router is not the hardware address on the router's label. And once the laptop has talked to the thief's own address, its table has one card for two addresses: `{'02:00:00:00:10:66': ['192.168.10.1', '192.168.10.66']}`. Encryption is the protection that works even when nobody looks.)
3. Send ARP for real: `sudo ./netlab.sh run laptop arping -c 3 -I eth0 192.168.10.1`, and watch it on the router with `sudo ./netlab.sh run gw tcpdump -t -e -n -i eth0 arp`. (Three questions and three answers. Only the first question goes to `ff:ff:ff:ff:ff:ff`. arping sends the second and the third straight to the card that answered, `02:00:00:00:10:01`. If you have sent a ping through the router just before, one more pair appears: the router asks the laptop's card `who-has 192.168.10.20`, to confirm its own entry.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
class CarefulNetwork(Network):
    """1. An entry younger than 30 seconds cannot be announced away."""

    def announce(self, sender: Machine, ip: str) -> None:
        for m in self.machines:
            if m is sender or ip not in m.cache:
                continue
            if self.now - m.cache[ip][1] >= 30:
                m.cache[ip] = (sender.mac, self.now)


def ten_minutes(lan: Network) -> tuple[int, int]:
    """The laptop sends one packet a second. The thief announces
    once a second as well. Who gets how many of the 600 packets?"""
    laptop, router, thief = lan.machines
    for second in range(600):
        lan.now = second
        lan.announce(thief, router.ip)
        lan.send(laptop, router.ip, "a packet")
    return len(router.received), len(thief.received)


def office() -> list[Machine]:
    return [Machine("laptop", "192.168.10.20", "02:00:00:00:10:20"),
            Machine("router", "192.168.10.1", "02:00:00:00:10:01"),
            Machine("thief", "192.168.10.66", "02:00:00:00:10:66")]


def passing_on(lan: Network, thief: Machine, real: Machine) -> None:
    """2. The thief reads everything, and then gives it to the router."""
    for text in thief.received:
        if text not in real.received:
            real.received.append(text)


def one_card_twice(machine: Machine) -> dict[str, list[str]]:
    """Hardware addresses that the table has for more than one address."""
    seen: dict[str, list[str]] = {}
    for ip, (mac, _) in machine.cache.items():
        seen.setdefault(mac, []).append(ip)
    return {mac: ips for mac, ips in seen.items() if len(ips) > 1}


if __name__ == "__main__":
    print("1. packets for the router and for the thief, in ten minutes")
    print("   as the page has it: ", ten_minutes(Network(*office())))
    print("   with the new rule:  ", ten_minutes(CarefulNetwork(*office())))

    print("2. the thief passes everything on")
    laptop, router, thief = office()
    lan = Network(laptop, router, thief)
    lan.send(laptop, router.ip, "before")
    lan.announce(thief, router.ip)
    lan.send(laptop, router.ip, "my password")
    passing_on(lan, thief, router)
    print("   the router has:", router.received)
    print("   the thief has: ", thief.received)
    written_down = "02:00:00:00:10:01"       # from the label on the router
    print("   the table is wrong:", laptop.cache[router.ip][0] != written_down)
    lan.send(laptop, thief.ip, "hello")      # the thief's own address
    print("   one card, two addresses:", one_card_twice(laptop))
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
send(packet):
  next = the destination if it is on my network, else my router
  if table has no fresh entry for next:
    to everyone: "who has next? tell me"
    wait up to 1 second, three times
    no answer: tell the program "host unreachable"
    answer: table[next] = its hardware address, now
  put the packet in a frame for table[next]

when I hear "who has X? tell S":
  if X is my address: note S, and answer "X is at my card"
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
EVERYONE = "ff:ff:ff:ff:ff:ff"


class Machine:
    def __init__(self, name: str, ip: str, mac: str) -> None:
        self.name, self.ip, self.mac = name, ip, mac
        self.cache: dict[str, tuple[str, int]] = {}          # ip -> (mac, when we heard)
        self.received: list[str] = []


class Network:
    """One broadcast domain. Everything sent to everyone reaches everyone."""

    def __init__(self, *machines: Machine) -> None:
        self.machines = list(machines)
        self.now = 0
        self.broadcasts = 0

    def ask(self, sender: Machine, ip: str) -> str | None:
        """ARP: who has this address?"""
        self.broadcasts += 1
        answer = None
        for m in self.machines:
            if m is sender:
                continue
            if sender.ip in m.cache:                         # they learn from the question
                m.cache[sender.ip] = (sender.mac, self.now)
            if m.ip == ip:
                m.cache[sender.ip] = (sender.mac, self.now)
                answer = m.mac                               # if two answer, the last one wins
        if answer:
            sender.cache[ip] = (answer, self.now)
        return answer


    def send(self, sender: Machine, ip: str, text: str, fresh: int = 60) -> str:
        known = sender.cache.get(ip)
        if not known or self.now - known[1] > fresh:
            sender.cache.pop(ip, None)
            if not self.ask(sender, ip):
                return "Destination Host Unreachable"
            known = sender.cache[ip]
        for m in self.machines:
            if m.mac == known[0]:
                m.received.append(text)
                return f"{m.name} received it" + ("" if m.ip == ip else f", but it was for {ip}")
        return "sent, and nobody took it"


    def announce(self, sender: Machine, ip: str) -> None:
        """A message nobody asked for: 'this address is at my card'."""
        for m in self.machines:
            if m is not sender and ip in m.cache:
                m.cache[ip] = (sender.mac, self.now)


if __name__ == "__main__":
    laptop = Machine("laptop", "192.168.10.20", "02:00:00:00:10:20")
    desk = Machine("desk", "192.168.10.30", "02:00:00:00:10:30")
    router = Machine("router", "192.168.10.1", "02:00:00:00:10:01")
    lan = Network(laptop, desk, router)

    print("first packet: ", lan.send(laptop, desk.ip, "hello"), "after", lan.broadcasts, "question")
    print("second packet:", lan.send(laptop, desk.ip, "again"), "after", lan.broadcasts, "question")
    print("the answer:   ", lan.send(desk, laptop.ip, "hi"), "after", lan.broadcasts, "question")
    print("nobody there: ", lan.send(laptop, "192.168.10.77", "hello?"))

    print("\nthe desk's card is replaced")
    desk.mac = "02:00:00:00:10:31"
    print("right away:   ", lan.send(laptop, desk.ip, "hello"))
    lan.now += 61
    print("a minute on:  ", lan.send(laptop, desk.ip, "hello"))

    print("\na second machine takes the desk's address")
    lan.machines.append(Machine("phone", desk.ip, "02:00:00:00:10:40"))
    lan.now += 61
    print("the laptop:   ", lan.send(laptop, desk.ip, "for the desk"))

    print("\nan attacker announces that it is the router")
    lan.machines.pop()
    thief = Machine("thief", "192.168.10.66", "02:00:00:00:10:66")
    lan.machines.append(thief)
    lan.send(laptop, router.ip, "before")
    lan.announce(thief, router.ip)
    print("the laptop:   ", lan.send(laptop, router.ip, "my password"))
    print("the thief has:", thief.received)
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check |
| --- | --- | --- |
| `Destination Host Unreachable` from your own address | Nobody answers ARP | `ip neigh` shows `FAILED`. Machine off, wrong address, wrong VLAN |
| Works, stops, works, on one machine | Two machines with its address | [arping](/networking/tools/arp/) and look for two hardware addresses. Repair: one of the two gets another address, then `ip neigh flush dev eth0` on the neighbours |
| Unreachable for a minute or more after a replacement | Old entries on the neighbours | `ip neigh flush dev eth0` on one of them. If that helps, you know. Or announce the new card from the replaced machine: `arping -U -c 1 -I eth0 ITS-ADDRESS` |
| Everyone on a floor is suddenly slow, the router's entry changed | A machine claims to be the router | Compare the router's real hardware address with the table |
| One machine cannot reach the router, all others can | A permanent, wrong entry | `ip neigh` shows `PERMANENT`. Repair: `ip neigh del ADDRESS dev eth0` |

## Check yourself

<details class="check">
<summary>Your laptop has talked to 200 websites today. How many entries does its ARP table have, and for whom?</summary>
<p>One that matters: the router. Perhaps a few more for a printer or a neighbour. The websites are outside, and for them the laptop only ever needed the router's hardware address.</p>
</details>

<details class="check">
<summary>A server does not answer ping. In your ARP table its entry says REACHABLE, with a hardware address. What do you know?</summary>
<p>The machine is on, connected, in your VLAN, and has this address: it answered ARP a moment ago. So something above drops the ping, most likely its own firewall. Try the port that you really need.</p>
</details>

<details class="check">
<summary>A database server fails, and its twin takes over the same IP address. Some clients follow at once, one keeps failing for minutes. Why?</summary>
<p>The twin announced the address with a gratuitous ARP, and most machines updated their tables. One did not, because the announcement was lost or because it ignores messages it did not ask for. It keeps sending to the dead card until its entry expires.</p>
</details>

<details class="check">
<summary>Why does ARP need a broadcast for the question but not for the answer?</summary>
<p>When you ask, you do not know who has the address, so you must reach all of them. The question carries the asker's own hardware address, so the answer can go straight back.</p>
</details>
