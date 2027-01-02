---
title: "DHCP"
description: You plug in, and seconds later your laptop has an address, a way out and a name server. See the four messages that do it, and recognise at a glance when they went missing.
level: Beginner
time: 50 min
prereqs:
  - /networking/ip/routing/
  - /networking/transport/ports-and-udp/
next:
  - /networking/services/dns/
---

## The problem

A machine needs four things before it can do anything useful: an address, the network's size, the router, and a name server. In the early days somebody walked from desk to desk and typed them in. They had a paper list, so that no address was given out twice.

Now two hundred people come and go every day with laptops and phones. Nobody types anything, and it works. But look closer, and there is a riddle. **How can a machine that has no address ask for one? Whom does it ask, and where is the answer sent?**

## Building the idea

### Step 1: Shout, because you know nobody

The new device knows no address, not even its own. So it writes 0.0.0.0 as the sender and 255.255.255.255, "everybody here", as the destination. The question travels as a broadcast to all machines on the cable. One of them runs a **DHCP** server and answers.

How does the server reach a machine without an address? By its hardware address. That is written in the question.

### Step 2: Four messages

1. **Discover**: "I am new. Is there anyone who hands out addresses?"
2. **Offer**: "You could have 192.168.10.110."
3. **Request**: "I would like 192.168.10.110, from the server 192.168.10.1."
4. **Acknowledge**: "It is yours for an hour. Here are the router and the name server."

People remember it as **DORA**. Why ask twice? There may be several servers, and each makes an offer. The request is also a broadcast, so that all of them hear which one was chosen, and the others take their offers back.

The server uses UDP port 67, and the client port 68. DHCP is the rare case in which the client's port is fixed too, since the answers may come as a broadcast.

### Step 3: Lent, not given

The address is only lent, for a time that is called the **lease**. A guest's phone leaves the building without saying goodbye. If addresses were given away for good, the network would be out of addresses after a few weeks.

When **half of the time** is over, the device asks the server directly for an extension. This is a quiet request and answer, and nobody notices. If the server does not reply, the device tries again later, and after 7/8 of the time it asks everybody. Only when the time is really over must it stop using the address.

This has a consequence that you should remember: **if the DHCP server fails, nothing happens at first.** All devices go on working. The trouble starts hours later, one device after the other, and those who come in new are the first to have it.

### Step 4: Nobody answers

A Windows PC, a Mac or an iPhone that hears nothing makes an address up: something that begins with **169.254**. It is called a link-local address. With it, devices on the same cable can talk to each other, and nothing more. An Android phone makes none up. It leaves the Wi-Fi again after about half a minute, unless IPv6 works there. On Linux it depends on the program that asks. Most desktops and servers simply stay without an IPv4 address.

If a machine's own address begins with 169.254, you know at once what is wrong: **this machine asked for an address and got no answer.** Do not look at routing, DNS or the browser. No address at all usually means the same. But first see whether the card is switched on and whether anybody has asked. The phone in the lab has no address at first, because its card is off.

### Step 5: Always the same address

A printer should always be found at the same place. You could type its address in at the device. It is better to tell the server: "this hardware address always gets 192.168.10.9." This is a **reservation**. All addresses are then still in one list, and changes are made in one place.

If you do type addresses in by hand, take them from *outside* the range that the server gives out. Otherwise, one day it will give the same address to somebody else.

### Step 6: One server for many networks

Broadcasts end at the router. Does every VLAN need its own server? No. The router can help. It listens for DHCP questions, and passes them on as ordinary packets to a server in another network. It writes its own address into the question, the one that it has in the network of the device that is asking. So the server knows from which range to choose. This is a **DHCP relay**.

"DHCP works in all VLANs except the new one" nearly always means: the relay has not been set up there.

### Step 7: Whoever answers first wins

DHCP has no protection. The device believes the first answer. If someone plugs a home router into a socket in the wall, with the cable in the wrong port, it answers too, and often faster. Then some machines get an address from a foreign network, and that box as their router.

Good switches can be told: DHCP answers may only come from this one port. The feature is called **DHCP snooping**. Further down, you will watch such a box take over a phone, find it, and shut it out.

## What people get wrong

- **"The DHCP server is part of the router."** At home, yes. In a company it is usually a separate server.
- **"DHCP only gives an address."** It gives the router and the name server as well. A wrong name server from DHCP looks as if "the internet is down".
- **"Restart the machine, then it gets a new address."** It asks for its old one again and usually gets it.
- **"Two servers are safer than one."** Only if their ranges do not overlap, or they know of each other.
- **"The server pushes changes to the devices."** It cannot. If you change the name server, a device learns of it at its next renewal. So shorten the lease *before* a planned change.

## Try it yourself

{% include viz.html type="message-ladder" group="dhcp" title="A phone arrives" %}

1. In the first conversation, find the messages that everybody receives.
2. The offer already contains everything. What does the third message add?
3. In the second, what does the phone's owner see? What would you ask them to read out to you over the telephone?

## See it for real

### A phone that has never been here

In [the lab](/networking/foundations/the-lab/), the phone is switched off at first. Switch it on, record what it says on the cable, and let it ask for an address. The client is called `dhclient` (from the package `isc-dhcp-client`). `-lf` names the file in which it remembers its address. A file that does not exist yet means: this phone has never been here.

```text
phone$ ip link set eth0 up
phone$ tcpdump -U -n -i eth0 -w /tmp/d.pcap 'udp port 67 or udp port 68' &
phone$ dhclient -4 -v -lf /tmp/guest1 eth0
DHCPDISCOVER on eth0 to 255.255.255.255 port 67 interval 3 (xid=0xd16fae67)
DHCPOFFER of 192.168.10.110 from 192.168.10.1
DHCPREQUEST for 192.168.10.110 on eth0 to 255.255.255.255 port 67 (xid=0x67ae6fd1)
DHCPACK of 192.168.10.110 from 192.168.10.1 (xid=0xd16fae67)
bound to 192.168.10.110 -- renewal in 1392 seconds.
```

(The introduction that `dhclient` prints is left out here and below. The offer takes about three seconds. The server first checks with a ping whether somebody is already using the address. If the phone loses its patience just before that, it asks a second time, and you see `DHCPDISCOVER` twice. And the renewal is due after 1392 seconds and not after 1800, half of the hour, because `dhclient` always asks a little earlier, at a random moment. So a whole office does not ask at once.) There they are, the four messages of Step 2. End the recording and read it (`-U` has written every packet to the file at once):

```text
phone$ kill %1
phone$ tcpdump -t -n -r /tmp/d.pcap
IP 0.0.0.0.68 > 255.255.255.255.67: BOOTP/DHCP, Request from 02:00:00:00:10:40, length 300
IP 192.168.10.1.67 > 192.168.10.110.68: BOOTP/DHCP, Reply, length 309
IP 0.0.0.0.68 > 255.255.255.255.67: BOOTP/DHCP, Request from 02:00:00:00:10:40, length 300
IP 192.168.10.1.67 > 192.168.10.110.68: BOOTP/DHCP, Reply, length 317
```

