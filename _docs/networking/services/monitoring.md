---
title: "Watching a network: SNMP, syslog, flows and NTP"
description: See what was going on last night, turn counters into rates, and find out why the clocks matter more than you think.
level: Intermediate
time: 25 min
prereqs:
  - /networking/link/cables-and-cards/
  - /networking/transport/ports-and-udp/
next:
  - /networking/diagnosis/
---

## The problem

"Last night at three, everything was slow." It is nine in the morning now. You run `ping`, and everything is fast. All the tools that you know show the present, and the fault lies in the past.

Without records, you can only wait until it happens again. **What do you have to collect beforehand, so that you can answer such a question?**

## Building the idea

### Step 1: Four kinds of memory

There are four kinds of records, and each answers a different question:

| What | How | Question |
| --- | --- | --- |
| **Numbers over time** | SNMP, or newer: streaming telemetry, agents | How full was the line at three? |
| **Events** | syslog | Did a port go down? Who restarted? |
| **Conversations** | Flow records (NetFlow, IPFIX, sFlow) | *Who* filled the line? |
| **Tests** | A ping every minute, a page every minute | Was it really slow, or did it only feel like it? |

None of them replaces another. The numbers say that the line was full, and the flow records say that it was the backup.

### Step 2: Asking a device: SNMP

Switches, routers, printers and power supplies have no command line in common. But almost all of them speak **SNMP** (simple network management protocol): one question over UDP port 161, one answer.

Every value has a number, the **OID** (object identifier). It is a path through a tree: `1.3.6.1.2.1.1.5.0` is the name of the device, and `...31.1.1.1.6.35` is the number of bytes that have come in through interface 35. A **MIB** is the dictionary for it.

Version 2c protects this with a password in readable form, the **community**. The usual one is `public`, and everybody knows that. Version 3 has users and encryption. Do not give SNMP to anyone outside of your own management network, and allow only reading.

The device can also report by itself, with a **trap**. A trap is a single UDP packet. If it gets lost, you will never know. So do not rely on traps alone.

### Step 3: Counters, not speeds

The device does not say "24 Mbit/s". It counts bytes from the moment it was switched on, and you ask twice:

- At 0 s: 4,100,000,000 bytes. At 60 s: 4,280,000,000.
- That is 180,000,000 in 60 s, so 3 MB/s, or 24 Mbit/s.

This has three consequences that you should know when you read such curves.

**It is an average.** If a line is completely full for five seconds and idle for the other 55, the curve shows 8 %. The users have noticed the five seconds. Ask more often if you want to see more, or look at the counter for dropped packets, which misses nothing.

**Counters run over.** An old counter with 32 bits ends at 4.3 billion. At 1 Gbit/s this takes 34 seconds. If you ask every minute, you get nonsense. Take the counters with 64 bits (`ifHC...`).

**A restart sets everything to 0.** It looks like an overflow, and gives a huge peak that never existed. So always ask for the time since the start too.

### Step 4: Events: syslog

**syslog** is a line of text over UDP port 514 (or TCP, with TLS on 6514). In front stands a number in brackets: `<27>`. It contains two things. 27 divided by 8 is 3, "a background program", and the remainder, 3 as well, is the severity: "error". 0 is the worst and 7 is chatter.

Collect them in **one** place. A device that has just crashed cannot tell you what happened, but its last lines are on another machine.

### Step 5: Who was it? Flow records

A router can write a short note for every conversation: from, to, ports, bytes, start and end. Not the contents. It is like a telephone bill. In this way you can keep weeks for the space that one minute of tcpdump would need.

With very fast lines, only one packet in 1,000 is looked at (**sampling**). For "who fills the line?" this is good enough, and for "did this one small packet get through?" it is not.

### Step 6: Everything depends on the clocks

The switch says "port down at 03:00:14", and the server says "connection lost at 03:02:41". Did one cause the other? You only know if both clocks are right.

**NTP** (network time protocol, UDP port 123) keeps them together. The difficulty: when you ask someone for the time, the answer is already old when it arrives. How old? NTP notes four times:

1. t1: I send. (my clock)
2. t2: it arrives there. (their clock)
3. t3: they reply. (their clock)
4. t4: it arrives here. (my clock)

