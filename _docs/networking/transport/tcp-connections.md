---
title: "TCP connections"
description: Three packets open a conversation, four close it, and one ends it with a slammed door. Learn to read them, and a failed connection will tell you exactly where it failed.
level: Beginner
time: 60 min
prereqs:
  - /networking/transport/ports-and-udp/
next:
  - /networking/transport/tcp-reliability/
  - /networking/diagnosis/cannot-connect/
---

## The problem

You want to copy a file to a server. The network below promises nothing. Packets get lost, overtake each other, and sometimes arrive twice. If the two machines are to build something reliable on that, they must first agree on some things. Is the other one there? Is it willing? At which number do we begin to count? And at the end: did you get everything, may I forget you now?

**How do two machines that can only throw packets at each other come to share a conversation?**

## Building the idea

### Step 1: A connection is two notebooks

There is no wire between the two and no line that is reserved for them. The routers in between know nothing of it. A **TCP** connection consists only of two notes: one in your kernel and one in the server's. Each says: *I am talking to this address and port, I have sent up to this byte, and received up to that one.*

Opening a connection means writing both notebooks. Closing it means that both may be thrown away. And many strange faults come down to this: **one side still has its note, and the other does not.**

### Step 2: Three packets to open

Each side numbers its bytes. It does not begin at zero but at a random number, so that old packets of an earlier connection cannot be mistaken for new ones. So each side has to tell the other its number, and wants to hear that it has arrived.

1. Laptop: **SYN**, "I would like to talk. I start at 1000."
2. Server: **SYN-ACK**, "Fine, I expect 1001 next. I start at 5000."
3. Laptop: **ACK**, "Good, I expect 5001 next."

This is the **three-way handshake**. Why not two? After two, the server would not know whether its own number has arrived. After three, both know that both directions work.

It costs one full round trip before the first byte of the question can leave. To a server 100 ms away, that is 100 ms for nothing but hello.

### Step 3: Three ways to fail, and what each tells you

Here is the part that you will use every week:

| Answer to your SYN | The program says | What it means |
| --- | --- | --- |
| SYN-ACK | connected | The machine is there, and a program listens |
| **RST**, at once | *connection refused* | The machine is there, and **nobody listens** on this port. (Or a firewall answers with a no.) |
| "I cannot deliver this", after about three seconds | *no route to host* | A machine on the way knows that it goes no further. Mostly it is the last router, or your own kernel: it has asked for the hardware address ([ARP](/networking/link/arp/)), and nobody has answered. So the target is off, or the address is wrong. (If the same words come at once, they are a firewall's polite no: [more about it](/networking/diagnosis/error-messages/)) |
| Nothing at all | *timed out*, after a long time | The packet or its answer is lost without a word: a firewall that says nothing, a fault on the way back, or a machine that is off behind such a firewall |

Refused is good news. Routing works in both directions, the machine is alive, and you only need to look at the program. "No route" at least names a place: somebody has told you so, and [ICMP](/networking/ip/icmp/) carries the name of who it was. A timeout says the least.

### Step 4: Four packets to close

A connection consists of two directions, and each is closed by itself. **FIN** means: "I have nothing more to say." The other side confirms it, and may go on talking. When it is done as well, it sends its own FIN, and that one is confirmed, too. FIN, ACK, FIN, ACK: four packets.

Often you will count only three. If the other side has nothing more to say either, its ACK and its own FIN travel in one packet.

At every moment, each side is in a state that has a name. `ss` and `netstat` show it, and it tells you *whose turn it is*:

| State | What the notebook says |
| --- | --- |
| LISTEN | A program waits for visitors at this door. No connection yet |
| SYN-SENT | I have knocked, and nobody has answered |
| SYN-RECV | Somebody has knocked, I have answered, and the third packet is missing |
| ESTAB | Both notebooks are written. We can talk |
| FIN-WAIT-1 | I have said that I am done, and it is not confirmed yet |
| FIN-WAIT-2 | It is confirmed. I wait for the other side to be done as well |
| **CLOSE-WAIT** | The other side is done, and *my own program* has not closed yet |
| LAST-ACK | I have closed as well, and wait for the last confirmation |
| CLOSING | Both have said that they are done at the same moment, and mine is not confirmed yet. Very rare |
| **TIME-WAIT** | Both are done. The side that closed first remembers the connection for another minute, in case its last ACK was lost and the other one asks again |

SYN-RECV, FIN-WAIT-1 and LAST-ACK usually last for one round trip, so you hardly ever see them. If you see many, answers get lost.

Many connections in TIME-WAIT are normal on a busy machine. Many in CLOSE-WAIT are a **bug in the program**. The other side has said goodbye, and the program does not notice.

### Step 5: The slammed door

A **RST**, reset, ends everything at once. The kernel sends one when something arrives that it can make no sense of. Think of a server that was restarted. Your notebook says "connected", and the server's was lost in the restart. You send something, and it answers with RST: "I don't know you." Your program reports *connection reset by peer*.

Firewalls and load balancers also send resets, when they want to be rid of a connection.

### Step 6: A connection can be dead without anyone knowing

Suppose the server's power fails, or somebody pulls a cable. No FIN comes, and no RST. Your side goes on believing in the connection. If you send nothing, you will *never* find out. On Linux, only after two hours does the kernel send a test packet, a **keepalive**, and only if the program has asked for it.

If you do send something, the kernel repeats it with longer and longer pauses, and gives up after about 15 minutes.

So good programs set their own time limits, and do not leave it to TCP.

## What people get wrong

- **"The connection is broken because a cable was unplugged for a minute."** TCP does not care. Plug it in again, and it goes on, unless one side had something to send and gave up.
- **"The server is refusing me, so it is the firewall."** Refused usually means that no program listens. Firewalls mostly drop in silence.
- **"The port is open, so the service works."** The kernel completes the handshake even if the program behind it hangs. You need to see a real answer.
- **"TIME-WAIT is a leak."** It is a safety measure and goes away after a minute.
- **"One message sent is one message received."** TCP carries a stream of bytes. Two sends can arrive in one piece, or one send in two. The program has to mark where a message ends.

## Try it yourself

{% include viz.html type="message-ladder" group="tcp" title="Conversations over TCP" %}

1. **Opening a connection.** When can the laptop send its first byte, and when does web know that all is well?
2. **Nothing is listening**, then **A firewall drops it.** Compare how long it takes until the user sees an error.
3. **Closing politely.** Which side ends up in TIME-WAIT, and why that one?

{% include viz.html type="packet-bytes" packet="tcp" title="A SYN, byte by byte" %}

## See it for real

### A whole conversation, packet by packet

In [the lab](/networking/foundations/the-lab/), a small program on web takes one visitor, reads, thinks for four seconds, answers "bye" and ends. It is written in one line of Python, because it should do exactly this and nothing else. In a second window, `tcpdump` watches. In a third one, the laptop says hello. (`-N` means: when I have nothing more to send, say so with a FIN.)

```text
web$ python3 -c 'import socket, time; s = socket.create_server(("", 9000)); c, who = s.accept(); print(c.recv(100)); time.sleep(4); c.send(b"bye\n")'
b'hello\n'
laptop$ echo hello | nc -N 192.0.2.80 9000
bye
laptop$ tcpdump -ttttt -n -i eth0 tcp port 9000
 00:00:00.000000 IP 192.168.10.20.48950 > 192.0.2.80.9000: Flags [S], seq 945579433, win 64240, length 0
 00:00:00.047884 IP 192.0.2.80.9000 > 192.168.10.20.48950: Flags [S.], seq 1605384775, ack 945579434, win 65160, length 0
 00:00:00.048134 IP 192.168.10.20.48950 > 192.0.2.80.9000: Flags [.], ack 1, win 502, length 0
 00:00:00.050618 IP 192.168.10.20.48950 > 192.0.2.80.9000: Flags [P.], seq 1:7, ack 1, win 502, length 6
 00:00:00.051403 IP 192.168.10.20.48950 > 192.0.2.80.9000: Flags [F.], seq 7, ack 1, win 502, length 0
 00:00:00.074331 IP 192.0.2.80.9000 > 192.168.10.20.48950: Flags [.], ack 7, win 510, length 0
 00:00:00.115388 IP 192.0.2.80.9000 > 192.168.10.20.48950: Flags [.], ack 8, win 510, length 0
 00:00:04.080271 IP 192.0.2.80.9000 > 192.168.10.20.48950: Flags [P.], seq 1:5, ack 8, win 510, length 4
 00:00:04.080469 IP 192.168.10.20.48950 > 192.0.2.80.9000: Flags [.], ack 5, win 502, length 0
 00:00:04.101142 IP 192.0.2.80.9000 > 192.168.10.20.48950: Flags [F.], seq 5, ack 8, win 510, length 0
 00:00:04.101274 IP 192.168.10.20.48950 > 192.0.2.80.9000: Flags [.], ack 6, win 502, length 0
```

(The options are left out here. To make it easier to read, tcpdump counts the bytes from 1 after the first packets.)

Read the flags: `S` is SYN, `.` is ACK, `P` means "pass this on to the program now", and `F` is FIN.

- **Lines 1 to 3, the opening.** The first two carry the random starting numbers. The third packet leaves after 48 ms. That was the round trip of this moment, and until then not one letter has been sent.
- **Line 4**: `hello`, with length 6 because of the line end. **Line 5**: the laptop's FIN, less than a millisecond later.
- **Lines 6 and 7**: web confirms the text (`ack 7`), and then the FIN (`ack 8`). A FIN counts like one byte.
- **Lines 8 and 9**: four seconds later, web speaks. *The laptop has long said goodbye, and still receives and confirms.* The two directions really are separate.
- **Lines 10 and 11**: web's FIN, and the last ACK.

During the four seconds, look at both notebooks:

```text
laptop$ ss -tan "dport = :9000"
State      Recv-Q Send-Q Local Address:Port  Peer Address:PortProcess
FIN-WAIT-2 0      0      192.168.10.20:48950   192.0.2.80:9000
web$ ss -tan "sport = :9000"
State      Recv-Q Send-Q Local Address:Port Peer Address:Port Process
LISTEN     0      128          0.0.0.0:9000      0.0.0.0:*
CLOSE-WAIT 0      0         192.0.2.80:9000  203.0.113.2:48950
```

The laptop waits for web, and web's program has not closed yet. (On web, the visitor has the office's public address, because of [NAT](/networking/ip/nat/).) And after the end:

```text
laptop$ ss -tano "dport = :9000"
State     Recv-Q Send-Q Local Address:Port  Peer Address:PortProcess
TIME-WAIT 0      0      192.168.10.20:48950   192.0.2.80:9000 timer:(timewait,57sec,0)
web$ ss -tan "sport = :9000"
State Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
```

Web has forgotten everything. The laptop closed first, so it is the one that remembers. `-o` shows the clock: another 57 seconds.

### Four answers to a knock

**Connected** you have seen. **Refused**: port 81 has no program. The answer takes one round trip, and `R` is the reset:

```text
laptop$ nc -vz -w 3 192.0.2.80 81
nc: connect to 192.0.2.80 port 81 (tcp) failed: Connection refused
laptop$ tcpdump -t -n -i eth0 tcp port 81
IP 192.168.10.20.44492 > 192.0.2.80.81: Flags [S], seq 2393183679, win 64240, length 0
IP 192.0.2.80.81 > 192.168.10.20.44492: Flags [R.], seq 0, ack 2393183680, win 0, length 0
```

**No route to host**: nobody has the address 192.168.10.99. The laptop's own kernel has asked for its hardware address three times, once per second, and gives up:

```text
laptop$ time nc -v 192.168.10.99 80
nc: connect to 192.168.10.99 port 80 (tcp) failed: No route to host
real	0m3.145s
laptop$ ip neigh show 192.168.10.99
192.168.10.99 dev eth0 FAILED
```

