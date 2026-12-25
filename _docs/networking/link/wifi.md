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

Real traffic is a mixture of both: large downloads that fill a turn, and small packets that waste one. As a rule of thumb, expect about half of the number that your laptop shows. And that is not for your laptop. It is for all the devices on this channel *together*.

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

The whole scheme rests on listening. Put one laptop at the left end of a building, one at the right end, and the access point in the middle. Both hear the access point. They do not hear each other. So each thinks that the air is free, and they talk over one another. This is the **hidden node** problem. In the program, two devices that hear each other get about 45 Mbit/s each. The same two, when they do not, get 48 and 29. A third of their turns are wasted, and luck decides who comes off worse.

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

The office in the lab is wired. For radios, the lab uses a module of the Linux kernel, `mac80211_hwsim`, which makes radios that exist only in memory. Everything above them is the real thing: the same scan, the same programs, the same proof of the password.

```text
$ sudo ./netlab.sh extra wifi
An access point ap (10.0.50.1) with the network Harbor, and a laptop sta whose
radio has not joined yet. The password is: nine fine ships
Try: run sta iw dev wlan0 scan
```

It needs three more programs: `sudo apt install iw hostapd wpasupplicant`. `iw` shows and sets radios, `hostapd` turns a Linux machine into an access point, and `wpa_supplicant` is the program that joins a network on nearly every Linux laptop and Android phone. If your kernel lacks the module, the lab names the package that has it.

In a scan, this is an access point. The last lines of the output are left out:

```text
sta$ iw dev wlan0 scan
BSS 02:00:00:00:00:00(on wlan0)
	last seen: 2012.843s [boottime]
	TSF: 1798089485785512 usec (20811d, 05:18:05)
	freq: 2437.0
	beacon interval: 100 TUs
	capability: ESS Privacy ShortSlotTime (0x0411)
	signal: -30.00 dBm
	last seen: 3 ms ago
	Information elements from Probe Response frame:
	SSID: Harbor
	Supported rates: 1.0* 2.0* 5.5* 11.0* 6.0 9.0 12.0 18.0
	DS Parameter set: channel 6
	ERP: Barker_Preamble_Mode
	Extended supported rates: 24.0 36.0 48.0 54.0
	RSN:	 * Version: 1
		 * Group cipher: CCMP
		 * Pairwise ciphers: CCMP
		 * Authentication suites: PSK
		 * Capabilities: 1-PTKSA-RC 1-GTKSA-RC (0x0000)
```

Read: the BSSID in the first line, the frequency (2437 MHz is channel 6 of the 2.4 GHz band), the signal, the name, and the `RSN` part, which describes the encryption. `RSN` alone does not tell you much, because WPA2 and WPA3 both show it. The line that tells them apart is `Authentication suites`. `PSK` is WPA2 with one password for everybody, `SAE` is WPA3, and `IEEE 802.1X` is a login for each person, as companies use it. A network with no `RSN` part, and without `Privacy` in the `capability` line, is open: no password and no encryption.

One number is not real here. The simulated air has no distance, so the signal is -30 dBm wherever you stand.

### Join, with the wrong password

Open a shell on the laptop, `sudo ./netlab.sh shell sta`, and go to the lab's folder for this network: `cd /run/netlab/wifi`. `wpa_passphrase` writes a settings file from the name and the password. `wpa_supplicant` joins with it: `-B` in the background, `-f` with a log file, and `-P` with a file that holds its process number. Make a mistake on purpose, "shops" for "ships":

```text
sta$ wpa_passphrase Harbor 'nine fine shops' > harbor.conf
sta$ wpa_supplicant -B -i wlan0 -c harbor.conf -f wpa.log -P wpa.pid
sta$ iw dev wlan0 link
Connected to 02:00:00:00:00:00 (on wlan0)
	SSID: Harbor
	freq: 2437.0
	RX: 870 bytes (17 packets)
	TX: 293 bytes (3 packets)
	signal: -30 dBm
	rx bitrate: 1.0 MBit/s
	tx bitrate: 1.0 MBit/s
	bss flags: short-slot-time
	dtim period: 2
	beacon int: 100
```