The round trip is (t4 − t1) minus the time spent there. NTP assumes that both directions take the **same** time. Then the error of my clock is ((t2 − t1) + (t3 − t4)) / 2. If the way there takes 40 ms longer than the way back, the result is wrong by 20 ms, and nobody can notice it from here.

Clocks matter for more than comparing logs. With a wrong clock, [certificates](/networking/services/tls/) are "not valid yet" and Kerberos refuses every login.

## What people get wrong

- **"The curve shows 30 %, so the line was not the problem."** 30 % on average over five minutes can mean 100 % for a minute and a half.
- **"No alarm means that all is well."** Or that the monitoring is down. Something else has to watch the watchman.
- **"The more alarms the better."** After a week with 200 a day, nobody reads them. An alarm should mean that somebody has to do something *now*.
- **"SNMP is slow and old, so it is useless."** It is old. It is also the one thing that the switch, the printer and the power supply have in common.
- **"The server's time is right, it is a server."** Look: `chronyc tracking`.

## Try it yourself

{% include viz.html type="counter-rate" title="A counter, a curve, and what it hides" %}

1. Ask every 60 seconds. How high is the peak in the curve, and how high was it really?
2. Change to every 5 seconds. What do you see now?
3. Take the counter with 32 bits, and ask rarely. What happens to the curve?

## See it for real

Who are you? `snmpget` asks for one value. `gw` is our office router:

```text
laptop$ snmpget -v2c -c harbor -On 192.168.10.1 1.3.6.1.2.1.1.5.0
.1.3.6.1.2.1.1.5.0 = STRING: "gw"
```

`snmpwalk` lists a whole branch of the tree. Here are the names of the interfaces:

```text
laptop$ snmpwalk -v2c -c harbor 192.168.10.1 1.3.6.1.2.1.2.2.1.2
iso.3.6.1.2.1.2.2.1.2.1 = STRING: "lo"
iso.3.6.1.2.1.2.2.1.2.31 = STRING: "eth0"
iso.3.6.1.2.1.2.2.1.2.35 = STRING: "eth1"
iso.3.6.1.2.1.2.2.1.2.37 = STRING: "eth2"
```

`eth1` has the number 35. Now its counter of incoming bytes, twice, together with the time since the start in hundredths of a second:

```text
laptop$ snmpget -v2c -c harbor 192.168.10.1 1.3.6.1.2.1.1.3.0 1.3.6.1.2.1.31.1.1.1.6.35
iso.3.6.1.2.1.1.3.0 = Timeticks: (836) 0:00:08.36
iso.3.6.1.2.1.31.1.1.1.6.35 = Counter64: 756
laptop$ snmpget -v2c -c harbor 192.168.10.1 1.3.6.1.2.1.1.3.0 1.3.6.1.2.1.31.1.1.1.6.35
iso.3.6.1.2.1.1.3.0 = Timeticks: (1438) 0:00:14.38
iso.3.6.1.2.1.31.1.1.1.6.35 = Counter64: 8008
```

That is 8,008 − 756 = 7,252 bytes in 6.02 seconds, so about 9.6 kbit/s. I know what it was: five pings of 1,442 bytes each, and an ARP message of 42. It adds up to the byte.

With a wrong community there is no error message. The device just says nothing:

```text
laptop$ snmpget -v2c -c wrong -r 0 -t 2 192.168.10.1 1.3.6.1.2.1.1.5.0
Timeout: No Response from 192.168.10.1.
```

So this looks exactly like a firewall. And what goes over the line is readable by anyone:

```text
laptop$ tcpdump -t -v -i eth0 udp port 161
IP (tos 0x0, ttl 64, id 39821, offset 0, flags [DF], proto UDP (17), length 71)
    192.168.10.20.49309 > 192.168.10.1.161:  { SNMPv2c C="harbor" { GetRequest(28) R=1216910545  .1.3.6.1.2.1.1.5.0 } }
IP (tos 0x0, ttl 64, id 3873, offset 0, flags [DF], proto UDP (17), length 73)
    192.168.10.1.161 > 192.168.10.20.49309:  { SNMPv2c C="harbor" { GetResponse(30) R=1216910545  .1.3.6.1.2.1.1.5.0="gw" } }
```

