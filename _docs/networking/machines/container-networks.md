---
title: "Container networks"
description: Build a container's network by hand with six commands, and you will never again wonder why a port cannot be reached.
level: Advanced
time: 30 min
prereqs:
  - /networking/ip/nat/
  - /networking/link/switching/
  - /networking/machines/tunnels-and-vpns/
next:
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

Containers come and go, and with each start they may get a different address. So they call each other by name. Docker runs a small DNS server for this, at 127.0.0.11 inside each container. It works on networks that you have created yourself, not on the default one.

### Step 6: On many computers

In a cluster with a hundred computers, a container on one should reach a container on another. There are two ways:

- **Routing**: each computer gets its own range, such as 10.244.1.0/24. All routers learn which range is where, for example with [BGP](/networking/ip/bgp/). No packing, full speed. But the network has to play along.
- **Overlay**: the packets are put into [tunnels](/networking/machines/tunnels-and-vpns/) between the computers, usually **VXLAN**. The network underneath does not notice anything. It costs 50 bytes per packet, and so there are MTU problems.

**Kubernetes** demands only this: every **pod** (a group of containers that share one namespace) has its own address, and every pod can reach every other without NAT. How that is done is up to a plug-in (CNI).

And because pods come and go, there is the **Service**: an address that never changes and behind which there is no machine at all. A rule in the kernel of *every* computer replaces it with the address of a living pod. It is a [load balancer](/networking/machines/load-balancers/) without a box. So do not be surprised if you cannot ping it.

## What people get wrong

- **"localhost is my computer."** It is this namespace.
- **"The port is open in the container, so I can reach it from outside."** Only if it is published and the program listens on 0.0.0.0.
- **"EXPOSE in the Dockerfile opens the port."** It is a note for the reader and does nothing.
- **"My firewall protects the published ports."** Not in input. Test it from another machine.
- **"Container networks are a special technology."** Bridge, veth, NAT, routes, VXLAN. You know everything already.

## Try it yourself

{% include viz.html type="net-scene" group="container" title="A network inside a computer" %}

1. In the first story, which addresses does `web` see? How many times has the source been rewritten, if there is another router with NAT?
2. In the second, why does the first try say "refused" and not "timed out"?
3. In the third, count the headers. Where do the 50 bytes come from?

## See it for real

Let us build two containers by hand, without Docker. In the lab, on the laptop, as root:

```bash
ip link add box0 type bridge                              # the switch
ip addr add 172.17.0.1/24 dev box0; ip link set box0 up
ip netns add a                                            # an empty world
ip link add v-a type veth peer name eth0 netns a          # a cable into it
ip link set v-a master box0 up
ip -n a addr add 172.17.0.2/24 dev eth0; ip -n a link set eth0 up
ip -n a route add default via 172.17.0.1
```

The same again for `b` with 172.17.0.3. Then the two NAT rules:

```text
laptop$ nft list table ip box
table ip box {
	chain out {
		type nat hook postrouting priority srcnat; policy accept;
		ip saddr 172.17.0.0/24 oifname != "box0" masquerade
	}

	chain in {
		type nat hook prerouting priority dstnat; policy accept;
		tcp dport 8080 dnat to 172.17.0.2:80
	}
}
```

This is all. What does the world look like from inside `a`?

```text
a$ ip -br addr
lo               UNKNOWN        127.0.0.1/8 ::1/128
eth0@if2         UP             172.17.0.2/24 fe80::e0d8:5aff:fe64:2da7/64
```

```text
a$ ip route
default via 172.17.0.1 dev eth0
172.17.0.0/24 dev eth0 proto kernel scope link src 172.17.0.2
```

And from the outside:

```text
laptop$ bridge link
2: v-a: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 master box0 state forwarding priority 32 cost 2
3: v-b@v-a: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 master box0 state forwarding priority 32 cost 2
```

A program in `a` listens on port 80. `b` reaches it directly, and `a` reaches the internet through the NAT:

```text
b$ curl -s http://172.17.0.2/
hello from a
```

```text
a$ curl -s http://192.0.2.80/
<h1>Harbor</h1>
```

Now a colleague at the next desk. First port 80, then the published port 8080:

```text
desk$ curl -sS -m 3 http://192.168.10.20/
curl: (7) Failed to connect to 192.168.10.20 port 80 after 16 ms: Couldn't connect to server
```

```text
desk$ curl -sS -m 3 http://192.168.10.20:8080/
curl: (7) Failed to connect to 192.168.10.20 port 8080 after 14 ms: Couldn't connect to server
```

`ss` on the laptop shows nothing on port 8080. It is not a program that listens there, but a rule:

```text
laptop$ ss -ltn
State Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
```

```text
a$ ss -ltn
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 0      5            0.0.0.0:80        0.0.0.0:*
```

And now the most common mistake. The program in `a` is restarted, and listens only on 127.0.0.1:

```text
a$ python3 -m http.server -b 127.0.0.1 80 &
desk$ curl -sS -m 3 http://192.168.10.20:8080/
curl: (7) Failed to connect to 192.168.10.20 port 8080 after 14 ms: Couldn't connect to server
```

Rule and cable are the same. The packet goes through both, and is refused only inside.

Finally, a container `d` on *another* computer, joined by VXLAN. A ping from `b`, seen on the real card:

```text
laptop$ tcpdump -n -t -i eth0 udp port 4789
IP 192.168.10.20.56879 > 192.168.10.30.4789: VXLAN, flags [I] (0x08), vni 42
IP 172.17.0.3 > 172.17.0.9: ICMP echo request, id 5856, seq 1, length 64
IP 192.168.10.30.56879 > 192.168.10.20.4789: VXLAN, flags [I] (0x08), vni 42
IP 172.17.0.9 > 172.17.0.3: ICMP echo reply, id 5856, seq 1, length 64
```

tcpdump shows both, the outside and the inside. The limit is 1,450 bytes, and a packet with 1,500 disappears **without any message**:

```text
b$ ping -c 1 -W 1 -s 1472 172.17.0.9
PING 172.17.0.9 (172.17.0.9) 1472(1500) bytes of data.

--- 172.17.0.9 ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
```

```text
b$ ping -c 1 -W 1 -s 1422 172.17.0.9
PING 172.17.0.9 (172.17.0.9) 1422(1450) bytes of data.
1430 bytes from 172.17.0.9: icmp_seq=1 ttl=64 time=2.11 ms
```

The container's own card says 1,500, and it knows nothing about the narrow place in the tunnel. Because they are all in one [network](/networking/link/ethernet/), there is no router in between that could say "too big".

## Build it by hand

You will build a small container engine: addresses, published ports, NAT, an overlay to a second computer, and a service in front of changing containers. It is about 100 lines.

### Build 1: A container and its ports

```python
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

### Build 6: Try everything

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

1. Add names: a dictionary per host, and `leaves` takes a name instead of an address.
2. Let the service remember which pod a connection went to. What happens to open connections when this pod dies?
3. Look at a running Docker computer: `nft list ruleset`, `bridge link`, `ip route`. Find everything on this page again.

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

| Question | Command | If not |
| --- | --- | --- |
| Is the program listening, and on which address? | `docker exec C ss -ltn` | 127.0.0.1 instead of 0.0.0.0 |
| Does the computer reach it? | `curl http://172.17.0.2:80` | Bridge, firewall |
| Is the port published? | `docker port C`, `docker ps` | `-p` is missing |
| Does it work on the computer's own address? | `curl http://192.168.10.20:8080` | The rule, or another program has the port |
| From another machine? | The same there | The firewall in front, the cloud's security group |
| From inside to the outside? | `docker exec C ping 1.1.1.1` | `ip_forward`, NAT rule |
| Names? | `docker exec C getent hosts db` | Default network, wrong DNS server |
| Small yes, large no? | `ping -s 1422`, `-s 1472` | MTU of the overlay |

If there is no `ping` or `ss` in the container, you can go into its network with the tools of the computer: `nsenter -t PID -n ss -ltn`. In Kubernetes, `kubectl debug` adds a container with tools to the pod.

On a Mac, there is one more layer. Docker runs in a small Linux machine. The bridge and the addresses 172.17.0.x are inside it, and cannot be reached from macOS. Only published ports are passed on.

## Check yourself

<details class="check">
<summary>A container with a web application should use a database that runs directly on the computer, outside of any container. It is configured with `localhost:5432` and says "refused". What is right?</summary>
<p>Use the computer's address as seen from the container: the bridge, for example 172.17.0.1, or the name <code>host.docker.internal</code> where it exists. And the database must listen on this address, not only on 127.0.0.1.</p>
</details>

<details class="check">
<summary>You have started a database with `-p 5432:5432` and have blocked port 5432 in the input chain. A scan from the internet finds it open. How is that possible?</summary>
<p>The destination is rewritten before the decision "for me?". The packet then goes through forward and never sees input. Publish it on 127.0.0.1 only, or put your rule into forward (with Docker, into the chain DOCKER-USER).</p>
</details>

<details class="check">
<summary>In a cluster, small requests between two pods on different computers work, and large answers hang. On the same computer everything works. What is it?</summary>
<p>The MTU of the overlay. Between computers, 50 bytes are added, and the packet no longer fits. The pods' cards have to be set to 1,450, or the network underneath to more than 1,550.</p>
</details>

<details class="check">
<summary>`ping 10.96.0.10`, the address of a service, does not answer. `curl http://10.96.0.10` works. Is something broken?</summary>
<p>No. No machine has this address. The rules replace it only for the service's port. For ping there is no rule, and so there is nobody to answer.</p>
</details>
