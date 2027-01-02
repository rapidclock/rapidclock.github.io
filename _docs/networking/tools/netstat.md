---
title: "netstat: Read the Network Tables"
description: "The old command that is still everywhere: on every Mac, on every BSD, and on servers that nobody has touched for ten years. Four tables of the kernel, how to read each, and how two looks at a counter find a loss that nobody sees."
kind: tool
tool: netstat
level: Beginner
time: 55 min
prereqs:
  - /networking/transport/ports-and-udp/
  - /networking/transport/tcp-connections/
  - /networking/ip/routing/
next:
  - /networking/tools/ss/
  - /networking/tools/ip/
  - /networking/tools/tcpdump/
---

## What it is for

You sit in front of a Mac. Or you log in to an old server, and `ss` is not there. Or somebody sends you a file from last night, and the first line says `netstat -an`. In all three cases you need to be able to read this command.

The kernel of every computer keeps notebooks about its network. `netstat` ("network statistics") reads them to you. It is from 1983, and it can read four of them:

| Your question | The notebook | The command | On Linux today |
| --- | --- | --- | --- |
| Who listens here, and who is talking to whom? | The connections | `netstat -an` | [ss](/networking/tools/ss/) |
| Which way does a packet take? | The routes | `netstat -rn` | [ip route](/networking/tools/ip/) |
| Does the card lose packets? | The counters of the cards | `netstat -i` | `ip -s link` |
| Has something been sent twice, or thrown away? | The counters of TCP, UDP and IP | `netstat -s` | `nstat` |

On Linux, the tools on the right show more, and you should use them where you have them. For the fourth notebook, many people still take `netstat -s` on Linux too, because it writes whole sentences.

It sends nothing into the network. It only reads what this one machine knows about itself.

## Your first run

- **On a Mac** and on BSD it is there.
- **On Linux** it is in the old package `net-tools`: `sudo apt install net-tools` on Debian and Ubuntu.

On the web server of [the lab](/networking/foundations/the-lab/): which doors are open?

{% capture out %}

```text
web$ sudo netstat -lntp
Active Internet connections (only servers)
Proto Recv-Q Send-Q Local Address           Foreign Address         State       PID/Program name
[[tcp]]        [[0]]      0 [[0.0.0.0:443]]             [[0.0.0.0:*]]               [[LISTEN]]      [[86808/nginx: master]]
tcp        0      0 0.0.0.0:80              0.0.0.0:*               LISTEN      86808/nginx: master
[[tcp6]]       0      0 :::443                  :::*                    LISTEN      86808/nginx: master
tcp6       0      0 :::80                   :::*                    LISTEN      86808/nginx: master
```

{% endcapture %}
{% capture notes %}

