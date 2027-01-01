---
title: "Watching a network: SNMP, syslog, flows and NTP"
description: See what was going on last night, turn counters into rates, and find out why the clocks matter more than you think.
level: Intermediate
time: 90 min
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

Every value has a number, the **OID** (object identifier). It is a path through a tree: `1.3.6.1.2.1.1.5.0` is the name of the device, and `...31.1.1.1.6.35` is the number of bytes that have come in through interface 35. Four branches are enough for most of the work. The number of the interface comes last:

| OID | Name | What it holds |
| --- | --- | --- |
| `1.3.6.1.2.1.2.2.1.2` | `ifDescr` | The names of the interfaces |
| `1.3.6.1.2.1.2.2.1.8` | `ifOperStatus` | 1 is up, 2 is down |
| `1.3.6.1.2.1.31.1.1.1.6` | `ifHCInOctets` | Bytes that have come in |
| `1.3.6.1.2.1.31.1.1.1.10` | `ifHCOutOctets` | Bytes that have gone out |

The dictionary that translates between numbers and names is called a **MIB**. Each maker has MIBs for its own devices, and programs that draw curves bring them along. Ubuntu leaves them out for legal reasons, so on this page you see numbers. (`iso.3.6.1` is the same as `1.3.6.1`. The first number is the only one that is always given a name.)

Version 2c protects this with a password in readable form, the **community**. The usual one is `public`, and everybody knows that. Version 3 has users and encryption. Do not give SNMP to anyone outside of your own management network, and allow only reading.

The device can also report by itself, with a **trap**. A trap is a single UDP packet. If it gets lost, you will never know. So do not rely on traps alone.

You do not have to write the asking yourself. LibreNMS finds switches and routers by itself and is quickly set up, so it suits an office. Zabbix can do more and wants more care. Prometheus with Grafana is at home where people write programs. All of them ask all devices all the time, keep the answers, and draw the curves. Look up for how long yours keeps them. Prometheus throws everything away after 15 days, if you don't tell it otherwise. LibreNMS keeps the values of every five minutes for a week, and after that only averages: over half an hour, over two hours, over a day. So a peak from last month is no longer in the curve. If you still need a bad night, make a copy of it in time. What they cannot do for you is to read the curves, and this page is about that.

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

Collect them in **one** place. A device that has just crashed cannot tell you what happened, but its last lines are on another machine. And let the collector write down when each line *arrived*. Then all lines have the time of one clock, even if the senders' clocks are wrong.

### Step 5: Who was it? Flow records

A router can write a short note for every conversation: from, to, ports, bytes, start and end. Not the contents. It is like a telephone bill. In this way you can keep weeks for the space that one minute of tcpdump would need.

Choose the place where the notes are written. Behind an [address translation](/networking/ip/nat/), on the outer side, everybody has the same address, and the bill does not help you. So write it on the inside.

With very fast lines, only one packet in 1,000 is looked at (**sampling**). For "who fills the line?" this is good enough, and for "did this one small packet get through?" it is not.

### Step 6: Everything depends on the clocks

The switch says "port down at 03:00:14", and the server says "connection lost at 03:02:41". Did one cause the other? You only know if both clocks are right.

**NTP** (network time protocol, UDP port 123) keeps them together. The difficulty: when you ask someone for the time, the answer is already old when it arrives. How old? NTP notes four times:

1. t1: I send. (my clock)
2. t2: it arrives there. (their clock)
3. t3: they reply. (their clock)
4. t4: it arrives here. (my clock)

The round trip is (t4 − t1) minus the time spent there. NTP assumes that both directions take the **same** time. Then the error of my clock is ((t2 − t1) + (t3 − t4)) / 2. If the way there takes 40 ms longer than the way back, the result is wrong by 20 ms, and nobody can notice it from here.

One time server can also simply be wrong. If you ask only one, you believe it. With two you see that they disagree, but not who is right. Ask three or more, and the one that stands alone is the liar.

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

[The lab](/networking/foundations/the-lab/) does not watch itself, unless you ask for it. `sudo apt install snmpd snmp rsyslog chrony softflowd nfdump` and `sudo ./netlab.sh extra watch` start all of it: the router answers questions and writes the telephone bill, `files` collects log lines and bills, and three computers offer the time. One of the three lies. None of it touches the clock of your own computer.

### A test every minute

The first of the four memories is the easiest one to build, and you can do it on your first day. It is a script that asks three stations and writes one line for each: your own router, the provider's first one, and a server far away. Save it as `/tmp/pings.sh`:

```bash
#!/bin/sh
# pings.sh: one line for each station. Lost packets, and the average time.
for station in 192.168.10.1 203.0.113.1 192.0.2.80; do
  ping -c 5 -i 0.2 -W 1 -q "$station" 2> /dev/null |
    awk -v head="$(date '+%F %T') $station" '
      match($0, /[0-9.]+% packet loss/) {lost = substr($0, RSTART, RLENGTH - 12)}
      /^rtt/ {split($0, t, "/"); ms = t[5]}
      END {print head, "lost", (lost ? lost : "?"), (ms ? ms " ms" : "no answer")}'
done
```

`awk` picks two numbers out of ping's last lines and prints them behind the time and the station: the loss, which is what stands before `% packet loss`, and the average, which is the fifth piece if you cut the last line at every `/`. It would be shorter to say "the sixth word of the line". But on a bad day, ping writes one word more (`+4 errors`), and then the sixth word is another one. A log that is right on good days and wrong on the bad one is worse than none. So try your script with the cable out before you trust it. Now somebody has to start it every minute. On Linux this is the job of **cron**, and its timetable is opened with `crontab -e`. In the lab, put this line into it, with the folder of your `netlab.sh`:

```text
* * * * * cd /home/you/lab && sudo ./netlab.sh run laptop sh /tmp/pings.sh >> /tmp/pings.txt 2>&1
```

The five fields in front say when: minute, hour, day of the month, month, day of the week. A `*` means every. So `0 22 * * *` is every day at 22:00, and `*/5 * * * *` every five minutes. (Here `sudo` must not ask for a password. The simplest way is to put the line into the timetable of the administrator, `sudo crontab -e`.)

During the second minute, `files` was downloading as much as it could (`files$ timeout 60 sh -c 'while :; do curl -s -o /dev/null http://192.0.2.80/big.bin; done'`):

```text
$ cat /tmp/pings.txt
2026-12-24 18:36:02 192.168.10.1 lost 0% 3.636 ms
2026-12-24 18:36:03 203.0.113.1 lost 0% 7.921 ms
2026-12-24 18:36:04 192.0.2.80 lost 0% 29.680 ms
2026-12-24 18:37:02 192.168.10.1 lost 0% 0.726 ms
2026-12-24 18:37:03 203.0.113.1 lost 0% 117.085 ms
2026-12-24 18:37:04 192.0.2.80 lost 0% 173.364 ms
2026-12-24 18:38:02 192.168.10.1 lost 0% 1.815 ms
2026-12-24 18:38:03 203.0.113.1 lost 0% 15.956 ms
2026-12-24 18:38:04 192.0.2.80 lost 0% 38.484 ms
2026-12-24 18:39:02 192.168.10.1 lost 0% 1.096 ms
2026-12-24 18:39:02 203.0.113.1 lost 0% 6.132 ms
2026-12-24 18:39:03 192.0.2.80 lost 0% 26.006 ms
```