`Connected`, four seconds after the start, with a wrong password. The radio part has worked: the laptop is associated. The proof of the password comes after that, and at this moment it is failing. Ten seconds later:

```text
sta$ grep wlan0 wpa.log
wlan0: SME: Trying to authenticate with 02:00:00:00:00:00 (SSID='Harbor' freq=2437 MHz)
wlan0: Trying to associate with 02:00:00:00:00:00 (SSID='Harbor' freq=2437 MHz)
wlan0: Associated with 02:00:00:00:00:00
wlan0: CTRL-EVENT-SUBNET-STATUS-UPDATE status=0
wlan0: CTRL-EVENT-DISCONNECTED bssid=02:00:00:00:00:00 reason=15
wlan0: WPA: 4-Way Handshake failed - pre-shared key may be incorrect
wlan0: CTRL-EVENT-SSID-TEMP-DISABLED id=0 ssid="Harbor" auth_failures=1 duration=10 reason=WRONG_KEY
sta$ iw dev wlan0 link
Not connected.
```

With WPA2, "authenticate" in the first line is a formality that always succeeds. The password comes in after `Associated`, in the **4-way handshake**: four messages in which both sides prove that they know the password, without sending it. Here it fails, the laptop leaves, and a little later it tries again by itself, with `auth_failures=2`. The access point notes the same from its side in `/run/netlab/wifi/hostapd.log`, several times for each try: `wlan0: AP-STA-POSSIBLE-PSK-MISMATCH 02:00:00:00:01:00`.

So when a device joins and drops, joins and drops, with a full signal, suspect the password before the air. Stop the program with `kill $(cat wpa.pid)`.

### Join, and still have no address

Now with the right password, and a new log:

```text
sta$ wpa_passphrase Harbor 'nine fine ships' > harbor.conf
sta$ rm wpa.log
sta$ wpa_supplicant -B -i wlan0 -c harbor.conf -f wpa.log -P wpa.pid
sta$ grep wlan0 wpa.log
wlan0: SME: Trying to authenticate with 02:00:00:00:00:00 (SSID='Harbor' freq=2437 MHz)
wlan0: Trying to associate with 02:00:00:00:00:00 (SSID='Harbor' freq=2437 MHz)
wlan0: Associated with 02:00:00:00:00:00
wlan0: CTRL-EVENT-SUBNET-STATUS-UPDATE status=0
wlan0: WPA: Key negotiation completed with 02:00:00:00:00:00 [PTK=CCMP GTK=CCMP]
wlan0: CTRL-EVENT-CONNECTED - Connection to 02:00:00:00:00:00 completed [id=0 id_str=]
sta$ ping -c 1 -W 1 10.0.50.1
ping: connect: Network is unreachable
```

`Key negotiation completed` and `CTRL-EVENT-CONNECTED` are the two lines that the first try never reached. (`PTK` is the key for this laptop alone, `GTK` the one for messages to everybody.) Wi-Fi has done its work, and still nothing gets through, because joining a network does not give you an address. In a real network, [DHCP](/networking/services/dhcp/) does that a moment later. This small network has no DHCP server, so do its work by hand:

```text
sta$ ip addr add 10.0.50.2/24 dev wlan0
sta$ ping -c 3 10.0.50.1
PING 10.0.50.1 (10.0.50.1) 56(84) bytes of data.
64 bytes from 10.0.50.1: icmp_seq=1 ttl=64 time=8.58 ms
64 bytes from 10.0.50.1: icmp_seq=2 ttl=64 time=2.06 ms
64 bytes from 10.0.50.1: icmp_seq=3 ttl=64 time=1.87 ms

--- 10.0.50.1 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2006ms
rtt min/avg/max/mdev = 1.874/4.170/8.578/3.117 ms
```

**If the log ends with `CTRL-EVENT-CONNECTED` and you still have no address, Wi-Fi is fine, and the fault is in DHCP.**

And the connection itself:

```text
sta$ iw dev wlan0 link
Connected to 02:00:00:00:00:00 (on wlan0)
	SSID: Harbor
	freq: 2437.0
	RX: 16477 bytes (292 packets)
	TX: 1368 bytes (13 packets)
	signal: -30 dBm
	rx bitrate: 11.0 MBit/s
	tx bitrate: 36.0 MBit/s
	bss flags: short-slot-time
	dtim period: 2
	beacon int: 100
```

`signal` is what you compare with the table above. `tx bitrate` is the speed of the last turn, and changes from second to second. Leave the network with `kill $(cat wpa.pid)`, and `iw dev wlan0 link` says `Not connected.` again.

### One access point, two networks

An office wants two names in the air: `Harbor` for the staff, and `Harbor-Guests` for visitors, who must not see the printers. Do you need two access points on every floor? No. One radio can send out several names, and each name leads into [a VLAN of its own](/networking/link/vlans-and-bonding/). Between the access point and the switch, there is a single cable, and it is a **trunk**:

```text
  Harbor         )))                +---------------+
                      [ ap ]========| switch swv    |--- pc1, pc3  VLAN 10
  Harbor-Guests  )))     one cable, |               |--- pc2       VLAN 20
                         10 and 20  +---------------+
```

The lab can do it, with the small network from the VLAN page. Build both with `sudo ./netlab.sh extra vlans` and `sudo ./netlab.sh extra wifi`. Then this script, `two-names.sh`, does what you would click together on the page of a bought access point:

```bash
#!/bin/bash
# two-names.sh: one access point, two networks, one cable to the switch
on() { sudo ./netlab.sh run "$@"; }
# the cable: a trunk for both numbers, at both ends
sudo ip link add up0 netns ap type veth peer name port5 netns swv
on ap ip link add br0 type bridge vlan_filtering 1
on ap ip link set br0 up
for end in "swv port5" "ap up0"; do
  set -- $end
  on $1 ip link set $2 master br0 up
  on $1 bridge vlan del dev $2 vid 1
  for v in 10 20; do on $1 bridge vlan add dev $2 vid $v; done
done
# the radio: a second name beside the first
sudo tee -a /run/netlab/wifi/hostapd.conf > /dev/null <<'H'
bridge=br0

bss=guests
bssid=02:00:00:00:00:04
ssid=Harbor-Guests
bridge=br0
wpa=2
wpa_key_mgmt=WPA-PSK
rsn_pairwise=CCMP
wpa_passphrase=welcome aboard
H
on ap pkill hostapd; sleep 1
on ap ip addr flush dev wlan0
on ap hostapd -B -f /run/netlab/wifi/hostapd.log /run/netlab/wifi/hostapd.conf
# each name leads into its own VLAN
on ap bridge vlan del dev wlan0 vid 1
on ap bridge vlan add dev wlan0 vid 10 pvid untagged
on ap bridge vlan del dev guests vid 1
on ap bridge vlan add dev guests vid 20 pvid untagged
```

Look at the three steps, for they are the same everywhere. The port on the switch must let both numbers pass, with tags. The access point must do the same on its side. And each name must be tied to one number. Here is the result, seen from the access point and from the air:

```text
ap$ bridge vlan show
port              vlan-id
wlan0             10 PVID Egress Untagged
up0               10
                  20
br0               1 PVID Egress Untagged
guests            20 PVID Egress Untagged
sta$ iw dev wlan0 scan | grep '^BSS\|SSID: '
BSS 02:00:00:00:00:00(on wlan0)
	SSID: Harbor
BSS 02:00:00:00:00:04(on wlan0)
	SSID: Harbor-Guests
```

`wlan0` and `guests` are like the ports of two desks, and `up0` is the trunk. Each name has its own BSSID, although it is one box. Now a visitor joins, and gets an address from the guests' range:

```text
sta$ cd /run/netlab/wifi; wpa_passphrase Harbor-Guests 'welcome aboard' > guests.conf
sta$ wpa_supplicant -B -i wlan0 -c guests.conf -f wpa.log -P wpa.pid
sta$ ip addr add 10.0.20.50/24 dev wlan0; ip route add default via 10.0.20.1
sta$ ping -c 1 10.0.20.12
64 bytes from 10.0.20.12: icmp_seq=1 ttl=64 time=3.28 ms
sta$ ping -c 1 10.0.10.11
64 bytes from 10.0.10.11: icmp_seq=1 ttl=63 time=4.02 ms
```

