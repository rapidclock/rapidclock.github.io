---
title: "ss: Who Is Listening, Who Is Talking?"
description: One list shows every open door and every running conversation on a machine. Learn to spot the program that listens on the wrong address, and to read from two small numbers whether the network or the program is slow.
kind: tool
tool: ss
level: Beginner
time: 45 min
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

No practice network yet? [Try the loopback exercise](#level-8-watch-both-ends-of-one-request) with Python 3, curl and two terminals for the first check. A third terminal lets you watch a request in progress.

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
```

There is a listener, on the right port, and the program is running. But it listens on `127.0.0.1`, the address that every machine has for itself. The door is open, and it leads only to its own living room. Many programs do this from the beginning, for safety: databases, development servers, admin pages. **If a service works on the machine and not from outside, look at this column first.**

An empty list means no matching listener here at this instant. Check the address family and namespace first. The program may have crashed or still be starting. Then the reason is in its log, and not in the network.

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
| `Send-Q` here | The network, or the program on the other machine. Look at `Recv-Q` *over there*: if it stays full, check the reader. If it is 0, compare TCP acknowledgements, retransmissions and the return path |
| Neither, and nothing moves | Nobody is sending. One of the two programs is thinking, or waiting for something else |
| `Recv-Q` here is 0, and the data comes, but slowly | The program here is quick enough. Ask the *sender's* side with `ss -ti`: the line behind the connection says what holds it back, for example `rwnd_limited` or many `retrans`. [Reliability](/networking/transport/tcp-reliability/) shows how to read it |

A single sample can catch a perfectly healthy burst. Repeat while the symptom is present and compare both ends over the same interval.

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

macOS does not ship `ss`. The [netstat lesson](/networking/tools/netstat/) compares the Linux and BSD-derived commands and shows how to read their tables. Two commands share the work:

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

The star means every address in the family shown in the TYPE column.

### Level 8: Watch both ends of one request

Here is a way to learn the columns without needing the whole practice network. Download [socket_lab.py](/assets/labs/socket_lab.py) and run `python3 socket_lab.py` from its directory. This small Python 3 server serves fixed replies on IPv4 loopback only. If it reports that the address is in use, stop here and identify the existing listener before sending anything. Leave the server running in window one.

**Predict the first line.** In window two run the first pair. The family switches ask separate questions about IPv4 and IPv6.

```bash
ss -4ltnp 'sport = :8765'
ss -6ltnp 'sport = :8765'
```

Find the Python process on `127.0.0.1:8765`. The equivalent Mac check is `lsof -nP -iTCP:8765 -sTCP:LISTEN`. The lab opens no IPv6 socket. If a colleague uses `localhost` and their application picks `::1`, it can fail even on this machine. An IPv6 wildcard `[::]` on a different service may also handle IPv4 through mapped addresses. Check the service's IPv6-only setting and test each intended family separately before changing a bind address.

**Catch a connection in the act.** In window two, run the following. In a third window run the second line while the first waits five seconds. Repeat if you missed it.

```bash
curl -sS --max-time 8 http://127.0.0.1:8765/slow
ss -tnp state established '( sport = :8765 or dport = :8765 )'
```

On a Mac use `lsof -nP -iTCP:8765 -sTCP:ESTABLISHED`. Expect two ends of **one** connection because both processes run here. Read across the Python row from local port 8765 to the client's temporary port. Find that number on curl's row and follow it back. Now run the same check after the page arrives. The established rows disappear. The listener remains, ready for the next call. A snapshot taken between calls can miss every request.

**Who closed first?** Run these after the reply, then stop Python with Ctrl+C and repeat the original listener check.

```bash
ss -ton state time-wait '( sport = :8765 or dport = :8765 )'
ss -tnp state close-wait
```

The side that actively closes usually spends a while in `TIME-WAIT`, so late packets from the old connection cannot get confused with a new one. The process can already be gone. In `CLOSE-WAIT` the peer has finished sending but the local application still owns its end. It may have a final reply to send. Compare the same process over several intervals. If old connections accumulate after work ends, check its close paths, worker backlog and file descriptor limit.

### Level 9: Find the queue that is filling

A UDP program receives separate messages. It can bind a port, wait for anyone and reply to a different sender each time. It needs no TCP handshake. `UNCONN` can be the healthy state of a busy DNS server. A program can also select one default UDP peer with a call to `connect`. The kernel remembers that choice even if the peer never answers.

```bash
ss -uan
ss -uanem 'sport = :53'
```

Try this on the lab's `dns` machine. `-a` includes sockets with and without a selected peer. `-e` gives extra identifiers including the inode, a number you can use to follow the same socket across nearby samples. `-m` adds `skmem`. Read `r` as memory charged to received data, `rb` as its budget and `d` as accumulated socket drops. Memory includes bookkeeping. Ten small messages can use much more than ten times their payloads.

Suppose `d` changes from 12 to 37 in ten seconds while `r` keeps approaching `rb` on the same socket. That is 25 additional drops, or 2.5 per second. Compare request rates, application processing time and CPU use over those ten seconds. A stalled reader is plausible. A restarted process with a fresh counter invalidates the subtraction. A zero here leaves room for loss at the interface or elsewhere on the path. After fixing the slow reader, repeat at a comparable load and check both the drop **increase** and client timeouts.

### Level 10: Find the right machine inside the machine

A reverse proxy can accept TCP on 443 and talk to its application through a **Unix domain socket**, a local endpoint often named by a file path. You could spend an hour looking for a second TCP port.

```bash
ss -xlnp
ss -xap
```

Match the configured path against a listening stream socket. If a path exists on disk with no listener, check the service log for a failed start or stale socket. If there is a listener and the proxy reports permission denied, check the proxy's user, directory traversal rights and socket permissions. Grant only the required service group access. A name beginning with `@` can be a Linux abstract socket with no file to inspect.

A network namespace has its own network interfaces and socket tables. In the full lab, compare `ss -ltn` on the host with `sudo ss -N web -ltn` for the named `web` namespace. A container runtime can also publish a port on the host. Check its publishing rules separately. A host forwarding rule can deliver traffic without a host process listening on that port.

### Level 11: Review a change to an admin service

Write down the intended owner, address, port, family and allowed callers before a release. Save a dated listener list in a private place. Repeat after deployment. On Linux use `ss -lntupe`. On a Mac use the TCP listener command from Level 7 and `lsof -nP -iUDP`. Treat UDP rows as candidates to review, since clients appear there too.

<details class="solution" markdown="1">
<summary>A local dashboard moves from 127.0.0.1 to 0.0.0.0 on the same port. Is there an incident? How would you check and repair it?</summary>

The set of addresses accepting calls has widened. Identify the owner with `ss -ltnp`. Match the process number to the [running service and its parent](/cybersecurity/endpoints/processes/), deployment record and startup settings. On a Mac, `lsof -nP -a -p 1234 -iTCP` intersects the process and TCP selections. Substitute the observed process number. Without `-a` different selections can be combined as alternatives.

Check host policy, proxy routes and [network boundaries](/cybersecurity/networks/segmentation/). Review access logs for the change window. A wildcard alone cannot establish that someone reached the dashboard. If unintended, restore the approved bind address in the service configuration. Recheck after restart, confirm the local client still works and use an approved outside test client to verify denial. Record any gaps in the logs and arrange to compare listener lists on future releases.

</details>

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| Nothing on the port | No program is listening | Is the service running? Its log |
| `127.0.0.1:PORT` or `[::1]:PORT` | Only for this machine | Change the *bind* or *listen* address in its settings |
| `0.0.0.0:PORT` or `*:PORT`, and from outside it is still silent | The socket is bound | Check the local response, route and [firewall](/networking/tools/nft/) |
| `Address already in use` when you start something | Somebody has the port | `ss -tlnp 'sport = :PORT'` shows who |
| `Recv-Q` above 0 on a `LISTEN` line, for a long time | The program accepts callers too slowly | Overloaded, or stuck |
| `Recv-Q` stays high on an `ESTAB` line | The program here does not read | Look at the program |
| `Send-Q` stays high | The other side does not confirm | Losses? `ss -ti`, then [tcpdump](/networking/tools/tcpdump/) |
| Many `SYN-SENT` | This machine calls and nobody answers | A silent firewall, or a wrong address |
| Many `SYN-RECV` | Callers who never finish | A [SYN flood](/networking/design/attacks-and-defences/), or their answers get lost |
| Many `CLOSE-WAIT` | The peer finished sending | Check for old sockets that persist after the work ends |
| Many `TIME-WAIT` | Normal on a busy machine | Nothing |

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

The sampled queues are empty. Check whether either side is sending. The server's program is thinking, or waiting for something itself. Now look at *its* connections: `ss -tnp` on the server. Perhaps it is a client of a third machine, and the same three pictures begin again there.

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
