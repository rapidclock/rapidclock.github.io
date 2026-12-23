---
title: "The Practice Network"
description: Build a small office, two internet providers and a data centre inside one Linux machine with a single command. Every command in this track can be run there, and it can break itself in 18 ways for you to find.
kind: guide
level: Beginner
time: 15 min
prereqs:
  - /networking/foundations/layers/
next:
  - /networking/link/cables-and-cards/
---

## Why it matters

You cannot learn to find faults by reading about them. You need a network that you may break. Your home network is a poor choice: other people use it, you can see only one of its machines, and you cannot look inside your provider's routers.

So this track comes with its own. One script builds nine machines and three switches inside a single Linux computer. You can log in to each of them, watch any cable, and break anything. **Nearly all the output on these pages was recorded there**, so you can run the same command and compare.

## The mental model

### Step 1: A computer is its network

What makes two computers separate, as far as a network is concerned? Each has its own network cards, its own addresses, its own routing table and its own firewall. Nothing else matters to a packet.

Linux can give a program its own private set of exactly those things. The set is called a **network namespace**. A program inside one sees its own cards and addresses, and cannot see those of the machine around it. Containers are built from the same part.

Then you need cables. Linux has a **virtual Ethernet pair**, or veth: two network cards joined back to back, so that what goes in at one comes out at the other. Put one end in each namespace, and you have plugged two computers together.

The last piece is a switch. Linux has one built in, called a **bridge**.

That is all there is in the practice network: namespaces for machines, veth pairs for cables, bridges for switches. The code that handles your packets is the real Linux network code, the same as in a server.

### Step 2: The map

Learn this picture. The same machines appear on every page of the track.

```text
  OFFICE                                      INTERNET                  DATA CENTRE

  laptop .20 --+
  desk   .30 --+-- sw1 ----+
  phone  dhcp -+           | eth0 .1
      192.168.10.0/24      |
                           gw ------------ isp1 ------------ isp2 -- sw3 --+-- web .80
      192.168.20.0/24      |   .2       .1      .1        .2   .1          +-- dns .53
                           | eth1 .1                              192.0.2.0/24
  files  .5 ------ sw2 ----+  203.0.113.0/29    198.51.100.0/30
```

Read it from left to right. `.20` is short for 192.168.10.20: the network is written once, underneath, and each machine adds the last number.

- **laptop** is you. Most of your commands will run there.
- **desk** and **phone** are on the same network as the laptop. The phone is switched off until you turn it on.
- **files** is a file server on a second office network.
- **gw** is the office router. It is also the firewall, the DHCP server, and the machine that translates addresses.
- **isp1** and **isp2** are the routers of two internet providers.
- **web** and **dns** are in a data centre far away. The line between the providers has 9 ms of delay in each direction, as if it were 1,800 km long, and the office's line runs at 50 Mbit/s.

The addresses 192.0.2.x, 198.51.100.x and 203.0.113.x are set aside for examples, so nothing here can collide with a real machine.

### Step 3: Set it up

You need a Linux machine that you may use freely. The safest choice is a virtual machine, on every system.

