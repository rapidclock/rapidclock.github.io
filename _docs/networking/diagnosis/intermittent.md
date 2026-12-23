---
title: "Sometimes it works"
kind: playbook
description: Intermittent faults are frightening because they vanish when you look. But "sometimes" always hides a rule. Find out what it depends on, and you have the fault.
level: Advanced
time: 35 min
prereqs:
  - /networking/diagnosis/cannot-connect/
  - /networking/diagnosis/slow/
next:
  - /networking/diagnosis/case-files/
  - /networking/diagnosis/final-challenge/
---

## The situation

"Sometimes it works and sometimes it doesn't." You go there, you try it, it works. You go away, and the phone rings.

It feels like chance. It hardly ever is. Computers do not have moods. If the same request works at ten and fails at eleven, then something was **different**, and nobody has noticed what. So don't ask "why does it fail?" Ask:

> What do all the times that fail have in common, and none of those that work?

There are only seven common answers. This page gives you the sign and the test for each of them.

## The way through

### First: turn feelings into a list

As long as "sometimes" is a feeling, you can't work with it. Let the computer try all day, and write down the time and the result:

```bash
while true; do
  printf '%s ' "$(date +%T)"
  curl -s -o /dev/null -m 10 -w '%{exitcode} %{remote_ip} %{time_connect} %{time_total}\n' https://web.harbor.example/
  sleep 10
done | tee attempts.txt
```

Let it run in **two places** if you can: on the machine that complains, and on one that is close to the server. After an hour you have a table instead of a rumour. Now you can count: is it one in three? Always the same `remote_ip`? Every hour at the same minute? Does the other place fail at the same moments?

### 1. It depends on the size

**The sign:** The connection is made, small things work, and large ones hang for ever. SSH logs in and then freezes at the first long listing. The page's title appears, and the page doesn't.

Somewhere on the way, large packets don't fit through, and nobody says so. The router that throws them away should send a message, and this message has been blocked. You know this from [the packet size](/networking/ip/the-ip-packet/) and from [ICMP](/networking/ip/icmp/). It is most common with VPNs and tunnels, because their envelope takes away some of the space.

**The test:** the same ping, once small and once full, and forbidden to be cut up:

```text
laptop$ ping -c 3 -s 1300 -M do 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 1300(1328) bytes of data.
1308 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=32.6 ms
1308 bytes from 192.0.2.80: icmp_seq=2 ttl=61 time=26.7 ms
1308 bytes from 192.0.2.80: icmp_seq=3 ttl=61 time=25.1 ms
```

```text
laptop$ ping -c 3 -s 1472 -M do 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 1472(1500) bytes of data.

--- 192.0.2.80 ping statistics ---
3 packets transmitted, 0 received, 100% packet loss, time 2025ms
```

Silence at 1472, and 1300 gets through: this is proof. And this is what the server sees when somebody wants to download a large file (without the options):

```text
web$ tcpdump -ni eth0 tcp port 80
00:37:58.670813 IP 203.0.113.2.48352 > 192.0.2.80.80: Flags [P.], seq 1:81, ack 1, win 502, length 80
00:37:58.671063 IP 192.0.2.80.80 > 203.0.113.2.48352: Flags [.], ack 81, win 509, length 0
00:37:58.675585 IP 192.0.2.80.80 > 203.0.113.2.48352: Flags [P.], seq 1:2897, ack 81, win 509, length 2896
00:37:58.676340 IP 192.0.2.80.80 > 203.0.113.2.48352: Flags [P.], seq 2897:5793, ack 81, win 509, length 2896
00:37:58.676596 IP 192.0.2.80.80 > 203.0.113.2.48352: Flags [P.], seq 5793:8689, ack 81, win 509, length 2896
00:37:58.676692 IP 192.0.2.80.80 > 203.0.113.2.48352: Flags [P.], seq 8689:11585, ack 81, win 509, length 2896
00:37:58.676746 IP 192.0.2.80.80 > 203.0.113.2.48352: Flags [P.], seq 11585:14481, ack 81, win 509, length 2896
00:37:58.754951 IP 192.0.2.80.80 > 203.0.113.2.48352: Flags [.], seq 14481:15929, ack 81, win 509, length 1448
00:37:59.004631 IP 192.0.2.80.80 > 203.0.113.2.48352: Flags [.], seq 1:1449, ack 81, win 509, length 1448
00:37:59.483831 IP 192.0.2.80.80 > 203.0.113.2.48352: Flags [.], seq 1:1449, ack 81, win 509, length 1448
00:38:00.475358 IP 192.0.2.80.80 > 203.0.113.2.48352: Flags [.], seq 1:1449, ack 81, win 509, length 1448
```

