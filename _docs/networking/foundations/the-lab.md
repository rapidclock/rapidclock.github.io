---
title: "The Practice Network"
description: Build a small office, two internet providers and a data centre inside one Linux machine with a single command. Nearly every command in this track can be run there, it can break itself in 19 ways for you to find, and it tells you when your repair is complete.
kind: guide
level: Beginner
time: 25 min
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

Learn this picture. The same machines appear on nearly every page of the track.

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

Read it from left to right. `.20` is short for 192.168.10.20: the network is written once, underneath, and each machine adds the last number. The `/24`, `/29` and `/30` say how large each network is. [Addresses and Subnets](/networking/ip/addresses-and-subnets/) explains them. Until then, read them as part of the network's name.

- **laptop** is you. Most of your commands will run there.
- **desk** and **phone** are on the same network as the laptop. The phone is switched off until you turn it on.
- **files** is a file server on a second office network.
- **gw** is the office router. It is also the firewall, the DHCP server, and the machine that translates addresses.
- **isp1** and **isp2** are the routers of two internet providers.
- **web** and **dns** are in a data centre far away. The line between the providers has 9 ms of delay in each direction, as if it were 1,800 km long. The office's line runs at 50 Mbit/s and adds 2 ms in each direction. So a packet from the laptop to web and back is under way for 22 ms, and the machines add a little: expect about 24 ms.

The addresses 192.0.2.x, 198.51.100.x and 203.0.113.x are set aside for examples, so nothing here can collide with a real machine.

### Step 3: Set it up

You need a Linux machine that you may use freely. The safest choice is a virtual machine, on every system.

