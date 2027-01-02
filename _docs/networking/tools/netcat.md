---
title: "nc: Is the Door Open?"
description: Ping tests a machine. Netcat tests a door. Learn the three answers that a port can give, talk to a server with your own hands, and build a test listener in five seconds.
kind: tool
tool: netcat
level: Beginner
time: 20 min
prereqs:
  - /networking/transport/ports-and-udp/
  - /networking/tools/ping/
next:
  - /networking/tools/curl/
  - /networking/tools/nmap/
---

## What it is for

The application says "cannot connect to database". Is the database down? Is a firewall in between? Is the address in the settings wrong? The application does not say, and its log is full of Java.

So take the application out of the picture. `nc`, called *netcat*, opens a plain connection to an address and a port, and does nothing else. If `nc` gets through, the network is fine and the fault is in the application or its settings. If it does not, the application is innocent. **One line of five words cuts the problem in half.**

It has a second talent. It can also be the other side: a listener on any port, for as long as you need one. Then you can test a path before the real server even exists.

## Your first run

{% capture out %}

```text
laptop$ nc [[-z]][[v]] [[-w 2]] 192.0.2.80 80
Connection to 192.0.2.80 80 port [tcp/[[http]]] [[succeeded!]]
```

{% endcapture %}
{% capture notes %}

1. Only knock. Open the connection and close it again, without sending anything.
2. Say what happens. Without `-v`, `nc -z` says nothing at all when it does not work.
3. Wait at most 2 seconds. Without it you may wait for more than two minutes.
4. The usual name for this port, from a list on your own machine. It does **not** mean that a web server is there.
5. The three packets that open a [TCP connection](/networking/transport/tcp-connections/) went there and back. The address, the routes, all firewalls on the way and the listening program are fine.
{% endcapture %}
{% include anatomy.html out=out notes=notes %}

On a Mac, the program is there from the beginning, and this line is the same. Only the limit for the connection has another letter: use `-G 2` instead of `-w 2`.

## What happens underneath

A port can give exactly three answers. Watch what each of them looks like on the wire.

{% include viz.html type="message-ladder" group="tcp" title="Three answers to one knock" %}

1. **Opening a connection.** This is `succeeded`. `nc` is satisfied after one round trip.
2. **Nothing is listening.** This is `refused`. It takes just as long, because in both cases **the machine has answered**.
3. **A firewall drops it.** This is `timed out`. Look at the clock. Silence takes as long as you are willing to wait, and Linux by itself is willing to wait for more than two minutes.

## Level by level

### Level 1: Three answers

**It works.** You have seen it above.

**Refused.** The answer comes at once:

```text
laptop$ nc -zv -w 2 192.0.2.80 81
nc: connect to 192.0.2.80 port 81 (tcp) failed: Connection refused
```

This is good news, although it does not sound like it. The packet has arrived at the machine, and the machine has said: "nobody lives behind this door". So the packets get there and back. Either the program is not running, or it is listening on [another address or port](/networking/tools/ss/).

**Silence.** For this one, the lab needs a firewall that swallows port 443:

```text
$ sudo ./netlab.sh break firewall
laptop$ nc -zv -w 2 192.0.2.80 443
nc: connect to 192.0.2.80 port 443 (tcp) timed out: Operation now in progress
```