**Silence**: a firewall throws the packets away. Nobody has set a time limit here, so the kernel's own applies:

```text
$ sudo ./netlab.sh break firewall
The office router silently drops traffic to the web server's port 443.
laptop$ time nc -vz 192.0.2.80 443
nc: connect to 192.0.2.80 port 443 (tcp) failed: Connection timed out
real	2m15.654s
laptop$ tcpdump -ttttt -n -i eth0 tcp port 443
 00:00:00.000000 IP 192.168.10.20.39088 > 192.0.2.80.443: Flags [S], seq 1760694359, win 64240, length 0
 00:00:01.042842 IP 192.168.10.20.39088 > 192.0.2.80.443: Flags [S], seq 1760694359, win 64240, length 0
 00:00:02.065551 IP 192.168.10.20.39088 > 192.0.2.80.443: Flags [S], seq 1760694359, win 64240, length 0
 00:00:03.089339 IP 192.168.10.20.39088 > 192.0.2.80.443: Flags [S], seq 1760694359, win 64240, length 0
 00:00:04.113226 IP 192.168.10.20.39088 > 192.0.2.80.443: Flags [S], seq 1760694359, win 64240, length 0
 00:00:05.137006 IP 192.168.10.20.39088 > 192.0.2.80.443: Flags [S], seq 1760694359, win 64240, length 0
 00:00:07.185194 IP 192.168.10.20.39088 > 192.0.2.80.443: Flags [S], seq 1760694359, win 64240, length 0
 00:00:11.217388 IP 192.168.10.20.39088 > 192.0.2.80.443: Flags [S], seq 1760694359, win 64240, length 0
 00:00:19.345257 IP 192.168.10.20.39088 > 192.0.2.80.443: Flags [S], seq 1760694359, win 64240, length 0
 00:00:35.729543 IP 192.168.10.20.39088 > 192.0.2.80.443: Flags [S], seq 1760694359, win 64240, length 0
 00:01:07.985430 IP 192.168.10.20.39088 > 192.0.2.80.443: Flags [S], seq 1760694359, win 64240, length 0
```

Eleven attempts, first once per second, then with pauses that double each time. After 135 seconds, the kernel gives up. A person has closed the window long before that. So always give your tools a limit of their own, such as `nc -w 3` or `curl -m 10`. While it waits, `ss -tan state syn-sent` shows the open question.

### Who has refused?

A reset can also come from a firewall that pretends to be the server. Let the office router refuse port 443 in web's name, and compare with port 81, where web itself refuses. `-v` shows the TTL:

```text
gw$ nft insert rule inet filter forward ip daddr 192.0.2.80 tcp dport 443 reject with tcp reset
laptop$ nc -vz -w 3 192.0.2.80 443; nc -vz -w 3 192.0.2.80 81
nc: connect to 192.0.2.80 port 443 (tcp) failed: Connection refused
nc: connect to 192.0.2.80 port 81 (tcp) failed: Connection refused
laptop$ tcpdump -t -n -v -i eth0 src 192.0.2.80 and tcp
IP (tos 0x0, ttl 64, id 0, offset 0, flags [DF], proto TCP (6), length 40)
    192.0.2.80.443 > 192.168.10.20.43648: Flags [R.], cksum 0x8d27 (incorrect -> 0x7234), seq 0, ack 660659443, win 0, length 0
IP (tos 0x0, ttl 61, id 0, offset 0, flags [DF], proto TCP (6), length 40)
    192.0.2.80.81 > 192.168.10.20.44504: Flags [R.], cksum 0xf12b (correct), seq 0, ack 2789203246, win 0, length 0
```

The words are the same, and the sender's address is the same. But the first one has a TTL of 64, so **no router has touched it**: it comes from the first router itself. The real answer has passed three routers and has 61. Repair the rule and not the server. (`sudo ./netlab.sh fix` takes it out.)

### Practise: three knocks

You can narrow down a fault with three commands, before you look at anything else. They go to one machine through two doors, and to a second machine nearby:

```bash
nc -vz -w 5 192.0.2.80 443         # web, far away
nc -vz -w 5 192.0.2.80 80          # web, another door
nc -vz -w 5 192.168.20.5 22        # the file server, one router away
```

Let the lab hide one of seven faults:

```bash
sudo ./netlab.sh break $(shuf -n 1 -e service-down firewall no-nat \
  stale-arp gateway mask loop) > /dev/null
```

Knock three times on the laptop, and say where the fault must be and where it cannot be. Then open the table. Do it until you no longer need it, and always end with `sudo ./netlab.sh fix`.

<details class="check" markdown="1">
<summary>What the three answers mean</summary>

| web 443 | web 80 | files 22 | So |
| --- | --- | --- | --- |
| refused | refused | works | The way is good, and web is alive. The *program* on web is stopped, or listens on the wrong address (`service-down`) |
| silence | works | works | The way is good, and the program is there. Something filters exactly this port (`firewall`) |
| silence | silence | works | The fault is behind the office. The packets or the answers get lost without a word (`no-nat`, and a missing way back looks the same) |
| silence | silence | silence | Everything that leaves the laptop gets lost, so it is close to the laptop (`stale-arp`) |
| no route | no route | no route | The laptop cannot even hand the packets over: its router does not answer (`gateway`) |
| works | works | no route | Far is good and near is not. So the laptop takes the file server for a neighbour, and asks for it in its own network (`mask`) |
| no route | no route | works | A router outside has given up and has said so. `ping` or [traceroute](/networking/tools/traceroute/) shows which one (`loop`) |

</details>

### "Connection reset by peer"

Here web takes the visitor, and hangs up after a second without having read the question. This is what a program does when it crashes in the middle of its work:

```text
web$ python3 -c 'import socket, time; s = socket.create_server(("", 9003)); c, who = s.accept(); time.sleep(1); c.close()'
laptop$ curl -sS http://192.0.2.80:9003/
curl: (56) Recv failure: Connection reset by peer
laptop$ tcpdump -t -n -i eth0 tcp port 9003
IP 192.168.10.20.50566 > 192.0.2.80.9003: Flags [S], seq 3100299318, win 64240, length 0
IP 192.0.2.80.9003 > 192.168.10.20.50566: Flags [S.], seq 2854732369, ack 3100299319, win 65160, length 0
IP 192.168.10.20.50566 > 192.0.2.80.9003: Flags [.], ack 1, win 502, length 0
IP 192.168.10.20.50566 > 192.0.2.80.9003: Flags [P.], seq 1:79, ack 1, win 502, length 78
IP 192.0.2.80.9003 > 192.168.10.20.50566: Flags [.], ack 79, win 509, length 0
IP 192.0.2.80.9003 > 192.168.10.20.50566: Flags [R.], seq 1, ack 79, win 509, length 0
```

The opening went well, and the question was delivered (`ack 79`). Then comes `R.`, from web itself. (If the program had read the question before it died, you would see a normal FIN, and curl would say *Empty reply from server*.) So do not look for the fault in the network. Read the log of the program on web, at exactly this second.

### A program that never closes: find it, repair it, prove it

This one reads and then forgets to close:

```text
web$ python3 -c 'import socket, time; s = socket.create_server(("", 9002)); c, who = s.accept(); print(c.recv(100)); time.sleep(600)'
laptop$ echo hello | timeout 2 nc -N 192.0.2.80 9002
web$ ss -tanp state close-wait
Recv-Q Send-Q Local Address:Port Peer Address:Port Process
1      0         192.0.2.80:9002  203.0.113.2:33686 users:(("python3",pid=25824,fd=4))
```

The laptop has said goodbye long ago. `CLOSE-WAIT` stays until the program closes or ends. No timer of the kernel ever cleans it up, because the kernel cannot know whether the program still has something to say. (The 1 under `Recv-Q` is the goodbye itself, which the program has not fetched. You see 0 if it arrived together with the text.) Every connection counts as an open file, and a program usually may have 1,024 of them. Then it can take no more visitors: *Too many open files*.

`p` in `ss -tanp` **finds** the program: python3, number 25824. The **repair** at once is to restart it: end it with Ctrl+C, and the kernel closes everything that it had. The repair that lasts is in the code, where every connection must be closed on every way out, also after an error. In Python, `with` does that:

```python
with c:                 # closes c at the end, whatever happens in between
    print(c.recv(100))
```

And the **proof** is that this line stays at zero while visitors come and go:

```bash
ss -Htan state close-wait | wc -l     # H leaves out the headline
```

### A cable is cut, and nobody notices

Connect the laptop to web and leave both windows open: `nc -l 9000` on web, and `nc 192.0.2.80 9000` on the laptop. Then pull the cable between the office router and the office network:

```text
gw$ ip link set eth0 down
laptop$ ss -tano "dport = :9000"
State Recv-Q Send-Q Local Address:Port  Peer Address:PortProcess
ESTAB 0      0      192.168.10.20:48492   192.0.2.80:9000
web$ ss -tan state established "sport = :9000"
Recv-Q Send-Q Local Address:Port Peer Address:Port Process
0      0         192.0.2.80:9000  203.0.113.2:48492
```

Both notebooks say ESTAB. Nothing has been sent, so nothing is missing. It would still look like this tomorrow. Now type "are you there?" on the laptop, and look again after eight seconds:

```text
laptop$ ss -tano "dport = :9000"
State Recv-Q Send-Q Local Address:Port  Peer Address:PortProcess
ESTAB 0      15     192.168.10.20:48492   192.0.2.80:9000 timer:(on,056ms,4)
```

`Send-Q 15`: fifteen bytes wait for a confirmation. `timer:(on,056ms,4)`: they have been repeated four times, and the next attempt leaves in 56 ms. (Careful with longer times. `ss` writes 1.105 *seconds* as `1.105ms`. A point in the number means seconds.) The pauses double each time, up to two minutes. After about 15 minutes, the kernel gives up, and only then does the program hear of it: *Connection timed out*, or *No route to host*, if its own machine has looked for the router in vain in the meantime, as here. (`nc` prints neither of them. It just ends.)

Put the cable back in before that, and watch the window on web:

```text
gw$ ip link set eth0 up
```

The text arrives, and neither program has noticed anything but a pause. But it did not arrive at once. In this run the cable was back after 9.7 seconds, and the text came after 18.2. The laptop does not know that the cable is back. It only tries again when its timer ends, and that pause had grown to eight seconds. This is why a program "still hangs for a while" after a network fault has been repaired. (End with `sudo ./netlab.sh fix`: with the cable, the router has also lost its IPv6 address.)

Two settings help a program to notice sooner. **Keepalive** sends an empty question when nobody has said anything for a while. `sysctl net.ipv4.tcp_keepalive_time` says after how long (7,200 seconds), and SSH has its own: `ServerAliveInterval 30` in `~/.ssh/config`. And a limit for data that nobody confirms, `TCP_USER_TIMEOUT`, is set by the program for its own connection.

**A server needs this more than anybody else.** Its visitors go away without a goodbye: a phone loses the network, a van is switched off. The server has nothing to send to them, so it never notices. Its list of connections grows by some lines each day, until one morning it says "too many open files". Many people then type `sysctl -w net.ipv4.tcp_keepalive_time=...` and nothing changes, because the kernel only asks for programs that *want* it. `ss -o` shows whether this one does:

```text
web$ nc -lk 9001 > /dev/null &
laptop$ sleep 1000 | nc 192.0.2.80 9001 &
web$ sysctl -w net.ipv4.tcp_keepalive_time=10
web$ ss -tno state established '( sport = :9001 )'
Recv-Q Send-Q Local Address:Port Peer Address:Port Process
0      0         192.0.2.80:9001  203.0.113.2:53762
```