The questions go from 0.0.0.0 to everybody. The answers go straight to the phone's card. The last one, read with `-v`, shows the real content, the options:

```text
phone$ tcpdump -t -n -v -r /tmp/d.pcap
...
IP (tos 0xc0, ttl 64, id 6612, offset 0, flags [none], proto UDP (17), length 345)
    192.168.10.1.67 > 192.168.10.110.68: BOOTP/DHCP, Reply, length 317, xid 0xd16fae67, Flags [none]
    Your-IP 192.168.10.110
    Server-IP 192.168.10.1
    Client-Ethernet-Address 02:00:00:00:10:40
    Vendor-rfc1048 Extensions
      Magic Cookie 0x63825363
      DHCP-Message (53), length 1: ACK
      Server-ID (54), length 4: 192.168.10.1
      Lease-Time (51), length 4: 3600
      RN (58), length 4: 1800
      RB (59), length 4: 3150
      Subnet-Mask (1), length 4: 255.255.255.0
      BR (28), length 4: 192.168.10.255
      Domain-Name (15), length 15: "harbor.internal"
      Hostname (12), length 6: "netlab"
      Domain-Name-Server (6), length 4: 192.168.10.1
      Default-Gateway (3), length 4: 192.168.10.1
```

`RN` is the time after which the phone asks for an extension (half of it), and `RB` the time after which it asks everybody (7/8). And this is what the phone has made of it:

```text
phone$ ip -4 addr show dev eth0
1585: eth0@if1584: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP group default qlen 1000 link-netns sw1
    inet 192.168.10.110/24 brd 192.168.10.255 scope global dynamic eth0
       valid_lft 3594sec preferred_lft 3594sec
phone$ ip route
default via 192.168.10.1 dev eth0
192.168.10.0/24 dev eth0 proto kernel scope link src 192.168.10.110
phone$ cat /etc/resolv.conf
domain harbor.internal
search harbor.internal
nameserver 192.168.10.1
```

`dynamic` and `valid_lft 3594sec` show that the address comes from DHCP and how long it is still good. An address that was typed in says `forever` instead.

### The other side: the server's settings and its list

On the lab's router, a small program called dnsmasq is the DHCP server. These lines are everything that it needs to know:

```text
gw$ grep 'dhcp-[ro]' /run/netlab/dnsmasq.conf
dhcp-range=192.168.10.100,192.168.10.150,255.255.255.0,1h
dhcp-option=option:router,192.168.10.1
dhcp-option=option:dns-server,192.168.10.1
dhcp-range=2001:db8:10::,ra-stateless,64,1h
```

The first line is the pool, with the lease at its end. The next two are the options that you have just seen arrive. (The last one is for [IPv6](/networking/ip/ipv6-in-practice/).) And this is the server's list, and its diary:

```text
gw$ cat /run/netlab/leases
1798112645 02:00:00:00:10:40 192.168.10.110 netlab *
duid 00:01:00:01:32:c0:6f:0b:02:00:00:00:10:01
gw$ grep -o 'DHCP[A-Z]*(.*' /run/netlab/dnsmasq.log
DHCPDISCOVER(eth0) 02:00:00:00:10:40
DHCPOFFER(eth0) 192.168.10.110 02:00:00:00:10:40
DHCPREQUEST(eth0) 192.168.10.110 02:00:00:00:10:40
DHCPACK(eth0) 192.168.10.110 02:00:00:00:10:40 netlab
```

