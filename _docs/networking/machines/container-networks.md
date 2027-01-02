---
title: "Container networks"
description: Build a container's network by hand, one cable and one rule at a time, and you will never again wonder why a port cannot be reached.
level: Advanced
time: 85 min
prereqs:
  - /networking/ip/nat/
  - /networking/link/switching/
  - /networking/machines/firewalls/
  - /networking/machines/tunnels-and-vpns/
next:
  - /networking/machines/cloud-networks/
  - /networking/design/topologies/
  - /networking/diagnosis/cannot-connect/
---

## The problem

You start a web server in a container. Its log says: "listening on port 80". You open `http://localhost` in the browser. *Connection refused.*

You go into the container and try it there: it works. You start a second container that should talk to the first. You tell it `localhost:80`, and it gets *Connection refused* too.

Everything is running on the same computer. **Why does everyone here mean something different by "localhost"?**

## Building the idea

### Step 1: A computer inside the computer

A **container** is not a small computer. It is an ordinary program to which the kernel shows a different picture of the world: other files, other processes and **another network**.

The network part is called a **network namespace**. Each one has its own cards, its own addresses, its own routing table, its own firewall and its own ports. And its own `127.0.0.1`!

This answers the riddle. `localhost` always means "in this namespace". The browser looks in the computer's, and the second container in its own. The web server is in a third one.

By the way: [our lab](/networking/foundations/the-lab/) consists of exactly this. Every one of its machines is a namespace.

### Step 2: A cable

A fresh namespace has no connection to anywhere. It needs a cable. The kernel has virtual ones, always in pairs: a **veth pair**. What goes in at one end comes out at the other. One end goes into the container and is called `eth0` there. The other end stays outside.

With several containers you need a switch. The kernel has this too: a [bridge](/networking/link/switching/). All outer ends are plugged into it. With Docker, it is called `docker0`.

Now the containers can talk to each other.

### Step 3: Out into the world

The bridge gets an address too, for example 172.17.0.1. For the containers, this is the default router. So the computer itself is the router between the bridge and its real card. It has to be allowed to pass on packets (`ip_forward`).

But nobody outside knows 172.17.0.2. You know the solution: [NAT](/networking/ip/nat/). The computer puts its own address over it.

### Step 4: In from the world

In the other direction, it is just as with your router at home. Nobody can simply come in. You have to **publish** a port: `docker run -p 8080:80`. This is a port forwarding rule and nothing else. "What arrives at my port 8080 goes to 172.17.0.2, port 80."

Two traps are waiting here.

**The program listens only on 127.0.0.1.** Many programs do this by default. In the container this means: only for the container itself. The forwarded packet arrives at `eth0` and is refused. It must listen on `0.0.0.0`.

**The rule stands before your firewall.** The destination is rewritten in prerouting. After that, the packet takes the *forward* path. Your rule in *input*, "port 8080 only from the office", never sees it. Many databases have been open to the world because of this. If a port is only for yourself, publish it like this: `-p 127.0.0.1:8080:80`.

### Step 5: By name