No `timer` at the end of the line, so nobody will ever ask. A program asks for it with four lines for each visitor. Here is a small server that does. Save it as `/tmp/vans.py`:

```py
import socket
import threading


def visitor(connection):
    connection.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)
    for name, value in ((socket.TCP_KEEPIDLE, 10),    # quiet for 10 s: ask
                        (socket.TCP_KEEPINTVL, 3),    # no answer: again after 3 s
                        (socket.TCP_KEEPCNT, 3)):     # three times, then give up
        connection.setsockopt(socket.IPPROTO_TCP, name, value)
    try:
        while connection.recv(1000):
            pass
        print("said goodbye", flush=True)
    except OSError as error:
        print("lost:", error.strerror, flush=True)
    connection.close()


server = socket.create_server(("", 9000))
while True:
    connection, _ = server.accept()
    threading.Thread(target=visitor, args=(connection,), daemon=True).start()
```

(The numbers are small for the experiment. In real life, take one or two minutes for the first.) A visitor connects, and then the router swallows everything in both directions. For the server, that is a van that has been switched off:

```text
web$ python3 /tmp/vans.py > /tmp/vans.log &
laptop$ sleep 1000 | nc 192.0.2.80 9000 &
web$ ss -tno state established '( sport = :9000 )'
Recv-Q Send-Q Local Address:Port Peer Address:Port Process
0      0         192.0.2.80:9000  203.0.113.2:49996 timer:(keepalive,8.988ms,0)
gw$ nft add table ip cut
gw$ nft add chain ip cut f '{ type filter hook forward priority 0; }'
gw$ nft add rule ip cut f tcp dport 9000 drop
gw$ nft add rule ip cut f tcp sport 9000 drop
(12 seconds later)
web$ ss -tno state established '( sport = :9000 )'
Recv-Q Send-Q Local Address:Port Peer Address:Port Process
0      0         192.0.2.80:9000  203.0.113.2:49996 timer:(keepalive,2.481ms,2)
(and 10 seconds after that)
web$ ss -tno state established '( sport = :9000 )'
Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
web$ cat /tmp/vans.log
lost: Connection timed out
```

First the timer, then two questions without an answer, and then the line is gone. The program has heard of it and has tidied up. **That is also how you test it:** cut the visitor off. Do not end its program, for then the kernel would still say goodbye politely.

### Out of doors

A connection in TIME-WAIT still occupies its port. Normally the laptop has 28,232 of them. Give it only two, and see what happens to somebody who opens a new connection for every small thing:

```text
laptop$ sysctl -w net.ipv4.ip_local_port_range="50000 50001"
net.ipv4.ip_local_port_range = 50000 50001
laptop$ curl -sS -o /dev/null -w "%{http_code} from port %{local_port}\n" http://192.0.2.80/
200 from port 50000
laptop$ curl -sS -o /dev/null -w "%{http_code} from port %{local_port}\n" http://192.0.2.80/
200 from port 50001
laptop$ curl -sS -o /dev/null -w "%{http_code} from port %{local_port}\n" http://192.0.2.80/
curl: (7) Failed to connect to 192.0.2.80 port 80 after 6 ms: Couldn't connect to server
laptop$ nc -v 192.0.2.80 80 < /dev/null
nc: connect to 192.0.2.80 port 80 (tcp) failed: Cannot assign requested address
laptop$ ss -tano state time-wait "dport = :80"
Recv-Q Send-Q Local Address:Port  Peer Address:PortProcess
0      0      192.168.10.20:50001   192.0.2.80:80   timer:(timewait,57sec,0)
0      0      192.168.10.20:50000   192.0.2.80:80   timer:(timewait,56sec,0)
```

`curl` says only that it "couldn't connect", and `nc` gives the real reason: **Cannot assign requested address**. No packet has left the laptop. With all 28,232 ports, it takes more than 470 new connections per second to the same server and port. A busy proxy or a program that asks a database a thousand times per second gets there.

A minute later, the two ports are free again. The real cure is to ask several questions through one connection:

```text
laptop$ curl -s -w "%{num_connects} new connection, port %{local_port}\n" -o /dev/null http://192.0.2.80/ -o /dev/null http://192.0.2.80/ -o /dev/null http://192.0.2.80/
1 new connection, port 50000
0 new connection, port 50000
0 new connection, port 50000
laptop$ sysctl -w net.ipv4.ip_local_port_range="32768 60999"
net.ipv4.ip_local_port_range = 32768 60999
```

Three pages, one connection, one port. In programs this is called a *connection pool* or a *session*. It also saves the round trip of each handshake. Kept connections have faults of their own, and [a later page](/networking/transport/reusing-connections/) is about them.

## Build it by hand

You will build both ends of a connection as a machine with states, and watch every state change. It is about 75 lines.

### Build 1: What travels

```python
from dataclasses import dataclass


@dataclass
class Segment:
    flags: str                      # S = start, A = ack, F = finished, R = reset
    seq: int = 0
    ack: int = 0
    data: str = ""

    def __str__(self) -> str:
        names = {"S": "SYN", "A": "ACK", "F": "FIN", "R": "RST"}
        text = "+".join(names[f] for f in self.flags) + f" seq={self.seq}"
        return text + (f" ack={self.ack}" if "A" in self.flags else "") + (f" '{self.data}'" if self.data else "")
```

### Build 2: One end

```python
class End:
    def __init__(self, name: str, first: int, state: str = "CLOSED") -> None:
        self.name, self.state = name, state
        self.next = first           # number of the next byte I will send
        self.expect = 0             # number of the next byte I want to get
        self.got = ""

    def make(self, flags: str, data: str = "") -> Segment:
        s = Segment(flags, self.next, self.expect, data)
        self.next += len(data) + ("S" in flags) + ("F" in flags)      # SYN and FIN count as one byte
        return s

    def open(self) -> Segment:
        self.state = "SYN-SENT"
        return self.make("S")

    def send(self, data: str) -> Segment:
        return self.make("A", data)

    def close(self) -> Segment:
        self.state = {"ESTABLISHED": "FIN-WAIT-1", "CLOSE-WAIT": "LAST-ACK"}[self.state]
        return self.make("FA")
```

