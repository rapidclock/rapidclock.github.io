---
title: "ethtool and iw: Ask the Card"
description: Beneath all the addresses there is a cable, or a radio. Learn to read what the two ends have agreed on, to tell a damaged cable from a full queue, and to judge a Wi-Fi signal by numbers instead of bars.
kind: tool
tool: ethtool
level: Intermediate
time: 25 min
prereqs:
  - /networking/link/cables-and-cards/
  - /networking/link/wifi/
next:
  - /networking/tools/nmcli/
  - /networking/tools/iperf3/
---

## What it is for

A server copies files at 11 megabytes per second. It always has, people say. Somebody bought a new disk, and it is still 11. Eleven is a suspicious number. It is exactly what fits through a cable at 100 megabits per second, and the card can do a thousand.

No error message appears anywhere. Ping is perfect. The two cards at the ends of the cable have agreed on a lower speed, because one of its eight wires is broken. They have told nobody. You have to **ask**.

`ethtool` asks a network card with a cable. `iw` asks one with an antenna. Both speak with the driver, below all addresses and protocols. Look there when something is slow, or breaks from time to time, and everything further up seems to be fine.

## Your first run

{% capture out %}

```text
$ ethtool eth0
Settings for eth0:
        Supported link modes:   10baseT/Half 10baseT/Full
                                100baseT/Half 100baseT/Full
                                [[1000baseT/Full]]
        [[Link partner advertised link modes]]:  10baseT/Half 10baseT/Full
                                             100baseT/Half 100baseT/Full
                                             1000baseT/Half 1000baseT/Full
        Speed: [[1000Mb/s]]
        Duplex: [[Full]]
        Auto-negotiation: [[on]]
        Port: Twisted Pair
        Link detected: [[yes]]
```

{% endcapture %}
{% capture notes %}

1. The best that this card can do.
2. What the **other side** says that it can do. If the high speeds are missing here, the switch is the limit, or its settings.
3. **What they have agreed on.** Compare it with the first line. If it is lower, there is a reason: usually the cable.
4. Both may speak at the same time. `Half` should not exist any more. If you see it, one side has been set by hand and the other has not.
5. The two find out by themselves what is best. Leave it on.
6. There is something at the other end that is switched on.
{% endcapture %}
{% include anatomy.html out=out notes=notes %}

(Some lines are left out. Without `sudo`, `netlink error: Operation not permitted` may stand above it. The rest is right all the same. This is a real card's driver, and not the lab. The lab's virtual cables have no speed. Their driver, `veth`, answers with a made-up `Speed: 10000Mb/s` and `Auto-negotiation: off`. So in the lab you can try the commands that look, `ethtool eth0`, `-i`, `-S` and `-k`. What changes the speed or the queues, says `Operation not supported`. For real numbers, use your own computer.)

On a Mac, `ifconfig en0` shows the same in two lines: `media: autoselect (1000baseT <full-duplex>)` and `status: active`.

## What happens underneath

Between the cable and your program, the card does more than you might think.

{% include viz.html type="net-scene" group="card" title="What the counters count" %}

1. Follow a frame from the cable. First its checksum is tested. A damaged one is thrown away here, and **only** the counter in the card knows about it.
2. Then it is put into a ring in the memory. If the kernel does not collect it quickly enough, the ring is full. That is another counter.
3. These two have different causes and different cures. One is a cable, the other is a busy processor. Which name belongs to which?

## Level by level

### Level 1: The speed

Three questions, always together: is there a link, how fast, and full duplex?

If the speed is too low, do this in this order. Each step takes a minute:

1. **Another cable.** A gigabit needs all eight wires, 100 megabits only four. If one of the other four is broken, the cable therefore still works, at 100. (If one of the first four is broken, there is no link at all.)
2. **Another port on the switch.** Then you know whether it is the port.
3. **What does the other side offer?** See the second line above.

