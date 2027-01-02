---
title: "Ethernet Frames"
description: The 14 bytes in front of everything you send, and the 4 at the end that catch damage. Read a hardware address, know what broadcast and MTU mean, and check a frame the way a card does.
level: Beginner
time: 20 min
prereqs:
  - /networking/link/cables-and-cards/
next:
  - /networking/link/switching/
papers:
  - metcalfe-1976
---

## The problem

You can now send bits down a cable. Send them to whom?

A cable, or a switch full of cables, connects many devices. If the laptop puts bits on it, the desk, the phone and the router may all be able to hear them. And the bits run together: `...0110100111010...` has no beginning and no end. **What is the least you must add to raw bits so that the right device can pick them up, know where they start, and know that they are not damaged?**

Ethernet's answer from 1980 is so small that it is still in use at 10,000 times the speed.

## Building the idea

### Step 1: A start, and an end

Before each frame the card sends eight bytes of a fixed pattern, `10101010...`, ending in `11`. This is the **preamble**. It tells every listener: something is coming, set your clock by it. After the frame there is silence for the length of twelve bytes.

You never see either of them in a recording, because the card removes them. But they take time on the cable: 20 bytes per frame.

### Step 2: An address for every card

Every network card has a **MAC address**, six bytes written in hexadecimal, such as `3c:22:fb:00:00:01`. It is burnt in at the factory. The first three bytes belong to the maker, who numbers the rest, so no two cards in the world should have the same.

It says nothing about where the card is. An IP address is like a postal address, and changes when you move. A MAC address is like a serial number.

Two bits in the first byte have a special meaning, and they are worth knowing:

- The lowest bit: **1 means a group** of devices, 0 means one card.
- The next bit: **1 means that somebody made this address up**, 0 means the factory. In the practice network every address starts with `02`, which is binary `00000010`: one card, made up.

Phones and many laptops now invent a new address for every Wi-Fi network they join, so that shops cannot recognise them. If you see an address whose second digit is 2, 6, a or e, it is one of those, a virtual machine or a container.

### Step 3: The frame

Put it together, and this is all there is:

```text
 6 bytes         6 bytes       2      46 to 1500 bytes                    4
[destination   ][source      ][type ][ the packet                       ][check ]
```

The destination comes first for a reason. The card can decide after six bytes that this is not for it. The **type** says what is inside: `0800` IPv4, `86dd` IPv6, `0806` ARP.

If the contents are shorter than 46 bytes, zeros are added. No frame is shorter than 64 bytes.

### Step 4: Broadcast

One address is reserved: `ff:ff:ff:ff:ff:ff`, all bits set. It means **everybody on this network**, and every card accepts it. This is a **broadcast**. It is how you ask a question when you do not know who has the answer: "who has the address 192.168.10.30?", "is there a DHCP server here?"

It has a price. Every device has to stop and look at every broadcast. With a hundred devices nobody notices. With ten thousand it hurts. And it sets a border: broadcasts pass through switches and stop at routers. All the devices that hear each other's broadcasts are a **broadcast domain**, and when people say "the local network" or "this subnet", this is what they mean.

### Step 5: The biggest frame

The contents may be up to 1,500 bytes. This limit is called the **MTU**, maximum transmission unit. It was chosen in the 1970s, when memory was expensive, and it stayed, because every device on a network has to agree on it.