**On a Mac, or on Windows,** [Multipass](https://documentation.ubuntu.com/multipass/latest/) makes one with a single command:

```bash
multipass launch 24.04 --name netlab --memory 2G --disk 10G
multipass shell netlab
```

**On Linux,** you can run it directly. It stays inside its own namespaces and `/run/netlab`. A virtual machine is still tidier.

Then, inside Linux (these names are for Ubuntu and Debian):

```bash
sudo apt update
sudo apt install -y iproute2 nftables openssl bind9 bind9-dnsutils dnsmasq nginx \
  openssh-server tcpdump traceroute mtr-tiny nmap iperf3 netcat-openbsd curl ethtool conntrack tshark
sudo systemctl disable --now nginx named dnsmasq 2>/dev/null

curl -O https://rapidclock.github.io/assets/labs/netlab.sh
chmod +x netlab.sh
sudo ./netlab.sh up
```

The `systemctl` line stops the copies of the web and name servers that the packages start by themselves. The practice network starts its own.

Read a script before you run it with `sudo`. This one is about 450 lines, and by the end of the track you will understand all of them.

### Step 4: Run a command on a machine

`run` takes a machine and a command:

```text
laptop$ sudo ./netlab.sh run laptop ping -c 3 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.
64 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=34.5 ms
64 bytes from 192.0.2.80: icmp_seq=2 ttl=61 time=25.1 ms
64 bytes from 192.0.2.80: icmp_seq=3 ttl=61 time=24.4 ms

--- 192.0.2.80 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2008ms
rtt min/avg/max/mdev = 24.384/28.005/34.512/4.610 ms
```

On the pages that follow, the prompt shows the machine and the rest is what you type. `laptop$ ip route` means `sudo ./netlab.sh run laptop ip route`. If you are going to stay for a while, open a shell there, and the prompt will look the same as on the page:

```bash
sudo ./netlab.sh shell laptop
```

Now look around. What cards does the laptop have, and what does it know about the world?

```text
laptop$ ip -br addr
lo               UNKNOWN        127.0.0.1/8 ::1/128
eth0@if46        UP             192.168.10.20/24 2001:db8:10::20/64 fe80::ff:fe00:1020/64
```

```text
laptop$ ip route
default via 192.168.10.1 dev eth0
192.168.10.0/24 dev eth0 proto kernel scope link src 192.168.10.20
```

`lo` is the machine talking to itself. `eth0` is its one cable. The routing table has two lines: everything on 192.168.10.x is on this cable, and everything else goes to 192.168.10.1. That is all the laptop knows, and it is enough to reach the whole network.

Compare the router. It has three cables, and a line for each:

```text
gw$ ip -br addr
lo               UNKNOWN        127.0.0.1/8 ::1/128
eth0@if52        UP             192.168.10.1/24 2001:db8:10::1/64 fe80::ff:fe00:1001/64
eth1@if56        UP             192.168.20.1/24 2001:db8:20::1/64 fe80::ff:fe00:2001/64
eth2@if58        UP             203.0.113.2/29 2001:db8:ff::2/64 fe80::ff:fe00:7102/64
```

```text
gw$ ip route
default via 203.0.113.1 dev eth2
192.168.10.0/24 dev eth0 proto kernel scope link src 192.168.10.1
192.168.20.0/24 dev eth1 proto kernel scope link src 192.168.20.1
203.0.113.0/29 dev eth2 proto kernel scope link src 203.0.113.2
```

### Step 5: Watch a cable

This is what no home network lets you do. Open two terminals. In the first, watch the cable that leaves the office:

```bash
sudo ./netlab.sh run gw tcpdump -n -i eth2 icmp
```

In the second, ping from the laptop. You see each packet pass through a machine in the middle. Do the same on `isp2` and on `web`. When you wonder where a packet stops, this is how to find out: **watch one cable after another until it is no longer there.**

### Step 6: Break it

`break` causes one fault at random and does not say which:

```bash
sudo ./netlab.sh break
sudo ./netlab.sh reveal     # when you think you know
sudo ./netlab.sh fix        # put everything back
```

One warning. The lab speaks IPv4 **and** IPv6, like most networks today, and many of the faults hit only one of the two. Programs then switch to the other one and say nothing. So test both: `curl -4` and `curl -6`, `ping -4` and `ping -6`.

Do not start with this. The [diagnosis pages](/networking/diagnosis/) say when. Until then, you can cause a fault by name, as many pages will ask you to: `break mtu`, `break stale-arp`. `faults` lists all 18.

`fix` takes the whole network down and builds it again. It takes a few seconds, and it repairs anything that you did yourself, so you do not have to be careful.

## Mistakes that bite

- **Running a command in the wrong place.** `ip addr` without `run laptop` shows the machine around the lab. If you see addresses that are not on the map, that is why.
- **Expecting the same milliseconds.** Your computer is not the one that recorded these pages. The recordings come from a slow emulated machine, which adds a millisecond or two and sometimes more. Expect about 24 ms to web, and compare the shape, not the last digit.
- **Forgetting that the names need the lab.** `web.harbor.example` exists only in there. Your browser will not find it.
- **A `break` that is still active.** If nothing works any more, run `reveal`, and then `fix`.
- **Thinking that all is lost after a restart.** The network lives in memory. After a reboot, run `up` again.

## Check yourself

<details class="check">
<summary>The laptop's routing table does not mention 192.0.2.80. How can it reach web?</summary>
<p>The line <code>default via 192.168.10.1</code> covers every address that no other line covers. The laptop gives the packet to gw and has no idea what happens next. gw does the same with isp1.</p>
</details>

<details class="check">
<summary>You want to know whether a packet from the laptop reaches the second provider. Which command, and on which machine?</summary>
<p>Run <code>tcpdump -n -i eth0 icmp</code> on isp2 (its eth0 is the cable to isp1) while you ping from the laptop. If the packets appear, everything up to there works. Remember that they will come from 203.0.113.2, because gw translates addresses.</p>
</details>

<details class="check">
<summary>Two namespaces on one computer both have a card called eth0. Why is that not a conflict?</summary>
<p>Each namespace has its own list of cards, its own addresses and its own routes. The names only have to be unique inside one. To the packets, these are two separate computers.</p>
</details>
