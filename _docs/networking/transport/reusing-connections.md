---
title: "Reused Connections and Buffers"
description: Keep a connection for the next question without tripping over dead ones, and learn what really happens between send() and the cable. With the arithmetic for pools, timeouts and long lines.
level: Advanced
time: 90 min
prereqs:
  - /networking/transport/tcp-connections/
  - /networking/transport/tcp-reliability/
  - /networking/transport/tcp-congestion/
next:
  - /networking/transport/quic/
  - /networking/services/http/
---

## The problem

Three complaints from one week. In each case the network is fine, and `ping` proves it.

- "On Monday morning, the first customer always gets an error. The second try works."
- "Since we split the message into two parts, every answer takes 43 milliseconds. The servers stand next to each other, and `ping` says half a millisecond."
- "The line to the other data centre has 1 Gbit/s. Our copy program gets 22 Mbit/s out of it. In the office it was fast."

Nobody will find the cause of these in a cable, a router or a firewall rule. It lies in the few centimetres between a program and the network: in **connections that are kept** for the next question, and in the **buffers** through which every byte passes. Both exist to make things faster. **How can they make things slow, and how do you see it?**

## Building the idea

### Step 1: What does a new connection cost?

You know the price from the page about [TCP connections](/networking/transport/tcp-connections/): the handshake takes one round trip before the first question can leave. If the connection is encrypted, a second round trip follows for the keys. And then it starts slowly, because [a new connection knows nothing about the line](/networking/transport/tcp-congestion/).

At a distance of 24 ms, a question on a new connection takes 48 ms, and with encryption 72. The same question on a connection that is already there takes 24. A page that needs 20 small things, one after another, takes a second or half a second.

There is a second price. Each closed connection occupies a port for another minute (TIME-WAIT), and busy programs [run out of doors](/networking/transport/tcp-connections/).

### Step 2: Keep it on a shelf

So don't throw it away. When the answer has come, the program puts the connection on a shelf. The next question takes it down again. This shelf is called a **connection pool**. Most libraries for databases have one, and browsers have one. A proxy can have one for the servers behind it, but look whether it is switched on: nginx does it by itself only since version 1.29.7 (March 2026). In libraries for the web, it often hides behind the word *session* or *client*.

This gives you a simple test for programs that are slow for no good reason: do they create a new client for each question? Then they pay the full price every time.

### Step 3: A resting connection can die, and nobody tells you

A connection is only a note in the memory of two machines. No cable is occupied, and nothing flows. So what happens if one of them, or somebody on the way, throws its note away?

**The other side hangs up.** A server doesn't want to keep thousands of silent guests, and says goodbye after some seconds or minutes. Its goodbye (FIN) arrives. Your operating system notes it down, in the state CLOSE-WAIT. But your *program* is not looking. The connection lies on the shelf, and the shelf does not know anything about it. The next question takes it down, sends, and gets an error or an empty answer.

**Somebody in the middle forgets.** A [NAT](/networking/ip/nat/) or a firewall deletes its note after a silence. It tells *nobody*. Both ends still believe in the connection. The next question disappears without an answer, and the program waits until its own patience is at an end.

The first kind fails at once, the second after a long time. This is the customer on Monday morning. The connection has been lying on the shelf since Friday.

### Step 4: Who hangs up first?

It must be **the one who asks**. If your program throws connections away after 50 seconds, and the server hangs up after 60, you never take down a dead one. If it is the other way round, it happens every day.

So put the patience of all stations in a row, and it must grow from the one who asks to the one who answers:

```text
program        firewall       server
rests 50 s  <  forgets 350 s, hangs up after 60 s
```

The smallest number on the right-hand side counts. If you can't change them and need long rests, send a small sign of life (*keepalive*) more often than the one in the middle forgets. Against the patience of the server it does not help: TCP over there answers the sign by itself, and the program never hears of it. The server only stays if it gets a real question now and then.

Can you be completely safe? No. The server may hang up at the very moment when your question is on its way. Then the goodbye and the question cross in the middle of the line, and nobody has made a mistake. What remains is to **ask again**. For "show me the menu" this is harmless. For "pay 100" it is not. You don't know whether the question arrived before or after the goodbye, so perhaps it has been paid already. A program may only repeat by itself what does no harm when it happens twice. That is why libraries repeat a `GET` silently, and give you the error for a `POST`.

### Step 5: How large should the shelf be?