`C="harbor"` is the password. A syslog line, on its way:

```text
laptop$ logger -n 192.168.20.5 -P 514 -d --rfc3164 -t backup -p daemon.err "disk full on /srv"
files$ tcpdump -t -n -A -i eth0 udp port 514
IP 192.168.10.20.49502 > 192.168.20.5.514: SYSLOG daemon.error, length: 49
<27>Dec 22 23:26:07 lab backup: disk full on /srv
```

And the clock. `chronyc sources` lists whom you ask, and `*` marks the one that is believed at the moment:

```text
laptop$ chronyc -n sources
MS Name/IP address         Stratum Poll Reach LastRx Last sample
===============================================================================
^* 192.168.20.5                  3   1   377     1    +76us[ +123us] +/-  515us
```

`Reach 377` is an octal number: the last eight questions were all answered. A 0 here means that the time server does not reply, and most often UDP port 123 is blocked.

## Build it by hand

You will build the four calculations that every monitoring system does: rates from counters, the severity of a message, the correction of a clock, and an alarm that does not cry wolf. It is about 75 lines.

### Build 1: From counters to speed

```python
def rate(old: tuple[float, int], new: tuple[float, int], bits: int = 64) -> float:
    """Two readings of a counter (seconds, bytes) become bits per second."""
    seconds, count = new[0] - old[0], new[1] - old[1]
    if count < 0:
        count += 2 ** bits                                # it has reached the end and started again from 0
    return count * 8 / seconds


def wraps_after(speed: float, bits: int) -> float:
    """Seconds until a counter of bytes is full."""
    return 2 ** bits * 8 / speed
```

### Build 2: Reading a syslog line

```python
FACILITIES = "kern user mail daemon auth syslog lpr news uucp cron authpriv ftp".split()
LEVELS = "emergency alert critical error warning notice info debug".split()


def priority(line: str) -> tuple[str, str, str]:
    """<27>text: who is speaking, and how bad is it?"""
    number, text = line[1:].split(">", 1)
    return FACILITIES[int(number) // 8], LEVELS[int(number) % 8], text
```

### Build 3: What time is it?

```python
@dataclass
class Clock:
    wrong_by: float

    def read(self, true_time: float) -> float:
        return true_time + self.wrong_by


def ask_time(mine: Clock, theirs: Clock, there: float, back: float, now: float = 1000.0) -> tuple[float, float]:
    """NTP: four times, two clocks. Returns (how far my clock is behind, the round trip)."""
    t1 = mine.read(now)
    t2 = theirs.read(now + there)
    t3 = theirs.read(now + there + 0.001)                 # the server needs a millisecond
    t4 = mine.read(now + there + 0.001 + back)
    return ((t2 - t1) + (t3 - t4)) / 2, (t4 - t1) - (t3 - t2)
```

### Build 4: When to wake somebody

```python
class Watch:
    """Raise an alarm only if something stays bad, and end it only if it stays good."""

    def __init__(self, limit: float, times: int) -> None:
        self.limit, self.times, self.row, self.alarm = limit, times, 0, False

    def see(self, value: float) -> str:
        against = (value > self.limit) != self.alarm      # does this speak against the present state?
        self.row = self.row + 1 if against else 0
        if self.row == self.times:
            self.alarm, self.row = not self.alarm, 0
            return "ALARM" if self.alarm else "over"
        return ""
```

### Build 5: A night

```python
print("a counter, read every 60 s")
readings = [(0, 4_100_000_000), (60, 4_280_000_000), (120, 165_032_704)]
for a, b in zip(readings, readings[1:]):
    print(f"  {b[1]:>13,}   {rate(a, b, 32) / 1e6:5.1f} Mbit/s")
for speed in (100e6, 1e9, 10e9):
    print(f"  at {speed / 1e6:>6,.0f} Mbit/s, 32 bits last {wraps_after(speed, 32):7.1f} s, 64 bits {wraps_after(speed, 64) / 86400 / 365:7,.0f} years")

print("syslog:", priority("<27>Dec 22 23:19:53 lab backup: disk full on /srv"))

print("time from the network, my clock is 2.5 s slow")
for label, there, back in (("the same both ways", 0.020, 0.020), ("60 ms there, 20 back", 0.060, 0.020)):
    offset, trip = ask_time(Clock(-2.5), Clock(0), there, back)
    print(f"  {label:22} correction {offset:+.3f} s, round trip {trip * 1000:.0f} ms")

load = [40, 95, 42, 91, 96, 97, 93, 60, 92, 50, 45, 40]
for times in (1, 3):
    w = Watch(90, times)
    print(f"alarm after {times} in a row:", [f"{i} min {e}" for i, v in enumerate(load) if (e := w.see(v))])
```