A SYN and a FIN each use up one number, although they carry no byte. This way they can be confirmed like data.

### Build 3: React to what arrives

```python
    def receive(self, s: Segment) -> Segment | None:
        if "R" in s.flags:
            self.state = "CLOSED (reset)"
            return None
        if self.state == "CLOSED":                                     # nobody lives here
            return Segment("R", s.ack) if "A" in s.flags else Segment("RA", 0, s.seq + 1)
        if self.state == "LISTEN" and s.flags == "S":
            self.state, self.expect = "SYN-RECEIVED", s.seq + 1
            return self.make("SA")
        if self.state == "SYN-SENT" and s.flags == "SA":
            self.state, self.expect = "ESTABLISHED", s.seq + 1
            return self.make("A")
        mine_is_acked = "A" in s.flags and s.ack == self.next
        if self.state == "SYN-RECEIVED" and mine_is_acked:
            self.state = "ESTABLISHED"
        elif self.state == "FIN-WAIT-1" and mine_is_acked:
            self.state = "FIN-WAIT-2"
        elif self.state == "CLOSING" and mine_is_acked:
            self.state = "TIME-WAIT"
        elif self.state == "LAST-ACK" and mine_is_acked:
            self.state = "CLOSED"
            return None
        if s.seq != self.expect:
            return self.make("A")                                      # not what I expected: say what I want
        if s.data:
            self.got += s.data
            self.expect += len(s.data)
        if "F" in s.flags:
            self.expect += 1
            self.state = {"ESTABLISHED": "CLOSE-WAIT", "FIN-WAIT-1": "CLOSING",
                          "FIN-WAIT-2": "TIME-WAIT"}.get(self.state, self.state)
        return self.make("A") if s.data or "F" in s.flags else None
```

This is one more method of `End`, so it is indented. Read it as a list of situations. The order matters. A closed end answers everything with a reset. If the packet carried an ACK, the reset takes its number from there, so it has exactly the number that the other side expects next. Our model obeys every reset. A real kernel compares this number first, because otherwise anybody could cut your connections with invented resets.

### Build 4: Let them talk

```python
def pass_on(a: End, b: End, s: Segment | None) -> None:
    """Carry a segment from a to b, then the answer back, until nobody has more to say."""
    while s:
        answer = b.receive(s)
        print(f"  {a.name:>6} > {b.name:6} {str(s):34} {a.name}: {a.state:12} {b.name}: {b.state}")
        a, b, s = b, a, answer
```

### Build 5: Use it

```python
laptop, web = End("laptop", 1000), End("web", 5000, "LISTEN")
print("open")
pass_on(laptop, web, laptop.open())
print("talk")
pass_on(laptop, web, laptop.send("hello"))
pass_on(web, laptop, web.send("hi!"))
print("close, one side after the other")
pass_on(laptop, web, laptop.close())
pass_on(web, laptop, web.close())

print("\nnobody is listening")
laptop, web = End("laptop", 2000), End("web", 0)
pass_on(laptop, web, laptop.open())

print("\nthe server was restarted and has forgotten everything")
laptop, web = End("laptop", 3000, "ESTABLISHED"), End("web", 0)
laptop.expect = 7001
pass_on(laptop, web, laptop.send("hello?"))
```

Put the five pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 5 inside `if __name__ == "__main__":`.

### Check it

```text
open
  laptop > web    SYN seq=1000                       laptop: SYN-SENT     web: SYN-RECEIVED
     web > laptop SYN+ACK seq=5000 ack=1001          web: SYN-RECEIVED laptop: ESTABLISHED
  laptop > web    ACK seq=1001 ack=5001              laptop: ESTABLISHED  web: ESTABLISHED
talk
  laptop > web    ACK seq=1001 ack=5001 'hello'      laptop: ESTABLISHED  web: ESTABLISHED
     web > laptop ACK seq=5001 ack=1006              web: ESTABLISHED  laptop: ESTABLISHED
     web > laptop ACK seq=5001 ack=1006 'hi!'        web: ESTABLISHED  laptop: ESTABLISHED
  laptop > web    ACK seq=1006 ack=5004              laptop: ESTABLISHED  web: ESTABLISHED
close, one side after the other
  laptop > web    FIN+ACK seq=1006 ack=5004          laptop: FIN-WAIT-1   web: CLOSE-WAIT
     web > laptop ACK seq=5004 ack=1007              web: CLOSE-WAIT   laptop: FIN-WAIT-2
     web > laptop FIN+ACK seq=5004 ack=1007          web: LAST-ACK     laptop: TIME-WAIT
  laptop > web    ACK seq=1007 ack=5005              laptop: TIME-WAIT    web: CLOSED

nobody is listening
  laptop > web    SYN seq=2000                       laptop: SYN-SENT     web: CLOSED
     web > laptop RST+ACK seq=0 ack=2001             web: CLOSED       laptop: CLOSED (reset)

the server was restarted and has forgotten everything
  laptop > web    ACK seq=3000 ack=7001 'hello?'     laptop: ESTABLISHED  web: CLOSED
     web > laptop RST seq=7001                       web: CLOSED       laptop: CLOSED (reset)
```