And don't be tempted to force the speed. If you fix it on one side only, the other side no longer gets any answer to its questions. It then guesses half duplex. **One side speaks while the other is speaking too, and both think that the line is bad.** This used to be the most common mistake with networks, and in old installations you can still find it.

### Level 2: The counters

The card counts everything. `-S` prints it, and most of it is of no interest. So filter:

```text
sudo ethtool -S eth0 | grep -iE 'err|drop|crc|miss'
```

Every manufacturer uses other names. These are the two families to know:

| Names like | Mean | Cause |
| --- | --- | --- |
| `rx_crc_errors`, `rx_frame_errors`, `rx_align_errors` | Arrived damaged | Cable, plug, port, dirty fibre, a motor next to the cable |
| `rx_missed_errors`, `rx_no_buffer_count`, `rx_fifo_errors` | Arrived undamaged, and there was no room | This machine is too slow in collecting |

**The first family is work for your hands, the second for your settings.** For the second, a longer ring helps with short bursts. `ethtool -g eth0` shows how long it is and how long it may be, and `-G eth0 rx 4096` sets it.

The numbers have been growing since the start. One damaged frame in a year is nothing. Look twice, a minute apart:

```text
watch -d -n 5 "ethtool -S eth0 | grep -iE 'err|drop|crc|miss' | grep -v ': 0'"
```

`watch -d` marks what has changed. If a `crc` number is moving, go and get a new cable.

### Level 3: Which plug is it?

You stand behind a server with six network plugs, and one of them is `enp3s0f1`. Which? Let it blink:

```text
sudo ethtool -p enp3s0f1 10
```

For ten seconds, the light beside this plug blinks. If you can't stand behind the server, let someone else look while you type.

And the other way round: in a data centre, you want to know which switch port is at the other end. If both sides speak LLDP, a small protocol with which neighbours introduce themselves, `lldpcli show neighbors` tells you. See [Map a network](/networking/diagnosis/map-a-network/).

### Level 4: What the card does for you

A modern card takes work off the processor. It calculates checksums, cuts large pieces into packets, and puts small ones together. `-k` shows what is switched on:

```text
$ ethtool -k eth0 | grep -E '^(rx-check|tx-check|tcp-seg|generic)'
rx-checksumming: on
tx-checksumming: on
tcp-segmentation-offload: on
generic-segmentation-offload: on
generic-receive-offload: on
```

This is good, and you should leave it on. There are two reasons to switch it off for a while. In a recording with [tcpdump](/networking/tools/tcpdump/), you want to see packets as they are on the wire. Or you suspect the driver: there are cards that have a bug in exactly this, and then connections through a tunnel or a bridge get stuck.

```text
sudo ethtool -K eth0 tso off gso off gro off
```

If the fault goes away, look for a newer driver or firmware. `ethtool -i eth0` tells you which ones you have.

### Level 5: Wi-Fi, in numbers

The bars at the top of the screen are a drawing. These are the numbers behind it:

```text
sta$ iw dev wlan0 link
Connected to 02:00:00:00:00:00 (on wlan0)
        SSID: Harbor
        freq: 2437.0
        signal: -30 dBm
        rx bitrate: 54.0 MBit/s
        tx bitrate: 54.0 MBit/s
```

