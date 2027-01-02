---
title: "Attacks and defences"
description: The network believes what it is told. Which lies work, how you notice them, and what stops them.
level: Advanced
time: 70 min
prereqs:
  - /networking/link/arp/
  - /networking/transport/tcp-connections/
  - /networking/machines/firewalls/
next:
  - /networking/design/where-networking-stands/
  - /networking/diagnosis/
---

## The problem

Nine in the morning. The web shop does not answer. The server is running, its processor is bored, and the line is only 3 % full. But no customer gets in.

`ss` shows 512 connections from 512 addresses all over the world, all in the same strange state: SYN-RECV. "Somebody has knocked and never came in."

Nobody has broken in anywhere. No password was stolen. Somebody has only sent tiny, perfectly correct packets. **How can a server die of good manners?**

## Building the idea

### Step 1: Everything here was built among friends

The protocols you have learned come from a time when everybody on the network knew each other. So they *believe*:

| Who believes what? | And what if it is a lie? | Notice it, and block it |
| --- | --- | --- |
| [ARP](/networking/link/arp/): whoever answers has the address | Somebody sits between you and the router | [Below, on this page](#the-stranger-in-between) |
| [DHCP](/networking/services/dhcp/): whoever offers is the server | You get a wrong router and a wrong DNS server | [Who may plug in here?](/networking/services/who-may-plug-in/) |
| [IP](/networking/ip/the-ip-packet/): the sender is who it says | The answer goes to somebody who never asked | [Below](#the-faked-sender) |
| [TCP](/networking/transport/tcp-connections/): who knocks will also come in | The list of guests is full of ghosts | [Below](#the-flood), and [Too many guests](/networking/machines/too-many-guests/) |
| [DNS](/networking/services/dns/): the first answer with the right number counts | A name leads to somebody else's server | [Trust the name](/networking/services/trust-the-name/) |
| [BGP](/networking/ip/bgp/): whoever announces a network owns it | Half a continent sends its packets to the wrong place | [Two guards for a neighbour](/networking/ip/bgp/#two-guards-for-a-neighbour-that-you-trust) |

That isn't all. Here are the smaller ones. They are heard only inside one building, and most of the time nobody has a bad intention:

| Who believes what? | The lie | Notice it, and block it |
| --- | --- | --- |
| A switch: the sender's address is right | [An address jumps](/networking/link/switching/#an-address-that-jumps) from port to port, or a thousand new ones [fill the notebook](/networking/link/switching/#when-the-notebook-is-full) | A limit for each port |
| A laptop: the Wi-Fi with this name is ours | [A second access point with your name](/networking/link/wifi/#a-second-access-point-with-your-name), or "you are [thrown out](/networking/link/wifi/#thrown-out-again-and-again)" | WPA3 or protected frames, a check of the server |
| IPv6: whoever says so is the router | [All traffic takes a detour](/networking/ip/ipv6-in-practice/#a-machine-that-says-i-am-the-router), although you "don't use IPv6" | A guard on the ports of the desks |
| ICMP: this router knows a better way | [One message moves a route](/networking/ip/icmp/#the-message-that-moves-a-route) | A setting on each machine |
| OSPF: a router that says hello is one of us | [A neighbour nobody invited](/networking/ip/ospf/#a-neighbour-nobody-invited) | Silent ports, and a key |
| VRRP: the highest number is in charge | [A third voice](/networking/design/topologies/#a-third-voice-find-it-shut-it-out-prove-it) | A rule on the switch |
| NTP: this is the right time | Certificates seem to be invalid, logs can't be compared | [A time server that proves who it is](/networking/services/monitoring/#a-time-server-that-proves-who-it-is) |
| A browser: this certificate is signed, so it is right | [Somebody else has a certificate with your name](/networking/services/certificates/#somebody-else-has-a-certificate-with-your-name) | The public log |

Almost all attacks on networks are one of these lies. So you do not have to learn a hundred attacks. Ask of each protocol: *what does it believe without checking?*

And there are only three things that an attacker can want: **read along**, **pretend to be somebody**, or **stop it from working**.

### Step 2: The stranger in the same network

Somebody plugs a computer into a socket in the meeting room. It calls out: "192.168.10.1 lives at my place." This is **ARP spoofing** (to spoof: to fake a sender). The other computers believe it and send it everything that should go to the router. It reads along and passes it on. Nobody notices anything.

What helps?

- **Encryption.** With [TLS](/networking/services/tls/) or SSH, the stranger sees only noise. And if they pretend to be the server, their certificate is wrong. This is the most important defence of all, because it works even when all the others have failed.
- **A switch that listens.** It watches the DHCP server handing out addresses, and so knows which address belongs to which port (**DHCP snooping**). ARP answers that do not fit are thrown away (**dynamic ARP inspection**).
- **Small networks.** ARP does not go past a router. A stranger in the guests' [VLAN](/networking/link/vlans-and-bonding/) cannot lie to the accountants.
- **Show your badge.** With **802.1X**, a socket stays dead until the computer has logged in.

### Step 3: Somebody rattles at the doors

An attacker from outside does not know what you are running. So they try: port 21, 22, 23, 25 … This is a **port scan**. It is not a break-in. It is a burglar walking through the street and looking at the windows.

You cannot forbid it, and every public address is scanned within minutes, all day long. The defence is boring and works: **do not have any open doors that you do not need.** Scan yourself with [nmap](/networking/tools/nmap/), from outside, before others do. Everything it finds and you cannot explain is your homework.

### Step 4: The list of ghosts

Now to our web shop. When a SYN arrives, the server notes the caller on a list, answers, and waits for the third packet. For a real user, this takes 20 ms.

An attacker sends SYNs with invented senders. The answers go to people who know nothing about it. The third packet never comes, and the server waits for up to a minute. The list has 512 places. For real users there is no room. This is a **SYN flood**.

A longer list? Then they send more. Shorter waiting? Then users with slow lines lose. Both only move the problem.

The way out is a new thought: **write nothing down.** The server must send a number anyway, its first sequence number. It may choose it freely. So it does not take a random one, but a checksum: addresses, ports, the time and a secret, stirred together. Then it forgets the caller.

A real user sends this number back, plus one. The server calculates it again. Does it fit? Then this caller must have received my answer, and so they exist. A liar never sees the answer and would have to guess a number out of four billion. This is a **SYN cookie**. Linux and FreeBSD use it by themselves as soon as the list is full.

You will meet this trick again: in [QUIC](/networking/transport/quic/), and in WireGuard. *Let the caller carry what you would have to remember.*

### Step 5: Shouting with somebody else's voice

An attacker has 10 Mbit/s and wants to flood somebody with 400 Mbit/s. On their own, this does not work. So they write a letter to a thousand people: "Please send me your complete catalogue." Sender: the victim.

On the network this goes over UDP, because there is no handshake there that would uncover the lie. A 64-byte question to a [DNS server](/networking/services/dns/) can bring a 3,000-byte answer. That is **amplification**, 47 times.

If many thousands of machines take part, it is a **DDoS** (distributed denial of service): it comes from everywhere at the same time. Then no firewall at your end helps. The line in front of it is already full. The water has to be stopped before it reaches your house: at your provider, or at a company that has more bandwidth than the attacker and lets only the clean part through to you.

And the root? **A lie about the sender could be noticed at exactly one place: where the packet starts.** The provider knows which addresses live behind this cable. If another one comes out, it is a lie. Throw it away! This is called **source address validation**, or by the number of its rule book, **BCP 38**. Do it in your network too. It does not protect you. It protects everybody else from you.

### Step 6: Several thin walls

No single defence holds. So you put several behind each other, and each one asks a different question. This is **defence in depth**:

1. *Who may come in at all?* [Firewall](/networking/machines/firewalls/), closed ports, and [a socket that asks first](/networking/services/who-may-plug-in/).
2. *How far do they get once they are inside?* [Small networks](/networking/design/who-may-talk-to-whom/). The printer may not talk to the database.
3. *Who are you?* Login, [keys](/networking/services/ssh/), [certificates](/networking/services/certificates/), for every service, also inside. The idea that being "inside" proves nothing is called **zero trust**.
4. *What can they read if they listen?* Nothing, because [everything is encrypted](/networking/services/tls/).
5. *Can they call home?* Not if [the way out](/networking/machines/firewalls/#the-way-out) is closed, too.
6. *Would we notice?* [Logs that nobody can change](/networking/services/monitoring/#a-log-that-the-visitor-cant-change), [a sensor](/networking/services/a-sensor-on-the-wire/), and somebody who looks at them.

If you have time for only one thing, take the last one. Many break-ins go unnoticed for weeks, although everything was in the log.

### Step 7: Where do I begin?

You can't build all of it at once, and you don't have to. This is a good order for a small company. Each step helps by itself, even if the next one never comes:

1. **Make lists.** What is [open to the world](/networking/machines/cloud-networks/#make-a-list-of-everything-that-is-public)? [Which keys open which machine](/networking/services/ssh/#whose-keys-open-which-machine)? [Who has a key for the VPN](/networking/machines/tunnels-and-vpns/#a-laptop-is-lost)? This costs a day, and it always finds something.
2. **Close what nobody needs.** Every line on the lists that nobody can explain.
3. **Updates**, and first for [what stands on the internet](/networking/machines/tunnels-and-vpns/#the-vpn-machine-gets-its-updates-first).
4. **Bring the logs to a second machine.** Without them, you will never know what happened.
5. **One wall inside.** Things without a person (cameras, printers, the heating) get [a network of their own](/networking/design/who-may-talk-to-whom/).
6. **Practise a bad morning** once, with a card in your hand: [Somebody is in the network](/networking/diagnosis/somebody-is-in-the-network/). It is much too late to read it on the day itself.

## What people get wrong

- **"We have a firewall, so we are safe."** It stops what comes from outside. The stranger in the meeting room and the infected laptop are inside.
- **"Switches prevent listening."** They send frames only to the right port. ARP spoofing changes which one is right.
- **"NAT is a protection."** It is a side effect. Whatever a program inside opens to the outside is open.
- **"I block the attacker's address."** In a flood with invented senders, you block innocent people. And there is a new one with every packet.
- **"A scan means that we are being attacked."** It means that you have a public address. What counts is what it finds.
- **"I will move SSH to port 2222, then nobody finds it."** Your log becomes shorter. That is all. Keys instead of passwords help.

## Try it yourself

{% include viz.html type="net-scene" group="attack" title="Three lies, and what stops them" %}

1. In the first story, which two lines give the stranger away?
2. In the second one, why does the attacker not simply send the third packet too?
3. In the third, why is a DNS server that answers only its own customers no help to the attacker?

## See it for real

All of this happens in the [lab](/networking/foundations/the-lab/), on machines that belong to us. **Never try this in a network that is not yours. In most countries it is a crime**, and even a harmless scan may be against the rules of your employer.

You see the attacks themselves only as recordings. The attacker's commands are left out on purpose, because you do not need them to defend a network. What you do need is here in full: the commands of the *defender*, and for each alarm and each lock a harmless way to test it in the lab. **A lock that nobody has ever tried is only a hope.**

### The stranger in between

The laptop knows its router, whose hardware address ends in :01, and its colleague `desk`, ending in :30:

```text
laptop$ ip neigh
192.168.10.1 dev eth0 lladdr 02:00:00:00:10:01 REACHABLE
192.168.10.30 dev eth0 lladdr 02:00:00:00:10:30 REACHABLE
```

A few seconds later, on the laptop's cable:

```text
laptop$ tcpdump -n -e -i eth0 arp
23:46:03.482217 02:00:00:00:10:30 > 02:00:00:00:10:20, ethertype ARP: Reply 192.168.10.1 is-at 02:00:00:00:10:30
23:46:04.485069 02:00:00:00:10:30 > 02:00:00:00:10:20, ethertype ARP: Reply 192.168.10.1 is-at 02:00:00:00:10:30
```

An answer every second, and **nobody has asked**. The hardware address ending in :30 is `desk`. And the laptop?

```text
laptop$ ip neigh
192.168.10.30 dev eth0 lladdr 02:00:00:00:10:30 REACHABLE
192.168.10.1 dev eth0 lladdr 02:00:00:00:10:30 REACHABLE
```

It has believed it. Two addresses, one hardware address. `traceroute` gives it away too. The colleague's computer is now the first router:

```text
laptop$ traceroute -n -q 1 192.0.2.80
traceroute to 192.0.2.80 (192.0.2.80), 30 hops max, 60 byte packets
 1  192.168.10.30  1.979 ms
 2  192.168.10.1  1.245 ms
 3  203.0.113.1  7.012 ms
 4  198.51.100.2  28.243 ms
 5  192.0.2.80  29.037 ms
```

The web page opens as always. On `desk`, meanwhile, every packet runs past in plain sight.

**The defender's work: notice it.** A small program, `arpwatch`, remembers who has which address, and reports every change. It is made for a server that runs all the time, one in each network. Start it on the laptop, in a shell of its own (`sudo ./netlab.sh shell laptop`):

```bash
sudo apt install arpwatch
touch arp.dat
arpwatch -d -N -i eth0 -f arp.dat
```

(`-d` prints the reports instead of sending them by mail, `-N` leaves out remarks about unusual networks, and `-f` names its notebook.)

How do you test an alarm without an attacker? With an honest change that looks the same. The router gets a new network card. `arpwatch` hears of it only when somebody asks for the router again, so let the laptop do that, in a second shell:

```text
gw$ ip link set eth0 address 02:00:00:00:10:77
laptop$ ip neigh flush all; ping -c 1 -W 2 192.168.10.1 | grep loss
1 packets transmitted, 1 received, 0% packet loss, time 0ms
laptop, in the shell with arpwatch:
Subject: changed ethernet address (gw.harbor.internal) eth0
          ip address: 192.168.10.1
    ethernet address: 02:00:00:00:10:77
old ethernet address: 02:00:00:00:10:01
               delta: 3 seconds
```

It works. And you learn what this alarm *cannot* do: **it cannot tell a thief from an electrician.** A new router, a spare that has [taken over](/networking/design/topologies/), and a stranger in between all look like this. So the next question is always the same: *where* is this hardware address? The switch knows. In the recording of the attack, the address ended in :30:

```text
sw1$ bridge fdb show br br0 | grep 02:00:00:00:10:30
02:00:00:00:10:30 dev desk master br0
```

Behind the port `desk`, and the router is not there. Now you do not have a riddle any more. You have a socket in the wall, and you can walk to it. (Put the card back: `run gw ip link set eth0 address 02:00:00:00:10:01`.)

**Block it.** Let us use an accident for the test. It happens in every office at some time: somebody plugs in a device whose fixed address is the router's.

```text
desk$ ip address add 192.168.10.1/24 dev eth0
laptop$ arping -c 1 -I eth0 192.168.10.1
ARPING 192.168.10.1 from 192.168.10.20 eth0
Unicast reply from 192.168.10.1 [02:00:00:00:10:01]  2.196ms
Unicast reply from 192.168.10.1 [02:00:00:00:10:30]  3.499ms
Sent 1 probes (1 broadcast(s))
Received 2 response(s)
```

Two answers. Which one the laptop believes is a race between them, every time anew. The switch can end it, because it is the only one who knows *where* an answer comes from. One rule: "I am 192.168.10.1" may only be said on the port `gw`. (This rule and `arpwatch` know only ARP, so only IPv4. In IPv6, the same lie is told with other messages, those of [Neighbor Discovery](/networking/ip/ipv6-addresses/). Close that door too, or the first one is no use. On bought switches the settings are called *RA guard*, against a false router, and *IPv6 snooping* or *ND inspection*, against a false neighbour.)

```text
sw1$ nft add table bridge guard
sw1$ nft add chain bridge guard forward '{ type filter hook forward priority 0; }'
sw1$ nft add rule bridge guard forward iifname != gw arp saddr ip 192.168.10.1 counter drop
laptop$ arping -c 1 -I eth0 192.168.10.1
ARPING 192.168.10.1 from 192.168.10.20 eth0
Unicast reply from 192.168.10.1 [02:00:00:00:10:01]  1.738ms
Sent 1 probes (1 broadcast(s))
Received 1 response(s)
sw1$ nft list table bridge guard
table bridge guard {
	chain forward {
		type filter hook forward priority 0; policy accept;
		iifname != "gw" arp saddr ip 192.168.10.1 counter packets 2 bytes 56 drop
	}
}
```

One answer, and two lies in the bin. This is dynamic ARP inspection by hand. On a switch that you buy, it is a checkbox, and the switch fills in the list by itself from what it has seen of [DHCP](/networking/services/dhcp/). (Tidy up: `run desk ip address del 192.168.10.1/24 dev eth0`, and `run sw1 nft delete table bridge guard`.)

**No switch that can do it?** Then a single important machine can be told the truth, once and for all:

```text
laptop$ ip neigh replace 192.168.10.1 lladdr 02:00:00:00:10:01 dev eth0 nud permanent
gw$ ip link set eth0 address 02:00:00:00:10:77      # the honest new card again
laptop$ ping -c 2 -W 1 192.168.10.1
2 packets transmitted, 0 received, 100% packet loss, time 1033ms
```

It believes nobody now, not even the electrician. (This holds only for the address in the line. The router's IPv6 address, the one behind `default via` in `ip -6 route`, needs an entry of its own.) Every lock has such a price. A permanent entry fits a server that is looked after. It does not fit two hundred laptops. (`run laptop ip neigh del 192.168.10.1 dev eth0`, and the old address for the router's card, as above.)

### The scan

A scan of your own machines is a tool of the defender, and [nmap](/networking/tools/nmap/) has its own page. `desk` tries the first thousand ports of our web server:

```text
desk$ nmap -n -Pn -sS -p 1-1000 192.0.2.80
Starting Nmap 7.94SVN ( https://nmap.org ) at 2026-12-22 23:46 UTC
Nmap scan report for 192.0.2.80
Host is up (0.031s latency).
Not shown: 998 closed tcp ports (reset)
PORT    STATE SERVICE
80/tcp  open  http
443/tcp open  https

Nmap done: 1 IP address (1 host up) scanned in 1.42 seconds
```

1.4 seconds. This is how the first lines look from the other side:

```text
web$ tcpdump -n -i eth0 'tcp[13] == 2'
23:46:26.181081 IP 203.0.113.2.49603 > 192.0.2.80.21: Flags [S], seq 137874254, win 1024
23:46:26.185166 IP 203.0.113.2.49603 > 192.0.2.80.113: Flags [S], seq 137874254, win 1024
23:46:26.185536 IP 203.0.113.2.49603 > 192.0.2.80.143: Flags [S], seq 137874254, win 1024
23:46:26.185605 IP 203.0.113.2.49603 > 192.0.2.80.139: Flags [S], seq 137874254, win 1024
```

(Byte 13 of a TCP header holds the flags, and the value 2 means SYN and nothing else. So the filter shows only the first packets of new connections. It knows only IPv4. For both families, write `tcp[13] == 2 or (ip6[6] == 6 and ip6[53] == 2)`.) No person does this: one sender, one source port, always the same sequence number, and a different door every time.

**The defender's work: notice it.** [nftables](/networking/machines/firewalls/) can keep a small meter for each caller, and write down everybody who knocks more than 20 times a second. Save this as `watch.nft`, and load it on the web server with `run web nft -f watch.nft`:

```text
table inet watch {
  set meters   { type ipv4_addr; size 65535; flags dynamic,timeout; timeout 1m; }
  set scanners { type ipv4_addr; size 65535; flags dynamic,timeout; timeout 10m; }
  chain in {
    type filter hook input priority filter - 10;
    tcp flags syn / syn,ack ct state new \
      update @meters { ip saddr limit rate over 20/second burst 30 packets } \
      add @scanners { ip saddr } counter
  }
}
```

Then an ordinary visitor comes, and after them the scan:

```text
desk$ curl -s -o /dev/null http://192.0.2.80/
web$ nft list set inet watch scanners
table inet watch {
	set scanners {
		type ipv4_addr
	}
}
desk$ nmap -n -Pn -sS -p 1-1000 192.0.2.80 > /dev/null
web$ nft list set inet watch scanners
table inet watch {
	set scanners {
		type ipv4_addr
		elements = { 203.0.113.2 timeout 10m expires 9m59s202ms }
	}
}
web$ nft list chain inet watch in | grep -o 'counter.*'
counter packets 956 bytes 42064
```

(The set prints more lines, such as its size and its timeout. They are left out here.) The visitor is not on the list, and the scanner is. 956 of the 1,000 knocks were too many. (`run web nft delete table inet watch` takes it away again.)

**Now test the same alarm over IPv6.** `desk$ nmap -6 -n -Pn -sS -p 1-1000 2001:db8:80::80` finds the same two doors, and `scanners` stays empty. Both sets hold IPv4 addresses, and `ip saddr` looks only at IPv4. So the file needs a second pair of sets and a second rule:

```text
  set meters6   { type ipv6_addr; size 65535; flags dynamic,timeout; timeout 1m; }
  set scanners6 { type ipv6_addr; size 65535; flags dynamic,timeout; timeout 10m; }
    ...
    tcp flags syn / syn,ack ct state new \
      update @meters6 { ip6 saddr and ffff:ffff:ffff:ffff:: limit rate over 20/second burst 30 packets } \
      add @scanners6 { ip6 saddr and ffff:ffff:ffff:ffff:: } counter
```

It counts the front half of the address, the network. A single computer has very many addresses there, and could take a new one for each knock.

**Should the rule also block?** It is tempting: `add @scanners`, and one line below, `ip saddr @scanners drop`. Look first at *who* is on the list. 203.0.113.2 is not `desk`. It is the one address behind which the whole office sits. This is what the laptop would see, and it has done nothing:

```text
web$ nft add table inet block
web$ nft add chain inet block in '{ type filter hook input priority 0; }'
web$ nft add rule inet block in ip saddr 203.0.113.2 counter drop
laptop$ curl -4 -sS -m 3 http://web.harbor.example/
curl: (28) Connection timed out after 3003 milliseconds
laptop$ curl -6 -sS -m 3 http://web.harbor.example/
<h1>Harbor</h1>
```

All colleagues locked out, and over IPv6 the door still stands open. (`run web nft delete table inet block` lets them in again.) There is a second trap. Senders can be faked. Whoever sends you SYNs in the name of your most important customer has you block them yourself. So: write down automatically, block for a short time only, and never the ones you cannot do without.

**The real answer to a scan** is that there is nothing to find. Look at each of your own machines from the place where the strangers are: the internet, the guests' Wi-Fi, or, as here, any desk in the office:

```text
desk$ nmap -n -p 1-1000 --open 192.168.10.1 192.168.20.5
Nmap scan report for 192.168.10.1
PORT   STATE SERVICE
53/tcp open  domain

Nmap scan report for 192.168.20.5
PORT   STATE SERVICE
22/tcp open  ssh

Nmap done: 2 IP addresses (2 hosts up) scanned in 1.36 seconds
```

For every line, you must be able to say which program it is (`ss -tlnp` on the machine), who needs it, and from where. Here: names for the office, from inside only, and SSH for the administrators. What nobody can explain, you switch off, and then you scan again. And then once more with `-6` and the IPv6 addresses, because those are doors of their own.

### The flood

500 SYNs per second with random senders, against the web server:

```text
web$ ss -Htn state syn-recv | wc -l
512
```

```text
web$ ss -tn state syn-recv
Recv-Q Send-Q Local Address:Port    Peer Address:PortProcess
0      0         192.0.2.80:80     55.101.42.237:1742
0      0         192.0.2.80:80   139.140.141.237:2043
0      0         192.0.2.80:80      51.25.132.47:1918
0      0         192.0.2.80:80    118.221.60.151:1540
```

The list is full. (Why 512? The program has asked for this many places. `ss -ltn` shows it under `Send-Q`: 511 for this nginx.) Can a customer still get in?

```text
desk$ curl -s -o /dev/null -m 5 -w '%{http_code} after %{time_total} s\n' http://192.0.2.80/
200 after 0.120901 s
```

```text
web$ nstat TcpExtSyncookiesSent TcpExtSyncookiesRecv
#kernel
TcpExtSyncookiesSent            1541               0.0
TcpExtSyncookiesRecv            1                  0.0
```

Yes. 1,541 cookies were handed out, and exactly **one** came back: that of our customer. The ghosts never answer. Now the same without cookies:

```text
web$ sysctl net.ipv4.tcp_syncookies
net.ipv4.tcp_syncookies = 0
```

```text
desk$ curl -sS -o /dev/null -m 8 -w '%{http_code} after %{time_total} s\n' http://192.0.2.80/
curl: (28) Connection timed out after 8002 milliseconds
000 after 8.003407 s
```

This is the web shop from the beginning. **The repair is one line**, `sysctl -w net.ipv4.tcp_syncookies=1`, and one more in `/etc/sysctl.d/` so that it survives the next start.

**The defender's work: see it without a flood.** With the value 2, Linux always answers with a cookie, whether the list is full or not. This is made for testing:

```text
web$ sysctl -w net.ipv4.tcp_syncookies=2
web$ nstat -n                         # start counting from zero
desk$ curl -s -o /dev/null -w '%{http_code} after %{time_total} s\n' http://192.0.2.80/
200 after 0.072849 s
web$ nstat -z TcpExtSyncookiesSent TcpExtSyncookiesRecv TcpExtSyncookiesFailed
#kernel
TcpExtSyncookiesSent            1                  0.0
TcpExtSyncookiesRecv            1                  0.0
TcpExtSyncookiesFailed          0                  0.0
```

One cookie went out, it came back, and the page arrived. Customers do not notice it. (Back to 1: `run web sysctl -w net.ipv4.tcp_syncookies=1`.)

**And what does a single ghost look like?** An honest one. The laptop's colleague asks for the page, but a careless rule on their own machine throws the answers away:

```text
desk$ nft add table ip deaf
desk$ nft add chain ip deaf in '{ type filter hook input priority 0; }'
desk$ nft add rule ip deaf in ip saddr 192.0.2.80 counter drop
desk$ curl -m 20 http://192.0.2.80/ &
web$ ss -tno state syn-recv                   # after 4 seconds
Recv-Q Send-Q Local Address:Port Peer Address:Port Process
0      0         192.0.2.80:80    203.0.113.2:56128 timer:(on,1.299ms,4)
web$ ss -tno state syn-recv                   # after 70 seconds
Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
```

(`-m 20` lets curl give up after 20 seconds. If it tried for longer, it would knock again.) The server repeats its answer again and again, and gives up after about a minute. So **SYN-RECV alone does not prove an attack.** It says only: "my answers do not arrive, or nobody wants them." Look at the addresses. A flood has hundreds of different ones, and each of them only once. If it is the same few again and again, or all from *one* network, then these are customers, and their way back is broken. (Tidy up: `run desk nft delete table ip deaf`.)

### The faked sender

Do lies get out of our own office? You can test this without lying. `desk` gets a second address that does not belong here, as if somebody had made a mistake, and pings with it:

```text
desk$ ip address add 198.51.100.99/32 dev lo
desk$ ping -c 3 -i 0.3 -W 1 -I 198.51.100.99 192.0.2.80
3 packets transmitted, 0 received, 100% packet loss, time 611ms
isp1$ tcpdump -n -i eth0 icmp                  # meanwhile, at the provider
14:15:11.902935 IP 198.51.100.99 > 192.0.2.80: ICMP echo request, id 57823, seq 1, length 64
14:15:12.209316 IP 198.51.100.99 > 192.0.2.80: ICMP echo request, id 57823, seq 2, length 64
14:15:12.512334 IP 198.51.100.99 > 192.0.2.80: ICMP echo request, id 57823, seq 3, length 64
```

No answer comes back to `desk`, of course. But look at the provider: the wrong sender has been passed on without any objection. If this were a question to a DNS server, somebody at 198.51.100.99 would now receive an answer that they never asked for.

**Block it** on the office router. Whatever leaves the house must have an address of this house:

```text
gw$ nft add table ip leave
gw$ nft add chain ip leave forward '{ type filter hook forward priority 0; }'
gw$ nft add rule ip leave forward oifname eth2 ip saddr != 192.168.0.0/16 counter drop
desk$ ping -c 3 -i 0.3 -W 1 -I 198.51.100.99 192.0.2.80
3 packets transmitted, 0 received, 100% packet loss, time 613ms
isp1$ tcpdump -n -i eth0 icmp
gw$ nft list table ip leave
table ip leave {
	chain forward {
		type filter hook forward priority filter; policy accept;
		oifname "eth2" ip saddr != 192.168.0.0/16 counter packets 3 bytes 252 drop
	}
}
```

Nothing arrives at the provider any more, and the router has counted three. (For IPv6, you need the same rule with your own IPv6 network.) The kernel also has a general check, without any list: *would I send an answer to this sender through the same card?* If not, throw it away.

```text
gw$ nft delete table ip leave
gw$ sysctl -w net.ipv4.conf.all.rp_filter=1
desk$ ping -c 3 -i 0.3 -W 1 -I 198.51.100.99 192.0.2.80
3 packets transmitted, 0 received, 100% packet loss, time 615ms
gw$ nstat -z TcpExtIPReversePathFilter
#kernel
TcpExtIPReversePathFilter       3                  0.0
```

Three again. But `rp_filter` looks only at IPv4. For IPv6, you still need the rule with your own network. (Tidy up: `run desk ip address del 198.51.100.99/32 dev lo`, and `rp_filter` back to 0.)

### The loudspeaker: find it, repair it, prove it

For amplification, the attacker needs two things: a network that lets lies out, and a server that answers *everybody*. You have just closed the first. Now the second. Does a name server of ours look for names on behalf of complete strangers? Ask it from outside, as `isp1`, which is not a customer of it:

```text
isp1$ dig @192.0.2.53 web.harbor.example
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 32840
;; flags: qr rd ra; QUERY: 1, ANSWER: 1, AUTHORITY: 0, ADDITIONAL: 1
web.harbor.example.	300	IN	A	192.0.2.80
```

**Found.** It answers, and the flag `ra` (*recursion available*) says that it would search for any other name too. This is an **open resolver**, and our lab has had one all the time. The reason is in its settings:

```text
dns$ grep -o "allow-recursion.*" /run/netlab/named/named.conf
allow-recursion { any; };
```

**Repair it**: only the data centre and the office may ask. Then `named` has to read its settings again. (If your people also ask over IPv6, their IPv6 networks belong in the list too, or they are refused like the strangers. In the lab, nobody does.)

```text
dns$ sed -i 's|allow-recursion { any; };|allow-recursion { 192.0.2.0/24; 203.0.113.0/29; };|' /run/netlab/named/named.conf
$ sudo ./netlab.sh reload named
```

**Prove it**, and prove both halves. The strangers are refused, and the people who need it still get their answer:

```text
isp1$ dig @192.0.2.53 web.harbor.example
;; ->>HEADER<<- opcode: QUERY, status: REFUSED, id: 41229
;; flags: qr rd; QUERY: 1, ANSWER: 0, AUTHORITY: 0, ADDITIONAL: 1
;; WARNING: recursion requested but not available
; EDE: 18 (Prohibited)
laptop$ dig +short web.harbor.example
192.0.2.80
$ sudo ./netlab.sh check | tail -n 1
All 18 tests pass.
```

`REFUSED` is as short as the question, so there is nothing left to amplify. On your own server, the same line is in `/etc/bind/named.conf.options`. The other loudspeakers work alike: a time server that tells everybody its list, a memory cache that listens to the whole world. The question is always the same: *who may ask, and is the answer larger than the question?*

## Practise: attack, accident, or neither?

This is the real work of a defender. Alarms are cheap, and most of them are not attacks. Here are eight findings from one week in a company. For each one, say (1) what it is, (2) which *one* thing you would check next, and (3) what you do. Cover the answers. (The lines are made up, but every form is real.)

1. Monday. `ss -tn state syn-recv` on the shop's server shows 60 lines. There are only four different addresses in it, all from 198.51.100.0/24. All other customers buy as always.
2. Monday. `ip neigh` on a server: 10.0.0.1, 10.0.0.2 and 10.0.0.254 have the same hardware address.
3. Tuesday, 02:10. arpwatch: "changed ethernet address", for the router of the warehouse. At 02:14 it changes back.
4. Wednesday. The line is full. `tcpdump` shows large UDP packets, all *from* port 53, from 900 different addresses. Nobody in the house has asked anything.
5. Thursday. New laptops get addresses like 192.168.0.37 and have no internet. Old ones work.
6. Friday. The log of the SSH server has 4,000 lines like `Failed password for root from 203.0.113.77`. The server accepts only keys.
7. Friday. The log of *another* SSH server: 212 times `Failed password for backup from 203.0.113.91`, and then, at 03:12, `Accepted password for backup from 203.0.113.91`.
8. Saturday. The website is slow. `ss -Htn state established` shows 900 connections, 850 of them from one address. They send correct requests, one after another, for all pages.

<details class="solution" markdown="1">
<summary>The answers</summary>

1. **Accident.** Ghosts do not come from four addresses of one network. These are real customers who knock again and again, and the answers do not reach them. Check the way back: `traceroute` to one of them, and ask their provider or yours. Blocking them would be the worst thing to do.
2. **Neither.** One router with three addresses. Check whether the switch shows this hardware address on the router's port. If yes, close the case. If it is behind a socket in an office, it is an attack.
3. **Ask first.** Four minutes in the middle of the night, and back again, is what a router pair looks like when the first one gets an update. Check the calendar and the other router's log. If nobody knows of any work, look up the port on the switch, and treat it as an attack.
4. **Attack, and you are the victim.** Amplification. A rule on your own firewall does not help, because the line in front of it is already full. Call your provider, with times and the address that is being hit, and ask them to filter or to redirect.
5. **Accident, nearly always.** Somebody has plugged in a home router, and it hands out addresses. Find its hardware address in the offer (`tcpdump -e port 67`), find the port on the switch, and pull it. Then switch on DHCP snooping, so that this week does not come back.
6. **Neither. It is like the weather.** Every public address hears this all day long. With keys only, no guess can ever be right. Check that this is really so: `ssh -o PubkeyAuthentication=no` to your own server must be refused at once. If the log bothers you, let SSH in only from the addresses of the administrators.
7. **A break-in.** One word is different: *Accepted*. Now the next section counts, step by step. And 6 and 7 differ in one line out of thousands. This is why somebody, or a program, has to look for exactly this pattern: many failures, and then a success from the same address.
8. **Not proven.** It can be a search engine, a customer's badly written program, or a competitor who copies your prices. Look at the web server's log: who do they say they are, and in which order do they ask? Limit the number of requests for each address. Do not take away the page from the other 50.

</details>

### The first five minutes

Number 7 is real. A stranger has a login on one of your machines. What you do in the first five minutes decides whether you will ever know what happened. Practise it once in the lab, with `desk` as the suspect, before you need it.

**1. Look, and change nothing.** What will be gone after a restart? The connections, the running programs, the logged-in users. So save these first:

```bash
#!/bin/bash
# snapshot.sh: what does this machine look like right now? Changes nothing.
for what in "date -u" "ss -tunap" "ip -br address" "ip route" "ip neigh" \
            "nft list ruleset" "ps -eo lstart,user,pid,args" "last -n 20"; do
  echo "=== $what"
  $what 2>&1
done
```

Write the result on *another* machine, because the stranger can change files on this one. In the lab: `sudo ./netlab.sh run desk bash snapshot.sh > desk.txt`. In real life: `ssh desk 'sudo bash -s' < snapshot.sh > desk.txt`. In our case, one line stands out. (To get it in the lab, first give the suspect something to do: `sudo ./netlab.sh run desk curl -s --limit-rate 50k -o /dev/null http://192.0.2.80/big.bin &`.)

```text
=== ss -tunap
Netid State Recv-Q Send-Q Local Address:Port  Peer Address:PortProcess
tcp   ESTAB 98948  0      192.168.10.30:53798 192.0.2.80:80  users:(("curl",pid=60349,fd=5))
```

This is a program that talks to the outside. Who has started it, and when? The list of programs in the same file knows.

**2. Cut it off, but leave it running.** The plug is in the switch, not in the power socket:

```text
sw1$ bridge fdb show br br0 | grep 02:00:00:00:10:30
02:00:00:00:10:30 dev desk master br0
sw1$ ip link set desk down
laptop$ ping -c 1 -W 1 192.168.10.30
1 packets transmitted, 0 received, 100% packet loss, time 1ms
desk$ ip -br link
lo               UNKNOWN        00:00:00:00:00:00 <LOOPBACK,UP,LOWER_UP>
eth0@if4         DOWN           02:00:00:00:10:30 <NO-CARRIER,BROADCAST,MULTICAST,UP>
```

Nobody gets in or out any more, and everything in its memory is still there. (In the lab, `up` plugs it in again.)

**3. Close the door that they came through, everywhere.** Here, it was a password that could be guessed. Which other machines accept passwords, and where does `backup` exist too? A change on the one machine that you happened to notice is not enough. Put new keys and passwords in place of everything that was stored on the machine.

**4. Look sideways.** Where did this machine connect to in the hours after 03:12? Search the logs of the *others* for its address. A break-in rarely stays in one place.

**5. Build it anew.** Do not clean it. You cannot know what else was changed. Install it from scratch, bring back the data from the time *before* the first failure, and plug it in only when the door is closed. Then write down for the next one: how did we notice it, and how could we have noticed it earlier?

## Build it by hand

You will write both sides of the flood, and three small watchdogs. About 100 lines. Put the seven pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 7 inside `if __name__ == "__main__":`.

### Build 1: The server with a list

```python
import hashlib
import random
from collections import defaultdict
from ipaddress import ip_address, ip_network


class ListServer:
    """Notes every caller who has knocked and not yet come in. The list has only so many places."""

    def __init__(self, places: int = 128) -> None:
        self.places, self.half_open = places, {}

    def syn(self, caller: tuple[str, int], now: int) -> int | None:
        if len(self.half_open) >= self.places:
            return None                                          # full: no answer
        self.half_open[caller] = number = random.getrandbits(32)
        return number

    def ack(self, caller: tuple[str, int], number: int, now: int) -> bool:
        return self.half_open.pop(caller, None) == number
```

### Build 2: The server that forgets

```python
class CookieServer:
    """Notes nothing. Everything it would have to remember is hidden in the number it sends."""

    SECRET = b"only this server knows this"

    def cookie(self, caller: tuple[str, int], minute: int) -> int:
        text = f"{caller}{minute}".encode()
        return int.from_bytes(hashlib.sha256(self.SECRET + text).digest()[:4], "big")

    def syn(self, caller: tuple[str, int], now: int) -> int:
        return self.cookie(caller, now // 60)

    def ack(self, caller: tuple[str, int], number: int, now: int) -> bool:
        return number in (self.cookie(caller, now // 60), self.cookie(caller, now // 60 - 1))
```

There is no list anywhere in this class. That is the whole point.

### Build 3: Ten thousand ghosts

```python
def flood(server: ListServer | CookieServer) -> str:
    rng = random.Random(1)
    for _ in range(10_000):                                      # invented senders: nobody will ever answer
        server.syn((f"100.64.{rng.randrange(256)}.{rng.randrange(256)}", rng.randrange(1024, 65536)), now=100)
    user = ("198.51.100.7", 40000)
    number = server.syn(user, now=101)
    honest = number is not None and server.ack(user, number, now=102)
    liar = server.ack(("100.64.9.9", 5000), 12345, now=102)      # guesses the number
    return f"real user gets in: {honest}, a guesser gets in: {liar}"
```

### Build 4: Who is lying about the router?

```python
class ArpWatch:
    """Remembers who said which address is theirs, and shouts when the story changes."""

    def __init__(self) -> None:
        self.seen: dict[str, str] = {}

    def heard(self, ip: str, mac: str) -> str | None:
        old, self.seen[ip] = self.seen.get(ip), mac
        also = [i for i, m in self.seen.items() if m == mac and i != ip]
        if old and old != mac:
            return f"{ip} moved from {old} to {mac}" + (f", which is also {also[0]}" if also else "")
        return None
```

### Build 5: Who is trying all the doors?

```python
class ScanWatch:
    """A normal user wants one or two ports. Somebody who tries many in a short time is looking for a door."""

    def __init__(self, ports: int = 10, seconds: float = 10) -> None:
        self.ports, self.seconds, self.tried = ports, seconds, defaultdict(dict)

    def knock(self, now: float, src: str, port: int) -> bool:
        mine = self.tried[src]
        mine[port] = now
        for p in [p for p, t in mine.items() if now - t > self.seconds]:
            del mine[p]
        return len(mine) > self.ports
```

### Build 6: Who may leave?

```python
def may_leave(src: str, behind: list[str]) -> bool:
    """The rule that would end amplification: only addresses that live behind this cable may come out of it."""
    return any(ip_address(src) in ip_network(net) for net in behind)
```

### Build 7: Use it

```python
print("with a list:   ", flood(ListServer()))
print("with a cookie: ", flood(CookieServer()))

watch = ArpWatch()
for ip, mac in [("192.168.10.1", ":01"), ("192.168.10.20", ":20"), ("192.168.10.66", ":66"),
                ("192.168.10.1", ":01"), ("192.168.10.1", ":66")]:
    if alarm := watch.heard(ip, mac):
        print("\nARP:", alarm)

fast, slow = ScanWatch(), ScanWatch()
print("\n100 ports in 5 s:   alarm at port", next(p for p in range(1, 101) if fast.knock(p * 0.05, "203.0.113.9", p)))
print("100 ports in 200 s: alarm at port", next((p for p in range(1, 101) if slow.knock(p * 2, "203.0.113.9", p)), None))

home = ["203.0.113.0/29"]
for src in ("203.0.113.2", "192.0.2.80"):
    print(f"from the office, sender {src}:", "passes" if may_leave(src, home) else "thrown away")
question, answer = 64, 3000
print(f"10 Mbit/s of questions become {10 * answer // question} Mbit/s of answers")
```

### Check it

```text
with a list:    real user gets in: False, a guesser gets in: False
with a cookie:  real user gets in: True, a guesser gets in: False

ARP: 192.168.10.1 moved from :01 to :66, which is also 192.168.10.66

100 ports in 5 s:   alarm at port 11
100 ports in 200 s: alarm at port None
from the office, sender 203.0.113.2: passes
from the office, sender 192.0.2.80: thrown away
10 Mbit/s of questions become 468 Mbit/s of answers
```

- With a list, the real user stays outside. With a cookie they get in, and the liar does not.
- The ARP watchdog reports the *change*. That an address is there for the first time is normal.
- The scan watchdog catches the hasty one at the 11th port. The patient one, with a port every two seconds, walks past it. Every threshold has such a gap, and attackers know that.
- **Break it on purpose:** give the cookie server's `ack` the time `now=300` instead of 102. What happens to the real user? (They are refused. The cookie is from minute 1, and the server accepts only the present minute and the one before. With `now=179` they still get in, with `now=180` they don't. Without this limit, somebody could collect cookies and use them all at once a year later.)

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. The monitoring system asks 12 open doors every second, and `ScanWatch` raises the alarm. Count only the *closed* doors that somebody tries, and wait for an hour instead of ten seconds. (Monitoring: quiet. The patient scanner, who walked past the old alarm: caught at the fourth door, after 6 seconds.) Why is this the better sign?
2. The server forgets *everything* in the SYN, also how large the other side's packets may be. Hide this in three of the cookie's 32 bits, as one of eight sizes. What do you pay for it? (Somebody who asked for 1430 bytes gets 1400, the next smaller size. And a guesser needs only 268 million tries instead of two billion.)
3. Build a watchdog for DHCP: who offers addresses and is not our server? It should also notice somebody who copies the *address* of our server. (Three offers: quiet, "unknown server", "copies our server".)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".

# 1. A program that belongs here knows its doors. Only a stranger tries
#    closed ones. So more than three of them in an hour are an alarm.
class DoorWatch:
    def __init__(self, closed: int = 3, seconds: float = 3600) -> None:
        self.watch = ScanWatch(closed, seconds)

    def knock(self, now: float, src: str, port: int, is_open: bool) -> bool:
        return not is_open and self.watch.knock(now, src, port)


print("\n1. Monitoring asks 12 open doors in 1 second")
by_number, by_closed = ScanWatch(), DoorWatch()
for i, port in enumerate(range(9001, 9013)):
    a = by_number.knock(i / 12, "10.0.0.5", port)
    b = by_closed.knock(i / 12, "10.0.0.5", port, is_open=True)
print("   counting doors:", "alarm" if a else "quiet",
      "- counting closed doors:", "alarm" if b else "quiet")
for i, port in enumerate(range(1, 101)):       # the patient one, 2 s per door
    if by_closed.knock(i * 2, "203.0.113.9", port, is_open=port in (80, 443)):
        print("   the patient scanner: alarm at port", port,
              "after", i * 2, "s")
        break


# 2. Three of the 32 bits say which of eight packet sizes was agreed on.
SIZES = [536, 1220, 1300, 1360, 1400, 1440, 1452, 1460]


class SizeCookie(CookieServer):
    def syn(self, caller, now: int, size: int = 1460) -> int:
        choice = max(i for i, s in enumerate(SIZES) if s <= size or i == 0)
        text = (caller, choice)
        return self.cookie(text, now // 60) & ~7 | choice

    def ack(self, caller, number: int, now: int) -> int | None:
        text = (caller, number & 7)
        for minute in (now // 60, now // 60 - 1):
            if number & ~7 == self.cookie(text, minute) & ~7:
                return SIZES[number & 7]
        return None


server, user = SizeCookie(), ("198.51.100.7", 40000)
number = server.syn(user, now=100, size=1430)
print("\n2. asked for 1430, the server remembers",
      server.ack(user, number, 102))
print("   somebody changes the size on the way:",
      server.ack(user, number ^ 1, 102))
print(f"   a guesser needs {2 ** 29 // 2:,} tries (two minutes count)")


# 3. Who offers addresses, and is not our server?
class OfferWatch:
    def __init__(self, ours: dict[str, str]) -> None:
        self.ours = ours                                # address -> hardware

    def heard(self, server: str, mac: str, router: str) -> str | None:
        if self.ours.get(server) == mac:
            return None
        why = "copies our server" if server in self.ours else "unknown server"
        return f"{why} {server} at {mac}, sends people to {router}"


offers = OfferWatch({"192.168.10.1": "02:00:00:00:10:01"})
print("\n3.", offers.heard("192.168.10.1", "02:00:00:00:10:01", "192.168.10.1"))
print("  ", offers.heard("192.168.10.254", "02:00:00:00:10:fe",
                         "192.168.10.254"))
print("  ", offers.heard("192.168.10.1", "02:00:00:00:10:66", "192.168.10.66"))
```

</details>

**What Linux does.** For the packet size, it keeps only four values: 536, 1300, 1440 and 1460. For the [window scaling](/networking/transport/tcp-congestion/), it has no room left in the 32 bits. It hides it in the TCP timestamp, which the client sends back anyway, if it uses timestamps. (Windows doesn't by default.) You can see this in the lab, with cookies always on and a long download by `desk`: `curl -s --limit-rate 50k -o /dev/null http://192.0.2.80/big.bin &`.

```text
web$ sysctl -w net.ipv4.tcp_syncookies=2
web$ ss -tin state established | grep -o 'wscale:[0-9,]*'
wscale:7,7
desk$ sysctl -w net.ipv4.tcp_timestamps=0        # and a new download
web$ ss -tin state established | grep -o 'wscale:[0-9,]*'
```

Without the timestamp, the scaling is lost, and the window can never be larger than 64 KB. The connection works, only more slowly. This is the price of a cookie, and the reason why Linux bakes them only when the list is full.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
a SYN arrives:
  number = checksum(both addresses, both ports, the minute, my secret)
  answer with this number, and forget everything

an ACK arrives without a known connection:
  is it number + 1, for this minute or the last one?
    yes: this caller has really read my answer. Now open the connection
    no:  throw it away

a packet wants to leave my network:
  does the sender's address live behind this cable?   no: throw it away
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import hashlib
import random
from collections import defaultdict
from ipaddress import ip_address, ip_network


class ListServer:
    """Notes every caller who has knocked and not yet come in. The list has only so many places."""

    def __init__(self, places: int = 128) -> None:
        self.places, self.half_open = places, {}

    def syn(self, caller: tuple[str, int], now: int) -> int | None:
        if len(self.half_open) >= self.places:
            return None                                          # full: no answer
        self.half_open[caller] = number = random.getrandbits(32)
        return number

    def ack(self, caller: tuple[str, int], number: int, now: int) -> bool:
        return self.half_open.pop(caller, None) == number


class CookieServer:
    """Notes nothing. Everything it would have to remember is hidden in the number it sends."""

    SECRET = b"only this server knows this"

    def cookie(self, caller: tuple[str, int], minute: int) -> int:
        text = f"{caller}{minute}".encode()
        return int.from_bytes(hashlib.sha256(self.SECRET + text).digest()[:4], "big")

    def syn(self, caller: tuple[str, int], now: int) -> int:
        return self.cookie(caller, now // 60)

    def ack(self, caller: tuple[str, int], number: int, now: int) -> bool:
        return number in (self.cookie(caller, now // 60), self.cookie(caller, now // 60 - 1))


def flood(server: ListServer | CookieServer) -> str:
    rng = random.Random(1)
    for _ in range(10_000):                                      # invented senders: nobody will ever answer
        server.syn((f"100.64.{rng.randrange(256)}.{rng.randrange(256)}", rng.randrange(1024, 65536)), now=100)
    user = ("198.51.100.7", 40000)
    number = server.syn(user, now=101)
    honest = number is not None and server.ack(user, number, now=102)
    liar = server.ack(("100.64.9.9", 5000), 12345, now=102)      # guesses the number
    return f"real user gets in: {honest}, a guesser gets in: {liar}"


class ArpWatch:
    """Remembers who said which address is theirs, and shouts when the story changes."""

    def __init__(self) -> None:
        self.seen: dict[str, str] = {}

    def heard(self, ip: str, mac: str) -> str | None:
        old, self.seen[ip] = self.seen.get(ip), mac
        also = [i for i, m in self.seen.items() if m == mac and i != ip]
        if old and old != mac:
            return f"{ip} moved from {old} to {mac}" + (f", which is also {also[0]}" if also else "")
        return None


class ScanWatch:
    """A normal user wants one or two ports. Somebody who tries many in a short time is looking for a door."""

    def __init__(self, ports: int = 10, seconds: float = 10) -> None:
        self.ports, self.seconds, self.tried = ports, seconds, defaultdict(dict)

    def knock(self, now: float, src: str, port: int) -> bool:
        mine = self.tried[src]
        mine[port] = now
        for p in [p for p, t in mine.items() if now - t > self.seconds]:
            del mine[p]
        return len(mine) > self.ports


def may_leave(src: str, behind: list[str]) -> bool:
    """The rule that would end amplification: only addresses that live behind this cable may come out of it."""
    return any(ip_address(src) in ip_network(net) for net in behind)


if __name__ == "__main__":
    print("with a list:   ", flood(ListServer()))
    print("with a cookie: ", flood(CookieServer()))

    watch = ArpWatch()
    for ip, mac in [("192.168.10.1", ":01"), ("192.168.10.20", ":20"), ("192.168.10.66", ":66"),
                    ("192.168.10.1", ":01"), ("192.168.10.1", ":66")]:
        if alarm := watch.heard(ip, mac):
            print("\nARP:", alarm)

    fast, slow = ScanWatch(), ScanWatch()
    print("\n100 ports in 5 s:   alarm at port", next(p for p in range(1, 101) if fast.knock(p * 0.05, "203.0.113.9", p)))
    print("100 ports in 200 s: alarm at port", next((p for p in range(1, 101) if slow.knock(p * 2, "203.0.113.9", p)), None))

    home = ["203.0.113.0/29"]
    for src in ("203.0.113.2", "192.0.2.80"):
        print(f"from the office, sender {src}:", "passes" if may_leave(src, home) else "thrown away")
    question, answer = 64, 3000
    print(f"10 Mbit/s of questions become {10 * answer // question} Mbit/s of answers")
```

</div>
</div>

## When it breaks

"Are we being attacked?" Usually not. A new version of your own app that asks too often looks exactly the same. So look first:

| What you see | Command | Possible meaning, and what to do |
| --- | --- | --- |
| Many connections in SYN-RECV | <code>ss -Htn state syn-recv &#124; wc -l</code> | SYN flood (all addresses different): cookies on. Or your answers do not get back (the same few): repair the way back |
| Few addresses with very many connections | The command [below this table](#who-has-how-many) | One bad client. Limit it, or block it for an hour. First ask who else sits behind this address |
| Two addresses with one hardware address | `ip neigh`, on a Mac `arp -an` | ARP spoofing, or a router with several addresses. `bridge fdb show` on the switch says behind which port it is |
| The line is full, and it is UDP from port 53, 123 or 11211 | `tcpdump -n -c 1000 udp` | Amplification. Call your provider |
| New computers get a strange router | `tcpdump -n -e port 67 or port 68` | A second DHCP server. Mostly somebody's own Wi-Fi router |
| Certificate warnings for *all* sites | `openssl s_client`, look at the issuer | Somebody in between: a company proxy, a hotel, or worse |
| One machine calls the same stranger, again and again, in even steps | `ss -tn`, the router's list of conversations | A program that calls home. It may be an update, or [somebody who is already inside](/networking/diagnosis/somebody-is-in-the-network/) |
| Many failed logins, and then one that worked | `grep Accepted` in the login log | [Read it in the right order](/networking/services/ssh/#read-a-login-log) |

<span id="who-has-how-many"></span>**Who has how many?** One line counts the open connections for each visitor, the largest number first:

```text
web$ ss -Htn state established | awk '{print $4}' | sed 's/:[0-9]*$//' | sort | uniq -c | sort -rn | head
      4 203.0.113.2
```

From left to right: list the established connections without a headline, keep the fourth column (the visitor), cut off the port, sort, count equal lines, and sort by the count. Here it is one address with four connections, and behind it is not one person but a whole office with its NAT. (Leave out `state established`, and `ss` prints one column more at the front. Then the fourth one is your *own* address.)

When a flood is real: **write down** what you see, with times. Then stop it **as close to the source as possible**: provider, router, server, in this order. When it is a break-in, go through [the first five minutes](#the-first-five-minutes).

Two settings to know: `net.ipv4.tcp_syncookies` is 1 on Linux by default, and should stay so. `rp_filter=1` throws away packets if the way back is a different one. On a machine with two lines, these may be honest packets. The value 2 is milder: it accepts everything for which there is any way back.

## Check yourself

<details class="check">
<summary>In the café, an attacker has successfully placed themselves between you and the router. You open your bank's website. What can they see and do?</summary>
<p>They see that you talk to this address, and usually the name of the bank in the TLS greeting. They cannot read anything, and they cannot pretend to be the bank, because they do not have its certificate. They can only cut the connection. So take a certificate warning in a café seriously.</p>
</details>

<details class="check">
<summary>Why does a SYN cookie not help against 100,000 real computers that all really open a connection?</summary>
<p>The cookie checks only whether the caller exists and receives answers. These do. The list of half-open connections is not the problem any more, but the program itself. Now other things have to help: limits for each address, a cache, more servers.</p>
</details>

<details class="check">
<summary>Your provider filters faked senders, and so do you. Can your DNS server still be misused for amplification against others?</summary>
<p>Yes. The faked questions come from <em>other</em> networks that do not filter. Your server must not answer strangers' general questions (no open resolver) and should limit how many equal answers it sends to one address.</p>
</details>

<details class="check">
<summary>The switches have dynamic ARP inspection. Since then, a printer with a fixed address does not work. Why?</summary>
<p>The switch learns who may have which address from DHCP. The printer never asked, so there is no entry for it, and its ARP answers are thrown away. Enter it by hand, or give it its fixed address through a DHCP reservation.</p>
</details>