Inside a data centre, people often raise it to 9,000, called **jumbo frames**, to save work per byte. It has to be set on every card and every switch of that network. If one is forgotten, small packets pass and large ones disappear without a message. You will build and find this fault [below](#a-switch-that-was-forgotten). The page on [the IP packet](/networking/ip/the-ip-packet/) returns to it.

### Step 6: Catching damage

Interference can turn a 0 into a 1. How would the receiver know?

The simplest idea is to add up all the bytes and send the sum along. It fails easily: if one byte goes up by one and another goes down by one, the sum is the same. Ethernet uses something stronger, the **CRC**, cyclic redundancy check. It treats the whole frame as one long binary number, divides it by a fixed number, and sends the remainder: four bytes at the end. The receiver divides again and compares.

The arithmetic is chosen so that a change of any one bit, any two bits, or any run of up to 32 bits in a row always gives a different remainder. The program on this page flips each of the 512 bits of a frame, one after another, and all 512 are caught.

And what does the card do with a damaged frame? **It throws it away and tells nobody.** There is no "please repeat" in Ethernet. It adds one to a counter, and the sender finds out only because no answer comes. Repairing is TCP's job.

## What people get wrong

- **"A MAC address identifies a computer."** It identifies a card. A laptop has several, and can change them with one command.
- **"I can find out the MAC address of a website's server."** Only of devices on your own network. Beyond the router, frames are rebuilt.
- **"Broadcasts go everywhere."** They stop at the first router.
- **"A CRC protects against attackers."** It protects against accidents. Anyone who changes a frame can calculate a new CRC.
- **"The checksum error shows up in the program."** The frame is gone before the kernel sees it. The program notices a delay at most.

## Try it yourself

These bytes were recorded in the practice network. The laptop asks who has the address 192.168.10.30.

{% include viz.html type="packet-bytes" packet="arp" title="A broadcast, byte by byte" %}

1. The first six bytes are all `ff`. That is the broadcast address.
2. Click the next six. This is the laptop's own address, so that the answer can find its way back.
3. Click the type, `08 06`, and then switch to a **ping request**. The type becomes `08 00`, and the first six bytes are now the address of one card.
4. Look for the check value at the end. It is not there. The card removes it, like the preamble, before the kernel or tcpdump can see it.

## See it for real

What is my card's address?

```text
laptop$ ip -br link
lo               UNKNOWN        00:00:00:00:00:00 <LOOPBACK,UP,LOWER_UP>
eth0@if3         UP             02:00:00:00:10:20 <BROADCAST,MULTICAST,UP,LOWER_UP>
```

`lo` is not a card, so its address is all zeros. `eth0` has a made-up address, and `<BROADCAST,...,UP,LOWER_UP>` says that it can broadcast, is turned on, and has a signal.

Now ask the network a question and watch the question and the answer. Start the recording in one terminal. `-e` shows the Ethernet header, and `arp` keeps only the frames in which machines ask for each other's hardware addresses:

```text
laptop$ tcpdump -n -e -i eth0 arp
04:47:40.850601 02:00:00:00:10:20 > ff:ff:ff:ff:ff:ff, ethertype ARP (0x0806), length 42: Request who-has 192.168.10.30 tell 192.168.10.20, length 28
04:47:40.856510 02:00:00:00:10:30 > 02:00:00:00:10:20, ethertype ARP (0x0806), length 42: Reply 192.168.10.30 is-at 02:00:00:00:10:30, length 28
```

It prints nothing until something happens. In a second terminal, let the laptop forget which hardware addresses it knows, and then talk to the desk. The line holds a `;`, so it needs `sh -c` (see [the lab](/networking/foundations/the-lab/)):

```text
$ sudo ./netlab.sh run laptop sh -c 'ip neigh flush dev eth0; ping -c 1 192.168.10.30'
PING 192.168.10.30 (192.168.10.30) 56(84) bytes of data.
64 bytes from 192.168.10.30: icmp_seq=1 ttl=64 time=14.8 ms
```

Before the ping can leave, the laptop has to ask who has 192.168.10.30. Without the `flush`, a second try shows nothing at all: the laptop still knows the answer and does not ask again. [ARP](/networking/link/arp/) has a page of its own.

The question goes to everyone. The answer goes to one card only. (If you let the recording run, two more lines come about five seconds later: the desk checks what it has learned about the laptop, and sends this question straight to the laptop's card.) The length is 42, although a frame has to be 64 with its check value. There are two reasons. tcpdump never shows the four bytes of the check value. And the lab's cables are virtual: no card fills a short frame up there. On a real card, the frame that you **send** also shows 42, because the card pads it after the recording, and the frame that you **receive** shows 60: the 42 bytes and 18 of padding.

### A switch that was forgotten

Laptop and desk copy large files all day, so somebody raises both of them to jumbo frames:

```text
laptop$ ip link set eth0 mtu 9000
desk$ ip link set eth0 mtu 9000
laptop$ ip link show eth0 | grep -o 'mtu [0-9]*'
mtu 9000
laptop$ ping -c 1 192.168.10.30
64 bytes from 192.168.10.30: icmp_seq=1 ttl=64 time=4.14 ms
```

The ping works, so all is well? Measure what the change was made for. Start `iperf3 -s` on the desk, and send for four seconds:

```text
laptop$ iperf3 -c 192.168.10.30 -t 4
[ ID] Interval           Transfer     Bitrate         Retr  Cwnd
[  5]   0.00-1.00   sec   640 KBytes  5.23 Mbits/sec    0   69.9 KBytes
[  5]   1.00-2.00   sec  0.00 Bytes  0.00 bits/sec    0   69.9 KBytes
[  5]   2.00-3.00   sec  0.00 Bytes  0.00 bits/sec    0   69.9 KBytes
[  5]   3.00-4.02   sec  0.00 Bytes  0.00 bits/sec    0   69.9 KBytes
```

(The summary at the end is left out.) The connection opens, a little data gets through in the first moment, and then nothing at all, for as long as you wait. Small packets pass: the ones that open the connection, and a few small pieces of data. The full ones do not, and TCP tries the first of them again and again. (The column `Retr`, which counts packets sent again, stays at 0 all the same. The lab's cable refuses the frame before it has left the card. On a real cable, the frame leaves, the other side throws it away, and the number grows.) So the question is: up to which size does it work? `ping` can ask that. `-s` sets the number of bytes in the ping, and `-M do` forbids everybody on the way to cut the packet into smaller pieces. `-W 1` waits one second for an answer, and not longer.

The number for `-s` is not the MTU, because the MTU counts the two headers around the ping's contents as well: 20 bytes for IP and 8 for ICMP.

| MTU | minus IP | minus ICMP | largest `-s` |
| --- | --- | --- | --- |
| 1500 | 20 | 8 | **1472** |
| 9000 | 20 | 8 | **8972** |

```text
laptop$ ping -c 2 -W 1 -M do -s 1472 192.168.10.30
PING 192.168.10.30 (192.168.10.30) 1472(1500) bytes of data.
1480 bytes from 192.168.10.30: icmp_seq=1 ttl=64 time=0.761 ms
1480 bytes from 192.168.10.30: icmp_seq=2 ttl=64 time=1.03 ms
laptop$ ping -c 2 -W 1 -M do -s 8972 192.168.10.30
PING 192.168.10.30 (192.168.10.30) 8972(9000) bytes of data.
ping: sendmsg: No buffer space available
ping: sendmsg: No buffer space available

--- 192.168.10.30 ping statistics ---
2 packets transmitted, 0 received, 100% packet loss, time 2022ms
```

1500 passes, 9000 does not. (The line `No buffer space available` exists only here. The lab's cables are software, and they tell the sender that a frame was refused. On a real cable you see nothing but the loss.)

Both ends say 9000, so it is something between them. A switch forwards frames without an IP address of its own, and it cannot send an error message to anybody. You have to look at it:

```text
sw1$ ip link show laptop | grep -o 'mtu [0-9]*'
mtu 1500
```

**Repair and proof:** raise both ports, and the switch itself:

```text
sw1$ for port in laptop desk; do ip link set $port mtu 9000; done; ip link set br0 mtu 9000
laptop$ ping -c 2 -W 1 -M do -s 8972 192.168.10.30
PING 192.168.10.30 (192.168.10.30) 8972(9000) bytes of data.
8980 bytes from 192.168.10.30: icmp_seq=1 ttl=64 time=1.29 ms
8980 bytes from 192.168.10.30: icmp_seq=2 ttl=64 time=1.00 ms
laptop$ iperf3 -c 192.168.10.30 -t 2
...
[  5]   0.00-2.03   sec   195 MBytes   808 Mbits/sec                  receiver
```

On a switch that you buy, this is one setting for the whole device or one for each port, and its maker may count the header too and call it 9018 or 9216. Larger than needed does no harm there.

One more card is on this network: the router's, at 1500. Pages from the internet still arrive, because the two ends of a TCP connection tell each other at the start how large their packets may be, and a server on the internet says 1,460. Everything that does not ask first is lost in the same way as before:

```text
laptop$ ping -c 1 -W 1 -s 3000 192.168.10.1
PING 192.168.10.1 (192.168.10.1) 3000(3028) bytes of data.

--- 192.168.10.1 ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
```

That is why jumbo frames belong in a network of their own, in which *every* card has them, and not into an office. `sudo ./netlab.sh fix` puts the 1500 back.

## Build it by hand

You will build frames with a real check value and a card that accepts or drops them. It takes about 60 lines, and the CRC is the same one that Ethernet, zip files and PNG images use.

### Build 1: The check value

```python
import zlib


def crc32(data: bytes) -> int:
    crc = 0xFFFFFFFF
    for byte in data:
        crc ^= byte
        for _ in range(8):
            crc = (crc >> 1) ^ (0xEDB88320 if crc & 1 else 0)
    return crc ^ 0xFFFFFFFF
```

The import is for the test at the end, which compares this function with the one that Python brings along. This is the long division, one bit at a time. `^` is subtraction without borrowing, which is all the arithmetic the method needs. `0xEDB88320` is Ethernet's fixed divisor. A card does the same in hardware while the bits stream past.

### Build 2: A frame

```python
def mac(text: str) -> bytes:
    return bytes.fromhex(text.replace(":", ""))


def frame(dst: str, src: str, kind: int, payload: bytes) -> bytes:
    body = mac(dst) + mac(src) + kind.to_bytes(2, "big") + payload
    body += b"\0" * (60 - len(body))          # a frame is never shorter than 64 bytes
    return body + crc32(body).to_bytes(4, "little")
```

Destination, source, type, contents, zeros up to the minimum, check.

### Build 3: A card

```python
class CardFilter:
    def __init__(self, address: str) -> None:
        self.address = mac(address)
        self.counts = {"accepted": 0, "not for me": 0, "damaged": 0}

    def receive(self, data: bytes) -> bytes | None:
        body, check = data[:-4], int.from_bytes(data[-4:], "little")
        if crc32(body) != check:
            verdict = "damaged"
        elif body[:6] == self.address or body[0] & 1:     # me, or a group
            verdict = "accepted"
        else:
            verdict = "not for me"
        self.counts[verdict] += 1
        return body[14:] if verdict == "accepted" else None
```

Three questions in the right order: is it damaged, is it mine, is it for a group? `body[0] & 1` is the group bit from Step 2, and it covers the broadcast address without a special case.

### Build 4: Damage it

```python
def flip(data: bytes, bit: int) -> bytes:
    out = bytearray(data)
    out[bit // 8] ^= 1 << (bit % 8)
    return bytes(out)


assert crc32(b"123456789") == 0xCBF43926 == zlib.crc32(b"123456789")
desk = CardFilter("02:00:00:00:10:30")
good = frame("02:00:00:00:10:30", "02:00:00:00:10:20", 0x0800, b"hello, desk")
print(f"frame of {len(good)} bytes, check value {good[-4:].hex()}")

desk.receive(good)
desk.receive(frame("ff:ff:ff:ff:ff:ff", "02:00:00:00:10:20", 0x0806, b"who has ...?"))
desk.receive(frame("02:00:00:00:10:01", "02:00:00:00:10:20", 0x0800, b"for the router"))
print("after three good frames:", desk.counts)

for bit in range(len(good) * 8):
    desk.receive(flip(good, bit))
print("after 512 with one flipped bit each:", desk.counts)

print("\nyour card's address and its two special bits")
for text in ("02:00:00:00:10:20", "3c:22:fb:00:00:01", "ff:ff:ff:ff:ff:ff", "33:33:00:00:00:01"):
    first = mac(text)[0]
    print(f"  {text}  first byte {first:08b}  {'group' if first & 1 else 'one card':8}  {'made up' if first & 2 else 'from the factory'}")
```

Put the four pieces into one file in this order, and it runs. The complete program below is the same, with the lines after `flip` inside `if __name__ == "__main__":`.

### Check it

```text
frame of 64 bytes, check value a246851d
after three good frames: {'accepted': 2, 'not for me': 1, 'damaged': 0}
after 512 with one flipped bit each: {'accepted': 2, 'not for me': 1, 'damaged': 512}

your card's address and its two special bits
  02:00:00:00:10:20  first byte 00000010  one card  made up
  3c:22:fb:00:00:01  first byte 00111100  one card  from the factory
  ff:ff:ff:ff:ff:ff  first byte 11111111  group     made up
  33:33:00:00:00:01  first byte 00110011  group     made up
```

- The assertion at the top compares our function with the known answer for `123456789` and with Python's own `zlib`.
- The broadcast was accepted, the frame for the router was not, and every damaged frame was caught.
- **Break it on purpose:** replace `crc32(body)` with `sum(body)` in both places. Single flipped bits are still caught. Now flip two: bit 0 of one byte that has it set, and bit 0 of one that has not. The sum is the same, and the damage gets through.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Flip a run of 40 bits in random patterns, a million times, and count how many get past the CRC. (None of 1,000,000: about one in four billion would. Your own `crc32` needs minutes for this. `zlib.crc32` gives the same values, as the assertion shows, and is done in a second or two.)
2. Write a "promiscuous" switch for `CardFilter` that accepts everything undamaged. That is what tcpdump turns on. (After the page's three good frames the counts are `{'accepted': 3, 'not for me': 0, 'damaged': 0}`: the frame for the router is now read as well.)
3. Look up the first three bytes of your own card's address in the IEEE's public list of makers. (`3c:22:fb` from the last lines of the output is Apple. The lab's `02:...` addresses are in no list: the second special bit says that software made them up. Many phones do the same for every Wi-Fi network they join, so that shops cannot follow them.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
def burst(data: bytes, start: int, pattern: int) -> bytes:
    """1. Damage up to 40 bits in a row: `pattern` says which of them flip."""
    out = int.from_bytes(data, "big") ^ (pattern << start)
    return out.to_bytes(len(data), "big")


def slips_past(good: bytes, tries: int) -> int:
    body_bits = (len(good) - 4) * 8
    number, passed = 20261224, 0
    for _ in range(tries):
        number = number * 48271 % 2147483647           # the same on every run
        start = number % (body_bits - 40)
        number = number * 48271 % 2147483647
        pattern = number | 1 << 39 | 1             # 40 bits, both ends flip
        damaged = burst(good, start + 32, pattern)  # keep off the check value
        body, check = damaged[:-4], damaged[-4:]
        passed += zlib.crc32(body) == int.from_bytes(check, "little")
    return passed


class Listener(CardFilter):
    """2. A card in promiscuous mode: everything undamaged is accepted."""

    def receive(self, data: bytes) -> bytes | None:
        body, check = data[:-4], int.from_bytes(data[-4:], "little")
        verdict = "accepted" if crc32(body) == check else "damaged"
        self.counts[verdict] += 1
        return body[14:] if verdict == "accepted" else None


def kind_of_address(text: str) -> str:
    """3. Only an address from the factory can be in the makers' list."""
    return "made up, in no list" if mac(text)[0] & 2 else f"look up {text[:8]}"


if __name__ == "__main__":
    laptop, desk = "02:00:00:00:10:20", "02:00:00:00:10:30"
    good = frame(desk, laptop, 0x0800, b"hello, desk")
    print("1. damaged frames that got past the check:",
          slips_past(good, 1_000_000), "of 1,000,000")

    ear = Listener(desk)
    ear.receive(good)
    ear.receive(frame("ff:ff:ff:ff:ff:ff", laptop, 0x0806, b"who has ...?"))
    ear.receive(frame("02:00:00:00:10:01", laptop, 0x0800, b"for the router"))
    print("2. after three good frames:", ear.counts)

    for text in ("3c:22:fb:00:00:01", "02:00:00:00:10:20"):
        print(f"3. {text}: {kind_of_address(text)}")
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
send(dst, contents):
  body  = dst + my address + type + contents, padded to 60 bytes
  check = remainder of body divided by a fixed number
  put preamble, body, check on the cable; then stay silent for 12 bytes

receive(frame):
  if the remainder does not match: count an error, drop it
  if dst is me, or the group bit is set: hand the contents up, by type
  otherwise: drop it
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import zlib


def crc32(data: bytes) -> int:
    crc = 0xFFFFFFFF
    for byte in data:
        crc ^= byte
        for _ in range(8):
            crc = (crc >> 1) ^ (0xEDB88320 if crc & 1 else 0)
    return crc ^ 0xFFFFFFFF


def mac(text: str) -> bytes:
    return bytes.fromhex(text.replace(":", ""))


def frame(dst: str, src: str, kind: int, payload: bytes) -> bytes:
    body = mac(dst) + mac(src) + kind.to_bytes(2, "big") + payload
    body += b"\0" * (60 - len(body))          # a frame is never shorter than 64 bytes
    return body + crc32(body).to_bytes(4, "little")


class CardFilter:
    def __init__(self, address: str) -> None:
        self.address = mac(address)
        self.counts = {"accepted": 0, "not for me": 0, "damaged": 0}

    def receive(self, data: bytes) -> bytes | None:
        body, check = data[:-4], int.from_bytes(data[-4:], "little")
        if crc32(body) != check:
            verdict = "damaged"
        elif body[:6] == self.address or body[0] & 1:     # me, or a group
            verdict = "accepted"
        else:
            verdict = "not for me"
        self.counts[verdict] += 1
        return body[14:] if verdict == "accepted" else None


def flip(data: bytes, bit: int) -> bytes:
    out = bytearray(data)
    out[bit // 8] ^= 1 << (bit % 8)
    return bytes(out)


if __name__ == "__main__":
    assert crc32(b"123456789") == 0xCBF43926 == zlib.crc32(b"123456789")
    desk = CardFilter("02:00:00:00:10:30")
    good = frame("02:00:00:00:10:30", "02:00:00:00:10:20", 0x0800, b"hello, desk")
    print(f"frame of {len(good)} bytes, check value {good[-4:].hex()}")

    desk.receive(good)
    desk.receive(frame("ff:ff:ff:ff:ff:ff", "02:00:00:00:10:20", 0x0806, b"who has ...?"))
    desk.receive(frame("02:00:00:00:10:01", "02:00:00:00:10:20", 0x0800, b"for the router"))
    print("after three good frames:", desk.counts)

    for bit in range(len(good) * 8):
        desk.receive(flip(good, bit))
    print("after 512 with one flipped bit each:", desk.counts)

    print("\nyour card's address and its two special bits")
    for text in ("02:00:00:00:10:20", "3c:22:fb:00:00:01", "ff:ff:ff:ff:ff:ff", "33:33:00:00:00:01"):
        first = mac(text)[0]
        print(f"  {text}  first byte {first:08b}  {'group' if first & 1 else 'one card':8}  {'made up' if first & 2 else 'from the factory'}")
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check |
| --- | --- | --- |
| Errors grow on one port | Cable, plug, transceiver | `ip -s -s link`, look at `crc` |
| Two machines vanish and return in turn | The same MAC twice, often cloned virtual machines | [ARP](/networking/tools/arp/) on a third machine, look for one hardware address that stands beside two IP addresses |
| Small packets pass, large ones vanish | MTU differs somewhere | `ping -M do -s 1472`, then smaller. With jumbo frames `-s 8972`, then 1472. Then `ip link show` on both machines and the MTU of each switch port |
| Every machine is a little slow, all lights flicker | Too many broadcasts, or a loop | `tcpdump -n -e broadcast`, and [switching](/networking/link/switching/) |

## The paper behind this

{% include paper.html id="metcalfe-1976" %}

## Check yourself

<details class="check">
<summary>A device on your network has the address 7a:31:c1:0b:9e:44. What can you say about it?</summary>
<p>The second digit is a, so the first byte is 01111010. The lowest bit is 0: one card. The next is 1: the address was made up. It is probably a phone with a private Wi-Fi address, a virtual machine or a container, and a list of makers will not help you.</p>
</details>

<details class="check">
<summary>Why does Ethernet put the destination first and the check value last?</summary>
<p>The destination first, so that a card or a switch can start deciding after six bytes. The check last, because it covers all that comes before it, and the sender can calculate it while the bits go out.</p>
</details>

<details class="check">
<summary>A frame is damaged on its way to a server. Who notices, and how does the data arrive in the end?</summary>
<p>The server's card notices the wrong check value, drops the frame and counts an error. Nobody is told. The sender's TCP never gets an acknowledgement for that piece, and sends it again.</p>
</details>

<details class="check">
<summary>You enable jumbo frames of 9,000 bytes on two servers, but not on the switch between them. Ping works, and connections open. Copying a file hangs, and so does a login with ssh. Why?</summary>
<p>Pings and the packets that open a connection are small, so they fit. The file is sent in frames of 9,000 bytes, which the switch drops as too long. The login hangs because one of the first messages of ssh is already longer than 1,500 bytes. A switch cannot send an error message, so both sides just wait. Every device on the network has to agree on the MTU.</p>
</details>
