---
title: "ss: Who Is Listening, Who Is Talking?"
description: One list shows every open door and every running conversation on a machine. Learn to spot the program that listens on the wrong address, and to read from two small numbers whether the network or the program is slow.
kind: tool
tool: ss
level: Beginner
time: 50 min
prereqs:
  - /networking/transport/ports-and-udp/
  - /networking/transport/tcp-connections/
next:
  - /networking/tools/netcat/
  - /networking/tools/curl/
---

## What it is for

"The service is running. I have checked." And still nobody can reach it. Or: "The port is already in use." By whom? Or: the program has been hanging for a minute. Is it waiting for the network, or is the network waiting for it?

All three have the same kind of answer. Every conversation on the network belongs to a **socket**, an entry in a table of the kernel. The kernel knows exactly which program has opened which door, who is connected with whom, and how much is waiting. `ss` ("socket statistics") prints this table.

It asks only your own machine. That is its strength: there is no firewall, no DNS and no network between you and the answer. When you have access to a server, this should be your first command there.

No lab on this computer? [Level 8](#level-8-both-ends-of-one-conversation) needs only Python and curl.

## Your first run

On the web server of [the lab](/networking/foundations/the-lab/): which doors are open?

{% capture out %}

```text
web$ sudo ss -tlnp
State  [[Recv-Q]] [[Send-Q]] Local Address:Port Peer Address:PortProcess
LISTEN 0      511          [[0.0.0.0:443]]       [[0.0.0.0:*]]    users:([[("nginx",pid=9013,fd=7)]],("nginx",pid=9012,fd=7))
LISTEN 0      511          0.0.0.0:80        0.0.0.0:*    users:(("nginx",pid=9013,fd=5),("nginx",pid=9012,fd=5))
LISTEN 0      511             [[[::]:443]]          [::]:*    users:(("nginx",pid=9013,fd=8),("nginx",pid=9012,fd=8))
LISTEN 0      511             [::]:80           [::]:*    users:(("nginx",pid=9013,fd=6),("nginx",pid=9012,fd=6))
```

{% endcapture %}
{% capture notes %}

1. For a listening door: how many callers have been let in by the kernel and are waiting for the program to take them. It should be 0. If it stays above 0, the program is not keeping up.
2. For a listening door: how many callers may wait like this.
3. **The most important column.** `0.0.0.0` means: on every address of this machine. `127.0.0.1` would mean: only for programs on this machine itself.
4. The other side. For a listening door there is none yet, so there is a star.
5. The program, its process number and the number of the open file. You see this only for your own programs, unless you use `sudo`.
6. The same for IPv6. `[::]` means every address, and on many systems it covers IPv4 as well.
{% endcapture %}
{% include anatomy.html out=out notes=notes %}

The letters are worth learning as one word: `-tlnp`, or "**t**he **l**istening o**n**e's **p**rogram". `t` is TCP, `l` only listening ones, `n` numbers instead of names, `p` the program. With `-tulpn` you get UDP as well.

## What happens underneath

A connection goes through a series of states, and `ss` shows the one it is in. Watch both ends during a normal conversation.

{% include viz.html type="message-ladder" group="tcp" title="The states that ss shows" %}

1. Before anything happens, the server is in `LISTEN`. That is what `-l` shows.
2. After three packets both ends say `ESTAB`, for established. If one end stays in `SYN-SENT`, its first packet has never been answered.
3. Set **Conversation** to **Closing politely**. The side that hangs up **first** stays in `TIME-WAIT` for a minute. A busy server may have thousands of those, and that is healthy.

## Level by level

### Level 1: Is anybody there, and on which address?

Three things can be wrong with a service that "is running", and one command separates them. This is the healthy server, in short form:

```text
web$ ss -ltn
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 0      511          0.0.0.0:443       0.0.0.0:*
LISTEN 0      511          0.0.0.0:80        0.0.0.0:*
LISTEN 0      511             [::]:443          [::]:*
LISTEN 0      511             [::]:80           [::]:*
```

Now somebody has changed its settings. From the outside you get `Connection refused`. On the server:

```text
web$ ss -ltn
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 0      511        127.0.0.1:443       0.0.0.0:*
LISTEN 0      511        127.0.0.1:80        0.0.0.0:*
LISTEN 0      511            [::1]:443          [::]:*
LISTEN 0      511            [::1]:80           [::]:*
```

There is a listener, on the right port, and the program is running. But it listens on `127.0.0.1`, the address that every machine has for itself. (`[::1]` is the same for IPv6.) The door is open, and it leads only to its own living room. Many programs do this from the beginning, for safety: databases, development servers, admin pages. **If a service works on the machine and not from outside, look at this column first.**

If the list is empty, nobody is listening at all. The program has crashed, or it has not finished starting. Then the reason is in its log, and not in the network. (Unless you are looking on the wrong machine: [level 10](#level-10-doors-that-are-not-in-the-list).)

### Level 2: Who is talking to whom?

Leave out the `l`, and you see the conversations instead. To have something to look at, the laptop opens two connections and then does nothing with them. (Type this in a shell on the laptop, `sudo ./netlab.sh shell laptop`. `/dev/tcp/ADDRESS/PORT` is a trick of bash: a connection that looks like a file.)

```bash
sleep 600 3<>/dev/tcp/192.0.2.80/80 4<>/dev/tcp/192.168.20.5/22 &
```

```text
laptop$ ss -tnp
State Recv-Q Send-Q Local Address:Port  Peer Address:PortProcess
ESTAB 43     0      192.168.10.20:39870 192.168.20.5:22   users:(("sleep",pid=9291,fd=4))
ESTAB 0      0      192.168.10.20:55216   192.0.2.80:80   users:(("sleep",pid=9291,fd=3))
```

Each line has two addresses: mine and theirs. The combination of both is unique, and that is why a server can hold thousands of connections on one port 80.

Look at the same connection from the server:

```text
web$ ss -tn
State Recv-Q Send-Q Local Address:Port Peer Address:Port Process
ESTAB 0      0         192.0.2.80:80    203.0.113.2:55216
```

There the other side is not 192.168.10.20, but 203.0.113.2. That is the office router, which [has replaced the address](/networking/ip/nat/). If you search a server's list for your own address and do not find it, this is almost always the reason.

### Level 3: The two numbers that tell you who is slow

For a running conversation, `Recv-Q` and `Send-Q` mean something else than for a listener. They count bytes that are waiting:

- **`Recv-Q`**: has arrived, but **the program here** has not picked it up yet.
- **`Send-Q`**: has been handed to the kernel, but **the other side** has not confirmed it yet.

Look at the first line above: 43 bytes are waiting in `Recv-Q`. An SSH server says its name first, and the program on the laptop, in this case one that only sleeps, does not read it. The network has done its work. The program is the one who is not doing his.

So when something hangs, look at this twice, a few seconds apart:

| Stays high | Who is slow |
| --- | --- |
| `Recv-Q` here | The program on this machine. It does not read. Is it overloaded, or stuck? |
| `Send-Q` here | The network, or the program on the other machine. Look at `Recv-Q` *over there*: if it is full, it is the program. If it is 0, the bytes never arrived, or their confirmations got lost, and it is the network |
| Neither, and nothing moves | Nobody is sending. One of the two programs is thinking, or waiting for something else |
| `Recv-Q` here is 0, and the data comes, but slowly | The program here is quick enough. Ask the *sender's* side with `ss -ti`: the line behind the connection says what holds it back, for example `rwnd_limited` or many `retrans`. [Reliability](/networking/transport/tcp-reliability/) shows how to read it |

In ten seconds you know whether to call the network people or the programmers. Hardly any other two numbers settle so many arguments. But look twice: a single look can catch a healthy moment in which something is just arriving.

### Level 4: Filter

On a busy server, the list has ten thousand lines. Don't use `grep` for it. `ss` has its own filter language, and it is exact:

```text
ss -tn state established             only running conversations
ss -tn dst 192.0.2.80                only to this machine
ss -tan 'dport = :443'               only to this port at the other side
ss -tan 'sport = :443'               only to my own port 443
ss -tan state syn-sent               calls that nobody has answered yet
```

The spaces around the equals sign are necessary. The last one is useful when a program hangs at the start: if there are many lines in `SYN-SENT`, the program is trying to reach someone who does not answer, and you can read there who it is.

Sums are often better than lines. How many are in which state? And who has the most connections to this server?

```text
ss -tan | awk 'NR > 1 { print $1 }' | sort | uniq -c
ss -Htn state established | awk '{ sub(/:[0-9]+$/, "", $4); print $4 }' | sort | uniq -c | sort -rn
```

The `sub` in the second one cuts off the port. Without it, every line is different, and every sum is 1:

```text
web$ ss -Htn state established | awk '{ sub(/:[0-9]+$/, "", $4); print $4 }' | sort | uniq -c | sort -rn
      3 203.0.113.2
      1 192.0.2.53
```

### Level 5: Look inside a connection

`-i` shows what the kernel knows about a single conversation. It is a long line, so here are the parts that you will use:

```text
laptop$ ss -ti dst 192.0.2.80
ESTAB 0      0      192.168.10.20:55216   192.0.2.80:http
  cubic wscale:7,7 rto:231 rtt:30.041/15.02 mss:1448 pmtu:1500 rcvmss:536
  advmss:1448 cwnd:10 bytes_acked:1 segs_out:2 segs_in:1 send 3.86Mbps
  lastsnd:2682 lastrcv:2682 lastack:2684 pacing_rate 7.71Mbps delivered:1
```

- `rtt:30.041/15.02`: a round trip takes 30 ms, and it varies by 15. The kernel measures this all the time, without a single ping.
- `cwnd:10`: at most 10 packets may be on the way at once. If this number stays small, [losses are holding it down](/networking/transport/tcp-congestion/).
- `retrans:0/12`, if present: 12 packets had to be sent again. **This is the fastest way to see losses on a real connection.**
- `mss:1448`: so much fits into a packet. A smaller number points to a tunnel.
- `lastrcv:2682`: the last thing that came from there came 2.7 seconds ago.

### Level 6: When is the next attempt?

A program hangs, and you want to know whether the kernel is still trying. `-o` shows its clock. Here the laptop has sent six bytes, and nobody confirms them. To repeat it, open a connection, then let the office router swallow every answer, and only then type `hello`:

```text
web$ nc -l 9000
laptop$ nc 192.0.2.80 9000
gw$ nft add table ip cut
gw$ nft add chain ip cut f '{ type filter hook forward priority 0; }'
gw$ nft add rule ip cut f tcp sport 9000 drop
```

And in one more window on the laptop, twice within a second:

```text
laptop$ ss -tno 'dport = :9000'
State Recv-Q Send-Q Local Address:Port  Peer Address:PortProcess
ESTAB 0      6      192.168.10.20:53430   192.0.2.80:9000 timer:(on,1.858ms,3)
laptop$ ss -tno 'dport = :9000'
State Recv-Q Send-Q Local Address:Port  Peer Address:PortProcess
ESTAB 0      6      192.168.10.20:53430   192.0.2.80:9000 timer:(on,2.744ms,4)
```

There are three things in the brackets:

- **Which clock.** `on` is the one for repeating: something was sent, and nobody has confirmed it. `keepalive` is the one for signs of life on a quiet connection. `timewait` runs after the goodbye, and `persist` asks a full receiver whether there is room again.
- **How long until it rings.** This is a trap. `1.858ms` means 1.858 *seconds*, because `ss` puts the seconds in front of the point. Only a number without a point, such as `056ms`, is in milliseconds.
- **How often it has rung already.** 3, and a moment later 4. Six bytes have been sent and four times repeated, and no answer came. The connection still says `ESTAB`, but the other side cannot be reached.

If you take the rule away now (`gw$ nft delete table ip cut`), the numbers go back to 0 at the next ring, and not before. (Six bytes for `hello`, because the Enter key counts too.) The [pauses double each time](/networking/transport/tcp-reliability/).

### Level 7: On a Mac

macOS does not have `ss`. Two commands share the work, and one of them has [a page of its own](/networking/tools/netstat/):

```text
sudo lsof -nP -iTCP -sTCP:LISTEN     who is listening, with the program
netstat -an -p tcp                   all connections, with Recv-Q and Send-Q
```

`lsof` lists open files, and for Unix a connection is an open file too. It also works on Linux. This is its output on the lab's web server:

```text
web$ lsof -nP -iTCP -sTCP:LISTEN
COMMAND  PID USER   FD   TYPE DEVICE SIZE/OFF NODE NAME
nginx   9012 root    5u  IPv4  14820      0t0  TCP *:80 (LISTEN)
nginx   9012 root    6u  IPv6  14821      0t0  TCP *:80 (LISTEN)
```

The star in `*:80` means the same as `0.0.0.0` or `[::]`: every address of the kind in the column `TYPE`.

### Level 8: Both ends of one conversation

So far you have seen one end of each conversation, because the other end was on another machine. Now let both ends run on *your* computer. Then you see how a conversation begins, lives and dies. This works without the lab, too.

Download [socket_lab.py](/assets/labs/socket_lab.py), start it with `python3 socket_lab.py`, and leave it running. It is a tiny web server that only this computer can reach. In a second window:

```text
laptop$ ss -4ltnp 'sport = :8765'
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 0      5          127.0.0.1:8765      0.0.0.0:*    users:(("python3",pid=49506,fd=3))

laptop$ ss -6ltnp 'sport = :8765'
State Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
```

`-4` asks only for IPv4, and `-6` only for IPv6. There is a door in the old world and none in the new one. Does this matter? Try the name `localhost`, and then the address that it has in IPv6:

```text
$ curl -sS http://localhost:8765/berths
{"berths":7}
$ curl -sS 'http://[::1]:8765/berths'
curl: (7) Failed to connect to ::1 port 8765 after 11 ms: Couldn't connect to server
```

curl tried both addresses of `localhost` and kept the one that worked. **Many programs try only the first one.** Then the service "is running", the test with curl works, and your program still can't connect. When this happens, look at both lists.

Now a slow page. It takes five seconds, and that is enough to look at the conversation while it lives. Start `curl http://127.0.0.1:8765/slow` in a third window, and quickly:

```text
laptop$ ss -tnp state established '( sport = :8765 or dport = :8765 )'
Recv-Q Send-Q Local Address:Port  Peer Address:Port Process
0      0          127.0.0.1:51708    127.0.0.1:8765  users:(("curl",pid=50805,fd=5))
0      0          127.0.0.1:8765     127.0.0.1:51708 users:(("python3",pid=49506,fd=4))
```

Two lines, but it is *one* conversation. The first line is curl's end: from port 51708 to 8765. The second is the server's end, with the same two numbers the other way round. The number 51708 was given to curl for this one call, and it connects the two lines. This is how you find the partner of any connection on a machine.

When the page has arrived, both lines are gone. What remains?

```text
laptop$ ss -ton state time-wait '( sport = :8765 or dport = :8765 )'
Recv-Q Send-Q Local Address:Port Peer Address:Port Process
0      0          127.0.0.1:8765    127.0.0.1:60488 timer:(timewait,41sec,0)
```

The server has closed first, so *its* end waits a minute before the number may be used again. A late packet of the old conversation must not land in a new one. No program belongs to this line any more, and that is why you never "find the process" of a `TIME-WAIT`. The kernel tidies it up. `-o` shows its clock: 41 seconds to go.

<details class="check">
<summary>You stop the server with Ctrl+C right after this, and start it again. The door is closed and open again. Is the line with TIME-WAIT gone?</summary>
<p>No. It belongs to the kernel, and it stays until its minute is over. Some programs can't open their door again during this time and say <code>Address already in use</code>, although nobody listens. Well-written servers set an option for it (<code>SO_REUSEADDR</code>), and this small one does, too.</p>
</details>

### Level 9: A queue for letters

UDP has no conversations, only single messages. So its lines look strange at first: `UNCONN`, "not connected", is the healthy state of a busy name server. But there is a queue here as well, and it can overflow. With TCP, a full queue makes the sender wait. With UDP, nobody tells the sender. **What does not fit is thrown away, and no message says so.**

On `files`, a small program needs a second for every message. If you want to type along, make it with these lines, and start it with `python3 slow.py &`:

```bash
cat > slow.py <<'END'
import socket, time
door = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
door.bind(("0.0.0.0", 9000))
while True:
    door.recv(2000)
    time.sleep(1)
END
```

The laptop sends 400 messages at once. In `bash`, a word like `/dev/udp/ADDRESS/PORT` is enough for that:

```bash
for i in $(seq 400); do echo "message $i, some words to fill the envelope" > /dev/udp/192.168.20.5/9000; done
```

`-m` shows the memory of the queue:

```text
files$ ss -uanm 'sport = :9000'
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
UNCONN 210240 0            0.0.0.0:9000      0.0.0.0:*
	 skmem:(r213120,rb212992,t0,tb212992,f3968,w0,o0,bl0,d177)
```

Don't be afraid of the last line. You need three of its numbers:

- `r`: so many bytes are waiting now.
- `rb`: so much room there is. `r` has reached it, so the queue is full.
- `d`: so many messages have been thrown away since this door was opened. Here 177 of 400.

A single `d` tells you little, because you don't know when it happened. So look twice. The laptop sends 100 more:

```text
files$ ss -uanm 'sport = :9000'
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
UNCONN 205440 0            0.0.0.0:9000      0.0.0.0:*
	 skmem:(r213120,rb212992,t0,tb212992,f3968,w0,o0,bl0,d277)
```

177 has become 277. All 100 are lost, and they were lost *here*, in front of the program, not in the network. A [recording](/networking/tools/tcpdump/) on this machine would show every one of them arriving. That is why "but I can see it in tcpdump!" and "the program never got it" can both be true.

<details class="check">
<summary>What would you do about it, and how do you prove that it helped?</summary>
<p>First ask why the program is slow. Is it waiting for a disk, or for a name server? Can it run twice? A larger queue (<code>net.core.rmem_max</code>, and the program must ask for it) helps against short bursts. It does not help against a program that is always too slow: then the queue only takes longer to fill, and every message in it is old. The proof: the same load as before, and <code>d</code> must stand still, and the senders must get their answers. If you restart the program, <code>d</code> begins again at 0. That is not a proof.</p>
</details>

If `d` stands still and messages are missing all the same, they were lost earlier: on the card ([`ip -s link`](/networking/tools/ip/)), at a firewall, or on the way.

### Level 10: Doors that are not in the list

You are sure that a program accepts calls, and it is not in the list. There are three places where it can be.

**It has a door without a port.** Two programs on the same machine don't need the network. They can use a *Unix socket*, a door that looks like a file. Web servers often talk like this to the program behind them. (`mkdir -p /run/tea; nc -lkU /run/tea/app.sock &` makes one to try it. The program in the list is then called `nc`.) `-x` shows these doors:

```text
web$ sudo ss -xlnp | grep '/run/tea'
u_str LISTEN 0      5      /run/tea/app.sock 232605            * 0    users:(("python3",pid=55414,fd=3))
```

And here is the trap. The program was killed, and look what is left:

```text
web$ ls -l /run/tea; sudo ss -xlnp | grep -c /run/tea
web$ curl -sS --unix-socket /run/tea/app.sock http://x/
srwxr-xr-x 1 root root 0 Dec 29 08:52 app.sock
0
curl: (7) Failed to connect to x port 80 after 13 ms: Couldn't connect to server
```

(`ls` prints the first line, `grep -c` the second.) The file is there. But 0 programs listen behind it, and whoever knocks is refused. A file like this is only a sign on the door. **`ls` shows the sign, `ss` shows whether somebody is at home.** In the log of the web server in front, this is a 502 with `connect() to unix:/run/tea/app.sock failed (111: Connection refused)`. With `(13: Permission denied)` instead, somebody *is* at home, and the web server is not allowed to open the door: look at the owner and the rights of the file and of its folders.

**It lives in another network.** A container has its own cards, its own addresses and [its own list of doors](/networking/machines/container-networks/). The machines of the lab are made in the same way. On your computer itself, there is no web server. With `-N`, you look into another one:

```text
$ ss -ltn
State Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
$ sudo ss -N web -ltn
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 0      511          0.0.0.0:443       0.0.0.0:*
LISTEN 0      511          0.0.0.0:80        0.0.0.0:*
LISTEN 0      511             [::]:443          [::]:*
LISTEN 0      511             [::]:80           [::]:*
```

An empty list and a full one, on the same computer, at the same moment. Docker does not give its networks a name that `-N` knows. There you go in with the number of a process: `sudo nsenter -t PID -n ss -ltn`.

**A rule of the firewall sends the call on.** Then no program listens on this machine at all, and still the port is open from outside. Docker does this for published ports. You see it with [`nft list ruleset`](/networking/tools/nft/), and never with `ss`.

### Level 11: What has changed since yesterday?

The list of open doors is also the list of what strangers can try. Nobody reads a list of 30 lines carefully every week. But a machine can compare two lists for you. On `files`, before a change:

```text
files$ ss -Hlntup | awk '{print $1, $5, $7}' | sort > before.txt; cat before.txt
tcp 0.0.0.0:22 users:(("sshd",pid=51447,fd=4))
tcp 127.0.0.1:8766 users:(("python3",pid=64040,fd=3))
tcp [::]:22 users:(("sshd",pid=51447,fd=5))
```

`-H` leaves out the headings, and `awk` keeps the three columns that matter. (`before.txt` belongs in a folder where only you can read it.) Three doors. The last one is a small page with the takings of the day, and it listens on 127.0.0.1: only for people who work on this machine.

(To try it: `mkdir takings; echo "orders today: 88" > takings/index.html; python3 -m http.server 8766 --bind 127.0.0.1 -d takings &`.)

Then somebody restarts the page "with a small change". Does anything look different? Everything works. Only the comparison tells you:

```text
files$ ss -Hlntup | awk '{print $1, $5, $7}' | sort > after.txt; diff before.txt after.txt
2c2
< tcp 127.0.0.1:8766 users:(("python3",pid=64040,fd=3))
---
> tcp 0.0.0.0:8766 users:(("python3",pid=64553,fd=3))
```

Before you read on: what has happened, and who can see the takings now?

<details class="solution" markdown="1">
<summary>What has happened, how bad it is, how to repair it, and how to prove it</summary>

**What?** The door on port 8766 led only to its own machine, and now it leads to every network that this machine is in. From `desk`, a computer in the next room, it was closed before. Now:

```text
desk$ curl -sS -m 3 http://192.168.20.5:8766/
orders today: 88, till: 1204.50
```

**Who has done it, and when?** The list gives you the number of the process, and `ps` knows more:

```text
files$ ps -o pid,user,lstart,args -p 64553
    PID USER                      STARTED COMMAND
  64553 root     Tue Dec 29 08:56:53 2026 python3 /root/dash.py 0.0.0.0
```

The start and the word `0.0.0.0` at the end say it all: a restart at 08:56:53, with another address. Now ask the owner. Mostly it was not an attack but "it did not work from my desk, so I changed it".

**Has anybody seen it?** An open door does not mean that somebody came in. The program's own log knows:

```text
files$ cat dash.log
08:57:01 192.168.10.30 /
```

One visitor, 192.168.10.30. That is `desk`, and it was you, a moment ago. If there were others, you would have to tell somebody that the takings were seen. If the program keeps no log, the honest answer is "we don't know".

**Repair and proof.** Back to 127.0.0.1, in the settings and not only by hand, otherwise it comes back with the next restart. Then three looks: at the door, from inside, and from outside.

```text
files$ ss -Hltn 'sport = :8766'; curl -sS -m 3 http://127.0.0.1:8766/
LISTEN 0      5      127.0.0.1:8766 0.0.0.0:*
orders today: 88, till: 1204.50

desk$ curl -sS -m 3 http://192.168.20.5:8766/
curl: (7) Failed to connect to 192.168.20.5 port 8766 after 23 ms: Couldn't connect to server
```

It works where it should, and it is closed where it should be. If somebody really needs the page at another desk, there are better ways than an open door: [a tunnel with SSH](/networking/services/ssh/), or a rule in the [firewall](/networking/machines/firewalls/) for this one address, and a login.

</details>

Let the comparison run every night, and send yourself only the differences. The numbers of the processes change with every restart, so leave them out: `awk '{print $1, $5}'`. And don't trust a clean list too much. It shows the doors *into* this machine. A program that calls *out*, once an hour, is never in it. For that, there is [Somebody is in the network](/networking/diagnosis/somebody-is-in-the-network/).

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| Nothing on the port | No program is listening | Is the service running? Its log |
| `127.0.0.1:PORT` or `[::1]:PORT` | Only for this machine | Change the *bind* or *listen* address in its settings |
| `0.0.0.0:PORT` or `*:PORT`, and from outside it is still silent | The program is fine | A [firewall](/networking/tools/nft/), here or on the way |
| `Address already in use` when you start something | Somebody has the port | `sudo ss -tlnp 'sport = :PORT'` shows who |
| `Recv-Q` above 0 on a `LISTEN` line, for a long time | The program accepts callers too slowly | Overloaded, or stuck |
| `Recv-Q` stays high on an `ESTAB` line | The program here does not read | Look at the program |
| `Send-Q` stays high | The other side does not confirm | Losses? `ss -ti`, then [tcpdump](/networking/tools/tcpdump/) |
| Many `SYN-SENT` | This machine calls and nobody answers | A silent firewall, or a wrong address |
| Many `SYN-RECV` | Callers who never finish | A [SYN flood](/networking/design/attacks-and-defences/), or their answers get lost |
| Many `CLOSE-WAIT` | The other side has hung up, and the program here has not noticed | A bug in the program. It forgets to close |
| Many `TIME-WAIT` | Normal on a busy machine | Nothing |
| `d` in `skmem` grows (`-m`) | Messages are thrown away in front of the program | It is too slow, or its queue too small ([level 9](#level-9-a-queue-for-letters)) |
| A socket file, and no line in `ss -xl` | The program behind it is gone | Its log, then start it again |

## What people get wrong

- **"The process is running, so the port is open."** `ps` shows that a program exists. Only `ss` shows whether it is listening, and where.
- **"It listens on port 80, so everybody can reach it."** The address in front of the port decides that, and after it the firewall.
- **"Thousands of `TIME-WAIT` are a problem."** They cost a few hundred bytes each and go away after a minute. The one to worry about is `CLOSE-WAIT`: it never goes away by itself.
- **"If `ss` shows no program, there is none."** Without `sudo` you do not see the programs of other users. The column just stays empty.

## Practise

### Whose fault is it? Find out in ten seconds

A download on the laptop has stopped. The network people say it is the program, and the programmers say it is the network. This hides one of three faults. Save it as `hide-queue.sh` next to `netlab.sh`, and run it with `bash hide-queue.sh`:

```bash
run="sudo ./netlab.sh run"
fault=$((RANDOM % 3))
if [ $fault = 2 ]; then $run web sh -c 'sleep 900 | nc -l 9000 > /dev/null' &
else $run web sh -c 'nc -l 9000 < /dev/zero > /dev/null' & fi
sleep 1
if [ $fault = 0 ]; then $run laptop sh -c 'sleep 900 | nc 192.0.2.80 9000 | sleep 900' &
else $run laptop sh -c 'sleep 900 | nc 192.0.2.80 9000 > /dev/null' & fi
sleep 2
if [ $fault = 1 ]; then
  $run gw nft add table ip oops
  $run gw nft add chain ip oops forward '{ type filter hook forward priority 0; }'
  $run gw nft add rule ip oops forward tcp sport 9000 drop
fi
sleep 4
```

You may use only `ss`, on both machines: `run laptop ss -tn dport = :9000` and `run web ss -tn sport = :9000`. Who has to work this evening? (`sudo ./netlab.sh fix` tidies up.)

<details class="solution" markdown="1">
<summary>The three pictures, and who is to blame</summary>

**Picture 1: the program on the laptop.** (Fault 0)

```text
laptop$ ss -tn dport = :9000
State Recv-Q Send-Q Local Address:Port  Peer Address:PortProcess
ESTAB 437736 0      192.168.10.20:34446   192.0.2.80:9000
web$ ss -tn sport = :9000
State Recv-Q Send-Q  Local Address:Port Peer Address:Port Process
ESTAB 0      1446344    192.0.2.80:9000  203.0.113.2:34446
```

Both numbers are high, and this is the trap. If you had looked only at the server, `Send-Q` would have said "the network". But on the laptop, 437,736 bytes have arrived, and the program does not pick them up. The laptop's kernel has no room left and has told the server to wait. **`Send-Q` tells you that the other side does not confirm. Only `Recv-Q` over there tells you why.**

**Picture 2: the network.** (Fault 1)

```text
laptop$ ss -tn dport = :9000
State Recv-Q Send-Q Local Address:Port  Peer Address:PortProcess
ESTAB 0      0      192.168.10.20:47528   192.0.2.80:9000
web$ ss -tn sport = :9000
State Recv-Q Send-Q  Local Address:Port Peer Address:Port Process
ESTAB 0      2391360    192.0.2.80:9000  203.0.113.2:47528
web$ ss -tin sport = :9000 | grep -o "retrans:[0-9/]*\|lastack:[0-9]*\|unacked:[0-9]*"
lastack:5456
retrans:1/4
```

The laptop has nothing in its hands, and the server has 2.4 million bytes that nobody confirms. So they are lost on the way. `-i` proves it: the last confirmation came 5 seconds ago, and the server is sending things again.

**Picture 3: the program on the server.** (Fault 2)

```text
laptop$ ss -tn dport = :9000
State Recv-Q Send-Q Local Address:Port  Peer Address:PortProcess
ESTAB 0      0      192.168.10.20:44716   192.0.2.80:9000
web$ ss -tn sport = :9000
State Recv-Q Send-Q Local Address:Port Peer Address:Port Process
ESTAB 0      0         192.0.2.80:9000  203.0.113.2:44716
```

A healthy connection with nothing in it. Nobody is sending. The server's program is thinking, or waiting for something itself. Now look at *its* connections: `ss -tnp` on the server. Perhaps it is a client of a third machine, and the same three pictures begin again there.

</details>

### Questions

<details class="check">
<summary>In the lab, run <code>netlab.sh break service-down</code> and then <code>fix</code>, and then <code>netlab.sh break localhost-only</code>. From the laptop, do the two faults look different?</summary>
<p>No. Both give <code>Connection refused</code>, because in both cases nobody is listening on 192.0.2.80. Only on the server can you see the difference: with the first fault there is no line for port 80, and with the second there is one with 127.0.0.1.</p>
<p><strong>Repair and proof:</strong> the first is <code>netlab.sh start nginx</code>. The second is a <a href="/networking/transport/ports-and-udp/">word in the settings and a restart</a>. After both, <code>netlab.sh check</code>.</p>
</details>

<details class="check">
<summary>Run <code>ss -tnp state established</code> (or <code>lsof -nP -iTCP -sTCP:ESTABLISHED</code> on a Mac) on your own computer. Which programs are talking right now, and to whom?</summary>
<p>Usually more than you expect: the browser with a dozen addresses, a mail program, a chat program, something that looks for updates. Take an address that you don't know and ask <a href="/networking/tools/whois/">whois</a> who owns it.</p>
</details>

<details class="check">
<summary>Start <code>nc -l 9000</code> in one window. Find it with <code>ss</code>. On which addresses does it listen? Now start <code>nc -l 127.0.0.1 9000</code> instead, and compare.</summary>
<p>The first says <code>0.0.0.0:9000</code>, the second <code>127.0.0.1:9000</code>. From another machine, only the first can be reached.</p>
</details>

## Check yourself

<details class="check">
<summary>On the database server, <code>Recv-Q</code> of the web server's connection stays at 200,000. The web people say the network is slow. Are they right?</summary>
<p>No. These bytes have already arrived at the database server. The network has delivered them, and the database program does not read them. Look at its load and at its locks.</p>
</details>

<details class="check">
<summary>A program does not start: "Address already in use". Which command tells you why, and what are the two usual reasons?</summary>
<p><code>sudo ss -tlnp 'sport = :8080'</code>, with the right port. Either an old copy of the same program is still running, or another program has taken this port.</p>
</details>

<details class="check">
<summary>A server has 9,000 connections in <code>CLOSE-WAIT</code>, and their number grows every hour. What will happen, and who has to repair it?</summary>
<p>Every connection is an open file, and a program may have only a limited number of them. When the limit is reached, it cannot take any new callers. The other sides have all hung up properly. The program does not close its end, so its authors have to repair that. A restart helps for a while.</p>
</details>
