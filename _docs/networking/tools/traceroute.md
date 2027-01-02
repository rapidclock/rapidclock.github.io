---
title: "traceroute: Where Does the Path End?"
description: Ping says that packets do not come back. Traceroute says how far they got. Learn to read hop lists without falling for their three classic illusions, and to find the hop where loss really begins.
kind: tool
tool: traceroute
level: Beginner
time: 30 min
prereqs:
  - /networking/tools/ping/
  - /networking/ip/routing/
next:
  - /networking/tools/ip/
  - /networking/diagnosis/slow/
---

## What it is for

A web site is unreachable. Ping is silent. Between you and it there are twelve routers, and they belong to four companies. Is it your router? Your provider? Somebody in the middle? Whom do you call?

`traceroute` gives you a list of the routers on the way, one line each. The last line that answers is where your packets were still alive. So a single question, "why does it not work?", becomes a much smaller one: "what is wrong between hop 6 and hop 7?"

It does this with a trick. No router has to be asked for permission, and nothing special has to be installed on it.

## Your first run

{% capture out %}

```text
laptop$ traceroute 192.0.2.80
traceroute to 192.0.2.80 (192.0.2.80), [[30 hops max]], 60 byte packets
 [[1]]  [[gw.harbor.internal]] (192.168.10.1)  [[17.683 ms  0.621 ms  4.896 ms]]
 2  203.0.113.1 (203.0.113.1)  23.630 ms  17.642 ms  12.255 ms
 3  198.51.100.2 (198.51.100.2)  [[47.267 ms]]  46.842 ms  46.420 ms
 4  [[web.harbor.example]] (192.0.2.80)  49.000 ms  48.783 ms  46.994 ms
```

{% endcapture %}
{% capture notes %}

1. After 30 routers it gives up. Real paths have 8 to 20.
2. The number of the hop. Hop 1 is your own router. If not even this one answers, and nobody behind it, the fault is near you.
3. The router's name, if its owner has given it one. Names often reveal the city and the company.
4. Three attempts, and how long each took, there and back. Three, so that you can see whether they agree.
5. A jump of 25 ms between hop 2 and hop 3. This is a long line, and not a slow router. Compare it with the hops **after** it.
6. The goal has answered by itself. That is the only line that proves that the whole path works, in both directions.
{% endcapture %}
{% include anatomy.html out=out notes=notes %}

Read it from the bottom. If the last line is your goal, the path is fine and you can put this tool away. If it is not, look for the last line that has an address in it.

## What happens underneath

Every IP packet carries a number, its [TTL](/networking/ip/the-ip-packet/). Every router subtracts one. A router that reaches zero throws the packet away, and tells the sender: "time exceeded". Its own address is in that message.

Traceroute lies about this number on purpose. It sends a packet with TTL 1. The first router throws it away and gives away its name. Then it sends one with TTL 2, and so on.

{% include viz.html type="packet-walk" to="web" what="ttl" title="Dying one hop further each time" %}

1. Press play with TTL 1. The packet dies at `gw`, and the message comes back.
2. Set **TTL** to 2, then to 3. Each time another router speaks.
3. Set it to 4. Now the packet arrives. Nobody throws it away, so what does the laptop see instead?

That last question is a real problem: how do you know that you have arrived? A goal does not say "time exceeded". Traceroute therefore sends something to which the goal must answer. There are three ways, and firewalls treat them differently:

| Way | On Linux | On macOS | The goal answers with |
| --- | --- | --- | --- |
| UDP to a port that nobody uses | the default | the default | "port unreachable" |
| Ping messages | `-I` | `-I` | an echo reply |
| The start of a TCP connection | `-T -p 443` | `-e -P tcp -p 443` | "yes" or "no", both are fine |

## Level by level

### Level 1: Skip the names

`-n` turns off the name lookup. Without it, traceroute has to look up a name for every hop, and when DNS is slow or broken, you wait longer for the names than for the network. Use it always, except when you want to know whose router it is.

The other two that speed things up: `-q 1` asks once per hop instead of three times, and `-w 1` waits one second instead of five.

### Level 2: What the stars mean

```text
 3  * * *
```

Three attempts, no answer. This is the line that people misread most. It does **not** mean that the network is broken at hop 3. It means that hop 3 has not said anything. In the lab, isp1 was told not to send such messages. (You can do the same. Type `nft add table ip mum`, `nft add chain ip mum out '{ type filter hook output priority 0; }'` and `nft add rule ip mum out icmp type time-exceeded drop` on `isp1`, and `nft delete table ip mum` afterwards.)

