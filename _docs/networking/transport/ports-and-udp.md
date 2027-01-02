---
title: "Ports and UDP"
description: A packet has reached the right machine, on which two hundred programs are running. Who gets it? Learn what a port really is, and meet the protocol that adds nothing else.
level: Beginner
time: 40 min
prereqs:
  - /networking/ip/the-ip-packet/
next:
  - /networking/transport/tcp-connections/
  - /networking/tools/ss/
---

## The problem

A packet arrives at your laptop. The address is right, so IP's work is done. But your laptop runs a browser with thirty open pages, a music player, a chat program and a backup, and all of them are talking to the network at this moment.

The packet says "192.168.10.20", and that is all of them. **Which program is this packet for?**

## Building the idea

### Step 1: A number for the door

An address leads to a building. To reach a person in it, you also need the number of the door. In a network this number is the **port**, from 0 to 65535. Every packet of a program carries two of them: the port it comes from and the port it goes to.

A port is not a thing in the hardware. It is a number in the packet's header, and an entry in a table of the kernel: *whatever comes for port 53 belongs to this program*. The program's end of such an arrangement is called a **socket**.

### Step 2: Known doors and random doors

When you call a server, you must know its door in advance. So the common services have fixed numbers that everybody knows:

| Port | Service | Port | Service |
| --- | --- | --- | --- |
| 22 | SSH | 123 | NTP, the time |
| 25 | Mail between servers | 443 | HTTPS |
| 53 | DNS | 445 | SMB, Windows file sharing |
| 67, 68 | DHCP | 2049 | NFS |
| 80 | HTTP | 3306, 5432 | MySQL, PostgreSQL |

It is a custom and not a law. A web server can run on port 8080 or 9999, if the visitor knows it.

Your own side needs a door too, for the answers. Its number does not matter, so the kernel takes any free one. On Linux it is one from 32768 to 60999. These are called **ephemeral ports**, because they are gone as soon as the program is done.

On Linux and most Unix systems, only the administrator may open ports below 1024.

### Step 3: Who is it for?

A server program tells the kernel "I want everything for port 53". This is called *binding*. A client says "I am talking to 192.0.2.53, port 53". That is *connecting*.

For each packet that comes in, the kernel looks for the entry that fits best. An entry that also names the other side beats one that names only the port. So a hundred programs can each have their own conversation with the same server.

If nobody fits, the kernel says no. For UDP it sends an ICMP message, *port unreachable*. For TCP it sends a TCP packet with the flag R (reset), and the program on the other side reports *connection refused*.

A server also chooses **on which address** it listens. This is a common trap:

| Listens on | Who can reach it |
| --- | --- |
| `0.0.0.0:80` | Everybody who comes by IPv4, on all addresses of the machine |
| `[::]:80` | The same for IPv6. (If one entry takes both kinds, `ss` writes `*:80`) |
| `192.168.10.30:80` | Those who use this address |
| `127.0.0.1:80` | Only programs on the machine itself |

Many programs listen on 127.0.0.1 when they are first installed, for safety. The service runs, and you can test it on the machine, but nobody else reaches it.

### Step 4: UDP adds nothing else

**UDP** is IP plus ports. Its header has eight bytes: two ports, a length, and a checksum.

It makes no promises. Packets can be lost, come twice, or in another order, and nobody tells the program. In exchange there is no delay. No connection has to be opened. The first packet already carries the question.

### Step 5: When is that good?

- **One question, one answer.** DNS is like that. If no answer comes within a second, ask again.
- **Late is as bad as lost.** In a phone call, a piece of sound that comes half a second late is of no use. Waiting for it would only hold up what follows.
- **Many receivers at once.** [Multicast](/networking/ip/broadcast-multicast-anycast/) works only this way.
- **Someone wants to build something better on top.** [QUIC](/networking/transport/quic/) runs over UDP and brings all its own promises.

In every case, the *program* takes care of losses, in the way that suits it.

### Step 6: What can go wrong

A program that is too slow loses packets on its own machine. The kernel keeps a small box for each socket. If the box is full, further packets are thrown away, with no sign on the network at all. Only a counter goes up.

