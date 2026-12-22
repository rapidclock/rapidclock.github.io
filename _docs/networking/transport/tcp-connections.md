---
title: "TCP connections"
description: Three packets open a conversation, four close it, and one ends it with a slammed door. Learn to read them, and a failed connection will tell you exactly where it failed.
level: Beginner
time: 30 min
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
| Nothing at all | *timed out*, after a long time | The packet or its answer is lost: machine off, wrong address, no route, or a firewall that says nothing |

Refused is good news. Routing works in both directions, the machine is alive, and you only need to look at the program. A timeout says much less.

### Step 4: Four packets to close

A connection consists of two directions, and each is closed by itself. **FIN** means: "I have nothing more to say." The other side confirms it, and may go on talking. When it is done as well, it sends its own FIN.

In between, the states have names, which you see in `ss` or `netstat`:

- **FIN-WAIT**: I have said that I am done, and wait for you.
- **CLOSE-WAIT**: you are done, and *my own program* has not closed yet.
- **TIME-WAIT**: both are done. The side that closed first remembers the connection for another minute, in case its last ACK was lost and the other one asks again.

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

A short conversation: the laptop sends "hello" to port 9000 on web and hangs up. This is all of it:

```text
laptop$ tcpdump -ttttt -n -i eth0 tcp port 9000
 00:00:00.000000 IP 192.168.10.20.40706 > 192.0.2.80.9000: Flags [S], seq 4189265636, win 64240, options [mss 1460,sac
 00:00:00.028562 IP 192.0.2.80.9000 > 192.168.10.20.40706: Flags [S.], seq 1916398079, ack 4189265637, win 65160, opti
 00:00:00.033409 IP 192.168.10.20.40706 > 192.0.2.80.9000: Flags [.], ack 1, win 502, options [nop,nop,TS val 22067546
 00:00:00.037491 IP 192.168.10.20.40706 > 192.0.2.80.9000: Flags [P.], seq 1:7, ack 1, win 502, options [nop,nop,TS va
 00:00:00.039496 IP 192.168.10.20.40706 > 192.0.2.80.9000: Flags [F.], seq 7, ack 1, win 502, options [nop,nop,TS val 
 00:00:00.063005 IP 192.0.2.80.9000 > 192.168.10.20.40706: Flags [.], ack 7, win 510, options [nop,nop,TS val 284664 e
 00:00:00.066823 IP 192.0.2.80.9000 > 192.168.10.20.40706: Flags [F.], seq 1, ack 8, win 510, options [nop,nop,TS val 
 00:00:00.067226 IP 192.168.10.20.40706 > 192.0.2.80.9000: Flags [.], ack 2, win 502, options [nop,nop,TS val 22067547
```

Read the flags. `S` is SYN, `.` is ACK, `P` means "pass this on to the program now", and `F` is FIN. The third packet leaves after 33 ms. That was the handshake. The `hello` is in the fourth, with length 6 because of the line end. To make it easier to read, tcpdump counts from 1 after the first packets.

Afterwards, the laptop remembers the connection for a minute, because it closed first:

```text
laptop$ ss -tan state time-wait
Recv-Q Send-Q Local Address:Port  Peer Address:PortProcess
0      0      192.168.10.20:40706   192.0.2.80:9000
```

Port 81 has no program. The answer takes one round trip:

```text
laptop$ nc -vz -w 3 192.0.2.80 81
nc: connect to 192.0.2.80 port 81 (tcp) failed: Connection refused
```

```text
laptop$ tcpdump -t -n -i eth0 tcp port 81
IP 192.168.10.20.42414 > 192.0.2.80.81: Flags [S], seq 1782169698, win 64240, options [mss 1460,sackOK,TS val 
IP 192.0.2.80.81 > 192.168.10.20.42414: Flags [R.], seq 0, ack 1782169699, win 0, length 0
```

`R` is the reset. And now the same port with a firewall in front of it that drops everything in silence. Nobody has set a time limit, so the kernel's own applies:

```text
laptop$ tcpdump -ttttt -n -i eth0 tcp port 81
 00:00:00.000000 IP 192.168.10.20.56380 > 192.0.2.80.81: Flags [S], seq 2103345872, win 64240, 
 00:00:01.060382 IP 192.168.10.20.56380 > 192.0.2.80.81: Flags [S], seq 2103345872, win 64240, 
 00:00:02.083250 IP 192.168.10.20.56380 > 192.0.2.80.81: Flags [S], seq 2103345872, win 64240, 
 00:00:03.106690 IP 192.168.10.20.56380 > 192.0.2.80.81: Flags [S], seq 2103345872, win 64240, 
 00:00:04.136192 IP 192.168.10.20.56380 > 192.0.2.80.81: Flags [S], seq 2103345872, win 64240, 
 00:00:05.155267 IP 192.168.10.20.56380 > 192.0.2.80.81: Flags [S], seq 2103345872, win 64240, 
 00:00:07.203205 IP 192.168.10.20.56380 > 192.0.2.80.81: Flags [S], seq 2103345872, win 64240, 
 00:00:11.235851 IP 192.168.10.20.56380 > 192.0.2.80.81: Flags [S], seq 2103345872, win 64240, 
 00:00:19.426963 IP 192.168.10.20.56380 > 192.0.2.80.81: Flags [S], seq 2103345872, win 64240, 
 00:00:35.811303 IP 192.168.10.20.56380 > 192.0.2.80.81: Flags [S], seq 2103345872, win 64240, 
 00:01:08.067344 IP 192.168.10.20.56380 > 192.0.2.80.81: Flags [S], seq 2103345872, win 64240, 
```