Containers come and go, and with each start they may get a different address. So they call each other by name. Docker runs a small DNS server for this, at 127.0.0.11 inside each container. It works on networks that you have created yourself, not on the default one. (One catch: a program that asks for the name only at its start keeps the old address after an update. nginx does that. [How to notice it, and what helps](/networking/machines/load-balancers/#the-name-that-is-asked-for-only-once).)

### Step 6: On many computers

In a cluster with a hundred computers, a container on one should reach a container on another. There are two ways:

- **Routing**: each computer gets its own range, such as 10.244.1.0/24. All routers learn which range is where, for example with [BGP](/networking/ip/bgp/). No packing, full speed. But the network has to play along.
- **Overlay**: each packet is put, as it is, into another packet, which goes from one computer to the other. You know this from the page about [tunnels](/networking/machines/tunnels-and-vpns/). Here it is usually **VXLAN**. The network underneath does not notice anything. It costs 50 bytes per packet, and so there are MTU problems.

**Kubernetes** demands only this: every **pod** (a group of containers that share one namespace) has its own address, and every pod can reach every other without NAT. How that is done is up to a plug-in (CNI).

And because pods come and go, there is the **Service**: an address that never changes and behind which there is no machine at all. A rule in the kernel of *every* computer replaces it with the address of a living pod. It is a [load balancer](/networking/machines/load-balancers/) without a box. So do not be surprised if you cannot ping it.

## What people get wrong

- **"localhost is my computer."** It is this namespace.
- **"The port is open in the container, so I can reach it from outside."** Only if it is published and the program listens on 0.0.0.0.
- **"EXPOSE in the Dockerfile opens the port."** It is a note for the reader and opens nothing. (Only `docker run -P`, with a capital P, acts on it. It publishes every port that is noted there, for everybody, under a number that Docker picks.)
- **"My firewall protects the published ports."** Not in input. Test it from another machine.
- **"Container networks are a special technology."** Bridge, veth, NAT, routes, VXLAN. You know everything already.

## Try it yourself

{% include viz.html type="net-scene" group="container" title="A network inside a computer" %}

1. In the first story, which addresses does `web` see? How many times has the source been rewritten, if there is another router with NAT?
2. In the second, why does the first try say "refused" and not "timed out"?
3. In the third, count the headers. Where do the 50 bytes come from?

## See it for real

You will now do by hand what Docker does when it starts a container. All of it happens on the lab's laptop, and nothing has to be installed. At the end you have a working network, and you have seen what each missing piece looks like from outside.

**One important thing first:** open one shell with `sudo ./netlab.sh shell laptop`, and stay in it. The two containers belong to this shell, and no other shell can enter them. (When you are done, stop the program with `kill %1`, and type `ip netns del a; ip netns del b`. As long as a program runs in a container, the container stays. Later there is a third one on `desk`, `d`, and the same is true for it. If you have forgotten it, `sudo ip netns del a` on your own computer removes the empty name that is left.)

The program that will run in the containers says who it is, and who is asking. Save it as `/tmp/hello.py`:

```py
# hello.py NAME ADDRESS PORT: a web server that says who it is, and who asks.
# If you ask it for /film, three million letters follow.
import socketserver
import sys

name, address, port = sys.argv[1:]


class Hello(socketserver.StreamRequestHandler):
    def handle(self):
        question = self.rfile.readline()
        while self.rfile.readline().strip():
            pass                                      # the rest of the question
        text = f"hello from {name}, you are {self.client_address[0]}\n"
        self.wfile.write(b"HTTP/1.0 200 OK\r\n\r\n" + text.encode())
        if b"/film" in question:
            self.wfile.write(b"x" * 3_000_000)


socketserver.TCPServer.allow_reuse_address = True
socketserver.ThreadingTCPServer((address, int(port)), Hello).serve_forever()
```

### An empty world and a cable

```text
laptop$ ip link add box0 type bridge
laptop$ ip addr add 172.17.0.1/24 dev box0
laptop$ ip link set box0 up
```

This is the switch, with an address of its own. Now the first container: a namespace, a cable into it, an address and a route.

```text
laptop$ ip netns add a
laptop$ ip -n a link set lo up
laptop$ ip link add v-a type veth peer name eth0 netns a
laptop$ ip link set v-a master box0 up
laptop$ ip -n a addr add 172.17.0.2/24 dev eth0
laptop$ ip -n a link set eth0 up
laptop$ ip -n a route add default via 172.17.0.1
```

`ip -n a` means "do it inside `a`". Do the same seven steps once more for `b`, with `v-b` and 172.17.0.3. From here on, `a$` in front of a command means that it runs inside `a`: type `ip netns exec a` before it. What does the world look like from in there?

```text
a$ ip -br addr
lo               UNKNOWN        127.0.0.1/8 ::1/128
eth0@if3         UP             172.17.0.2/24 fe80::2816:e6ff:fe48:27db/64
a$ ip route
default via 172.17.0.1 dev eth0
172.17.0.0/24 dev eth0 proto kernel scope link src 172.17.0.2
laptop$ bridge link
3: v-a@box0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 master box0 state forwarding priority 32 cost 2
4: v-b@box0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 master box0 state forwarding priority 32 cost 2
```

Two cards, two routes, and nothing of the laptop's own network to be seen. Start the program in `a`, and ask from three places:

```text
a$ python3 /tmp/hello.py a 0.0.0.0 80 &
b$ curl -s http://172.17.0.2/
hello from a, you are 172.17.0.3
b$ curl -sS http://localhost/
curl: (7) Failed to connect to localhost port 80 after 22 ms: Couldn't connect to server
laptop$ curl -sS http://localhost/
curl: (7) Failed to connect to localhost port 80 after 12 ms: Couldn't connect to server
laptop$ curl -s http://172.17.0.2/
hello from a, you are 172.17.0.1
```

This is the riddle from the beginning. `localhost` is refused in `b` and on the laptop, because in *their* worlds nothing listens on port 80. With its address, `a` can be reached from both.

### No way out: find it, repair it, prove it, twice

```text
a$ curl -sS -m 3 http://192.0.2.80/
curl: (28) Connection timed out after 3003 milliseconds
```

**Find it.** Think of the way: from `a` through the cable to 172.17.0.1, which is the laptop. The laptop has to pass the packet on, and by default a computer does not do that:

```text
laptop$ sysctl net.ipv4.ip_forward
net.ipv4.ip_forward = 0
laptop$ sysctl -w net.ipv4.ip_forward=1
net.ipv4.ip_forward = 1
```

The first repair. Now the same question again, while a second terminal watches the laptop's real card with `tcpdump -t -n -i eth0 tcp port 80`:

```text
a$ curl -sS -m 3 http://192.0.2.80/
curl: (28) Connection timed out after 3003 milliseconds
laptop$ tcpdump -t -n -i eth0 tcp port 80
IP 172.17.0.2.33410 > 192.0.2.80.80: Flags [S] ... length 0
IP 172.17.0.2.33410 > 192.0.2.80.80: Flags [S] ... length 0
```

Still nothing, but it is a different fault now. The packets do go out. Look at the sender: 172.17.0.2. The web server gets this question and would like to answer, but nobody on the internet knows the way to your private box. So the second repair is NAT, one table with one chain and one rule:

```text
laptop$ nft add table ip box
laptop$ nft 'add chain ip box out { type nat hook postrouting priority srcnat; }'
laptop$ nft add rule ip box out ip saddr 172.17.0.0/24 oifname != box0 masquerade
```

"Whatever comes from the box and does not stay in the box gets my own address." **The proof:**

```text
a$ curl -sS -m 3 http://192.0.2.80/
<h1>Harbor</h1>
```

Two different repairs for one and the same message, "timed out". The capture between them told you that the first one had worked. If you had only looked at `curl`, you might have taken the first repair back.

### Nobody can come in

A colleague at the next desk would like to see the page. (`desk$` is another terminal.)

```text
desk$ curl -sS -m 3 http://192.168.10.20:8080/
curl: (7) Failed to connect to 192.168.10.20 port 8080 after 15 ms: Couldn't connect to server
```

Of course: the laptop itself has nothing on port 8080. Publish it. This is `docker run -p 8080:80`, as a rule:

```text
laptop$ nft 'add chain ip box in { type nat hook prerouting priority dstnat; }'
laptop$ nft add rule ip box in ip daddr 192.168.10.20 tcp dport 8080 dnat to 172.17.0.2:80
desk$ curl -sS -m 3 http://192.168.10.20:8080/
hello from a, you are 192.168.10.30
```

`a` sees the colleague's real address, because only the destination was rewritten. Now ask the laptop who is listening:

```text
laptop$ ss -ltn
State Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
a$ ss -ltn
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 0      5            0.0.0.0:80        0.0.0.0:*
```

**Nobody listens on port 8080 of the laptop.** The list is empty, and still the port is open. It is a rule, and `ss` does not show rules. (With Docker, a small helper program named `docker-proxy` often does stand there as well. It is for the next case.)

```text
laptop$ curl -sS -m 3 http://localhost:8080/
curl: (7) Failed to connect to localhost port 8080 after 15 ms: Couldn't connect to server
```

From the laptop itself, it does not work, and 192.168.10.20 in place of `localhost` doesn't help either. When a connection starts on the computer itself, the kernel looks for such a rewriting rule in *output* and not in prerouting, and there you have none. If something works from outside and not from the machine itself, or the other way round, this is a good first suspect.

### The most common mistake: find it, repair it, prove it

Stop the program in `a` (`kill %1` in the shell where you started it), and start it a little differently. Many programs have this setting from the beginning:

```text
a$ python3 /tmp/hello.py a 127.0.0.1 80 &
desk$ curl -sS -m 3 http://192.168.10.20:8080/
curl: (7) Failed to connect to 192.168.10.20 port 8080 after 12 ms: Couldn't connect to server
```

**Find it.** Go from the inside to the outside, and stop at the first "no":

```text
a$ curl -s http://localhost/
hello from a, you are 127.0.0.1
laptop$ curl -sS -m 3 http://172.17.0.2/
curl: (7) Failed to connect to 172.17.0.2 port 80 after 10 ms: Couldn't connect to server
a$ ss -ltn
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 0      5          127.0.0.1:80        0.0.0.0:*
```

Inside `a` it works. One step further out, on the laptop with the container's own address, it is refused already. So the published port is not to blame, and neither is any firewall. The last command says why: the program listens on 127.0.0.1, which means "only for those who live in here". (If you try it with Docker and `http://localhost:8080/` on your own computer, the same mistake says `Connection reset by peer`. There, `docker-proxy` picks up first, and then finds nobody behind the door.) **Repair it** by letting it listen on all addresses, and **prove it** from the place where it matters, the colleague's desk. (Stop the first program before you start the second, or the port is still taken: `Address already in use`.)

```text
laptop$ kill %1
a$ python3 /tmp/hello.py a 0.0.0.0 80 &
desk$ curl -sS -m 3 http://192.168.10.20:8080/
hello from a, you are 192.168.10.30
```

### The rule that protects nothing

You do not want `desk` to see the page any more. You know [firewalls](/networking/machines/firewalls/), so you forbid port 8080 on the laptop:

```text
laptop$ nft add table inet guard
laptop$ nft 'add chain inet guard input { type filter hook input priority filter; }'
laptop$ nft add rule inet guard input ip saddr 192.168.10.30 tcp dport 8080 counter drop
desk$ curl -sS -m 3 http://192.168.10.20:8080/
hello from a, you are 192.168.10.30
```

**Find it.** The counter says that the rule has never seen a packet:

```text
laptop$ nft list chain inet guard input
table inet guard {
	chain input {
		type filter hook input priority filter; policy accept;
		ip saddr 192.168.10.30 tcp dport 8080 counter packets 0 bytes 0 drop
	}
}
```

You know the reason from the [way through the kernel](/networking/machines/a-packet-in-the-kernel/). At prerouting, the destination is rewritten to 172.17.0.2. So the packet is no longer for the laptop, and takes the path through *forward*. **Repair it** there, with the *new* address and the *new* port, 80 and not 8080:

```text
laptop$ nft 'add chain inet guard forward { type filter hook forward priority filter; }'
laptop$ nft add rule inet guard forward ip saddr 192.168.10.30 ip daddr 172.17.0.2 tcp dport 80 counter drop
desk$ curl -sS -m 3 http://192.168.10.20:8080/
curl: (28) Connection timed out after 3003 milliseconds
b$ curl -sS -m 3 http://172.17.0.2/
hello from a, you are 172.17.0.3
```

**The proof** has two halves: `desk` is shut out, and `b`, who should still get in, does. With Docker, the place for such a rule is the chain `DOCKER-USER`. And if nobody outside should ever see the port, do not publish it to everybody in the first place: `-p 127.0.0.1:8080:80`.

### Two computers, one network

Now a container `d` on *another* computer. On `desk`, in a shell of its own, build a switch `box0` and a container `d` in the same way, with 172.17.0.9. (`d$` means inside `d`, so `ip netns exec d` on `desk`.) Only one thing is different: give this `box0` no address. The two switches will soon be one network, and 172.17.0.1 would then be [there twice](/networking/link/arp/). Both boxes use the range 172.17.0.0/24, and neither knows about the other:

```text
b$ ping -c 1 -W 1 172.17.0.9
PING 172.17.0.9 (172.17.0.9) 56(84) bytes of data.
1 packets transmitted, 0 received, 100% packet loss, time 1ms
```

Each computer gets a VXLAN card. Whatever goes into it is packed into UDP and sent to the other computer. Then the card is plugged into the switch like any cable:

```text
laptop$ ip link add vx42 type vxlan id 42 remote 192.168.10.30 dstport 4789 dev eth0
laptop$ ip link set vx42 master box0 up
desk$ ip link add vx42 type vxlan id 42 remote 192.168.10.20 dstport 4789 dev eth0
desk$ ip link set vx42 master box0 up
b$ ping -c 1 -W 1 172.17.0.9
PING 172.17.0.9 (172.17.0.9) 56(84) bytes of data.
64 bytes from 172.17.0.9: icmp_seq=1 ttl=64 time=1.47 ms

--- 172.17.0.9 ping statistics ---
1 packets transmitted, 1 received, 0% packet loss, time 0ms
rtt min/avg/max/mdev = 1.466/1.466/1.466/0.000 ms
```

Seen on the laptop's real card:

```text
laptop$ tcpdump -n -t -i eth0 udp port 4789
IP 192.168.10.20.47832 > 192.168.10.30.4789: VXLAN, flags [I] (0x08), vni 42
IP 172.17.0.3 > 172.17.0.9: ICMP echo request, id 17486, seq 1, length 64
IP 192.168.10.30.47832 > 192.168.10.20.4789: VXLAN, flags [I] (0x08), vni 42
IP 172.17.0.9 > 172.17.0.3: ICMP echo reply, id 17486, seq 1, length 64
```

tcpdump shows both, the outside and the inside. `vni 42` is the number of this network, the `id` from the command. If it is different on the two sides, or the UDP port is, nothing arrives.

### Small yes, large no: find it, repair it, prove it

`hello.py` also has something large to offer. `/film` is three million letters long. (Virtual cables like to hand on several packets in one piece, which hides this fault. Switch that off first, and `d` behaves like a machine with a real card.)

```text
d$ ethtool -K eth0 tso off gso off
d$ python3 /tmp/hello.py d 0.0.0.0 80 &
b$ curl -sS -m 4 http://172.17.0.9/
hello from d, you are 172.17.0.3
b$ curl -sS -m 4 -o /tmp/film -w '%{size_download} bytes\n' http://172.17.0.9/film
curl: (28) Operation timed out after 4003 milliseconds with 33 bytes received
33 bytes
```

The small page comes at once. From the large one, 33 bytes arrive, the first line, and then nothing. No error message, only the time limit. **Find it** with two pings, one just too large and one just small enough:

```text
b$ ping -c 1 -W 1 -s 1472 172.17.0.9
PING 172.17.0.9 (172.17.0.9) 1472(1500) bytes of data.
1 packets transmitted, 0 received, 100% packet loss, time 1ms
b$ ping -c 1 -W 1 -s 1422 172.17.0.9
PING 172.17.0.9 (172.17.0.9) 1422(1450) bytes of data.
1430 bytes from 172.17.0.9: icmp_seq=1 ttl=64 time=1.14 ms
```

1,450 bytes go through, and 1,500 disappear without a word. (`-s` counts only the contents. 28 bytes of headers are added.) Compare the cards:

```text
laptop$ ip link show vx42
4: vx42: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1450
b$ ip link show eth0
2: eth0@if3: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500
```

The tunnel's card says 1,450, because 50 bytes are needed for the packing: 20 for the outer IP header, 8 for UDP, 8 for VXLAN, and 14 for the *inner* Ethernet header, which travels along. (If the two computers talk over IPv6, it is 70, because that header is 20 bytes longer.) The container's card says 1,500, and knows nothing about the narrow place. All of them are in one [network](/networking/link/ethernet/), so there is no router in between that could say "too big". **Repair it** by telling the containers, on *both* sides:

```text
laptop$ ip -n b link set eth0 mtu 1450
desk$ ip -n d link set eth0 mtu 1450
b$ curl -sS -m 4 -o /tmp/film -w '%{size_download} bytes\n' http://172.17.0.9/film
3000033 bytes
b$ ping -c 1 -W 1 -M do -s 1472 172.17.0.9
PING 172.17.0.9 (172.17.0.9) 1472(1500) bytes of data.
ping: local error: message too long, mtu=1450
1 packets transmitted, 0 received, +1 errors, 100% packet loss, time 0ms
```

**The proof**: all of the film, 3,000,033 bytes. And a packet that is too large now gets an honest error message from the container's own card. In Docker this is a setting of the network: `docker network create -o com.docker.network.driver.mtu=1450 NAME`. (The line `"mtu"` in `/etc/docker/daemon.json` counts only for the default network, `docker0`. The networks that you have created don't look at it.) In Kubernetes it is a setting of the network plug-in.

### Not everybody in one room

Until now, the question was how containers reach each other. Now the other one: **which of them should?** Three containers run on one computer: a shop, its database, and `advert`, a small program from a stranger that shows advertisements. Here they are, all in one network, as most instructions on the internet do it. (For this section, you need a real Docker. All of it was recorded with version 29.)

{% raw %}

```text
$ docker ps --format "{{.Names}}: {{.Networks}} {{.Ports}}"
advert: harbor
shop: harbor 0.0.0.0:8080->80/tcp, [::]:8080->80/tcp
db: harbor
$ docker exec advert nc -w 2 db 5432
stock list: 12 anchors
```

{% endraw %}

The advertising program asks the database for the stock list, and gets it. It isn't broken, and nobody has attacked anything. They are neighbours, and neighbours can talk. But if somebody finds a hole in `advert` one day, they stand directly in front of the database.

A network costs nothing in Docker, so make two: `front` for everybody who has to do with visitors, and `back` for the database. The word `--internal` means "no way out into the world":

```text
$ docker network create front
6da379711d66d62738a3c505f184f3d3acef0132e5b536f41ee7ec94e2314078
$ docker network create --internal back
3b43a0db7e2efa8177c8ad40d1c34d6242a36a1afc13bc8d021d8daa6b2bd881
$ docker network connect back db; docker network disconnect harbor db
$ docker network connect back shop; docker network connect front shop; docker network disconnect harbor shop
$ docker network connect front advert; docker network disconnect harbor advert
$ docker network rm harbor
harbor
```

(You can do this while they run, as here. In a `compose.yaml`, each service gets a line `networks: [front, back]`, and `internal: true` stands under the network.) The shop is in both networks, because it needs both. Now **prove it**. A good proof always has two halves: what must work still works, and what must not work doesn't.

{% raw %}

```text
$ docker ps --format "{{.Names}}: {{.Networks}} {{.Ports}}"
advert: front
shop: back,front 0.0.0.0:8080->80/tcp, [::]:8080->80/tcp
db: back
$ docker exec shop nc -w 2 db 5432
stock list: 12 anchors
$ docker exec advert nc -w 2 db 5432
nc: bad address 'db'
$ docker exec advert nc -w 2 172.20.0.2 5432 || echo 'no answer'
no answer
$ docker exec db nc -w 2 1.1.1.1 80 || echo 'no answer'
no answer
$ curl -s http://127.0.0.1:8080/ | grep title
<title>Welcome to nginx!</title>
```

{% endraw %}

The shop reaches the database, and visitors reach the shop. For `advert`, the name `db` doesn't exist any more, because Docker's DNS server only tells you names from your own networks. But don't let the name alone convince you. A program that wants to do harm uses addresses, and so the third question goes straight to 172.20.0.2. No answer there either. And the fourth: the database can't call anybody in the world, so nobody can make it send the customers away.

Who stops them? Rules that you can read, and the first one has counted both packets of `advert`'s try:

```text
$ sudo iptables -vS DOCKER-INTERNAL
-N DOCKER-INTERNAL
-A DOCKER-INTERNAL ! -s 172.20.0.0/16 -o br-3b43a0db7e2e -c 2 120 -j DROP
-A DOCKER-INTERNAL ! -d 172.20.0.0/16 -i br-3b43a0db7e2e -c 0 0 -j DROP
```

**Three things undo all of this**, and none of them gives you an error message:

- `--network host`: the container has no network of its own. It stands in the computer's, and from there, every room is open.
- The file `/var/run/docker.sock` inside a container. Whoever has this file can give orders to Docker, for example "start a container that sees the whole disk". Some practical helper programs ask for it. (It also comes along if somebody mounts a folder above it: `/var/run`, `/run` or the whole disk, `/`. So in the list below, these count as well.)
- `--privileged`: almost no walls at all.

So have a list made of them, for everything that runs:

{% raw %}

```bash
# holes.sh: every running container, its networks, its open ports, and three settings that undo it all
docker ps -q | xargs docker inspect -f '{{.Name}}
   networks:   {{range $n, $v := .NetworkSettings.Networks}}{{$n}} {{end}}
   published:  {{range $p, $v := .NetworkSettings.Ports}}{{range $v}}{{.HostIp}}:{{.HostPort}} {{end}}{{end}}
   privileged: {{.HostConfig.Privileged}}
   mounts:     {{range .Mounts}}{{.Source}} {{end}}'
```

```text
$ bash holes.sh
/helper
   networks:   host
   published:
   privileged: false
   mounts:     /var/run/docker.sock
```

{% endraw %}

The first of the four is a helper that somebody has installed. It has two of the three. And this is what it means:

```text
$ docker exec helper nc -w 2 172.20.0.2 5432
stock list: 12 anchors
```

The best-protected container of this computer, read by the least-known one. Ask three questions about such a finding: does it need this? Is there another way (for the socket, there are small guards that only let reading questions through)? If not, should it run on *this* computer?

And look at the line `published` in this list, too. For the shop, it says `0.0.0.0:8080`, so it is open to everybody who reaches the computer. That is right for a shop. If you find such a line under a database, [you know what to do](#the-rule-that-protects-nothing).

### Kubernetes: everybody may, until you say no

In Kubernetes, the rule of the house is: every pod reaches every other pod, in the whole cluster. The *namespaces* `shop` and `blog` look like separate rooms, but they are only names on the doors. (This was recorded with K3s, a small Kubernetes. In Docker terms, `kubectl exec POD --` is `docker exec`.)

```text
$ kubectl get pods -A
NAMESPACE     NAME                      READY   STATUS    RESTARTS …
blog          visitor                   1/1     Running   0 …
shop          db                        1/1     Running   0 …
shop          web                       1/1     Running   0 …
$ kubectl -n blog exec visitor -- nc -w 2 db.shop 5432
stock list: 12 anchors
```

A visitor from the blog reads the shop's database. What two networks were in Docker, a **NetworkPolicy** is here. It is a list of permissions for the pods that it names. The first policy closes a whole namespace:

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: closed
  namespace: shop
spec:
  podSelector: {}            # every pod of this namespace
  policyTypes: [Ingress]     # nothing may come in, because no rule follows
```

```text
$ kubectl apply -f closed.yaml
networkpolicy.networking.k8s.io/closed created
$ kubectl -n shop exec web -- nc -w 2 db 5432 || echo "no answer"
command terminated with exit code 1
no answer
$ kubectl -n blog exec visitor -- curl -sS -m 2 -o /dev/null -w '%{http_code}\n' http://web.shop/
curl: (7) Failed to connect to web.shop:80 after 93 ms: Could not connect to server
000
command terminated with exit code 7
```

Now nobody comes in, not even the shop's own web server. (K3s refuses at once. With other plug-ins, the call hangs until it says `timed out`.) The second file opens exactly two doors. Read it from the inside out, "for whom, from whom, through which port":

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: web-to-db
  namespace: shop
spec:
  podSelector:               # for whom is this rule? For the database
    matchLabels: {app: db}
  ingress:
  - from:                    # who may come in? The shop's own web pods
    - podSelector:
        matchLabels: {app: web}
    ports:                   # and only through this port
    - port: 5432
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: all-to-web
  namespace: shop
spec:
  podSelector:
    matchLabels: {app: web}
  ingress:
  - ports:                   # no "from": everybody may come in
    - port: 80
```

After each change, ask the same three questions:

```text
$ kubectl apply -f doors.yaml
networkpolicy.networking.k8s.io/web-to-db created
networkpolicy.networking.k8s.io/all-to-web created
$ kubectl -n shop exec web -- nc -w 2 db 5432 || echo "no answer"
stock list: 12 anchors
$ kubectl -n blog exec visitor -- nc -w 2 db.shop 5432 || echo "no answer"
command terminated with exit code 1
no answer
$ kubectl -n blog exec visitor -- curl -sS -m 2 -o /dev/null -w '%{http_code}\n' http://web.shop/
200
```

The shop reads its database, the visitor doesn't, and everybody gets the web page. There is no "deny" in this language, by the way. Policies only add up: as soon as *one* policy names a pod, everything is forbidden for it *in the direction of this policy*, except what *some* policy allows. (`closed` says `Ingress`, so only the way in is closed. All these pods can still call the whole world.) The order doesn't matter, and that is different from a [firewall](/networking/machines/firewalls/).

Three faults belong to it. You will meet all of them.

**Fault 1: one letter.** The file says `app: wep` in place of `app: web`. Kubernetes doesn't complain. It is a perfectly good rule about pods that don't exist:

```text
$ kubectl -n shop exec web -- nc -w 2 db 5432 || echo "no answer"
command terminated with exit code 1
no answer
$ kubectl -n shop describe netpol web-to-db
Spec:
  PodSelector:     app=db
  Allowing ingress traffic:
    To Port: 5432/TCP
    From:
      PodSelector: app=wep
  Not affecting egress traffic
$ kubectl -n shop get pods --show-labels
NAME   READY   STATUS    RESTARTS   AGE     LABELS
db     1/1     Running   0          2m51s   app=db
web    1/1     Running   0          109s    app=web
$ kubectl -n shop get pods -l app=wep
No resources found in shop namespace.
```

**Find it** with the last command: ask for the pods with exactly the label from the policy. `No resources found` is the answer to your question. **Repair** the letter, apply the file again, and **prove it** with the three questions.

**Fault 2: the names are gone.** Somebody wants to close the way out as well, a very good idea, and allows the web server to call only the database. (The first five lines are missing here. They are the same as before, with the name `web-out`.)

```yaml
spec:
  podSelector:
    matchLabels: {app: web}
  policyTypes: [Egress]
  egress:
  - to:
    - podSelector:
        matchLabels: {app: db}
    ports:
    - port: 5432
```

```text
$ kubectl apply -f out.yaml
networkpolicy.networking.k8s.io/web-out created
$ kubectl -n shop exec web -- nc -w 2 db 5432 || echo "no answer"
nc: bad address 'db'
command terminated with exit code 1
no answer
$ kubectl -n shop get service db
NAME   TYPE        CLUSTER-IP     EXTERNAL-IP   PORT(S)    AGE
db     ClusterIP   10.43.206.34   <none>        5432/TCP   3m40s
$ kubectl -n shop exec web -- nc -w 2 10.43.206.34 5432 || echo "no answer"
stock list: 12 anchors
```

By its address, the database answers. By its name, `bad address`. Before every conversation, the pod asks the cluster's DNS server, and that is a call to the outside, too. Whoever closes the way out must open this door, for UDP *and* TCP. (The same five lines stand before it, with the name `names`.)

```yaml
spec:
  podSelector: {}
  policyTypes: [Egress]
  egress:
  - to:
    - namespaceSelector:
        matchLabels: {kubernetes.io/metadata.name: kube-system}
      podSelector:
        matchLabels: {k8s-app: kube-dns}
    ports:
    - {port: 53, protocol: UDP}
    - {port: 53, protocol: TCP}
```

```text
$ kubectl apply -f names.yaml
networkpolicy.networking.k8s.io/names created
$ kubectl -n shop exec web -- nc -w 2 db 5432 || echo "no answer"
stock list: 12 anchors
$ kubectl -n shop exec web -- curl -sS -m 3 http://1.1.1.1/
curl: (7) Failed to connect to 1.1.1.1:80 after 18 ms: Could not connect to server
command terminated with exit code 7
```

The names work, the database works, and the rest of the world is closed.

Look at `podSelector: {}` once more, before you take this file home. It names *every* pod of the namespace. So the file doesn't only open a door for `web`. It also closes the way out for all the other pods, and leaves them nothing but the names. If you don't want that, write `matchLabels: {app: web}` there as well.

**Fault 3: everything is correct, and nobody obeys.** This is the worst one. The same cluster, the same two files:

```text
$ kubectl apply -f closed.yaml -f doors.yaml
networkpolicy.networking.k8s.io/closed created
networkpolicy.networking.k8s.io/web-to-db created
networkpolicy.networking.k8s.io/all-to-web created
$ kubectl -n shop get netpol
NAME         POD-SELECTOR   AGE
all-to-web   app=web        8s
closed       <none>         8s
web-to-db    app=db         8s
$ kubectl -n blog exec visitor -- nc -w 2 db.shop 5432 || echo "no answer"
stock list: 12 anchors
```

All three policies are there, without any error. And the visitor reads the database. Kubernetes itself only *stores* a NetworkPolicy. The network plug-in has to carry it out, and some can't (Flannel alone, for example), and with others it must be switched on. Here, K3s was started with `--disable-network-policy`. The list of policies looks the same in both cases.

So **a policy that you haven't tested with a forbidden call isn't a policy.** Put the second question, the visitor at the database, into your monitoring, and let it raise the alarm when it *succeeds*.

## Build it by hand

You will build a small container engine: addresses, published ports, NAT, an overlay to a second computer, and a service in front of changing containers. It is about 100 lines. Put the six pieces into one file in this order, and it runs. (The two functions of Build 3 and Build 4 belong to the class `Host`, so they are indented.) The complete program below is the same, with the lines of Build 6 inside `if __name__ == "__main__":`.

### Build 1: A container and its ports

```python
from dataclasses import dataclass, field
from ipaddress import ip_address, ip_network


@dataclass
class Container:
    name: str
    ip: str
    listens: dict[int, str] = field(default_factory=dict)        # port: "0.0.0.0" or "127.0.0.1"

    def knock(self, port: int, src: str) -> str:
        where = self.listens.get(port)
        if where is None or (where == "127.0.0.1" and src != self.ip):
            return "refused"
        return f"hello from {self.name}, you are {src}"
```

### Build 2: The computer around it

```python
class Host:
    """A computer with a network inside it: a bridge, two NAT rules and a list of names."""

    def __init__(self, ip: str, net: str, world: dict[str, "Host"]) -> None:
        self.ip, self.net, self.world = ip, ip_network(net), world
        self.free = self.net.hosts()
        self.bridge = str(next(self.free))                       # the first address: the containers' router
        self.inside: dict[str, Container] = {}                   # by address
        self.published: dict[int, tuple[str, int]] = {}
        world[ip] = self

    def run(self, name: str, listens: dict[int, str], publish: dict[int, int] | None = None) -> Container:
        c = Container(name, str(next(self.free)), listens)
        self.inside[c.ip] = c
        for outer, inner in (publish or {}).items():
            self.published[outer] = (c.ip, inner)
        return c
```

### Build 3: From outside to inside

```python
    def arrives(self, src: str, dst: str, port: int) -> str:
        """A connection from the network, through the real card."""
        if dst == self.ip and port in self.published:
            dst, port = self.published[port]                     # the destination is rewritten
        if dst == self.ip:
            return "refused"                                     # the computer itself runs nothing
        return self.inside[dst].knock(port, src) if dst in self.inside else "no answer"
```

### Build 4: From inside to outside

```python
    def leaves(self, c: Container, dst: str, port: int, overlay: dict[str, str] | None = None) -> str:
        """A connection from one of my containers."""
        if ip_address(dst) in self.net:
            return self.inside[dst].knock(port, c.ip) if dst in self.inside else "no answer"
        for net, host in (overlay or {}).items():
            if ip_address(dst) in ip_network(net):               # packed into UDP and sent to the other host
                return self.world[host].arrives(c.ip, dst, port)
        if dst not in self.world:
            return "no answer"
        return self.world[dst].arrives(self.ip, dst, port)       # the source is rewritten
```

### Build 5: An address that stays

```python
@dataclass
class Service:
    """A name and an address that never change, in front of containers that come and go."""
    ip: str
    port: int
    label: str
    turn: int = 0

    def pick(self, alive: list[Container]) -> str | None:
        fit = [c for c in alive if c.name.startswith(self.label)]
        self.turn += 1
        return fit[self.turn % len(fit)].ip if fit else None
```

### Build 6: Use it

```python
world: dict[str, Host] = {}
one, two = Host("192.168.10.20", "10.244.1.0/24", world), Host("192.168.10.30", "10.244.2.0/24", world)
web = one.run("web", {80: "0.0.0.0"}, publish={8080: 80})
shy = one.run("shy", {5000: "127.0.0.1"}, publish={5000: 5000})
db = two.run("db", {5432: "0.0.0.0"})
print("web has", web.ip, " shy has", shy.ip, " db has", db.ip)

print("\nfrom a colleague's computer")
for port in (80, 8080, 5000):
    print(f"  192.168.10.20:{port:<6}", one.arrives("192.168.10.99", "192.168.10.20", port))

print("\nfrom inside shy")
print("  web, by its address    ", one.leaves(shy, web.ip, 80))
print("  db, on the other host  ", one.leaves(shy, db.ip, 5432))
overlay = {"10.244.1.0/24": one.ip, "10.244.2.0/24": two.ip}
print("  the same, with overlay ", one.leaves(shy, db.ip, 5432, overlay))

shop = Service("10.96.0.10", 80, "shop")
shops = [one.run(f"shop{i}", {80: "0.0.0.0"}) for i in (1, 2, 3)]
print("\nthe service", shop.ip)
print("  three calls:", [one.leaves(web, shop.pick(shops), 80).split(",")[0] for _ in range(3)])
del one.inside[shops[0].ip]
shops[0] = one.run("shop4", {80: "0.0.0.0"})
print("  shop1 is replaced, its address is now", shops[0].ip)
print("  three calls:", [one.leaves(web, shop.pick(shops), 80).split(",")[0] for _ in range(3)])
```

### Check it

```text
web has 10.244.1.2  shy has 10.244.1.3  db has 10.244.2.2

from a colleague's computer
  192.168.10.20:80     refused
  192.168.10.20:8080   hello from web, you are 192.168.10.99
  192.168.10.20:5000   refused

from inside shy
  web, by its address     hello from web, you are 10.244.1.3
  db, on the other host   no answer
  the same, with overlay  hello from db, you are 10.244.1.3

the service 10.96.0.10
  three calls: ['hello from shop2', 'hello from shop3', 'hello from shop1']
  shop1 is replaced, its address is now 10.244.1.7
  three calls: ['hello from shop2', 'hello from shop3', 'hello from shop4']
```

- Port 80 of the computer is refused, although `web` listens on port 80. 8080 leads there.
- `shy` is published and still cannot be reached. It listens only to itself.
- The other computer's containers cannot be reached until someone has told this one where they live. Then `db` even sees the real address of `shy`, and no NAT.
- The service's callers never notice that shop1 has been replaced.
- **Break it on purpose:** publish port 8080 a second time, for `shy`. In this program the second one simply wins. What does Docker do? ("port is already allocated". There can be only one rule for a port.)

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Add names: a dictionary per host, and `leaves` takes a name instead of an address. (`app` reaches `db`. Replace `db` by a new container with a new address, and the same name still works. For a name that does not exist, you get your own error message, and not a "no answer".)
2. Let the service remember which pod a connection went to. What happens to open connections when this pod dies? (The old connection keeps going to the dead address: "no answer". A new connection gets a living pod.)
3. Look at a running Docker computer: `nft list ruleset`, `bridge link`, `ip route`. Find everything on this page again. (You should find all five: the switch, the cables, the route, the rule for the way out, and one rule for each published port.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
# 1: names, as Docker's own DNS server does it
class NamingHost(Host):
    def __init__(self, ip, net, world):
        super().__init__(ip, net, world)
        self.names = {}                                    # name: address

    def run(self, name, listens, publish=None):
        c = super().run(name, listens, publish)
        self.names[name] = c.ip      # a new start, a new entry
        return c

    def leaves(self, c, dst, port, overlay=None):
        if not dst[0].isdigit():
            if dst not in self.names:
                return f"no such name: {dst}"
            dst = self.names[dst]
        return super().leaves(c, dst, port, overlay)


office = NamingHost("192.168.10.40", "10.244.4.0/24", {})
app = office.run("app", {})
office.run("db", {5432: "0.0.0.0"})
print("db:", office.leaves(app, "db", 5432))
del office.inside[office.names["db"]]                      # it is replaced
office.run("db", {5432: "0.0.0.0"})
print("db:", office.leaves(app, "db", 5432), "at", office.names["db"])
print("bd:", office.leaves(app, "bd", 5432))


# 2: a service that remembers, like the notes of the kernel (conntrack)
class Remembering(Service):
    def __init__(self, *what):
        super().__init__(*what)
        self.notes = {}                       # (who, their port): address

    def send(self, host, who, sport, alive):
        if (who.ip, sport) not in self.notes:
            self.notes[who.ip, sport] = self.pick(alive)
        return host.leaves(who, self.notes[who.ip, sport], self.port)


pods = [office.run(f"pod{i}", {80: "0.0.0.0"}) for i in (1, 2)]
service = Remembering("10.96.0.20", 80, "pod")
for sport in (40001, 40001, 40002):
    print("port", sport, "->", service.send(office, app, sport, pods))
del office.inside[pods[1].ip]                 # pod2 dies
pods.pop(1)
print("the old connection:", service.send(office, app, 40001, pods))
print("a new one:         ", service.send(office, app, 40003, pods))
```

This is why a program should close and reopen its connection when nothing answers. The service has already sent every *new* customer to the right place. Only the old connection still holds on to the address that is written in the note.

For the third one, this is where to look:

| On this page | On a computer with Docker |
| --- | --- |
| `box0` | `docker0`, and one `br-...` for each network that you have created |
| `v-a` | `veth` and a few letters, one for each running container, in `bridge link` |
| The bridge's address | `172.17.0.0/16 dev docker0` in `ip route` |
| Chain `out`, `masquerade` | Table `nat`, chain `POSTROUTING`: `masquerade` for 172.17.0.0/16 |
| Chain `in`, `dnat` | Table `nat`, chain `DOCKER`: one `dnat to` for each published port |

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
start a container:
  new namespace; veth pair, one end inside as eth0, the other into the bridge
  a free address; default route = the bridge
  for each published port: rule "my port X -> its address, port Y"

a packet from a container:
  to the same range?         straight across the bridge
  to another host's range?   pack it into UDP for that host (overlay), or route it
  anywhere else?             write my own address over the source (NAT)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass, field
from ipaddress import ip_address, ip_network


@dataclass
class Container:
    name: str
    ip: str
    listens: dict[int, str] = field(default_factory=dict)        # port: "0.0.0.0" or "127.0.0.1"

    def knock(self, port: int, src: str) -> str:
        where = self.listens.get(port)
        if where is None or (where == "127.0.0.1" and src != self.ip):
            return "refused"
        return f"hello from {self.name}, you are {src}"


class Host:
    """A computer with a network inside it: a bridge, two NAT rules and a list of names."""

    def __init__(self, ip: str, net: str, world: dict[str, "Host"]) -> None:
        self.ip, self.net, self.world = ip, ip_network(net), world
        self.free = self.net.hosts()
        self.bridge = str(next(self.free))                       # the first address: the containers' router
        self.inside: dict[str, Container] = {}                   # by address
        self.published: dict[int, tuple[str, int]] = {}
        world[ip] = self

    def run(self, name: str, listens: dict[int, str], publish: dict[int, int] | None = None) -> Container:
        c = Container(name, str(next(self.free)), listens)
        self.inside[c.ip] = c
        for outer, inner in (publish or {}).items():
            self.published[outer] = (c.ip, inner)
        return c


    def arrives(self, src: str, dst: str, port: int) -> str:
        """A connection from the network, through the real card."""
        if dst == self.ip and port in self.published:
            dst, port = self.published[port]                     # the destination is rewritten
        if dst == self.ip:
            return "refused"                                     # the computer itself runs nothing
        return self.inside[dst].knock(port, src) if dst in self.inside else "no answer"


    def leaves(self, c: Container, dst: str, port: int, overlay: dict[str, str] | None = None) -> str:
        """A connection from one of my containers."""
        if ip_address(dst) in self.net:
            return self.inside[dst].knock(port, c.ip) if dst in self.inside else "no answer"
        for net, host in (overlay or {}).items():
            if ip_address(dst) in ip_network(net):               # packed into UDP and sent to the other host
                return self.world[host].arrives(c.ip, dst, port)
        if dst not in self.world:
            return "no answer"
        return self.world[dst].arrives(self.ip, dst, port)       # the source is rewritten


@dataclass
class Service:
    """A name and an address that never change, in front of containers that come and go."""
    ip: str
    port: int
    label: str
    turn: int = 0

    def pick(self, alive: list[Container]) -> str | None:
        fit = [c for c in alive if c.name.startswith(self.label)]
        self.turn += 1
        return fit[self.turn % len(fit)].ip if fit else None


if __name__ == "__main__":
    world: dict[str, Host] = {}
    one, two = Host("192.168.10.20", "10.244.1.0/24", world), Host("192.168.10.30", "10.244.2.0/24", world)
    web = one.run("web", {80: "0.0.0.0"}, publish={8080: 80})
    shy = one.run("shy", {5000: "127.0.0.1"}, publish={5000: 5000})
    db = two.run("db", {5432: "0.0.0.0"})
    print("web has", web.ip, " shy has", shy.ip, " db has", db.ip)

    print("\nfrom a colleague's computer")
    for port in (80, 8080, 5000):
        print(f"  192.168.10.20:{port:<6}", one.arrives("192.168.10.99", "192.168.10.20", port))

    print("\nfrom inside shy")
    print("  web, by its address    ", one.leaves(shy, web.ip, 80))
    print("  db, on the other host  ", one.leaves(shy, db.ip, 5432))
    overlay = {"10.244.1.0/24": one.ip, "10.244.2.0/24": two.ip}
    print("  the same, with overlay ", one.leaves(shy, db.ip, 5432, overlay))

    shop = Service("10.96.0.10", 80, "shop")
    shops = [one.run(f"shop{i}", {80: "0.0.0.0"}) for i in (1, 2, 3)]
    print("\nthe service", shop.ip)
    print("  three calls:", [one.leaves(web, shop.pick(shops), 80).split(",")[0] for _ in range(3)])
    del one.inside[shops[0].ip]
    shops[0] = one.run("shop4", {80: "0.0.0.0"})
    print("  shop1 is replaced, its address is now", shops[0].ip)
    print("  three calls:", [one.leaves(web, shop.pick(shops), 80).split(",")[0] for _ in range(3)])
```

</div>
</div>

## When it breaks

Go from the inside to the outside. The first "no" is the place:

| Question | Command | If not: the repair |
| --- | --- | --- |
| Is the program listening, and on which address? | `docker exec C ss -ltn` | 127.0.0.1 instead of 0.0.0.0: change the program's setting (`bind`, `host`, `listen`) and start it again |
| Does the computer reach it? | `curl http://172.17.0.2:80` | A rule in `forward`, or the container is on another network. `docker inspect C` shows its address and network |
| Is the port published? | `docker port C`, `docker ps` | Start the container again with `-p 8080:80`. A running container cannot be given a new port |
| Does it work on the computer's own address? | `curl http://192.168.10.20:8080` | "Port is already allocated": `ss -ltnp` shows who has it. Published on 127.0.0.1 only: `docker ps` shows it |
| From another machine? | The same there | The firewall in front, or the cloud's security group |
| From inside to the outside? | `docker exec C ping 1.1.1.1` | `sysctl net.ipv4.ip_forward` must be 1, and the masquerade rule must be there. If somebody has emptied the rules, `sudo systemctl restart docker` writes them again. (It also stops all containers. Only those with `--restart unless-stopped` or `always` come back by themselves) |
| Names? | `docker exec C getent hosts db` | Both containers in one network that you have created: `docker network create n`, then `--network n` |
| Small yes, large no? | `ping -M do -s 1472`, `-s 1422` | The MTU of the overlay: give the containers a smaller one |
| A policy is there, and the forbidden call works | `kubectl -n blog exec visitor -- nc -w 2 db.shop 5432` | The plug-in doesn't carry out policies: look into its documentation. Or the container is on the computer's own network (`hostNetwork`, `--network host`) |
| A policy is there, and the *allowed* call fails | `kubectl get pods -l app=web`, with the label from the policy | `No resources found`: the label is wrong. `bad address`: the way to the DNS server is closed |

If there is no `ping` or `ss` in the container, you can go into its network with the tools of the computer: `nsenter -t PID -n ss -ltn`. In Kubernetes, `kubectl debug` adds a container with tools to the pod.

On a Mac, there is one more layer. Docker runs in a small Linux machine. The bridge and the addresses 172.17.0.x are inside it, and cannot be reached from macOS. Only published ports are passed on.

## Check yourself

<details class="check">
<summary>A colleague has put the database and the shop into a network of their own. As a proof they show you: <code>ping db</code> from the advertising container says "bad address". Are you satisfied?</summary>
<p>Not yet. This only proves that the <em>name</em> isn't known there. Try the address itself, and the real port. And ask for the other half: does the shop still reach the database?</p>
</details>

<details class="check">
<summary>You have written a NetworkPolicy that forbids every way out except to the payment service. Your program calls it by its name, <code>pay.shop</code>. Now the payment fails at once with "bad address". What did you forget?</summary>
<p>The question for the name is a call to the outside, too, to the cluster's DNS server in <code>kube-system</code>. Allow port 53 to it, UDP and TCP. Before you change anything, test with the address: if that works, you have the proof.</p>
</details>

<details class="check">
<summary>A container with a web application should use a database that runs directly on the computer, outside of any container. It is configured with <code>localhost:5432</code> and says "refused". What is right?</summary>
<p>Use the computer's address as seen from the container: the bridge, for example 172.17.0.1, or the name <code>host.docker.internal</code> where it exists. And the database must listen on this address, not only on 127.0.0.1.</p>
</details>

<details class="check">
<summary>You have started a database with <code>-p 5432:5432</code> and have blocked port 5432 in the input chain. A scan from the internet finds it open. How is that possible?</summary>
<p>The destination is rewritten before the decision "for me?". The packet then goes through forward and never sees input. Publish it on 127.0.0.1 only, or put your rule into forward (with Docker, into the chain DOCKER-USER).</p>
</details>

<details class="check">
<summary>In a cluster, small requests between two pods on different computers work, and large answers hang. On the same computer everything works. What is it?</summary>
<p>The MTU of the overlay. Between computers, 50 bytes are added, and the packet no longer fits. The pods' cards have to be set to 1,450, or the network underneath to at least 1,550.</p>
</details>

<details class="check">
<summary><code>ping 10.96.0.10</code>, the address of a service, does not answer. <code>curl http://10.96.0.10</code> works. Is something broken?</summary>
<p>No. No machine has this address. The rules replace it only for the service's port. For ping there is no rule, and so there is nobody to answer.</p>
</details>