1. TCP over IPv4.
2. For a listening door: how many callers are waiting because the program has not picked them up yet. It should be 0. For a connection it means something else, and [level 4](#level-4-who-is-too-slow) explains it.
3. **The most important column.** The address and the port on *this* machine. `0.0.0.0` means "on every address that I have". `127.0.0.1` would mean "only for programs on this machine".
4. The other side. Nobody has called yet, so there is a star. **It does not mean that everybody may come in.** That is decided by the column before it, and by the firewall.
5. The state. Here somebody is waiting for callers.
6. The number of the process and its name. You see this only for your own programs, unless you use `sudo`.
7. The same over IPv6. `:::443` is hard to read: the address is `::`, "every address", and then comes a colon and the port.
{% endcapture %}
{% include anatomy.html out=out notes=notes %}

And now on a Mac. The question is the same, the letters are others:

```text
netstat -an -p tcp | grep LISTEN
```

A line there ends for example with `*.443` or `127.0.0.1.8765`. **The last dot is not part of the address, it stands in front of the port.** The Mac shows no program here. For that, there is `sudo lsof -nP -iTCP -sTCP:LISTEN`.

## What happens underneath

When a program wants to use the network, the kernel gives it a *socket*, and writes a line into its notebook of sockets. When the program ends, the line goes away. When a packet arrives, the kernel adds 1 to some counter. All of this happens anyway, whether you look or not.

On Linux, these notebooks look like files in the folder `/proc/net`. `netstat` opens these files, line after line, and makes a table of them. (`ss` asks the kernel directly. That is why it is quicker, and why it knows more.)

Two things follow from this, and you should think of them every time:

- **The tables of connections and routes are a photograph.** What lasts a tenth of a second is mostly not on it.
- **The counters are a sum since the start of the machine.** "363 segments retransmitted" can all be from last month. A counter tells you something only when you look *twice*.

There is a third one. A [container](/networking/machines/container-networks/) has notebooks of its own. Write down on which machine, and inside or outside of what, you have looked.

And always take the `-n`. Without it, `netstat` asks the name server for the name of every address. If the name server is the thing that is broken, the command seems to hang.

## Level by level

### Level 1: Is anybody listening?

This is the question behind most uses of this command. Three answers are possible, and you know them from [ss](/networking/tools/ss/):

- There is no line with this port. Then nobody is listening. The program has crashed, or it is not started.
- There is a line with `127.0.0.1`. Then only this machine itself can use it.
- There is a line with `0.0.0.0` or `::`. Then the program is fine, and if it is silent from outside, look for a [firewall](/networking/machines/firewalls/).

<div class="code-tabs os-tabs">
<div class="tab-panel" data-lang="linux" markdown="1">

```bash
sudo netstat -lntp
```

</div>
<div class="tab-panel" data-lang="macos" markdown="1">

```bash
netstat -an -p tcp | grep LISTEN
```

</div>
</div>

Look closely at the `-p`. On Linux it means "show the *program*". On a Mac it means "only this *protocol*", and the protocol must come behind it. The same letter, and two different questions. This is the mistake that everybody makes who changes between the two. If you want to see what a line means on your system, put it into the [box that explains commands](/networking/tools/reference/#explain-any-command).

### Level 2: One conversation, two lines

This level needs no lab. Download [socket_lab.py](/assets/labs/socket_lab.py), a tiny web server that only your own computer can reach. Start it with `python3 socket_lab.py`. In a second window, ask for a page that takes five seconds:

```bash
curl -sS http://127.0.0.1:8765/slow
```

And while it waits, look from a third window:

```text
laptop$ netstat -antp | grep 8765
tcp        0      0 127.0.0.1:8765          0.0.0.0:*               LISTEN      62572/python3
tcp        0      0 127.0.0.1:60488         127.0.0.1:8765          ESTABLISHED 62945/curl
tcp        0      0 127.0.0.1:8765          127.0.0.1:60488         ESTABLISHED 62572/python3
```

(On a Mac: `netstat -an -p tcp | grep 8765`. The program is not shown there.)

Cover the third line and try to write it down from the second. The number 60488 was given to curl for this one call. In the second line it is on the left, because this is curl's end. The third line is the server's end, so the same two numbers have changed places. **One listener, and one conversation with two ends.** You see both ends only because both programs run on this machine. Normally the second end is far away, and in the notebook of another kernel.

And what does `0 0` tell you? Nothing is on its way. The question has arrived, and the server has read it. It is simply thinking. So for these five seconds, *the network is not guilty*, and the table proves it.

### Level 3: How a conversation ends

Look again when the page has arrived, and once more after you have stopped the server with Ctrl+C:

```text
laptop$ netstat -antp | grep 8765
tcp        0      0 127.0.0.1:8765          0.0.0.0:*               LISTEN      62572/python3
tcp        0      0 127.0.0.1:8765          127.0.0.1:60488         TIME_WAIT   -
laptop$ netstat -antp | grep 8765
tcp        0      0 127.0.0.1:8765          127.0.0.1:60488         TIME_WAIT   -
```

The conversation is over, the program is gone, and a line is still there. It has no program any more, only a `-`. The kernel keeps it for a minute, so that a late packet can't land in a new conversation with the same numbers. This is healthy. On a busy web server you see thousands of them.

These are all the names that you can meet. The spelling is a little different on a Mac (`SYN_RCVD`, `FIN_WAIT_1`).

| State | What is going on | If it stays |
| --- | --- | --- |
| `LISTEN` | A door is open | Good |
| `SYN_SENT` | This machine calls, and nobody has answered yet | Nobody will. A silent firewall, or a wrong address |
| `SYN_RECV` | Somebody has called, and has not confirmed our answer | Our answers get lost, or it is a [flood](/networking/design/attacks-and-defences/) |
| `ESTABLISHED` | They can talk | Look at the queues: level 4 |
| `FIN_WAIT1` | We have hung up, and wait for a confirmation | The other machine is gone |
| `FIN_WAIT2` | The other side knows, but it has not hung up itself | Its program has not finished |
| `CLOSE_WAIT` | The other side has hung up, and *our program has not noticed* | A bug in our program |
| `LAST_ACK` | Now we have hung up as well, and wait for the last confirmation | The other machine is gone |
| `TIME_WAIT` | Over. The kernel waits a minute | Good |

**The one to watch is `CLOSE_WAIT`: the kernel never clears it away, only our own program can.** A few of them for a second are nothing. If they grow from day to day, the program forgets to close, and one day it may not open any more files.

### Level 4: Who is too slow?

The two columns in front of the addresses are queues, in bytes. `Recv-Q`: it has arrived, and the program has not picked it up. `Send-Q`: we have sent it or want to send it, and the other side has not confirmed it.

The laptop sends something to `files`, and it is terribly slow. (To see such a thing yourself, let a program on `files` take nothing at all: `nc -l 9000 | sleep 60`. And on the laptop: `head -c 900000 /dev/zero | nc -N 192.168.20.5 9000`. Then the numbers stand still, instead of going down slowly.) Three looks at `files`:

```text
files$ date +%T; netstat -ant | grep 9000
08:51:56
tcp        0      0 0.0.0.0:9000            0.0.0.0:*               LISTEN
tcp   124104      0 192.168.20.5:9000       192.168.10.20:51978     ESTABLISHED

files$ date +%T; netstat -ant | grep 9000
08:51:59
tcp        0      0 0.0.0.0:9000            0.0.0.0:*               LISTEN
tcp   122104      0 192.168.20.5:9000       192.168.10.20:51978     ESTABLISHED

files$ date +%T; netstat -ant | grep 9000
08:52:01
tcp        0      0 0.0.0.0:9000            0.0.0.0:*               LISTEN
tcp   120104      0 192.168.20.5:9000       192.168.10.20:51978     ESTABLISHED
```

And the other end:

```text
laptop$ netstat -ant | grep 9000
tcp        0 398184 192.168.10.20:51978     192.168.20.5:9000       ESTABLISHED
```

<details class="check">
<summary>Who is too slow: the laptop, the network, or the program on files? How much does it manage?</summary>
<p>The program on <code>files</code>. More than 120,000 bytes are waiting for it, and it picks them up slowly: 2,000 bytes less after three seconds, and again 2,000 after two more. That is less than a kilobyte per second. The network has done its work, the bytes are there. The laptop has 398,184 bytes that it can't get rid of. Look only at the laptop, and you would say "the network".</p>
</details>

**A full `Send-Q` tells you that something is wrong, and the `Recv-Q` over there tells you what.** One look is not enough. A queue that is full for a moment is normal. A queue that stays full is a finding.

On a line with `LISTEN`, the first number does not count bytes but *callers*. Here a program on `files` has opened its door and never looks who is there:

```text
files$ netstat -lnt
Proto Recv-Q Send-Q Local Address           Foreign Address         State
tcp        3      0 0.0.0.0:9100            0.0.0.0:*               LISTEN
```

Three callers believe that they are connected, and nobody talks to them. How many may wait like this? Linux can tell you only with `ss -ltn` (it says 5 here), and a Mac with `netstat -Lan`.

### Level 5: Doors without conversations

UDP knows no conversations. So its lines have no state. The [name server of the lab](/networking/services/dns/), with only a few of its lines:

```text
dns$ sudo netstat -anup
Active Internet connections (servers and established)
Proto Recv-Q Send-Q Local Address           Foreign Address         State       PID/Program name
udp        0      0 192.0.2.53:53           0.0.0.0:*                           46993/named
udp        0      0 192.0.2.53:53           0.0.0.0:*                           46993/named
udp        0      0 192.0.2.53:53           0.0.0.0:*                           46993/named
udp        0      0 192.0.2.53:53           0.0.0.0:*                           46993/named
udp6       0      0 2001:db8:80::53:53      :::*                                46993/named
udp6       0      0 2001:db8:80::53:53      :::*                                46993/named
udp6       0      0 2001:db8:80::53:53      :::*                                46993/named
udp6       0      0 2001:db8:80::53:53      :::*                                46993/named
```

Two things look wrong here and are not. The column `State` is empty: that is how UDP looks. And every line is there four times: this server opens its door several times, once for each of its threads, so that they can share the work.

If a UDP line *has* an address on the right, the program has chosen a partner. That does not mean that the partner has ever answered.

There are also doors that do not lead to the network at all, only to other programs on the same machine. `netstat -anx` shows them (`netstat -an -f unix` on a Mac). They have the name of a file. [ss, Level 10](/networking/tools/ss/#level-10-doors-that-are-not-in-the-list) shows what can go wrong with them.

### Level 6: Which way does it go?

`netstat -rn` reads the notebook of the routes. (On a Mac: `netstat -rn -f inet`.) This is the router of the lab:

```text
gw$ netstat -rn -4
Kernel IP routing table
Destination     Gateway         Genmask         Flags   MSS Window  irtt Iface
0.0.0.0         203.0.113.1     0.0.0.0         UG        0 0          0 eth2
192.168.10.0    0.0.0.0         255.255.255.0   U         0 0          0 eth0
192.168.20.0    0.0.0.0         255.255.255.0   U         0 0          0 eth1
203.0.113.0     0.0.0.0         255.255.255.248 U         0 0          0 eth2
```

In this old table, a network is written in two columns: where it begins, and the mask. `255.255.255.0` is `/24`, and `255.255.255.248` is `/29`. In `Flags`, `U` means that the route is up, and `G` that there is another router (a *gateway*) to hand the packet to. Without a `G`, the target is directly on this cable.

Take a pencil, and answer for each of these three where the router sends it. The rule is [as always](/networking/ip/routing/): of all lines that fit, the one with the longest mask wins.

<details class="check">
<summary>192.168.20.5, 203.0.113.6 and 192.0.2.80</summary>
<p><strong>192.168.20.5:</strong> the third line fits, and the first one fits everything. The third is more exact, so: out at <code>eth1</code>, and directly, because there is no <code>G</code>.</p>
<p><strong>203.0.113.6:</strong> the mask 255.255.255.248 leaves the addresses from 203.0.113.0 to 203.0.113.7. So 6 is inside: <code>eth2</code>, directly.</p>
<p><strong>192.0.2.80:</strong> only the first line fits. So it goes to the router 203.0.113.1, at <code>eth2</code>. The address in the packet stays 192.0.2.80. Only the frame goes to 203.0.113.1.</p>
</details>

If several tables or a VPN are in play, don't calculate, ask. The kernel says what it would really do: `ip route get 192.0.2.80` on Linux, `route -n get 192.0.2.80` on a Mac.

### Level 7: Look twice

Now the counters. Somebody says: "the download from our web server has been slow since this morning." It is only a feeling. Can you prove it?

What is lost on the way must be sent again, and the *sender* counts that. The sender of a download is the web server. So look there, once before a download and once after it:

```text
web$ netstat -st | grep "segments sent\|retransmitted"
    0 segments sent out
    0 segments retransmitted

laptop$ curl -4 -s -r 0-1999999 -o /dev/null -w "%{time_total} s\n" http://192.0.2.80/big.bin
0.528135 s

web$ netstat -st | grep "segments sent\|retransmitted"
    1386 segments sent out
    6 segments retransmitted
```

Two million bytes in half a second. In this time, the server has sent 1,386 packets, and 6 of them a second time. (Linux does not count the repetitions in the first number.) That is 0.4 %. (At the end of a quick start, a queue on the way overflows for a moment. This is normal.) That was a good day. And now the slow one:

```text
web$ netstat -st | grep "segments sent\|retransmitted"
    1386 segments sent out
    6 segments retransmitted

laptop$ curl -4 -s -r 0-1999999 -o /dev/null -w "%{time_total} s\n" http://192.0.2.80/big.bin
2.221624 s

web$ netstat -st | grep "segments sent\|retransmitted"
    2771 segments sent out
    83 segments retransmitted
```

<details class="check">
<summary>How many packets were sent, how many of them twice, and what does this tell you?</summary>
<p>Subtract first. Sent: 2,771 − 1,386 = 1,385, as many as before. Repeated: 83 − 6 = 77. That is 77 of 1,385, so 5.6 %. The same download, thirteen times as many repetitions, and it takes four times as long. <strong>Packets get lost on the way.</strong> The program, the disk and the name server are not guilty.</p>
<p>If you had looked only once, you would have seen "83 of 2,771", which is 3 %, and you would have mixed the good time with the bad one.</p>
</details>

(To do this yourself: `sudo ./netlab.sh break loss` before the second download, and `fix` afterwards.)

On which cable are they lost? Each machine can say something about its own card:

```text
web$ netstat -i
Kernel Interface table
Iface             MTU    RX-OK RX-ERR RX-DRP RX-OVR    TX-OK TX-ERR TX-DRP TX-OVR Flg
eth0             1500      809      0      0 0           902      0      0      0 BMRU
lo              65536        0      0      0 0             0      0      0      0 LRU
```

`RX` is received and `TX` is sent. `ERR` are broken packets, mostly from a bad cable or a bad plug. `DRP` were thrown away, mostly because there was no room. Everything is 0 here, and it is 0 on the laptop too. **So both cards are innocent, and the loss is somewhere in between.** Go from machine to machine and repeat the question, or use [mtr](/networking/tools/traceroute/). On a Mac, the command is `netstat -i`, with `-b` for the bytes, and the columns are called `Ierrs` and `Oerrs`.

If a counter becomes *smaller*, the machine has been restarted. Then your subtraction is worthless.

### Level 8: Two ways to lose a letter

The counters of UDP tell apart two faults that look the same from outside: "I have sent something, and nothing happens."

On `files`, a slow program takes messages on port 9000. (You can make it in two minutes, with [the lines in ss, Level 9](/networking/tools/ss/#level-9-a-queue-for-letters).) The laptop has sent 500 of them. Then somebody makes a typing mistake, and sends three to port 4000, where nobody listens. Before and after:

```text
files$ netstat -su
    2 packets received
    0 packets to unknown port received
    277 packet receive errors
    0 packets sent
    277 receive buffer errors
    0 send buffer errors
files$ netstat -su
    4 packets received
    3 packets to unknown port received
    277 packet receive errors
    0 packets sent
    277 receive buffer errors
    0 send buffer errors
```

(These are only the lines under `Udp:`. The numbers of the first output don't add up to 500, and that is right: the rest was still waiting in the queue.)

- **`packets to unknown port received`** went from 0 to 3. The messages came to the right house, and there is no such door. Look at the port number in the settings of the sender, and with `netstat -lnup` for whether the program is running. The sender has even been told: an ICMP message, "port unreachable".
- **`packet receive errors`** stands at 277 and did not move. The first output says what kind of errors they are: `receive buffer errors`. The door was right, but the room behind it was full. The program is too slow. Nobody was told.

Two counters, two completely different repairs. And if *neither* moves while messages are missing, they have never arrived here. Then look at the way.

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| No line with the port | Nobody is listening | Is the service running? Its log |
| `127.0.0.1:PORT` | Only for this machine | Change the address in the settings of the program |
| Many `SYN_SENT` | This machine calls into silence | The address, then the firewalls on the way |
| `CLOSE_WAIT` that grows for days | The program forgets to close | The programmers |
| `Recv-Q` stays high | The program *here* is too slow | Look at it |
| `Send-Q` stays high | The other side does not confirm | Look at `Recv-Q` over there |
| `segments retransmitted` grows quickly | Packets get lost behind this machine | `netstat -i` on each machine, [mtr](/networking/tools/traceroute/) |
| `RX-ERR` grows | Broken packets on this cable | Cable, plug, [ethtool](/networking/tools/ethtool/) |
| `receive buffer errors` grows | A UDP program is too slow | [ss -uam](/networking/tools/ss/#level-9-a-queue-for-letters) shows which |
| `packets to unknown port` grows | Somebody sends to a door that does not exist | A [recording](/networking/tools/tcpdump/) shows who |
| On a Mac, all counters of TCP are 0 | You are not allowed to see them | Again with `sudo` |

## What people get wrong

- **Taking a command from one system to the other.** On Linux, `-p` shows the program, and on a Mac it wants a protocol. On Linux, `-l` means "only listening", and on a Mac "don't shorten long addresses". `-w 2` repeats every two seconds on a Mac, and on Linux it means something completely different. There, write the number at the end: `netstat -ant 2`.
- **Reading a counter once.** "363 repetitions!" Since when? Of how many? Look twice, subtract, divide.
- **Counting lines and saying "users".** A browser opens several connections for one page. With HTTP/2, a hundred requests go through a single one.
- **Forgetting the `-n`.** Then the command hangs exactly on the day when the name server is broken.
- **"There is a `*` on the right, so everybody can reach us."** The star only says that nobody has called yet. The address on the *left* decides.

## Practise

### Is the network guilty of these five seconds?

Start `socket_lab.py` again. Ask once for `/berths` and once for `/slow`, and take a snapshot during each. A colleague says: "the second page is slow, so the network is slow." Write down three observations that speak against it.

<details class="solution" markdown="1">
<summary>Three observations</summary>

1. The same way, the same server, the same minute: `/berths` is there at once. A slow network would slow down both.
2. During the five seconds, the state is `ESTABLISHED`. The connection was made at once. Nobody is waiting for an answer to a call.
3. `Recv-Q` and `Send-Q` are 0 at both ends. No byte is on its way, and none is waiting. So the server has the question and is thinking.

More the table can't say. *Why* it thinks, only the program knows. Open `socket_lab.py` and search for `sleep`. In real life, this is a slow database, and you find it in the log of the program.

You will hardly ever catch `/berths` on a snapshot. It is over too quickly, and only the `TIME_WAIT` remains.

</details>

### Find the loss without a hint

This breaks one of three things in the lab, and does not tell you which. Save it as `hide-count.sh` next to `netlab.sh`, and run it with `bash hide-count.sh`:

```bash
faults=(loss service-down localhost-only)
sudo ./netlab.sh fix > /dev/null
sudo ./netlab.sh break "${faults[RANDOM % 3]}" > /dev/null 2>&1
echo "Something is wrong with the web server 192.0.2.80."
```

You may use only `netstat`, and one `curl -s -o /dev/null http://192.0.2.80/big.bin` from the laptop. Which one is it, and which single number proves it?

<details class="solution" markdown="1">
<summary>The three pictures</summary>

Begin on the server with `web$ sudo netstat -lntp`.

- **No line with port 80:** the service is down. Repair: `sudo ./netlab.sh start nginx`.
- **A line with `127.0.0.1:80`:** it listens only to itself. Repair: change the address in the settings and restart it, as in [Ports and UDP](/networking/transport/ports-and-udp/).
- **`0.0.0.0:80`, as it should be:** then the door is not the problem. Take `netstat -st` before and after a download, and subtract. Around 5 % repetitions instead of less than 1 %: packets get lost.

After the repair, always the same question again, with the same command: the line is there, or the share of the repetitions is back at its old value. For the loss, `sudo ./netlab.sh fix` is the repair here. In a real network, you would now go from cable to cable.

</details>

### A busy server after an update

Yesterday, a program got a new version. In one minute of today's rush hour, it has served twice as many requests as usual. In the same minute, `segments retransmitted` rose from 100 to 105. The number of `CLOSE_WAIT` lines rose from 8 to 380, and ten minutes after the rush they are still there. `netstat -i` shows no errors. What do you look at first, and what do you *not* follow up?

<details class="solution" markdown="1">
<summary>What is loud, and what is important</summary>

**Important:** the 380. The other sides have all hung up, and the program does not notice. This does not go away by itself. Take three of these lines, note their port numbers, and look again after five minutes. If they are the same, it is proved. Then compare with the version of yesterday, and look above all at the code for errors: often a connection is closed when everything goes well, and forgotten when something fails.

**What happens if nobody does anything?** Each of these lines is an open file. There is a limit (`ulimit -n`), often 1,024. Two more minutes like this one, and it is reached. Then the program can't take any callers: `Too many open files`. A restart helps at once, and only until the next rush hour. Write that into the ticket, so that nobody believes it has been repaired.

**Not important:** five repetitions in a minute with thousands of packets.

**The proof after the repair:** the same rush hour, and ten minutes later the number is back at 8.

</details>

## Check yourself

<details class="check">
<summary>A line shows <code>127.0.0.1:5432</code> on the left and <code>0.0.0.0:*</code> on the right. A colleague is worried: "our database is open to everybody!" Is it?</summary>
<p>No. The left side counts, and it says: only for programs on this machine. The right side only says that nobody has called yet. (It could still be reached through a detour: a web page on the same machine that asks the database, or a <a href="/networking/services/ssh/">tunnel</a>.)</p>
</details>

<details class="check">
<summary>The table has a route to 10.20.0.0, and <code>TX-OK</code> of the card grows. Has my request arrived there?</summary>
<p>You don't know. The route says where the packet <em>would</em> go, and the counter says that <em>some</em> packets have gone out. Whether yours has arrived, only the other side can tell you: with an answer, with its log, or with a recording over there.</p>
</details>

<details class="check">
<summary><code>netstat -s</code> shows 40,000 <code>segments retransmitted</code>. The machine has been running for 300 days. Do you call somebody?</summary>
<p>No. Look at how many were sent in the same time. If it was a billion, then 40,000 are nothing at all. And even with a bad share, you don't know <em>when</em> it happened. Look twice, a minute apart, during the time when people complain.</p>
</details>

<details class="check">
<summary>You are on a new Linux without <code>netstat</code>, and somebody sends you a guide from 2009 with <code>netstat -tulpn</code>, <code>netstat -rn</code>, <code>netstat -i</code> and <code>netstat -s</code>. What do you type?</summary>
<p><code>ss -tulpn</code> (the letters are the same, on purpose), <code>ip route</code>, <code>ip -s link</code>, and <code>nstat -az</code>. You don't need to install the old package for this.</p>
</details>
