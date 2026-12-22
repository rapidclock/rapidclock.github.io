---
title: "Wi-Fi"
description: Why a 600 Mbit/s connection delivers 50, why one far-away laptop slows down everybody, and how to read a signal in dBm. Learn to ask whether Wi-Fi is the problem before you blame the internet.
level: Intermediate
time: 25 min
prereqs:
  - /networking/link/ethernet/
next:
  - /networking/ip/addresses-and-subnets/
---

## The problem

A meeting room, twenty people, one access point on the ceiling. Everyone's laptop shows full bars and "600 Mbit/s". The video call stutters. Someone plugs a cable into the wall, and on that laptop the call is perfect.

On a cable, a switch gives each machine its own lane. Radio has no lanes. Everybody in the room shares the same air, and if two talk at once, nobody is understood. There is no switch in the air to sort them out, and a device cannot even hear a collision, because its own transmitter drowns out everything else.

**How can many devices share one channel fairly, when nobody is in charge and nobody can hear what goes wrong?** The answer explains nearly everything strange about Wi-Fi: why it is slower than it says, why it gets worse with more people, and why the laptop in the corridor is everybody's problem.

## Building the idea

### Step 1: The words

- **Access point**, or AP: the box on the ceiling. It is a bridge between the air and a cable.
- **SSID**: the name of the network, "Harbor". Ten access points may use the same name.
- **BSSID**: the hardware address of one access point. This is how you know *which* of the ten you are talking to.
- **Channel**: a slice of radio frequency. Two networks on the same channel share the air, even if they have different names and owners.
- **Band**: 2.4 GHz goes through walls and has room for only three channels that do not overlap (1, 6 and 11), shared with every neighbour. 5 GHz and 6 GHz have many more channels and reach less far.

To join, a laptop listens for the announcements that access points make about ten times a second, picks one, and **associates** with it. Then both prove that they know the password, without sending it, and agree on a key. That is WPA2 or WPA3. Only then do ordinary things like DHCP begin.

### Step 2: Listen, wait at random, then talk

Nobody is in charge, so the devices follow a rule of politeness:

1. Listen. If someone is talking, wait until it is quiet.
2. Then wait a little longer, for a **random** number of tiny steps.
3. If it is still quiet, talk.

Why the random wait? Think of ten people waiting for the end of a sentence. If all of them start in the first moment of silence, they always collide. With random waits, somebody is usually first, and the others hear it and hold back.

And because a device cannot hear a collision, the receiver confirms every frame with a short **acknowledgement**. No acknowledgement means that it was lost, so send it again, and next time choose the random wait from a range twice as large. The full name of this is CSMA/CA, carrier sense multiple access with collision avoidance.

Compare this with Ethernet, which never repeats anything. **Wi-Fi repairs its own losses, so a bad signal does not show up as lost packets. It shows up as delay.**

### Step 3: The price of a turn

Every turn has a fixed cost: the silence, the random wait, a slow opening signal so that even old devices understand that someone is talking, and the acknowledgement. Together that is about 200 microseconds.

At 600 Mbit/s, the 1,500 bytes themselves take 20. So the packet needs 20 microseconds and the politeness 200, and the 600 Mbit/s link delivers **54**. That is the first line of the program's output below.

The way out is to send more per turn. Modern Wi-Fi collects dozens of packets and sends them in one go, and at 40 packets per turn the same link delivers 480 Mbit/s. This works for downloads. A video call sends one small packet every 20 ms and has nothing to collect.

As a rule of thumb, expect half of the number your laptop shows, and that is for all the devices together.

### Step 4: The far laptop

Close to the access point, a device can use fast, dense signals. Far away, only slow and sturdy ones get through. Your laptop changes its speed all the time to match.

Now put one laptop in the corridor, at 6 Mbit/s, next to three at 600. The rule gives everyone the same number of **turns**. But the slow one needs 2,000 microseconds for its packet, a hundred times as long.

| | Each near laptop | The far laptop |
| --- | --- | --- |
| Without the far one | 19 Mbit/s | |
| With it | 3.7 Mbit/s | 3.4 Mbit/s |
| Share of the air | 5% | 79% |