```text
laptop$ traceroute -n -w 1 192.0.2.80
traceroute to 192.0.2.80 (192.0.2.80), 30 hops max, 60 byte packets
 1  192.168.10.1  8.431 ms  1.927 ms  0.738 ms
 2  * * *
 3  198.51.100.2  36.308 ms  28.174 ms  27.011 ms
 4  192.0.2.80  32.609 ms  31.953 ms  31.243 ms
```

Hop 2 is silent, and hops 3 and 4 answer. They can only answer because hop 2 forwards everything. So here is the first rule for reading traceroute:

**A star in the middle means nothing. Stars down to the end mean something.**

(If you run the command again at once, the goal itself can be silent at first and then appear some lines too late, at hop 9 instead of 4. Nothing is broken. A Linux machine writes only a few "port unreachable" messages in a row to the same place. Wait ten seconds, or use `-I`.)

Compare a real break. Here isp2 has lost its route back to the office (`sudo ./netlab.sh break return-route`):

```text
laptop$ traceroute -n -w 1 -m 6 192.0.2.80
traceroute to 192.0.2.80 (192.0.2.80), 6 hops max, 60 byte packets
 1  192.168.10.1  28.734 ms  1.290 ms  0.453 ms
 2  203.0.113.1  34.061 ms  21.516 ms  20.665 ms
 3  * * *
 4  * * *
 5  * * *
 6  * * *
```

After hop 2 there is silence until the end. Now you know that something is wrong at or behind the third hop. But be careful with that "at". Hop 3 receives your packets quite happily. What it cannot do is **answer** you. Which brings us to the second trap.

### Level 3: You only see half of the path

Each line needs two trips: your packet has to get there, and the message has to get back. The way back can be a completely different one, and traceroute never shows it. So when the list ends, there are two suspects:

- The next router never gets your packets.
- The next router gets them, and its answers get lost.

From your chair you cannot tell them apart. Someone at the other end can. **Ask them for a traceroute to you.** Good support teams ask for both directions from the beginning, and now you know why.

It also explains odd times. If hop 5 takes 90 ms and hop 6 takes 30, hop 5 is not slow. Perhaps its answer goes home through another country.

### Level 4: When the port matters

A firewall can let some things through and block others. In the lab, `sudo ./netlab.sh break firewall` blocks port 443 on the way to the web server. Ordinary traceroute sees nothing:

```text
laptop$ traceroute -n -q 1 -w 1 -m 6 192.0.2.80
traceroute to 192.0.2.80 (192.0.2.80), 6 hops max, 60 byte packets
 1  192.168.10.1  3.586 ms
 2  203.0.113.1  13.157 ms
 3  198.51.100.2  57.143 ms
 4  192.0.2.80  58.989 ms
```

Everything is fine, it says, and the web site is still unreachable. So knock at the door that you really want to use:

```text
laptop$ traceroute -n -q 1 -w 1 -m 6 -T -p 443 192.0.2.80
traceroute to 192.0.2.80 (192.0.2.80), 6 hops max, 60 byte packets
 1  192.168.10.1  0.969 ms
 2  *
 3  *
 4  *
 5  *
 6  *
```

Now the trail ends after hop 1. And port 80?

```text
laptop$ traceroute -n -q 1 -w 1 -m 6 -T -p 80 192.0.2.80
traceroute to 192.0.2.80 (192.0.2.80), 6 hops max, 60 byte packets
 1  192.168.10.1  1.741 ms
 2  203.0.113.1  6.478 ms
 3  198.51.100.2  23.466 ms
 4  192.0.2.80  28.869 ms
```

**Same machine, same path, another port, another result.** Networks don't make such a difference. Filters do. And the filter is right behind the last address that answers: in the office router itself, or in the first router of the provider. (A router looks at the TTL before it looks at its rules. So it can still answer for a packet that it would not have let through.) With one command you know what the fault is and almost exactly where. The rest is done on `gw`: [find the rule and delete it](/networking/machines/firewalls/).

`-T` needs root. It is the best form for web servers, because port 443 is let through almost everywhere, while UDP to unusual ports often is not.

### Level 5: mtr, the one that keeps going

A fault that is there for three seconds in every minute will not show up in a single run. `mtr` repeats the traceroute once a second and keeps a tally for each hop. Without options it fills your screen and updates it. With `-r` it writes a report that you can send to someone:

```text
laptop$ mtr -n -r -c 100 192.0.2.80
Start: 2026-12-23T00:07:41+0000
HOST: lab                         Loss%   Snt   Last   Avg  Best  Wrst StDev
  1.|-- 192.168.10.1               0.0%   100    2.3   2.9   0.9  12.0   2.3
  2.|-- 203.0.113.1                0.0%   100    5.5   8.8   5.5  22.5   3.4
  3.|-- 198.51.100.2              17.0%   100   28.3  28.6  24.6  59.7   5.0
  4.|-- 192.0.2.80                 7.0%   100   26.1  29.3  24.4  53.9   5.5
```

