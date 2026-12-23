---
title: "Tunnels and VPNs"
description: Put a packet inside a packet, sit in the office while you are in a café, and know the three things that go wrong with every VPN.
level: Advanced
time: 30 min
prereqs:
  - /networking/ip/routing/
  - /networking/services/tls/
  - /networking/ip/the-ip-packet/
next:
  - /networking/machines/container-networks/
papers:
  - donenfeld-2017
---

## The problem

You are sitting in a café and need the company's database. It has the address 10.20.0.1. This is a private address. If your laptop sends a packet there, the café's router looks into its table, finds nothing, and throws it away. On the internet, nobody is responsible for 10.20.0.1.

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

**The packet has become too large.** The envelope takes up room: with WireGuard, 60 bytes, or 80 with IPv6 outside. If the way takes 1,500 bytes, only 1,440 (or 1,420) are left for the inside. If someone sends 1,500, it does not fit. The symptoms are typical: `ping` works, logging in works, and the page with the large table hangs.

**The addresses exist twice.** Your home network is 192.168.1.0/24. The company's is 192.168.1.0/24. Where does a packet to 192.168.1.10 go? The routing table has only one answer. That is why companies should avoid the popular ranges.

**The tunnel's own packets go into the tunnel.** If you send everything through the VPN, the outer packet needs an exception. Otherwise it is packed again, and again. (And DNS: if the laptop still asks the café's resolver, it does not know the company's inner names, and the café sees which names you look up.)

### Step 7: Everything, or only some of it?

- **Full tunnel**: `0.0.0.0/0` through the VPN. All traffic goes past the company. Safe in the café, but video conferences make a detour.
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

In the lab, there is a WireGuard tunnel between the laptop (10.9.0.2) and web (10.9.0.1). Behind web lies 10.20.0.1. One ping, seen from two places on the laptop. First inside, on `wg0`:

```text
laptop$ tcpdump -n -t -i wg0
IP 10.9.0.2 > 10.9.0.1: ICMP echo request, id 3856, seq 1, length 64
IP 10.9.0.1 > 10.9.0.2: ICMP echo reply, id 3856, seq 1, length 64
```

And at the same moment on the real card:

```text
laptop$ tcpdump -n -t -i eth0 udp port 51820
IP 192.168.10.20.49191 > 192.0.2.80.51820: UDP, length 128
IP 192.0.2.80.51820 > 192.168.10.20.49191: UDP, length 128
```

These are the same packets. The ping of 84 bytes has become 128 bytes of UDP content. That it was a ping can no longer be seen.

What does WireGuard itself say?

```text
web$ wg show
interface: wg0
  public key: 3k986/PcIPv/PSyQOn9R1YTb5x7s4hIfODTgVBGEZxg=
  private key: (hidden)
  listening port: 51820

peer: hWtVYnRAKq/srtKszenBtLs1DRvXl/d9sGTTkIjjaBI=
  endpoint: 203.0.113.2:49191
  allowed ips: 10.9.0.2/32
  latest handshake: 14 seconds ago
  transfer: 564 B received, 476 B sent
```

Web never got the laptop's address from anyone. It noted `203.0.113.2:49191` (the office's NAT) when the first correct packet arrived.

Where do my packets go? And where do the tunnel's own packets go?

```text
laptop$ ip route get 10.20.0.1
10.20.0.1 dev wg0 src 10.9.0.2 uid 0
    cache
```

```text
laptop$ ip route get 192.0.2.80
192.0.2.80 via 192.168.10.1 dev eth0 src 192.168.10.20 uid 0
    cache
```

This is how it should be. And the size:

```text
laptop$ ip link show wg0
6: wg0: <POINTOPOINT,NOARP,UP,LOWER_UP> mtu 1420 qdisc noqueue state UNKNOWN mode DEFAULT group default qlen 1000
```

```text
laptop$ ping -c 1 -W 1 -M do -s 1393 10.9.0.1
PING 10.9.0.1 (10.9.0.1) 1393(1421) bytes of data.
ping: local error: message too long, mtu=1420
```

1,420 bytes is the limit, and one more is refused. At least here the kernel says so at once. Now the wrong key: the laptop's key is deleted on web, and nothing else is changed.

```text
laptop$ ping -c 2 -W 1 10.9.0.1
PING 10.9.0.1 (10.9.0.1) 56(84) bytes of data.

--- 10.9.0.1 ping statistics ---
2 packets transmitted, 0 received, 100% packet loss, time 1037ms
```

Silence. For comparison, a tunnel without encryption, GRE between the office router and web:

```text
web$ tcpdump -n -t -i eth0 ip proto 47
IP 203.0.113.2 > 192.0.2.80: GREv0, length 88: IP 192.168.10.20 > 10.20.0.1: ICMP echo request, id 4018, seq 1, length 64
IP 192.0.2.80 > 203.0.113.2: GREv0, length 88: IP 10.20.0.1 > 192.168.10.20: ICMP echo reply, id 4018, seq 1, length 64
```

Here everyone can see what is inside.

## Build it by hand

You will build WireGuard's idea: packing, sealing, peers with their addresses, and moving house. The encryption is only hinted at. It is about 90 lines.

### Build 1: Packets, and a seal

```python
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

### Build 5: Ann travels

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
- **Break it on purpose:** in `unpack`, remove the question about `owner`. Ann can now send as Ben. If the database trusts addresses, she can read his data.

### Take it further

1. Real WireGuard fills the inner packet up to a multiple of 16 bytes. Add it, and compare with the 128 bytes above.
2. Give Ann a third peer, a branch office with 10.20.5.0/24, while the main office has 10.20.0.0/16. Which way does a packet to 10.20.5.1 take?
3. In the lab, build a full tunnel. Which routes do you need so that it does not swallow itself?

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

| Question | How to check | If not |
| --- | --- | --- |
| Does the packet go into the tunnel? | `ip route get 10.20.0.1` says `dev wg0` | Route or AllowedIPs |
| Does something leave the real card? | `tcpdump -i eth0 udp port 51820` | Endpoint, the tunnel's own route |
| Does it arrive at the other end? | The same there | Firewall, port forwarding, provider |
| Does the other end accept it? | `wg show`: `latest handshake`, `transfer` | Keys, clock |
| Does the answer find its way back? | tcpdump on `wg0` at the other end | The servers there need a route to 10.9.0.0/24 |
| Small works, large hangs | `ping -M do -s 1392`, then more | Set the MTU lower, or MSS clamping |

The fifth is forgotten most often. The database gets a question from 10.9.0.2. Does *its* default router know that this address is behind the VPN server?

## The paper behind this

{% include paper.html id="donenfeld-2017" %}

## Check yourself

<details class="check">
<summary>The VPN is up. `ping 10.20.0.1` works. The wiki page at 10.20.0.1 loads up to the title and then hangs. What is it, and how do you prove it?</summary>
<p>The MTU. Small packets get through, and full ones do not. <code>ping -M do -s 1392</code> works and <code>-s 1472</code> does not. Lower the MTU of the tunnel card, or let the router change the MSS.</p>
</details>

<details class="check">
<summary>`wg show` says: "transfer: 0 B received, 4.2 KiB sent", and no line with a handshake. What do you know?</summary>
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
