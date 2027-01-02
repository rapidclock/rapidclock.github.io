---
title: "nmap: Knock on Every Door"
description: Which machines are here, and what do they offer? Learn to take stock of your own network, to read the difference between closed and filtered, and to see your servers as an attacker sees them.
kind: tool
tool: nmap
level: Intermediate
time: 35 min
prereqs:
  - /networking/tools/netcat/
  - /networking/transport/tcp-connections/
next:
  - /networking/tools/nft/
  - /networking/design/attacks-and-defences/
---

## What it is for

You start a new job. "Here is our network," says your predecessor, and gives you a drawing from four years ago. What is really there? Which of the machines in the drawing still exist? Which exist and are not in it? And what do they show to the world?

[nc](/networking/tools/netcat/) tests one door. `nmap` tests a thousand doors on two hundred machines, in a minute, and gives you a list. It is the tool for taking stock: **not what should be there, but what is.**

It has a second use, and it is just as important. It shows you your own server from outside. The firewall rules say what you wanted. nmap says what you got.

<div class="callout callout-warn" markdown="1">
**Scan only what belongs to you, or what you have written permission for.** A scan harms nothing by itself, but from the other side it looks exactly like the preparation for a break-in. In some countries it is punishable, and in most companies it is a reason for a very unpleasant conversation. In the lab you may do anything.
</div>

## Your first run

{% capture out %}

```text
laptop$ sudo nmap -n -p 80,81,443,8080 [[--reason]] 192.0.2.80
Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-12-23 00:04 UTC
Nmap scan report for 192.0.2.80
[[Host is up]], received echo-reply ttl 61 (0.062s latency).

PORT     STATE    [[SERVICE]]    REASON
80/tcp   [[open]]     http       syn-ack ttl 61
81/tcp   [[closed]]   hosts2-ns  reset ttl 61
443/tcp  [[filtered]] https      no-response
8080/tcp filtered http-proxy [[port-unreach]] ttl 61

Nmap done: 1 IP address (1 host up) scanned in 2.26 seconds
```

{% endcapture %}
{% capture notes %}

1. "And how do you know that?" Always ask for it. It adds the last column, and that is where the truth is.
2. It has answered a ping. Without an answer, nmap would have thought that the machine is off, and would have tested **nothing**.
3. Only the usual name for this port number, from a list. nmap has **not** checked whether that is true.
4. Somebody is listening there and has answered the call.
5. The machine has answered: nobody lives here. So the packets get through to it.
6. No answer. Something swallows the packets.
7. A firewall has answered for the machine: forbidden. nmap calls that filtered too, although it is not the same as silence.
{% endcapture %}
{% include anatomy.html out=out notes=notes %}

For this example, two rules were added to the lab's web server: one that swallows port 443, and one that refuses 8080. Type them, if you want to see all four answers:

```text
web$ nft add table inet show
web$ nft add chain inet show in '{ type filter hook input priority 0; }'
web$ nft add rule inet show in tcp dport 443 drop
web$ nft add rule inet show in tcp dport 8080 reject
```

(`nft delete table inet show` takes them away again.)

## What happens underneath

nmap does what `nc` does, with one trick to be faster. It begins to open a connection, and as soon as the answer comes, it knows enough and hangs up. The program at the other end never notices that somebody was there. (The trick needs `sudo`. Without it, nmap opens whole connections, and the program sees a visitor.)

{% include viz.html type="message-ladder" group="tcp" title="Open, closed, filtered" %}

1. **Opening a connection.** nmap stops after the second message. The door is *open*.
2. **Nothing is listening.** The answer is a refusal: *closed*.
3. **A firewall drops it.** No answer. nmap tries again, waits, and then says *filtered*. This is why a scan of a well-protected machine takes so long.

## Level by level

### Level 1: Who is there?

`-sn` looks only for machines, not for doors. (The lab always runs its commands as root. On your own computer, write `sudo` in front, or the lines with the hardware addresses are missing, and nmap has to guess with ordinary connections who is there.)

```text
laptop$ nmap -sn -n 192.168.10.0/24
Nmap scan report for 192.168.10.1
Host is up (0.0051s latency).
MAC Address: 02:00:00:00:10:01 (Unknown)
Nmap scan report for 192.168.10.30
Host is up (0.00047s latency).
MAC Address: 02:00:00:00:10:30 (Unknown)
Nmap scan report for 192.168.10.20
Host is up.
Nmap done: 256 IP addresses (3 hosts up) scanned in 2.50 seconds
```