In the list, the first number is the time at which the lease ends, in seconds since 1970 (`date -d @1798112645` makes it readable). Then come the hardware address, the address and the name. (The line `duid` is the server's own name in IPv6's DHCP. You don't need it here.) **The diary is the first place to look for every DHCP fault**: it shows whether a question arrived at all, and what the server thought of it.

When the phone comes back later, it does not start from the beginning. It asks for its old address, and two messages are enough. (`dhclient -x` ends the client that is still running, without giving the address back. `dhclient -r` would give it back.)

```text
phone$ dhclient -x
phone$ dhclient -4 -v -lf /tmp/guest1 eth0
DHCPREQUEST for 192.168.10.110 on eth0 to 255.255.255.255 port 67 (xid=0x45ae78ab)
DHCPACK of 192.168.10.110 from 192.168.10.1 (xid=0xab78ae45)
bound to 192.168.10.110 -- renewal in 1364 seconds.
```

### Give the phone a fixed address

A **reservation** is one more line in the server's settings. dnsmasq reads them only when it starts:

```text
gw$ echo 'dhcp-host=02:00:00:00:10:40,192.168.10.9' >> /run/netlab/dnsmasq.conf
$ sudo ./netlab.sh restart dnsmasq
phone$ dhclient -x
phone$ dhclient -4 -v -lf /tmp/guest1 eth0
DHCPREQUEST for 192.168.10.110 on eth0 to 255.255.255.255 port 67 (xid=0x6a58015)
DHCPNAK from 192.168.10.1 (xid=0x1580a506)
DHCPDISCOVER on eth0 to 255.255.255.255 port 67 interval 3 (xid=0x2347c61f)
DHCPOFFER of 192.168.10.9 from 192.168.10.1
DHCPREQUEST for 192.168.10.9 on eth0 to 255.255.255.255 port 67 (xid=0x1fc64723)
DHCPACK of 192.168.10.9 from 192.168.10.1 (xid=0x2347c61f)
bound to 192.168.10.9 -- renewal in 1437 seconds.
phone$ ip -4 -br address show dev eth0
eth0@if1584      UP             192.168.10.9/24
```

Look at the second line of the conversation. The phone has asked for its old address, and the server says no: **DHCPNAK**. So the phone starts from the beginning and gets the reserved one. You see the same when a laptop comes from another network and asks for the address that it had there.

Note what did *not* happen: the server did not tell the phone. Without `dhclient -x` and a new question, the phone would have kept the old address until half of the lease was over.

### No address: find it, repair it, prove it

Stop the server:

```text
$ sudo ./netlab.sh stop dnsmasq
phone$ ping -c 1 192.0.2.80 | tail -n 2
1 packets transmitted, 1 received, 0% packet loss, time 0ms
```

Nothing happens. The phone has its lease, and everything works. Now a guest arrives. (`-1` means: try once, and give up if nobody answers. `timeout 25` ends it in any case.)

```text
phone$ dhclient -x; ip address flush dev eth0
phone$ timeout 25 dhclient -4 -v -1 -lf /tmp/guest2 eth0
DHCPDISCOVER on eth0 to 255.255.255.255 port 67 interval 3 (xid=0x6d447923)
DHCPDISCOVER on eth0 to 255.255.255.255 port 67 interval 8 (xid=0x6d447923)
DHCPDISCOVER on eth0 to 255.255.255.255 port 67 interval 21 (xid=0x6d447923)
phone$ ip -4 -br address show dev eth0
```

Three questions, no answer, no address. Another client, `dhcpcd`, behaves as Windows and macOS do, and makes one up. (It is in the package `dhcpcd-base`. `-B` keeps it in the foreground, and Ctrl+C ends it.)

```text
phone$ dhcpcd -4 -B eth0
eth0: soliciting a DHCP lease
eth0: probing for an IPv4LL address
eth0: using IPv4LL address 169.254.97.104
eth0: adding route to 169.254.0.0/16
eth0: adding default route
phone$ ip -4 -br address show dev eth0
eth0@if1584      UP             169.254.97.104/16
```

**Find it.** The question is whether anybody listens where the questions arrive:

```text
gw$ ss -ulnp "sport = :67"
State Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
```

Nobody has port 67. **Repair it and prove it:**

```text
$ sudo ./netlab.sh start dnsmasq
gw$ ss -ulnp "sport = :67"
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
UNCONN 0      0            0.0.0.0:67        0.0.0.0:*    users:(("dnsmasq",pid=33266,fd=4))
phone$ timeout 25 dhclient -4 -v -1 -lf /tmp/guest2 eth0
DHCPDISCOVER on eth0 to 255.255.255.255 port 67 interval 3 (xid=0x2c441776)
DHCPOFFER of 192.168.10.9 from 192.168.10.1
DHCPREQUEST for 192.168.10.9 on eth0 to 255.255.255.255 port 67 (xid=0x7617442c)
DHCPACK of 192.168.10.9 from 192.168.10.1 (xid=0x2c441776)
bound to 192.168.10.9 -- renewal in 1411 seconds.
```

On a server of your own, that is `sudo systemctl start dnsmasq`, and `journalctl -u dnsmasq` shows why it had stopped.

If port 67 had been open, the next question would have been whether the shouting reaches it: `tcpdump -n -i eth0 port 67` on the server. If nothing arrives, look at the cable, the VLAN and the relay. If it does arrive, look at the diary. For example like this:

### The pool is empty

Take the reservation out again, and make the pool so small that it has only one address. Then two guests arrive. The second one is the same phone with another hardware address, which is exactly how the server sees it:

```text
gw$ sed -i '/^dhcp-host/d' /run/netlab/dnsmasq.conf
gw$ sed -i 's/192.168.10.150/192.168.10.100/' /run/netlab/dnsmasq.conf
$ sudo ./netlab.sh restart dnsmasq
phone$ dhclient -x; ip address flush dev eth0
phone$ dhclient -4 -v -lf /tmp/guest3 eth0
DHCPDISCOVER on eth0 to 255.255.255.255 port 67 interval 3 (xid=0x5a94f02c)
DHCPOFFER of 192.168.10.100 from 192.168.10.1
DHCPREQUEST for 192.168.10.100 on eth0 to 255.255.255.255 port 67 (xid=0x2cf0945a)
DHCPACK of 192.168.10.100 from 192.168.10.1 (xid=0x5a94f02c)
bound to 192.168.10.100 -- renewal in 1467 seconds.
phone$ dhclient -x
phone$ ip address flush dev eth0; ip link set eth0 address 02:00:00:00:10:41
phone$ timeout 25 dhclient -4 -v -1 -lf /tmp/guest4 eth0
DHCPDISCOVER on eth0 to 255.255.255.255 port 67 interval 3 (xid=0xe2ee9b09)
DHCPDISCOVER on eth0 to 255.255.255.255 port 67 interval 4 (xid=0xe2ee9b09)
DHCPDISCOVER on eth0 to 255.255.255.255 port 67 interval 9 (xid=0xe2ee9b09)
DHCPDISCOVER on eth0 to 255.255.255.255 port 67 interval 15 (xid=0xe2ee9b09)
```

For the second guest, it looks exactly like a server that is switched off. Only the diary knows better:

```text
gw$ grep 'no address' /run/netlab/dnsmasq.log | tail -n 1
Dec 24 10:46:55 dnsmasq-dhcp[33922]: 3807288073 DHCPDISCOVER(eth0) 02:00:00:00:10:41 no address available
gw$ cat /run/netlab/leases
1798112793 02:00:00:00:10:40 192.168.10.100 netlab *
```

`no address available`, and the only address belongs to a device that has long gone. There are two repairs. Make the pool larger, or make the lease shorter, so that the addresses of guests come back sooner:

```text
gw$ sed -i 's/192.168.10.100,192.168.10.100/192.168.10.100,192.168.10.150/' /run/netlab/dnsmasq.conf
$ sudo ./netlab.sh restart dnsmasq
phone$ timeout 25 dhclient -4 -v -1 -lf /tmp/guest4 eth0
DHCPDISCOVER on eth0 to 255.255.255.255 port 67 interval 3 (xid=0x7003173b)
DHCPOFFER of 192.168.10.111 from 192.168.10.1
DHCPREQUEST for 192.168.10.111 on eth0 to 255.255.255.255 port 67 (xid=0x3b170370)
DHCPACK of 192.168.10.111 from 192.168.10.1 (xid=0x7003173b)
bound to 192.168.10.111 -- renewal in 1529 seconds.
phone$ dhclient -x; ip address flush dev eth0; ip link set eth0 address 02:00:00:00:10:40
```

The last line gives the phone its own card back.

### The server has lost its list

A server is installed again, or its disk is replaced. The settings are back, and the list of leases is empty. What happens? Nothing at first: every device keeps what it has. But the server does not know that any more. It believes that the whole pool is free, and may give a guest an address that somebody has been using since the morning. Then two machines answer for one address, and both lose half of their connections, as on the [ARP](/networking/link/arp/) page.

Two things protect you. The server sends a ping to an address before it offers it, which is why the offer took three seconds above. (Do not switch that off, and remember that a device which does not answer pings is not found this way.) And the list belongs in the backup, just as the settings do. On a server of your own it is `/var/lib/misc/dnsmasq.leases`, `/var/lib/dhcp/dhcpd.leases` for ISC's old server, or `/var/lib/kea/kea-leases4.csv` for its successor, Kea. If the list is lost today, and there is no backup, you have two good ways. Both of them need no walk through the building.

**Let the list fill itself.** Every device asks for its own address again when half of its lease is over. A careful server says no to a device that it does not know. With one more line, it says yes and writes the device down. That line is for a server that is the only one in its network:

```text
$ sudo ./netlab.sh stop dnsmasq
gw$ rm /run/netlab/leases
gw$ echo dhcp-authoritative >> /run/netlab/dnsmasq.conf
$ sudo ./netlab.sh start dnsmasq
gw$ grep -o 'DHCP[A-Z]*(.*' /run/netlab/dnsmasq.log | tail -n 2
DHCPREQUEST(eth0) 192.168.10.110 02:00:00:00:10:40
DHCPACK(eth0) 192.168.10.110 02:00:00:00:10:40 netlab
```

(The two lines come half an hour after the start, because the lease is one hour long. For this recording it was set to two minutes, with `2m` in place of `1h`.) After half a lease, everybody who is switched on is in the list again.

**Give new guests addresses that nobody can have.** Until the list is full, a guest who comes now could still get an address of somebody who is asleep. So move the pool to a part of the network that was never given out, here from .100-.150 to .151-.199. This works without the line above, too. Then the server answers the old devices with a no, `DHCPNAK ... lease not found`, and they ask anew and move over, one after the other:

```text
gw$ sed -i 's/192.168.10.100,192.168.10.150/192.168.10.151,192.168.10.199/' /run/netlab/dnsmasq.conf
$ sudo ./netlab.sh restart dnsmasq
gw$ cat /run/netlab/leases
1798157181 02:00:00:00:10:40 192.168.10.151 netlab *
```

**The proof** is the list itself: after one whole lease, count its lines and compare them with the devices that answer, for example with `nmap -sn 192.168.10.0/24`. When all are in it, the pool may grow again. (Devices with a typed-in address answer, too, and will never be in the list. In the lab, these are the laptop, the desk and the router itself.)

### A foreign server in your network

Somebody brings an old home router and plugs it into the wall, with the cable in the wrong port. In the lab, the desk plays that box:

```text
desk$ ip address add 192.168.1.1/24 dev eth0
desk$ dnsmasq --keep-in-foreground --conf-file=/dev/null \
    --port=0 --interface=eth0 --bind-interfaces \
    --dhcp-range=192.168.1.100,192.168.1.150,1h --no-ping \
    --dhcp-leasefile=/tmp/home-router --pid-file=/tmp/home-router.pid
```

**How it is noticed.** Some people have no internet since this morning, and others have. A phone that is switched on now, with a recording beside it:

```text
phone$ tcpdump -U -n -i eth0 -w /tmp/r1.pcap 'udp port 67 or udp port 68' &
phone$ dhclient -4 -v -lf /tmp/guest5 eth0
DHCPDISCOVER on eth0 to 255.255.255.255 port 67 interval 3 (xid=0x2f6c7e01)
DHCPOFFER of 192.168.1.110 from 192.168.1.1
DHCPREQUEST for 192.168.1.110 on eth0 to 255.255.255.255 port 67 (xid=0x17e6c2f)
DHCPACK of 192.168.1.110 from 192.168.1.1 (xid=0x2f6c7e01)
bound to 192.168.1.110 -- renewal in 1631 seconds.
phone$ ip -4 -br address show dev eth0; ip route
eth0@if1650      UP             192.168.1.110/24
default via 192.168.1.1 dev eth0
192.168.1.0/24 dev eth0 proto kernel scope link src 192.168.1.110
phone$ ping -c 1 -W 2 192.0.2.80 | tail -n 2
1 packets transmitted, 0 received, 100% packet loss, time 0ms
```

Everything looks healthy: an address, a router, a lease. But your office is 192.168.**10**, and not 192.168.**1**. That is the whole trick of this fault: you have to know what the *right* answer would be. The recording shows how it came about (`-e` adds the hardware addresses):

```text
phone$ kill %1
phone$ tcpdump -t -e -n -r /tmp/r1.pcap
02:00:00:00:10:40 > ff:ff:ff:ff:ff:ff, ethertype IPv4 (0x0800), length 342: 0.0.0.0.68 > 255.255.255.255.67: BOOTP/DHCP, Request from 02:00:00:00:10:40, length 300
02:00:00:00:10:30 > 02:00:00:00:10:40, ethertype IPv4 (0x0800), length 342: 192.168.1.1.67 > 192.168.1.110.68: BOOTP/DHCP, Reply, length 300
02:00:00:00:10:40 > ff:ff:ff:ff:ff:ff, ethertype IPv4 (0x0800), length 342: 0.0.0.0.68 > 255.255.255.255.67: BOOTP/DHCP, Request from 02:00:00:00:10:40, length 300
02:00:00:00:10:30 > 02:00:00:00:10:40, ethertype IPv4 (0x0800), length 342: 192.168.1.1.67 > 192.168.1.110.68: BOOTP/DHCP, Reply, length 300
02:00:00:00:10:01 > 02:00:00:00:10:40, ethertype IPv4 (0x0800), length 351: 192.168.10.1.67 > 192.168.10.110.68: BOOTP/DHCP, Reply, length 309
```

The box with the card `...10:30` has answered at once. The real server, `...10:01`, comes last, because it checks the address first. It is too late.

This time it is an accident. With the same trick, an attacker makes their own machine everybody's router and name server, and reads along. So treat it as a security incident until you know better.

**First aid: find the box and cut it off.** The phone knows its "router", so it knows its card. And the switch knows behind which port each card lives:

```text
phone$ ping -c 1 192.168.1.1 > /dev/null; ip neigh show 192.168.1.1
192.168.1.1 dev eth0 lladdr 02:00:00:00:10:30 DELAY
sw1$ bridge fdb show | grep 02:00:00:00:10:30
02:00:00:00:10:30 dev desk master br0
sw1$ ip link set desk down
```

The port is called `desk` here. In a building, it is a number, and the label at the patch panel says which room. Everyone who has caught a wrong address keeps it until the lease is over. So tell them to turn their Wi-Fi or cable off and on:

```text
phone$ dhclient -x; ip address flush dev eth0; dhclient -4 -v -lf /tmp/guest6 eth0
DHCPDISCOVER on eth0 to 255.255.255.255 port 67 interval 3 (xid=0xbbbced28)
DHCPOFFER of 192.168.10.110 from 192.168.10.1
DHCPREQUEST for 192.168.10.110 on eth0 to 255.255.255.255 port 67 (xid=0x28edbcbb)
DHCPACK of 192.168.10.110 from 192.168.10.1 (xid=0xbbbced28)
bound to 192.168.10.110 -- renewal in 1673 seconds.
phone$ ip route
default via 192.168.10.1 dev eth0
192.168.10.0/24 dev eth0 proto kernel scope link src 192.168.10.110
```

**Block it for good.** Answers to DHCP clients always go to port 68. Only one port of the switch may send such packets, the one that leads to the real server. (The rule doesn't ask for the port where they come *from*, because an attacker can choose that one freely.) On a switch that you buy, this is called DHCP snooping, and is a few lines in its settings. The lab's switch is a Linux bridge, and can do it with one rule:

```text
sw1$ nft add table bridge snooping
sw1$ nft add chain bridge snooping forward '{ type filter hook forward priority 0; }'
sw1$ nft add rule bridge snooping forward iifname != gw udp dport 68 counter drop
sw1$ ip link set desk up
```

**Prove it.** The box is plugged in again and still answers. A new guest:

```text
phone$ dhclient -x; ip address flush dev eth0; dhclient -4 -v -lf /tmp/guest7 eth0
DHCPDISCOVER on eth0 to 255.255.255.255 port 67 interval 3 (xid=0x578b110f)
DHCPOFFER of 192.168.10.110 from 192.168.10.1
DHCPREQUEST for 192.168.10.110 on eth0 to 255.255.255.255 port 67 (xid=0xf118b57)
DHCPACK of 192.168.10.110 from 192.168.10.1 (xid=0x578b110f)
bound to 192.168.10.110 -- renewal in 1612 seconds.
sw1$ nft list table bridge snooping
table bridge snooping {
	chain forward {
		type filter hook forward priority 0; policy accept;
		iifname != "gw" udp dport 68 counter packets 2 bytes 656 drop
	}
}
```

The phone is right, and the counter says that two answers have been thrown away. The desk itself can work as before: only this one kind of packet is forbidden to it.

**The cause** is not the box. It is that a socket in the wall lets anybody join. Sockets that nobody uses should be switched off, guests belong in a [VLAN](/networking/link/vlans-and-bonding/) of their own, and larger offices ask every device who it is before the port opens ([802.1X](/networking/services/who-may-plug-in/)). Then clean up with `sudo ./netlab.sh fix`, typed in your own window. It ends the lab's box, too. (Ctrl+C does nothing there. A `dnsmasq` that was started with `--keep-in-foreground` ignores it.)

### One server for two networks

Step 6 in the lab. The extra `vlans` has a switch with two VLANs and a router between them, and all addresses are typed in. Give this small company DHCP. pc1, in VLAN 10, becomes the server. Its settings have one pool for each VLAN:

```text
$ sudo ./netlab.sh extra vlans
pc1$ rm -f /tmp/pc1.log /tmp/pc1.leases /tmp/relay.log
pc1$ dnsmasq --conf-file=/dev/null --port=0 --interface=eth0 --bind-interfaces \
    --no-ping --dhcp-leasefile=/tmp/pc1.leases --pid-file=/tmp/pc1.pid \
    --log-dhcp --log-facility=/tmp/pc1.log \
    --dhcp-range=set:ten,10.0.10.100,10.0.10.150,255.255.255.0,1h \
    --dhcp-option=tag:ten,option:router,10.0.10.1 \
    --dhcp-range=set:twenty,10.0.20.100,10.0.20.150,255.255.255.0,1h \
    --dhcp-option=tag:twenty,option:router,10.0.20.1
```

`set:ten` gives everybody from the first pool a label, and `tag:ten` says that an option is only for those with this label. So each VLAN hears of its own router. If you leave the two option lines out, dnsmasq names *itself* as the router. pc1 passes nothing on, and pc3 would have a good address and no way out. (The first line removes the files of an earlier try. The server refuses to start if it can't write its diary.)

pc3 is in the same VLAN as the server. It forgets its typed-in address and asks:

```text
pc3$ ip address flush dev eth0
pc3$ timeout 25 dhclient -4 -v -1 -lf /tmp/pc3 eth0
DHCPDISCOVER on eth0 to 255.255.255.255 port 67 interval 3 (xid=0x9aa3755)
DHCPOFFER of 10.0.10.112 from 10.0.10.11
DHCPREQUEST for 10.0.10.112 on eth0 to 255.255.255.255 port 67 (xid=0x5537aa09)
DHCPACK of 10.0.10.112 from 10.0.10.11 (xid=0x9aa3755)
bound to 10.0.10.112 -- renewal in 1531 seconds.
pc3$ ip route
default via 10.0.10.1 dev eth0
10.0.10.0/24 dev eth0 proto kernel scope link src 10.0.10.112
```

pc2 is in VLAN 20:

```text
pc2$ ip address flush dev eth0
pc2$ timeout 12 dhclient -4 -v -1 -lf /tmp/pc2 eth0
DHCPDISCOVER on eth0 to 255.255.255.255 port 67 interval 3 (xid=0x67dc8f71)
DHCPDISCOVER on eth0 to 255.255.255.255 port 67 interval 7 (xid=0x67dc8f71)
DHCPDISCOVER on eth0 to 255.255.255.255 port 67 interval 21 (xid=0x67dc8f71)
```

**Find it.** How far do the questions get? Let pc2 ask once more, and record on the router's card for VLAN 20 and on the server, both at the same time:

```text
rtr$ tcpdump -t -n -i eth0.20 udp port 67 or udp port 68
IP 0.0.0.0.68 > 255.255.255.255.67: BOOTP/DHCP, Request from 02:00:00:00:00:12, length 300
IP 0.0.0.0.68 > 255.255.255.255.67: BOOTP/DHCP, Request from 02:00:00:00:00:12, length 300
IP 0.0.0.0.68 > 255.255.255.255.67: BOOTP/DHCP, Request from 02:00:00:00:00:12, length 300
pc1$ tcpdump -t -n -i eth0 udp port 67 or udp port 68
```

The router hears the shouting, and the server hears nothing. A router does not pass on a shout. **Repair it:** the router runs a relay. dnsmasq can be one. The two addresses are the router's own one in VLAN 20, and the server's:

```text
rtr$ dnsmasq --conf-file=/dev/null --port=0 --pid-file=/tmp/relay.pid \
    --log-facility=/tmp/relay.log --dhcp-relay=10.0.20.1,10.0.10.11
pc2$ timeout 25 dhclient -4 -v -1 -lf /tmp/pc2 eth0
DHCPDISCOVER on eth0 to 255.255.255.255 port 67 interval 3 (xid=0xa808344b)
DHCPOFFER of 10.0.20.111 from 10.0.20.1
DHCPREQUEST for 10.0.20.111 on eth0 to 255.255.255.255 port 67 (xid=0x4b3408a8)
DHCPACK of 10.0.20.111 from 10.0.20.1 (xid=0xa808344b)
bound to 10.0.20.111 -- renewal in 1488 seconds.
pc2$ ip -4 -br address show dev eth0; ip route
eth0@if26        UP             10.0.20.111/24
default via 10.0.20.1 dev eth0
10.0.20.0/24 dev eth0 proto kernel scope link src 10.0.20.111
```

An address from the *second* pool, and the right router. How did the server know? This is what the relay sent it. (To see it yourself, start this recording in a second window, and then let pc2 ask once more.)

```text
rtr$ tcpdump -t -v -n -i eth0.10 -c 1 udp port 67
IP (tos 0xc0, ttl 64, id 55141, offset 0, flags [none], proto UDP (17), length 328)
    10.0.20.1.67 > 10.0.10.11.67: BOOTP/DHCP, Request from 02:00:00:00:00:12, length 300, hops 1, xid 0xa808344b, Flags [none]
      Gateway-IP 10.0.20.1
      Client-Ethernet-Address 02:00:00:00:00:12
...
```

The shout has become an ordinary packet from 10.0.20.1 to 10.0.10.11, which every router can pass on. And `Gateway-IP 10.0.20.1` was filled in by the relay. The server looks for the pool that this address belongs to, and sends its answer back to it. **So a new VLAN needs three things: a relay on its router, a pool on the server, and the address of its router as an option of this pool.** If the relay is there and the pool is missing, the questions arrive, and the server's diary says `no address range available for DHCP request via 10.0.20.1`.

`sudo ./netlab.sh fix` ends both programs and removes the extra network.

### Find it yourself

Build the lab with `fix`. Save this as `hide-dhcp.sh`, next to `netlab.sh`. It breaks one of six things and does not tell you which:

```bash
lab="sudo ./netlab.sh"
run="$lab run"
conf=/run/netlab/dnsmasq.conf
case $((RANDOM % 6)) in
  0) $run gw sed -i 's/router,192.168.10.1$/router,192.168.10.11/' $conf
     $lab restart dnsmasq ;;
  1) $run gw sed -i 's/dns-server,192.168.10.1$/dns-server,192.168.10.5/' $conf
     $lab restart dnsmasq ;;
  2) $lab stop dnsmasq
     $run gw sed -i 's/192.168.10.150/192.168.10.100/' $conf
     $run gw sh -c 'echo "$(($(date +%s) + 3600)) 02:00:00:00:10:99 192.168.10.100 guest *" > /run/netlab/leases'
     $lab start dnsmasq ;;
  3) $lab stop dnsmasq ;;
  4) $run gw nft 'add table inet door
       add chain inet door in { type filter hook input priority 0; }
       add rule inet door in udp dport 67 drop' ;;
  5) $run desk ip address add 192.168.1.1/24 dev eth0
     $run desk dnsmasq --conf-file=/dev/null --port=0 --interface=eth0 \
       --bind-interfaces --no-ping --dhcp-range=192.168.1.100,192.168.1.150,1h \
       --dhcp-leasefile=/tmp/box --pid-file=/tmp/box.pid ;;
esac > /dev/null 2>&1
```

Run it with `bash hide-dhcp.sh`. Then a new guest arrives and tries to open a page:

```bash
ip link set eth0 up; dhclient -x; ip address flush dev eth0; rm -f /tmp/g
timeout 25 dhclient -4 -v -1 -lf /tmp/g eth0
ip route; cat /etc/resolv.conf; curl -4 -sS -m 8 http://web.harbor.example/
```

Type these three lines on the phone, before the repair and after it. You know from this page what the right answers are. (`check` can say that all is well while the fault is there, because it does not ask the phone. Here, the phone is the test.) One more thing that you will need: `tcpdump` on a machine sees a packet *before* that machine's own firewall does.

<details class="solution" markdown="1">
<summary>How to tell the six apart</summary>

**The phone gets an address, and the page does not open.** Compare the four things that it was given, the address, the router, the name server and the page:

| What is wrong | So | The repair |
| --- | --- | --- |
| The address is 192.168.1.110, and the router is 192.168.1.1 | A foreign server was faster. Ping 192.168.1.1, and then `ip neigh` on the phone shows its card, `...10:30`, the desk | Cut it off, as above. In the lab: `kill $(cat /tmp/box.pid)` on desk. Then ask again |
| `default via 192.168.10.11`, and curl says `Failed to connect` | The name works, because the name server is a neighbour. The way out does not. gw is 192.168.10.1 | On gw, correct the line `dhcp-option=option:router` and restart dnsmasq. Then every device must ask again |
| `nameserver 192.168.10.5`, and curl says `Resolving timed out` | A ping to 192.0.2.80 works, so the way is fine. Nobody has the address 192.168.10.5 | The same with the line `option:dns-server` |

**The phone gets nothing.** Then go to gw and ask three questions, in this order:

| The question | The answer | So, and the repair |
| --- | --- | --- |
| Does anybody listen? `ss -ulnp "sport = :67"` | Nobody | `start dnsmasq` |
| Do the questions arrive, on the card? `tcpdump -t -n -i eth0 port 67` | Yes, all of them | It is not the cable |
| And in the program? `grep DISCOVER /run/netlab/dnsmasq.log` | `no address available` | The pool is full. It has one address, and `leases` shows who has it. Make it larger again: `192.168.10.100,192.168.10.150` |
| The same | Not a single line | Between the card and the program is only the firewall. `nft list ruleset` on gw: a rule for port 67. `nft delete table inet door` |

The last one is worth remembering. **tcpdump sees a packet before the firewall does.** So "tcpdump shows it, and the program does not" always means that this machine itself has thrown it away.

</details>

### On your own machine

Run `sudo tcpdump -n -v 'port 67 or port 68'`, turn the Wi-Fi off and on again, and read.

## Build it by hand

You will build a server with a small pool, devices that borrow from it, and then the two classic accidents: the pool runs out, and a second server appears. It is about 80 lines.

### Build 1: One kind of message for everything

```python
from dataclasses import dataclass


@dataclass
class Message:
    kind: str                       # DISCOVER, OFFER, REQUEST, ACK or NAK
    card: str                       # hardware address of the device
    number: int                     # so that a device knows the answers to its own questions
    address: str = ""
    server: str = ""
    router: str = ""
    seconds: int = 0
    came_through: str = ""          # filled in by a relay in another network
```

### Build 2: Which address?

```python
class Server:
    def __init__(self, me: str, router: str, pool: list[str], seconds: int = 3600) -> None:
        self.me, self.router, self.pool, self.seconds = me, router, pool, seconds
        self.leases: dict[str, tuple[str, int]] = {}             # card -> (address, valid until)
        self.fixed: dict[str, str] = {}                          # card -> its reserved address

    def choose(self, card: str, now: int) -> str | None:
        if card in self.fixed:
            return self.fixed[card]
        if card in self.leases:                                  # the same one as last time
            return self.leases[card][0]
        taken = {a for a, _ in self.leases.values()} | set(self.fixed.values())
        for a in self.pool:
            if a not in taken:
                return a
        for old, (a, until) in self.leases.items():              # nothing new left: reuse an expired one
            if until < now and a not in self.fixed.values():
                del self.leases[old]
                return a
        return None
```

The order says a lot about how real servers behave: a reservation first, then the old address, then one never used, and only as the last resort one that has expired. So devices keep their address for as long as possible.

### Build 3: Answer

```python
    def handle(self, m: Message, now: int) -> Message | None:
        if m.kind == "DISCOVER":
            a = self.choose(m.card, now)
            if a and m.card not in self.leases:
                self.leases[m.card] = (a, now + 30)              # set aside until the REQUEST comes
            return a and Message("OFFER", m.card, m.number, a, self.me, self.router, self.seconds)
        if m.kind == "REQUEST":
            if m.server and m.server != self.me:                 # the device has chosen somebody else
                return None
            if self.choose(m.card, now) != m.address:
                return Message("NAK", m.card, m.number, m.address, self.me)
            self.leases[m.card] = (m.address, now + self.seconds)
            return Message("ACK", m.card, m.number, m.address, self.me, self.router, self.seconds)
        return None
```

This is one more method of `Server`, so it is indented. An offered address is set aside for 30 seconds. Otherwise two devices that ask at the same moment would be offered the same one. A **NAK** says: "No, not this address." A laptop gets one when it wakes up in another network and asks for the address from the last one.

### Build 4: The device

```python
class Device:
    def __init__(self, card: str) -> None:
        self.card, self.address, self.router, self.until, self.count = card, "", "", 0, 0

    def join(self, servers: list[Server], now: int) -> None:
        self.count += 1
        offers = [o for s in servers if (o := s.handle(Message("DISCOVER", self.card, self.count), now))]
        if not offers:
            self.address, self.router = "169.254.7.7", ""        # nobody answers: make one up
            return
        first = offers[0]                                        # the first one wins
        for s in servers:
            self.take(s.handle(Message("REQUEST", self.card, self.count, first.address, first.server), now), now)

    def take(self, m: Message | None, now: int) -> None:
        if m and m.kind == "ACK":
            self.address, self.router, self.until = m.address, m.router, now + m.seconds

    def renew(self, server: Server | None, now: int) -> str:
        """Half of the time is over: ask quietly for more."""
        if server:
            answer = server.handle(Message("REQUEST", self.card, self.count, self.address), now)
            if answer.kind == "NAK":
                return "refused: start again with DISCOVER"
            self.take(answer, now)
            return f"extended until {self.until}"
        return "no answer, but still valid" if now < self.until else "expired: I must give it back"
```

### Build 5: Use it

```python
office = Server("192.168.10.1", "192.168.10.1", [f"192.168.10.{n}" for n in range(100, 103)])
office.fixed["printer"] = "192.168.10.9"

phone = Device("phone")
phone.join([office], now=0)
print("phone:  ", phone.address, "router", phone.router, "until", phone.until)
printer = Device("printer")
printer.join([office], now=0)
print("printer:", printer.address, "(always the same)")

print("\nhalf an hour later:", phone.renew(office, 1800))
print("the server is off:  ", phone.renew(None, 3600))
print("and still off:      ", phone.renew(None, 6000))

print("\nthree more guests, and only three addresses in all")
for t, name in ((1800, "guest1"), (1800, "guest2"), (1800, "guest3"), (9000, "guest3")):
    d = Device(name)
    d.join([office], now=t)
    print(f"  t={t}: {name} gets {d.address}")

print("\nsomeone plugs in a second server")
rogue = Server("192.168.10.77", "192.168.10.77", ["192.168.10.200"])
victim = Device("laptop")
victim.join([rogue, office], now=9000)
print("  laptop:", victim.address, "and sends everything to", victim.router)
```

Put the five pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 5 inside `if __name__ == "__main__":`.

### Check it

```text
phone:   192.168.10.100 router 192.168.10.1 until 3600
printer: 192.168.10.9 (always the same)

half an hour later: extended until 5400
the server is off:   no answer, but still valid
and still off:       expired: I must give it back

three more guests, and only three addresses in all
  t=1800: guest1 gets 192.168.10.101
  t=1800: guest2 gets 192.168.10.102
  t=1800: guest3 gets 169.254.7.7
  t=9000: guest3 gets 192.168.10.100

someone plugs in a second server
  laptop: 192.168.10.200 and sends everything to 192.168.10.77
```

- When the server is off at 3600, nobody notices. At 6000 the phone has to give its address back.
- `guest3` finds the pool empty, and two hours later it gets the phone's old address.
- The last laptop has a perfectly good address, and sends all of its traffic to a stranger.
- **Break it on purpose:** put `office` before `rogue` in the list. Now the laptop is lucky: it gets 192.168.10.101, whose old lease has run out, and the right router. In a real network, this order is a matter of milliseconds, so *some* machines have trouble and others do not.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Write the relay: a function that takes a DISCOVER from another network, writes its own address into `came_through`, and hands it to the server. The server chooses the pool by it. (Behind the relay 192.168.40.1, a device gets an address that begins with 192.168.40, and this relay as its router. Behind a relay for which the server has no pool, it gets nothing and ends with 169.254. That is the fault "it works in all VLANs except the new one".)
2. Give the server a list of addresses to leave out, and let it ping an address before it offers it. (If somebody has typed in 192.168.10.101 by hand, the server reports it and offers the next one.)
3. How large must the pool be for a café with 40 seats, if guests stay for an hour and the lease is 24 hours? Try it, and then try a lease of one hour. (On a day of twelve hours, 480 addresses are lent at the same time, although never more than 40 guests are there. A usual pool has about 250, and is empty after six hours. With a lease of one hour, 80 are enough. Why not 40? At half time, every device extends its lease. So an address stays lent for another half an hour when its guest has gone.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".


class CentralServer:
    """1. One server with a pool for each network. A relay writes its own
    address into the question, and that says which network it came from."""

    def __init__(self, pools: dict[str, Server]) -> None:
        self.pools = pools                      # "192.168.40." -> Server

    def handle(self, m: Message, now: int) -> Message | None:
        for start, server in self.pools.items():
            if m.came_through.startswith(start):
                return server.handle(m, now)
        return None                             # no pool for this network


class Relay:
    """Stands in the other network. To the devices there, it looks like
    a server."""

    def __init__(self, me: str, server: CentralServer) -> None:
        self.me, self.server = me, server

    def handle(self, m: Message, now: int) -> Message | None:
        m.came_through = self.me
        return self.server.handle(m, now)


class CarefulServer(Server):
    """2. Leaves out some addresses, and pings before it offers one."""

    def __init__(self, *args, leave_out=(), ping=lambda a: False) -> None:
        super().__init__(*args)
        self.pool = [a for a in self.pool if a not in leave_out]
        self.ping = ping

    def choose(self, card: str, now: int) -> str | None:
        known = card in self.fixed or card in self.leases
        a = super().choose(card, now)
        while a and not known and self.ping(a):
            print(f"  {a} answers a ping, although I never gave it out")
            self.pool.remove(a)
            a = super().choose(card, now)
        return a


def cafe(lease: int, hours: int = 12, seats: int = 40) -> int:
    """3. Every hour, 40 new guests, who stay for an hour and ask for more
    at half of the lease. How many addresses are lent at once?"""
    pool = [f"10.0.{n // 250}.{n % 250 + 1}" for n in range(2000)]
    server = Server("10.0.9.1", "10.0.9.1", pool, lease)
    most = 0
    for hour in range(hours):
        now = hour * 3600
        for seat in range(seats):
            guest = Device(f"guest-{hour}-{seat}")
            guest.join([server], now + seat)
            for later in range(lease // 2, 3600, lease // 2):  # still there
                guest.renew(server, now + seat + later)
        lent = sum(until > now + seats for _, until in server.leases.values())
        most = max(most, lent)
    return most


print("1. two networks, one server")
central = CentralServer({
    "192.168.10.": Server("10.1.1.1", "192.168.10.1", ["192.168.10.100"]),
    "192.168.40.": Server("10.1.1.1", "192.168.40.1", ["192.168.40.100"]),
})
for gateway in ("192.168.10.1", "192.168.40.1", "192.168.50.1"):
    d = Device("someone")
    d.join([Relay(gateway, central)], now=0)
    print(f"  through {gateway}: {d.address} {d.router}")

print("2. somebody has typed in 192.168.10.101")
s = CarefulServer("192.168.10.1", "192.168.10.1",
                  [f"192.168.10.{n}" for n in range(100, 104)],
                  leave_out=["192.168.10.100"],
                  ping=lambda a: a == "192.168.10.101")
d = Device("new")
d.join([s], now=0)
print("  new gets", d.address)

print("3. addresses lent at once, with a lease of 24 hours:", cafe(24 * 3600))
print("   with a lease of one hour:", cafe(3600))
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
device:
  broadcast DISCOVER from 0.0.0.0
  take the first OFFER; broadcast REQUEST for it, naming the server
  on ACK: use it. If nothing comes at all: make up 169.254.x.y
  at 1/2 of the time: ask that server for more
  at 7/8 of the time: ask everybody
  at the end: stop using the address

server:
  on DISCOVER: reservation, else the old address, else a free one, else an expired one; OFFER
  on REQUEST for me: write it down with its end; ACK, or NAK if it is not possible
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass


@dataclass
class Message:
    kind: str                       # DISCOVER, OFFER, REQUEST, ACK or NAK
    card: str                       # hardware address of the device
    number: int                     # so that a device knows the answers to its own questions
    address: str = ""
    server: str = ""
    router: str = ""
    seconds: int = 0
    came_through: str = ""          # filled in by a relay in another network


class Server:
    def __init__(self, me: str, router: str, pool: list[str], seconds: int = 3600) -> None:
        self.me, self.router, self.pool, self.seconds = me, router, pool, seconds
        self.leases: dict[str, tuple[str, int]] = {}             # card -> (address, valid until)
        self.fixed: dict[str, str] = {}                          # card -> its reserved address

    def choose(self, card: str, now: int) -> str | None:
        if card in self.fixed:
            return self.fixed[card]
        if card in self.leases:                                  # the same one as last time
            return self.leases[card][0]
        taken = {a for a, _ in self.leases.values()} | set(self.fixed.values())
        for a in self.pool:
            if a not in taken:
                return a
        for old, (a, until) in self.leases.items():              # nothing new left: reuse an expired one
            if until < now and a not in self.fixed.values():
                del self.leases[old]
                return a
        return None

    def handle(self, m: Message, now: int) -> Message | None:
        if m.kind == "DISCOVER":
            a = self.choose(m.card, now)
            if a and m.card not in self.leases:
                self.leases[m.card] = (a, now + 30)              # set aside until the REQUEST comes
            return a and Message("OFFER", m.card, m.number, a, self.me, self.router, self.seconds)
        if m.kind == "REQUEST":
            if m.server and m.server != self.me:                 # the device has chosen somebody else
                return None
            if self.choose(m.card, now) != m.address:
                return Message("NAK", m.card, m.number, m.address, self.me)
            self.leases[m.card] = (m.address, now + self.seconds)
            return Message("ACK", m.card, m.number, m.address, self.me, self.router, self.seconds)
        return None


class Device:
    def __init__(self, card: str) -> None:
        self.card, self.address, self.router, self.until, self.count = card, "", "", 0, 0

    def join(self, servers: list[Server], now: int) -> None:
        self.count += 1
        offers = [o for s in servers if (o := s.handle(Message("DISCOVER", self.card, self.count), now))]
        if not offers:
            self.address, self.router = "169.254.7.7", ""        # nobody answers: make one up
            return
        first = offers[0]                                        # the first one wins
        for s in servers:
            self.take(s.handle(Message("REQUEST", self.card, self.count, first.address, first.server), now), now)

    def take(self, m: Message | None, now: int) -> None:
        if m and m.kind == "ACK":
            self.address, self.router, self.until = m.address, m.router, now + m.seconds

    def renew(self, server: Server | None, now: int) -> str:
        """Half of the time is over: ask quietly for more."""
        if server:
            answer = server.handle(Message("REQUEST", self.card, self.count, self.address), now)
            if answer.kind == "NAK":
                return "refused: start again with DISCOVER"
            self.take(answer, now)
            return f"extended until {self.until}"
        return "no answer, but still valid" if now < self.until else "expired: I must give it back"


if __name__ == "__main__":
    office = Server("192.168.10.1", "192.168.10.1", [f"192.168.10.{n}" for n in range(100, 103)])
    office.fixed["printer"] = "192.168.10.9"

    phone = Device("phone")
    phone.join([office], now=0)
    print("phone:  ", phone.address, "router", phone.router, "until", phone.until)
    printer = Device("printer")
    printer.join([office], now=0)
    print("printer:", printer.address, "(always the same)")

    print("\nhalf an hour later:", phone.renew(office, 1800))
    print("the server is off:  ", phone.renew(None, 3600))
    print("and still off:      ", phone.renew(None, 6000))

    print("\nthree more guests, and only three addresses in all")
    for t, name in ((1800, "guest1"), (1800, "guest2"), (1800, "guest3"), (9000, "guest3")):
        d = Device(name)
        d.join([office], now=t)
        print(f"  t={t}: {name} gets {d.address}")

    print("\nsomeone plugs in a second server")
    rogue = Server("192.168.10.77", "192.168.10.77", ["192.168.10.200"])
    victim = Device("laptop")
    victim.join([rogue, office], now=9000)
    print("  laptop:", victim.address, "and sends everything to", victim.router)
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check, and the repair |
| --- | --- | --- |
| An address that begins with 169.254, or none | No answer from any server | `ss -ulnp 'sport = :67'` on the server: does it run? Then `tcpdump` on port 67 there: do questions arrive? If not, look at cable, VLAN and relay |
| Old devices work, and new ones get nothing | The pool is empty, or the server is down | The server's diary: `no address available`. Make the pool larger or the lease shorter, and restart it |
| It fails in one VLAN only | No relay there | `tcpdump` on the server: do the questions arrive? Set up the relay on that network's router: `ip helper-address 192.168.20.5` on Cisco, `dhcp-relay=192.168.40.1,192.168.20.5` in dnsmasq (its own address there, then the server's) |
| An address from a completely different range | A second server | `ip route` names the foreign router, `ip neigh` its card, and the switch its port. Cut it off, then allow answers from one port only |
| "Address already in use" | Somebody typed in an address from the pool | [ARP](/networking/link/arp/): two cards for one address. Give that device a reservation, or an address outside of the pool |
| Address is fine, and no name works | Wrong name server in the options | `resolvectl status`, or `scutil --dns` on macOS. Correct `dhcp-option=option:dns-server` on the server, and let the device ask again |
| A change on the server has no effect | The device still has its old lease | It asks again at half of the time. `sudo networkctl renew eth0` on a Linux server, `sudo nmcli connection up NAME` with NetworkManager, `ipconfig /renew` on Windows, or plug it out and in |

## Check yourself

<details class="check">
<summary>Someone calls: "The internet doesn't work." You ask for the address, and they read out 169.254.12.7. What do you know, and what don't you?</summary>
<p>The machine asked for an address and nobody answered. You do not know why. It may be the cable, the socket's VLAN, the relay or the server. Ask whether the colleague at the next desk has the same problem. If yes, it is the network or the server.</p>
</details>

<details class="check">
<summary>The DHCP server failed at 9 o'clock. Leases last 8 hours. When do people start to complain?</summary>
<p>New devices at once. The others keep their address until the lease ends, so between 1 p.m. (those who were just about to renew when it failed) and 5 p.m.</p>
</details>

<details class="check">
<summary>Why is the REQUEST sent to everybody, although the device already knows which server it wants?</summary>
<p>So that the other servers hear it. They had set an address aside, and now know that they can offer it to somebody else. The device also has no confirmed address yet with which it could hold an ordinary conversation.</p>
</details>

<details class="check">
<summary>You want to move the name server to a new address on Sunday. Leases last 7 days. What do you do, and when?</summary>
<p>At least a week before, shorten the lease to an hour, say. By Sunday, all devices have the short one. Then change the name server in DHCP, and within an hour everyone has it. Leave the old one running for a while. Afterwards, lengthen the lease again.</p>
</details>