### Check it

```text
a counter, read every 60 s
  4,280,000,000    24.0 Mbit/s
    165,032,704    24.0 Mbit/s
  at    100 Mbit/s, 32 bits last   343.6 s, 64 bits  46,795 years
  at  1,000 Mbit/s, 32 bits last    34.4 s, 64 bits   4,680 years
  at 10,000 Mbit/s, 32 bits last     3.4 s, 64 bits     468 years
syslog: ('daemon', 'error', 'Dec 22 23:19:53 lab backup: disk full on /srv')
time from the network, my clock is 2.5 s slow
  the same both ways     correction +2.500 s, round trip 40 ms
  60 ms there, 20 back   correction +2.520 s, round trip 80 ms
alarm after 1 in a row: ['1 min ALARM', '2 min over', '3 min ALARM', '7 min over', '8 min ALARM', '9 min over']
alarm after 3 in a row: ['5 min ALARM', '11 min over']
```

- The second reading is smaller than the first, and the rate is still right. The counter ran over in between.
- With 32 bits and 10 Gbit/s, you would have to ask every three seconds.
- With unequal ways, the correction is wrong by 20 ms, half of the difference. Nothing in the numbers gives it away.
- The simple alarm goes off three times, and the patient one once, four minutes later. That is the price.
- **Break it on purpose:** remove the lines `if count < 0`. The second rate becomes negative, about -549 Mbit/s. Many homemade scripts draw exactly this.

### Take it further

1. A counter is set to 0 by a restart. Extend `rate` so that it uses the time since the start and gives "unknown" instead of a peak.
2. Ask three time servers, one of which is wrong by ten minutes. How do you find the liar? Is it also possible with two?
3. Write a script that asks the lab's router every 5 seconds and prints the speed of each interface. Then run `iperf3`.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
every minute, for each interface:
  (time, bytes) = ask the device
  speed = (bytes now - bytes before) * 8 / (time now - time before)
  smaller than before?  it ran over, or the device restarted

for the clock:
  send t1; get t2, t3 back; note t4
  correction = ((t2 - t1) + (t3 - t4)) / 2
  move the clock slowly in this direction, never in jumps

alarm only if it is bad several times in a row, and somebody can do something
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass


def rate(old: tuple[float, int], new: tuple[float, int], bits: int = 64) -> float:
    """Two readings of a counter (seconds, bytes) become bits per second."""
    seconds, count = new[0] - old[0], new[1] - old[1]
    if count < 0:
        count += 2 ** bits                                # it has reached the end and started again from 0
    return count * 8 / seconds


def wraps_after(speed: float, bits: int) -> float:
    """Seconds until a counter of bytes is full."""
    return 2 ** bits * 8 / speed


FACILITIES = "kern user mail daemon auth syslog lpr news uucp cron authpriv ftp".split()
LEVELS = "emergency alert critical error warning notice info debug".split()


