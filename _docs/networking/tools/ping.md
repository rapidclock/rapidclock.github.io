---
title: "ping: Is It There, and How Far?"
description: The first tool to reach for. Learn to read every number it prints, tell five kinds of failure apart from one line of output, and turn it into a gauge for loss, delay and packet size.
kind: tool
tool: ping
level: Beginner
time: 25 min
prereqs:
  - /networking/ip/icmp/
next:
  - /networking/tools/traceroute/
  - /networking/diagnosis/cannot-connect/
---

## What it is for

Someone says "the website is down". That sentence could mean a dead server, a cut cable, a full disk, a typing mistake or a lunch break. Before you can fix anything you have to cut that list down, and the fastest cut is one question: **do packets get there and back at all?**

`ping` asks exactly that. It sends a small message that says "please send this back", and times how long the answer takes. The message is an ICMP **echo request** and the answer is an **echo reply**, which the [ICMP page](/networking/ip/icmp/) explains. The machine's own operating system answers, not a program you have to install. So a reply proves a lot: the address is right, every router on the way knows where to send it, the way back works too, and the machine is switched on.

It does not prove that the website works. The web server program could have crashed ten minutes ago, and the machine would still answer ping quite happily.

## Your first run

Everything on this page runs in [the lab](/networking/foundations/the-lab/), the small practice network used by the whole track. `laptop` is in an office. `web.harbor.example` is a server in a data centre, three routers away.

{% capture out %}

```text
laptop$ ping -4 -c 4 web.harbor.example
PING web.harbor.example ([[192.0.2.80]]) [[56(84) bytes]] of data.
64 bytes from [[web.harbor.example]] (192.0.2.80): [[icmp_seq=1]] [[ttl=61]] [[time=32.3 ms]]
64 bytes from web.harbor.example (192.0.2.80): icmp_seq=2 ttl=61 time=23.8 ms
64 bytes from web.harbor.example (192.0.2.80): icmp_seq=3 ttl=61 time=24.3 ms
64 bytes from web.harbor.example (192.0.2.80): icmp_seq=4 ttl=61 time=25.3 ms

--- web.harbor.example ping statistics ---
4 packets transmitted, 4 received, [[0% packet loss]], time 3007ms
rtt [[min/avg/max/mdev]] = 23.805/26.441/32.283/3.417 ms
```

{% endcapture %}
{% capture notes %}

1. The name became this address. So DNS works, and you know which machine you are really testing.
2. 56 bytes of data. With 8 bytes of ICMP header and 20 of IP header, the packet is 84 bytes.
3. The name that belongs to the answering address, from a reverse lookup. It can differ from the name you typed.
4. Each probe is numbered. A gap in these numbers is a lost packet. Out of order means that one packet was held up on the way, and the next one has overtaken it.
5. How many more routers the reply could have crossed. This machine started at 64, and 64 − 61 = 3 routers.
6. The round trip: there **and** back. The one-way time is not half of this, because the two directions can differ.
7. The share of probes that got no answer.
8. Fastest, average and slowest round trip, and how much they vary. `mdev` near zero means a steady path.
{% endcapture %}
{% include anatomy.html out=out notes=notes %}

The first reply was slower: 32 ms against 24. That is common and harmless. Before the first packet could leave, devices along the path had to look up each other's hardware addresses with [ARP](/networking/link/arp/). Later packets reuse the answers.

## What happens underneath

A ping is two one-way trips, and a failure on either one looks the same from your chair. Watch both.

{% include viz.html type="packet-walk" to="web" what="ping" title="One ping, there and back" %}

1. Press play and follow the packet to `web`. The **from IP** and **to IP** boxes stay the same for the whole trip, except where `gw` rewrites one. The hardware addresses change on every cable.
2. Keep going. At `web` the packet turns round, and the reply finds its own way home. Nothing guarantees that it uses the same path.
3. Set **Fault** to **The return route is missing** and press **Send**. The request arrives. The reply is lost. What would you see on the laptop?
4. Set **Fault** to **Router drops the traffic silently**. Compare what the laptop sees now with step 3. From the laptop alone, you cannot tell these two apart.