(Only the lines with the answers are shown.) `pc2` is in VLAN 20 as well and answers as a neighbour, `ttl=64`. `pc1` is staff, and the answer has come through the router, `ttl=63`. This is the only door between the two, and the rule "guests may not go to 10.0.10.0/24" belongs [on this router](/networking/machines/firewalls/). (The lab's router has no rules, so the visitor gets through.) On the cable, the visitor's packets carry the number:

```text
swv$ tcpdump -t -e -n -i port5 icmp
02:00:00:00:01:00 > 02:00:00:00:00:12, ethertype 802.1Q (0x8100), length 102: vlan 20, … 10.0.20.50 > 10.0.20.12: ICMP echo request, …
```

### Two guests who must not meet

The guests are apart from the staff now. They are not apart from each other. All of them are in one network, and an access point passes a frame from one guest straight on to another. A stranger in the lobby can try every open port of every laptop there. Guests want the internet, and nothing from each other.

So every access point has a switch for this. It is called *client isolation* or *AP isolation*, and in the file of `hostapd` it is one line in the guests' part, below `bss=guests`:

```ini
ap_isolate=1
```

**Prove it** with two guests, and with a ping that must fail. (The lab has only one device with a radio. For this recording it was given a second one, and the two have the addresses .50 and .51. The access point is .1.) First without the line, then with it:

```text
guest1$ ping -c 2 -W 1 10.66.6.51
2 packets transmitted, 2 received, 0% packet loss, time 1003ms
guest1$ ping -c 2 -W 1 10.66.6.51
2 packets transmitted, 0 received, 100% packet loss, time 1016ms
guest1$ ping -c 1 -W 1 10.66.6.1
1 packets transmitted, 1 received, 0% packet loss, time 0ms
```

The way out still works, and the neighbour is out of reach. Two things to know before you switch it on:

- **It ends at the access point.** If a building has ten of them, a guest on the first can still reach a guest on the second, over the cable. The switch between them needs the same rule for the ports of the access points, or the controller of the system does it for you. See ["The same VLAN, and still apart"](/networking/link/vlans-and-bonding/).
- **It also separates things that belong together.** A phone that sends a film to a television, or a laptop that prints to a printer in the same Wi-Fi: with isolation, they don't find each other. So use it for guests, and not for the network of a family. If somebody says "I am in the Wi-Fi, and the television is in the Wi-Fi, and they don't see each other", this switch is the first thing to look at.

So if somebody says "on the guests' Wi-Fi I get no address, and the staff's works", you know where to look. The radio is fine, or the other name would not work either. Number 20 is missing somewhere: on the trunk at the switch, on the access point's side, or on the next trunk after it.

On your own laptop, the same commands show your real network. `iw dev` prints the name of the interface, which is often `wlp` and some digits. `iw dev NAME link` and `sudo iw dev NAME scan` then show what you saw here, with a real signal and the neighbours' networks. On a Mac, hold the Option key and click the Wi-Fi symbol for the same numbers, or run `sudo wdutil info`.

## Build it by hand

You will simulate devices that follow the rule of Step 2, and measure what each one gets. It is about 80 lines.

### Build 1: The length of a turn

```python
import random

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
```

### Build 5: Seven situations

```python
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

Put the five pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 5 inside `if __name__ == "__main__":`.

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
- **Break it on purpose:** let `again` always choose from 16, whatever happened. Three laptops hardly notice. For the thirty, the share of collisions climbs from 53% to about 93%, and all together get 17 Mbit/s in place of 48. The doubling is what keeps a crowd from choking.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Give the far laptop 40 packets per turn and the others 1. How bad does it get? Then limit everyone to the same *time* per turn instead of the same number of packets. This is called airtime fairness, and good access points do it. For both you need a second version of `simulate`, in which every device has its own size of a turn. (With one packet each, all four get between 3.3 and 3.6 Mbit/s. With 40 packets for the far one, it gets 4.6 and the near ones 0.1 each. With 4 milliseconds per turn for everyone, the near ones get between 109 and 126 Mbit/s each, and the far one 1.4.)
2. Make a device that cheats and always chooses 0. How much does it gain? What happens with two cheats? (One cheat among three honest laptops gets 77.9 Mbit/s, and the others get nothing at all: they never see a quiet moment. Two cheats collide in every turn, and all five get 0.0.)
3. Add a neighbour's network on the same channel. It is just another device to you. (Three laptops get about 19.4 Mbit/s each. With the neighbour's laptop at the same speed, they get between 13.7 and 15.4. If the neighbour's device is far from its access point, at 6 Mbit/s, yours fall to 3.3: its distance is your problem.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
def turns(devices: list[Device], seconds: float, size_of) -> dict:
    """simulate() once more, but every device has its own size of a
    turn: size_of(device) gives the bytes. Returns Mbit/s per device.
    (Everybody hears everybody here, so the 'deaf' part is left out.)"""
    now, end = 0.0, seconds * 1e6
    got = {d.name: 0.0 for d in devices}
    while now < end:
        step = min(d.wait for d in devices)
        for d in devices:
            d.wait -= step
        ready = [d for d in devices if d.wait == 0]
        long = max(airtime(size_of(d), d.mbit) for d in ready)
        now += LISTEN + step * SLOT + long
        for d in ready:
            d.air += airtime(size_of(d), d.mbit)
            if len(ready) == 1:
                got[d.name] += size_of(d) * 8 / seconds / 1e6
            d.again(success=len(ready) == 1)
    return {name: round(mbit, 1) for name, mbit in got.items()}


def room() -> list[Device]:
    random.seed(4)
    return [Device(f"near{i}", 600) for i in (1, 2, 3)] + [Device("far", 6)]


class Cheat(Device):
    """2. Never waits: always chooses 0."""

    def __init__(self, name: str, mbit: float) -> None:
        super().__init__(name, mbit)
        self.wait = 0

    def again(self, success: bool) -> None:
        self.wait = 0


def shares(devices: list[Device]) -> dict:
    simulate(devices, 5.0)
    return {d.name: round(d.sent * 12000 / 5e6, 1) for d in devices}


if __name__ == "__main__":
    print("1. Mbit/s for each device")
    print("   one packet each:    ", turns(room(), 5.0, lambda d: 1500))
    big = turns(room(), 5.0, lambda d: 60000 if d.name == "far" else 1500)
    print("   far sends 40:       ", big)
    same = turns(room(), 5.0, lambda d: int(d.mbit * 4000 / 8))  # 4 ms
    print("   4 ms for everyone:  ", same)

    print("2. a cheat among three honest laptops")
    random.seed(4)
    honest = [Device(f"near{i}", 600) for i in (1, 2, 3)]
    print("   one cheat: ", shares(honest + [Cheat("cheat", 600)]))
    random.seed(4)
    honest = [Device(f"near{i}", 600) for i in (1, 2, 3)]
    two = [Cheat("cheat1", 600), Cheat("cheat2", 600)]
    print("   two cheats:", shares(honest + two))

    print("3. the neighbour's laptop on the same channel")
    random.seed(4)
    mine = [Device(f"near{i}", 600) for i in (1, 2, 3)]
    print("   without:", shares(mine))
    random.seed(4)
    mine = [Device(f"near{i}", 600) for i in (1, 2, 3)]
    print("   with:   ", shares(mine + [Device("theirs", 600)]))
    random.seed(4)
    mine = [Device(f"near{i}", 600) for i in (1, 2, 3)]
    print("   a slow one:", shares(mine + [Device("theirs", 6)]))
```

</details>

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
| Joins and drops again after some seconds, with a good signal | Wrong password | The log of the program that joins: `4-Way Handshake failed`, `reason=WRONG_KEY`. On the access point: `PSK-MISMATCH` |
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