At 18:37, your own router answers as quickly as ever. The provider's router takes 110 ms longer than a minute before, and the far server 140 ms longer. So both have got about the *same* waiting time on top, although one was near before and the other far. That is how you recognise a queue. Everything behind it waits in it once. And the queue is between your router, which has nothing on top, and the provider's: on the line to the provider. That is why there are three stations and not one. Tomorrow, when somebody says "yesterday evening it was terrible", you have the minute.

Three things about cron catch everybody once:

- **It knows nothing about your shell.** Its `PATH` is short, and variables such as a [proxy](/networking/services/proxies/) are not set. Write whole paths.
- **Nobody sees its output.** What a job prints is sent by mail to the owner of the timetable, if the machine can send mail at all. `MAILTO=you@harbor.example` in the first line of the timetable says to whom. So a good alarm prints *nothing* when all is well, and then every mail means something.
- **A job that doesn't run is silent too.** Look now and then whether the file is still growing.

What else should you ask every minute? Ping only says that a machine is alive. **Ask each service the question that its users ask, and ask every machine that stands behind a common name by itself.** Otherwise a spare hides the fault, and you learn of the first failure on the day of the second one:

| You have | Ask regularly |
| --- | --- |
| Two name servers | Both: `dig @192.168.10.1 web.harbor.example +short +time=2 +tries=1`, and the same with the other address |
| A [balancer](/networking/machines/load-balancers/) with three machines | Each of the three, with its own address: `curl -s -m 5 -o /dev/null -w '%{http_code}\n' http://ADDRESS/` |
| Two routers that share an address | Each router's own address, not only the shared one |
| A [bond](/networking/link/vlans-and-bonding/) of two cables | `Number of ports` in `/proc/net/bonding/bond0` |
| A DHCP server | How many addresses are left in the pool, from its list of leases |

(Take the line out again when you have finished.)

### Ask the router

`snmpget` asks for one value. What is your name?

```text
laptop$ snmpget -v2c -c harbor -On 192.168.10.1 1.3.6.1.2.1.1.5.0
.1.3.6.1.2.1.1.5.0 = STRING: "gw"
```

`-c harbor` is the community, so the password. `snmpwalk` lists a whole branch of the tree. Here are the names of the interfaces:

```text
laptop$ snmpwalk -v2c -c harbor 192.168.10.1 1.3.6.1.2.1.2.2.1.2
iso.3.6.1.2.1.2.2.1.2.1 = STRING: "lo"
iso.3.6.1.2.1.2.2.1.2.9 = STRING: "eth0"
iso.3.6.1.2.1.2.2.1.2.13 = STRING: "eth1"
iso.3.6.1.2.1.2.2.1.2.15 = STRING: "eth2"
```

`eth2` leads to the internet, and it has the number 15. (Your numbers will be different, and they change whenever the interfaces are made again. That is why you ask for the names first.) Now read its counter of incoming bytes, download a file of 20,000,000 bytes on another computer, wait a few seconds, and read again. The first value of each answer is the time since the start, in hundredths of a second:

```text
laptop$ snmpget -v2c -c harbor 192.168.10.1 1.3.6.1.2.1.1.3.0 1.3.6.1.2.1.31.1.1.1.6.15
iso.3.6.1.2.1.1.3.0 = Timeticks: (586) 0:00:05.86
iso.3.6.1.2.1.31.1.1.1.6.15 = Counter64: 1622
desk$ curl -4 -s -o /dev/null http://web.harbor.example/big.bin
laptop$ snmpget -v2c -c harbor 192.168.10.1 1.3.6.1.2.1.1.3.0 1.3.6.1.2.1.31.1.1.1.6.15
iso.3.6.1.2.1.1.3.0 = Timeticks: (2774) 0:00:27.74
iso.3.6.1.2.1.31.1.1.1.6.15 = Counter64: 20317739
```

That is 20,317,739 − 1,622 = 20,316,117 bytes in 21.88 seconds, so 7.4 Mbit/s on average. Look at the two traps in this:

- The file had 20,000,000 bytes, and the counter has 316,117 more. These are the headers. A counter counts everything, not only what the user wanted. (Inside one computer, the lab hands on several packets in one piece, so there are few headers. On a real cable, they are about 5 %.)
- The download took less than four seconds, and the line was completely full in this time. The average over 21.88 seconds does not show that.

And one for your own scripts: this router looks at its own counters only about every three seconds. If you ask faster, you get the same number twice, and then a jump. A curve can only be as fine as the device is.

### The router does not answer: find it, repair it, prove it

With a wrong community, there is no error message. The device just says nothing:

```text
laptop$ snmpget -v2c -c wrong -r 0 -t 2 192.168.10.1 1.3.6.1.2.1.1.5.0
Timeout: No Response from 192.168.10.1.
```

Now somebody asks from `files`, with the right community:

```text
files$ snmpget -v2c -c harbor -r 0 -t 2 192.168.10.1 1.3.6.1.2.1.1.5.0
Timeout: No Response from 192.168.10.1.
```

The same words. A wrong password, a forbidden address and a firewall all look like this from here. **Find it** on the other end: does the question arrive at the router?

```text
gw$ tcpdump -t -n -i any udp port 161
eth1  In  IP 192.168.20.5.59174 > 192.168.10.1.161:  C="harbor" GetRequest(28)  .1.3.6.1.2.1.1.5.0
```

It does, with `C="harbor"`, and no answer goes out. So it is not the network, and not a firewall on the way. The program on the router has decided to be silent. Look at its settings:

```text
gw$ grep rocommunity /run/netlab/watch/snmpd.conf
rocommunity harbor 192.168.10.0/24
```

Only the network 192.168.10.0/24 may ask, and `files` has the address 192.168.20.5. **Repair it** with one more line, and tell the program. (On a device of your own, the file is `/etc/snmp/snmpd.conf`, and the command is `sudo systemctl restart snmpd`. On Debian and Ubuntu there is one more trap in it: the line `agentaddress 127.0.0.1,[::1]`. With it, the program listens only for its own machine, and every question from outside ends in `Timeout`, with the right community, too. Change it to `agentaddress udp:161`. `ss -lunp` shows where it listens.)

```text
gw$ echo "rocommunity harbor 192.168.20.5" >> /run/netlab/watch/snmpd.conf
$ sudo ./netlab.sh reload snmpd
```

**Prove it** with the same question as before:

```text
files$ snmpget -v2c -c harbor 192.168.10.1 1.3.6.1.2.1.1.5.0
iso.3.6.1.2.1.1.5.0 = STRING: "gw"
```

Only one address was added, not the whole network. The reason is in the next recording. What goes over the line is readable by anyone who can listen:

```text
laptop$ tcpdump -t -n -v -i eth0 udp port 161
IP (tos 0x0, ttl 64, id 28909, offset 0, flags [DF], proto UDP (17), length 71)
    192.168.10.20.49554 > 192.168.10.1.161:  { SNMPv2c C="harbor" { GetRequest(28) R=209243838  .1.3.6.1.2.1.1.5.0 } }
IP (tos 0x0, ttl 64, id 56941, offset 0, flags [DF], proto UDP (17), length 73)
    192.168.10.1.161 > 192.168.10.20.49554:  { SNMPv2c C="harbor" { GetResponse(30) R=209243838  .1.3.6.1.2.1.1.5.0="gw" } }
```