Eleven attempts, with longer and longer pauses after the first few. Then the kernel gives up. In this run it took 135 seconds. Always give your tools a limit of their own, such as `nc -w 3` or `curl -m 10`.

A program with a bug: it reads, and then forgets to close. After the laptop has said goodbye, this is what web shows:

```text
web$ ss -tan 'sport = :9002'
State      Recv-Q Send-Q Local Address:Port Peer Address:Port Process
LISTEN     0      128          0.0.0.0:9002      0.0.0.0:*
CLOSE-WAIT 0      0         192.0.2.80:9002  203.0.113.2:41294
```

`CLOSE-WAIT` stays until the program closes or ends. If you see hundreds, look for the bug in the program and not in the network.

## Build it by hand

You will build both ends of a connection as a machine with states, and watch every state change. It is about 75 lines.

### Build 1: What travels

```python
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
    if self.state == "CLOSED":
        return Segment("RA", 0, s.seq + 1)                         # nobody lives here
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
        self.state = {"ESTABLISHED": "CLOSE-WAIT", "FIN-WAIT-2": "TIME-WAIT"}.get(self.state, self.state)
    return self.make("A") if s.data or "F" in s.flags else None
```

Read it as a list of situations. The order matters. A reset is always obeyed, and a closed end answers everything with a reset.

### Build 4: Let them talk

```python
def pass_on(a: End, b: End, s: Segment | None) -> None:
    """Carry a segment from a to b, then the answer back, until nobody has more to say."""
    while s:
        answer = b.receive(s)
        print(f"  {a.name:>6} > {b.name:6} {str(s):34} {a.name}: {a.state:12} {b.name}: {b.state}")
        a, b, s = b, a, answer
```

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
  laptop > web    ACK seq=3000 ack=0 'hello?'        laptop: ESTABLISHED  web: CLOSED
     web > laptop RST+ACK seq=0 ack=3001             web: CLOSED       laptop: CLOSED (reset)
```

- The handshake is exactly the one in the capture, with other numbers.
- After the laptop's FIN, web is in CLOSE-WAIT and could go on sending for as long as it likes.
- In the last case the laptop believes in a connection that no longer exists, and learns the truth only when it speaks.
- **Break it on purpose:** do not call `web.close()`. The laptop stays in FIN-WAIT-2 and web in CLOSE-WAIT. You have just built the bug from above.

### Take it further

1. Let the laptop's last ACK get lost. What does web do, and what is TIME-WAIT good for?
2. Send 100,000 SYNs from invented addresses and never the third packet. How many notes does the server have to keep? This is a SYN flood, and *SYN cookies* are the answer to it.
3. Let both sides call `open()` at the same moment. TCP allows it. Which states do you need?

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
        if self.state == "CLOSED":
            return Segment("RA", 0, s.seq + 1)                         # nobody lives here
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
            self.state = {"ESTABLISHED": "CLOSE-WAIT", "FIN-WAIT-2": "TIME-WAIT"}.get(self.state, self.state)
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
    pass_on(laptop, web, laptop.send("hello?"))
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check |
| --- | --- | --- |
| *Connection refused*, at once | No program on this port, or it listens on 127.0.0.1 | `ss -lntp` on the server |
| *Timed out* | Dropped on the way there or back | tcpdump on the server: does the SYN arrive? |
| *No route to host*, after some seconds | ARP gets no answer in the last network | [ICMP](/networking/ip/icmp/): who says it? |
| *Connection reset by peer* | The server's program crashed or restarted, or a device in between has cut it | See who sent the RST: compare the TTL with that of other packets |
| Connects, then nothing | The program hangs, or large packets get lost | Try a small request; see [MTU](/networking/ip/the-ip-packet/) |
| Hundreds of CLOSE-WAIT | A program that does not close | `ss -tanp state close-wait` shows which |
| Thousands of SYN-SENT | Something tries to reach a machine that does not answer | `ss -tan state syn-sent` |
| Idle connections die without a word | A [NAT](/networking/ip/nat/) or firewall has forgotten them | Turn on keepalives |

## Check yourself

<details class="check">
<summary>`nc -vz server 5432` says "refused" at once. Your colleague wants to call the network team. Should they?</summary>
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
<summary>On your web server, `ss` shows 4,000 connections in TIME-WAIT and 3 in CLOSE-WAIT. Is something wrong?</summary>
<p>No. TIME-WAIT is what remains for a minute after each connection that the server closed first. 4,000 means about 70 closed connections per second. If the number of CLOSE-WAIT grew steadily, that would point to a bug in the program.</p>
</details>