The question has arrived. The server answers with several large packets, and none is ever confirmed. So it sends the first piece, `seq 1:1449`, again: at 59.0, at 59.5, at 60.5, and it waits twice as long each time. It will go on like this for minutes, and the client sees nothing at all.

**The cure:** allow the ICMP message "too big" on every firewall. If you can't, make the packets smaller: MSS clamping on the router, or a smaller MTU on the tunnel's card.

{% include viz.html type="packet-walk" what="tcp" fault="blackhole" title="Small packets pass, and large ones vanish" %}

### 2. It depends on which one you get

**The sign:** One in two fails, or one in three. The proportion is strangely exact.

Behind the name there are several machines, and one of them is ill. A [load balancer](/networking/machines/load-balancers/) deals them out in turn, or DNS gives several addresses. **The test:** ask each one by itself, without the balancer:

```bash
for ip in 10.1.1.11 10.1.1.12 10.1.1.13; do
  curl -s -o /dev/null -m 5 -w "$ip %{http_code}\n" --resolve shop.example:443:$ip https://shop.example/
done
```

The same happens on a much deeper level: when two cables are [bonded](/networking/link/vlans-and-bonding/) or a provider has several lines, each connection is assigned to one of them. Then connection A *always* works and connection B *never* does, and it depends only on the port number. `nc -p` with different source ports makes this visible.

### 3. It depends on IPv4 or IPv6

**The sign:** The browser works, and the old program doesn't. Or everything works, but with a small delay at the beginning. Or it works at home and not in the office.

Nearly all programs today try both and take what answers first. That is good, and it hides faults. In the lab with broken IPv6, a connection takes 295 ms instead of 80, because `curl` tries IPv6 first, waits 200 ms, and then takes the old way. Nobody would call that a fault, although half of the network has been dead for weeks. **The test** takes ten seconds and belongs at the beginning of every search:

```bash
curl -4 -sS -o /dev/null -w '%{exitcode} %{time_total}\n' https://web.harbor.example/
curl -6 -sS -o /dev/null -w '%{exitcode} %{time_total}\n' https://web.harbor.example/
```

### 4. It depends on who else is there

**The sign:** It works until a certain person comes in. Or a printer is suddenly gone, and back again an hour later.

Two devices have **the same address**. Whoever answered last gets the packets. **The test:** Ask loudly who has it, and count the voices:

```text
laptop$ arping -c 4 -I eth0 192.168.10.30
ARPING 192.168.10.30 from 192.168.10.20 eth0
Unicast reply from 192.168.10.30 [02:00:00:00:10:40]  11.805ms
Unicast reply from 192.168.10.30 [02:00:00:00:10:30]  19.638ms
Unicast reply from 192.168.10.30 [02:00:00:00:10:30]  7.718ms
Unicast reply from 192.168.10.30 [02:00:00:00:10:30]  5.591ms
Unicast reply from 192.168.10.30 [02:00:00:00:10:30]  1.422ms
Sent 4 probes (1 broadcast(s))
Received 5 response(s)
```