(`Operation now in progress` is only a clumsy way to say that the attempt was still running when the time was up.) Nobody has said anything. Almost always, a firewall is throwing the packets away. Sometimes the machine is off, or its answers get lost. (`sudo ./netlab.sh fix` takes the firewall's rule away again.)

Learn these as a reflex: **refused means the program, silence means the network.**

There is one exception, and it is worth knowing. A polite firewall can also refuse. It then sends the same kind of answer in the name of the machine. If you suspect that, look at who is speaking, with [nmap --reason](/networking/tools/nmap/) or [tcpdump](/networking/tools/tcpdump/).

### Level 2: Listen to what the server says

Some servers introduce themselves as soon as you connect. Leave out `-z`, and you can read it:

```text
laptop$ nc -w 1 192.168.20.5 22 </dev/null
SSH-2.0-OpenSSH_9.6p1 Ubuntu-3ubuntu13.20
```

Now you know more than "the port is open": there is a real SSH server behind it, and which version. Mail servers do the same on port 25, and FTP servers on port 21.

A web server waits for you to speak first. So speak:

```text
laptop$ printf 'HEAD / HTTP/1.0\r\n\r\n' | nc -w 2 192.0.2.80 80
HTTP/1.1 200 OK
Server: nginx/1.24.0 (Ubuntu)
Date: Tue, 22 Dec 2026 23:56:31 GMT
Content-Type: text/html
Content-Length: 16
Connection: close
```

You have just been a web browser. That is all [HTTP](/networking/services/http/) is: text, sent through an open connection. (`\r\n` is the end of a line, as the protocol wants it, and an empty line says "I have finished".)

For anything with encryption, `nc` is no use, because you cannot do TLS by hand. There, use [openssl s_client](/networking/tools/openssl/).

### Level 3: Be the server

You want to open port 9000 in the firewall for a program that will be installed next week. How do you test the path today? Put a listener there:

```text
files$ nc -l 9000
```

And from the other side:

```text
laptop$ echo 'hello from the laptop' | nc -N 192.168.20.5 9000
```

In the first window, the line appears, and the listener ends. (It is there for one caller only, and a knock with `-z` is a caller too. `nc -lk 9000` stays for the next ones.)

```text
hello from the laptop
```

This has tested everything for connections that begin on this side: routes, firewalls, address translation. (The other beginning is another question. A firewall with a memory lets the answers through, and may still refuse a call from there.) `-N` means: hang up when there is nothing more to send. On a Mac, leave it out.

This trick answers the most common question between two teams. "Is it your firewall or our server?" Stop the real service, start `nc -l` on the same port (with `sudo` if it is below 1024), and try again. If it works now, the network is fine.

You can send a whole file in the same way. On the one side `nc -l 9000 > copy.iso`, on the other `nc -N 192.168.20.5 9000 < original.iso`. It is fast and simple. **It is also unencrypted, and anybody who gets there first gets the file.** Only for your own network, and for things that may be seen.

### Level 4: UDP, or why "succeeded" can be a lie

With `-u`, `nc` speaks UDP. There is no opening of a connection there, so `nc` can only send something and see whether a complaint comes back. A closed port sends one. A firewall that swallows everything sends none, and an open port usually says nothing either:

| What comes back | `nc -zuv` says |
| --- | --- |
| A real answer | succeeded |
| Nothing at all | **succeeded** |
| "Port unreachable" | nothing, and exit code 1 |

The second line is the lie. **A UDP port that "succeeded" may be behind a firewall that swallows everything.** So test UDP services with something that expects an answer: [dig](/networking/tools/dig/) for DNS, `chronyc` or `sntp` for the time. Or listen on the other side and see whether something arrives:

```text
files$ nc -v -u -l 9001
Bound on 0.0.0.0 9001
laptop$ echo ping | nc -u -w 1 192.168.20.5 9001
Connection received on 192.168.10.20 51753
ping
```

### Level 5: Several programs with one name

There are at least three programs called `nc`, and they are not alike. That is why an instruction from the internet sometimes ends in `invalid option`.

| Program | Where | How you recognise it |
| --- | --- | --- |
| OpenBSD netcat | Debian, Ubuntu, and in Apple's version on macOS | `nc -h` shows `-z`, and `-N` except on macOS |
| Ncat, from the nmap project | Fedora, RHEL, and everywhere as `ncat` | `ncat --version` |
| Traditional netcat | Old systems, small containers | Needs `-l -p 9000` to listen |

And if there is none at all, as in many containers? Then bash can do it. It has a hidden door of its own:

```text
timeout 2 bash -c '</dev/tcp/192.0.2.80/80' && echo open
```

`/dev/tcp` is not a real file. Bash sees the name and opens a connection. Remember this one: it works wherever there is bash, also where you can install nothing. (A plain `sh` does not know the trick and says `No such file`.)

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| `succeeded!` | The path and the listener are fine | Look higher: TLS, password, settings of the application |
| `Connection refused`, at once | The machine is there, and nobody is listening | [ss](/networking/tools/ss/) on the server |
| `Connection refused`, but only from some places | A firewall that refuses politely | [nft](/networking/tools/nft/) on the way |
| `timed out` | Somebody swallows it, or the machine is off | [traceroute](/networking/tools/traceroute/) with `-T -p PORT` |
| `No route to host` | A router, or your own machine, cannot find it. Some firewalls also answer like this | [ping](/networking/tools/ping/) and [arp](/networking/tools/arp/) |
| `Network is unreachable` | Your own machine knows no way. Or a router on the way knows none, and has said so | [ip route](/networking/tools/ip/) here first. If it is fine, `ping` names the router: `From ADDRESS` |
| `Name or service not known` | DNS | [dig](/networking/tools/dig/) |
| It connects, and then nothing happens | Normal, if the server waits for you to speak | Say something |
| It connects and is closed at once | The server does not want **you**: an access list, too many connections | The server's log |

## What people get wrong

- **"The port is open, so the service works."** The kernel accepts connections even when the program behind it hangs. An open port proves that a program has started to listen at some point.
- **"Refused means that a firewall is blocking me."** Usually it is the opposite: you got all the way through. Most firewalls are silent.
- **"I test it from my laptop, so it works for the application."** The application runs on another machine, with other routes and other firewall rules. **Run the test where the application runs.** In the same container, if there is one.
- **"I'll check with telnet."** `telnet HOST PORT` did the same job for thirty years. It is no longer installed on macOS and on most Linux systems, and it has no time limit.

## Practise

<details class="check">
<summary>In <a href="/networking/foundations/the-lab/">the lab</a>, run <code>netlab.sh break firewall</code>. Test ports 80 and 443 of the web server. What is different, and what do you know from that?</summary>
<p>Port 80 succeeds, and port 443 times out. The machine is on, the route is fine in both directions, and the web server is running. Only one port is swallowed, and only a filter makes such a difference.</p>
</details>

<details class="check">
<summary>Run <code>netlab.sh fix</code> and then <code>netlab.sh break service-down</code>. How long does each test take now, and why?</summary>
<p>Both are refused after one round trip, about 25 ms. The machine is there and answers at once. No timeouts: that is how you recognise from far away that a program has stopped, and not a line.</p>
</details>

<details class="check">
<summary>With <code>nc</code> only, find out whether <code>files</code> can be reached on port 9000 from the web server in the data centre. Start a listener on <code>files</code> first.</summary>
<p>From <code>web</code>, <code>nc -zv -w 2 192.168.20.5 9000</code> fails: the data centre has no route to the private office network. From the laptop it works. A listener shows you such differences without any real service.</p>
</details>

## Check yourself

<details class="check">
<summary>A connection to port 5432 of a server is refused after 2 ms from your desk, and times out from the application's machine. What do you conclude?</summary>
<p>From your desk you reach the server, and no database is listening on this address. From the other machine, you do not even get that far: something swallows the packets. There are two faults, and you need to repair both.</p>
</details>

<details class="check">
<summary>Why is silence a slower answer than refusal, and what does this mean for the users of an application?</summary>
<p>A refusal comes back after one round trip. With silence, the machine keeps trying and gives up only after its time limit, often more than two minutes. The users see an application that hangs, and not an error message.</p>
</details>

<details class="check">
<summary><code>nc -zuv 192.0.2.53 53</code> says "succeeded", but no name can be looked up. How can that be?</summary>
<p>UDP has no opening of a connection. "Succeeded" only means that no complaint came back, and a firewall that swallows the packets does not complain. Use <code>dig @192.0.2.53</code>: it needs a real answer.</p>
</details>