## Level by level

### Level 1: Ping in the right order

One ping gives you one bit of information. Four pings, chosen well, tell you **where** the trouble is. Start next to you and move outwards:

```text
ping 127.0.0.1         this machine's own network software
ping 192.168.10.1      your router: is the local network fine?
ping 192.0.2.80        something far away, by address: is the way out fine?
ping web.harbor.example  the same, by name: is DNS fine?
```

The first one that fails is where to look. If the router answers and nothing beyond it does, the problem is not your cable. If the address works and the name is not even found, the network is fine and DNS is broken. If the name is found and then nobody answers, read the address in the first line. Linux takes the IPv6 address if the name has one, and the IPv6 way can be broken while IPv4 is fine. (`ping -4` takes the other one.) This is worth doing even when you think you know the answer, because it takes 20 seconds and it often surprises you.

### Level 2: Tell the failures apart

"Ping doesn't work" is not one result. There are five, and each points somewhere different.

**The name is unknown.** No packet was sent at all. This is a [DNS](/networking/services/dns/) problem or a typing mistake.

```text
laptop$ ping -c 1 nosuch.harbor.example
ping: nosuch.harbor.example: Name or service not known
```

**Your own machine has no route.** Again nothing was sent. The machine has no address yet, or no default gateway. This is `phone`, which has just been plugged in:

```text
phone$ ping -c 1 192.0.2.80
ping: connect: Network is unreachable
```

**Your own machine cannot find the neighbour.** Look at who is speaking. The `From` address is the laptop itself:

```text
laptop$ ping -c 3 192.168.10.99
PING 192.168.10.99 (192.168.10.99) 56(84) bytes of data.
From 192.168.10.20 icmp_seq=1 Destination Host Unreachable
```

192.168.10.99 should be on the same network, so the laptop asked "who has 192.168.10.99?" and nobody answered. The machine is off, unplugged, or not at that address.

**A router cannot find it.** The message is the same but the speaker is different:

```text
laptop$ ping -c 2 192.168.20.9
PING 192.168.20.9 (192.168.20.9) 56(84) bytes of data.
From 192.168.10.1 icmp_seq=1 Destination Host Unreachable
```

Now it is the router, 192.168.10.1, reporting. Everything up to the router works. It looked on the last network and found nobody there. **Always read the `From` address**: it is the last place your packet was alive.

**Silence.** Nothing comes back at all. To see it in the lab, put a rule on the router that swallows every ping:

```bash
sudo ./netlab.sh run gw nft add table ip quiet
sudo ./netlab.sh run gw nft add chain ip quiet forward '{ type filter hook forward priority 0; }'
sudo ./netlab.sh run gw nft add rule ip quiet forward icmp type echo-request drop
```

```text
laptop$ ping -c 3 -W 1 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.

--- 192.0.2.80 ping statistics ---
3 packets transmitted, 0 received, 100% packet loss, time 2066ms
laptop$ curl -4 -sS https://web.harbor.example/
<h1>Harbor</h1>
```

Not one ping comes back, and the web site itself works. So silence is the least informative answer. A firewall may be dropping the packets, the reply may be getting lost, or the machine may be up and set to ignore pings. When you get silence, do not conclude that the machine is down. Go to [traceroute](/networking/tools/traceroute/) to see how far packets get, and try the real service with [curl](/networking/tools/curl/) or [nc](/networking/tools/netcat/). (`run gw nft delete table ip quiet` lets the pings through again.)

### Level 3: Measure loss properly

Suppose one packet in twelve is being lost. That is a serious fault: downloads crawl and calls break up. Yet with `-c 4` you would see four clean replies about 7 times in 10. You need more probes, sent faster, and only the summary:

```text
laptop$ ping -q -c 60 -i 0.1 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.

--- 192.0.2.80 ping statistics ---
60 packets transmitted, 55 received, 8.33333% packet loss, time 5997ms
rtt min/avg/max/mdev = 17.956/24.787/31.164/3.497 ms
```

A rule of thumb: to see a loss rate of 1 in N, send at least 5 × N probes. For 5 percent, which is 1 in 20, that is 100. With 50, you will probably notice that something is lost, but not how much. On a wired network, any steady loss is worth chasing. On Wi-Fi, a percent or two is common.

Then find **where** it is lost, with the ladder from level 1. Loss to your own router means the local network. No loss to the router and 8% beyond it means the line or the provider.

### Level 4: Read the times

Times have a floor set by physics. Light in glass fibre covers about 200 km in a millisecond, so a server 1,000 km away cannot answer in less than 10 ms. Useful anchors:

| Round trip | Usually means |
| --- | --- |
| under 1 ms | same room or building, by cable |
| 2 to 10 ms | your own router over Wi-Fi, or a server in the same city |
| 20 to 50 ms | same part of the continent |
| 70 to 90 ms | across the North Atlantic |
| 150 to 300 ms | the other side of the world |
| over 500 ms | a satellite far out in space, or a queue |

The last line matters most. If a place that is usually 25 ms away takes 600 ms, it has not moved. Your packets are **waiting in a queue** somewhere, most often because someone is filling the line with a big upload. Run ping while the line is quiet and again while it is busy. If the time climbs from 25 ms to hundreds, you have found [bufferbloat](/networking/transport/tcp-congestion/).

And look at the last number, `mdev`. A steady 80 ms is fine for a call. A time that swings between 20 and 200 is not, even though the average is about the same.

### Level 5: Test big packets

Small packets can pass where big ones die. The classic symptom is odd: pages start to load and then hang, or SSH connects and freezes at the first long output, while ping looks perfect. Ping looks perfect because it sends 84 bytes.

So send a full-size packet and forbid routers from splitting it:

<div class="code-tabs os-tabs">
<div class="tab-panel" data-lang="linux" markdown="1">

```text
laptop$ ping -c 1 -M do -s 1472 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 1472(1500) bytes of data.
1480 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=26.6 ms
```

</div>
<div class="tab-panel" data-lang="macos" markdown="1">

```text
ping -c 1 -D -s 1472 192.0.2.80
```

On macOS, `-D` is the "don't fragment" switch. (There is a `-M` too, but it asks for something else, and `-M do` is an error.)

</div>
</div>

1472 is not a magic number. An ordinary Ethernet link carries packets of up to 1500 bytes. The IP header takes 20 and the ICMP header 8, which leaves 1472 for data. One byte more and your own machine refuses:

```text
laptop$ ping -c 1 -M do -s 1473 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 1473(1501) bytes of data.
ping: local error: message too long, mtu=1500
```