**In Wi-Fi, the scarce thing is not megabits. It is time in the air.** Everyone has been pulled down to the speed of the slowest. So the cure for a slow meeting room can be an access point in the corridor.

### Step 5: Those who cannot hear each other

The whole scheme rests on listening. Put one laptop at the left end of a building, one at the right end, and the access point in the middle. Both hear the access point. They do not hear each other. So each thinks that the air is free, and they talk over one another. This is the **hidden node** problem. In the program, two devices that hear each other get about 45 Mbit/s each. The same two, when they do not, get PLACE, because they keep interrupting each other and one of them ends up waiting much longer than the other.

### Step 6: Read a signal

Signal strength is given in **dBm**, a negative number, where closer to zero is stronger. The scale is logarithmic: 10 less is a tenth of the power.

| Signal | What to expect |
| --- | --- |
| -30 to -50 dBm | Right next to it. As good as it gets |
| -60 dBm | Good for everything |
| -67 dBm | The usual limit for calls and video |
| -75 dBm | Slow, with pauses |
| -80 dBm and below | Barely connected |

The bars on the screen hide this. So does the fact that your laptop decides for itself when to change to a nearer access point, called **roaming**, and many hold on to the old one for much too long. If the BSSID is one from two rooms away, that is your answer. Turn Wi-Fi off and on.

## What people get wrong

- **"Full bars, so Wi-Fi is not the problem."** The bars show how loud the access point is. They say nothing about how many others are talking.
- **"600 Mbit/s means that I get 600."** It is the speed of the signal during your turn. Half of it is a good result, and you share it.
- **"More transmit power helps."** The access point can shout. Your phone cannot shout back.
- **"Wi-Fi problems show up as packet loss."** Usually as jumping delay, because the loss is repaired underneath.
- **"The internet is slow."** Measure to your own router first. If ping to 192.168.10.1 jumps between 2 and 300 ms, the internet has nothing to do with it.

## Try it yourself

{% include viz.html type="wifi-air" title="Taking turns in the air" %}

1. Run it with **three laptops near the access point**. Look at the gaps between the turns: that is waiting.
2. Set **Packets per turn** to 1, and then to 32. Watch the total at the end.
3. Choose **two near, one far away**. Who uses the air? Who gets how much?
4. Choose **two that cannot hear each other**. Now a second one starts in the middle of the first one's turn.

## See it for real

Linux can simulate Wi-Fi radios, with the real Wi-Fi code on top. In a scan, this is an access point:

```text
sta$ iw dev wlan1 scan
BSS 02:00:00:00:00:00(on wlan1)
	last seen: 1835.901s [boottime]
	TSF: 1797978607411812 usec (20809d, 22:30:07)
	freq: 5180.0
	beacon interval: 100 TUs
	capability: ESS Privacy (0x0011)
	signal: -27.00 dBm
	last seen: 13226 ms ago
	SSID: Harbor
	Supported rates: 6.0* 9.0 12.0* 18.0 24.0* 36.0 48.0 54.0
	DS Parameter set: channel 36
	TIM: DTIM Count 0 DTIM Period 2 Bitmap Control 0x0 Bitmap[0] 0x0
	RSN:	 * Version: 1
		 * Group cipher: CCMP
		 * Pairwise ciphers: CCMP
```

Read: the BSSID, the frequency (5180 MHz is channel 36), the signal, the name, and `RSN`, which is WPA2. The log of a laptop that joins shows the order of events:

```text
sta$ grep wlan1 /tmp/wpa.log
wlan1: SME: Trying to authenticate with 02:00:00:00:00:00 (SSID='Harbor' freq=5180 MHz)
wlan1: Trying to associate with 02:00:00:00:00:00 (SSID='Harbor' freq=5180 MHz)
wlan1: Associated with 02:00:00:00:00:00
wlan1: WPA: Key negotiation completed with 02:00:00:00:00:00 [PTK=CCMP GTK=CCMP]
wlan1: CTRL-EVENT-CONNECTED - Connection to 02:00:00:00:00:00 completed [id=0 id_str=]
```

If it stops after "Associated", the password is wrong. If all five lines are there and you still have no address, Wi-Fi is fine and the fault is in DHCP.

And the connection itself:

```text
sta$ iw dev wlan1 link
Connected to 02:00:00:00:00:00 (on wlan1)
	SSID: Harbor
	freq: 5180.0
	RX: 9039 bytes (91 packets)
	TX: 1143 bytes (11 packets)
	signal: -27 dBm
	rx bitrate: 6.0 MBit/s
	tx bitrate: 26.0 MBit/s VHT-MCS 0 VHT-NSS 4
	bss flags: short-slot-time
	dtim period: 2
	beacon int: 100
```

`signal` is what you compare with the table above. `tx bitrate` is the speed of the last turn, and changes from second to second. On a Mac, hold the Option key and click the Wi-Fi symbol for the same numbers, or run `sudo wdutil info`.

## Build it by hand

You will simulate devices that follow the rule of Step 2, and measure what each one gets. It is about 80 lines.

### Build 1: The length of a turn

```python
SLOT = 9                       # microseconds: the unit of waiting
LISTEN = 34                    # silence needed before anyone may start counting
PREAMBLE = 40                  # wake-up signal in front of every frame
ANSWER = 16 + 44               # pause, then the receiver's acknowledgement


def airtime(size: int, mbit: float) -> float:
    return PREAMBLE + size * 8 / mbit + ANSWER
```

The numbers are those of 5 GHz Wi-Fi, a little simplified. A slot is 9 microseconds: the time in which every device can notice that another has started.

### Build 2: A device

```python
class Device:
    def __init__(self, name: str, mbit: float, hears: set[str] | None = None) -> None:
        self.name, self.mbit, self.hears = name, mbit, hears   # hears None: hears everybody
        self.window, self.tries = 16, 0
        self.wait = random.randrange(self.window)
        self.sent = self.collided = 0
        self.air = 0.0

    def again(self, success: bool) -> None:
        """Choose a new number of slots to wait. Wait longer after a collision."""
        self.tries = 0 if success or self.tries == 7 else self.tries + 1    # give up after 7
        self.window = min(16 * 2 ** self.tries, 1024)
        self.wait = random.randrange(self.window)
```

After each failure the range doubles: 16, 32, 64, up to 1,024. After seven failed repeats it gives up, and the packet is really lost. The doubling is called **exponential backoff**, and you will find it again in TCP and in every good client that retries.

### Build 3: The air

```python
def simulate(devices: list[Device], seconds: float, size: int = 1500) -> None:
    now, end = 0.0, seconds * 1e6
    while now < end:
        step = min(d.wait for d in devices)
        for d in devices:
            d.wait -= step
        ready = [d for d in devices if d.wait == 0]
        long = max(airtime(size, d.mbit) for d in ready)
        for other in devices:                    # someone who cannot hear it starts talking too
            deaf = other.hears is not None and all(r.name not in other.hears for r in ready)
            if other not in ready and deaf and other.wait * SLOT < long:
                ready.append(other)
        now += LISTEN + step * SLOT + long
        for d in ready:
            d.air += airtime(size, d.mbit)
            if len(ready) == 1:
                d.sent += 1
            else:
                d.collided += 1
            d.again(success=len(ready) == 1)
```

Everyone counts down together. Whoever reaches zero first talks. If two reach it at once, it is a collision. The `deaf` part is Step 5: a device that cannot hear the one who is talking keeps counting, and may start in the middle.

### Build 4: Measure

```python
def report(title: str, devices: list[Device], packets: int = 1, seconds: float = 5.0) -> None:
    simulate(devices, seconds, 1500 * packets)
    print(title)
    for d in devices:
        speed = d.sent * packets * 12000 / seconds / 1e6
        lost = d.collided / max(1, d.sent + d.collided)
        print(f"  {d.name:8} link {d.mbit:4.0f}   gets {speed:5.1f} Mbit/s   {d.air / seconds / 1e6:4.0%} of the air   {lost:4.0%} collided")
random.seed(4)
report("one laptop, alone", [Device("near", 600)])
report("the same, 40 packets per turn", [Device("near", 600)], packets=40)
report("three laptops, all near", [Device(f"near{i}", 600) for i in (1, 2, 3)])
report("three near, one far away", [Device(f"near{i}", 600) for i in (1, 2, 3)] + [Device("far", 6)])
crowd = [Device(f"p{i}", 600) for i in range(30)]
simulate(crowd, 5.0)
print(f"thirty near: all together {sum(d.sent for d in crowd) * 12000 / 5e6:.1f} Mbit/s, "
      f"{sum(d.collided for d in crowd) / sum(d.sent + d.collided for d in crowd):.0%} collided")
report("two that hear each other", [Device("left", 100), Device("right", 100)], packets=32)
report("two that do not", [Device("left", 100, hears=set()), Device("right", 100, hears=set())], packets=32)
```