Here the line between two providers loses packets (`break loss` in the lab). Look at the column `Loss%` from top to bottom. The first two hops lose nothing. Then it begins at hop 3, **and it is still there in the last line.** So the line between hop 2 and hop 3 is the bad one. How bad? The last line tells you: 7 in 100. The 17 of hop 3 is too high, for a reason that you will see at once.

Now a different report, from a network that was perfectly healthy:

```text
laptop$ mtr -n -r -c 30 -i 0.5 192.0.2.80
Start: 2026-12-23T00:06:54+0000
HOST: lab                         Loss%   Snt   Last   Avg  Best  Wrst StDev
  1.|-- 192.168.10.1              33.3%    30    3.9   4.3   1.1  24.2   4.9
  2.|-- 203.0.113.1               60.0%    30    9.0  12.9   6.0  22.6   5.8
  3.|-- 198.51.100.2              33.3%    30   47.1  33.3  25.0  52.7   9.0
  4.|-- 192.0.2.80                 0.0%    30   28.0  29.9  25.4  43.4   3.9
```

Three routers in a row seem to lose a third of the packets or more, and the last line loses none. How can that be? All thirty packets to the web server went through all three routers, and all thirty came back.

If you call your provider with this report, they will sigh. Forwarding packets is what routers are built for. Writing a "time exceeded" message is extra work, so they limit how many of them they write. This report asked twice a second, and these routers answer about once a second. The packets were not lost. The routers just did not **talk** about all of them.

This gives us the third rule, and it is the most useful one on this page:

**Loss is real only if it goes on to the last line.** The same is true for times. One slow hop in the middle means nothing. A jump that stays until the end is real.

### Level 6: Packet size, and going in circles

`tracepath` is a small relative on Linux. It needs no root, and it finds out how large a packet may be on the way:

```text
laptop$ tracepath -n 192.0.2.80
 1?: [LOCALHOST]                      pmtu 1500
 1:  192.168.10.1                                         33.299ms
 1:  192.168.10.1                                          1.143ms
 2:  203.0.113.1                                          23.136ms
 3:  203.0.113.1                                          12.685ms pmtu 1400
 3:  198.51.100.2                                         45.232ms
 4:  192.0.2.80                                           26.904ms reached
     Resume: pmtu 1400 hops 4 back 4
```

Up to hop 2 it is 1500 bytes. Then router 203.0.113.1 reports that the next line carries only 1400. (For this list, the line was made narrow by hand: `ip link set eth1 mtu 1400` on isp1, `ip link set eth0 mtu 1400` on isp2.)

But this list shows a **healthy** network. The router has said "1400", the message has arrived, and every sender makes its packets smaller. Large transfers hang only if this message gets lost. Then tracepath doesn't get it either. With `sudo ./netlab.sh break mtu` it falls silent from the narrow line on, prints `no reply` for every hop after 203.0.113.1, and ends with `pmtu 1500`, which is wrong. And an ordinary traceroute, with its small packets, goes through to the end:

```text
laptop$ traceroute -n -q 1 192.0.2.80
traceroute to 192.0.2.80 (192.0.2.80), 30 hops max, 60 byte packets
 1  192.168.10.1  1.100 ms
 2  203.0.113.1  5.442 ms
 3  198.51.100.2  23.611 ms
 4  192.0.2.80  23.572 ms
```

**This difference is the finding:** small packets pass, large ones disappear, and nobody says why. The narrow line is the one after the last hop that tracepath could name. `ping -M do -s` then gives you the size, and [the page about the IP packet](/networking/ip/the-ip-packet/) the repair.

And sometimes the list does not end at all (`break loop`):

```text
laptop$ traceroute -n -q 1 -w 1 -m 12 192.0.2.80
traceroute to 192.0.2.80 (192.0.2.80), 12 hops max, 60 byte packets
 1  192.168.10.1  4.104 ms
 2  203.0.113.1  9.332 ms
 3  198.51.100.2  27.235 ms
 4  203.0.113.1  29.981 ms
 5  198.51.100.2  50.639 ms
 6  203.0.113.1  50.835 ms
 7  198.51.100.2  70.485 ms
 8  203.0.113.1  70.006 ms
 9  198.51.100.2  87.814 ms
10  203.0.113.1  87.636 ms
11  198.51.100.2  106.073 ms
12  203.0.113.1  106.202 ms
```