Two different hardware addresses for one number is one too many. The first three pairs of the address tell you the manufacturer, and the [switch's table](/networking/link/switching/) tells you the socket. **The cure:** never give out addresses by hand from the range that [DHCP](/networking/services/dhcp/) uses.

### 5. It depends on how long it was quiet

**The sign:** The connection is fine as long as you work. After lunch it is dead. In the program it says "Connection reset" or it hangs at the first click after a break.

Firewalls, NAT routers and balancers remember every connection, and forget it if nothing happens for some time. Five minutes, fifteen, an hour. Neither end is told. **The test:** open a connection, be quiet, and try again after 1, 5, 10, 30 minutes. If there is a fixed limit, it is this. **The cure:** a sign of life that comes more often than the limit, such as `ServerAliveInterval 60` for SSH or TCP keepalive for a database, whose default of two hours is far too long.

### 6. It depends on how much is going on

**The sign:** Every morning at nine. During the backup. When the campaign starts. And never when you try it by yourself in the evening.

Something is full. It might be the line ([slow](/networking/diagnosis/slow/)), but often it is a **table**:

| What is full | Where you can see it |
| --- | --- |
| The firewall's or NAT's memory for connections | `dmesg` says `nf_conntrack: table full, dropping packet` |
| The waiting room of a program | `ss -ltn`: the number under `Recv-Q` reaches the one under `Send-Q` |
| The ports for outgoing connections | "Cannot assign requested address", thousands in `TIME-WAIT` |
| The number of open files | "Too many open files" in the log |
| The pool of addresses | New devices get 169.254 addresses, and old ones work |

**The test:** count, while it is bad. Compare with the same number when it is good.

### 7. It really is chance: something loses packets

**The sign:** Everything works, but everything stutters. Sometimes a name can't be resolved, sometimes a page takes three seconds more. Without any pattern, in all programs.

That is a bad line, and here a few pings are not enough. If 4% are lost, five pings will look perfect most of the time. **Send at least fifty**, and one after the other to each station on the way:

```text
laptop$ ping -c 50 -i 0.2 -q 192.168.10.1

--- 192.168.10.1 ping statistics ---
50 packets transmitted, 50 received, 0% packet loss, time 9901ms
rtt min/avg/max/mdev = 0.416/1.198/8.264/1.264 ms
```

```text
laptop$ ping -c 50 -i 0.2 -q 203.0.113.1

--- 203.0.113.1 ping statistics ---
50 packets transmitted, 50 received, 0% packet loss, time 9902ms
rtt min/avg/max/mdev = 5.185/6.886/14.550/1.863 ms
```

```text
laptop$ ping -c 50 -i 0.2 -q 192.0.2.80

--- 192.0.2.80 ping statistics ---
50 packets transmitted, 48 received, 4% packet loss, time 9896ms
rtt min/avg/max/mdev = 23.414/27.158/90.439/9.460 ms
```

Clean up to the provider's first router, and dirty behind it. It is not your cable. It is their line, and with these three outputs you can prove it. If it had begun at the first station, then you would look at `ethtool -S` for errors, and at the cable, the Wi-Fi, or a duplex mismatch.

(Intermediate stations often answer only a few pings on purpose. If `mtr` shows loss in the middle, but none at the end, then there is none.)

### If you find nothing: set a trap

You can't stand next to it for three days. But a computer can. `tcpdump` with a ring of files records everything and keeps only the last hours:

```bash
sudo tcpdump -ni eth0 -s 128 -C 100 -W 20 -w trap.pcap host 192.0.2.80
```

Twenty files of 100 MB, and after that it starts again with the first. Agree on one thing with the person who has the fault: "When it happens, write down the time, to the second." This is the most valuable note in the whole search. Then you open the right file in [Wireshark](/networking/tools/wireshark/), and go to that second.

## Practise

<details class="check">
<summary>In <a href="/networking/foundations/the-lab/">the lab</a>, run <code>break mtu</code>. Then try <code>curl -4 http://192.0.2.80/</code> and <code>curl -4 -m 10 -o /dev/null http://192.0.2.80/big.bin</code>. Find the largest <code>ping -s</code> that gets through.</summary>
<p>The small page comes and the large file doesn't. 1372 gets through and 1373 does not, because the provider's line takes packets of 1400 bytes at most, and 28 of them are for the IP and ICMP headers.</p>
</details>

<details class="check">
<summary>SSH to a server freezes every time you go for a coffee, but never while you are typing. Which of the seven, and which line do you put in <code>~/.ssh/config</code>?</summary>
<p>Number five. <code>ServerAliveInterval 60</code>: once a minute SSH sends a small packet, so nobody on the way forgets the connection.</p>
</details>

<details class="check">
<summary>Out of 300 attempts in your list, 101 failed. All of the failed ones have the same <code>remote_ip</code>. What do you know, and what don't you know yet?</summary>
<p>You know that one of three machines behind the name is ill, and which one. You don't know yet <em>what</em> it has. Now it is no longer an intermittent fault, but a constant one with one address, and you can go to <a href="/networking/diagnosis/cannot-connect/">it does not connect</a>.</p>
</details>

## Check yourself

<details class="check">
<summary>You ping five times. No loss. Can you say that the line is good?</summary>
<p>No. With 4% loss in each direction, about 66% of all attempts with five pings are without any loss. With fifty pings, it is below 2%.</p>
</details>

<details class="check">
<summary>Why does a fault with the packet size only show up <em>after</em> the connection has been made?</summary>
<p>Because the first three packets are tiny. The first large one is the server's answer, or in TLS its certificate. That is why "connected, and then nothing" is the typical picture.</p>
</details>

<details class="check">
<summary>What is the first thing to do with a fault that appears "sometimes"?</summary>
<p>Record it: automatically, with times, and if possible from two places. Only then can you see what it depends on. Whoever starts to change things at once will believe after every change that it helped, because it works <em>sometimes</em> anyway.</p>
</details>