### Check it

```text
one laptop, alone
  near     link  600   gets  54.1 Mbit/s    54% of the air     0% collided
the same, 40 packets per turn
  near     link  600   gets 479.7 Mbit/s    90% of the air     0% collided
three laptops, all near
  near1    link  600   gets  19.0 Mbit/s    23% of the air    19% collided
  near2    link  600   gets  19.5 Mbit/s    24% of the air    19% collided
  near3    link  600   gets  19.4 Mbit/s    24% of the air    19% collided
three near, one far away
  near1    link  600   gets   3.8 Mbit/s     5% of the air    23% collided
  near2    link  600   gets   3.7 Mbit/s     5% of the air    24% collided
  near3    link  600   gets   3.6 Mbit/s     5% of the air    24% collided
  far      link    6   gets   3.4 Mbit/s    79% of the air    24% collided
thirty near: all together 47.8 Mbit/s, 53% collided
two that hear each other
  left     link  100   gets  46.2 Mbit/s    53% of the air    10% collided
  right    link  100   gets  44.2 Mbit/s    51% of the air    11% collided
two that do not
  left     link  100   gets  47.8 Mbit/s    65% of the air    25% collided
  right    link  100   gets  28.6 Mbit/s    46% of the air    35% collided
```

- Line 1 is the price of a turn, and line 2 is the cure.
- Four laptops, one of them slow: all four end up between 3 and 4 Mbit/s, and one uses 79% of the air.
- Thirty laptops together get less than one alone, and half of all their attempts collide.
- **Break it on purpose:** let `again` always choose from 16, whatever happened. Three laptops hardly notice. For the thirty, the share of collisions climbs. The doubling is what keeps a crowd from choking.

### Take it further

1. Give the far laptop 40 packets per turn and the others 1. How bad does it get? Then limit everyone to the same *time* per turn instead of the same number of packets. This is called airtime fairness, and good access points do it.
2. Make a device that cheats and always chooses 0. How much does it gain? What happens with two cheats?
3. Add a neighbour's network on the same channel. It is just another device to you.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
to send a frame:
  range = 16
  repeat up to 8 times:
    wait until the air is quiet
    count down a random number below range, pausing while others talk
    send the frame
    if an acknowledgement comes: done
    range = 2 * range, at most 1024
  give up: the frame is lost
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import random

SLOT = 9                       # microseconds: the unit of waiting
LISTEN = 34                    # silence needed before anyone may start counting
PREAMBLE = 40                  # wake-up signal in front of every frame
ANSWER = 16 + 44               # pause, then the receiver's acknowledgement


def airtime(size: int, mbit: float) -> float:
    return PREAMBLE + size * 8 / mbit + ANSWER


class Device:
    def __init__(self, name: str, mbit: float, hears: set[str] | None = None) -> None:
        self.name, self.mbit, self.hears = name, mbit, hears   # hears None: hears everybody
        self.window, self.tries = 16, 0
        self.wait = random.randrange(self.window)
        self.sent = self.collided = 0
        self.air = 0.0

    def again(self, success: bool) -> None:
        """Choose a new number of slots to wait. Wait longer after a collision."""
        self.tries = 0 if success or self.tries == 7 else self.tries + 1    # give up after 7
        self.window = min(16 * 2 ** self.tries, 1024)
        self.wait = random.randrange(self.window)


