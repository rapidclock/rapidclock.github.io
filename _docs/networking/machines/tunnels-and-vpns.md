---
title: "Tunnels and VPNs"
description: Put a packet inside a packet, sit in the office while you are in a café, and know the three things that go wrong with every VPN.
level: Advanced
time: 105 min
prereqs:
  - /networking/ip/routing/
  - /networking/services/tls/
  - /networking/machines/firewalls/
  - /networking/ip/the-ip-packet/
next:
  - /networking/machines/container-networks/
papers:
  - donenfeld-2017
---

## The problem

You are sitting in a café and need the company's database. It has the address 10.20.0.1. This is a private address. If your laptop sends a packet there, the café's router passes it on to its provider. There, a router looks into its table, finds nothing, and throws it away. On the internet, nobody is responsible for 10.20.0.1.

You could give the database a public address. Then you could reach it, and so could everyone else.

What you want is a cable from your laptop into the company's network, three hundred kilometres long, that nobody can tap. **Can you build a cable out of nothing but packets?**

## Building the idea

### Step 1: An envelope in an envelope

The internet can deliver a packet to the company's *public* address, 192.0.2.80. So you take the packet that you actually want to send, addresses and all, and put it **as content** into another one:

- outside: from the café to 192.0.2.80
- inside: from 10.9.0.2 to 10.20.0.1

The internet reads only the outside. At the other end, somebody opens the envelope, takes out the inner packet and passes it on as if it had come out of a cable. This is a **tunnel**.

### Step 2: It looks like a network card

How does a program use this? It does not notice anything. The kernel gets an additional network card that does not exist, for example `wg0`. It has an address, and the [routing table](/networking/ip/routing/) says: `10.20.0.0/16 dev wg0`.

What is sent to this card does not go to a cable. It goes to a piece of software that packs it up. The result is an ordinary packet that goes out through the real card.

So a tunnel is nothing new. It is **one more line in the routing table**, and all questions about VPNs begin there.

### Step 3: Lock it

So far, anyone on the way can read the inner packet. If you encrypt it, the tunnel becomes a **VPN** (virtual private network). The tasks are the same as with [TLS](/networking/services/tls/): agree on a key, and make sure who the other one is.

The best known kinds:

| Name | Runs over | In a few words |
| --- | --- | --- |
| **WireGuard** | UDP, any port | Small, fast, each side has one key pair. Built into Linux |
| **IPsec** | UDP 500 and 4500, or its own protocol 50 | Old, spoken by every router, many settings |
| **OpenVPN** and "SSL VPN" | UDP or TCP 443 | Gets through strict firewalls |
| **GRE**, **IPIP** | Its own protocols 47 and 4 | Only a tunnel, **no** encryption |
| **VXLAN** | UDP 4789 | Whole Ethernet frames, for data centres. No encryption |

### Step 4: Who may send what?

WireGuard has a beautifully simple idea. For each partner (**peer**) there are two things: its public key, and a list of the inner addresses that belong to it, the **AllowedIPs**. This list has two effects:

- **Sending**: which peer is this packet for? The one whose list contains the destination.
- **Receiving**: may this peer send with this address? Only if the address is in its list.

So Ann cannot pretend to be Ben, although both have a valid key.

And who does not have the right key? They get **no answer at all**. The server does not even say that it exists. That is good against attackers and annoying for you. If the key is wrong, you see the same as with a wrong address or a blocked port: nothing.

### Step 5: Moving house

Ann leaves the café, and her laptop changes to her phone. It has a new outer address. With a TCP connection, this would be the end. Here, the server looks at the last correctly sealed packet and notes where it came from. Its answers go there from now on. You know this idea from [QUIC](/networking/transport/quic/).

The server, on the other hand, cannot call Ann first, if she sits behind a NAT and has been silent for some time. So one side sends a small message every 25 seconds: a **keepalive**.

### Step 6: The three things that go wrong

**The packet has become too large.** The envelope takes up room: with WireGuard, 60 bytes, or 80 with IPv6 outside. If the way takes 1,500 bytes, only 1,440 (or 1,420) are left for the inside. If someone sends 1,500, it does not fit. The symptoms are typical: `ping` works, connections open, short answers arrive, and the page with the large table hangs.

**The addresses exist twice.** Your home network is 192.168.1.0/24. The company's is 192.168.1.0/24. Where does a packet to 192.168.1.10 go? The routing table has only one answer. That is why companies should avoid the popular ranges. [What you can do about it](#the-address-that-exists-twice) is shown below.

**The tunnel's own packets go into the tunnel.** If you send everything through the VPN, the outer packet needs an exception. Otherwise it is packed again, and again. (And DNS: if the laptop still asks the café's resolver, it does not know the company's inner names, and the café sees which names you look up.)

### Step 7: Everything, or only some of it?

- **Full tunnel**: `0.0.0.0/0` through the VPN. All traffic takes the way through the company. Safe in the café, but video conferences make a detour.
- **Split tunnel**: only the company's addresses. Fast, and the rest goes out directly, unprotected.

You can see which one you have with a single command: `ip route get 1.1.1.1`.

## What people get wrong

- **"A VPN makes me anonymous."** It moves the point at which you can be watched, from the café to the operator of the VPN.
- **"The VPN is connected, so it works."** With WireGuard, "connected" does not exist. The card is there as soon as you create it, whether anybody answers or not. Look at `latest handshake`.
- **"A tunnel is a kind of encryption."** GRE and VXLAN hide nothing.
- **"TCP is more reliable, so the VPN should run over TCP."** Then two TCPs are stacked, and both repeat what is lost. On a bad line, this gets very slow. Only do it if UDP is blocked.
- **"The VPN is slow, so the encryption is to blame."** Mostly it is the detour, or the MTU.

## Try it yourself

{% include viz.html type="net-scene" group="tunnel" title="A packet inside a packet" %}

1. In the first story, what does the operator of the café see? What does the database see as the sender?
2. In the second, how does one line in the routing table save the tunnel?

## See it for real

You will build a tunnel by hand, from the laptop in the office into the inner network of a company. Then you will break it in all the ways in which VPNs break. WireGuard is part of Linux. You only need its small tool, and the lab adds the company:

```bash
sudo apt install wireguard-tools
sudo ./netlab.sh extra tunnel
```

```text
  192.168.10.20                     192.0.2.80
  laptop ---- gw ---- internet ---- web
                                    10.20.0.254 ---+--- db    10.20.0.1
                                                   |
                                                   '--- core  10.20.0.253
```

`db` is the machine that you want to reach. `core` is the router that all inner machines use. Nobody outside knows a way there:

```text
laptop$ ping -c 1 -W 2 10.20.0.1
From 203.0.113.1 icmp_seq=1 Destination Net Unreachable
1 packets transmitted, 0 received, +1 errors, 100% packet loss, time 0ms
```

The answer comes from the first router of the provider: "I have no road to 10.20.0.1."

### Two keys, two cards

Each end makes a key pair. The private key never leaves its machine. The public one is given to the other side, and does not have to be secret.

```text
web$ umask 077; wg genkey > /tmp/web.key
web$ wg pubkey < /tmp/web.key | tee /tmp/web.pub
4ytycHGHoJaMRzBQdcT90wy/ZNE7PVCMF5MrKdcFlTU=
laptop$ umask 077; wg genkey > /tmp/laptop.key
laptop$ wg pubkey < /tmp/laptop.key | tee /tmp/laptop.pub
GEblEkbIZ+VZtgcIpo++OLRWEt/R74yr9jcnJVVs72I=
```

(`umask 077` means that nobody else on this machine may read the file. Your keys will look different.) Now web's end. A card, an address, the key, a port on which it listens, and one peer:

```text
web$ ip link add wg0 type wireguard
web$ ip addr add 10.9.0.1/24 dev wg0
web$ wg set wg0 private-key /tmp/web.key listen-port 51820
web$ wg set wg0 peer $(cat /tmp/laptop.pub) allowed-ips 10.9.0.2/32
web$ ip link set wg0 up
```

And the laptop's end. Here there is one thing more: the `endpoint`, the address *outside*, at which web can be found.

```text
laptop$ ip link add wg0 type wireguard
laptop$ ip addr add 10.9.0.2/24 dev wg0
laptop$ wg set wg0 private-key /tmp/laptop.key
laptop$ wg set wg0 peer $(cat /tmp/web.pub) endpoint 192.0.2.80:51820 allowed-ips 10.9.0.1/32
laptop$ ip link set wg0 up
```

(In a real company you would send the public keys to each other, by mail for example, and type them in place of `$(cat ...)`.) Two terminals watch, one inside and one outside. Then one ping:

```text
laptop$ ping -c 1 -W 1 10.9.0.1
64 bytes from 10.9.0.1: icmp_seq=1 ttl=64 time=104 ms
1 packets transmitted, 1 received, 0% packet loss, time 0ms
laptop$ tcpdump -t -n -i wg0
IP 10.9.0.2 > 10.9.0.1: ICMP echo request, seq 1, length 64
IP 10.9.0.1 > 10.9.0.2: ICMP echo reply, seq 1, length 64
laptop$ tcpdump -t -n -i eth0 udp port 51820
IP 192.168.10.20.35882 > 192.0.2.80.51820: UDP, length 148
IP 192.0.2.80.51820 > 192.168.10.20.35882: UDP, length 92
IP 192.168.10.20.35882 > 192.0.2.80.51820: UDP, length 128
IP 192.0.2.80.51820 > 192.168.10.20.35882: UDP, length 128
```

Inside, there is one question and one answer. Outside, there are four packets, and nothing tells you that there was a ping. The first two (148 and 92 bytes) are the **handshake**: the two ends prove who they are and agree on a fresh key. Then come the question and the answer: 84 bytes of ping have become 128 bytes of UDP content.

And what does web know now?

```text
web$ wg show
interface: wg0
  public key: 4ytycHGHoJaMRzBQdcT90wy/ZNE7PVCMF5MrKdcFlTU=
  private key: (hidden)
  listening port: 51820

peer: GEblEkbIZ+VZtgcIpo++OLRWEt/R74yr9jcnJVVs72I=
  endpoint: 203.0.113.2:35882
  allowed ips: 10.9.0.2/32
  latest handshake: 7 seconds ago
  transfer: 276 B received, 220 B sent
```

Web never got the laptop's address from anyone. It noted `203.0.113.2` and a port, the office's NAT, when the first correct packet arrived.

### Into the company: four walls, one after the other

The tunnel stands. So db can be reached now?

```text
laptop$ ping -c 1 -W 1 10.20.0.1
From 203.0.113.1 icmp_seq=1 Destination Net Unreachable
1 packets transmitted, 0 received, +1 errors, 100% packet loss, time 0ms
```

**The first wall.** The answer comes from the provider's router again. So the packet did not go into the tunnel at all. A tunnel is a line in the routing table, and this line is missing:

```text
laptop$ ip route add 10.20.0.0/16 dev wg0
laptop$ ping -c 1 -W 1 10.20.0.1
From 10.9.0.2 icmp_seq=1 Destination Host Unreachable
ping: sendmsg: Required key not available
1 packets transmitted, 0 received, +1 errors, 100% packet loss, time 0ms
```

**The second wall**, and a strange message: `Required key not available`. The packet has reached the tunnel, and WireGuard asks: "Which of my peers owns 10.20.0.1?" Nobody does. In the list of the peer there is only 10.9.0.1. Extend the **AllowedIPs**:

```text
laptop$ wg set wg0 peer $(cat /tmp/web.pub) allowed-ips 10.9.0.1/32,10.20.0.0/16
laptop$ ping -c 1 -W 1 10.20.0.1
1 packets transmitted, 0 received, 100% packet loss, time 1ms
```

**The third wall** is silent. When it is silent, look where the packet still is. On web, `-i any` shows all cards at once:

```text
web$ tcpdump -t -n -i any icmp
wg0   In  IP 10.9.0.2 > 10.20.0.1: ICMP echo request, seq 1, length 64
web$ sysctl net.ipv4.ip_forward
net.ipv4.ip_forward = 0
web$ sysctl -w net.ipv4.ip_forward=1
net.ipv4.ip_forward = 1
laptop$ ping -c 1 -W 1 10.20.0.1
1 packets transmitted, 0 received, 100% packet loss, time 0ms
```

It came in through `wg0` and did not go out anywhere, because web does not pass packets on. That is repaired, and it is still silent. **The fourth wall.** Look on db:

```text
db$ tcpdump -t -n -i eth0 icmp
IP 10.9.0.2 > 10.20.0.1: ICMP echo request, seq 1, length 64
IP 10.20.0.1 > 10.9.0.2: ICMP echo reply, seq 1, length 64
IP 10.20.0.253 > 10.20.0.1: ICMP net 10.9.0.2 unreachable, length 92
db$ ip route
default via 10.20.0.253 dev eth0
10.20.0.0/16 dev eth0 proto kernel scope link src 10.20.0.1
core$ ip route
10.20.0.0/16 dev eth0 proto kernel scope link src 10.20.0.253
```

Now you see it all. The question arrives. db answers. But it gives the answer to its router, `core`, and core says: "net 10.9.0.2 unreachable." Nobody has told the company's router that these new addresses live behind web. One line on *one* machine repairs it for all the company's servers:

```text
core$ ip route add 10.9.0.0/24 via 10.20.0.254
laptop$ ping -c 1 -W 1 10.20.0.1
64 bytes from 10.20.0.1: icmp_seq=1 ttl=62 time=32.2 ms
1 packets transmitted, 1 received, 0% packet loss, time 1ms
laptop$ curl -s http://10.20.0.1/
<h1>Harbor's stock list</h1>
laptop$ traceroute -n -q 1 10.20.0.1
traceroute to 10.20.0.1 (10.20.0.1), 30 hops max, 60 byte packets
 1  10.9.0.1  29.405 ms
 2  10.20.0.1  35.779 ms
```

**The proof.** And look at the way: only two steps. The whole internet in between has become a single cable, from 10.9.0.2 to 10.9.0.1.

Remember the four walls. They are the four things that every VPN needs: **a route into the tunnel, the peer's list, somebody who passes on, and a way back.** Each of them showed itself differently: a stranger's answer, a strange message, and twice silence, which only `tcpdump` could tell apart.

### The wrong key: find it, repair it, prove it

The laptop is set up again, and gets a new private key. Nobody tells web. (You: `wg genkey > /tmp/new.key; wg set wg0 private-key /tmp/new.key` on the laptop.)

```text
laptop$ ping -c 1 -W 1 10.9.0.1
1 packets transmitted, 0 received, 100% packet loss, time 0ms
laptop$ wg show wg0
peer: 4ytycHGHoJaMRzBQdcT90wy/ZNE7PVCMF5MrKdcFlTU=
  endpoint: 192.0.2.80:51820
  allowed ips: 10.9.0.1/32, 10.20.0.0/16
  latest handshake: 28 seconds ago
  transfer: 20.25 MiB received, 178.74 KiB sent
web$ tcpdump -t -n -i eth0 udp port 51820
IP 203.0.113.2.35882 > 192.0.2.80.51820: UDP, length 148
```

**Find it.** The laptop's `wg show` still looks friendly, but the last handshake is getting older and older. (A healthy tunnel in use has a new one about every two minutes.) On web, the packets do arrive: 148 bytes, the first half of a handshake. **No second half, with 92 bytes, goes back.** So the road is fine, and web does not want to talk. The only thing that web needs for an answer is a key that it knows. Compare them:

```text
laptop$ wg show wg0 public-key
O1LEH8CeqS6bu8zv63oAONMmYyMBZKrL5yU71rNW/kU=
web$ wg show wg0 peers
GEblEkbIZ+VZtgcIpo++OLRWEt/R74yr9jcnJVVs72I=
```

They are different. **Repair it** by giving the laptop its old key back, or by giving web the new public one:

```text
laptop$ wg set wg0 private-key /tmp/laptop.key
laptop$ ping -c 1 -W 1 10.9.0.1
64 bytes from 10.9.0.1: icmp_seq=1 ttl=64 time=59.9 ms
1 packets transmitted, 1 received, 0% packet loss, time 1ms
```

Web does know the reason for its silence, it just does not say it to strangers. If you ask the kernel to be more talkative, it writes it into its log. (On your own computer: `echo 'module wireguard +p' | sudo tee /sys/kernel/debug/dynamic_debug/control`, then `sudo dmesg`. With `-p` it is quiet again.)

```text
$ sudo dmesg | grep wireguard | tail -n 1
[3302.268504] wireguard: wg0: Invalid handshake initiation from 203.0.113.2:35882
```

### Moving house, and falling asleep

From now on, let the lab build the tunnel with all four things: `sudo ./netlab.sh fix`, `extra tunnel`, and `start tunnel`. First, the laptop changes its port, as if it had moved to another network:

```text
web$ wg show wg0 endpoints
jtiEvXG...  203.0.113.2:60425
laptop$ wg set wg0 listen-port 40404
laptop$ ping -c 1 -W 1 10.9.0.1
64 bytes from 10.9.0.1: icmp_seq=1 ttl=64 time=28.4 ms
1 packets transmitted, 1 received, 0% packet loss, time 0ms
web$ wg show wg0 endpoints
jtiEvXG...  203.0.113.2:40404
```

One packet, and web knows the new place. No new login, and open connections stay open.

The other direction is harder. Suppose that db wants to send something to the laptop, and the laptop has been quiet for a while. The office's router forgets quiet UDP conversations, usually after two minutes. For this experiment, it forgets after five seconds. (`sudo ./netlab.sh run gw sysctl -w net.netfilter.nf_conntrack_udp_timeout=5 net.netfilter.nf_conntrack_udp_timeout_stream=5`, and `persistent-keepalive off` on the laptop.)

