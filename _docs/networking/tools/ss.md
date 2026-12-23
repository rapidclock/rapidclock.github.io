---
title: "ss: Who Is Listening, Who Is Talking?"
description: One list shows every open door and every running conversation on a machine. Learn to spot the program that listens on the wrong address, and to read from two small numbers whether the network or the program is slow.
kind: tool
tool: ss
level: Beginner
time: 25 min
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

If the list is empty, nobody is listening at all. The program has crashed, or it has not finished starting. Then the reason is in its log, and not in the network.

### Level 2: Who is talking to whom?

Leave out the `l`, and you see the conversations instead:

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
| `Send-Q` here | The network, or the program on the other machine |
| Neither | Nobody is sending. One of the two programs is thinking, or waiting for something else |

In ten seconds you know whether to call the network people or the programmers. Hardly any other two numbers settle so many arguments.

### Level 4: Filter

On a busy server, the list has ten thousand lines. Don't use `grep` for it. `ss` has its own filter language, and it is exact:

```text
ss -tn state established             only running conversations
ss -tn dst 192.0.2.80                only to this machine
ss -tan 'dport = :443'               only to this port at the other side
ss -tan 'sport = :443'               only to my own port 443
ss -tan state syn-sent               calls that nobody has answered yet
```

The space before the colon and the quotation marks are necessary. The last one is useful when a program hangs at the start: if there are many lines in `SYN-SENT`, the program is trying to reach someone who does not answer, and you can read there who it is.

Sums are often better than lines. How many are in which state?

```text
ss -tan | awk 'NR > 1 { print $1 }' | sort | uniq -c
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

### Level 6: On a Mac

macOS does not have `ss`. Two commands share the work:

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

The star in `*:80` means the same as `0.0.0.0`: on every address.

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| Nothing on the port | No program is listening | Is the service running? Its log |
| `127.0.0.1:PORT` or `[::1]:PORT` | Only for this machine | Change the *bind* or *listen* address in its settings |
| `0.0.0.0:PORT` or `*:PORT`, and from outside it is still silent | The program is fine | A [firewall](/networking/tools/nft/), here or on the way |
| `Address already in use` when you start something | Somebody has the port | `ss -tlnp 'sport = :PORT'` shows who |
| `Recv-Q` above 0 on a `LISTEN` line, for a long time | The program accepts callers too slowly | Overloaded, or stuck |
| `Recv-Q` stays high on an `ESTAB` line | The program here does not read | Look at the program |
| `Send-Q` stays high | The other side does not confirm | Losses? `ss -ti`, then [tcpdump](/networking/tools/tcpdump/) |
| Many `SYN-SENT` | This machine calls and nobody answers | A silent firewall, or a wrong address |
| Many `SYN-RECV` | Callers who never finish | A [SYN flood](/networking/design/attacks-and-defences/), or their answers get lost |
| Many `CLOSE-WAIT` | The other side has hung up, and the program here has not noticed | A bug in the program. It forgets to close |
| Many `TIME-WAIT` | Normal on a busy machine | Nothing |

## What people get wrong

- **"The process is running, so the port is open."** `ps` shows that a program exists. Only `ss` shows whether it is listening, and where.
- **"It listens on port 80, so everybody can reach it."** The address in front of the port decides that, and after it the firewall.
- **"Thousands of `TIME-WAIT` are a problem."** They cost a few hundred bytes each and go away after a minute. The one to worry about is `CLOSE-WAIT`: it never goes away by itself.
- **"If `ss` shows no program, there is none."** Without `sudo` you do not see the programs of other users. The column just stays empty.

## Practise

<details class="check">
<summary>In the lab, run <code>netlab.sh break service-down</code> and then <code>fix</code>, and then <code>netlab.sh break localhost-only</code>. From the laptop, do the two faults look different?</summary>
<p>No. Both give <code>Connection refused</code>, because in both cases nobody is listening on 192.0.2.80. Only on the server can you see the difference: with the first fault there is no line for port 80, and with the second there is one with 127.0.0.1.</p>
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