- The handshake is exactly the one in the capture, with other numbers.
- After the laptop's FIN, web is in CLOSE-WAIT and could go on sending for as long as it likes.
- In the last case the laptop believes in a connection that no longer exists, and learns the truth only when it speaks.
- **Break it on purpose:** do not call `web.close()`. The laptop stays in FIN-WAIT-2 and web in CLOSE-WAIT. You have just built the bug from above.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Let the laptop's last ACK get lost. What does web do, and what is TIME-WAIT good for? (Web stays in LAST-ACK and repeats its FIN. A laptop in TIME-WAIT confirms it once more, and web ends as CLOSED. A laptop that has forgotten everything answers with RST, and web's program reports an error after a conversation in which nothing went wrong.)
2. Send 100,000 SYNs from invented addresses to your model, and never the third packet. How many notes does the server have to keep? (All 100,000, or with 256 places, 256 notes that lead nowhere and 99,744 visitors turned away, the honest ones among them.) This is a SYN flood, and *SYN cookies* are the answer to it: the server keeps no note at all. Its starting number is a sum of the visitor's address and a secret. How can it then tell an honest third packet from an invented one? (The packet confirms this number plus one. Only somebody who has received the SYN-ACK can know it.)
3. Let both sides call `open()` at the same moment. TCP allows it. Which states do you need? (No new ones. SYN-SENT must also accept a plain SYN. Both go to SYN-RECEIVED, and then to ESTABLISHED.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
import hashlib


class TimedEnd(End):
    """1. An end that repeats its FIN, and that remembers for a minute."""

    def receive(self, s: Segment) -> Segment | None:
        if self.state == "TIME-WAIT" and "F" in s.flags:
            return Segment("A", self.next, self.expect)     # say it again
        return super().receive(s)

    def repeat_fin(self) -> Segment:
        return Segment("FA", self.next - 1, self.expect)    # the same number


def lost_last_ack(remembers: bool) -> None:
    a = TimedEnd("laptop", 1007, "FIN-WAIT-2")
    b = TimedEnd("web", 5004, "CLOSE-WAIT")
    a.expect, b.expect = 5004, 1007
    a.receive(b.close())                                    # its ACK is lost
    if not remembers:
        a.state = "CLOSED"                                  # no TIME-WAIT
    print("after the loss:", a.state, "/", b.state)
    answer = a.receive(b.repeat_fin())                      # after 200 ms
    b.receive(answer)
    print("  web repeats its FIN, laptop answers:", answer)
    print("  web ends as:", b.state)


def flood(places: int, count: int) -> tuple[int, int]:
    """2. A server that writes a note for each SYN, with room for some."""
    notes = [End("web", 5000, "LISTEN") for _ in range(places)]
    refused = 0
    for number in range(count):
        free = notes[number] if number < places else None
        if free is None:
            refused += 1
        else:
            free.receive(Segment("S", number))
    return sum(n.state == "SYN-RECEIVED" for n in notes), refused


def cookie(who: str, their_number: int, secret: str = "s3cret") -> int:
    """The server's first number is a sum that only the server can make."""
    text = f"{who}/{their_number}/{secret}".encode()
    return int.from_bytes(hashlib.sha256(text).digest()[:4], "big")


def third_packet_is_real(who: str, s: Segment) -> bool:
    """No note was kept. The ACK itself proves that a SYN-ACK arrived."""
    return s.ack == (cookie(who, s.seq - 1) + 1) % 2**32


class EagerEnd(End):
    """3. Both open at once: a SYN arrives while my own is on its way."""

    def receive(self, s: Segment) -> Segment | None:
        if self.state == "SYN-SENT" and s.flags == "S":
            self.state, self.expect = "SYN-RECEIVED", s.seq + 1
            return Segment("SA", self.next - 1, self.expect)
        if self.state == "SYN-RECEIVED" and s.flags == "SA":
            self.state = "ESTABLISHED"
            return None
        return super().receive(s)


print("1. with TIME-WAIT")
lost_last_ack(True)
print("1. without")
lost_last_ack(False)

print("2.", flood(256, 100_000))
mine = cookie("192.168.10.20:40000", 1000)
good = Segment("A", 1001, (mine + 1) % 2**32)
print("   honest visitor:",
      third_packet_is_real("192.168.10.20:40000", good))
print("   guessed number:",
      third_packet_is_real("10.6.6.6:1234", Segment("A", 1001, 42)))

a, b = EagerEnd("left", 1000), EagerEnd("right", 5000)
from_a, from_b = a.open(), b.open()                         # they cross
from_a, from_b = a.receive(from_b), b.receive(from_a)
print("3.", a.state, "/", b.state, "|", from_a)
a.receive(from_b), b.receive(from_a)
print("  ", a.state, "/", b.state)
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
open:     send SYN(my number); wait for SYN-ACK; send ACK; established
listen:   on SYN: send SYN-ACK(my number, theirs + 1); on ACK: established
on data:  if it is the next expected byte: take it, confirm; else confirm what I have
on FIN:   confirm it; tell the program "nothing more will come"
          the program closes: send my own FIN
on RST:   forget everything, tell the program "connection reset"
to a port without a program: answer every SYN with RST
whoever closed first: remember the connection for a minute, then forget it
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass


@dataclass
class Segment:
    flags: str                      # S = start, A = ack, F = finished, R = reset
    seq: int = 0
    ack: int = 0
    data: str = ""

    def __str__(self) -> str:
        names = {"S": "SYN", "A": "ACK", "F": "FIN", "R": "RST"}
        text = "+".join(names[f] for f in self.flags) + f" seq={self.seq}"
        return text + (f" ack={self.ack}" if "A" in self.flags else "") + (f" '{self.data}'" if self.data else "")


class End:
    def __init__(self, name: str, first: int, state: str = "CLOSED") -> None:
        self.name, self.state = name, state
        self.next = first           # number of the next byte I will send
        self.expect = 0             # number of the next byte I want to get
        self.got = ""

    def make(self, flags: str, data: str = "") -> Segment:
        s = Segment(flags, self.next, self.expect, data)
        self.next += len(data) + ("S" in flags) + ("F" in flags)      # SYN and FIN count as one byte
        return s

    def open(self) -> Segment:
        self.state = "SYN-SENT"
        return self.make("S")

    def send(self, data: str) -> Segment:
        return self.make("A", data)

    def close(self) -> Segment:
        self.state = {"ESTABLISHED": "FIN-WAIT-1", "CLOSE-WAIT": "LAST-ACK"}[self.state]
        return self.make("FA")

    def receive(self, s: Segment) -> Segment | None:
        if "R" in s.flags:
            self.state = "CLOSED (reset)"
            return None
        if self.state == "CLOSED":                                     # nobody lives here
            return Segment("R", s.ack) if "A" in s.flags else Segment("RA", 0, s.seq + 1)
        if self.state == "LISTEN" and s.flags == "S":
            self.state, self.expect = "SYN-RECEIVED", s.seq + 1
            return self.make("SA")
        if self.state == "SYN-SENT" and s.flags == "SA":
            self.state, self.expect = "ESTABLISHED", s.seq + 1
            return self.make("A")
        mine_is_acked = "A" in s.flags and s.ack == self.next
        if self.state == "SYN-RECEIVED" and mine_is_acked:
            self.state = "ESTABLISHED"
        elif self.state == "FIN-WAIT-1" and mine_is_acked:
            self.state = "FIN-WAIT-2"
        elif self.state == "CLOSING" and mine_is_acked:
            self.state = "TIME-WAIT"
        elif self.state == "LAST-ACK" and mine_is_acked:
            self.state = "CLOSED"
            return None
        if s.seq != self.expect:
            return self.make("A")                                      # not what I expected: say what I want
        if s.data:
            self.got += s.data
            self.expect += len(s.data)
        if "F" in s.flags:
            self.expect += 1
            self.state = {"ESTABLISHED": "CLOSE-WAIT", "FIN-WAIT-1": "CLOSING",
                          "FIN-WAIT-2": "TIME-WAIT"}.get(self.state, self.state)
        return self.make("A") if s.data or "F" in s.flags else None


def pass_on(a: End, b: End, s: Segment | None) -> None:
    """Carry a segment from a to b, then the answer back, until nobody has more to say."""
    while s:
        answer = b.receive(s)
        print(f"  {a.name:>6} > {b.name:6} {str(s):34} {a.name}: {a.state:12} {b.name}: {b.state}")
        a, b, s = b, a, answer


if __name__ == "__main__":
    laptop, web = End("laptop", 1000), End("web", 5000, "LISTEN")
    print("open")
    pass_on(laptop, web, laptop.open())
    print("talk")
    pass_on(laptop, web, laptop.send("hello"))
    pass_on(web, laptop, web.send("hi!"))
    print("close, one side after the other")
    pass_on(laptop, web, laptop.close())
    pass_on(web, laptop, web.close())

    print("\nnobody is listening")
    laptop, web = End("laptop", 2000), End("web", 0)
    pass_on(laptop, web, laptop.open())

    print("\nthe server was restarted and has forgotten everything")
    laptop, web = End("laptop", 3000, "ESTABLISHED"), End("web", 0)
    laptop.expect = 7001
    pass_on(laptop, web, laptop.send("hello?"))
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check, and the repair |
| --- | --- | --- |
| *Connection refused*, at once | No program on this port, or it listens on 127.0.0.1 | `ss -lntp` on the server. Start the program, or [change its listen address](/networking/transport/ports-and-udp/). If the server looks good, compare the TTL: a firewall may have refused |
| *Timed out* | Dropped on the way there or back | `tcpdump` on the server: does the SYN arrive? If not, look at the way there and its firewalls. If yes, look at the way back |
| *No route to host*, after some seconds | ARP gets no answer in the last network | [ICMP](/networking/ip/icmp/): who says it? If it is your own machine, check the address, the mask and the gateway with `ip address` and `ip route` |
| *No route to host*, at once | A firewall refuses with an ICMP message. `firewalld` on Red Hat and Fedora does it for every port that is not open | `ping` works, and `tcpdump icmp` shows who says it: `admin prohibited`. Open the port in that firewall |
| *Network is unreachable*, at once | Your own machine has no route at all | `ip route`. Usually the line `default` is missing: `sudo ip route add default via` and the router's address |
| *Connection reset by peer* | The server's program crashed or restarted, or a device in between has cut it | See who sent the RST: compare the TTL with that of other packets. Then read the log of that machine |
| Connects, then nothing | The program hangs, or large packets get lost | Try a small request. If that works, see [MTU](/networking/ip/the-ip-packet/) |
| Hundreds of CLOSE-WAIT | A program that does not close | `ss -tanp state close-wait` shows which. Restart it now, and repair its code |
| Thousands of SYN-SENT | Something tries to reach a machine that does not answer | `ss -tanp state syn-sent` shows who, and whom it wants |
| *Cannot assign requested address* when connecting | No free port to this target | `ss -tan state time-wait`. Keep connections open and use them again |
| Idle connections die without a word | A [NAT](/networking/ip/nat/) or firewall has forgotten them | Turn on keepalives with a pause of less than its memory, for example 60 seconds |

## Check yourself

<details class="check">
<summary><code>nc -vz server 5432</code> says "refused" at once. Your colleague wants to call the network team. Should they?</summary>
<p>No. A refusal means that the SYN reached the server and an answer came back. Routing works. The database is not running, or listens on another address or port. (Only a firewall that is set to reject could look the same.)</p>
</details>

<details class="check">
<summary>Why does the handshake need three packets and not two?</summary>
<p>Both sides choose a starting number and have to know that the other one received it. After two packets, only the client knows that. The third tells the server that its number has arrived, and also that the client is real and can hear it.</p>
</details>

<details class="check">
<summary>A server was restarted during your SSH session. Your window looks normal. What happens when you press a key?</summary>
<p>The key is sent as a packet of the old connection. The server's kernel knows nothing of it, and answers with RST. Your SSH program reports "connection reset by peer". If the server were still off, nothing would come back, and the window would just hang.</p>
</details>

<details class="check">
<summary>On your web server, <code>ss</code> shows 4,000 connections in TIME-WAIT and 3 in CLOSE-WAIT. Is something wrong?</summary>
<p>No. TIME-WAIT is what remains for a minute after each connection that the server closed first. 4,000 means about 70 closed connections per second. If the number of CLOSE-WAIT grew steadily, that would point to a bug in the program.</p>
</details>