If 1472 gets silence and 1300 gets answers, some link in the middle carries smaller packets and is not telling you. That is a [path MTU black hole](/networking/ip/the-ip-packet/), and you have just found it with one command.

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| Replies, steady times, no loss | The network path is fine, both ways | Test the service itself: `curl`, `nc` |
| `Name or service not known` | DNS, or a typing mistake | [dig](/networking/tools/dig/) the name |
| `Network is unreachable` at once | Your machine has no route | Look at [ip addr and ip route](/networking/tools/ip/) |
| `Destination Host Unreachable` from **your own** address | Nobody on your network answers to that address | Check the address, the cable, and [ARP](/networking/tools/arp/) |
| `Destination Host Unreachable` from **a router** | The path works as far as that router | Look at the last network |
| `Time to live exceeded` | Packets are going in circles | [traceroute](/networking/tools/traceroute/) shows the loop |
| 100% loss, no message | Filtered, lost on the way back, or ignoring pings | traceroute, then try the real port |
| Some loss | A bad link or a full one | Ping each hop to find where it starts |
| Times that climb under load | A queue is filling | [It is slow](/networking/diagnosis/slow/) |
| `DUP!` | Two answers to one question: something on the way copies packets, such as a loop between switches. (Two machines with one address don't show here, because the ping goes to only one of them) | Look for a [loop](/networking/link/switching/) |

## What people get wrong

- **"It doesn't answer ping, so it's down."** Many machines and firewalls drop pings on purpose. Silence means "no answer to this question", and nothing more. Test the port you care about.
- **"It answers ping, so the service is fine."** The operating system answers. The program could be stopped, or listening on the wrong address.
- **"High times at one hop mean that router is slow."** Routers answer pings when they have nothing better to do. A router can take 80 ms to answer you and forward other people's packets in microseconds. Judge by what lies **beyond** it.
- **"Ping measures speed."** It measures delay. A line can have an excellent 5 ms and still be far too thin for what you want to send. For capacity, use [iperf3](/networking/tools/iperf3/).
- **"`ping -t` means the same everywhere."** On Linux it sets the TTL, on macOS it stops after that many seconds, and on Windows it means "keep going".

## Practise

Build [the lab](/networking/foundations/the-lab/) and try these. Work out your answer before you open it.

<details class="check">
<summary>Run <code>netlab.sh break mask</code>. From the laptop, <code>desk</code> and <code>web</code> answer but 192.168.20.5 does not. Who is speaking in the error message, and what does that tell you?</summary>
<p>The <code>From</code> address is 192.168.10.20, the laptop itself. So the laptop looked for 192.168.20.5 on its own network and never sent anything to the router, although that address is on a different network. The laptop has the wrong idea of where its own network ends: its prefix is /16 and should be /24.</p>
<p><strong>Repair and proof:</strong> <code>ip address add 192.168.10.20/24 dev eth0</code>, then <code>ip address del 192.168.10.20/16 dev eth0</code>, then <code>netlab.sh check</code>. In this order, because the default route needs one of the two all the time.</p>
</details>

<details class="check">
<summary>Run <code>netlab.sh break mtu</code>. <code>ping 192.0.2.80</code> works. Find the largest data size that gets an answer with the "don't fragment" switch on, and work out the packet size of the narrow link.</summary>
<p>1372 works and 1373 does not. Add 28 bytes of headers: the link carries packets of 1400 bytes. (By name you test IPv6. Its header has 40 bytes instead of 20, so there the limit is 1352.)</p>
</details>

<details class="check">
<summary>Run <code>netlab.sh break loss</code>. How many probes do you need before you would bet money on the loss rate?</summary>
<p>The link loses about 4% in each direction, so close to 8% of round trips fail. Four probes will often show nothing at all. With 100 you will usually see between 3 and 13 losses, enough to be sure there is a problem. To state the rate to within a percent or so you need thousands.</p>
</details>

## Check yourself

<details class="check">
<summary>A reply arrives with ttl=54. About how many routers did it cross, and what are you assuming?</summary>
<p>About 10. You are assuming that the other machine started at 64, the usual starting value on Linux and macOS. Windows starts at 128 and some network equipment at 255, so take the smallest usual value above the one you see. And it counts only the routers on the way <em>back</em>, which may be a different number from the way there.</p>
</details>

<details class="check">
<summary>Pinging your router shows 0% loss. Pinging a server beyond it shows 10%. A colleague suggests a new cable for your desk. What do you say?</summary>
<p>The cable is part of both paths. If it were losing packets, the router test would show it too. The loss is on the far side of the router.</p>
</details>

<details class="check">
<summary>Ping to a server is a steady 20 ms, but a large copy to it is very slow. Name two things ping has not tested.</summary>
<p>Capacity, because a few small packets a second fit through any line. And packet size, because the default ping is 84 bytes while the copy uses full 1500-byte packets. Test the first with <code>iperf3</code> and the second with a 1472-byte ping that must not be fragmented.</p>
</details>