```text
web$ ping -c 1 -W 1 10.9.0.2
64 bytes from 10.9.0.2: icmp_seq=1 ttl=64 time=27.8 ms
1 packets transmitted, 1 received, 0% packet loss, time 1ms
(40 seconds later)
gw$ conntrack -L -p udp --dport 51820
conntrack v1.4.8 (conntrack-tools): 0 flow entries have been shown.
web$ ping -c 1 -W 1 10.9.0.2
1 packets transmitted, 0 received, 100% packet loss, time 0ms
laptop$ ping -c 1 -W 1 10.9.0.1
64 bytes from 10.9.0.1: icmp_seq=1 ttl=64 time=31.2 ms
1 packets transmitted, 1 received, 0% packet loss, time 1ms
web$ ping -c 1 -W 1 10.9.0.2
64 bytes from 10.9.0.2: icmp_seq=1 ttl=64 time=29.9 ms
1 packets transmitted, 1 received, 0% packet loss, time 1ms
```

After the silence, web cannot reach the laptop. The router has no note any more, and throws the packets away. As soon as the laptop says anything, it works again. This is a fault that disappears while you look at it. **The repair** is a small message now and then, from the side that sits behind the NAT:

```text
laptop$ wg set wg0 peer $(wg show wg0 peers) persistent-keepalive 25
```

(25 seconds are made for real routers, which remember for 30 seconds or longer. Ours forgets after five. So if you want to prove the repair here, give it its usual memory back first: the same `sysctl` line with 30 and 120. Or take 3 in place of 25.)