On your own network it asks with [ARP](/networking/link/arp/), and there an ordinary firewall can't hide a machine. (But ARP knows only IPv4. A machine without an IPv4 address is missing in this list, even if it is busy on the internet over IPv6. [`ping ff02::1%eth0`](/networking/ip/broadcast-multicast-anycast/) finds most of these.) For each machine you get its address and its hardware address. In place of `(Unknown)` you usually see the company that made the card. **Compare this list with the one from last week.** A new line is a new machine, and somebody should know about it.

Beyond a router, ARP is not possible. There nmap uses pings and a few TCP packets, and a well-protected machine may stay invisible.

### Level 2: The three states

Everything depends on these three words. Take a minute for them:

| State | What came back | In words |
| --- | --- | --- |
| **open** | "Yes" | A program is listening, and you can reach it |
| **closed** | "Nobody here" | You can reach the machine. No program on this port |
| **filtered** | Nothing, or "forbidden" | A firewall is in between. What is behind it, nobody knows |

*Closed* sounds safe, and *filtered* sounds even safer. Both are fine. But for finding faults, the difference is worth gold: **closed means go to the server, filtered means go to the firewall.**

There is a fourth one, with UDP: `open|filtered`. A UDP program that does not understand your question stays silent. A firewall stays silent, too. nmap cannot tell them apart, and it says so honestly.

### Level 3: Which doors?

Without a list, nmap takes the 1,000 most common ports. That is usually enough, and it leaves out 64,535. Somebody who "hides" their service on port 48211 is found with `-p-`:

```text
sudo nmap -n 192.0.2.80            the 1,000 most common
sudo nmap -n -p 22,80,443 …        only these
sudo nmap -n -p- 192.0.2.80        all of them. Takes minutes
sudo nmap -n -sU -p 53,123,161 …   UDP. Always with a short list
```

If a machine does not answer pings, but you know that it is there, add `-Pn`: "don't ask first, just do it". Without it you get `Host seems down`, and people believe that.

### Level 4: What is really behind it?

The column SERVICE is a guess from the port number. `-sV` talks to the programs and looks at how they answer:

```text
laptop$ nmap -sV -p 22,80,443 192.0.2.80
Nmap scan report for web.harbor.example (192.0.2.80)
Host is up (0.026s latency).

PORT    STATE  SERVICE  VERSION
22/tcp  closed ssh
80/tcp  open   http     nginx 1.24.0 (Ubuntu)
443/tcp open   ssl/http nginx 1.24.0 (Ubuntu)
Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel
```

Now you know the program and its version. This is what an attacker does first, because for old versions there are lists of known holes. Do it before they do. If something is shown there that should have been updated two years ago, look at the server itself before you raise the alarm. Ubuntu and Debian close the holes and leave the number as it is. This nginx 1.24.0 is from 2023, and the holes found since then have been closed in it. `apt list --upgradable` on the server tells you whether a repair is missing.

### Level 5: See yourself from outside

A server's own list ([ss -tlnp](/networking/tools/ss/)) shows which programs are listening. nmap from another machine shows which of them can be reached. Put the two next to each other:

| `ss` on the server | nmap from outside | So |
| --- | --- | --- |
| is listening | open | As planned? Then good. Otherwise close it |
| is listening | filtered | The firewall protects it |
| is not in the list | open | **Somebody else is answering.** A load balancer, or address translation |
| is listening on 127.0.0.1 | closed | Correct. Only for the machine itself |

Do it from **several** places: from the internet, from the guest Wi-Fi, from the office. Each place should see something different, and the guest Wi-Fi should see almost nothing. And do it twice, the second time with `-6`. nmap takes only one address of a name and says about the rest: `Other addresses … (not scanned)`. A firewall whose rules were written only for IPv4 leaves the same door open over IPv6.

### Level 6: Compare, instead of read

A single scan is a photograph. It becomes really useful when you take one every month, or every night, and look only at the difference. The program for that is `ndiff` (on Ubuntu a package of its own, `sudo apt install ndiff`). In November, you scan the two networks of the office, and keep the result in a file:

```text
laptop$ nmap -n -T4 -p 1-1000,3389,5432,8080 -oX november.xml 192.168.10.0/24 192.168.20.0/24 > /dev/null; ls
november.xml
```

In December, you do exactly the same again, with the same options. Otherwise you compare two different questions.

```text
laptop$ nmap -n -T4 -p 1-1000,3389,5432,8080 -oX december.xml 192.168.10.0/24 192.168.20.0/24 > /dev/null; ndiff november.xml december.xml
-Nmap 7.94SVN scan initiated Tue Dec 29 05:53:12 2026 as: nmap -n -T4 -p 1-1000,3389,5432,8080 -oX nov …
+Nmap 7.94SVN scan initiated Tue Dec 29 05:53:24 2026 as: nmap -n -T4 -p 1-1000,3389,5432,8080 -oX dec …

+192.168.10.40, 02:00:00:00:10:40:
+Host is up.
+Not shown: 1002 closed ports
+PORT     STATE SERVICE    VERSION
+8080/tcp open  http-proxy

 192.168.20.5:
-Not shown: 1002 closed ports
+Not shown: 1001 closed ports
 PORT     STATE SERVICE       VERSION
+3389/tcp open  ms-wbt-server
```

It reads like a list of changes in a program: `-` was there before, `+` is new. (The first two lines are only the date.) Everything that hasn't changed is left out. Two things are new:

- **A machine**, 192.168.10.40, with an open port 8080. Who is it? Its hardware address and [the switch](/networking/link/switching/) lead you to a socket and a desk.
- **A port** on a machine that you know well: 3389 on `files`, remote desktop. It has no business there. So `ss -tlnp` on `files` tells you the program, and the person who looks after `files` tells you the reason.

For each line, somebody should be able to say: "That was me, because ...". If nobody can, it is a finding. **And after the repair, compare again.** The same line with a minus is your proof:

```text
laptop$ nmap -n -T4 -p 1-1000,3389,5432,8080 -oX now.xml 192.168.10.0/24 192.168.20.0/24 > /dev/null; ndiff december.xml now.xml | grep -A 12 "192.168.20.5"
 192.168.20.5:
-Not shown: 1001 closed ports
+Not shown: 1002 closed ports
 PORT     STATE SERVICE       VERSION
-3389/tcp open  ms-wbt-server
```

Three habits make this work. Keep the scan of the day on which everything was explained, and compare with *that* one, not with yesterday's. Otherwise you see a new door for one day only. Scan from the same place each time. And tell your colleagues beforehand, because a scan looks like an attack in every [sensor](/networking/services/a-sensor-on-the-wire/).

### Level 7: Which old versions do my servers speak?

nmap also has about 600 small programs for special questions. For networks, these are the useful ones: `ssl-enum-ciphers` (which TLS versions does this server accept?), `ssl-cert` (when does the certificate expire?), and `broadcast-dhcp-discover` (which DHCP servers answer? If there are two, you have [found your problem](/networking/services/dhcp/)). You start one with `--script NAME`. Read first what it does. Some of them attack.