There is a rule for everything that comes, stays a while and goes (*Little's law*, proved in 1961), and it needs one multiplication:

> connections in use at the same time = questions per second × seconds per question

40 questions per second, each of which takes 0.1 seconds: 4 connections are busy. With some reserve, a pool of 8 is plenty.

**Too small**, and questions wait *before* the first packet leaves. No tool for networks sees this waiting. The database says that it answers in 5 ms, the program says 300, and both are right.

**Too large**, and the other side suffers. Do the full multiplication: 4 machines, with 8 processes each, with a pool of 10 each, are 320 connections. A PostgreSQL database accepts 100 if nobody has changed it, and says to the rest: `FATAL: sorry, too many clients already`. This often happens on the day on which somebody adds a machine to make things faster.

And there is a trap in the rule. If the answers become slower, the number grows by itself. 40 questions per second at 2 seconds each need 80 connections. A full pool is therefore often not the disease but the sign of it: ask why the answers take so long.

### Step 6: What does `send()` do?

Now to the second half of the page. A program says `send(1,000,000 bytes)`, and `send` comes back at once, without an error. What does that mean?

It only means: the operating system has **copied the bytes into its send buffer**. They may not have left the machine yet. On the other side, they first come into the receive buffer of that operating system, and lie there until the program over there fetches them. So there are four places where your bytes can be:

```text
program  ->  send buffer  ->  on the line  ->  receive buffer  ->  program
             Send-Q (ss)      Send-Q           Recv-Q (ss)
```

(What is on the line is still in `Send-Q` too. The sender has to keep it until it is confirmed.)

Two things follow. **"Sent without an error" does not mean "arrived".** If it matters, the other *program* has to say "I have it", in words of its own. And if the other program does not read, first the receive buffer fills up, then the send buffer, and then `send` doesn't come back any more. A program that "hangs in `send`" waits for the other program, not for the network.

### Step 7: Small pieces

If a program sends 1 byte, a packet with 40 bytes of headers and 1 byte of content leaves. In 1984, a man called John Nagle had enough of it. Since then every TCP follows his rule:

> As long as something of mine is on its way and not confirmed yet, I hold small pieces back and collect them.

At the same time, somebody else had a second good idea, for the other side:

> I don't confirm at once. I wait a moment. Perhaps my program has something to say, and then the confirmation can travel with it. (This is the **delayed ACK**, about 40 ms on Linux.)

Each of them is reasonable. Together they do this. A program sends its question in **two pieces**. The first one leaves. The second one is held back until the first is confirmed. The other side has only half a question, so its program has nothing to say, and its confirmation waits for company. Both sides wait politely for each other, until the 40 ms are over. Then everything goes quickly, until the next question.

The cure is in the program: **send what belongs together in one piece.** If that is impossible, the switch `TCP_NODELAY` turns off Nagle's rule. Many libraries set it by themselves.

### Step 8: A long line needs a large buffer

On the page about [reliability](/networking/transport/tcp-reliability/) you had a receive window that was too small. Now the same thing from the other side, as arithmetic. How many bytes are on the way if a line is full? As many as flow in during one round trip:

> bytes on the way = speed × round trip time

For the lab's line: 50 Mbit/s are 6.25 million bytes per second, times 0.024 seconds, that is **150,000 bytes**. (This is called the **bandwidth-delay product**.) The sender must keep all of them until they are confirmed, so **the send buffer needs at least this size, and the receive buffer too.** If one of them has only 64 kB, 64 kB leave per round trip, and then there is silence.

| Line | Round trip | On the way | What 64 kB can do |
| --- | --- | --- | --- |
| 1 Gbit/s, same rack | 0.5 ms | 62 kB | All of it |
| 50 Mbit/s | 24 ms | 150 kB | 22 Mbit/s |
| 1 Gbit/s | 24 ms | 3,000 kB | 22 Mbit/s |
| 1 Gbit/s, other continent | 150 ms | 18,750 kB | 3.5 Mbit/s |

Look at the second and the third line. A line that is twenty times as fast doesn't help at all.

Today the operating system lets both buffers grow by itself while the connection runs. That is why you seldom have to think about it. There are two exceptions. The largest size that it may use is a setting (the third number of `net.ipv4.tcp_wmem` and `tcp_rmem`), and it may be too small for a very long and very fast line. And if a *program* sets the size itself (`SO_SNDBUF`, `SO_RCVBUF`, or `-w` in iperf3), the operating system **stops adapting** it. There are programs with "64 kB for better performance" in them, from a time when that was a lot.

## What people get wrong

- **"The connection is open, `ss` says ESTAB."** This is the opinion of one end. The other end may have forgotten it long ago.
- **"An error on the first try and success on the second: the network is unstable."** It is a dead connection from the shelf. Look at how long the pause before it was.
- **"Then we just repeat every question that fails."** Until an order is paid for twice. First ask what happens if both arrive.
- **"More connections make it faster."** Only up to the point where they are all busy. After that, they only wait on the other side.
- **"`send` was successful, so the other one has it."** It has been copied into a buffer of your own machine.
- **"Set the buffers to a large fixed value."** Then you turn off the automatic adaptation. Raise the *limit*, and let the system choose.

## Try it yourself

{% include viz.html type="message-ladder" group="reuse" title="Five conversations between a program and a shop" %}

1. In the first two stories, at which millisecond is the second answer there?
2. In the story about the forgotten connection, who learns that something is wrong, and when?
3. In the last story, what exactly is each side waiting for?

## See it for real

Two small programs for [the lab](/networking/foundations/the-lab/). The shop answers a question that consists of a name and an empty line. Save it as `/tmp/shop.py`:

```python
# shop.py PORT PATIENCE: a question is a name and an empty line. The shop
# answers it, and hangs up after PATIENCE seconds of silence.
import socketserver
import sys


class Shop(socketserver.StreamRequestHandler):
    timeout = float(sys.argv[2])

    def handle(self):
        name = b""
        try:
            for line in self.rfile:
                if line == b"\n":
                    self.wfile.write(b"soup for " + name)
                else:
                    name = line
        except TimeoutError:
            pass                                 # nobody says anything: hang up


socketserver.ThreadingTCPServer.allow_reuse_address = True
socketserver.ThreadingTCPServer.daemon_threads = True
socketserver.ThreadingTCPServer(("", int(sys.argv[1])), Shop).serve_forever()
```

The other one asks, pauses, and asks again. Save it as `/tmp/ask.py`:

```python
# ask.py HOST HOW PAUSE...: asks the shop on port 7000 once after each pause.
# HOW is a list of words: new (a new connection for each question), two (the
# question in two pieces), nodelay (don't hold small pieces back), alive (an
# empty packet after every two seconds of silence).
import socket
import sys
import time

host, how, *pauses = sys.argv[1:]
line = None
for pause in pauses:
    time.sleep(float(pause))
    start = time.monotonic()
    try:
        if line is None or "new" in how:
            line = socket.create_connection((host, 7000), timeout=10)
            line.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, "nodelay" in how)
            line.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, "alive" in how)
            line.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPIDLE, 2)
            line.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPINTVL, 2)
        if "two" in how:
            line.sendall(b"ann\n")
            line.sendall(b"\n")
        else:
            line.sendall(b"ann\n\n")
        answer = line.recv(100).decode().strip() or "nothing: the other side has hung up"
    except OSError as error:
        answer = f"{type(error).__name__}: {error}"
    print(f"after {pause:>2} s: {1000 * (time.monotonic() - start):6.1f} ms  {answer}")
```

### New or kept?

`web` is 24 ms away. The shop hangs up after 5 silent seconds:

```text
web$ python3 /tmp/shop.py 7000 5 &
laptop$ python3 /tmp/ask.py 192.0.2.80 new 0 0 0 0
after  0 s:  136.6 ms  soup for ann
after  0 s:   57.8 ms  soup for ann
after  0 s:   56.7 ms  soup for ann
after  0 s:   57.6 ms  soup for ann
laptop$ python3 /tmp/ask.py 192.0.2.80 kept 0 0 0 0
after  0 s:  123.3 ms  soup for ann
after  0 s:   25.1 ms  soup for ann
after  0 s:   24.8 ms  soup for ann
after  0 s:   25.6 ms  soup for ann
```

(The very first number is large in both cases. The lab's machine is slow, and Python has to load something first.) Then you see one round trip against two. Real pages behave in the same way. Here are twenty of them, with new connections and with one that is kept, first without encryption and then with it:

```text
laptop$ time curl -s -o /dev/null -H 'Connection: close' 'http://192.0.2.80/?[1-20]'
real    0m1.353s
laptop$ time curl -s -o /dev/null 'http://192.0.2.80/?[1-20]'
real    0m0.879s
laptop$ time curl -s --http1.1 -o /dev/null -H 'Connection: close' 'https://www.harbor.example/?[1-20]'
real    0m2.902s
laptop$ time curl -s --http1.1 -o /dev/null 'https://www.harbor.example/?[1-20]'
real    0m1.066s
```

`Connection: close` tells the server to hang up after each answer. `[1-20]` makes curl ask twenty times.

### The first customer on Monday

```text
laptop$ python3 /tmp/ask.py 192.0.2.80 kept 0 2 8
after  0 s:  208.7 ms  soup for ann
after  2 s:   26.4 ms  soup for ann
after  8 s:    1.3 ms  nothing: the other side has hung up
```

**Find it.** Notice the time: 1.3 ms. The nearest thing that could have answered is 24 ms away. So this answer comes from *your own* machine, which has known it for a while. Start the same thing again in the background with one pause of 8 seconds, and look at both ends after 7:

```text
laptop$ python3 /tmp/ask.py 192.0.2.80 kept 0 8 > /dev/null &
laptop$ ss -tan exclude time-wait 'dport = :7000'
State      Recv-Q Send-Q Local Address:Port  Peer Address:PortProcess
CLOSE-WAIT 1      0      192.168.10.20:34014   192.0.2.80:7000
web$ ss -tan exclude listening 'sport = :7000'
State      Recv-Q Send-Q Local Address:Port Peer Address:Port Process
FIN-WAIT-2 0      0         192.0.2.80:7000  203.0.113.2:34014
```

`CLOSE-WAIT` on the side of the one who asks: the goodbye is there (this is the 1 in `Recv-Q`), and the program has not looked. tcpdump shows the whole story. (Two bare confirmations of the laptop are left out. The first column is the time since the line before.)

```text
00:00:00.001426 IP 192.168.10.20.42848 > 192.0.2.80.7000: Flags [P.], seq 1:6      the question
00:00:00.024113 IP 192.0.2.80.7000 > 192.168.10.20.42848: Flags [.], ack 6         "I have it"
00:00:00.006446 IP 192.0.2.80.7000 > 192.168.10.20.42848: Flags [P.], seq 1:14     the soup
00:00:05.007066 IP 192.0.2.80.7000 > 192.168.10.20.42848: Flags [F.], seq 14       "goodbye"
00:00:02.954045 IP 192.168.10.20.42848 > 192.0.2.80.7000: Flags [P.], seq 6:11     the next question
00:00:00.016726 IP 192.168.10.20.42848 > 192.0.2.80.7000: Flags [F.], seq 11       the program has ended: "goodbye"
00:00:00.007667 IP 192.0.2.80.7000 > 192.168.10.20.42848: Flags [R]                "nobody is here"
```

The last line comes one round trip after the next question: this time the answer really is from the shop.

**The repair** is a shorter rest on the side of the one who asks, below the 5 seconds of the shop. Many pools call this setting **idle timeout**, *max idle time* or *keepalive expiry*. In the program further down you will build it.

### The one in the middle who forgets

Now a shop with a lot of patience, and a strict firewall on the way that forgets every connection after 5 silent seconds. (Real ones forget after some minutes. The first setting makes the router strict: it does not take up a conversation in the middle.)

```text
web$ kill %1; python3 /tmp/shop.py 7000 600 &
gw$ sysctl -w net.netfilter.nf_conntrack_tcp_loose=0 net.netfilter.nf_conntrack_tcp_timeout_established=5
laptop$ python3 /tmp/ask.py 192.0.2.80 kept 0 2 8
after  0 s:  118.8 ms  soup for ann
after  2 s:   25.9 ms  soup for ann
after  8 s: 10015.1 ms  TimeoutError: timed out
```

The same pause, and a completely different sign: ten seconds of silence. This is the whole patience of the program. **Find it** with the same two commands, while it is hanging:

```text
laptop$ ss -tano exclude time-wait 'dport = :7000'
State Recv-Q Send-Q Local Address:Port  Peer Address:PortProcess
ESTAB 0      5      192.168.10.20:56384   192.0.2.80:7000 timer:(on,1.105ms,3)
web$ ss -tan exclude listening 'sport = :7000'
State Recv-Q Send-Q Local Address:Port Peer Address:Port Process
ESTAB 0      0         192.0.2.80:7000  203.0.113.2:56384
gw$ conntrack -L -p tcp --dport 7000 2>/dev/null | grep -v TIME_WAIT
```

Both ends say ESTAB, in good faith. On the laptop, 5 bytes wait in `Send-Q`. They have been repeated four times: once as a probe, and three times by the timer. (`1.105ms` means 1.105 *seconds* until the next attempt. `ss` puts the seconds in front of the point.) On `gw`, the list is empty. It has forgotten the connection, and drops what doesn't belong to anything.

**The repair**, if you can't change the firewall: a sign of life, more often than it forgets. The word `alive` switches it on in `ask.py`:

```text
laptop$ python3 /tmp/ask.py 192.0.2.80 kept,alive 0 2 8
after  0 s:  126.4 ms  soup for ann
after  2 s:   27.3 ms  soup for ann
after  8 s:   28.6 ms  soup for ann
```

There is a trap in this repair, and we fell into it when we made this recording. The switch `SO_KEEPALIVE` has *two* times. `TCP_KEEPIDLE` says after how much silence the first sign goes out, and `TCP_KEEPINTVL` when Linux looks again after that. With only the first one set to 2 seconds, one sign left after 2 seconds, and the next one would have come after 75. The connection died in between. **Set both below the memory of the one in the middle**, and prove it with a pause that is longer than its memory.

(Clean up with `sudo ./netlab.sh fix`, and start the shop again.)

### 43 milliseconds out of nowhere

For this one, the shop stands on `desk`, on the same switch. First the question in one piece, then in two:

```text
desk$ python3 /tmp/shop.py 7000 60 &
laptop$ python3 /tmp/ask.py 192.168.10.30 kept 0 0 0 0
after  0 s:   71.5 ms  soup for ann
after  0 s:    1.5 ms  soup for ann
after  0 s:    1.0 ms  soup for ann
after  0 s:    1.0 ms  soup for ann
laptop$ python3 /tmp/ask.py 192.168.10.30 kept,two 0 0 0 0
after  0 s:   60.9 ms  soup for ann
after  0 s:   43.4 ms  soup for ann
after  0 s:   42.9 ms  soup for ann
after  0 s:   42.7 ms  soup for ann
```

Forty times as slow, with the same bytes, on the same cable. **Find it.** One question under tcpdump:

```text
laptop$ tcpdump -i eth0 -l -ttt -n 'tcp port 7000'
...
00:00:00.001230 IP 192.168.10.20.44936 > 192.168.10.30.7000: Flags [P.], seq 86:90, ack 222     "ann"
00:00:00.041483 IP 192.168.10.30.7000 > 192.168.10.20.44936: Flags [.], ack 90                  "I have it"
00:00:00.000124 IP 192.168.10.20.44936 > 192.168.10.30.7000: Flags [P.], seq 90:91, ack 222     the empty line
00:00:00.000960 IP 192.168.10.30.7000 > 192.168.10.20.44936: Flags [.], ack 91
00:00:00.000442 IP 192.168.10.30.7000 > 192.168.10.20.44936: Flags [P.], seq 222:235, ack 91    the soup
```

Read the first column. Before the bare confirmation, there are 41 ms, and nothing else on the page is slow. And the second piece leaves 0.1 ms *after* this confirmation, so it was ready and has been waiting for it. A gap of about 40 ms (up to 200 on some other systems) before a bare ACK, in the middle of a question: this is always the same story.

**The repair:** send it in one piece. Or, if you can't, switch off the collecting:

```text
laptop$ python3 /tmp/ask.py 192.168.10.30 kept,two,nodelay 0 0 0 0
after  0 s:   68.9 ms  soup for ann
after  0 s:    1.6 ms  soup for ann
after  0 s:    1.2 ms  soup for ann
after  0 s:    1.6 ms  soup for ann
```

### Where are my bytes?

A program on `desk` accepts a connection and never reads. (`kill -STOP` freezes it.) The laptop sends until nothing more fits in:

```python
# full.py HOST PORT: sends to somebody who never reads, until nothing fits in any more.
import socket
import sys
import time

line = socket.create_connection((sys.argv[1], int(sys.argv[2])))
line.setblocking(False)
sent, quiet = 0, 0
while quiet < 20:
    try:
        sent += line.send(b"x" * 10_000)
        quiet = 0
    except BlockingIOError:
        quiet += 1
        time.sleep(0.1)
print(f"send() has accepted {sent:,} bytes, and the other program has not read one", flush=True)
time.sleep(5)
```

```text
desk$ nc -l 7001 > /dev/null &
desk$ kill -STOP $(pgrep -f 'nc -l 7001')
laptop$ python3 /tmp/full.py 192.168.10.30 7001
send() has accepted 628,928 bytes, and the other program has not read one
```

More than half a million bytes "sent successfully", and nobody has read a single one. In a second run, `ss` says where they lay:

```text
laptop$ ss -tn 'dport = :7001'
State Recv-Q Send-Q Local Address:Port   Peer Address:PortProcess
ESTAB 0      531256 192.168.10.20:46108 192.168.10.30:7001
desk$ ss -tn 'sport = :7001'
State Recv-Q Send-Q Local Address:Port  Peer Address:Port Process
ESTAB 123736 0      192.168.10.30:7001 192.168.10.20:46108
```

`Recv-Q` on `desk` is full, so the program there is the one that everybody is waiting for. Remember this pair. Nothing in the network can cause it.

### The long line

iperf3 measures what a line can carry. `-w 64K` gives it buffers of a fixed size, as some programs do:

```text
web$ iperf3 -s > /dev/null &
desk$ iperf3 -s > /dev/null &
laptop$ iperf3 -c 192.0.2.80 -t 4 | grep receiver
[  5]   0.00-4.24   sec  23.6 MBytes  46.7 Mbits/sec                  receiver
laptop$ iperf3 -c 192.0.2.80 -t 4 -w 64K | grep receiver
[  5]   0.00-4.04   sec  13.2 MBytes  27.5 Mbits/sec                  receiver
laptop$ iperf3 -c 192.168.10.30 -t 2 -w 64K | grep receiver
[  5]   0.00-2.02   sec   130 MBytes   543 Mbits/sec                  receiver
```

On the switch in the office, nobody would complain about 543 Mbit/s. Over a distance, the same program reaches only 27 on a line that can carry 47. **Find it** while it is running. `-m` adds the buffers, and `-i` what holds the connection back. (You see two connections. The first one, with an empty `Send-Q`, is only for iperf3's own arrangements. The second one carries the data.)

```text
laptop$ iperf3 -c 192.0.2.80 -t 6 -w 64K > /dev/null &
laptop$ ss -tmi 'dport = :5201 and dst 192.0.2.80'
State Recv-Q Send-Q Local Address:Port  Peer Address:PortProcess
ESTAB 0      126696 192.168.10.20:37730   192.0.2.80:5201
	 skmem:(r0,rb131072,t0,tb131072,…) cubic … rtt:28.737/1.132 … busy:2899ms rwnd_limited:1944ms(67.1%) sndbuf_limited:470ms(16.2%) … snd_wnd:98304
```

`tb131072` is the largest send buffer. (Linux doubles the number that a program asks for, because its own bookkeeping needs room too.) `rwnd_limited` 67 %: most of the time, it waited for the *other* side's receive window. `sndbuf_limited` 16 %: the rest of the time, for its *own* send buffer. Together 83 % of the time, a buffer was the reason, and not the line. Even the number fits: `snd_wnd` is 98,304 bytes, and one of these windows per 28.7 ms is 27.4 Mbit/s. Without `-w`:

```text
ESTAB 0      3673576 192.168.10.20:57298   192.0.2.80:5201
	 skmem:(r0,rb131072,t0,tb4194304,…) cubic … busy:3903ms … snd_wnd:4713600
```

The buffer has grown to 4 MB, `rwnd_limited` and `sndbuf_limited` are gone, and what holds it back now is the line itself. **The repair** for a program with a fixed size is to take the size out. If the *limits* are too small for your line, calculate `speed × round trip`, and set the third number to about twice as much:

```text
laptop$ sysctl net.ipv4.tcp_wmem net.ipv4.tcp_rmem
net.ipv4.tcp_wmem = 4096	16384	4194304
net.ipv4.tcp_rmem = 4096	131072	6291456
```

With 4 MB, this laptop can fill 1 Gbit/s over 24 ms (3 MB on the way). For the other continent with its 18.75 MB it is not enough: `sysctl -w net.ipv4.tcp_wmem='4096 16384 40000000'` on the sender, and `tcp_rmem` in the same way on the receiver.

### A riddle

Four of the causes on this page can be hidden in the same conversation. Save this as `riddle.sh` next to `netlab.sh`, and run it with `bash riddle.sh`. It needs the two programs in `/tmp`.

```bash
lab="sudo ./netlab.sh"; how=kept; patience=600
$lab fix > /dev/null 2>&1
case $((RANDOM % 4)) in
0) patience=3 ;;
1) $lab run gw sysctl -qw net.netfilter.nf_conntrack_tcp_loose=0 \
     net.netfilter.nf_conntrack_tcp_timeout_established=3 ;;
2) how=two ;;
3) how=new ;;
esac
$lab run web python3 /tmp/shop.py 7000 $patience > /dev/null 2>&1 &
sleep 2
echo "$lab run laptop python3 /tmp/ask.py 192.0.2.80 $how 0 0 0 0 6" > /tmp/again.sh
bash /tmp/again.sh
```

You get five times, the last one after a rest of 6 seconds. The shop is 24 ms away. Before you look anywhere: **say from the numbers alone which cause it is.** Then prove it: start `tcpdump` on `web`, or keep `ss` ready, and let the same thing happen once more with `bash /tmp/again.sh`. (Running the riddle again would hide a new cause.)

<details class="solution" markdown="1">
<summary>The four pictures, and what proves each of them</summary>

**All in 25 ms, and the last one fails at once.**

```text
after  0 s:   25.8 ms  soup for ann
after  6 s:    1.8 ms  nothing: the other side has hung up
```

The shop has less patience than the program. One round trip per question, so the connection is kept. The failure comes in less than one round trip, so the news was already on the laptop. *Proof:* CLOSE-WAIT on the laptop during the rest. *Repair:* rest for a shorter time, or give the shop more patience.

**All in 25 ms, and the last one fails after ten seconds.**

```text
after  0 s:   25.9 ms  soup for ann
after  6 s: 10014.8 ms  TimeoutError: timed out
```

Somebody in the middle has forgotten the connection. *Proof:* ESTAB on both ends, `Send-Q` 5 on the laptop, and nothing in `conntrack -L` on `gw`. *Repair:* `alive` in the program, or a longer memory in the router (`nf_conntrack_tcp_timeout_established`).

**All in about 90 ms.**

```text
after  0 s:   89.9 ms  soup for ann
after  6 s:   93.2 ms  soup for ann
```

90 is one round trip, plus 40, plus another round trip. The first piece travels there, its confirmation waits for 40 ms and travels back. Then the second piece goes there, and the soup comes back. *Proof:* the gap before a bare ACK in tcpdump. *Repair:* one piece, or `nodelay`.

**All in about 58 ms.**

```text
after  0 s:   58.9 ms  soup for ann
after  6 s:   62.1 ms  soup for ann
```

Two round trips and a little: a handshake for every question. The rest does no harm, because nothing rests. *Proof:* every question has another port, and TIME-WAIT collects in `ss -tan`. *Repair:* keep the connection.

You have read the cause out of a number, without a tool. This works because you know what a question *must* cost: one round trip. Everything above that has a reason.

</details>

## Build it by hand

You will build a pool, the kind that sits in every library, together with a shop that hangs up. In about 100 lines you get the customer on Monday morning, the order that must not be repeated, and the cure for both. It runs on your own computer.

### Build 1: A shop with little patience

```python
import socket
import threading
import time


class Shop:
    """A server that answers one line with one line, and hangs up after `patience` silent seconds."""

    def __init__(self, patience: float) -> None:
        self.patience, self.connections, self.cooked = patience, 0, []
        self.door = socket.create_server(("127.0.0.1", 0))
        self.address = self.door.getsockname()
        threading.Thread(target=self.wait, daemon=True).start()

    def wait(self) -> None:
        while True:
            line, _ = self.door.accept()
            self.connections += 1
            threading.Thread(target=self.serve, args=(line,), daemon=True).start()

    def serve(self, line: socket.socket) -> None:
        line.settimeout(self.patience)
        try:
            with line, line.makefile("rb") as questions:   # both are closed at the end
                for question in questions:                 # whole lines, however they arrive
                    self.cooked.append(question.decode().strip())
                    line.sendall(b"here is: " + question)
        except TimeoutError:
            pass                                           # nobody says anything
```

`settimeout` is the patience. If nobody says anything for this long, reading gives up, and the shop closes the connection. `connections` counts how often somebody has come through the door, and `cooked` notes every question that has *arrived*.

### Build 2: The shelf

```python
class Stale(Exception):
    """The connection had died while it was resting."""


class Pool:
    """Keeps connections for the next question. None rests longer than `rest` seconds."""

    def __init__(self, address: tuple[str, int], rest: float = 60) -> None:
        self.address, self.rest = address, rest
        self.shelf: list[tuple[float, socket.socket]] = []

    def take(self) -> tuple[socket.socket, bool]:
        """A connection, and whether it has been used before."""
        while self.shelf:
            since, line = self.shelf.pop()                 # the one that has rested least
            if time.monotonic() - since < self.rest:
                return line, True
            line.close()                                   # too old: don't even try
        return socket.create_connection(self.address, timeout=2), False

    def put_back(self, line: socket.socket) -> None:
        self.shelf.append((time.monotonic(), line))
```

`take` prefers the connection that has rested for the shortest time, because it is the most likely to be alive. What has rested for longer than `rest` is thrown away without trying. This one comparison is the *idle timeout* of real pools.

### Build 3: Ask, and perhaps ask again

```python
def ask(pool: Pool, question: str, may_repeat: bool = False) -> str:
    line, used = pool.take()
    try:
        line.sendall(question.encode() + b"\n")
        answer = line.makefile("rb").readline()            # the whole line, however it arrives
        if not answer.endswith(b"\n"):
            raise ConnectionError("hung up before the end of the answer")
    except OSError as error:                               # hung up, or silent for too long
        line.close()
        if used and may_repeat:
            return ask(pool, question, may_repeat)         # once more, with another connection
        raise Stale(str(error)) from error
    pool.put_back(line)
    return answer.decode().strip()
```

Look at `readline` first. TCP carries a stream of bytes, and an answer can arrive in two pieces. The connection may only go back onto the shelf when the *whole* answer has been read. Whatever is left in it would be the answer to the next question.

Then look at the line with `if used and may_repeat`. Two conditions. A *new* connection that fails is a real error: then nobody is there, and repeating does not help. And only the caller knows whether the question may arrive twice.

### Build 4: Use it

```python
def attempt(pool: Pool, question: str, may_repeat: bool = False) -> str:
    try:
        return ask(pool, question, may_repeat)
    except Stale:
        return "ERROR: no answer. Has the shop cooked or not?"


shop = Shop(patience=0.3)
for _ in range(5):
    ask(Pool(shop.address), "soup")                    # a new pool each time: nothing is kept
print("five questions, nothing kept:", shop.connections, "connections")

shop = Shop(patience=0.3)
pool = Pool(shop.address)
for _ in range(5):
    ask(pool, "soup")
print("five questions, one pool:    ", shop.connections, "connection")

time.sleep(0.6)                                        # longer than the shop's patience
print("after a rest, pay the bill:  ", attempt(pool, "pay"))
ask(pool, "soup")
time.sleep(0.6)
print("after a rest, read the menu: ", attempt(pool, "menu", may_repeat=True))

careful = Pool(shop.address, rest=0.2)                 # shorter than the shop's patience
ask(careful, "soup")
time.sleep(0.6)
print("rests only 0.2 s, then pays: ", attempt(careful, "pay"))
```

### Check it

```text
five questions, nothing kept: 5 connections
five questions, one pool:     1 connection
after a rest, pay the bill:   ERROR: no answer. Has the shop cooked or not?
after a rest, read the menu:  here is: menu
rests only 0.2 s, then pays:  here is: pay
```

- Five questions with five connections or with one: that is Step 2.
- `pay` fails after the rest, and the pool does not repeat it. A human being or a cleverer program has to find out whether the money has gone.
- `menu` had exactly the same bad luck. It was repeated silently, and nobody noticed.
- The last line is the best one. The pool rests for a shorter time than the shop has patience, so the question never meets a dead connection.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Limit the pool: at most `most` connections at the same time, and whoever comes later waits. Send 6 questions at once, each of which takes 0.2 seconds. How long do 2, 3 and 6 places need? (0.6, 0.4 and 0.2 seconds. Questions × seconds ÷ places.)
2. Write `on_the_way(mbit, ms)` and `speed(window, mbit, ms)`, and fill in the table of Step 8 yourself. (62 kB, 150 kB, 3,000 kB, 18,750 kB. With 64 kB: all of it, 21.8, 21.8 and 3.5 Mbit/s.)
3. Measure Nagle's rule on your own computer, without any network: one piece, two pieces, and two pieces with `TCP_NODELAY`. The other side has to read whole lines. (On Linux: under 5 ms, about 40 ms, under 5 ms.)
4. A program keeps connections for 60 seconds. It talks through a firewall (350 s) to a proxy (75 s), and the proxy keeps connections for 60 seconds to a server that hangs up after 5. Write a check that finds the place that will cause errors. (Program to proxy: fine. Proxy to server: it will use dead connections. Visitors see a `502` now and then.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
from concurrent.futures import ThreadPoolExecutor


# 1. A pool with a limit. Whoever finds it empty has to wait.
class Limited(Pool):
    def __init__(self, address: tuple[str, int], most: int) -> None:
        super().__init__(address)
        self.places = threading.Semaphore(most)

    def ask_slowly(self, question: str, thinking: float) -> None:
        with self.places:                        # one of the `most` places
            ask(self, question)
            time.sleep(thinking)                 # stands for a slow answer


shop = Shop(patience=5)
for most in (2, 3, 6):
    pool = Limited(shop.address, most)
    start = time.monotonic()
    with ThreadPoolExecutor(6) as crowd:
        for _ in range(6):
            crowd.submit(pool.ask_slowly, "soup", 0.2)
    took = time.monotonic() - start
    print(f"6 questions of 0.2 s, {most} places: {took:.1f} s")


# 2. How much is on the way, and how fast is a window that is too small?
def on_the_way(mbit: float, ms: float) -> float:
    """Bytes that fit on the line. The window must be at least as large."""
    return mbit * 1e6 / 8 * ms / 1000


def speed(window: int, mbit: float, ms: float) -> float:
    """Mbit/s that one connection reaches: one window per round trip."""
    return min(mbit, window * 8 / (ms / 1000) / 1e6)


for mbit, ms in ((1000, 0.5), (50, 24), (1000, 24), (1000, 150)):
    print(f"{mbit:5} Mbit/s, {ms:5} ms: {on_the_way(mbit, ms) / 1000:8,.0f} kB "
          f"on the way, with 64 kB only {speed(65536, mbit, ms):6.1f} Mbit/s")


# 3. Two small pieces. (Linux. Other systems wait for other times.)
def lines(door: socket.socket) -> None:
    while True:
        line, _ = door.accept()
        for question in line.makefile("rb"):     # answers whole lines only
            line.sendall(b"here is: " + question)


door = socket.create_server(("127.0.0.1", 0))
threading.Thread(target=lines, args=(door,), daemon=True).start()
for name, pieces, nodelay in (("one piece", [b"soup\n"], False),
                              ("two pieces", [b"soup", b"\n"], False),
                              ("two, TCP_NODELAY", [b"soup", b"\n"], True)):
    line = socket.create_connection(door.getsockname())
    line.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, nodelay)
    times = []
    for _ in range(9):
        start = time.monotonic()
        for piece in pieces:
            line.sendall(piece)
        line.recv(100)
        times.append(1000 * (time.monotonic() - start))
    middle = sorted(times)[4]
    print(f"{name:17} {'about 40 ms' if middle > 30 else 'under 5 ms'}")


# 4. Who hangs up first? It has to be the one who asks.
# One entry for each TCP connection: who asks, how long the connection may rest
# there, and everybody on the way who can forget it.
CHAIN = [
    ("program", 60, {"firewall": 350, "proxy": 75}),
    ("proxy", 60, {"server": 5}),
]
for asker, rest, others in CHAIN:
    first = min(others, key=others.get)
    verdict = "fine" if rest < others[first] else "a dead connection"
    print(f"{asker} {rest} s, {first} {others[first]} s: {verdict}")
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
ask(question):
  is there a connection on the shelf that has rested for less than REST?
    yes: take it          no: open a new one
  send the question, read the whole answer
  it worked:              put the connection back, with the time
  it failed, and the connection was used before, and the question may be repeated:
                          ask again with another connection
  otherwise:              tell the caller. It may have arrived, or not
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import socket
import threading
import time


class Shop:
    """A server that answers one line with one line, and hangs up after `patience` silent seconds."""

    def __init__(self, patience: float) -> None:
        self.patience, self.connections, self.cooked = patience, 0, []
        self.door = socket.create_server(("127.0.0.1", 0))
        self.address = self.door.getsockname()
        threading.Thread(target=self.wait, daemon=True).start()

    def wait(self) -> None:
        while True:
            line, _ = self.door.accept()
            self.connections += 1
            threading.Thread(target=self.serve, args=(line,), daemon=True).start()

    def serve(self, line: socket.socket) -> None:
        line.settimeout(self.patience)
        try:
            with line, line.makefile("rb") as questions:   # both are closed at the end
                for question in questions:                 # whole lines, however they arrive
                    self.cooked.append(question.decode().strip())
                    line.sendall(b"here is: " + question)
        except TimeoutError:
            pass                                           # nobody says anything


class Stale(Exception):
    """The connection had died while it was resting."""


class Pool:
    """Keeps connections for the next question. None rests longer than `rest` seconds."""

    def __init__(self, address: tuple[str, int], rest: float = 60) -> None:
        self.address, self.rest = address, rest
        self.shelf: list[tuple[float, socket.socket]] = []

    def take(self) -> tuple[socket.socket, bool]:
        """A connection, and whether it has been used before."""
        while self.shelf:
            since, line = self.shelf.pop()                 # the one that has rested least
            if time.monotonic() - since < self.rest:
                return line, True
            line.close()                                   # too old: don't even try
        return socket.create_connection(self.address, timeout=2), False

    def put_back(self, line: socket.socket) -> None:
        self.shelf.append((time.monotonic(), line))


def ask(pool: Pool, question: str, may_repeat: bool = False) -> str:
    line, used = pool.take()
    try:
        line.sendall(question.encode() + b"\n")
        answer = line.makefile("rb").readline()            # the whole line, however it arrives
        if not answer.endswith(b"\n"):
            raise ConnectionError("hung up before the end of the answer")
    except OSError as error:                               # hung up, or silent for too long
        line.close()
        if used and may_repeat:
            return ask(pool, question, may_repeat)         # once more, with another connection
        raise Stale(str(error)) from error
    pool.put_back(line)
    return answer.decode().strip()


def attempt(pool: Pool, question: str, may_repeat: bool = False) -> str:
    try:
        return ask(pool, question, may_repeat)
    except Stale:
        return "ERROR: no answer. Has the shop cooked or not?"


if __name__ == "__main__":
    shop = Shop(patience=0.3)
    for _ in range(5):
        ask(Pool(shop.address), "soup")                    # a new pool each time: nothing is kept
    print("five questions, nothing kept:", shop.connections, "connections")

    shop = Shop(patience=0.3)
    pool = Pool(shop.address)
    for _ in range(5):
        ask(pool, "soup")
    print("five questions, one pool:    ", shop.connections, "connection")

    time.sleep(0.6)                                        # longer than the shop's patience
    print("after a rest, pay the bill:  ", attempt(pool, "pay"))
    ask(pool, "soup")
    time.sleep(0.6)
    print("after a rest, read the menu: ", attempt(pool, "menu", may_repeat=True))

    careful = Pool(shop.address, rest=0.2)                 # shorter than the shop's patience
    ask(careful, "soup")
    time.sleep(0.6)
    print("rests only 0.2 s, then pays: ", attempt(careful, "pay"))
```

</div>
</div>

## When it breaks

| What you see | What is behind it | Look at | Repair |
| --- | --- | --- | --- |
| The first question after a pause fails at once, the second works | The other side hung up during the rest | CLOSE-WAIT on the side of the one who asks | A shorter rest than the other side's patience |
| The first question after a pause hangs, until a timeout | Somebody in the middle has forgotten | ESTAB on both ends, `Send-Q` over 0 | Keepalive, more often than the forgetful one forgets |
| `Connection reset by peer` or `broken pipe` now and then, without a pattern | The goodbye and the question have crossed | The time since the last question | Repeat what may be repeated |
| Many CLOSE-WAIT that don't go away | A program that never closes what it has taken | `ss -tanp state close-wait` | A bug in the program. It names itself in the last column |
| Each question costs two or three round trips | A new connection for each | Different ports in `ss`, many TIME-WAIT | One client or session for all questions |
| `too many clients`, `too many connections` | Machines × processes × pool is more than the database allows | The multiplication | A smaller pool, or a proxy for the database |
| The program says 300 ms, the database 5 | Waiting for a free place in the pool | The pool's own numbers | Why do answers take so long? Only then: a larger pool |
| About 40 ms too much for each question | Two small pieces, and a confirmation that waits | tcpdump: a gap before a bare ACK | One piece, or `TCP_NODELAY` |
| `send` hangs | The other program does not read | `Recv-Q` on the other side | Over there |
| Fast nearby, slow at a distance, no losses | A buffer that is too small | `rwnd_limited`, `sndbuf_limited` in `ss -ti` | Remove the fixed size, raise the limits |

## Check yourself

<details class="check">
<summary>A question takes 24 ms on one page and 72 ms on another, on the same server, and the answers are equally large. What is the difference?</summary>
<p>72 is three round trips: one for TCP, one for TLS, one for the question. The second page opens a new connection each time, and the first one keeps it.</p>
</details>

<details class="check">
<summary>Your pool keeps connections for 10 minutes. A firewall on the way forgets after 5, the server hangs up after 30. What will the users report, and what do you change?</summary>
<p>Now and then, a question hangs until the timeout, always the first one after a quiet time. The pool has to give up earlier than the most forgetful station, so set it to less than 5 minutes, or send a keepalive every minute or two.</p>
</details>

<details class="check">
<summary>Why does a pool repeat <code>GET /menu</code> by itself, and not <code>POST /order</code>?</summary>
<p>When the connection breaks, nobody knows whether the question had arrived. Showing the menu twice does no harm. Ordering twice does.</p>
</details>

<details class="check">
<summary>A service gets 200 questions per second, and each needs the database for 20 ms. How many connections are busy? One day the database needs 500 ms. And now?</summary>
<p>200 × 0.02 = 4. With 500 ms, it is 200 × 0.5 = 100. The pool is full, and every question waits for a place. A larger pool would only move the waiting into the database. Find out why it has become slow.</p>
</details>

<details class="check">
<summary><code>send()</code> has returned without an error. The cable was pulled out a second ago. Where are the bytes?</summary>
<p>In the send buffer of your own machine, visible as <code>Send-Q</code>. TCP repeats them for about 15 minutes. Even if the program ends, the system goes on for about two more minutes, so the bytes may still arrive. If the cable comes back too late, or the machine loses power, they are gone, although <code>send</code> was "successful".</p>
</details>

<details class="check">
<summary>Every answer from a server in the same rack takes 41 ms. How do you recognise the cause in tcpdump?</summary>
<p>A bare ACK that comes about 40 ms after a small piece of the question, and directly after it the rest of the question. The program sends in two pieces. Let it send one.</p>
</details>

<details class="check">
<summary>A copy program reaches 8 Mbit/s over a line of 1 Gbit/s with a round trip of 100 ms, without losses. How large is its window?</summary>
<p>8 Mbit/s are 1 million bytes per second, times 0.1 seconds: 100,000 bytes. The line would need 12.5 MB. Look for a fixed size in the program, and then at the limits of the system.</p>
</details>