**And if the other side dies?** WireGuard has no alarm, and no word such as "connected". There are only two signs. `latest handshake` in `wg show` grows older than three minutes, although packets are being sent. And your data gets no answer: then WireGuard waits 15 seconds and begins with a new greeting, by itself, again and again, until somebody answers. This is useful if a tunnel ends at [two routers that share one address](/networking/design/topologies/#two-routers-share-one-address). Give both routers the same private key, and let the peers call the *shared* address. When the first router fails, the second one takes the address, does not understand the old packets, and answers the next greeting. In the lab, such a tunnel was silent for 15 seconds after both cables of the first router were pulled. Then it worked again, and nobody had to touch it. (For this to happen, the far side must be sending something. That is one more reason for `persistent-keepalive`.)

### The address that exists twice

You take the laptop to a hotel, whose network happens to be 10.20.0.0/24. Give the laptop a second address, as the hotel would:

```text
laptop$ ip route get 10.20.0.1
10.20.0.1 dev wg0 src 10.9.0.2
laptop$ ip addr add 10.20.0.55/24 dev eth0
laptop$ ip route get 10.20.0.1
10.20.0.1 dev eth0 src 10.20.0.55
laptop$ curl -sS -m 4 http://10.20.0.1/
curl: (7) Failed to connect to 10.20.0.1 port 80 after 3064 ms: Couldn't connect to server
```

**Find it** with `ip route get`. Before, it said `dev wg0`, and now `dev eth0`. The tunnel's line is for a /16, and the hotel's for a /24. The [longest prefix](/networking/ip/routing/) wins, so the laptop looks for db in the hotel. **Repair it** with an even longer one, for this one machine:

```text
laptop$ ip route add 10.20.0.1/32 dev wg0
laptop$ curl -sS -m 4 http://10.20.0.1/
<h1>Harbor's stock list</h1>
```

This helps for one afternoon, with one line for each machine that you need. Do not do it with the address of the hotel's *router*. The tunnel would survive that, because the default route has its card written behind it. But whatever you ask the router itself would now go into the tunnel and get lost, and in most hotels the router is also the name server. Then no name works any more.

If the hotel's network is just as large as the company's, a /16, it depends on who comes first. If the tunnel is up already and the hotel's address comes later, both lines stand in the table, and the older one wins, the tunnel. But usually you join the hotel's Wi-Fi first and switch the tunnel on afterwards. Then the tunnel's line is refused, and everything goes to the hotel. (To see it, first take away the address and the two lines that are there already.)

```text
laptop$ ip addr del 10.20.0.55/24 dev eth0; ip route del 10.20.0.1/32 dev wg0; ip route del 10.20.0.0/16 dev wg0
laptop$ ip addr add 10.20.0.77/16 dev eth0
laptop$ ip route add 10.20.0.0/16 dev wg0
RTNETLINK answers: File exists
laptop$ ip route get 10.20.0.1
10.20.0.1 dev eth0 src 10.20.0.77
```

The route for the one machine helps here as well. (On a laptop with NetworkManager, you may not even notice the clash. It writes a `metric` behind the line of the Wi-Fi. The tunnel's line has none, so it is the cheaper one: it is accepted, and it wins.) In the long run, a company should not use the ranges that every hotel uses. And if two whole *offices* have the same range, one longer route does not help, because the answers get lost as well. For that, see [two networks with the same addresses](/networking/ip/nat/#two-networks-with-the-same-addresses). (Take the address away again, and give the tunnel its line back: `ip addr del 10.20.0.77/16 dev eth0; ip route add 10.20.0.0/16 dev wg0`.)

### Small yes, large no

```text
laptop$ ip link show wg0
2: wg0: <POINTOPOINT,NOARP,UP,LOWER_UP> mtu 1420 qdisc noqueue state UNKNOWN mode DEFAULT group default qlen 1000
laptop$ ping -c 1 -W 1 -M do -s 1393 10.9.0.1
ping: local error: message too long, mtu=1420
1 packets transmitted, 0 received, +1 errors, 100% packet loss, time 0ms
```

WireGuard has made its card a little narrower, 1,420, so that the packing fits into 1,500. And one byte more is refused honestly. So where is the problem? It comes when the *road outside* is narrower than 1,500. In the lab, narrow the road to 1,400 bytes. A packet that is too large is cut into pieces (**fragments**) by the routers, and both firewalls throw away such pieces, as many real ones do:

```bash
sudo ./netlab.sh run isp1 ip link set eth1 mtu 1400
sudo ./netlab.sh run isp2 ip link set eth0 mtu 1400
for m in gw web; do
  sudo ./netlab.sh run $m nft 'table ip nofrag { chain in { type filter hook prerouting priority -450; ip frag-off & 0x3fff != 0 drop; }; }'
done
```

```text
laptop$ curl -sS -m 4 http://10.20.0.1/
<h1>Harbor's stock list</h1>
laptop$ curl -sS -m 4 -o /dev/null -w '%{size_download} bytes\n' http://10.20.0.1/big.bin
curl: (28) Operation timed out after 4003 milliseconds with 0 bytes received
0 bytes
laptop$ ping -c 1 -W 1 -s 1300 10.20.0.1
1308 bytes from 10.20.0.1: icmp_seq=1 ttl=63 time=34.7 ms
1 packets transmitted, 1 received, 0% packet loss, time 0ms
laptop$ ping -c 1 -W 1 -s 1392 10.20.0.1
1 packets transmitted, 0 received, 100% packet loss, time 0ms
```

**Find it.** This is the picture that you should recognise in your sleep: a small page works, a large file hangs without an error. A ping of 1,328 bytes comes back, and one of 1,420 does not. And what does web see of the large one?

```text
web$ tcpdump -t -n -i eth0 'udp port 51820 or ip[6:2] & 0x3fff != 0'
IP 203.0.113.2.48854 > 192.0.2.80.51820: UDP, length 1452
IP 203.0.113.2 > 192.0.2.80: ip-proto-17
```

The question arrives in *two* pieces. The second one, without a port number, is only `ip-proto-17`. Web's firewall throws both away. **Repair it** by sending nothing that has to be cut: 1,400 of the road, minus 60 for the packing, on *both* ends:

```text
laptop$ ip link set wg0 mtu 1340
web$ ip link set wg0 mtu 1340
laptop$ curl -sS -m 9 -o /dev/null -w '%{size_download} bytes\n' http://10.20.0.1/big.bin
20000000 bytes
```

**The proof** is the large file, all 20 million bytes of it. If you do not know how narrow the road is, find out *without* the tunnel, as on the page about [the IP packet](/networking/ip/the-ip-packet/): `ping -M do -s ...` to the server's outer address. Then subtract 60 (or 80, if the outside is IPv6).

### Everything into the tunnel, and the snake that bites its tail

Build the lab again (`fix`, `extra tunnel`, `start tunnel`). Now *all* traffic of the laptop should go through the company. So "everything" goes into the peer's list, and the default route into the tunnel:

```text
laptop$ wg set wg0 peer $(wg show wg0 peers) allowed-ips 0.0.0.0/0
laptop$ ip route replace default dev wg0
laptop$ ping -c 1 -W 1 10.9.0.1
1 packets transmitted, 0 received, 100% packet loss, time 0ms
```

Nothing works any more, not even the tunnel itself. **Find it.** Ask where the *outer* packets go:

```text
laptop$ ip route get 192.0.2.80
192.0.2.80 dev wg0 src 10.9.0.2
```

`192.0.2.80 dev wg0`. The finished envelope is addressed to web. And the way to web now leads into the tunnel, where it would be packed again. The snake has bitten its own tail. **Repair it** with an exception, a longer prefix for exactly this one address:

```text
laptop$ ip route add 192.0.2.80 via 192.168.10.1
laptop$ ping -c 1 -W 1 10.9.0.1
64 bytes from 10.9.0.1: icmp_seq=1 ttl=64 time=29.3 ms
1 packets transmitted, 1 received, 0% packet loss, time 1ms
```

The tunnel is back. But the rest of the internet, for example the name server at 192.0.2.53?

```text
laptop$ ping -c 1 -W 1 192.0.2.53
1 packets transmitted, 0 received, 100% packet loss, time 0ms
web$ tcpdump -t -n -i eth0 icmp
IP 10.9.0.2 > 192.0.2.53: ICMP echo request, seq 1, length 64
```

Web passes it on, with the sender 10.9.0.2. You know this from [NAT](/networking/ip/nat/): nobody out there can answer to such an address. Web has to put its own on it:

```text
web$ nft 'table ip vpn { chain out { type nat hook postrouting priority srcnat; ip saddr 10.9.0.0/24 oifname "eth0" masquerade; }; }'
laptop$ ping -c 1 -W 1 192.0.2.53
64 bytes from 192.0.2.53: icmp_seq=1 ttl=63 time=50.5 ms
1 packets transmitted, 1 received, 0% packet loss, time 0ms
laptop$ traceroute -n -q 1 192.0.2.53
traceroute to 192.0.2.53 (192.0.2.53), 30 hops max, 60 byte packets
 1  10.9.0.1  39.125 ms
 2  192.0.2.53  37.225 ms
```

### What still goes past the tunnel

"All my traffic is protected now." Is it? Watch the *real* card while you open a web page:

```text
laptop$ tcpdump -t -n -c 5 -i eth0 port 53 or port 80
IP 192.168.10.20.34494 > 192.168.10.1.53: 30972+ A? web.harbor.example. (36)
IP 192.168.10.20.34494 > 192.168.10.1.53: 53034+ AAAA? web.harbor.example. (36)
IP 192.168.10.1.53 > 192.168.10.20.34494: 30972 1/0/0 A 192.0.2.80 (52)
IP 192.168.10.1.53 > 192.168.10.20.34494: 53034 1/0/0 AAAA 2001:db8:80::80 (64)
IP6 2001:db8:10::20.59884 > 2001:db8:80::80.80: Flags [S] ... length 0
```

Two leaks at once:

- **The names.** The first four lines are DNS. The laptop asks 192.168.10.1, and this address is on its own street, so it needs no default route. Whoever runs this Wi-Fi reads the name of every page you open.
- **IPv6.** The last line is the page itself! Your default route is one for IPv4. IPv6 has a routing table of its own, and nobody has touched it.

`ip route get` shows both, without any capture:

```text
laptop$ ip route get 192.168.10.1
192.168.10.1 dev eth0 src 192.168.10.20
laptop$ ip -6 route get 2001:db8:80::80
2001:db8:80::80 from :: via 2001:db8:10::1 dev eth0 src 2001:db8:10::20
```

**The repair**: use a name server that lies behind the tunnel, and put `::/0` into the list as well. You will see it in the next part.

### A file instead of ten commands

Everything you have typed is gone after a restart. So it is put into a file, one for each end, and `wg-quick` types it for you. The lab has prepared both. (Start afresh with `fix`, `extra tunnel` and `start tunnel`, and then take the laptop's end away with `ip link del wg0`.) This is the laptop's file, with the keys shortened:

```text
laptop$ cat /run/netlab/tunnel/laptop/wg0.conf
[Interface]
PrivateKey = COnx3Ij...
Address = 10.9.0.2/24

[Peer]
PublicKey = YL5MloG...
Endpoint = 192.0.2.80:51820
AllowedIPs = 10.9.0.1/32, 10.20.0.0/16
PersistentKeepalive = 25
laptop$ wg-quick up /run/netlab/tunnel/laptop/wg0.conf
[#] ip link add wg0 type wireguard
[#] wg setconf wg0 /dev/fd/63
[#] ip -4 address add 10.9.0.2/24 dev wg0
[#] ip link set mtu 1420 up dev wg0
[#] ip -4 route add 10.20.0.0/16 dev wg0
```

You know every one of these lines. The route is made from the AllowedIPs. (On your own server, the file is `/etc/wireguard/wg0.conf`, readable for root only, and `sudo systemctl enable --now wg-quick@wg0` starts it with every boot. A line `DNS = 10.20.0.53` in the first part would also change the name server, and so close the first leak. And what you repaired by hand under "Small yes, large no" belongs here as well, on both ends: a line `MTU = 1340` in the first part. Without it, `wg-quick` sets 1420 again at the next start, and the large files hang again.)

Take it down with `wg-quick down` and the same file. Now change the line to `AllowedIPs = 0.0.0.0/0, ::/0`, and do it again:

```text
laptop$ wg-quick up /run/netlab/tunnel/laptop/wg0.conf
[#] ip link add wg0 type wireguard
[#] wg setconf wg0 /dev/fd/63
[#] ip -4 address add 10.9.0.2/24 dev wg0
[#] ip link set mtu 1420 up dev wg0
[#] wg set wg0 fwmark 51820
[#] ip -6 rule add not fwmark 51820 table 51820
[#] ip -6 rule add table main suppress_prefixlength 0
[#] ip -6 route add ::/0 dev wg0 table 51820
[#] nft -f /dev/fd/63
[#] ip -4 rule add not fwmark 51820 table 51820
[#] ip -4 rule add table main suppress_prefixlength 0
[#] ip -4 route add 0.0.0.0/0 dev wg0 table 51820
[#] sysctl -q net.ipv4.conf.all.src_valid_mark=1
[#] nft -f /dev/fd/63
```

Here is no exception for 192.0.2.80, but a more general trick. WireGuard puts an invisible mark, `51820`, on its own finished envelopes. And the rule says: "Everything *without* this mark uses table 51820", where the only road is the tunnel. The marked ones use the ordinary table. The line with `suppress_prefixlength 0` makes one exception: everybody looks into the ordinary table first, but its default route doesn't count there. So your own street is still reached directly: the printer, and the Wi-Fi's name server as well. **The first leak stays open** until the file has a `DNS` line. You can play both ways:

```text
laptop$ ip route get 192.0.2.80
192.0.2.80 dev wg0 table 51820 src 10.9.0.2
laptop$ ip route get 192.0.2.80 mark 51820
192.0.2.80 via 192.168.10.1 dev eth0 src 192.168.10.20 mark 0xca6c
```

The snake is not biting any more, and it works in every Wi-Fi, whatever its router is called. IPv6 goes into the tunnel, too. (In the lab, web has no road for IPv6 inside the tunnel, so it ends there, and `curl` takes IPv4. That is what you want: rather nothing than a leak. For the IPv4 part, web needs its `masquerade` rule from above.)

### A laptop is lost

Monday, 8:40. Ann has left her laptop on the train. It has a key to the company, and the tunnel starts by itself when somebody opens the lid. What do you do, and how do you know that it has worked? (Build the lab again with `fix` first. As long as the tunnel from above is there, this scene doesn't start, and it doesn't say so either. The machine `core` isn't needed.)

```text
$ sudo ./netlab.sh extra lostkey
web is the VPN machine of a small company now. Four devices have a key for it: Ann's laptop, Ann's
phone, Ben's laptop (desk) and Tim's laptop (dns). Its settings are in /run/netlab/lostkey/wg0.conf,
and names.txt beside it says whose key is whose.
```

**First look: who has a key?** On the VPN machine, WireGuard only knows numbers:

```text
web$ wg show wg0 latest-handshakes
+HsEi97d/d8jS29dD+SW0iH7rSv6Cza/ecIxurzgLkg=    1798523007
vHptcb+R8YOQKZ9rnK/fxkRsz0JAHAHcqaG3tm8SIjY=    0
Cr6MLc990dQ1zzdi7ns6y1UE9fo+0QewQJ3jg1b5gBk=    1798523007
Gpm0lSZ+oRvwGUDImcw32r/tS+L6eWaQ301jrDnJCzY=    1798523008
```

Which of these is Ann's laptop? If you have to find that out on such a morning, you lose an hour. So keep a small list from the first day: one line for each key, with the name of the **device**. Not of the person, because Ann also has a phone. Here it is `names.txt`. With this list, a few lines of shell turn the numbers into names:

```bash
# who.sh: which key was used last, when, and from where
now=$(date +%s)
wg show wg0 dump | tail -n +2 | while read -r key _ endpoint addresses last _; do
  name=$(grep -F "$key" names.txt | cut -d' ' -f2)
  if [ "$last" = 0 ]; then ago="not since the start"; else ago="$((now - last)) seconds ago"; fi
  echo "${name:-WHO_IS_THIS} $addresses $endpoint $ago"
done
```

(`wg show wg0 dump` is made for scripts: one line for each peer, with everything in fixed places. Before them comes a line about the machine itself, and it begins with the **private key**. The script cuts it off with `tail -n +2`. So never send this output to anybody as it is. The number `latest-handshakes` is the time of the last handshake, in seconds since 1970.)

```text
web$ bash who.sh
ann-laptop 10.9.0.2/32 203.0.113.2:43108 7 seconds ago
ann-phone 10.9.0.3/32 (none) not since the start
ben-laptop 10.9.0.4/32 203.0.113.2:37830 7 seconds ago
tim-laptop 10.9.0.5/32 192.0.2.53:47221 6 seconds ago
```

While somebody uses the tunnel, there is a new handshake about every two minutes. So a number below 180 means **connected right now**. Everything older means "was here then". Read the list again, and don't stop at Ann's laptop. The last line is Tim's. **Tim left the company in October**, and his laptop had a handshake six seconds ago. Nobody has noticed, because everything works. That is why somebody should read this list once a month, even if nothing is lost.

**First aid: take the key out.**

```text
web$ wg set wg0 peer $(cat ann-laptop.pub) remove; bash who.sh
ann-phone 10.9.0.3/32 (none) not since the start
ben-laptop 10.9.0.4/32 203.0.113.2:37830 9 seconds ago
tim-laptop 10.9.0.5/32 192.0.2.53:47221 8 seconds ago
laptop$ ping -c 1 -W 1 10.9.0.1
PING 10.9.0.1 (10.9.0.1) 56(84) bytes of data.

--- 10.9.0.1 ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
```

One command, and it works at once. The laptop isn't told. It keeps knocking, and gets no answer:

```text
web$ timeout 6 tcpdump -l -t -n -i eth0 udp port 43108
IP 203.0.113.2.43108 > 192.0.2.80.51820: UDP, length 128
IP 203.0.113.2.43108 > 192.0.2.80.51820: UDP, length 128
IP 203.0.113.2.43108 > 192.0.2.80.51820: UDP, length 128
```

(Its packets still arrive, always from the same side, and never one back.)

You would think that this is the end. Now somebody restarts the VPN machine, tonight, for an update:

```text
web$ wg-quick down ./wg0.conf; wg-quick up ./wg0.conf; sleep 9; bash who.sh
ann-laptop 10.9.0.2/32 203.0.113.2:43108 5 seconds ago
ann-phone 10.9.0.3/32 (none) not since the start
ben-laptop 10.9.0.4/32 (none) not since the start
tim-laptop 10.9.0.5/32 (none) not since the start
```

(Ben and Tim are missing for a moment. Web has forgotten them, and their laptops don't know it yet. They greet again when they have sent something and heard nothing for 15 seconds. So let `ping 10.9.0.1` run on `desk` until it answers.)

**Ann's laptop is back**, and whoever has found it is in the company again. `wg set` only changes the running tunnel. The file still knows the key. (It can also be the other way round. If the file has the line `SaveConfig = true`, then `wg-quick down` writes the running state over your careful changes.)

**So do it in the file, and let the tunnel read the file.** Don't delete the lines. Comment them out with the date, because in half a year somebody will ask when this was:

```bash
# out.sh NAME: take a device out of the file, and out of the running VPN
umask 077
awk -v RS= -v ORS='\n\n' -v name="# $1" -v mark="# out since $(date +%F): " \
  'index($0, name "\n") { gsub(/\n/, "\n" mark); $0 = mark $0 } 1' wg0.conf > wg0.new
cat wg0.new > wg0.conf
wg syncconf wg0 <(wg-quick strip ./wg0.conf)
```

`wg syncconf` compares the file with the running tunnel and changes only what is different. Ben, who is working at this moment, doesn't notice anything:

```text
web$ bash out.sh ann-laptop; bash out.sh tim-laptop; grep out wg0.conf
# out since 2026-12-29: [Peer]
# out since 2026-12-29: # ann-laptop
# out since 2026-12-29: PublicKey = +HsEi97d/d8jS29dD+SW0iH7rSv6Cza/ecIxurzgLkg=
# out since 2026-12-29: AllowedIPs = 10.9.0.2/32
# out since 2026-12-29: [Peer]
# out since 2026-12-29: # tim-laptop
# out since 2026-12-29: PublicKey = Gpm0lSZ+oRvwGUDImcw32r/tS+L6eWaQ301jrDnJCzY=
# out since 2026-12-29: AllowedIPs = 10.9.0.5/32
web$ bash who.sh
ann-phone 10.9.0.3/32 (none) not since the start
ben-laptop 10.9.0.4/32 203.0.113.2:37830 5 seconds ago
desk$ ping -c 1 -W 1 10.9.0.1 | grep "bytes from"
64 bytes from 10.9.0.1: icmp_seq=1 ttl=64 time=48.1 ms
```

**The proof** has three parts: the lost device doesn't get in, the others do, and *all of this is still true after a restart* (again, let the ping on `desk` run until it answers, and only then look at the list):

```text
web$ wg-quick down ./wg0.conf; wg-quick up ./wg0.conf
web$ bash who.sh
ann-phone 10.9.0.3/32 (none) not since the start
ben-laptop 10.9.0.4/32 203.0.113.2:37830 3 seconds ago
laptop$ ping -c 1 -W 1 10.9.0.1 | tail -n 2
1 packets transmitted, 0 received, 100% packet loss, time 0ms
```

The key was the most urgent thing, but not the only one on this laptop. Go through this list with Ann, on the same morning: the SSH keys, the passwords that the browser has stored, the mail program, the open sessions at web pages ("log out everywhere"), and whether the disk was encrypted.

If your answer to "which key is Ann's?" is "we all have the same one", then you have to give a new one to everybody this morning. **One key for each device**, from the first day.

### The same key in two places

A lost laptop is at least noticed. A *copied* key isn't. The file with the key is small, and it can be stolen without the laptop. In the lab, this script plays the copy:

```text
$ sudo ./netlab.sh run isp1 sh /run/netlab/lostkey/copy.sh
web$ for i in 1 2 3 4 5 6 7 8; do date +%T | tr "\n" " "; wg show wg0 endpoints | grep -F $(cat ben-laptop.pub) | cut -f2; sleep 2; done
05:36:16 203.0.113.2:53642
05:36:18 203.0.113.2:53642
05:36:20 198.51.100.1:53102
05:36:22 203.0.113.2:53642
05:36:25 198.51.100.1:53102
05:36:27 203.0.113.2:53642
05:36:29 198.51.100.1:53102
05:36:31 203.0.113.2:53642
desk$ ping -c 10 -i 1 -W 1 10.9.0.1 | tail -n 3
--- 10.9.0.1 ping statistics ---
10 packets transmitted, 0 received, 100% packet loss, time 9225ms
```

Look at Ben's endpoint. It jumps, every few seconds, between two addresses. Ben can change his address, when he goes from the office to his phone. But he doesn't go back and forth every two seconds. Two machines use the same key, and WireGuard always answers the one that has spoken last. For Ben, this looks like "the VPN is very bad today", ten pings and no answer. So when somebody complains about a bad VPN, look at the endpoint for half a minute before you look for a fault in the network.

**The repair** is a new pair of keys. The private one is made *on Ben's computer* and never leaves it:

```text
desk$ umask 077; wg genkey > new.key; wg pubkey < new.key > new.pub; wg set wg0 private-key new.key
web$ wg set wg0 peer $(cat ben-laptop.pub) remove; wg set wg0 peer $(cat new.pub) allowed-ips 10.9.0.4/32
web$ for i in 1 2 3 4; do date +%T | tr "\n" " "; wg show wg0 endpoints | grep -F $(cat new.pub) | cut -f2; sleep 2; done
05:36:53 203.0.113.2:53642
05:36:55 203.0.113.2:53642
05:36:57 203.0.113.2:53642
05:36:59 203.0.113.2:53642
desk$ ping -c 1 -W 1 10.9.0.1 | grep "bytes from"
64 bytes from 10.9.0.1: icmp_seq=1 ttl=64 time=28.9 ms
isp1$ ping -c 1 -W 1 10.9.0.1 | tail -n 2
1 packets transmitted, 0 received, 100% packet loss, time 0ms
```

One endpoint, and it stays. The copy is worthless. (In the file, `new.pub` has to take the place of the old key, too. You have just seen why.) And the question that remains is the more important one: how did somebody get at this file?

### The VPN machine gets its updates first

A VPN machine is a door to the whole company, and it must be open to the whole internet. That makes it the most attractive machine that you have. Many companies buy one as a finished box, with a web page for the login. And in the last years, exactly these boxes were broken into again and again, without any password.

The American agency CISA keeps a public list of holes that are *really being used* by attackers at this moment. It is a file that you can ask. This was the answer on 29 December 2026, for some well-known makers of such boxes:

```text
$ curl -sS https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json -o kev.json
$ jq -r '.vulnerabilities[] | [.dateAdded, .cveID, .vendorProject, .product] | @tsv' kev.json | grep -E "Connect Secure|NetScaler|SSLVPN|FortiOS|PAN-OS" | sort -r | head -n 6
2026-12-10      CVE-2026-0342   Palo Alto Networks      PAN-OS
2026-11-06      CVE-2026-19868  SonicWall       SonicOS SSLVPN
2026-10-30      CVE-2026-118527 Ivanti  Connect Secure
2026-10-30      CVE-2026-111357 Ivanti  Connect Secure
2026-10-14      CVE-2026-0322   Palo Alto Networks      PAN-OS
2026-10-13      CVE-2026-104935 Ivanti  Connect Secure
```

Six entries in less than three months. So:

- **Know what you have.** Which box, which version, and who gets the maker's mails about security? If it is a person who left in October, nobody gets them. Let the command above run every day, with the names of your own machines.
- **Decide beforehand that you may switch it off.** In January 2024, two such holes in one product were used before there was a repair. CISA finally [ordered the American federal agencies](https://www.cisa.gov/news-events/directives/supplemental-direction-v1-ed-24-01-mitigate-ivanti-connect-secure-and-ivanti-policy-secure) to disconnect these boxes within two days, and to connect them again only after they had been set up from zero. Who in your company may take this decision, on a Friday evening?
- **An update closes the hole. It doesn't throw anybody out.** In October 2023, a hole in another product gave away the *sessions* of people who were logged in. Whoever had such a session stayed inside after the update, without a password and without a second factor. The [advice](https://www.tenable.com/blog/cve-2023-4966-citrixbleed-invalidate-sessions-to-prevent-compromise) was: update first, and then end all sessions. That is a good habit after every such update.
- **Show as little as possible.** The page for the *settings* of the box doesn't belong on the internet, only the door itself. WireGuard is pleasant here. It doesn't answer a stranger at all. (Let your firewall throw away all other UDP packets just as silently. If the ports beside it say "closed", the one that says nothing stands out in every scan.) But it needs its updates, too. They come with the kernel.
- **Somebody will come through one day.** Whoever comes out of the tunnel should reach what they need for their work, and not the whole company. This is a zone of its own, and [the lesson about zones](/networking/design/who-may-talk-to-whom/) shows how to build it.

### For comparison: a tunnel without a lock

GRE between the office's router and web. No keys, two commands on each side:

```text
gw$ ip link add gre1 type gre local 203.0.113.2 remote 192.0.2.80
gw$ ip link set gre1 up
web$ ip link add gre1 type gre local 192.0.2.80 remote 203.0.113.2
web$ ip link set gre1 up
```

(Build the lab again first: `fix`, then `extra tunnel`, without starting WireGuard.) There is no peer's list here, but the other walls are the same: a route into the tunnel, somebody who passes on, and a way back. What is missing until `ping 10.20.0.1` works on the laptop? Three machines need a route, and one of them also needs a switch turned on. Try it before you look.

<details class="solution" markdown="1">
<summary>Three routes and one switch</summary>

```text
laptop$ ping -c 1 -W 1 10.20.0.1
From 203.0.113.1 icmp_seq=1 Destination Net Unreachable
gw$ ip route add 10.20.0.0/16 dev gre1
web$ ip route add 192.168.10.0/24 dev gre1
core$ ip route add 192.168.10.0/24 via 10.20.0.254
web$ sysctl -w net.ipv4.ip_forward=1
laptop$ ping -c 1 -W 2 10.20.0.1
64 bytes from 10.20.0.1: icmp_seq=1 ttl=61 time=35.3 ms
laptop$ curl -sS -m 5 http://10.20.0.1/
<h1>Harbor's stock list</h1>
```

At first the provider answers, so gw has sent the packet to the internet and not into the tunnel. Then web needs the way back into the tunnel, and core has to know that the office is behind web. And web is a server, not a router: it throws away what is not for itself until `ip_forward` is 1. All three routes can be right, and the ping stays silent.

</details>

And on the way, this can be read by everyone:

```text
web$ tcpdump -t -n -i eth0 ip proto 47
IP 203.0.113.2 > 192.0.2.80: GREv0, length 88: IP 192.168.10.20 > 10.20.0.1: ICMP echo request, seq 1, length 64
IP 192.0.2.80 > 203.0.113.2: GREv0, length 88: IP 10.20.0.1 > 192.168.10.20: ICMP echo reply, seq 1, length 64
IP 203.0.113.2 > 192.0.2.80: GREv0, length 128: IP 192.168.10.20.45988 > 10.20.0.1.80: Flags [P.] ... length 72: HTTP: GET / HTTP/1.1
```

Inner addresses, inner ports, and even the page that was asked for.

## Practise: which wall is it?

Build the lab again (`fix`, `extra tunnel`, `start tunnel`), and make sure that `curl http://10.20.0.1/` works on the laptop. Save this as `hide-tunnel.sh`, next to `netlab.sh`. It breaks one of six things and does not tell you which:

```bash
run="sudo ./netlab.sh run"
case $((RANDOM % 6)) in
  0) $run web sh -c 'umask 077; wg genkey > /tmp/k; wg set wg0 private-key /tmp/k' ;;
  1) $run gw nft insert rule inet filter forward udp dport 51820 drop ;;
  2) $run laptop sh -c 'wg set wg0 peer $(wg show wg0 peers) allowed-ips 10.9.0.1/32' ;;
  3) $run web sysctl -w net.ipv4.ip_forward=0 ;;
  4) $run core ip route del 10.9.0.0/24; $run db ip route flush cache ;;
  5) $run web sh -c 'wg set wg0 peer $(wg show wg0 peers) allowed-ips 10.9.0.3/32' ;;
esac > /dev/null
```

Start with two pings on the laptop, to 10.9.0.1 (the other end of the tunnel) and to 10.20.0.1 (db). These two already cut the six into two groups. Find the place, repair it, and prove it.

<details class="solution" markdown="1">
<summary>How to tell the six apart</summary>

**Both pings are silent.** Then the tunnel itself has a problem. Watch on web with `tcpdump -t -n -i any 'udp port 51820 or icmp'`, and ping again:

| What web sees | So | The repair |
| --- | --- | --- |
| Nothing comes in on `eth0` | Something on the way throws the envelopes away. On `gw`, `nft -a list ruleset` shows a rule for port 51820 | `nft delete rule inet filter forward handle NUMBER` |
| Packets come in. Web sends one with 148 bytes, again and again, and never gets one with 92 | A handshake that nobody answers: the keys do not fit. `wg show` on both sides: the laptop's peer is not web's public key | On the laptop, remove the old peer (`wg set wg0 peer OLD remove`), and add the new one with endpoint and list |
| Packets come in, and web even confirms them (32 bytes). But no ping appears on `wg0` | The key fits, and the *inner* sender is not allowed. On web, `wg show` says `allowed ips: 10.9.0.3/32` | On web: `wg set wg0 peer KEY allowed-ips 10.9.0.2/32` |

**10.9.0.1 answers, and 10.20.0.1 does not.** Then the tunnel is fine, and it is about one of the other walls:

| What you see | So | The repair |
| --- | --- | --- |
| On the laptop: `Required key not available` | The laptop's list for web lacks 10.20.0.0/16 | On the laptop: `wg set wg0 peer KEY allowed-ips 10.9.0.1/32,10.20.0.0/16` |
| On web: in on `wg0`, and not out on `eth2` | Web does not pass on | On web: `sysctl -w net.ipv4.ip_forward=1` |
| On web: in on `wg0`, out on `eth2`, and no answer. On db: it answers, and 10.20.0.253 says "unreachable" | `core` does not know the way back | On core: `ip route add 10.9.0.0/24 via 10.20.0.254` (see the note below) |

**The proof** is always the same: `curl http://10.20.0.1/` on the laptop, and not only a ping.

Two traps. After web has got a new key, the laptop's `latest handshake` still looks fresh for a minute or two. It tells of the past. If in doubt, compare the keys at once. And the script makes db forget something (`ip route flush cache`): core may have told it earlier, "send this to web directly, it is next to you". db remembers such a hint for five minutes, and in this time everything works although core's route is gone. So a network can look healthy for five minutes because somebody still remembers.

</details>

## Build it by hand

You will build WireGuard's idea: packing, sealing, peers with their addresses, and moving house. The encryption is only hinted at. It is about 90 lines. Put the five pieces into one file in this order, and it runs. (The function of Build 4 belongs to the class `Tunnel`, so it is indented.) The complete program below is the same, with the last lines of Build 5 inside `if __name__ == "__main__":`.

### Build 1: Packets, and a seal

```python
import hashlib
from dataclasses import dataclass, field
from ipaddress import ip_address, ip_network


@dataclass(frozen=True)
class Packet:
    src: str
    dst: str
    content: object
    size: int                                        # everything, headers included


def scramble(key: str, text: str) -> str:
    """Stands for real encryption. Without the key, nobody can read or make it."""
    return hashlib.sha256((key + text).encode()).hexdigest()[:16]


@dataclass(frozen=True)
class Sealed:
    number: int
    inner: Packet                                    # nobody but the receiver may look in here
    seal: str
```

### Build 2: What I know about a peer

```python
@dataclass
class Peer:
    name: str
    key: str                                         # shared by exactly these two
    allowed: list[str]                               # these inner addresses belong to this peer
    endpoint: str | None = None                      # where it was last seen, outside
    sent: int = 0
    highest: int = 0
```

### Build 3: Packing

```python
EXTRA = 60                                           # IPv4 20, UDP 8, WireGuard 32


@dataclass
class Tunnel:
    outside: str
    peers: list[Peer]
    log: list[str] = field(default_factory=list)

    def owner(self, address: str) -> Peer | None:
        """The longest prefix wins, as in a routing table."""
        fits = [(ip_network(net).prefixlen, i) for i, p in enumerate(self.peers) for net in p.allowed if ip_address(address) in ip_network(net)]
        return self.peers[max(fits)[1]] if fits else None

    def pack(self, p: Packet) -> Packet | str:
        peer = self.owner(p.dst)
        if not peer:
            return "no peer is responsible for this address"
        if not peer.endpoint:
            return f"I do not know where {peer.name} is"
        peer.sent += 1
        return Packet(self.outside, peer.endpoint, Sealed(peer.sent, p, scramble(peer.key, f"{peer.sent}{p}")), p.size + EXTRA)
```

### Build 4: Unpacking, with four questions

```python
    def unpack(self, outer: Packet) -> Packet | str:
        s = outer.content
        peer = next((p for p in self.peers if scramble(p.key, f"{s.number}{s.inner}") == s.seal), None)
        if not peer:
            return "silence (not sealed with any key that I know)"
        if s.number <= peer.highest:
            return "silence (I have had this one already)"
        if self.owner(s.inner.src) is not peer:
            return f"silence ({peer.name} may not send as {s.inner.src})"
        peer.highest = s.number
        if peer.endpoint != outer.src:
            self.log.append(f"{peer.name} is now at {outer.src}")
            peer.endpoint = outer.src
        return s.inner
```

### Build 5: Use it

```python
def show(label: str, result: Packet | str) -> None:
    print(f"  {label:34}{result if isinstance(result, str) else f'{result.src} to {result.dst}, {result.size} bytes'}")


office = Tunnel("192.0.2.80", [Peer("ann", "k-ann", ["10.9.0.2/32"]), Peer("ben", "k-ben", ["10.9.0.3/32"])])
ann = Tunnel("198.51.100.7", [Peer("office", "k-ann", ["10.9.0.0/24", "10.20.0.0/16"], "192.0.2.80")])

print("ann asks the database")
inner = Packet("10.9.0.2", "10.20.0.1", "hello", 84)
outer = ann.pack(inner)
show("on the internet:", outer)
show("unpacked in the office:", office.unpack(outer))
show("the same packet once more:", office.unpack(outer))

print("the way back")
show("before ben has ever called:", office.pack(Packet("10.20.0.1", "10.9.0.3", "hi", 84)))
show("to ann:", office.pack(Packet("10.20.0.1", "10.9.0.2", "hi", 84)))

print("ann changes from the café's Wi-Fi to her phone")
ann.outside = "203.0.113.77"
office.unpack(ann.pack(inner))
print("  the office notes:", office.log[-1])
show("the next answer goes to:", office.pack(Packet("10.20.0.1", "10.9.0.2", "hi", 84)))

print("not everything gets in")
eve = Tunnel("198.51.100.66", [Peer("office", "k-eve", ["0.0.0.0/0"], "192.0.2.80")])
show("eve, without a proper key:", office.unpack(eve.pack(Packet("10.9.0.2", "10.20.0.1", "x", 84))))
show("ann, pretending to be ben:", office.unpack(ann.pack(Packet("10.9.0.3", "10.20.0.1", "x", 84))))
show("ann to a web site:", ann.pack(Packet("10.9.0.2", "203.0.113.10", "x", 84)))

print("large packets, on a way that takes 1,500 bytes")
for size in (1440, 1441, 1500):
    print(f"  {size} inside are {ann.pack(Packet('10.9.0.2', '10.20.0.1', 'x', size)).size} outside{'' if size + EXTRA <= 1500 else ': too big'}")
```

### Check it

```text
ann asks the database
  on the internet:                  198.51.100.7 to 192.0.2.80, 144 bytes
  unpacked in the office:           10.9.0.2 to 10.20.0.1, 84 bytes
  the same packet once more:        silence (I have had this one already)
the way back
  before ben has ever called:       I do not know where ben is
  to ann:                           192.0.2.80 to 198.51.100.7, 144 bytes
ann changes from the café's Wi-Fi to her phone
  the office notes: ann is now at 203.0.113.77
  the next answer goes to:          192.0.2.80 to 203.0.113.77, 144 bytes
not everything gets in
  eve, without a proper key:        silence (not sealed with any key that I know)
  ann, pretending to be ben:        silence (ann may not send as 10.9.0.3)
  ann to a web site:                no peer is responsible for this address
large packets, on a way that takes 1,500 bytes
  1440 inside are 1500 outside
  1441 inside are 1501 outside: too big
  1500 inside are 1560 outside: too big
```

- Every refusal is "silence". The reasons in brackets are something that only the program knows. In real life you would see nothing.
- Ann does not have to log in again after changing networks. One correct packet is enough.
- "ann to a web site" fails, because this address is in nobody's list. This is a split tunnel.
- **Break it on purpose:** in `unpack`, remove the question about `owner`. Ann can now send as Ben. If the database trusts addresses, she can give it orders in his name. (She can't read the answers. They go to 10.9.0.3, and for *sending*, the list still says that this is Ben.)

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Real WireGuard fills the inner packet up to a multiple of 16 bytes (but never beyond the MTU of its card). Add it, and compare with the capture above. (84 bytes become 96, and 156 outside. 128 of them are the contents of UDP, just as in the capture.)
2. Give Ann a second peer, a branch office with 10.20.5.0/24, while the main office has 10.20.0.0/16. Which way does a packet to 10.20.5.1 take? (To the branch. The longest prefix wins, here too. 10.20.6.1 goes to the main office.)
3. In the lab, connect the *whole office* with the company, so that `desk` can open `http://10.20.0.1/` without having WireGuard. The tunnel then ends on `gw`. (`desk` gets the stock list. `traceroute` shows three steps: 192.168.10.1, 10.9.0.1, 10.20.0.1. And in db's log stands desk's real address, 192.168.10.30.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
# 1: the inner packet is filled up to a multiple of 16 bytes
class Filled(Tunnel):
    def pack(self, p: Packet) -> Packet | str:
        outer = super().pack(p)
        if isinstance(outer, str):
            return outer
        filled = -(-p.size // 16) * 16                   # 84 becomes 96
        return Packet(outer.src, outer.dst, outer.content, filled + EXTRA)


print("\nfilled up")
ann = Filled("198.51.100.7",
             [Peer("office", "k-ann", ["10.20.0.0/16"], "192.0.2.80")])
outer = ann.pack(Packet("10.9.0.2", "10.20.0.1", "ping", 84))
print("  84 bytes become", outer.size, "outside,", outer.size - 28,
      "of them are the contents of UDP")

# 2: a second peer, whose addresses lie inside those of the first
ann.peers.append(Peer("branch", "k-branch", ["10.20.5.0/24"], "192.0.2.99"))
print("\ntwo peers")
for dst in ("10.20.5.1", "10.20.6.1"):
    show(f"to {dst}:", ann.pack(Packet("10.9.0.2", dst, "x", 84)))
```

For the third one, start with `fix`, `extra tunnel` and `start tunnel`. The router becomes a second peer of web. Its list on web contains not only its tunnel address, but also the office behind it. On `gw`:

```text
gw$ umask 077; wg genkey > /tmp/gw.key
gw$ ip link add wg0 type wireguard
gw$ ip addr add 10.9.0.3/24 dev wg0
gw$ wg set wg0 private-key /tmp/gw.key
gw$ wg set wg0 peer WEBS-PUBLIC-KEY endpoint 192.0.2.80:51820 allowed-ips 10.9.0.1/32,10.20.0.0/16
gw$ ip link set wg0 up
gw$ ip route add 10.20.0.0/16 dev wg0
```

Then the other end, and the way back:

```text
web$ wg set wg0 peer GWS-PUBLIC-KEY allowed-ips 10.9.0.3/32,192.168.10.0/24
web$ ip route add 192.168.10.0/24 dev wg0
core$ ip route add 192.168.10.0/24 via 10.20.0.254
desk$ curl -sS -m 3 http://10.20.0.1/
<h1>Harbor's stock list</h1>
```

These are the four walls again: a route into the tunnel (`gw`), the list (on *both* sides, because web has to accept senders from 192.168.10.0/24), somebody who passes on (`gw` and web do), and the way back (web and `core`). This is called a **site-to-site** VPN, and it is how branch offices are connected.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
send(inner packet):
  peer = whoever has the destination in their list (longest prefix)
  outer = from me, to the peer's last known address,
          content: number, encrypted(inner packet)
  send outer through the real card

receive(outer packet):
  cannot be decrypted with any peer's key?     say nothing
  this number has been here before?            say nothing
  inner sender is not in this peer's list?     say nothing
  remember the outer sender as the peer's address
  route the inner packet
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import hashlib
from dataclasses import dataclass, field
from ipaddress import ip_address, ip_network


@dataclass(frozen=True)
class Packet:
    src: str
    dst: str
    content: object
    size: int                                        # everything, headers included


def scramble(key: str, text: str) -> str:
    """Stands for real encryption. Without the key, nobody can read or make it."""
    return hashlib.sha256((key + text).encode()).hexdigest()[:16]


@dataclass(frozen=True)
class Sealed:
    number: int
    inner: Packet                                    # nobody but the receiver may look in here
    seal: str


@dataclass
class Peer:
    name: str
    key: str                                         # shared by exactly these two
    allowed: list[str]                               # these inner addresses belong to this peer
    endpoint: str | None = None                      # where it was last seen, outside
    sent: int = 0
    highest: int = 0


EXTRA = 60                                           # IPv4 20, UDP 8, WireGuard 32


@dataclass
class Tunnel:
    outside: str
    peers: list[Peer]
    log: list[str] = field(default_factory=list)

    def owner(self, address: str) -> Peer | None:
        """The longest prefix wins, as in a routing table."""
        fits = [(ip_network(net).prefixlen, i) for i, p in enumerate(self.peers) for net in p.allowed if ip_address(address) in ip_network(net)]
        return self.peers[max(fits)[1]] if fits else None

    def pack(self, p: Packet) -> Packet | str:
        peer = self.owner(p.dst)
        if not peer:
            return "no peer is responsible for this address"
        if not peer.endpoint:
            return f"I do not know where {peer.name} is"
        peer.sent += 1
        return Packet(self.outside, peer.endpoint, Sealed(peer.sent, p, scramble(peer.key, f"{peer.sent}{p}")), p.size + EXTRA)

    def unpack(self, outer: Packet) -> Packet | str:
        s = outer.content
        peer = next((p for p in self.peers if scramble(p.key, f"{s.number}{s.inner}") == s.seal), None)
        if not peer:
            return "silence (not sealed with any key that I know)"
        if s.number <= peer.highest:
            return "silence (I have had this one already)"
        if self.owner(s.inner.src) is not peer:
            return f"silence ({peer.name} may not send as {s.inner.src})"
        peer.highest = s.number
        if peer.endpoint != outer.src:
            self.log.append(f"{peer.name} is now at {outer.src}")
            peer.endpoint = outer.src
        return s.inner


def show(label: str, result: Packet | str) -> None:
    print(f"  {label:34}{result if isinstance(result, str) else f'{result.src} to {result.dst}, {result.size} bytes'}")


if __name__ == "__main__":
    office = Tunnel("192.0.2.80", [Peer("ann", "k-ann", ["10.9.0.2/32"]), Peer("ben", "k-ben", ["10.9.0.3/32"])])
    ann = Tunnel("198.51.100.7", [Peer("office", "k-ann", ["10.9.0.0/24", "10.20.0.0/16"], "192.0.2.80")])

    print("ann asks the database")
    inner = Packet("10.9.0.2", "10.20.0.1", "hello", 84)
    outer = ann.pack(inner)
    show("on the internet:", outer)
    show("unpacked in the office:", office.unpack(outer))
    show("the same packet once more:", office.unpack(outer))

    print("the way back")
    show("before ben has ever called:", office.pack(Packet("10.20.0.1", "10.9.0.3", "hi", 84)))
    show("to ann:", office.pack(Packet("10.20.0.1", "10.9.0.2", "hi", 84)))

    print("ann changes from the café's Wi-Fi to her phone")
    ann.outside = "203.0.113.77"
    office.unpack(ann.pack(inner))
    print("  the office notes:", office.log[-1])
    show("the next answer goes to:", office.pack(Packet("10.20.0.1", "10.9.0.2", "hi", 84)))

    print("not everything gets in")
    eve = Tunnel("198.51.100.66", [Peer("office", "k-eve", ["0.0.0.0/0"], "192.0.2.80")])
    show("eve, without a proper key:", office.unpack(eve.pack(Packet("10.9.0.2", "10.20.0.1", "x", 84))))
    show("ann, pretending to be ben:", office.unpack(ann.pack(Packet("10.9.0.3", "10.20.0.1", "x", 84))))
    show("ann to a web site:", ann.pack(Packet("10.9.0.2", "203.0.113.10", "x", 84)))

    print("large packets, on a way that takes 1,500 bytes")
    for size in (1440, 1441, 1500):
        print(f"  {size} inside are {ann.pack(Packet('10.9.0.2', '10.20.0.1', 'x', size)).size} outside{'' if size + EXTRA <= 1500 else ': too big'}")
```

</div>
</div>

## When it breaks

Work from the inside to the outside, or the other way round, but never both at once:

| Question | How to check | If not: the repair |
| --- | --- | --- |
| Does the packet go into the tunnel? | `ip route get 10.20.0.1` says `dev wg0` | If it says `via ... dev eth0`, the line is missing: `ip route add 10.20.0.0/16 dev wg0`. If it says `dev eth0` without a `via`, the local network has the same addresses: [a longer prefix](#the-address-that-exists-twice) |
| Does a peer own the address? | `ping` says "Required key not available" | Add it to this peer's AllowedIPs |
| Does something leave the real card? | `tcpdump -i eth0 udp port 51820` | The endpoint is missing or wrong, or its route leads into the tunnel: add the exception |
| Does it arrive at the other end? | The same there | Open UDP 51820 in the firewall, forward the port in the router |
| Does the other end accept it? | An answer leaves, and `latest handshake` is fresh | Compare the public keys on both sides. And has the clock of the calling side gone back? A greeting that is older than the last one gets no answer |
| Does it let the inner address in? | The handshake is fresh, but `tcpdump -i wg0` there shows nothing | The sender is not in the AllowedIPs *over there* |
| Is it passed on? | It comes in on `wg0` and does not go out on another card | `sysctl -w net.ipv4.ip_forward=1`, and look at the forward rules |
| Does the answer find its way back? | tcpdump on the target: does the answer leave, and to whom? | A route to 10.9.0.0/24 on the *target's* router |
| Small works, large hangs | `ping -M do -s 1392`, then less | Lower the MTU on both ends: the road's minus 60, or minus 80 over IPv6 |
| It works, then sleeps, then works | Only after a silence, and only from outside to inside | `persistent-keepalive 25` on the side behind the NAT |
| It is bad for one person only, all day, everywhere | `watch wg show wg0 endpoints`: the address of this peer jumps | [Two machines have the same key](#the-same-key-in-two-places). A new pair for this device, the old one out |
| A removed device is in again | It is in the file | [Take it out of the file](#a-laptop-is-lost), then `wg syncconf` |

The way back is forgotten most often. The database gets a question from 10.9.0.2. Does *its* default router know that this address is behind the VPN server?

## The paper behind this

{% include paper.html id="donenfeld-2017" %}

## Check yourself

<details class="check">
<summary>A phone was stolen on Friday. You removed its key with <code>wg set ... remove</code>, and tested it: no connection. On Tuesday the phone is connected again. Nobody has changed anything. How is that possible?</summary>
<p>The machine, or only the tunnel, was started again in between, and it read the old file. Take the key out of the file, then <code>wg syncconf</code>. And the test should have been: restart the tunnel, and then look.</p>
</details>

<details class="check">
<summary>Your maker has published an update for a hole in your VPN box, and you have installed it within an hour. The hole was known for three weeks. Are you finished?</summary>
<p>No. In these three weeks, somebody could have got in, and an update doesn't throw anybody out. End all sessions, change the passwords and keys that were on the box, and read its log of those weeks: who was there, from where, at what time?</p>
</details>

<details class="check">
<summary>The VPN is up. <code>ping 10.20.0.1</code> works. The wiki page at 10.20.0.1 loads up to the title and then hangs. What is it, and how do you prove it?</summary>
<p>The MTU. Small packets get through, and full ones do not. <code>ping -M do -s 1300</code> gets its answer, and <code>-s 1392</code>, which should just fit into a tunnel with an MTU of 1,420, does not. (<code>-s 1472</code> proves nothing. It never fits.) Lower the MTU of the tunnel card, or let the router change the MSS.</p>
</details>

<details class="check">
<summary><code>wg show</code> says: "transfer: 0 B received, 4.2 KiB sent", and no line with a handshake. What do you know?</summary>
<p>You are sending, and nothing comes back. The address or port is wrong, something blocks UDP, or the other side does not know your key. It would be silent in all three cases. Look with tcpdump on the other side to see whether anything arrives.</p>
</details>

<details class="check">
<summary>At home everything works, but in a certain hotel the company's server 192.168.1.10 cannot be reached. Other company addresses can. Why?</summary>
<p>The hotel's Wi-Fi uses 192.168.1.0/24 itself. The laptop thinks 192.168.1.10 is next door. <code>ip route get 192.168.1.10</code> shows the Wi-Fi card. A more specific route for this one address into the tunnel helps.</p>
</details>

<details class="check">
<summary>Two offices are joined with GRE. The auditor asks whether customer data is safe on the way. What do you say?</summary>
<p>No. GRE does not encrypt. Anyone on the way can read everything that is not already encrypted by itself. Put it inside IPsec, or replace it with WireGuard.</p>
</details>