`C="harbor"` is the password, twice. Whoever reads it can ask your router as well, unless their address is forbidden. (With version 3, they would see nothing.)

### A question that nobody can read

Version 2 of SNMP sends its password through the network in clear text, and your router tells everything about itself to whoever has read it. **SNMPv3**, the version 3, repairs that. Instead of a community, there is a **user**, with two secrets: one to *prove* who asks, and one to *encrypt* what is said. In the settings of the router, two new lines take the place of the old one:

```text
gw$ grep -v '^#' /run/netlab/watch/snmpd.conf
agentaddress udp:161
sysName gw
sysLocation the cupboard beside the kitchen
sysContact ann@office.example
createUser watcher SHA-256 "grey gulls at noon" AES "two old anchors"
rouser watcher authpriv
$ sudo ./netlab.sh restart snmpd
```

`SHA-256` makes the proof, `AES` the encryption, and `authpriv` in the last line means "this user may only ask *with both*". (In the lab, the secrets stay in this file. On a machine of your own, stop `snmpd`, and let `sudo net-snmp-create-v3-user` ask you for them. They are then stored in a form that is only good for this one device.)

```text
laptop$ snmpget -v2c -c harbor -r 0 -t 2 192.168.10.1 1.3.6.1.2.1.1.5.0
Timeout: No Response from 192.168.10.1.
laptop$ snmpget -v3 -l authPriv -u watcher -a SHA-256 -A "grey gulls at noon" -x AES -X "two old anchors" 192.168.10.1 1.3.6.1.2.1.1.5.0
iso.3.6.1.2.1.1.5.0 = STRING: "gw"
```

The old question gets no answer any more. The new one is long, so put its parts into the file `~/.snmp/snmp.conf` on the computer that asks (`chmod 600`). Then the short command is enough:

```text
laptop$ cat ~/.snmp/snmp.conf
defVersion 3
defSecurityName watcher
defSecurityLevel authPriv
defAuthType SHA-256
defAuthPassphrase grey gulls at noon
defPrivType AES
defPrivPassphrase two old anchors
laptop$ snmpget 192.168.10.1 1.3.6.1.2.1.1.5.0
iso.3.6.1.2.1.1.5.0 = STRING: "gw"
```

And on the line? Here are the third and the fourth packet of such a conversation. (In the first two, the two sides only agree on a clock.)

```text
laptop$ timeout 5 tcpdump -l -t -n -v -i eth0 udp port 161
IP (tos 0x0, ttl 64, id 37858, offset 0, flags [DF], proto UDP (17), length 182)
    192.168.10.20.35403 > 192.168.10.1.161:  { SNMPv3 { F=apr } { USM B=1 T=8 U="watcher" } { ScopedPDU [!scoped PDU]db_3b_84_70_9 …
IP (tos 0x0, ttl 64, id 57631, offset 0, flags [DF], proto UDP (17), length 184)
    192.168.10.1.161 > 192.168.10.20.35403:  { SNMPv3 { F=ap } { USM B=1 T=8 U="watcher" } { ScopedPDU [!scoped PDU]11_35_51_8c_8f …
```

`U="watcher"` can be read, and that is all. The question and the answer have become numbers.

**It has better error messages, too.** With version 2, every mistake looks the same: silence. Here are four mistakes with version 3. The first has a wrong first secret, the second a wrong second one, the third a mistyped name, and the fourth forgets the encryption:

```text
laptop$ snmpget -v3 … -A 'grey gulls at night' …
snmpget: Authentication failure (incorrect password, community or key)
laptop$ snmpget -v3 … -X 'two new anchors' …
Timeout: No Response from 192.168.10.1.
laptop$ snmpget -v3 … -u wather …
snmpget: Unknown user name
laptop$ snmpget -v3 -l authNoPriv …
Error in packet
Reason: authorizationError (access denied to that object)
```

(The commands are shortened here.) Three of the four say what is wrong. Only the second is silent, because the router can't read what it was asked. So a timeout with version 3 means: the network, or the *second* secret.

There is one trap for later. Version 3 also compares clocks, against somebody who plays an old question again. If a device has lost its memory of how often it was started, your program refuses its answers with `Not in time window`. Then restart the program that asks.

### Send a log line, and lose one

`logger` sends one line: `-n` and `-P` say where to, `-d` means UDP, `-t` is the name of the program that speaks, and `-p` the kind of program and how bad it is. Here it is on its way, and in the file of the collector:

```text
laptop$ logger -n 192.168.20.5 -P 514 -d --rfc3164 -t backup -p daemon.err "disk full on /srv"
files$ tcpdump -t -n -A -i eth0 udp port 514
IP 192.168.10.20.36691 > 192.168.20.5.514: SYSLOG daemon.error, length: 52
<27>Dec 24 11:54:59 netlab backup: disk full on /srv
files$ cat /run/netlab/watch/logs/192.168.10.20.log
2026-12-24T11:54:59.066278+00:00 err backup: disk full on /srv
```

`<27>` is `daemon.err` as a number: `daemon` is kind 3, `err` is severity 3, and 3 × 8 + 3 = 27. The collector has made `err` out of it again, and the time in front is the collector's. There is one file for each sender. On a server of your own, the program is `rsyslogd`, its settings are in `/etc/rsyslog.conf`, and the lines go to `/var/log/syslog` on Debian and Ubuntu, and to `/var/log/messages` on Red Hat and its relatives. (On the machine itself, you can ask for a time of day: `journalctl --since 11:05 --until 11:30`, and with `-u nginx` for one program. For yesterday, write the date in front: `--since '2026-12-23 11:05'`.) As it is installed, it doesn't listen to the network at all. The two lines for that, `module(load="imudp")` and `input(type="imudp" port="514")`, stand in the file with a `#` in front. Take it away and restart the program. (`--rfc3164` above asks `logger` for the older form of the line, which every collector can read.)

Now stop the collector, with `sudo ./netlab.sh stop rsyslogd`, and send another line:

```text
laptop$ logger -n 192.168.20.5 -P 514 -d --rfc3164 -t backup "finished"; echo "exit code $?"
exit code 0
files$ tail -1 /run/netlab/watch/logs/192.168.10.20.log
2026-12-24T11:54:59.066278+00:00 err backup: disk full on /srv
```

"finished" has not arrived, and the sender says `exit code 0`: everything is fine. This is the weak point of syslog over UDP. Nobody notices that lines are missing, until the day on which they are needed.

**Find it.** Send one more, and watch at the collector:

```text
files$ tcpdump -t -n -i eth0 udp port 514 or icmp
IP 192.168.10.20.48747 > 192.168.20.5.514: SYSLOG user.notice, length: 43
IP 192.168.20.5 > 192.168.10.20: ICMP 192.168.20.5 udp port 514 unreachable, length 79
files$ ss -lunp "sport = :514"
State Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
```

The line arrives at the machine, and the machine answers "port 514 unreachable". Nobody is listening there, and `ss` confirms it. **Repair it**, and **prove it** with a new line:

```text
$ sudo ./netlab.sh start rsyslogd
laptop$ logger -n 192.168.20.5 -P 514 -d --rfc3164 -t backup "finished again"
files$ cat /run/netlab/watch/logs/192.168.10.20.log
2026-12-24T11:54:59.066278+00:00 err backup: disk full on /srv
2026-12-24T11:55:10.488615+00:00 notice backup: finished again
```

It works again. But both lines with "finished" are lost for ever. If a line should not get lost, send it over TCP, and let the sender keep what it cannot deliver. In rsyslog, this is one rule on the sender's side:

```text
*.* action(type="omfwd" target="192.168.20.5" port="514" protocol="tcp"
           queue.type="LinkedList" queue.filename="unsent"
           queue.saveOnShutdown="on" action.resumeRetryCount="-1")
```

`-1` means: try again without end. (The lab's collector only listens on UDP.) One small gap remains. Lines that are on their way at the moment when the collector crashes are lost, because TCP has already taken them from the sender. If even that must not happen, use RELP, a protocol in which the collector confirms every line (the modules `omrelp` and `imrelp` of rsyslog). And let something raise an alarm if a device has been silent for a day.

### A log that the visitor can't change

A log is often read only once, on the day after something bad. On this day, three questions decide what it is worth. Could somebody on the way read it, or write lines of their own into it? Is anything missing? And has the visitor, who was administrator on the machine, deleted their own traces?

With UDP on port 514, the answers are yes, yes and yes. Here is a better one: over TCP, encrypted, with a certificate on *both* sides, and with a queue. (It needs one more package, `rsyslog-gnutls`.)

```text
$ sudo ./netlab.sh extra safelogs
files has a second collector now, on TCP port 6514, that wants to see a certificate. The laptop
keeps its log lines in /run/netlab/watch/own.log and sends a copy to files, where they
arrive in /run/netlab/watch/safe. Write a line with: logger -u /run/netlab/watch/log.socket
```

All files of this part are in the folder `/run/netlab/watch`. Open a shell on `laptop`, on `files` and on `desk` (`sudo ./netlab.sh shell laptop`, and so on), and go there first in each of them: `cd /run/netlab/watch`.

The settings of the sender are the longest that you have seen on this page, so take them line by line. The first part says which certificates to use. They come from [the office's own authority](/networking/services/certificates/). The last part says where the lines go:

```text
laptop$ tail -n 8 sender.conf
*.* action(type="omfile" file="/run/netlab/watch/own.log" template="Line")
*.* action(type="omfwd" target="192.168.20.5" port="6514" protocol="tcp"
           StreamDriverMode="1" StreamDriverAuthMode="x509/name"
           StreamDriverPermittedPeers="files.harbor.internal"
           queue.type="LinkedList" queue.filename="unsent"
           queue.saveOnShutdown="on" action.resumeRetryCount="-1" action.resumeInterval="3")
```

`x509/name` means "look at the name in the certificate", and the line after it says which name must be there. So the laptop gives its log to nobody but the real collector. And in `collector.conf`, the same is written the other way round: `PermittedPeer=["laptop.harbor.internal"]`. One line, on its way:

```text
laptop$ logger -u log.socket -t backup "nightly backup finished"; sleep 4; cat own.log
2026-12-29T13:23:22.493755+00:00 notice backup: nightly backup finished
files$ cat safe/192.168.10.20.log
2026-12-29T13:23:27.321472+00:00 notice backup: nightly backup finished
```

It is in the laptop's own file, and a few seconds later at the collector. (If you are quicker, you read `No such file`. Right after the start of the lab, it can take 10 seconds.)

**Can somebody on the way read it?** While `files` searches the packets for some words, the laptop sends exactly these words, from a second shell: `logger -u log.socket -t backup "the keys are under the mat"`.

```text
files$ timeout 6 tcpdump -l -A -n -i eth0 tcp port 6514 2> /dev/null | grep -a -c "under the mat"
0
files$ tail -n 1 safe/192.168.10.20.log
2026-12-29T13:23:29.053127+00:00 notice backup: the keys are under the mat
```

`0` times on the wire, and still it has arrived. But a search that finds nothing proves something only if it *would* have found it. So do the same once more on the old way, port 514, without encryption (`logger -n 192.168.20.5 -P 514 -d …`):

```text
files$ timeout 4 tcpdump -l -A -n -i eth0 udp port 514 2> /dev/null | grep -a -c "under the mat"
1
```

There the words can be read by everybody on the way.

**Can a stranger write into it?** `desk` tries, without a certificate:

```text
desk$ echo "<13>Dec 29 03:00:00 laptop backup: all is well" | openssl s_client -connect 192.168.20.5:6514 -CAfile tls/ca.crt -quiet 2>&1 | tail -n 1
40C784B1B9780000:error:0A000126:SSL routines:ssl3_read_n:unexpected eof while reading:../ssl/record/rec_layer_ …
files$ tail -n 2 collector.log
2026-12-29T05:06:38.431439+00:00 err rsyslogd-2085:peer 192.168.10.30 did not provide a certificate, not permi …
```

Refused, and the collector even says who it was. In a network without guests, this line is a small alarm.

**Can the visitor delete their traces?** Somebody has logged in on the laptop with Ann's password. They are administrator now, and take out the line that shows it:

```text
laptop$ logger -u log.socket -p auth.info -t sshd "Accepted password for ann from 203.0.113.77"
laptop$ grep -v sshd own.log > /tmp/x; cat /tmp/x > own.log; cat own.log
2026-12-29T14:44:05.159678+00:00 notice backup: nightly backup finished
2026-12-29T14:44:15.817155+00:00 notice backup: the keys are under the mat
files$ cat safe/192.168.10.20.log
2026-12-29T14:44:15.022806+00:00 notice backup: nightly backup finished
2026-12-29T14:44:15.821973+00:00 notice backup: the keys are under the mat
2026-12-29T14:44:21.581835+00:00 info sshd: Accepted password for ann from 203.0.113.77
```

On the laptop, the login never happened. On `files`, it stands there, with the time. **This is the reason why logs leave the machine at once, and not once a night.** The visitor can switch the sending off *from now on*. They can't call back what is gone. So this second place must not be open to the same people: its own passwords, no login from the machines that send to it, and nobody may delete there.

**Is anything missing?** Take the collector away, and write two lines:

```text
files$ kill $(cat collector.pid)
laptop$ logger -u log.socket -t backup "line one, nobody is listening"; logger -u log.socket -t backup "line two"
files$ tail -n 1 safe/192.168.10.20.log
2026-12-29T14:44:21.581835+00:00 info sshd: Accepted password for ann from 203.0.113.77
files$ sh again.sh collector; until grep "line two" safe/192.168.10.20.log > /dev/null; do sleep 1; done; tail -n 2 safe/192.168.10.20.log
2026-12-29T14:44:47.252233+00:00 notice backup: line one, nobody is listening
2026-12-29T14:44:47.253821+00:00 notice backup: line two
```

They waited at the sender, and came when the collector was back. (`again.sh` starts it again, and the loop with `until` waits for the second line. It took 14 seconds here: the sender does not notice that the collector is back, it only knocks again from time to time. The times are those of the arrival at the collector. If you want the time of the event, let the sender write it into the line.)

**The fault that this causes** is silence. A year later, the certificate of the collector has expired:

```text
files$ cd tls; sh sign.sh files.harbor.internal 0; cd ..; sh again.sh collector
laptop$ sh again.sh sender; sleep 1; logger -u log.socket -t backup "are you there?"
files$ grep -c "are you there" safe/192.168.10.20.log
0
```

"are you there?" doesn't arrive. No user complains, no light turns red, and every machine of the company fills its queue. Nobody notices, until the day on which the log is needed. The reason is in the sender's own messages:

```text
laptop$ grep expired sender.log | tail -n 1
2026-12-29T13:23:55.100525+00:00 err rsyslogd:not permitted to talk to peer '192.168.20.5', certificate invalid: certificate exp …
```

`certificate expired`, in clear words, in a file that nobody reads. Repair it, and the line arrives after some seconds, late but not lost. (Sometimes even twice, because the sender wasn't sure about its first try. That is the better mistake of the two.)

```text
files$ cd tls; sh sign.sh files.harbor.internal 90; cd ..; sh again.sh collector; sleep 12; tail -n 2 safe/192.168.10.20.log
2026-12-29T13:24:06.019683+00:00 notice backup: are you there?
2026-12-29T13:24:06.025889+00:00 notice backup: are you there?
```

So every collection of logs needs one more small program: something that notices **silence**. On the collector, it can be this short. Save it as `silent.sh`, beside the folder `safe`:

```bash
# silent.sh MINUTES: which sender has said nothing for so long?
find safe -name '*.log' -mmin +"$1" -printf '%f has been silent since %TY-%Tm-%Td %TH:%TM\n'
```

```text
files$ bash silent.sh 60
192.168.10.20.log has been silent since 2026-12-29 10:24
```

(To see this in the lab, set the time of the file back: `touch -d "3 hours ago" safe/192.168.10.20.log`. Without it, the script prints nothing, and that is the good answer.)

Let it run every hour, and send you its output if there is any. A machine that is on always says *something*, once an hour at the latest. If it doesn't, it is off, or its log is broken, or somebody has switched it off on purpose. You want to know all three.

### Who filled the line?

Start with empty records, so that nothing from before is counted: `sudo ./netlab.sh fix`, and `sudo ./netlab.sh extra watch` again. First, how long does an answer take when everything is quiet? Then something starts on `files`. Imagine that you have not seen this second command:

```text
laptop$ ping -c 5 -q web.harbor.example | tail -1
rtt min/avg/max/mdev = 24.267/24.758/25.081/0.303 ms
files$ for i in 1 2 3 4 5; do curl -4 -s -o /dev/null http://web.harbor.example/big.bin; done &
desk$ curl -4 -s -o /dev/null -r 0-1999999 http://web.harbor.example/big.bin
laptop$ ping -c 5 -q web.harbor.example | tail -1
rtt min/avg/max/mdev = 47.135/116.214/198.632/51.856 ms
```

The answers now take 116 ms instead of 25 on average, and up to 199. "The internet is slow." The router has written its bills, and `nfdump` adds them up. `-A dstip` means "one sum for each receiver", and `-O bytes` sorts by size:

```text
files$ nfdump -R /run/netlab/watch/flows -q -A dstip -O bytes -n 4 -o 'fmt:%da %byt'
    192.168.20.5   80.7 M
   192.168.10.30    2.0 M
      192.0.2.80   583420
   192.168.10.20     1140
```

There it is. `files` has received 80.7 MB, and `desk`, the only person who was downloading something, 2 MB. From where, and what was it?

```text
files$ nfdump -R /run/netlab/watch/flows -q -A srcip,srcport,dstip -O bytes -n 1 -o 'fmt:%sa %sp %da %byt'
      192.0.2.80     80     192.168.20.5   80.7 M
```

From port 80, so from a web server. And when? Here is every single conversation, with its start and its duration:

```text
files$ nfdump -R /run/netlab/watch/flows -q -O tstart -o 'fmt:%ts %td %sa %sp %da %byt' 'dst host 192.168.20.5 and port 80'
2026-12-24 12:55:34.590     00:00:03.601       192.0.2.80     80     192.168.20.5   20.2 M
2026-12-24 12:55:38.583     00:00:03.567       192.0.2.80     80     192.168.20.5   20.2 M
2026-12-24 12:55:42.594     00:00:03.503       192.0.2.80     80     192.168.20.5   20.2 M
2026-12-24 12:55:46.611     00:00:03.504       192.0.2.80     80     192.168.20.5   20.2 M
```

One after the other, 20.2 MB in 3.5 seconds each. That is 46 Mbit/s, and the line can do 50. (There were five downloads. The last one is not in the list yet, because the router writes the bill when a conversation is over, or after a while.) You could ask the same question tomorrow about today: `-t 2026/12/24.03:00-2026/12/24.03:30` picks out half an hour. (Only conversations that began *and* ended in that time are shown. So choose it generously.)

So a machine does its work, and it takes the whole line for it. That is not a fault, and you cannot switch it off. **Repair it** by giving the work a limit. For `curl` it is `--limit-rate`, for `rsync` `--bwlimit`, and for `scp` `-l`. (Or move the work to a time when nobody waits, or let the [router](/networking/transport/tcp-congestion/) sort the queue.)

```text
files$ curl -4 -s --limit-rate 1M -o /dev/null http://web.harbor.example/big.bin &
laptop$ ping -c 10 -q web.harbor.example | tail -1
rtt min/avg/max/mdev = 24.341/26.346/32.020/2.429 ms
```

**The proof** is the ping while the work is running: 26 ms instead of 116. The work takes longer now, and nobody notices it.

### Is my clock right?

The laptop asks three computers for the time. `chronyc sources` shows them:

```text
laptop$ chronyc -n sources
MS Name/IP address         Stratum Poll Reach LastRx Last sample
===============================================================================
^* 192.168.20.5                  3   1   377     1    +37us[  +54us] +/-  380us
^- 192.0.2.53                    3   1   377     1    +86us[ +102us] +/-   12ms
^x 192.0.2.80                    3   1   377     1  -600.0s[-600.0s] +/-   15ms
```

`*` marks the server that is believed at the moment, `-` one that would be good as well, and `x` one that contradicts the majority. The time at 192.0.2.80 is ten minutes, 600 seconds, away from the others. With only this one in the list, the laptop would now be ten minutes wrong and quite sure of itself.

`Reach` is a memory of the last eight questions, one bit for each, written as an octal number. `377` means that all eight were answered. After a start it goes 1, 3, 7, 17, 37, 77, 177, 377.

`chronyc tracking` says how good your own clock is:

```text
laptop$ chronyc -n tracking
Reference ID    : C0A81405 (192.168.20.5)
Stratum         : 4
System time     : 0.000076557 seconds fast of NTP time
Leap status     : Normal
```

"Stratum" is the distance from an atomic clock. "Leap status: Not synchronised" means that this program has not found a good time since it was started. But don't read too much into "Normal". It stays there when no server answers any more, and "System time" stays close to 0, too. What gives it away is a line that is left out above, `Ref time (UTC)`: the time of the last good answer. It must not be older than about an hour.

On a computer without a running `chronyd`, `chronyd -Q` asks once, and only prints how wrong the clock is:

```text
desk$ chronyd -Q 'server 192.0.2.80 iburst'
2026-12-24T11:55:18Z System clock wrong by 600.001211 seconds (ignored)
desk$ chronyd -Q 'server 192.168.20.5 iburst'
2026-12-24T11:55:23Z System clock wrong by -0.000187 seconds (ignored)
```

Two servers, two answers, and the same clock. "System clock wrong by 600 seconds" can also mean that the *other* clock is wrong. Always ask a second one.

### A time server that proves who it is

NTP believes whoever answers. You have just seen that a majority protects you from *one* server with a wrong clock. It doesn't protect you if somebody sits on your line and answers for all of them. Why would anybody? Because the time decides whether a certificate is valid, whether a login is accepted, and what the log says about the night.

**NTS** adds a signature. The computer first opens a TLS connection to the server (TCP port 4460), checks its certificate, and gets keys. After that, each small NTP packet carries a proof.

```text
$ sudo ./netlab.sh extra signedtime
files gives out the time with a signature now (NTS), and the laptop asks it for that.
Its settings are in /run/netlab/watch/chrony-laptop.conf, its log is laptop-time.log beside it.
laptop$ chronyc -n sources
MS Name/IP address         Stratum Poll Reach LastRx Last sample
===============================================================================
^* 192.168.20.5                  3   1    77     2    +35us[  +72us] +/-  595us
^? 192.0.2.53                    3   1   377     1   -106us[ -106us] +/-   12ms
laptop$ chronyc -h /run/netlab/watch/talk/chronyd.sock -n authdata
Name/IP address             Mode KeyID Type KLen Last Atmp  NAK Cook CLen
=========================================================================
192.168.20.5                 NTS     1   30  128    8    0    0    8   64
192.0.2.53                     -     0    0    0    -    0    0    0    0
```

`authdata` is the new command. (It is only for administrators, so it goes through chrony's own door on this machine, a file. At work, `sudo chronyc -n authdata` finds this file by itself.) The line with `NTS` and 8 cookies (`Cook`) is signed. The other server gives the time without a proof, as everybody used to. Notice its `?` in the first list: as soon as there is one server that proves itself, chrony doesn't lean on the other one any more. In the settings, it is one word and one file. (They are in `/run/netlab/watch`, too. Stay in one shell on `laptop`, and go there first.)

```text
laptop$ grep -E "nts|server" chrony-laptop.conf
server files.harbor.internal iburst nts minpoll 1 maxpoll 2
server 192.0.2.53 iburst minpoll 1 maxpoll 2
ntstrustedcerts /run/netlab/watch/tls/ca.crt
```

(`ntstrustedcerts` is only needed for an authority of your own. On the internet, several public time servers offer NTS with normal certificates, for example `time.cloudflare.com`.)

It fails in two ways, and in both, the list says the same: `Reach 0`. The first way: somebody has "tidied up" the settings, and written the address in place of the name:

```text
laptop$ sed -i 's/server files.harbor.internal/server 192.168.20.5/' chrony-laptop.conf
laptop$ sh ask-again.sh; sleep 8; chronyc -n sources
MS Name/IP address         Stratum Poll Reach LastRx Last sample
===============================================================================
^? 192.168.20.5                  0   1     0     -     +0ns[   +0ns] +/-    0ns
^- 192.0.2.53                    3   1    77     2    -12us[  -12us] +/-   12ms
laptop$ tail -n 3 laptop-time.log
2026-12-29T04:54:14Z TLS handshake with 192.168.20.5:4460 (192.168.20.5) failed : Error in the certificate verification. The certificate is NOT trusted. The name in the certificate does not match the expected.
```

The certificate is for a *name*. You know this from [every web site](/networking/services/tls/). Write the name back before you go on: `sed -i 's/server 192.168.20.5/server files.harbor.internal/' chrony-laptop.conf`. The second way is a firewall. It lets UDP 123 pass, because "that is NTP", and knows nothing of TCP 4460:

```text
gw$ nft insert rule inet filter forward tcp dport 4460 drop
laptop$ sh ask-again.sh; sleep 12; chronyc -n sources
MS Name/IP address         Stratum Poll Reach LastRx Last sample
===============================================================================
^? 192.168.20.5                  0   1     0     -     +0ns[   +0ns] +/-    0ns
^- 192.0.2.53                    3   1   377     0   +202us[ +202us] +/-   12ms
```

This time, there is no line about it in the log for a while, because a dropped packet makes no noise. `nc -zvw 2 files.harbor.internal 4460` finds it in two seconds.

And a last trap, which is a nice little circle. To check a certificate, a computer needs the right time. To get the right time, it checks a certificate. A machine whose clock has lost its battery and says 1970 can therefore never get the time by NTS alone. A normal time server beside it does not help either. You have just seen why: 192.0.2.53 answered, and still there was no `*`. As long as one server in the list has to prove itself, chrony waits for it. So set the clock of such a machine once by hand (`sudo date -s "2027-01-01 09:00"`). For devices without a battery, chrony has the line `nocerttimecheck 1`: until the clock has been set for the first time, it does not look at the dates in the certificate. Use it only there, because for this moment a certificate that has long expired is good enough, too.

### No time any more: find it, repair it, prove it

Build the lab again first, so that the laptop asks all three servers, without signatures: `sudo ./netlab.sh fix`, and `sudo ./netlab.sh extra watch`. Cause the fault yourself, and wait for a minute:

```text
gw$ nft insert rule inet filter forward udp dport 123 drop
laptop$ chronyc -n sources
MS Name/IP address         Stratum Poll Reach LastRx Last sample
===============================================================================
^? 192.168.20.5                  3   2     0    36    +39us[  +49us] +/-  650us
^? 192.0.2.53                    3   2     0    36   +136us[ +146us] +/-   12ms
^? 192.0.2.80                    3   2     0    38  -600.0s[-600.0s] +/-   13ms
```

`Reach 0`: not one of the last eight questions was answered, by anyone. All three have `?`. Three servers in three places do not fail at the same moment, so **look for the cause** on the way that they share:

```text
gw$ tcpdump -t -n -i any udp port 123 and host 192.168.20.5
eth0  In  IP 192.168.10.20.50900 > 192.168.20.5.123: NTPv4, Client, length 48
```

The question comes *in* to the router, and does not go *out* again. So the router drops it. Look at its rules, with their numbers:

```text
gw$ nft -a list chain inet filter forward
table inet filter {
	chain forward { # handle 1
		type filter hook forward priority filter; policy drop;
		udp dport 123 drop # handle 8
		ct state established,related accept # handle 2
		ct state invalid drop # handle 3
		iifname { "eth0", "eth1" } accept # handle 5
		meta l4proto ipv6-icmp accept # handle 6
		limit rate 5/second burst 5 packets log prefix "gw-drop: " # handle 7
	}
}
```

The first rule. **Repair it**, by its number, and wait for ten seconds:

```text
gw$ nft delete rule inet filter forward handle 8
laptop$ chronyc -n sources
MS Name/IP address         Stratum Poll Reach LastRx Last sample
===============================================================================
^* 192.168.20.5                  3   2     3     3   -237us[ -585us] +/-  619us
^- 192.0.2.53                    3   2     7     1   -366us[ -366us] +/-   12ms
^x 192.0.2.80                    3   2     7     1  -600.0s[-600.0s] +/-   13ms
```

**The proof** is a `Reach` that grows, and a `*`. In a company where UDP 123 to the outside is closed on purpose, the repair is a different one: use the company's own time server.

Nothing happened to the laptop's clock in this half minute, and `chronyc -n tracking` went on saying `Leap status: Normal`. That is the danger: a clock without a time server goes on, and drifts by a second or so a day. You notice it weeks later, when the certificates fail.

### Put a wrong clock right

The lab does not change the clock of your computer. On a real machine these are the steps. First, who keeps the clock there? `timedatectl` says "System clock synchronized: yes" or "no".

| | `chrony` | `systemd-timesyncd` |
| --- | --- | --- |
| Whom does it ask? | `chronyc sources` | `timedatectl timesync-status` |
| Its settings | `/etc/chrony/chrony.conf` (Red Hat: `/etc/chrony.conf`), a line `server 192.168.20.5 iburst` | `/etc/systemd/timesyncd.conf`, a line `NTP=192.168.20.5` |
| Read them again | `sudo systemctl restart chrony` (Red Hat: `chronyd`) | `sudo systemctl restart systemd-timesyncd` |
| Set the clock now | `sudo chronyc makestep` | The restart does it |
| The proof | `chronyc tracking`: "System time" is close to 0, and "Ref time" is only minutes old | `timedatectl`: "synchronized: yes" |

Why do you need `makestep`? Because a chrony that is already running moves a clock *slowly*. It makes the seconds a little shorter or longer, until the time is right, because many programs cannot stand a time that jumps, and least of all one that jumps back. It gains at most one second in twelve, so ten minutes would take two hours. On a machine that nobody can use anyway, jump. On a running database, let it creep. (Mind the restart in the table. On Debian and Ubuntu, the settings contain the line `makestep 1 3`. With it, chrony jumps by itself in the first three updates after a start, if the clock is wrong by more than a second. So on the machine with the database, put a `#` in front of this line *before* you restart chrony.)

On Windows, `w32tm /query /status` shows the source, and `w32tm /resync` asks it now.

### A night to investigate

You have learned the four kinds of memory. Now use them together. The office has a line of 50 Mbit/s. The web shop runs on a machine in this office, 192.168.20.7. In the morning, its owner writes: "From three o'clock on, my customers got errors for more than ten minutes. It must be the provider." This is what you have collected:

```text
The line to the internet, incoming plus outgoing, average of five minutes
  02:55   1 Mbit/s
  03:00  29 Mbit/s
  03:05  47 Mbit/s
  03:10  35 Mbit/s
  03:15   1 Mbit/s

A ping to the provider, once a minute
  until 03:01     24 ms, nothing lost
  03:02 to 03:13  170 to 200 ms, 1 of 5 lost
  from 03:14      24 ms, nothing lost

Flow records, 03:00 to 03:20, the largest three
  192.168.20.5   -> 203.0.113.99  port 873   4.0 GB   03:01:58 to 03:13:41
  192.168.10.30  -> 192.0.2.80    port 443    41 MB   03:02:10 to 03:19:55
  192.168.20.7   -> 192.0.2.80    port 443    12 MB   03:00:01 to 03:19:59

Log lines at the collector, each with the time that its sender wrote into it
  sw2    03:07:12  port 7 (desk) down
  sw2    03:07:15  port 7 (desk) up
  shop   03:04:25  payment service does not answer in time
  files  03:01:58  backup started
  files  03:13:41  backup finished, 4.0 GB

chronyc tracking, this morning
  files  System time : 0.000081 seconds slow of NTP time
  sw2    System time : 0.000412 seconds fast of NTP time
  shop   Leap status : Not synchronised (its clock is 147 seconds fast)
```

Answer these five questions before you open the solution. Write down the evidence for each answer.

1. Was the line full, and from when to when? The highest average is 47, not 50.
2. Who filled it, and with what?
3. The shop complains at 03:04:25. What was the time really, and what happened at that moment?
4. The switch reports a dead port. Does it belong to the story?
5. What do you change, and how do you prove tomorrow that it helped? Is it the provider's fault?

<details class="check" markdown="1">
<summary>The solution</summary>

1. **Yes, from 03:01:58 to 03:13:41.** The ping shows it: long waiting times and lost packets mean a full queue. The averages fit. In the interval from 03:00, the line was full for only 182 of the 300 seconds, and in the one from 03:10 for 221. In the one between them, it was full all the time. (And why 47 and not 50? A line of 50 is full at about 47 of *content*. The rest are headers, and the few packets that wait too long and are thrown away.)
2. **The backup of `files`** (192.168.20.5) to a machine outside, port 873, which is rsync. 4.0 GB in 703 seconds are about 46 Mbit/s, so nearly everything that the line has. The other two are small.
3. **It was 03:01:58.** The shop's clock is 147 seconds, so 2 minutes and 27 seconds, fast. At exactly this moment the backup started. With the time as it is written, it looks as if the shop had worked for two and a half minutes *during* the backup, and you would look for another cause.
4. **No.** It lasted three seconds, it is the port of one desk, and at that time everything had already been slow for five minutes. It is a different small story. (Someone moved a cable? At three at night? Ask.)
5. **Give the backup a limit,** such as `rsync --bwlimit=2500` (kilobytes per second, so 20 Mbit/s). It then takes 27 minutes instead of 12, and 30 Mbit/s stay free. Repair the shop's clock too, so that the next search is easier. **The proof** is tomorrow's ping between three and half past three: 24 ms while the flow records show the backup running. Without the second half of this sentence, you have proved nothing, because perhaps the backup did not run at all. The provider has delivered what was ordered.

</details>

## Build it by hand

You will build the four calculations that every monitoring system does: rates from counters, the severity of a message, the correction of a clock, and an alarm that does not cry wolf. It is about 75 lines. Put the five pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 5 inside `if __name__ == "__main__":`.

### Build 1: From counters to speed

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

### Build 5: Use it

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

Try each one before you open the solutions. The results to expect are in brackets.

1. A counter is set to 0 by a restart. Extend `rate` so that it uses the time since the start and gives "unknown" instead of a peak. (With the readings of Build 5 and a fourth one, 60 seconds later, on a device that has been running for 45 seconds: 24.0, 24.0, unknown. One trap: after a long break, the device may have been running for *longer* than before, and has restarted all the same.)
2. Ask three time servers, one of which is wrong by ten minutes. How do you find the liar? Is it also possible with two? (The two that agree. With two servers: no.)
3. Write a script that asks the lab's router every 5 seconds and prints the speed of each interface. Run it on `laptop`, and download `big.bin` three times on `desk`. (About 40 to 49 Mbit/s come in on `eth2` and go out on `eth0`. `eth1` stays at 0.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
# 1: know when the device has started again
def rate_or_none(old, new, bits=64):
    """A reading: (my time, seconds since the device started, bytes)."""
    passed = new[0] - old[0]
    if new[1] < passed:        # it runs for less time than has passed
        return None            # so it has started in between: we do not know
    return (new[2] - old[2]) % 2 ** bits * 8 / passed


readings = [(0, 9000, 4_100_000_000), (60, 9060, 4_280_000_000),
            (120, 9120, 165_032_704), (180, 45, 90_000_000)]
for old, new in zip(readings, readings[1:]):
    speed = rate_or_none(old, new, 32)
    print("unknown" if speed is None else f"{speed / 1e6:.1f} Mbit/s")


# 2: the liar among the time servers
def believable(answers):
    """Answers: {server: (my error, how sure)}. Who agrees with most?"""
    best = []
    for error, _ in answers.values():
        group = [name for name, (other, sure) in answers.items()
                 if abs(other - error) <= sure + 0.001]
        best = max(best, group, key=len)
    return best if len(best) > len(answers) / 2 else []


three = {"files": (0.002, 0.010), "dns": (-0.001, 0.012), "web": (600, 0.015)}
print("three:", believable(three))
print("two:  ", believable({name: three[name] for name in ("files", "web")}))
```

The first one compares two clocks: my own, and the time since the device's start. If the device has been running for less time than has passed for me, it must have started in between. In the second one, every server says how wrong my clock is, and how sure it is of that.

For the third one, open a shell with `sudo ./netlab.sh shell laptop`, and start the script there:

```py
import subprocess
import time

NAME = "1.3.6.1.2.1.31.1.1.1.1"
IN, OUT = "1.3.6.1.2.1.31.1.1.1.6", "1.3.6.1.2.1.31.1.1.1.10"


def walk(branch):
    """One branch of the tree: {number of the interface: value}."""
    answer = subprocess.run(
        ["snmpwalk", "-v2c", "-c", "harbor", "-Oqn", "192.168.10.1", branch],
        capture_output=True, text=True, check=True).stdout
    pairs = [line.split(" ", 1) for line in answer.splitlines()]
    return {oid.rsplit(".", 1)[1]: value.strip('"') for oid, value in pairs}


names = walk(NAME)
before, came, went = time.monotonic(), walk(IN), walk(OUT)
while True:
    time.sleep(5)
    now, came2, went2 = time.monotonic(), walk(IN), walk(OUT)
    line = ""
    for number, name in names.items():
        speeds = [(int(new[number]) - int(old[number])) * 8 / (now - before)
                  for old, new in ((came, came2), (went, went2))]
        if name != "lo":
            line += "   {}: in {:4.1f}, out {:4.1f}".format(
                name, speeds[0] / 1e6, speeds[1] / 1e6)
    print(line, flush=True)
    before, came, went = now, came2, went2
```

```text
   eth0: in  0.0, out  0.0   eth1: in  0.0, out  0.0   eth2: in  0.0, out  0.0
   eth0: in  0.4, out 40.3   eth1: in  0.0, out  0.0   eth2: in 40.3, out  0.4
   eth0: in  0.5, out 49.1   eth1: in  0.0, out  0.0   eth2: in 49.1, out  0.5
   eth0: in  0.0, out  0.0   eth1: in  0.0, out  0.0   eth2: in  0.0, out  0.0
```

In on `eth2`, out on `eth0`: so the traffic goes from the internet to a computer in the office. You have found the direction and the network without looking at a single packet.

</details>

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

| What you see | Likely cause | How to check, and the repair |
| --- | --- | --- |
| SNMP: `Timeout: No Response` | Wrong community, your address is not allowed, or a firewall | On the device: `tcpdump -n udp port 161`. The question arrives and there is no answer: community and addresses in `snmpd.conf`, then restart `snmpd`. It does not arrive: the rules on the way |
| Sudden peaks to impossible values | A 32-bit counter has run over, or the device has restarted | Read the 64-bit counters (`ifHC...`). Read the time since the start as well, and throw away the first value after a restart |
| Curves with gaps | The question got lost (UDP), or the device had no time | A longer timeout with a second try (`-t 5 -r 2`), and fewer values at once |
| Curves of the wrong interface since a restart | The numbers of the interfaces have changed | `snmpwalk` for the names. Set your program to find interfaces by name |
| No syslog from one device | The collector is not listening, UDP 514 is blocked, or the device sends only what is worse than a certain severity | `ss -lunp` on the collector, then `logger -n SERVER -P 514 -d test` and `tcpdump` there. Start the collector, open the port, or change the severity on the device |
| No log lines from *any* device since a certain day | The certificate of the collector, or its disk | The sender's own messages: `certificate expired`, `suspended`. Repair it, and the queues empty themselves. Then set up an alarm for silence |
| SNMPv3: `Authentication failure`, `Unknown user name`, `authorizationError` | The first secret, the name, or a level that is too low | The message says which. A *timeout* with version 3 is the network, or the second secret |
| NTS: `Reach 0`, and normal NTP to the same server works | TCP 4460 is closed, or the name isn't the one in the certificate | `nc -zv SERVER 4460`, then the log of `chronyd`: `TLS handshake … failed` |
| Events in the wrong order | Clocks, or time zones | `chronyc tracking` on each sender. NTP everywhere, and UTC everywhere |
| `chronyc sources` shows `?` and Reach 0 | UDP 123 is blocked, or the server is gone | Follow the question with `tcpdump -n udp port 123` to the place where it ends. Open the port, or use a time server inside |
| `chronyc sources` shows `x` | This server contradicts the others | Take it out of `chrony.conf`. If all have an `x`, there is no majority: you need more servers |
| The clock is wrong by minutes, and stays wrong | It is being corrected slowly | `sudo chronyc makestep` |
| The line is slow every night at the same time | A machine does its work and takes everything | Flow records for that time. Give the work a limit (`--bwlimit`), and prove it with a ping while it runs |

## Check yourself

<details class="check">
<summary>After a break-in, the log of the server shows nothing unusual. The collector shows three logins at night. What do you conclude, and what do you believe from now on?</summary>
<p>Somebody was administrator on the server and has cleaned up. So nothing that this server says about itself is worth much any more: not its log, not its list of programs. Believe only what others say about it: the collector, the flow records of the router, the firewall. And treat it as lost: install it again.</p>
</details>

<details class="check">
<summary>Two readings, 300 seconds apart: 12,000,000,000 and 15,750,000,000 bytes. How fast was it, and could the line of 100 Mbit/s have been full in between?</summary>
<p>3,750,000,000 bytes × 8 / 300 s = 100 Mbit/s. It was full the whole time, not just in between. If it had been 50, it could still have been full for half of the time.</p>
</details>

<details class="check">
<summary>The line between two offices is full at three in the morning. Which of the four kinds of records tells you why?</summary>
<p>The flow records: which addresses, which ports, how many bytes. The counters say only that it was full, and syslog at best when.</p>
</details>

<details class="check">
<summary>What does <code>&lt;13&gt;</code> mean in front of a syslog line?</summary>
<p>13 = 1 × 8 + 5: facility 1, "user", severity 5, "notice". Nothing bad.</p>
</details>

<details class="check">
<summary>After a power cut, nobody can log in, and every web page has an "invalid certificate". The network works. What is your first look?</summary>
<p>At the clock. After a power cut, machines with an empty battery start in the year 2000 or so. Certificates are then not valid yet, and Kerberos refuses. <code>date</code>, and then the way to the time server.</p>
</details>