def simulate(devices: list[Device], seconds: float, size: int = 1500) -> None:
    now, end = 0.0, seconds * 1e6
    while now < end:
        step = min(d.wait for d in devices)
        for d in devices:
            d.wait -= step
        ready = [d for d in devices if d.wait == 0]
        long = max(airtime(size, d.mbit) for d in ready)
        for other in devices:                    # someone who cannot hear it starts talking too
            deaf = other.hears is not None and all(r.name not in other.hears for r in ready)
            if other not in ready and deaf and other.wait * SLOT < long:
                ready.append(other)
        now += LISTEN + step * SLOT + long
        for d in ready:
            d.air += airtime(size, d.mbit)
            if len(ready) == 1:
                d.sent += 1
            else:
                d.collided += 1
            d.again(success=len(ready) == 1)


def report(title: str, devices: list[Device], packets: int = 1, seconds: float = 5.0) -> None:
    simulate(devices, seconds, 1500 * packets)
    print(title)
    for d in devices:
        speed = d.sent * packets * 12000 / seconds / 1e6
        lost = d.collided / max(1, d.sent + d.collided)
        print(f"  {d.name:8} link {d.mbit:4.0f}   gets {speed:5.1f} Mbit/s   {d.air / seconds / 1e6:4.0%} of the air   {lost:4.0%} collided")


if __name__ == "__main__":
    random.seed(4)
    report("one laptop, alone", [Device("near", 600)])
    report("the same, 40 packets per turn", [Device("near", 600)], packets=40)
    report("three laptops, all near", [Device(f"near{i}", 600) for i in (1, 2, 3)])
    report("three near, one far away", [Device(f"near{i}", 600) for i in (1, 2, 3)] + [Device("far", 6)])
    crowd = [Device(f"p{i}", 600) for i in range(30)]
    simulate(crowd, 5.0)
    print(f"thirty near: all together {sum(d.sent for d in crowd) * 12000 / 5e6:.1f} Mbit/s, "
          f"{sum(d.collided for d in crowd) / sum(d.sent + d.collided for d in crowd):.0%} collided")
    report("two that hear each other", [Device("left", 100), Device("right", 100)], packets=32)
    report("two that do not", [Device("left", 100, hears=set()), Device("right", 100, hears=set())], packets=32)
```

</div>
</div>

## When it breaks

Always start with one question: **is it the Wi-Fi at all?** Ping your router. On a cable it answers in under 1 ms. On good Wi-Fi in 1 to 5 ms, with few exceptions.

| What you see | Likely cause | How to check |
| --- | --- | --- |
| Ping to the router jumps around, signal is good | A busy channel | Count the networks on your channel in a scan, try 5 or 6 GHz |
| Ping to the router jumps around, signal below -70 | Too far, or on the wrong access point | The BSSID and signal in [iw or wdutil](/networking/tools/ethtool/) |
| Fine alone, terrible in a full room | Not enough air for everybody | More access points, on different channels, at lower power |
| Connects, then drops, at one spot | Between two access points | The BSSID before and after |
| "Connected, no internet" | Wi-Fi works, something above does not | `ip addr`: do you have an address, and not 169.254? Then ping the router |

## Check yourself

<details class="check">
<summary>A laptop shows 866 Mbit/s, and a download runs at 400. Is something wrong?</summary>
<p>No. 866 is the speed of the signal during a turn. Waiting, opening signals and acknowledgements take about half of the time, and any other device takes its share as well.</p>
</details>

<details class="check">
<summary>Someone reports "the internet is slow". Ping to the router: 3, 180, 4, 95, 260 ms. Ping to a website: 25, 200, 24, 120, 290 ms. Where is the fault?</summary>
<p>Between the laptop and the router. The website's times are the router's times plus about 22 ms. The jumping is all in the first hop, so it is the Wi-Fi: busy air or a poor signal.</p>
</details>

<details class="check">
<summary>Why would you turn the transmit power of the access points down in an office with twenty of them?</summary>
<p>So that each one covers a small area. Laptops then change to the nearest one, talk to it fast, and need little air. And access points on the same channel disturb each other less. Loud ones attract far-away, slow devices.</p>
</details>

<details class="check">
<summary>A frame is damaged in the air. What happens, and how is this different from a cable?</summary>
<p>The sender gets no acknowledgement, waits longer, and sends it again, up to seven more times. The packet arrives late instead of not at all. On a cable, a damaged frame is dropped, and only TCP, much later, repairs it.</p>
</details>