Two addresses take turns. Each of the two routers believes that the other one knows the way. The packets travel back and forth until their TTL is used up. That is a **routing loop**, and it is always a fault of the people who run these two routers. You can only tell them, and send them this list.

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| The last line is your goal | The path works, both ways | Test the service: [curl](/networking/tools/curl/), [nc](/networking/tools/netcat/) |
| Not even hop 1 | Your own network, or a filter on the first router | [ip](/networking/tools/ip/), [arp](/networking/tools/arp/), then another port |
| Stars in the middle, then answers | A router that does not talk | Nothing. Read on |
| Stars from some hop to the end | A break, a filter, or a missing way back | Try `-T -p 443`. Then ask for a trace from the other side |
| `!H` | A router says: I have asked for this machine in its own network, and nobody answers | The way is fine. Look at the machine itself |
| `!N` | A router says: I know no way to this network | It is the router in this line that knows no way. Tell its owner |
| `!X` | A router says: this is forbidden | A filter that at least admits it |
| The same two addresses in turn | A loop | Tell the owner of both |
| Different addresses in one line | Several equally good paths, and your packets are spread over them | Nothing. `-I` usually keeps to one of them. (`-T` does not: each of its packets has another source port) |
| A jump in time that stays | A long line, or a queue | Is it always there? Then it is distance |
| A jump in time in one line only | That router is slow to answer **you** | Nothing |

## What people get wrong

- **"The stars show where it is broken."** See above. Only stars down to the last line count, and even then the fault can be on the way back.
- **"Hop 5 has 60% loss, so hop 5 is bad."** Look at hop 6. If it has none, hop 5 is just busy.
- **"The path to the server is the path from the server."** On the internet, the two differ more often than they agree. Each company chooses its own way out.
- **"Traceroute shows all the devices on the way."** Only those that work with IP addresses. Switches, cables, and tunnels in the network of a provider are invisible. A line can hide thirty devices.
- **"On Windows it is the same."** There the command is `tracert`, and it uses ping messages from the beginning. So two colleagues can see two different results on the same network.

## Practise

<details class="check">
<summary>In <a href="/networking/foundations/the-lab/">the lab</a>, run <code>netlab.sh break no-nat</code> and trace the way to 192.0.2.80. Hop 1 answers, everything else is silent. Isp1 receives your packets. Why does it not answer?</summary>
<p>It does answer, to 192.168.10.20. That is the sender address, because the office router no longer replaces it with its own public address. Isp1 knows no network with this address, so the answers go nowhere. What looks like a break on the way out is a problem of the way back.</p>
<p><strong>Repair and proof:</strong> on <code>gw</code>, <code>nft add rule ip nat postrouting ip saddr 192.168.0.0/16 oifname eth2 masquerade</code>, then <code>netlab.sh check</code>.</p>
</details>

<details class="check">
<summary>Run <code>netlab.sh break loss</code>, then <code>mtr -n -r -c 100 192.0.2.80</code>. Run it twice. Why are the numbers different, and which part stays the same?</summary>
<p>Loss is random, and 100 packets are not many. You may see 5% once and 11% the next time. What stays the same is the shape: no loss at hops 1 and 2, and loss at 3 and 4.</p>
</details>

<details class="check">
<summary>On your own machine, trace the way to a big web site twice: once normally and once with <code>-T -p 443</code>. Which list is more complete?</summary>
<p>Usually the second one, at least at the end. Large sites drop UDP packets to strange ports, so the normal list ends in stars, even though the site works. With port 443, the last line is the site itself.</p>
</details>

## Check yourself

<details class="check">
<summary>A report shows 0% loss at hops 1 to 7, 40% at hop 8 and 0% at hops 9 to 12. A colleague wants to open a ticket for hop 8. What do you say?</summary>
<p>Don't. All packets to hops 9 to 12 passed through hop 8, and none was lost. It forwards perfectly and limits only the messages that it writes itself.</p>
</details>

<details class="check">
<summary>Your trace ends at hop 9. The other side's trace to you ends at their hop 3. Where do you begin?</summary>
<p>Nowhere yet, because one of the two ends is only an echo of the other. If their packets die behind their hop 3, all the answers to you die there too, and your list ends early although your way out is perfect. And the other way round. So find out whose packets arrive: let somebody watch with <a href="/networking/tools/tcpdump/">tcpdump</a> on the other machine while you trace. If your packets arrive there, begin at their hop 3. If they don't, begin at your hop 9.</p>
</details>

<details class="check">
<summary>How can traceroute learn the addresses of routers that have never heard of it?</summary>
<p>It uses a duty that every router has. A router that discards a packet because its TTL has run out sends a message to the sender, and that message has the router's address in it. Traceroute sends packets that are meant to run out.</p>
</details>