The first one deserves a closer look, because it answers in one go what costs four commands with [openssl](/networking/tools/openssl/#level-6-one-version-at-a-time). `grep` keeps the important lines. (The server is the one from `sudo ./netlab.sh extra oldtls`.)

```text
laptop$ nmap -Pn -p 443 --script ssl-enum-ciphers www.harbor.example | grep -E "report for|TLSv|least"
Nmap scan report for www.harbor.example (192.0.2.80)
|   TLSv1.0:
|   TLSv1.1:
|   TLSv1.2:
|   TLSv1.3:
|_  least strength: A
```

TLS 1.0 and 1.1 are open, so there is something to do. And be careful with the last line. "Least strength: A" sounds like a good school mark, and many people stop reading there. But this mark is only for the **ciphers**. nmap doesn't judge the *versions*. That is your job.

With a file of all your servers, one name in each line, this becomes a list for the whole company: `nmap -iL our-servers.txt -p 443,465,993,8443 --script ssl-enum-ciphers -oN tls-2026-12.txt`. The mail servers belong in it, too. They are forgotten most often.

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| `open` | A program is listening and can be reached | Should it be? |
| `closed`, reason `reset` | The machine says no. Or a firewall does, in its name | Compare the TTL behind it with that of an open port. The same: the program is not running. Another one: a firewall has answered |
| `filtered`, reason `no-response` | Swallowed | The firewall, or losses. Try it again |
| `filtered`, reason `port-unreach` or `admin-prohibited` | A firewall says no | Which one? The TTL behind it gives you a hint of how far away it is |
| <code>open&#124;filtered</code> (UDP) | Cannot be decided | Ask with the real program: `dig`, `snmpget` |
| `Host seems down` | It has not answered the question whether it is there | `-Pn` |
| `All 1000 scanned ports are in ignored states` | All the same, so nmap does not list them | Read the next line: closed or filtered? |
| **Every** port is open | Something in between answers for everybody | A load balancer or a protection against scans |

## What people get wrong

- **"nmap says https, so there is a web server."** It has only looked up the number. With `-sV` it looks inside.
- **"The scan found nothing, so nothing is there."** Were pings blocked? Did you look only at the 1,000 common ports? Was it only TCP?
- **"nmap is a tool for attackers."** They use it, too. It shows them exactly what it shows you. The only question is who looks first.
- **"More is better: `-A -T5 -p-`."** It is loud, slow, and old devices crash. Printers print pages of nonsense, and control systems in factories stop. Ask as little as you need.

## Practise

<details class="check">
<summary>In <a href="/networking/foundations/the-lab/">the lab</a>, find all machines in the office network from the laptop. Compare with the map. Who is missing, and why?</summary>
<p>The router, the desk and the laptop itself answer. The phone is missing because its card is switched off. Set it up with <code>netlab.sh run phone ip link set eth0 up</code> and scan again. It is still missing, because it has no IPv4 address yet, and ARP asks only for those. But it is there. Over IPv6 it has already given itself an address and can open web pages. <code>ping ff02::1%eth0</code> finds it: the answer from <code>fe80::ff:fe00:1040</code> is the phone.</p>
</details>

<details class="check">
<summary>Scan <code>web</code> from the laptop and then from <code>dns</code>. Do both see the same ports? Now run <code>netlab.sh break firewall</code> and repeat it.</summary>
<p>At first yes. After the fault, 443 is <code>filtered</code> from the laptop and still <code>open</code> from <code>dns</code>. So the filter is on the way from the office, and not on the server.</p>
<p><strong>Repair and proof:</strong> <code>run gw nft -a list chain inet filter forward</code> shows the rule and its number, <code>nft delete rule inet filter forward handle NUMBER</code> removes it, and a new scan from the laptop says <code>open</code>.</p>
</details>

<details class="check">
<summary>Scan your own computer from another machine in your home. Is anything open that you did not know about?</summary>
<p>Often there is something: file sharing, printing, a music service, a development server that you forgot last week. Find the program with <code>ss</code> or <code>lsof</code>.</p>
</details>

## Check yourself

<details class="check">
<summary>Your nightly comparison shows <code>+3389/tcp open</code> on a server on Monday. On Tuesday it shows nothing. A colleague says: "Good, it is gone." Is it?</summary>
<p>Not necessarily. If you compare each night with the night before, a port that has <em>stayed</em> open is no difference any more. Compare with the last scan in which every line was explained.</p>
</details>

<details class="check">
<summary>From the internet, port 22 of your server is <code>filtered</code>. From the office it is <code>open</code>. From the server room it is <code>closed</code>. Which of the three is strange?</summary>
<p>The last one. Closed means that the server itself says that nobody is listening. But from the office somebody is. Either SSH listens only on one of its addresses, or you have reached another machine. The first two are what one would want.</p>
</details>

<details class="check">
<summary>Why does it take nmap longer to test a filtered port than a closed one?</summary>
<p>A closed port answers after one round trip. With a filtered one, nmap has to wait to be sure that nothing comes, and ask again, because the packet could simply have been lost.</p>
</details>

<details class="check">
<summary>After a change to the firewall, a colleague says: "I have looked at the rules, it is right." What do you suggest?</summary>
<p>A scan from outside. The rules show what somebody wanted. The scan shows what happens. In between are the order of the rules, a second firewall, and typing mistakes.</p>
</details>