**On a Mac, or on Windows,** [Multipass](https://documentation.ubuntu.com/multipass/latest/) makes one with a single command:

```bash
multipass launch 24.04 --name netlab --memory 2G --disk 10G
multipass shell netlab
```

**On Linux,** you can run it directly. It stays inside its own namespaces, `/run/netlab` and `/etc/netns`, and `sudo ./netlab.sh down` removes all of it. A virtual machine is still tidier.

Then, inside Linux (these names are for Ubuntu and Debian):

```bash
sudo apt update
sudo apt install -y iproute2 nftables openssl bind9 bind9-dnsutils dnsmasq nginx \
  openssh-server tcpdump traceroute mtr-tiny nmap iperf3 netcat-openbsd curl ethtool \
  conntrack tshark iputils-ping iputils-arping iputils-tracepath isc-dhcp-client \
  net-tools socat sysstat iotop ndiff
sudo systemctl disable --now nginx named dnsmasq 2>/dev/null

curl -O https://rapidclock.github.io/assets/labs/netlab.sh
curl -O https://rapidclock.github.io/assets/labs/netguard.sh
chmod +x netlab.sh
sudo ./netlab.sh up
```

The installation stops twice, with a question over the whole screen: whether `iperf3` should start by itself, and whether people without `sudo` may record packets. Press Enter both times, which means No. It may also report that `dnsmasq` could not start. That does no harm: another name service already sits at port 53 of your computer.

The `systemctl` line stops the copies of the web and name servers that the packages start by themselves. The practice network starts its own.

The second file, `netguard.sh`, holds the scenes for the pages about security. You never start it yourself. It only has to lie beside the first one.

Read a script before you run it with `sudo`. By the end of the track you will understand every line of this one.

### Step 4: Run a command on a machine

`run` takes a machine and a command:

```text
$ sudo ./netlab.sh run laptop ping -c 3 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.
64 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=34.5 ms
64 bytes from 192.0.2.80: icmp_seq=2 ttl=61 time=25.1 ms
64 bytes from 192.0.2.80: icmp_seq=3 ttl=61 time=24.4 ms

--- 192.0.2.80 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2008ms
rtt min/avg/max/mdev = 24.384/28.005/34.512/4.610 ms
```

The first of the three took longer. Before it could leave, the laptop had to find out which card on its cable belongs to the router. [ARP](/networking/link/arp/) explains how. You will see a slow first answer in many recordings.

On the pages that follow, the prompt shows the machine and the rest is what you type. `laptop$ ip route` means `sudo ./netlab.sh run laptop ip route`. If you are going to stay for a while, open a shell there, and the prompt will look the same as on the page. `exit` brings you back:

```bash
sudo ./netlab.sh shell laptop
```

`run` is for one plain command. If a line contains `&&`, `|`, `>` or `$(...)`, your own shell cuts it into pieces first, and the second piece runs on **your** computer and not on the laptop. For such a line, open a shell on the machine, or hand over the whole line in quotation marks:

```text
$ sudo ./netlab.sh run laptop sh -c 'hostname && ip -br addr show eth0'
netlab
eth0@if291       UP             192.168.10.20/24 2001:db8:10::20/64 fe80::ff:fe00:1020/64
```

All machines of the lab share your computer's name, its files and its programs. Only the network is their own. That is why `hostname` says the same everywhere, and why a file that you write on one machine is there on all of them.

Later pages start programs that keep running, such as a small server. A `&` at the end of the line puts such a program into the background, and you can go on typing in the same shell. `jobs` lists what you have started there, and `kill %1` stops number 1:

```text
laptop$ python3 -m http.server 9000 > /tmp/log 2>&1 &
laptop$ jobs
[1]+  Running                 python3 -m http.server 9000 > /tmp/log 2>&1 &
laptop$ kill %1
```

`> /tmp/log 2>&1` sends everything that the program prints into a file, so that it does not write between your lines. If you forget what is running where, `sudo ./netlab.sh fix` stops every program on every machine of the lab, your open shells included.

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

This is what no home network lets you do. Open two terminals. (With Multipass, a new window is still on your own computer. Type `multipass shell netlab` in it first.) In the first, watch the cable that leaves the office. `-c 4` stops after four packets:

```bash
sudo ./netlab.sh run gw tcpdump -n -i eth2 -c 4 icmp
```

In the second, ping from the laptop: `sudo ./netlab.sh run laptop ping -c 2 192.0.2.80`. The first terminal shows each packet as it passes through a machine in the middle:

```text
gw$ tcpdump -n -i eth2 -c 4 icmp
04:37:40.529078 IP 203.0.113.2 > 192.0.2.80: ICMP echo request, id 51038, seq 1, length 64
04:37:40.551345 IP 192.0.2.80 > 203.0.113.2: ICMP echo reply, id 51038, seq 1, length 64
04:37:41.531848 IP 203.0.113.2 > 192.0.2.80: ICMP echo request, id 51038, seq 2, length 64
04:37:41.553335 IP 192.0.2.80 > 203.0.113.2: ICMP echo reply, id 51038, seq 2, length 64
```

The reply comes 22 ms after the request: the way to web and back. Notice the sender, too. It is 203.0.113.2 and not the laptop, because gw has put its own address on the packet. [NAT](/networking/ip/nat/) explains why.

Now go further along the way. Each machine has its own names for its cards, so look at the map, or ask `ip -br addr`, before you choose one. On `isp2` the cable from the first provider is `eth0`, and `web` has only `eth0`:

```text
isp2$ tcpdump -n -i eth0 -c 4 icmp
04:37:43.970597 IP 203.0.113.2 > 192.0.2.80: ICMP echo request, id 51046, seq 1, length 64
04:37:43.980405 IP 192.0.2.80 > 203.0.113.2: ICMP echo reply, id 51046, seq 1, length 64
04:37:44.973735 IP 203.0.113.2 > 192.0.2.80: ICMP echo request, id 51046, seq 2, length 64
04:37:44.983381 IP 192.0.2.80 > 203.0.113.2: ICMP echo reply, id 51046, seq 2, length 64
```

```text
web$ tcpdump -n -i eth0 -c 4 icmp
04:37:47.463028 IP 203.0.113.2 > 192.0.2.80: ICMP echo request, id 51054, seq 1, length 64
04:37:47.463550 IP 192.0.2.80 > 203.0.113.2: ICMP echo reply, id 51054, seq 1, length 64
04:37:48.465830 IP 203.0.113.2 > 192.0.2.80: ICMP echo request, id 51054, seq 2, length 64
04:37:48.466068 IP 192.0.2.80 > 203.0.113.2: ICMP echo reply, id 51054, seq 2, length 64
```

The gap between request and reply shrinks as you come closer to web: 22 ms at the office's door, 10 ms at the second provider, half a millisecond at web itself. The rest of the time was spent on the lines behind you.

Why 10 ms at isp2, when web is next door to it? The long line between the two providers is imitated: each end holds every packet that it sends for 9 ms before it goes out. The reply waits inside isp2, on its way out of `eth0`, and tcpdump sees it only when it leaves. On isp2's other card, `eth1`, the same reply comes back after half a millisecond. When you wonder where a packet stops, this is how to find out: **watch one cable after another until it is no longer there.**

### Step 6: Break it

`break` causes one fault at random and does not say which:

```bash
sudo ./netlab.sh break
sudo ./netlab.sh reveal     # when you think you know
sudo ./netlab.sh fix        # put everything back
```

One warning. The lab speaks IPv4 **and** IPv6, like most networks today, and many of the faults hit only one of the two. Programs then switch to the other one and say nothing. So test both: `curl -4` and `curl -6`, `ping -4` and `ping -6`.

Do not start with this. The [diagnosis pages](/networking/diagnosis/) say when. Until then, you can cause a fault by name, as many pages will ask you to: `break mtu`, `break stale-arp`. `faults` lists all 19.

`fix` takes the whole network down and builds it again. It takes up to half a minute, and it repairs anything that you did yourself, so you do not have to be careful. It also ends the shells that you have open on the machines. Open them again. Type `fix` in your own shell and not in one of these. In the shell of a machine it refuses, because it would end itself half way.

### Step 7: Repair it yourself, and prove it

`fix` is the way out when you are lost. It teaches nothing, because no real network has such a command. The real work has three parts: find the fault, repair it with your own hands, and **prove** that everything works again. The lab has a command for the proof. `check` plays the people in the office: it tries everything that they need, and says what fails. It does not say why. Give it half a minute, or more when many tests fail.

```text
$ sudo ./netlab.sh break gateway
The laptop's default gateway is 192.168.10.254, where nothing lives.
$ sudo ./netlab.sh check
From the laptop:
  works        the office router answers (192.168.10.1)
  NOT WORKING  the file server answers (192.168.20.5)
  NOT WORKING  the file server's SSH port is open
  works        the name web.harbor.example gives 192.0.2.80
  works        a name that no cache knows is answered
  NOT WORKING  the provider's name server answers the laptop directly
  NOT WORKING  the web server answers ping, IPv4
  works        the web server answers ping, IPv6
  NOT WORKING  a full-size packet of 1500 bytes gets through
  NOT WORKING  none of 100 packets is lost
  NOT WORKING  the page arrives by HTTP
  NOT WORKING  the page arrives by HTTPS, IPv4
  works        the page arrives by HTTPS, IPv6
  NOT WORKING  20 MB arrive in under 8 seconds
From other machines:
  works        the desk gets the page by HTTPS
  works        the file server reaches the web server
  works        the web server reaches the office's public address
  works        no address is in use twice
9 of 18 tests fail.
```

Read the list as a diagnosis would. The router next door answers, and everything behind it does not. IPv6 works and IPv4 does not. The desk has no trouble at all. So the fault is on the laptop, in IPv4, at the step from "my own network" to "everything else". That step is the routing table:

```text
laptop$ ip route
default via 192.168.10.254 dev eth0
192.168.10.0/24 dev eth0 proto kernel scope link src 192.168.10.20
```

The map says that the router is `.1`. Repair the line, and ask for the proof:

```text
laptop$ ip route replace default via 192.168.10.1
$ sudo ./netlab.sh check
  ...
  works        the web server reaches the office's public address
  works        no address is in use twice
All 18 tests pass, so the fault is repaired. It was:
The laptop's default gateway is 192.168.10.254, where nothing lives.
```

(The first 16 lines are left out here. They all say `works`.) Now you can break the next thing. As long as a fault is still there, `break` refuses, so that two faults never hide behind each other.

`check` asks what people need. A second command, `sudo ./netlab.sh reach`, asks who can ping whom, and prints one table for the whole network. (In a healthy lab, 16 of its fields are a `-`: the providers and the data centre do not reach into the office. That is how it should be.) [Shapes of networks](/networking/design/topologies/) shows how to read a fault's place from it.

A repair is complete when `check` passes, and not when your one test command works again. Many faults break several things at once, and a repair can cure one of them and leave another. The pages of this track show the repair for each of the 19 faults. The [case files](/networking/diagnosis/case-files/) have 18 of them in one place. The nineteenth, `half-chain`, is on the [TLS page](/networking/services/tls/#the-missing-link-find-it-repair-it-prove-it).

### Step 8: Where the lab keeps its things

Sooner or later a repair means changing a file or restarting a program. On a real server those files are spread over `/etc`. The lab keeps its own copies in one folder, `/run/netlab`, so that it never touches the settings of your computer:

| What | Where |
| --- | --- |
| The web server's settings, pages and logs | `/run/netlab/nginx.conf`, `/run/netlab/www/`, `/run/netlab/nginx/` |
| The certificates, their keys and the lab's own certificate authority | `/run/netlab/tls/` |
| The names of harbor.example, and the name server's settings | `/run/netlab/named/harbor.zone`, `/run/netlab/named/named.conf` |
| The office router's settings for DHCP and names, its log, the addresses it has lent | `/run/netlab/dnsmasq.conf`, `/run/netlab/dnsmasq.log`, `/run/netlab/leases` |
| The laptop's SSH key; the file server's SSH settings, the keys that it accepts, its log | `/run/netlab/ssh/id`; `/run/netlab/ssh/sshd_config`, `/run/netlab/ssh/authorized`, `/run/netlab/ssh/log` |
| Which name server a machine asks | `/etc/netns/laptop/resolv.conf`, and the same for every other machine. On the machine itself it appears as `/etc/resolv.conf`. Change it with `>`, as in `echo nameserver 192.168.10.1 > /etc/resolv.conf`. `sed -i` fails there, and with `/etc/hosts` as well: `Device or resource busy`. |
| What the office router's firewall refuses | The kernel's log of your computer: <code>sudo dmesg &#124; grep gw-drop</code> |

Four server programs run in the lab: `nginx` on web, `named` on dns, `dnsmasq` on gw and `sshd` on files. A program reads its settings when it starts. After you change a file, you have to tell it:

```bash
sudo ./netlab.sh reload nginx      # read the settings again, drop no connection
sudo ./netlab.sh restart dnsmasq   # stop and start
sudo ./netlab.sh stop nginx        # and: start nginx
```

The kernel's log, the last line of the table, belongs to your computer and not to the lab. `fix` does not empty it, so lines from yesterday's fault are still there today. Look at the end of it, or empty it with `sudo dmesg -C` before you try something.

`reload` tests the new settings first, and refuses if they contain a mistake. (`dnsmasq` is the exception. It reads its settings only when it starts, so it needs `restart`.) On a real server the same four words follow `systemctl`: `sudo systemctl reload nginx`.

Two more things are set up for you. The laptop has a key that the file server accepts, so `ssh root@192.168.20.5` works from there, and from no other machine. And every machine of the lab trusts the lab's own certificate authority, as the computers of a company trust the company's. That is why `curl https://web.harbor.example/` works without a warning. A machine that knows only the public authorities would refuse, and [TLS](/networking/services/tls/) shows you that, too.

### Step 9: Extra networks for single pages

Some pages need things that the office does not have: a second switch, a radio, routers that work out their routes themselves. For those, the lab can build a small network of its own beside the office:

```text
$ sudo ./netlab.sh extras
loop
vlans
bond
wifi
ospf
bgp
quic
ftp
share
mail
watch
balancer
tunnel
pair
proxy
cloud
firms
signed
login
...
```

(20 more lines follow. From `signed` on, they are the scenes about security, and they have [a table of their own](#step-10-scenes-about-security).)

| Extra | What it adds | Used on | It needs |
| --- | --- | --- | --- |
| `loop` | Two switches with two cables between them | [Switching](/networking/link/switching/) | Nothing more |
| `vlans` | A switch with two VLANs, and a router on a trunk | [VLANs and bonding](/networking/link/vlans-and-bonding/) | Nothing more |
| `bond` | Two machines joined by two cables that act as one | [VLANs and bonding](/networking/link/vlans-and-bonding/) | Nothing more |
| `wifi` | An access point and a laptop, with radios that exist only in memory | [Wi-Fi](/networking/link/wifi/) | `sudo apt install iw hostapd wpasupplicant`, on Ubuntu also `linux-modules-extra-$(uname -r)` |
| `ospf` | Four routers in a ring that find their routes themselves | [OSPF](/networking/ip/ospf/) | `sudo apt install frr` |
| `bgp` | Four organisations that announce their address blocks to each other | [BGP](/networking/ip/bgp/) | `sudo apt install frr frr-rpki-rtrlib stayrtr` |
| `quic` | An HTTP/3 server on web, beside the ordinary one | [QUIC](/networking/transport/quic/) | `sudo apt install python3-aioquic` |
| `ftp` | An FTP server on web | [Moving files](/networking/services/file-transfer/) | `sudo apt install vsftpd` |
| `share` | Three shared folders on files, over NFS and SMB | [Shared folders](/networking/services/file-sharing/) | `sudo apt install samba smbclient nfs-kernel-server` |
| `mail` | Two mail servers, one on files and one on web | [Email](/networking/services/email/) | `sudo apt install postfix` |
| `watch` | A router that answers questions and reports conversations, a collector for log lines, and three time servers, one of which lies | [Watching a network](/networking/services/monitoring/) | `sudo apt install snmpd snmp rsyslog chrony softflowd nfdump` |
| `balancer` | Three equal servers behind web, and two balancers in front of them | [Load balancers](/networking/machines/load-balancers/) | `sudo apt install haproxy`, for the second half |
| `tunnel` | A company's inner network behind web, to be reached through a tunnel | [Tunnels and VPNs](/networking/machines/tunnels-and-vpns/) | `sudo apt install wireguard-tools` |
| `pair` | Two routers that share one address, between a computer and a server | [Shapes of networks](/networking/design/topologies/) | `sudo apt install keepalived` |
| `proxy` | A computer for visitors in the office that can only get out through a proxy on files | [Proxies](/networking/services/proxies/) | `sudo apt install squid-openssl` |
| `cloud` | A small rented cloud: three machines that ask one another, two subnets, two gateways, and all the rules in one file | [Cloud networks](/networking/machines/cloud-networks/) | Nothing |
| `firms` | Two companies with the same addresses, and a line between their routers | [NAT](/networking/ip/nat/#two-networks-with-the-same-addresses) | Nothing |

`sudo ./netlab.sh extra ospf` adds one to the running lab, and says which machines it has made. You use them like all the others: `sudo ./netlab.sh run r1 ip route`. Most extra networks have no cable to the office, `quic`, `ftp`, `share`, `mail` and `balancer` only add servers, `proxy` adds one computer and one server, and `cloud` is plugged in on the provider's side. So the office works as before, and `check` still passes. `fix` and `down` remove it.

FRR is a routing program, and each router of `ospf` and `bgp` starts its own copy of it. After the installation, your computer may run one more copy for itself (`systemctl is-active frr` says so). That one has nothing to do, and the lab does not use it. `sudo systemctl disable --now frr` switches it off. The same is true for `stayrtr`, which hands out the signed list on the BGP page, for `vsftpd`, for `postfix`, for the three servers behind the shared folders (`smbd`, `nmbd` and `nfs-server`), and for `snmpd`, `softflowd`, `nfdump`, `haproxy`, `keepalived` and `squid`. Two of the packages for `watch` you may keep running: `rsyslog` collects your own computer's log lines, and `chrony` keeps its clock right, in place of `systemd-timesyncd`. (Without the two extra packages, `bgp` still works, only without the signed list.)

### Step 10: Scenes about security

The pages about defence need more than another cable. They need a company with guests, tills and a careless printer, or a Friday evening with too many customers. These scenes come from `netguard.sh`, and you add them in the same way:

| Scene | What it adds | Used on | It needs |
| --- | --- | --- | --- |
| `signed` | A name server with signed zones, and a resolver in the office that checks them | [Can you trust the name?](/networking/services/trust-the-name/) | `sudo apt install bind9-utils faketime` |
| `login` | A switch whose sockets are dead until somebody has logged in | [Who may plug in?](/networking/services/who-may-plug-in/) | `sudo apt install freeradius freeradius-utils wpasupplicant isc-dhcp-client eapoltest hostapd iw` |
| `sensor` | A machine that hears a copy of the traffic | [A sensor on the wire](/networking/services/a-sensor-on-the-wire/) | `sudo apt install suricata jq` |
| `crowd` | A shop that can serve 50 pages in a second, and more visitors than that | [Too many guests](/networking/machines/too-many-guests/) | Nothing more |
| `zones` | A company with seven networks, and a router that connects them all | [Who may talk to whom](/networking/design/who-may-talk-to-whom/) | Nothing more |
| `incident` | The same company on the morning after a bad night | [Somebody is in the network](/networking/diagnosis/somebody-is-in-the-network/) | Nothing more |
| `suspicion` | Four mornings on which somebody says "attack" | [Case files](/networking/diagnosis/case-files/) | Nothing more |
| `twin` | Two access points with the same name, and one of them is not ours | [Wi-Fi](/networking/link/wifi/) | `sudo apt install iw hostapd wpasupplicant`, on Ubuntu also `linux-modules-extra-$(uname -r)` |
| `manyhosts`, `sameaddress` | 40 hardware addresses behind one port, and one address on two ports | [Switching](/networking/link/switching/) | Nothing more |
| `box` | A small box that says "I am the router", in IPv6 | [IPv6 in practice](/networking/ip/ipv6-in-practice/) | Nothing more |
| `secondrouter` | A second router in the office, with the way to a warehouse | [ICMP](/networking/ip/icmp/) | Nothing more |
| `guestrouter` | A router too many in the ring of `ospf` | [OSPF](/networking/ip/ospf/) | `sudo apt install frr` |
| `thirdrouter` | A third router in the street of `pair` that says it is in charge | [Shapes of networks](/networking/design/topologies/) | `sudo apt install keepalived` |
| `oldtls` | A web server that still speaks the old versions of TLS | [TLS](/networking/services/tls/), [openssl](/networking/tools/openssl/), [nmap](/networking/tools/nmap/) | Nothing more |
| `logins` | A login log of three weeks, and the keys of three servers | [SSH](/networking/services/ssh/) | Nothing more |
| `safelogs`, `signedtime` | Log lines that can't get lost or be read, and a time server that proves who it is | [Watching a network](/networking/services/monitoring/) | `sudo apt install rsyslog-gnutls chrony`, on top of what `watch` needs |
| `wayout`, `oldrules` | A server that does things by itself, and one with a list of rules that has grown for years | [Firewalls](/networking/machines/firewalls/) | Nothing more |
| `lostkey` | A VPN with four devices, one of which gets lost | [Tunnels and VPNs](/networking/machines/tunnels-and-vpns/) | `sudo apt install wireguard-tools` |
| `badge` | A small cloud whose machines can ask for their badge | [Cloud networks](/networking/machines/cloud-networks/) | Nothing more |

Many scenes can break themselves, each in several ways, and they have a test of their own. The three commands are the ones that you know, with the name of the scene behind them:

```bash
sudo ./netlab.sh extra zones
sudo ./netlab.sh break zones      # hide one of its faults
sudo ./netlab.sh check zones      # test the scene
sudo ./netlab.sh reveal
```

Read the lines of these tests to the end. Some say "customers reach the shop", and others "the camera does not reach the database". For the second kind, `NOT WORKING` means that something is *open* that should be closed. That is the difference between repairing and protecting: some tests ask whether the right people get in, and others whether the wrong ones stay out.

Nothing in these scenes attacks anybody. Where a lesson needs something bad to happen, the lab breaks its own settings or sends harmless nonsense, and only inside these namespaces.

## Mistakes that bite

- **Running a command in the wrong place.** `ip addr` without `run laptop` shows the machine around the lab. If you see addresses that are not on the map, that is why.
- **Expecting the same milliseconds.** Your computer is not the one that recorded these pages. The recordings come from a slow emulated machine, which adds a millisecond or two and sometimes more. Expect about 24 ms to web, and compare the shape, not the last digit.
- **Forgetting that the names need the lab.** `web.harbor.example` exists only in there. Your browser will not find it.
- **A `break` that is still active.** If nothing works any more, run `check`, then `reveal`, and then `fix`.
- **A line with `&&` or `|` after `run`.** Its second half runs on your own computer. Open a shell on the machine, or put the line in `sh -c '...'`.
- **`sudo command > file`, and "Permission denied".** Only the command runs as root. The `>` belongs to your own shell, which may not write there. Put both in one: `sudo sh -c 'command > file'`, or `command | sudo tee file`.
- **Stopping at the first test that works again.** One fault often breaks several things. The repair is complete when `check` passes.
- **Thinking that all is lost after a restart.** The network lives in memory. After a reboot, run `up` again.
- **Looking for an extra network after `fix`.** `fix` builds the plain lab again. Add the extra network once more.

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
<summary>After a fault, <code>check</code> says that the laptop reaches the router and the web server, also with full-size packets, that names work, and that the page arrives by HTTP but not by HTTPS, on IPv4 and IPv6 alike, and not from the desk either. Where do you look first, and where not at all?</summary>
<p>Not on the laptop, because the desk has the same trouble. And not at the line or the routes, because ping and HTTP arrive from the same server, and full-size packets do too. (If only small ones came through, the line would be the first suspect: this page fits into one packet, and the server's certificate does not.) What is left is what only HTTPS needs. That is three things: a rule on the way that names port 443, the program on the server that listens on this port, and the certificate. <code>curl -v https://web.harbor.example/</code> tells them apart. Silence until the time is up means a rule. <code>Connection refused</code> means that nobody listens. A complaint about the certificate means the certificate, as with the fault <code>expired-cert</code>.</p>
</details>

<details class="check">
<summary>Two namespaces on one computer both have a card called eth0. Why is that not a conflict?</summary>
<p>Each namespace has its own list of cards, its own addresses and its own routes. The names only have to be unique inside one. To the packets, these are two separate computers.</p>
</details>