(Some lines are left out. This is the lab's `sudo ./netlab.sh extra wifi`, after the device has [joined](/networking/link/wifi/). It is a simulated radio inside one computer, so the signal is better than you will ever see.) `freq` is the channel: 2437 is channel 6. The most important line is `signal`. It is always negative, and **closer to zero is better**:

| Signal | In words |
| --- | --- |
| -30 to -50 | Next to it. As good as it gets |
| -50 to -65 | Good |
| -67 | The usual limit for calls and video |
| -70 to -80 | It works, slowly, and with pauses |
| below -80 | Barely there |

Three decibels less are half the power. That is why one wall changes so much.

The first line shows **which** access point you are connected to. In an office with twenty of them, phones and laptops often cling to a distant one, although there is another one right above them. If the signal is bad and an access point is hanging above your head, you have found it: switch Wi-Fi off and on again.

And `station dump` tells you how much has to be repeated:

```text
sta$ iw dev wlan0 station dump | grep -E 'tx (packets|retries|failed)'
        tx packets:     30
        tx retries:     0
        tx failed:      0
```

`tx retries` counts the repeated ones, and `tx failed` those that were given up. In the lab's perfect air, nothing is repeated. In a real room, some retries are normal. If the signal is good and many packets are repeated, the air is full. Then another channel helps, and not another access point. [The page about Wi-Fi](/networking/link/wifi/) explains why.

On a Mac: `sudo wdutil info`, or hold the Option key and click the Wi-Fi symbol. The small program `airport` from older instructions no longer exists.

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| `Link detected: no` | No cable, or nothing at the other end | Cable, port, is the switch on? |
| `Speed: 100Mb/s` on a gigabit card | One of the wires is broken, or the other side can't do more | Another cable. Then the other port |
| `Speed: Unknown!` | No link, or a virtual card | For virtual cards, this is normal |
| `Duplex: Half` | One side has been fixed by hand | Set **both** to automatic |
| `crc` errors that grow | Damaged on the way | Cable, plug, fibre |
| `missed`, `no_buffer` that grow | The machine doesn't collect fast enough | Load of the processor, `-G` |
| The link comes and goes (`dmesg`) | A loose contact, power saving, a dying port | Cable, then another port |
| Signal below -75 | Too far away | Move, or a closer access point |
| Good signal, many `tx retries` | The air is full, or something interferes | Another channel, or the 5 or 6 GHz band |
| `Operation not supported` | This driver can't do it | Another card has other abilities |

## What people get wrong

- **"The light is on, so the cable is fine."** It is on at 100 megabits as well, and with a thousand damaged frames per second.
- **"Fixed settings are safer than automatic ones."** At a gigabit, negotiation is a required part of the protocol. Fixed settings on one side break it.
- **"There are errors, so I replace the card."** The cable costs less, and it is the cause much more often.
- **"Full bars, so Wi-Fi is not the problem."** Bars show how loudly you hear the access point. They don't show whether it hears **you**, nor how many others are talking at the same time.

## Practise

<details class="check">
<summary>What have your own cards agreed on? Use <code>ethtool</code> or <code>ifconfig</code>. Is there a cable that is slower than it should be?</summary>
<p>If you find 100 on a card that can do 1000, try another cable. It happens in every second office. In a virtual machine, you will see <code>Unknown!</code> or a made-up number.</p>
</details>

<details class="check">
<summary>Walk through your home with a laptop, and read the signal at five places. Where does it fall below -67?</summary>
<p>Usually behind the kitchen (metal and water), or two walls away. Measure once more at 2.4 GHz. There it reaches further, and it is slower.</p>
</details>

## Check yourself

<details class="check">
<summary>A backup runs at 11.2 MB/s, day after day. The card, the switch and the disks can do much more. What do you look at first, and why?</summary>
<p><code>ethtool eth0</code>, the line <code>Speed</code>. Programs such as <code>scp</code> count 1,048,576 bytes as one MB. So 11.2 MB/s are 94 Mbit/s of data, and with the headers that is precisely a full line with 100 Mbit/s. Such an exact number is almost never chance.</p>
</details>

<details class="check">
<summary><code>rx_crc_errors</code> is 48,211, and has been the same for an hour. What do you do?</summary>
<p>Nothing at the moment. Something was wrong once: perhaps somebody has already replaced the cable. Write down the number, and look again tomorrow. Only growth is a fault.</p>
</details>

<details class="check">
<summary>In a meeting room, everybody has a signal of -48 dBm, and calls still break up. Would a stronger access point help?</summary>
<p>No. The signal is excellent. With thirty people in one room, they all have to wait for each other, because only one at a time can speak on a channel. Several access points on different channels help, or the 6 GHz band.</p>
</details>