And since there is no opening ceremony, anybody can write a false sender on a UDP packet. An attacker sends a small question to thousands of DNS servers, with *your* address as the sender, and they all send their large answers to you. This is called **amplification**, and the reason why open UDP services on the internet are a danger to others.

## What people get wrong

- **"Port 80 is open, so it is a web server."** Open means that some program listens there. Which one it is, only its answer tells you.
- **"A closed port is dangerous."** A port is not a hole. If no program listens, there is nothing to attack.
- **"The client uses port 443 too."** Only the server's side is 443. The client's port is random.
- **"UDP is faster than TCP."** Its first packet is. For a large file, someone still has to deal with losses and with the speed, and then the difference is gone.
- **"`ss` shows a UDP socket as `ESTAB`, so UDP has connections."** It has none. The socket only remembers whom it talks to, and nobody has told the other side.

## Try it yourself

{% include viz.html type="packet-bytes" packet="dns" title="A question over UDP, byte by byte" %}

1. Find the UDP header. How many bytes of this packet are not the question itself?
2. Find the two ports. Which one belongs to the service, and which one is random?
3. Look at the checksum. What does it protect that the one of the frame does not?

## See it for real

### Who is listening?

Which programs on [the lab's](/networking/foundations/the-lab/) web server are waiting for something? Ask with [ss](/networking/tools/ss/):

```text
web$ ss -tlnp4
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 0      511          0.0.0.0:80        0.0.0.0:*    users:(("nginx",pid=24188,fd=5),("nginx",pid=24187,fd=5))
LISTEN 0      511          0.0.0.0:443       0.0.0.0:*    users:(("nginx",pid=24188,fd=7),("nginx",pid=24187,fd=7))
```

The letters: `t` for TCP (`u` would be UDP), `l` for those that *listen*, `n` for numbers instead of names, `p` for the program, and `4` for IPv4 only. One program, nginx, listens on 80 and 443, on all addresses.

### A service that listens on the wrong address: find it, repair it, prove it

```text
$ sudo ./netlab.sh break localhost-only
The web server listens on 127.0.0.1 only, so nobody outside the machine can reach it.
laptop$ nc -vz -w 3 192.0.2.80 443
nc: connect to 192.0.2.80 port 443 (tcp) failed: Connection refused
laptop$ ping -c 1 192.0.2.80 | head -n 2
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.
64 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=24.8 ms
```

`nc -vz` only tries to open a connection: `z` sends nothing, `v` says what happened, and `-w 3` gives up after three seconds. "Refused" came at once, and the ping works. So the machine is there, and nobody listens *where you knocked*.

**Find it.** Go to the server, and ask there:

```text
web$ ss -tlnp4
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 0      511        127.0.0.1:80        0.0.0.0:*    users:(("nginx",pid=24212,fd=5),("nginx",pid=24211,fd=5))
LISTEN 0      511        127.0.0.1:443       0.0.0.0:*    users:(("nginx",pid=24212,fd=7),("nginx",pid=24211,fd=7))
web$ curl -sI http://127.0.0.1/ | head -n 1
HTTP/1.1 200 OK
```

nginx is running, and on the machine itself everything works. This is why the person who set it up says "it works for me". But the address is 127.0.0.1, so only the machine itself can reach it. Where is that written? `ps aux | grep nginx` shows the settings file that a running nginx was started with (`-c`). Without a `-c` it is the usual place, `/etc/nginx/`, and `sudo nginx -T` prints all of its files at once. In the lab it is this one:

```text
web$ grep -n listen /run/netlab/nginx.conf
10:    listen 127.0.0.1:80; listen [::1]:80; listen 127.0.0.1:443 ssl http2; listen [::1]:443 ssl http2;
```

**Repair it.** One word in a file, and it is one of the most common faults of new servers. Open the file in an editor and put `0.0.0.0` in place of `127.0.0.1`, and `[::]` in place of `[::1]`. That is what this line does:

```text
web$ sed -i 's/127.0.0.1:/0.0.0.0:/g; s/\[::1\]/[::]/g' /run/netlab/nginx.conf
web$ grep -n listen /run/netlab/nginx.conf
10:    listen 0.0.0.0:80; listen [::]:80; listen 0.0.0.0:443 ssl http2; listen [::]:443 ssl http2;
$ sudo ./netlab.sh reload nginx
web$ ss -tln4
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 0      511        127.0.0.1:80        0.0.0.0:*
LISTEN 0      511        127.0.0.1:443       0.0.0.0:*
```

The file is right, the reload has not complained, and still **nothing has changed**. Many people stop here and look for a second fault. A program that cannot use its new settings usually keeps the old ones, and says so only in its own log:

```text
web$ tail -n 4 /run/netlab/nginx/error.log
2026/12/24 10:16:23 [emerg] 24211#24211: bind() to 0.0.0.0:80 failed (98: Address already in use)
2026/12/24 10:16:23 [emerg] 24211#24211: bind() to [::]:80 failed (98: Address already in use)
2026/12/24 10:16:23 [emerg] 24211#24211: bind() to 0.0.0.0:443 failed (98: Address already in use)
2026/12/24 10:16:23 [emerg] 24211#24211: bind() to [::]:443 failed (98: Address already in use)
```

On a reload, nginx opens its new doors before it closes the old ones. While it still has 127.0.0.1:80, nobody can have "all addresses, port 80", not even nginx itself. So for this change it needs a real restart:

```text
$ sudo ./netlab.sh restart nginx
web$ ss -tln4
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 0      511          0.0.0.0:80        0.0.0.0:*
LISTEN 0      511          0.0.0.0:443       0.0.0.0:*
```

**Prove it**, from where the complaint came:

```text
laptop$ nc -vz -w 3 192.0.2.80 443
Connection to 192.0.2.80 443 port [tcp/https] succeeded!
```

And `sudo ./netlab.sh check` says that all 18 tests pass. On a server of your own, the restart is `sudo systemctl restart nginx`. Other programs call the same setting `bind-address` (MySQL), `listen_addresses` (PostgreSQL) or `bind` (Redis).

Before you open a service to everybody, ask whether everybody should reach it. nginx has to. For a database, one address of the inner network is better than `0.0.0.0`, with a [firewall](/networking/machines/firewalls/) in front. And some services have a guest list of their own behind the door. PostgreSQL, for example, listens where you tell it to, and then says `no pg_hba.conf entry for host "192.168.10.20"` to a visitor who is not in that file. This is not a network fault: the connection stands, and the program speaks. The repair is one line in that file. `SHOW hba_file;` in `psql` tells you where it is, and this line lets the office in, with a password:

```text
host  all  all  192.168.10.0/24  scram-sha-256
```

The columns are: a connection over the network, which database, which user, from where, and how they prove who they are. Write the names instead of `all` if you know them. Then the server has to read the file again, with `SELECT pg_reload_conf();` or `sudo systemctl reload postgresql`. Until then, nothing changes.

### Three ways in which a program does not get its door

```text
web$ nc -l 80
nc: Address already in use
web$ ss -tlnp "sport = :80"
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 0      511          0.0.0.0:80        0.0.0.0:*    users:(("nginx",pid=24629,fd=5),("nginx",pid=24628,fd=5))
LISTEN 0      511             [::]:80           [::]:*    users:(("nginx",pid=24629,fd=6),("nginx",pid=24628,fd=6))
web$ nc -l 192.0.2.99 8000
nc: Cannot assign requested address
web$ setpriv --reuid=65534 nc -l 81
nc: Permission denied
```

- **Address already in use.** Somebody has this port already, and `ss -tlnp 'sport = :80'` says who. Stop that program, or take another port.
- **Cannot assign requested address.** Web has no address 192.0.2.99. Look at `ip -br address`. Usually it is a typing mistake in the configuration, or the server got a new address.
- **Permission denied.** `setpriv --reuid=65534` runs the command as a user without rights, and 81 is below 1024.

### UDP: a refusal, and two silences

Watch the laptop's cable, and send two letters to a port where nobody lives (`-u` for UDP, and the third character is the line end):

```text
laptop$ tcpdump -t -n -i eth0 udp or icmp
IP 192.168.10.20.52651 > 192.0.2.80.7777: UDP, length 3
IP 192.0.2.80 > 192.168.10.20: ICMP 192.0.2.80 udp port 7777 unreachable, length 39
laptop$ echo hi | nc -u -w 1 192.0.2.80 7777
```

Now start a program there. `nc` can play that role, too. Then send the same again:

```text
web$ nc -u -l 7777
hi
laptop$ tcpdump -t -n -i eth0 udp or icmp
IP 192.168.10.20.39136 > 192.0.2.80.7777: UDP, length 3
laptop$ echo hi | nc -u -w 1 192.0.2.80 7777
```

And once more with a firewall on web that throws such packets away. (You will learn to read this line on the page about [firewalls](/networking/machines/firewalls/). For now, copy it.)

```text
web$ nft add table inet guard; nft add chain inet guard in "{ type filter hook input priority 0; }"; nft add rule inet guard in udp dport 7777 drop
laptop$ tcpdump -t -n -i eth0 udp or icmp
IP 192.168.10.20.54629 > 192.0.2.80.7777: UDP, length 3
laptop$ echo hi | nc -u -w 1 192.0.2.80 7777
```

Compare the last two. **On the laptop, "it has arrived" and "it was thrown away" look exactly the same.** UDP confirms nothing. Only a "port unreachable" is a clear answer. In the case of silence, you have to look at the other end: does the packet arrive in a `tcpdump` on web, and does a program have it?

Take the firewall rule out again with `nft delete table inet guard` on web.

### A program that is too slow

What does it look like when the box of Step 6 is full? Take a shell on web (`sudo ./netlab.sh shell web`), start `nc -u -l 7777`, and press **Ctrl+Z**. That freezes the program. Its door is still open, but it does not fetch anything. Now the laptop sends a thousand small packets. (`/dev/udp/ADDRESS/PORT` is not a file. It is a trick of `bash`: what you write there leaves as UDP. Other shells do not know it.)

```text
laptop$ for i in {1..1000}; do echo "reading $i"; done > /dev/udp/192.0.2.80/7777
web$ ss -uanm "sport = :7777"
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
UNCONN 213120 0            0.0.0.0:7777      0.0.0.0:*
	 skmem:(r213120,rb212992,t0,tb212992,f3968,w0,o0,bl0,d778)
web$ nstat -az UdpInDatagrams UdpInErrors UdpRcvbufErrors
#kernel
UdpInDatagrams                  5                  0.0
UdpInErrors                     778                0.0
UdpRcvbufErrors                 778                0.0
```

`Recv-Q` is what lies in the box: 213,120 bytes, and `rb212992` is its size. (Each small packet counts with 960 bytes, because the kernel also counts its own bookkeeping.) `d778` and `UdpRcvbufErrors` say how many packets found no room.

Type `fg`, and the program runs again. It prints `reading 1` to `reading 222`, and nothing else ever comes. 222 and 778 are the thousand. The network has carried every one of them, the sender has seen no error, and a `tcpdump` on web would show all of them.

**The repair** is in the program: fetch faster, for example with one part that only fetches and a second one that works. A bigger box helps against short bursts, but not against a program that is always too slow. The program asks for it with `SO_RCVBUF`, and the administrator sets the limit with `sudo sysctl -w net.core.rmem_max=4194304`.

On your own machine, look at the counter while the trouble is there:

```bash
nstat -az UdpInErrors UdpRcvbufErrors     # Linux
netstat -s -p udp                         # macOS: look for "full socket buffers"
```

## Build it by hand

You will build the kernel's table of sockets, and let it decide for each packet who gets it. It is about 60 lines.

### Build 1: The UDP header

```python
import struct
from collections import deque


def checksum(data: bytes) -> int:
    if len(data) % 2:
        data += b"\0"
    total = sum(struct.unpack(f"!{len(data) // 2}H", data))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return ~total & 0xFFFF or 0xFFFF


def udp(src: str, sport: int, dst: str, dport: int, body: bytes) -> bytes:
    """Eight bytes of header. The checksum also covers the two IP addresses."""
    ends = bytes(map(int, f"{src}.{dst}".split(".")))
    size = 8 + len(body)
    head = struct.pack("!HHHH", sport, dport, size, 0)
    total = checksum(ends + struct.pack("!HH", 17, size) + head + body)
    return head[:6] + struct.pack("!H", total) + body
```

The checksum covers more than the packet's own bytes. The two IP addresses are counted too. So a packet that was delivered to the wrong machine by mistake does not pass the check.

### Build 2: Sockets and a machine

```python
class Socket:
    def __init__(self, program: str, local: tuple[str, int], peer: tuple[str, int] | None = None, room: int = 3) -> None:
        self.program, self.local, self.peer = program, local, peer
        self.box: deque[bytes] = deque()
        self.room, self.dropped = room, 0


class Machine:
    def __init__(self, address: str) -> None:
        self.address = address
        self.sockets: list[Socket] = []
        self.next_free = 32768
```

### Build 3: Take a door

```python
    def bind(self, program: str, address: str, port: int) -> Socket:
        for s in self.sockets:
            if s.local[1] == port and s.peer is None and (address in ("0.0.0.0", s.local[0]) or s.local[0] == "0.0.0.0"):
                raise OSError(f"address already in use: {port} belongs to {s.program}")
        self.sockets.append(Socket(program, (address, port)))
        return self.sockets[-1]

    def connect(self, program: str, peer: tuple[str, int]) -> Socket:
        port, self.next_free = self.next_free, self.next_free + 1      # any free port will do
        self.sockets.append(Socket(program, (self.address, port), peer))
        return self.sockets[-1]
```

These two are methods of `Machine`, so they are indented. `bind` is for servers, which want one particular port. `connect` is for clients, which take any.

### Build 4: Whose is it?

```python
    def arrive(self, src: str, dst: str, packet: bytes) -> str:
        """The kernel's question for every packet: whose is it?"""
        sport, dport, size, _ = struct.unpack("!HHHH", packet[:8])

        def score(s: Socket) -> int:
            if s.local[1] != dport or s.local[0] not in (dst, "0.0.0.0") or s.peer not in (None, (src, sport)):
                return -1
            return (s.peer is not None) * 2 + (s.local[0] == dst)       # the most exact one wins

        best = max(self.sockets, key=score, default=None)
        if best is None or score(best) < 0:
            return "nobody: send 'port unreachable'"
        if len(best.box) >= best.room:
            best.dropped += 1
            return f"{best.program}: its box is full, dropped"
        best.box.append(packet[8:size])
        return best.program
```

The most exact entry wins. It is the same thought as the longest prefix in routing. (A real kernel first checks the checksum and throws a damaged packet away. This one trusts every packet.)

### Build 5: Use it

```python
server = Machine("192.0.2.53")
server.bind("dns", "0.0.0.0", 53)
server.bind("metrics", "127.0.0.1", 9125)
try:
    server.bind("second dns", "0.0.0.0", 53)
except OSError as e:
    print("error:", e)

def send(dst: str, port: int, sport: int = 40000) -> None:
    packet = udp("192.168.10.20", sport, dst, port, b"hello")
    print(f"  to {dst}:{port:<6} {server.arrive('192.168.10.20', dst, packet)}")

print("packets from the laptop")
send("192.0.2.53", 53)
send("192.0.2.53", 9125)
send("192.0.2.53", 7777)

print("two programs on the laptop ask the same server")
laptop = Machine("192.168.10.20")
a, b = laptop.connect("browser", ("192.0.2.53", 53)), laptop.connect("mail", ("192.0.2.53", 53))
for s in (b, a):
    answer = udp("192.0.2.53", 53, *s.local, b"answer")
    print(f"  an answer to port {s.local[1]} is for:", laptop.arrive("192.0.2.53", laptop.address, answer))
fake = udp("198.51.100.66", 53, *a.local, b"lies")
print("  the same port, from a stranger:", laptop.arrive("198.51.100.66", laptop.address, fake))

print("a program that is too slow")
for _ in range(4):
    send("192.0.2.53", 53)
print("header:", udp("192.168.10.20", 40000, "192.0.2.53", 53, b"hello")[:8].hex(" "))
```

Put the five pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 5 inside `if __name__ == "__main__":`.

### Check it

```text
error: address already in use: 53 belongs to dns
packets from the laptop
  to 192.0.2.53:53     dns
  to 192.0.2.53:9125   nobody: send 'port unreachable'
  to 192.0.2.53:7777   nobody: send 'port unreachable'
two programs on the laptop ask the same server
  an answer to port 32769 is for: mail
  an answer to port 32768 is for: browser
  the same port, from a stranger: nobody: send 'port unreachable'
a program that is too slow
  to 192.0.2.53:53     dns
  to 192.0.2.53:53     dns
  to 192.0.2.53:53     dns: its box is full, dropped
  to 192.0.2.53:53     dns: its box is full, dropped
header: 9c 40 00 35 00 0d 92 9a
```

In the part about the slow program, only two of four packets fit into a box for three. The first question of the laptop, further up, is still lying in there. Nobody has fetched it.

- `metrics` listens on 127.0.0.1 only. A packet to the outside address does not find it, although the port is right.
- An answer from a stranger to a busy port is not accepted, because the socket knows whom it is talking to. A DNS program that skips this check can be fed lies.
- **Break it on purpose:** return 0 for everything that fits in `score`, whether exact or not. Then bind a program to port 32768 on the laptop, before the browser connects. It now receives the browser's answers.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Let several programs share one port, and spread the packets among them by the sender's address and port. Linux can do that (`SO_REUSEPORT`), and large DNS servers use it. (With four programs and 10,000 senders, each program gets about 2,500, and the same sender always gets the same program. That matters as soon as a program remembers something about its visitors.)
2. Send real packets: Python's `socket` module with `SOCK_DGRAM` takes ten lines for a server that answers each packet with the time. (Start it on web, and ask from the laptop with `echo hi | nc -u -w 1 192.0.2.80 7777`. If you stop the server and ask again, `tcpdump` shows "port unreachable".)
3. Write a client that asks again after one second if no answer comes, and gives up after three tries. How does it recognise a late answer to its first question? (Each question needs a number, which the server sends back. With a server whose first answer takes 1.5 seconds, the client reports nothing for question 1, throws the late answer away, and takes the answer to question 2. DNS does the same: the number is the `id` in its header.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code". For 2 and 3, start it with `serve`
# in one window, and with `ask 127.0.0.1` in another.
import socket
import sys
import time
import zlib


class SharingMachine(Machine):
    """1. Several programs may take the same port, if all of them say so."""

    def bind_shared(self, program: str, address: str, port: int) -> Socket:
        self.sockets.append(Socket(program, (address, port), room=10**6))
        return self.sockets[-1]

    def arrive(self, src: str, dst: str, packet: bytes) -> str:
        sport, dport = struct.unpack("!HH", packet[:4])
        group = [s for s in self.sockets
                 if s.local == (dst, dport) and s.peer is None]
        if len(group) < 2:
            return super().arrive(src, dst, packet)
        # The same sender gives the same number, so it gets the same program.
        chosen = group[zlib.crc32(f"{src}:{sport}".encode()) % len(group)]
        chosen.box.append(packet[8:])
        return chosen.program


def spread() -> None:
    server = SharingMachine("192.0.2.53")
    names = ["dns-1", "dns-2", "dns-3", "dns-4"]
    count = {name: 0 for name in names}
    for name in names:
        server.bind_shared(name, "192.0.2.53", 53)
    for i in range(10_000):
        who = f"10.0.{i // 250}.{i % 250 + 1}"
        packet = udp(who, 40000, "192.0.2.53", 53, b"?")
        count[server.arrive(who, "192.0.2.53", packet)] += 1
    print(count)


def serve(port: int, slow: bool = False) -> None:
    """2. Answer each packet with its own text and the time.
    With `slow`, the first answer comes 1.5 seconds late (for 3)."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.bind(("0.0.0.0", port))
    while True:
        text, who = s.recvfrom(1500)
        if slow:
            time.sleep(1.5)
            slow = False
        s.sendto(text + time.strftime(" %H:%M:%S").encode(), who)


def ask(address: str, port: int, tries: int = 3) -> str:
    """3. Ask, wait for a second, ask again. Each question has a number, and
    the server sends it back. So an old answer cannot pass for a new one."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect((address, port))              # hear only this one server
    for number in range(1, tries + 1):
        s.send(str(number).encode())
        end = time.monotonic() + 1
        while (left := end - time.monotonic()) > 0:
            s.settimeout(left)
            try:
                got, _, answer = s.recv(1500).decode().partition(" ")
            except TimeoutError:
                break
            except ConnectionRefusedError:
                return "port unreachable: nobody listens there"
            if got == str(number):
                return answer
            print(f"  late answer to question {got}, thrown away")
        print(f"  question {number}: nothing for a second")
    return "gave up"


if sys.argv[1:2] == ["serve"]:
    serve(7777, slow="slow" in sys.argv)
elif sys.argv[1:2] == ["ask"]:
    print(ask(sys.argv[2], 7777))
else:
    spread()
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
when a UDP packet arrives:
  if the checksum is wrong: drop it
  among all sockets with this port:
    leave out those that listen on another address
    leave out those that are talking to somebody else
    prefer the ones that name the other side, then those that name my address
  if none is left: send ICMP "port unreachable"
  else if its box is full: drop it, count it
  else: put it in the box and wake the program
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import struct
from collections import deque


def checksum(data: bytes) -> int:
    if len(data) % 2:
        data += b"\0"
    total = sum(struct.unpack(f"!{len(data) // 2}H", data))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return ~total & 0xFFFF or 0xFFFF


def udp(src: str, sport: int, dst: str, dport: int, body: bytes) -> bytes:
    """Eight bytes of header. The checksum also covers the two IP addresses."""
    ends = bytes(map(int, f"{src}.{dst}".split(".")))
    size = 8 + len(body)
    head = struct.pack("!HHHH", sport, dport, size, 0)
    total = checksum(ends + struct.pack("!HH", 17, size) + head + body)
    return head[:6] + struct.pack("!H", total) + body


class Socket:
    def __init__(self, program: str, local: tuple[str, int], peer: tuple[str, int] | None = None, room: int = 3) -> None:
        self.program, self.local, self.peer = program, local, peer
        self.box: deque[bytes] = deque()
        self.room, self.dropped = room, 0


class Machine:
    def __init__(self, address: str) -> None:
        self.address = address
        self.sockets: list[Socket] = []
        self.next_free = 32768

    def bind(self, program: str, address: str, port: int) -> Socket:
        for s in self.sockets:
            if s.local[1] == port and s.peer is None and (address in ("0.0.0.0", s.local[0]) or s.local[0] == "0.0.0.0"):
                raise OSError(f"address already in use: {port} belongs to {s.program}")
        self.sockets.append(Socket(program, (address, port)))
        return self.sockets[-1]

    def connect(self, program: str, peer: tuple[str, int]) -> Socket:
        port, self.next_free = self.next_free, self.next_free + 1      # any free port will do
        self.sockets.append(Socket(program, (self.address, port), peer))
        return self.sockets[-1]

    def arrive(self, src: str, dst: str, packet: bytes) -> str:
        """The kernel's question for every packet: whose is it?"""
        sport, dport, size, _ = struct.unpack("!HHHH", packet[:8])

        def score(s: Socket) -> int:
            if s.local[1] != dport or s.local[0] not in (dst, "0.0.0.0") or s.peer not in (None, (src, sport)):
                return -1
            return (s.peer is not None) * 2 + (s.local[0] == dst)       # the most exact one wins

        best = max(self.sockets, key=score, default=None)
        if best is None or score(best) < 0:
            return "nobody: send 'port unreachable'"
        if len(best.box) >= best.room:
            best.dropped += 1
            return f"{best.program}: its box is full, dropped"
        best.box.append(packet[8:size])
        return best.program


if __name__ == "__main__":
    server = Machine("192.0.2.53")
    server.bind("dns", "0.0.0.0", 53)
    server.bind("metrics", "127.0.0.1", 9125)
    try:
        server.bind("second dns", "0.0.0.0", 53)
    except OSError as e:
        print("error:", e)

    def send(dst: str, port: int, sport: int = 40000) -> None:
        packet = udp("192.168.10.20", sport, dst, port, b"hello")
        print(f"  to {dst}:{port:<6} {server.arrive('192.168.10.20', dst, packet)}")

    print("packets from the laptop")
    send("192.0.2.53", 53)
    send("192.0.2.53", 9125)
    send("192.0.2.53", 7777)

    print("two programs on the laptop ask the same server")
    laptop = Machine("192.168.10.20")
    a, b = laptop.connect("browser", ("192.0.2.53", 53)), laptop.connect("mail", ("192.0.2.53", 53))
    for s in (b, a):
        answer = udp("192.0.2.53", 53, *s.local, b"answer")
        print(f"  an answer to port {s.local[1]} is for:", laptop.arrive("192.0.2.53", laptop.address, answer))
    fake = udp("198.51.100.66", 53, *a.local, b"lies")
    print("  the same port, from a stranger:", laptop.arrive("198.51.100.66", laptop.address, fake))

    print("a program that is too slow")
    for _ in range(4):
        send("192.0.2.53", 53)
    print("header:", udp("192.168.10.20", 40000, "192.0.2.53", 53, b"hello")[:8].hex(" "))
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check, and the repair |
| --- | --- | --- |
| `Address already in use` | Another program has the port | `ss -lnp 'sport = :80'` shows which one. Stop it, or take another port |
| Works on the machine, refused from outside | It listens on 127.0.0.1 | `ss -lnt`, the address column. Change the listen address in its configuration, and *restart* it |
| Settings changed, reloaded, no effect | The program could not use them and kept the old ones | Its error log, and `ss -lnt`. Usually a restart, or a mistake in the file |
| `Permission denied` when binding | A port below 1024 without rights | Use a higher port, or give the program the right: `sudo setcap cap_net_bind_service=+ep /path/to/program` |
| `Cannot assign requested address` when a server starts | The machine does not have the address that it should listen on | `ip -br address`, and correct the address in the configuration |
| The same words when a client connects | All ephemeral ports to this target are in use | `ss -s`, and look for many `TIME-WAIT`. Use connections again instead of opening new ones: [TCP connections](/networking/transport/tcp-connections/) shows it |
| UDP: no answer and no error | Lost, dropped by a firewall, or the program ignored it | `tcpdump` on both sides. If it arrives, `ss -lnup` there: does somebody listen? |
| Gaps in sound or metrics under load | The program's box is full | `nstat -az UdpRcvbufErrors`, and `ss -uanm` shows whose. Make the program fetch faster |

To practise with faults that you do not know, use the six on [Cannot connect](/networking/diagnosis/cannot-connect/#six-silences-six-repairs).

## Check yourself

<details class="check">
<summary>Your browser has ten connections to the same web server. How does your kernel know which answer belongs to which?</summary>
<p>Each connection has its own random port on your side. The server's address and port are the same in all ten, and your port is different.</p>
</details>

<details class="check">
<summary>A database runs on a server. <code>ss</code> shows 127.0.0.1:5432. A colleague opens port 5432 in the firewall, and it still does not work. Why?</summary>
<p>The firewall was not the problem, or not the only one. The database accepts only connections from its own machine. It has to be told to listen on another address, and then the firewall matters.</p>
</details>

<details class="check">
<summary>Why does DNS use UDP and not first open a connection?</summary>
<p>It is one short question and one short answer. Opening a connection would cost a round trip more, and the server would have to remember something about millions of clients. If a packet is lost, the client simply asks again. For long answers, DNS does change to TCP.</p>
</details>

<details class="check">
<summary>You send a UDP packet and hear nothing. List what may have happened.</summary>
<p>The question was lost. The machine does not exist. A firewall dropped it. The program was too slow, its box of waiting packets was full, and the kernel threw yours away. The program got it and does not care to answer. The answer was lost. Or it was blocked on the way back. If the port were simply closed, you would usually have got "port unreachable".</p>
</details>