def priority(line: str) -> tuple[str, str, str]:
    """<27>text: who is speaking, and how bad is it?"""
    number, text = line[1:].split(">", 1)
    return FACILITIES[int(number) // 8], LEVELS[int(number) % 8], text


@dataclass
class Clock:
    wrong_by: float

    def read(self, true_time: float) -> float:
        return true_time + self.wrong_by


def ask_time(mine: Clock, theirs: Clock, there: float, back: float, now: float = 1000.0) -> tuple[float, float]:
    """NTP: four times, two clocks. Returns (how far my clock is behind, the round trip)."""
    t1 = mine.read(now)
    t2 = theirs.read(now + there)
    t3 = theirs.read(now + there + 0.001)                 # the server needs a millisecond
    t4 = mine.read(now + there + 0.001 + back)
    return ((t2 - t1) + (t3 - t4)) / 2, (t4 - t1) - (t3 - t2)


class Watch:
    """Raise an alarm only if something stays bad, and end it only if it stays good."""

    def __init__(self, limit: float, times: int) -> None:
        self.limit, self.times, self.row, self.alarm = limit, times, 0, False

    def see(self, value: float) -> str:
        against = (value > self.limit) != self.alarm      # does this speak against the present state?
        self.row = self.row + 1 if against else 0
        if self.row == self.times:
            self.alarm, self.row = not self.alarm, 0
            return "ALARM" if self.alarm else "over"
        return ""


if __name__ == "__main__":
    print("a counter, read every 60 s")
    readings = [(0, 4_100_000_000), (60, 4_280_000_000), (120, 165_032_704)]
    for a, b in zip(readings, readings[1:]):
        print(f"  {b[1]:>13,}   {rate(a, b, 32) / 1e6:5.1f} Mbit/s")
    for speed in (100e6, 1e9, 10e9):
        print(f"  at {speed / 1e6:>6,.0f} Mbit/s, 32 bits last {wraps_after(speed, 32):7.1f} s, 64 bits {wraps_after(speed, 64) / 86400 / 365:7,.0f} years")

    print("syslog:", priority("<27>Dec 22 23:19:53 lab backup: disk full on /srv"))

    print("time from the network, my clock is 2.5 s slow")
    for label, there, back in (("the same both ways", 0.020, 0.020), ("60 ms there, 20 back", 0.060, 0.020)):
        offset, trip = ask_time(Clock(-2.5), Clock(0), there, back)
        print(f"  {label:22} correction {offset:+.3f} s, round trip {trip * 1000:.0f} ms")

    load = [40, 95, 42, 91, 96, 97, 93, 60, 92, 50, 45, 40]
    for times in (1, 3):
        w = Watch(90, times)
        print(f"alarm after {times} in a row:", [f"{i} min {e}" for i, v in enumerate(load) if (e := w.see(v))])
```

</div>
</div>

## When it breaks

| What you see | Likely cause | What to do |
| --- | --- | --- |
| SNMP: `Timeout: No Response` | Wrong community, your address is not allowed, firewall | `tcpdump udp port 161` on the device: does the question arrive? |
| Sudden peaks to impossible values | Overflow or restart | 64-bit counters; uptime |
| Curves with gaps | The question got lost (UDP), or the device had no time | Longer timeout, fewer values at once |
| Interface numbers have changed after a restart | They are not permanent | Look them up by name |
| No syslog from one device | UDP is blocked, or the wrong severity is set | `logger -n SERVER -d test`, and tcpdump |
| Events in the wrong order | Clocks, or time zones | NTP everywhere, and UTC everywhere |
| `chronyc sources` shows `?` and Reach 0 | UDP 123 is blocked | Use a time server inside |

## Check yourself

<details class="check">
<summary>Two readings, 300 seconds apart: 12,000,000,000 and 15,750,000,000 bytes. How fast was it, and could the line of 100 Mbit/s have been full in between?</summary>
<p>3,750,000,000 bytes × 8 / 300 s = 100 Mbit/s. It was full the whole time, not just in between. If it had been 50, it could still have been full for half of the time.</p>
</details>

<details class="check">
<summary>The line between two offices is full at three in the morning. Which of the four kinds of records tells you why?</summary>
<p>The flow records: which addresses, which ports, how many bytes. The counters say only that it was full, and syslog at best when.</p>
</details>

<details class="check">
<summary>What does `&lt;13&gt;` mean in front of a syslog line?</summary>
<p>13 = 1 × 8 + 5: facility 1, "user", severity 5, "notice". Nothing bad.</p>
</details>

<details class="check">
<summary>After a power cut, nobody can log in, and every web page has an "invalid certificate". The network works. What is your first look?</summary>
<p>At the clock. After a power cut, machines with an empty battery start in the year 2000 or so. Certificates are then not valid yet, and Kerberos refuses. <code>date</code>, and then the way to the time server.</p>
</details>
