---
title: "NAT"
description: A hundred machines share one public address. See the small table that makes it work, why it lets answers in and strangers not, and why quiet connections die.
level: Beginner
time: 25 min
prereqs:
  - /networking/ip/routing/
next:
  - /networking/transport/ports-and-udp/
  - /networking/machines/firewalls/
---

## The problem

The office has a hundred machines and has been given one public address by its provider. There are about 3.7 billion usable IPv4 addresses, and there are far more devices than that. Nobody will give the office a hundred.

Inside, the machines use private addresses like 192.168.10.20. Millions of other homes and offices use the very same ones. A packet can leave the office with that source address, but no answer can ever come back to it. **How can a hundred machines with addresses that do not work share one that does?**

## Building the idea

### Step 1: Write another address on the envelope

The router at the edge has both: an inside address, and the public one, 203.0.113.2. So when a packet leaves, it **rewrites the source address** to its own. The answer then comes to the router. It writes the original address back in and passes the packet on.

This is **NAT**, network address translation. Linux calls this form *masquerade*, since the router puts its own mask on everybody.

### Step 2: Whose answer is it?

The laptop and the desk both talk to the same website. Both sets of answers arrive at 203.0.113.2. The router needs something in the packet that tells them apart. The address cannot be it, because it is the same for both.

But a TCP or UDP packet also carries **port numbers**. The laptop's program uses port 40000 on its side, say. The website sends its answers to port 40000. So the router can keep a note:

```text
inside                    outside            talking to
192.168.10.20 : 40000  =  port 40000    with 192.0.2.80 : 80
```

An answer for port 40000 belongs to the laptop. Now the desk happens to choose 40000 as well. The router sees that the port is taken, picks another one for the outside, and notes that:

```text
192.168.10.30 : 40000  =  port 62947    with 192.0.2.80 : 80
```

A ping has no ports. It carries an *identifier* instead, a number that the answer repeats, and the router uses it in the same way.

So what everybody calls NAT really translates addresses **and ports**. The table is the heart of it, and everything else on this page follows from the table.

### Step 3: Why nobody can come in

A packet arrives from the internet that is not an answer. There is no note for it. The router has no idea which of the hundred machines should get it. It ends there.

This is why NAT feels like a firewall. It is a side effect and not a protection that somebody designed. A real [firewall](/networking/machines/firewalls/) refuses because of a rule. NAT just does not know where to deliver.

### Step 4: Opening a door

Sometimes you want people to come in, for a server in the office. Then you write a permanent note by hand: *whatever arrives at port 2222 goes to 192.168.20.5, port 22*. This is **port forwarding**, or destination NAT.

Now the *destination* is rewritten on the way in, and the source on the way out. The machine behind it is on the internet, with everything that follows from that.

One detail costs people hours. On Linux, the router's firewall looks at the packet *after* the destination has been rewritten. So the firewall's rule has to name the inside address and port, and not the door. (A few other makers want the outside address in the rule. Palo Alto is one. Look it up for yours.) "See it for real" lets you walk into this.

### Step 5: The notes expire

The table lives in the router's memory. It cannot keep every note for ever. When a TCP connection is closed, the router sees the goodbye. But UDP has no goodbye, and a machine that is switched off does not say one either. So a note that nobody uses is deleted: UDP after half a minute to a few minutes, open TCP connections after a time between some minutes and some days. The lab's router, a plain Linux, keeps these times:

| A note for | is deleted after | The setting, read with `sysctl` |
| --- | --- | --- |
| an open TCP connection | 432,000 s of silence, five days | `net.netfilter.nf_conntrack_tcp_timeout_established` |
| a TCP connection after its goodbye (`TIME_WAIT`) | 120 s | `net.netfilter.nf_conntrack_tcp_timeout_time_wait` |
| a TCP connection after a reset (`CLOSE`) | 10 s | `net.netfilter.nf_conntrack_tcp_timeout_close` |
| UDP | 30 s | `net.netfilter.nf_conntrack_udp_timeout` |
| UDP with packets both ways for a while | 120 s | `net.netfilter.nf_conntrack_udp_timeout_stream` |
| a ping | 30 s | `net.netfilter.nf_conntrack_icmp_timeout` |

Home routers and the translators of cloud providers are much less patient with TCP than this. Some minutes are common.

Nobody is told. And here is a fault that puzzles people for weeks. A program keeps a database connection open overnight. In the morning it sends a query, and gets no answer. The connection looks fine on both sides. Only the note in the middle is gone.

The cure is a **keepalive**: a tiny message every minute or so that keeps the note fresh.

### Step 6: What it breaks

Some things do not survive translation:

- **Protocols that write addresses into their data.** FTP tells the other side "connect to me at 192.168.10.20". NAT changes the envelope and not the letter. Such protocols need a helper in the router that reads along.
- **Two people behind NAT who want to talk directly,** as in a call or a game. Neither can receive the first packet. The trick is that both send at the same time, so that both routers make a note. It is called hole punching, and it needs a third machine to introduce them.
- **Knowing who it was.** A server's log shows 203.0.113.2 for all hundred people. If you block that address, you block all of them.

Many providers now do NAT once more, for whole towns, because they too have run out of addresses. This is **carrier-grade NAT**. If your router's outside address begins with 100.64 to 100.127, you are behind one, and port forwarding on your own router will not help you.

The real solution is more addresses. That is [IPv6](/networking/ip/ipv6-addresses/), which gives each machine its own again.

## What people get wrong

- **"NAT is a firewall."** It stops strangers by accident. It does not stop anything that goes out, nor anything on the inside. And it does not stop a neighbour on the router's outside cable, who can send a packet straight to 192.168.10.20. Without a firewall, the router passes it on.
- **"IPv6 without NAT is unsafe."** Then every machine can be *addressed*. Whether it can be *reached* is decided by the firewall, where it belongs.
- **"One public address allows 65,535 connections."** Per destination. The note contains the other side too, so the same port can serve for a thousand different servers at once.
- **"The server sees my address."** It sees your router's. Websites that show "your IP address" show that one.
- **"I can reach our own server by its public address from inside."** Often not. Your packet goes to the router and comes back in, and many routers do not translate that properly. It works from outside and fails in the office.

## Try it yourself

{% include viz.html type="net-scene" group="nat" title="One address for everybody" %}

1. In the first story, stop when the desk's packet has reached gw. What would go wrong if its port were not changed?
2. In the second, find the difference between a stranger's packet and an answer.
3. In the third, who could have prevented the trouble, and how?

## See it for real

The router's table of notes can be read with the tool `conntrack`. First give it something to note. Open a connection from the laptop and one from the desk, each in its own terminal:

```text
laptop$ nc 192.0.2.80 80
desk$ nc 192.0.2.80 80
```

`nc` connects, and then waits for you to type. Type nothing. The web server hangs up on a silent visitor after a minute, so look at once, in a third terminal:

```text
gw$ conntrack -L -p tcp
conntrack v1.4.8 (conntrack-tools): 2 flow entries have been shown.
tcp      6 431998 ESTABLISHED src=192.168.10.30 dst=192.0.2.80 sport=35772 dport=80 src=192.0.2.80 dst=203.0.113.2 sport=80 dport=35772 [ASSURED] mark=0 use=1
tcp      6 431998 ESTABLISHED src=192.168.10.20 dst=192.0.2.80 sport=51006 dport=80 src=192.0.2.80 dst=203.0.113.2 sport=80 dport=51006 [ASSURED] mark=0 use=1
```

Each line has two halves. The first is how the packet looks inside: from 192.168.10.20 to 192.0.2.80. The second is what the answer will look like: from 192.0.2.80 to **203.0.113.2**. `431998` is the number of seconds until the note is deleted. `[ASSURED]` means that packets have gone both ways, so the router takes this for a real conversation. When the table is full, notes without that word are thrown away first.

Web sees one visitor with two connections:

```text
web$ ss -tn
State Recv-Q Send-Q Local Address:Port Peer Address:Port Process
ESTAB 0      0         192.0.2.80:80    203.0.113.2:51006
ESTAB 0      0         192.0.2.80:80    203.0.113.2:35772
```

### Two machines, one port

End both with Ctrl-C. Start them again from the same port on both machines: `-p 40000` sets the port on nc's own side. The laptop goes first.

```text
laptop$ nc -p 40000 192.0.2.80 80
desk$ nc -p 40000 192.0.2.80 80
```

```text
gw$ conntrack -L -p tcp --sport 40000
conntrack v1.4.8 (conntrack-tools): 2 flow entries have been shown.
tcp      6 431998 ESTABLISHED src=192.168.10.30 dst=192.0.2.80 sport=40000 dport=80 src=192.0.2.80 dst=203.0.113.2 sport=80 dport=62947 [ASSURED] mark=0 use=1
tcp      6 431997 ESTABLISHED src=192.168.10.20 dst=192.0.2.80 sport=40000 dport=80 src=192.0.2.80 dst=203.0.113.2 sport=80 dport=40000 [ASSURED] mark=0 use=1
```

The laptop came first and kept its port. For the desk, `sport=40000` inside has become `dport=62947` outside. Web sees the ports 62947 and 40000, and has no idea that two machines are behind them:

```text
web$ ss -tn
State Recv-Q Send-Q Local Address:Port Peer Address:Port Process
ESTAB 0      0         192.0.2.80:80    203.0.113.2:62947
ESTAB 0      0         192.0.2.80:80    203.0.113.2:40000
```

### A ping, and a question without an answer

Send one ping from the laptop to web (`ping -c 1 192.0.2.80`) and ask for the notes of ICMP:

```text
gw$ conntrack -L -p icmp
conntrack v1.4.8 (conntrack-tools): 1 flow entries have been shown.
icmp     1 29 src=192.168.10.20 dst=192.0.2.80 type=8 code=0 id=12439 src=192.0.2.80 dst=203.0.113.2 type=0 code=0 id=12439 mark=0 use=1
```

There are no ports. `id=12439` is the identifier that the ping program chose, and it does the job of a port.

Now a question that gets no answer: three bytes by UDP, to a port where no program listens.

```text
laptop$ echo hi | nc -u -w 1 192.0.2.80 7777
gw$ conntrack -L -p udp
conntrack v1.4.8 (conntrack-tools): 1 flow entries have been shown.
udp      17 29 src=192.168.10.20 dst=192.0.2.80 sport=49766 dport=7777 [UNREPLIED] src=192.0.2.80 dst=203.0.113.2 sport=7777 dport=49766 mark=0 use=1
```

`[UNREPLIED]` means: a packet went out, and nothing has come back for it. **It is the most useful word in this output.** When a connection fails, read the notes of a router in the middle. `[UNREPLIED]` says that the question passed this router and the answer did not. So the fault is further out, or on the way back.

If the question got no answer and there is no note at all, *two* possibilities are left: the question never came this far, or **this router has thrown it away itself**. (After `Connection refused` there is no note either. The refusal is an answer, and the router deletes the note when it passes.) Linux writes a note only when it lets a packet go. Two commands tell the two apart. `tcpdump` on the card where the question should come in shows whether it arrived, and `sudo dmesg | grep gw-drop | tail` whether the lab's firewall refused it. You will meet this case [below](#open-a-door).

Web did send something back here: the letter "port unreachable" from the [ICMP page](/networking/ip/icmp/). An error letter is passed on to the laptop, but it does not count as the answer.

### The rule, and the lab without it

The rule that does all this is a single line:

```text
gw$ nft list table ip nat
table ip nat {
	chain postrouting {
		type nat hook postrouting priority srcnat; policy accept;
		ip saddr 192.168.0.0/16 oifname "eth2" masquerade
	}
}
```

In words: whatever comes from 192.168.0.0/16 and leaves through eth2, put your own address on it.

Now take it away with `sudo ./netlab.sh break no-nat`. The page does not arrive any more:

```text
laptop$ curl -sS -m 3 -o /dev/null -w "%{http_code}\n" http://192.0.2.80/
curl: (28) Connection timed out after 3004 milliseconds
000
```

Do not touch anything yet. First ask what works and what does not:

```text
$ sudo ./netlab.sh check
From the laptop:
  works        the office router answers (192.168.10.1)
  works        the file server answers (192.168.20.5)
  works        the file server's SSH port is open
  works        the name web.harbor.example gives 192.0.2.80
  works        a name that no cache knows is answered
  NOT WORKING  the provider's name server answers the laptop directly
  NOT WORKING  the web server answers ping, IPv4
  works        the web server answers ping, IPv6
  NOT WORKING  a full-size packet of 1500 bytes gets through
  NOT WORKING  none of 100 packets is lost
  NOT WORKING  the page arrives by HTTP
  NOT WORKING  the page arrives by HTTPS, IPv4
  works        the page arrives by HTTPS, IPv6
  NOT WORKING  20 MB arrive in under 8 seconds
From other machines:
  works        the desk gets the page by HTTPS
  NOT WORKING  the file server reaches the web server
  works        the web server reaches the office's public address
  works        no address is in use twice
8 of 18 tests fail.
```

Read the pattern. Everything inside the office works. Outside, everything fails by IPv4 and works by IPv6, where nothing is translated. (The desk's page arrives too, so it must have come by IPv6.) The suspect is something that only IPv4 packets to the outside need. Watch the router's outside card while the laptop tries:

```text
gw$ tcpdump -t -n -i eth2 -c 3 tcp port 80
IP 192.168.10.20.54834 > 192.0.2.80.80: Flags [S], seq 2582982725, win 64240, options [mss 1460,sackOK,TS val 115229422 ecr 0,nop,wscale 7], length 0
IP 192.168.10.20.54834 > 192.0.2.80.80: Flags [S], seq 2582982725, win 64240, options [mss 1460,sackOK,TS val 115230469 ecr 0,nop,wscale 7], length 0
IP 192.168.10.20.54834 > 192.0.2.80.80: Flags [S], seq 2582982725, win 64240, options [mss 1460,sackOK,TS val 115231493 ecr 0,nop,wscale 7], length 0
laptop$ curl -sS -m 3 -o /dev/null http://192.0.2.80/
curl: (28) Connection timed out after 3003 milliseconds
```

The source is 192.168.10.20, on the outside card. A private address has left the office. The router's notes say the same:

```text
gw$ conntrack -L -p tcp --dport 80
conntrack v1.4.8 (conntrack-tools): 1 flow entries have been shown.
tcp      6 116 SYN_SENT src=192.168.10.20 dst=192.0.2.80 sport=54834 dport=80 [UNREPLIED] src=192.0.2.80 dst=192.168.10.20 sport=80 dport=54834 mark=0 use=1
```

Compare the second half with the healthy lines above. The answer is expected for 192.168.10.20, and not for 203.0.113.2: nothing is translated. And `[UNREPLIED]`: nothing comes back. In the lab, the question even arrives:

```text
web$ tcpdump -t -n -i eth0 -c 3 'tcp port 80 or icmp'
IP 192.168.10.20.59076 > 192.0.2.80.80: Flags [S], seq 2372456789, win 64240, options [mss 1460,sackOK,TS val 2543491191 ecr 0,nop,wscale 7], length 0
IP 192.0.2.80.80 > 192.168.10.20.59076: Flags [S.], seq 2274718263, ack 2372456790, win 65160, options [mss 1460,sackOK,TS val 1803707929 ecr 2543491191,nop,wscale 7], length 0
IP 192.0.2.1 > 192.0.2.80: ICMP net 192.168.10.20 unreachable, length 68
laptop$ curl -sS -m 3 -o /dev/null http://192.0.2.80/
curl: (28) Connection timed out after 3003 milliseconds
```

Web answers 192.168.10.20, and its own router tells it that there is no such network. Nobody on the internet has a route to a private address. Many real providers are stricter than the lab's: they drop a packet with a private source at their first router, and the server never sees it.

The repair is the line from the listing above. The chain is still there, and it is empty:

```text
gw$ nft list table ip nat
table ip nat {
	chain postrouting {
		type nat hook postrouting priority srcnat; policy accept;
	}
}
gw$ nft add rule ip nat postrouting ip saddr 192.168.0.0/16 oifname eth2 masquerade
laptop$ curl -sS -m 3 -o /dev/null -w "%{http_code}\n" http://192.0.2.80/
200
```

`sudo ./netlab.sh check` now ends with:

```text
All 18 tests pass, so the fault is repaired. It was:
The office router stopped translating addresses, so replies have nowhere to go.
```

A rule that you add by hand is in the kernel's memory, and it is gone after a restart. On a real router it also goes into the file that is read at start. On Ubuntu and Debian that is `/etc/nftables.conf`, read by the service `nftables`, which is switched off until you say `systemctl enable nftables`.

### Open a door

Web wants to reach the SSH server on the file server. From outside only the router's address exists, so the door will be port 2222 on 203.0.113.2. Before:

```text
web$ nc -v -w 2 203.0.113.2 2222 </dev/null 2>&1 | head -2
nc: connect to 203.0.113.2 port 2222 (tcp) failed: Connection refused
```

`Connection refused`: the packet is for the router itself, and no program there listens on port 2222. Two commands translate it. The first makes a chain for packets that come in, before the router decides where they go. The second is the permanent note:

```text
gw$ nft add chain ip nat prerouting '{ type nat hook prerouting priority dstnat; }'
gw$ nft add rule ip nat prerouting iifname eth2 tcp dport 2222 dnat to 192.168.20.5:22
web$ nc -v -w 2 203.0.113.2 2222 </dev/null 2>&1 | head -2
nc: connect to 203.0.113.2 port 2222 (tcp) timed out: Operation now in progress
```

Refused has become silence. So something happens to the packet now, and it is not enough. The router's firewall writes what it drops into the kernel's log of your own computer:

```text
$ sudo dmesg | grep gw-drop | tail -n 1
[ 4764.388258] gw-drop: IN=eth2 OUT=eth1 MAC=02:00:00:00:71:02:02:00:00:00:71:01:08:00 SRC=192.0.2.80 DST=192.168.20.5 LEN=60 TOS=0x00 PREC=0x00 TTL=61 ID=16738 DF PROTO=TCP SPT=32992 DPT=22 WINDOW=64240 RES=0x00 SYN URGP=0
```

Read `DST=192.168.20.5` and `DPT=22`. The packet was translated, and then the firewall of the same router dropped it, because it lets nothing in from outside. Its rule must name the inside address and port, as Step 4 said. The third command:

```text
gw$ nft insert rule inet filter forward iifname eth2 ip daddr 192.168.20.5 tcp dport 22 accept
web$ nc -w 2 203.0.113.2 2222 </dev/null | head -1
SSH-2.0-OpenSSH_9.6p1 Ubuntu-3ubuntu13.20
gw$ conntrack -L -p tcp --dport 2222
conntrack v1.4.8 (conntrack-tools): 1 flow entries have been shown.
tcp      6 9 CLOSE src=192.0.2.80 dst=203.0.113.2 sport=46370 dport=2222 src=192.168.20.5 dst=192.0.2.80 sport=22 dport=46370 [ASSURED] mark=0 use=1
```

This time the outside is in the first half: `dst=203.0.113.2 dport=2222` has become `src=192.168.20.5 sport=22` in the answer. The file server is on the internet now, for everybody who finds port 2222.

### The door from inside

Try the same door from the laptop:

```text
laptop$ nc -v -w 2 203.0.113.2 2222 </dev/null 2>&1 | head -2
nc: connect to 203.0.113.2 port 2222 (tcp) failed: Connection refused
```

The rule says `iifname eth2`: only packets that come in at the outside card. The laptop's packet comes in at eth0. Add a rule that names the address and not the card:

```text
gw$ nft add rule ip nat prerouting ip daddr 203.0.113.2 tcp dport 2222 dnat to 192.168.20.5:22
laptop$ nc -w 2 203.0.113.2 2222 </dev/null 2>&1 | head -1
SSH-2.0-OpenSSH_9.6p1 Ubuntu-3ubuntu13.20
gw$ conntrack -L -p tcp --dport 2222
conntrack v1.4.8 (conntrack-tools): 2 flow entries have been shown.
tcp      6 5 CLOSE src=192.0.2.80 dst=203.0.113.2 sport=46370 dport=2222 src=192.168.20.5 dst=192.0.2.80 sport=22 dport=46370 [ASSURED] mark=0 use=1
tcp      6 119 TIME_WAIT src=192.168.10.20 dst=203.0.113.2 sport=38400 dport=2222 src=192.168.20.5 dst=192.168.10.20 sport=22 dport=38400 [ASSURED] mark=0 use=1
```

The second line is the laptop's visit. Only the destination was rewritten. The file server sees 192.168.10.20, the laptop's real address, and sends its answer through the router, because the laptop is in another network. That is luck. With a server on the laptop's own cable it goes wrong.

Open a shell on the desk with `sudo ./netlab.sh shell desk`, and start a tiny server there that gives every visitor one line:

```text
desk$ while true; do echo "this is the desk" | nc -l 8000 -q 0; done
```

Give it a door as before. From outside it works:

```text
gw$ nft add rule ip nat prerouting ip daddr 203.0.113.2 tcp dport 8000 dnat to 192.168.10.30:8000
gw$ nft insert rule inet filter forward iifname eth2 ip daddr 192.168.10.30 tcp dport 8000 accept
web$ nc -w 2 203.0.113.2 8000 </dev/null
this is the desk
```

From the laptop it does not. The laptop's own capture shows why:

```text
laptop$ tcpdump -t -n -i eth0 -c 6 tcp port 8000
IP 192.168.10.20.39894 > 203.0.113.2.8000: Flags [S], seq 332631957, win 64240, options [mss 1460,sackOK,TS val 1218741803 ecr 0,nop,wscale 7], length 0
IP 192.168.10.30.8000 > 192.168.10.20.39894: Flags [S.], seq 3694561680, ack 332631958, win 65160, options [mss 1460,sackOK,TS val 1490374060 ecr 1218741803,nop,wscale 7], length 0
IP 192.168.10.20.39894 > 192.168.10.30.8000: Flags [R], seq 332631958, win 0, length 0
IP 192.168.10.20.39894 > 203.0.113.2.8000: Flags [S], seq 332631957, win 64240, options [mss 1460,sackOK,TS val 1218742856 ecr 0,nop,wscale 7], length 0
IP 192.168.10.30.8000 > 192.168.10.20.39894: Flags [S.], seq 3710969984, ack 332631958, win 65160, options [mss 1460,sackOK,TS val 1490375110 ecr 1218742856,nop,wscale 7], length 0
IP 192.168.10.20.39894 > 192.168.10.30.8000: Flags [R], seq 332631958, win 0, length 0
laptop$ nc -v -w 2 203.0.113.2 8000 </dev/null
nc: connect to 203.0.113.2 port 8000 (tcp) timed out: Operation now in progress
```

Line 1: the laptop asks 203.0.113.2. Line 2: the answer comes from 192.168.10.30. The router rewrote the destination, and the desk answered the laptop directly, over the cable that they share. Line 3: the laptop never asked 192.168.10.30 anything, and resets (`[R]`). The other three lines are the second try. **It works from outside and fails from inside:** this is the best-known fault of port forwarding.

The cure is called **hairpin NAT**. For these packets the router also rewrites the source, to its own inside address. Then the desk answers the router, and the router can translate back:

```text
gw$ nft add rule ip nat postrouting ip saddr 192.168.10.0/24 ip daddr 192.168.10.30 tcp dport 8000 masquerade
laptop$ nc -w 2 203.0.113.2 8000 </dev/null
this is the desk
gw$ conntrack -L -p tcp --dport 8000
conntrack v1.4.8 (conntrack-tools): 3 flow entries have been shown.
tcp      6 116 SYN_SENT src=192.168.10.20 dst=203.0.113.2 sport=39894 dport=8000 [UNREPLIED] src=192.168.10.30 dst=192.168.10.20 sport=8000 dport=39894 mark=0 use=1
tcp      6 114 TIME_WAIT src=192.0.2.80 dst=203.0.113.2 sport=41232 dport=8000 src=192.168.10.30 dst=192.0.2.80 sport=8000 dport=41232 [ASSURED] mark=0 use=1
tcp      6 119 TIME_WAIT src=192.168.10.20 dst=203.0.113.2 sport=39800 dport=8000 src=192.168.10.30 dst=192.168.10.1 sport=8000 dport=39800 [ASSURED] mark=0 use=1
```

Read the last line. Asked: 192.168.10.20 to 203.0.113.2. Answer expected: from 192.168.10.30 to 192.168.10.1. Both addresses were rewritten. The first line is the failed try from before, with `[UNREPLIED]`: the desk's answer never came past the router.

The price: the desk now sees every visitor from inside as 192.168.10.1. Many offices do without hairpin, and give the server a name that leads to its inside address when somebody inside asks.

Stop the tiny server with Ctrl-C. `sudo ./netlab.sh fix` takes the doors out again.

### A note that expires

Step 5 said that nobody is told. Watch it happen. Five days is long to wait, so shorten the router's memory for open connections to 20 seconds:

```text
gw$ sysctl -w net.netfilter.nf_conntrack_tcp_timeout_established=20
net.netfilter.nf_conntrack_tcp_timeout_established = 20
```

On web, start a server that says something after 30 seconds of silence. On the laptop, a visitor that says something after 45. In two more terminals, a capture on each side: `tcpdump -n -i eth0 tcp port 9000` on the laptop and `tcpdump -n -i eth2 tcp port 9000` on gw.

```text
web$ (sleep 30; echo late news) | nc -l 9000
laptop$ (sleep 45; echo hello) | nc -v 192.0.2.80 9000
Connection to 192.0.2.80 9000 port [tcp/*] succeeded!
```

Three seconds later the note has 17 seconds left. Half a minute later it is gone:

```text
gw$ conntrack -L -p tcp --dport 9000
conntrack v1.4.8 (conntrack-tools): 1 flow entries have been shown.
tcp      6 17 ESTABLISHED src=192.168.10.20 dst=192.0.2.80 sport=52902 dport=9000 src=192.0.2.80 dst=203.0.113.2 sport=9000 dport=52902 [ASSURED] mark=0 use=1
gw$ conntrack -L -p tcp --dport 9000
conntrack v1.4.8 (conntrack-tools): 0 flow entries have been shown.
```

Now the two ends disagree. Web has no connection any more, and the laptop has one that looks healthy:

```text
web$ ss -tn
State Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
laptop$ ss -tn
State Recv-Q Send-Q Local Address:Port  Peer Address:PortProcess
ESTAB 0      0      192.168.10.20:52902   192.0.2.80:9000
```

The capture on the router's outside card tells what happened:

```text
gw$ tcpdump -n -i eth2 tcp port 9000
06:26:21.604190 IP 203.0.113.2.52902 > 192.0.2.80.9000: Flags [S], seq 4231226631, win 64240, options [mss 1460,sackOK,TS val 4120767535 ecr 0,nop,wscale 7], length 0
06:26:21.649714 IP 192.0.2.80.9000 > 203.0.113.2.52902: Flags [S.], seq 4014328072, ack 4231226632, win 65160, options [mss 1460,sackOK,TS val 3248032384 ecr 4120767535,nop,wscale 7], length 0
06:26:21.658012 IP 203.0.113.2.52902 > 192.0.2.80.9000: Flags [.], ack 1, win 502, options [nop,nop,TS val 4120767607 ecr 3248032384], length 0
06:26:49.532898 IP 192.0.2.80.9000 > 203.0.113.2.52902: Flags [P.], seq 1:11, ack 1, win 510, options [nop,nop,TS val 3248060266 ecr 4120767607], length 10
06:26:49.539406 IP 203.0.113.2.52902 > 192.0.2.80.9000: Flags [R], seq 4231226632, win 0, length 0
06:27:06.545640 IP 203.0.113.2.52902 > 192.0.2.80.9000: Flags [P.], seq 1:7, ack 1, win 502, options [nop,nop,TS val 4120812496 ecr 3248032384], length 6
06:27:06.567265 IP 192.0.2.80.9000 > 203.0.113.2.52902: Flags [R], seq 4014328073, win 0, length 0
```

The first three lines are the greeting, at 06:26:21. At 06:26:49 web sends its 10 bytes. The router has no note for them, takes them for a stranger's packet to itself, and answers with a reset (`[R]`). That ends the connection on web. The laptop is told nothing:

```text
laptop$ tcpdump -n -i eth0 tcp port 9000
06:26:21.587677 IP 192.168.10.20.52902 > 192.0.2.80.9000: Flags [S], seq 4231226631, win 64240, options [mss 1460,sackOK,TS val 4120767535 ecr 0,nop,wscale 7], length 0
06:26:21.650627 IP 192.0.2.80.9000 > 192.168.10.20.52902: Flags [S.], seq 4014328072, ack 4231226632, win 65160, options [mss 1460,sackOK,TS val 3248032384 ecr 4120767535,nop,wscale 7], length 0
06:26:21.654591 IP 192.168.10.20.52902 > 192.0.2.80.9000: Flags [.], ack 1, win 502, options [nop,nop,TS val 4120767607 ecr 3248032384], length 0
06:27:06.542423 IP 192.168.10.20.52902 > 192.0.2.80.9000: Flags [P.], seq 1:7, ack 1, win 502, options [nop,nop,TS val 4120812496 ecr 3248032384], length 6
06:27:06.567873 IP 192.0.2.80.9000 > 192.168.10.20.52902: Flags [R], seq 4014328073, win 0, length 0
```

Nothing at 06:26:49. The late news never arrived. At 06:27:06 the laptop sends its 6 bytes into a connection that it believes in, and web, which has forgotten it, resets. `nc` then ends without a word. A real program reports `Connection reset by peer`, hours after the cause.

If the laptop is the first to speak after the silence, this router is kind. It makes a new note from the packet, with the same port, and nobody notices:

```text
laptop$ (sleep 40; printf 'GET / HTTP/1.0\r\n\r\n') | nc 192.0.2.80 80 | head -n 1
HTTP/1.1 200 OK
```

Do not count on that. It is a setting of Linux (`nf_conntrack_tcp_loose`), and many routers and firewalls drop such a packet, or reset it. Set the time back:

```text
gw$ sysctl -w net.netfilter.nf_conntrack_tcp_timeout_established=432000
net.netfilter.nf_conntrack_tcp_timeout_established = 432000
```

The cure is the keepalive from Step 5. Linux has one built in, with times that help nobody here:

```text
laptop$ sysctl net.ipv4.tcp_keepalive_time net.ipv4.tcp_keepalive_intvl net.ipv4.tcp_keepalive_probes
net.ipv4.tcp_keepalive_time = 7200
net.ipv4.tcp_keepalive_intvl = 75
net.ipv4.tcp_keepalive_probes = 9
```

The first keepalive would go out after 7,200 seconds of silence, two hours, and only for programs that ask for keepalives at all. So set a shorter time where the connection is made. For SSH that is `ssh -o ServerAliveInterval=60`. Database drivers and message queues have a setting of their own. For every program that asks for keepalives, it is `sysctl -w net.ipv4.tcp_keepalive_time=60`.

### Two networks with the same addresses

Two companies join, or a customer's network is connected to yours. On the first day somebody finds out that both have chosen 10.0.0.0/16, as so many do. The lab has these two:

```text
$ sudo ./netlab.sh extra firms
Firm A: files-a (10.0.0.10) behind gw-a (10.0.0.1).
Firm B: desk-b (10.0.0.77) and files-b (10.0.0.10) behind gw-b (10.0.0.1).
A line joins the two routers: 172.31.0.1 is gw-a, 172.31.0.2 is gw-b.
Try: run desk-b curl http://10.0.0.10/
```

```text
          firm A: 10.0.0.0/16                 firm B: 10.0.0.0/16
 files-a -------- gw-a ---- 172.31.0.x ---- gw-b ----+---- desk-b
 10.0.0.10    10.0.0.1  .1              .2  10.0.0.1 |     10.0.0.77
                                                     +---- files-b
                                                           10.0.0.10
```

desk-b wants firm A's price list. It lies on the web server at 10.0.0.10:

```text
desk-b$ curl -sS -m 3 http://10.0.0.10/
price list of firm B
desk-b$ ip route get 10.0.0.10
10.0.0.10 dev eth0 src 10.0.0.77 uid 0
    cache
```

It gets a price list, and the wrong one. The question never left the building. For desk-b, 10.0.0.10 is a machine on its own cable, so it does not even ask the router.

**More routes do not help.** Suppose that you force this one address over the line:

```text
desk-b$ ip route add 10.0.0.10/32 via 10.0.0.1
gw-b$ ip route add 10.0.0.10/32 via 172.31.0.1
desk-b$ curl -sS -m 3 http://10.0.0.10/
curl: (28) Connection timed out after 3002 milliseconds
```

Now nobody in firm B who does this reaches their own file server any more. And it does not even work. This is what files-a sees:

```text
files-a$ tcpdump -t -n -i eth0
IP 10.0.0.77.57860 > 10.0.0.10.80: Flags [S], seq 466462309, win 64240, options [mss 1460,sackOK,TS val 3629100467 ecr 0,nop,wscale 7], length 0
ARP, Request who-has 10.0.0.77 tell 10.0.0.10, length 28
ARP, Request who-has 10.0.0.77 tell 10.0.0.10, length 28
```

The question has arrived. files-a wants to answer 10.0.0.77, and for files-a this is a neighbour, too. So it shouts for it on its own cable, where nobody has that address. **Both sides have the same problem: each takes the other for a neighbour.** Take the two routes out again:

```text
gw-b$ ip route del 10.0.0.10/32
desk-b$ ip route del 10.0.0.10/32
```

**The repair for this week.** Neither side may ever see an address of the other. So each address gets a new name on the way, and that is what NAT does. It takes two halves. First, firm A opens a door on its side of the line, as in "Open a door":

```text
gw-a$ nft add table ip nat
gw-a$ nft add chain ip nat pre '{ type nat hook prerouting priority dstnat; }'
gw-a$ nft 'add rule ip nat pre iifname "line" tcp dport 80 dnat to 10.0.0.10'
desk-b$ curl -sS -m 3 http://172.31.0.1/
curl: (28) Connection timed out after 3003 milliseconds
```

That is only half. desk-b can name the server now, as 172.31.0.1. But files-a still sees a visitor called 10.0.0.77, and shouts for it on its own cable. So firm B hides its senders, as every office does towards the internet:

```text
gw-b$ nft add table ip nat
gw-b$ nft add chain ip nat post '{ type nat hook postrouting priority srcnat; }'
gw-b$ nft 'add rule ip nat post oifname "line" masquerade'
desk-b$ curl -sS -m 3 http://172.31.0.1/
price list of firm A
desk-b$ curl -sS -m 3 http://10.0.0.10/
price list of firm B
```

Both price lists, each under an address of its own. The notes of the two routers show the two halves:

```text
gw-b$ conntrack -L -p tcp --dport 80
tcp      6 119 TIME_WAIT src=10.0.0.77 dst=172.31.0.1 sport=36716 dport=80 src=172.31.0.1 dst=172.31.0.2 sport=80 dport=36716 [ASSURED] mark=0 use=1
gw-a$ conntrack -L -p tcp --dport 80
tcp      6 119 TIME_WAIT src=172.31.0.2 dst=172.31.0.1 sport=36716 dport=80 src=10.0.0.10 dst=172.31.0.2 sport=80 dport=36716 [ASSURED] mark=0 use=1
```

(gw-a's list also has the two failed tries, with `[UNREPLIED]`. They are left out here.) gw-b has changed the sender, and gw-a has changed the destination. On the line between them, no packet carries a 10.0 address at all.

**All machines at once.** One door for each server is tedious if there are fifty of them. nftables can also translate a whole range, one address to one address. Firm A is given a second name for the use of firm B, 10.101.0.0/16, which neither of them has:

```text
gw-a$ nft flush chain ip nat pre
gw-a$ nft 'add rule ip nat pre iifname "line" dnat ip prefix to ip daddr map { 10.101.0.0/16 : 10.0.0.0/16 }'
gw-b$ ip route add 10.101.0.0/16 via 172.31.0.1
desk-b$ curl -sS -m 3 http://10.101.0.10/
price list of firm A
```

Read the rule from its end. `{ 10.101.0.0/16 : 10.0.0.0/16 }` is a small table: "what was sent to this range, belongs in that one". `to ip daddr map` looks the destination of the packet up in it. And `ip prefix` says that only the front half, the prefix, is exchanged. The second half stays: 10.101.0.10 is 10.0.0.10 over there, 10.101.7.33 would be 10.0.7.33.

**The other direction.** So far only firm B can begin a connection. If machines of firm A must reach firm B as well, everything is needed a second time, mirrored: a name for firm B's range, a route to it, and the hiding of the senders. Let the second spare range be 10.102.0.0/16:

```text
gw-b$ nft add chain ip nat pre '{ type nat hook prerouting priority dstnat; }'
gw-b$ nft 'add rule ip nat pre iifname "line" dnat ip prefix to ip daddr map { 10.102.0.0/16 : 10.0.0.0/16 }'
gw-a$ ip route add 10.102.0.0/16 via 172.31.0.2
files-a$ curl -sS -m 3 http://10.102.0.10/
curl: (28) Connection timed out after 3002 milliseconds
gw-a$ nft add chain ip nat post '{ type nat hook postrouting priority srcnat; }'
gw-a$ nft 'add rule ip nat post oifname "line" masquerade'
files-a$ curl -sS -m 3 http://10.102.0.10/
price list of firm B
```

Without the last rule, it is the old story: the machine in firm B sees a visitor from 10.0.0.10, takes it for a neighbour, and shouts for it on its own cable.

With `masquerade`, everybody from the other firm looks like one single machine. If you must be able to tell them apart (cameras, recorders, a log), exchange only the prefix of the sender as well. This line on gw-b stands *in place of* its `masquerade`, so empty the chain first:

```text
gw-b$ nft flush chain ip nat post
gw-b$ nft 'add rule ip nat post oifname "line" snat ip prefix to ip saddr map { 10.0.0.0/16 : 10.102.0.0/16 }'
desk-b$ curl -sS -m 3 http://10.101.0.10/
price list of firm A
files-a$ tcpdump -t -n -i eth0 'tcp[tcpflags] & tcp-syn != 0'
IP 10.102.0.77.48336 > 10.0.0.10.80: Flags [S], seq 2168337225, win 64240, length 0
IP 10.0.0.10.80 > 10.102.0.77.48336: Flags [S.], seq 2891760061, ack 2168337226, win 65160, length 0
```

files-a sees `10.102.0.77`: firm B, and there desk-b with its .77. (gw-a needs the route to 10.102.0.0/16 for this, which you have already typed.)

**What this costs.** Every address now has two names, and people must know which of them to use where. A name in DNS gives the inside address, so firm B needs answers of its own for firm A's names: in firm B, `files.firm-a.example` must be 10.101.0.10. Don't skip this and tell people the number. A page with `https://` checks [the name](/networking/services/certificates/), and with a number in the address bar the browser refuses it. Logs on files-a show 172.31.0.2 for everybody in firm B. Programs that write addresses into their data break, as in Step 6. So this is a bridge for some weeks or months. The cure is that one of the two moves to other addresses, network by network. The smaller one is the cheaper one to move, and [DHCP](/networking/services/dhcp/) does most of the work.

And if you plan a network today: do not take 10.0.0.0/16 or 192.168.1.0/24, which everybody takes. A block from the middle, such as 10.83.0.0/16, costs nothing and saves you all this.

`sudo ./netlab.sh fix` takes the two firms away again.

## Build it by hand

You will build a translating router that shares one address, lets answers in, turns strangers away and forgets. It is about 45 lines without the tests.

### Build 1: What gets rewritten

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Packet:
    src: str
    sport: int
    dst: str
    dport: int

    def __str__(self) -> str:
        return f"{self.src}:{self.sport} > {self.dst}:{self.dport}"
```

`@dataclass(frozen=True)` writes the usual methods of the class for you, and forbids changes to a packet after it is made. Such an object can be a key in a dictionary, which the table needs. Four numbers are enough to describe a conversation. They have a name: with the protocol, they are the *five-tuple*.

### Build 2: The table

```python
class Nat:
    def __init__(self, public: str, lifetime: int = 120) -> None:
        self.public, self.lifetime = public, lifetime
        self.out: dict[Packet, int] = {}                         # what went out -> the port we used
        self.back: dict[tuple[int, str, int], Packet] = {}       # (our port, who, their port) -> original
        self.seen: dict[Packet, int] = {}                        # when it was last used
        self.forward: dict[int, tuple[str, int]] = {}            # doors opened on purpose
        self.next_port = 1024
```

Two dictionaries for the two directions. `back` is the important one. It answers the question "whose is this?".

### Build 3: On the way out

A method for `Nat`. It goes below `__init__`, indented in the same way.

```python
    def outbound(self, p: Packet, now: int = 0) -> Packet:
        if p not in self.out:
            port = p.sport                                       # keep the port if it is free
            while (port, p.dst, p.dport) in self.back:
                port, self.next_port = self.next_port, self.next_port + 1
            self.out[p] = port
            self.back[port, p.dst, p.dport] = p
        self.seen[p] = now
        return Packet(self.public, self.out[p], p.dst, p.dport)
```

The key contains the other side as well. So two machines may use port 40000 outside at the same time, as long as they talk to different servers.

### Build 4: On the way in

The second method of `Nat`, below `outbound`.

```python
    def inbound(self, p: Packet, now: int = 0) -> Packet | None:
        original = self.back.get((p.dport, p.src, p.sport))
        if original and now - self.seen[original] <= self.lifetime:
            self.seen[original] = now
            return Packet(p.src, p.sport, original.src, original.sport)
        if p.dport in self.forward:
            answer = Packet(*self.forward[p.dport], p.src, p.sport)  # what the server will send back
            self.out[answer], self.seen[answer] = p.dport, now       # it has to leave by the same door
            self.back[p.dport, p.src, p.sport] = answer
            return Packet(p.src, p.sport, answer.src, answer.sport)
        return None                                              # nobody asked for this
```

There are three cases: an answer, a door that is open, and nobody. A visitor at the door gets a note too. Without it, the answer of a server behind door 2222 would go out from port 22, and the visitor never asked port 22 anything. There is no rule in here that says "refuse strangers". It is what is left over.

### Build 5: Use it

```python
nat = Nat("203.0.113.2")
laptop = Packet("192.168.10.20", 40000, "192.0.2.80", 80)
desk = Packet("192.168.10.30", 40000, "192.0.2.80", 80)

print("going out")
for p in (laptop, desk):
    print(f"  {p}   becomes   {nat.outbound(p)}")

print("the answers")
for port in (40000, 1024):
    answer = Packet("192.0.2.80", 80, "203.0.113.2", port)
    print(f"  {answer}   becomes   {nat.inbound(answer)}")

print("a stranger knocks")
knock = Packet("198.51.100.66", 5555, "203.0.113.2", 22)
print(f"  {knock}   becomes   {nat.inbound(knock)}")
nat.forward[22] = ("192.168.20.5", 22)
print(f"  with a forwarded port: {nat.inbound(knock)}")

print("silence for five minutes, then the server speaks")
late = Packet("192.0.2.80", 80, "203.0.113.2", 40000)
print(f"  after 60 s:  {nat.inbound(late, now=60)}")
print(f"  after 360 s: {nat.inbound(late, now=360)}")

crowd = Nat("203.0.113.2")
ports = {crowd.outbound(Packet(f"10.0.{i // 250}.{i % 250 + 1}", 40000, "192.0.2.80", 443)).sport for i in range(5000)}
print(f"5,000 machines, all from port 40000, to one server: {len(ports)} different ports used")
```

Put the five pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 5 inside `if __name__ == "__main__":`.

### Check it

```text
going out
  192.168.10.20:40000 > 192.0.2.80:80   becomes   203.0.113.2:40000 > 192.0.2.80:80
  192.168.10.30:40000 > 192.0.2.80:80   becomes   203.0.113.2:1024 > 192.0.2.80:80
the answers
  192.0.2.80:80 > 203.0.113.2:40000   becomes   192.0.2.80:80 > 192.168.10.20:40000
  192.0.2.80:80 > 203.0.113.2:1024   becomes   192.0.2.80:80 > 192.168.10.30:40000
a stranger knocks
  198.51.100.66:5555 > 203.0.113.2:22   becomes   None
  with a forwarded port: 198.51.100.66:5555 > 192.168.20.5:22
silence for five minutes, then the server speaks
  after 60 s:  192.0.2.80:80 > 192.168.10.20:40000
  after 360 s: None
5,000 machines, all from port 40000, to one server: 5000 different ports used
```

- The desk's port has changed, and its answer still finds it.
- After 360 seconds of silence the same packet that was welcome before is turned away.
- **Break it on purpose:** remove the `while` loop, so that every connection keeps its port. The desk's packet then goes out from port 40000 like the laptop's, and the answer at port 40000 goes to the desk, because its note has overwritten the laptop's. The answer at port 1024 becomes `None`, since nobody uses that port now.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. When does it run out? Let the ports go from 1024 to 65535 only, and send 70,000 connections to one server, and then to two. (To one server, 5,488 are refused: there are 64,512 ports. To two servers, none is refused, because each server has its own 64,512. Count the ports for each server separately, or the second server runs out for no reason.)
2. Add *hairpin*: the laptop talks to the public address, port 8000, which is a door to the desk on its own cable. What has to be rewritten so that it works? (Both addresses. `192.168.10.20:50000 > 203.0.113.2:8000` must arrive at the desk as `192.168.10.1:50000 > 192.168.10.30:8000`, so that the desk answers the router. The laptop then receives `203.0.113.2:8000 > 192.168.10.20:50000`, an answer from the address that it asked.)
3. Write the hole-punching trick: two `Nat` objects, a machine behind each, and a third that tells each of them the other's outside port. (The first packet arrives as `None` and leaves a note on its way out. The packet from the other side gets in through that note, and from then on both directions work. Then give both routers a new outside port for every destination: all three packets arrive as `None`. The port that the helper saw is not the port that the other side must aim at. Calls through such routers need a relay.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
class Limited(Nat):
    """1. Outside ports from 1024 to 65535 only, counted for each server."""

    def __init__(self, public: str) -> None:
        super().__init__(public)
        self.next: dict[tuple[str, int], int] = {}

    def outbound(self, p: Packet, now: int = 0) -> Packet | None:
        if p not in self.out:
            server = (p.dst, p.dport)
            port = p.sport
            while (port, *server) in self.back:
                port = self.next.get(server, 1024)
                if port > 65535:
                    return None                  # every port is in use
                self.next[server] = port + 1
            self.out[p] = port
            self.back[port, *server] = p
        self.seen[p] = now
        return Packet(self.public, self.out[p], p.dst, p.dport)


def refused(servers: list[str], count: int = 70_000) -> int:
    nat, lost = Limited("203.0.113.2"), 0
    for i in range(count):
        inside = f"10.{i // 62500}.{i // 250 % 250}.{i % 250 + 1}"
        p = Packet(inside, 40000, servers[i % len(servers)], 443)
        lost += nat.outbound(p) is None
    return lost


class Hairpin(Nat):
    """2. Also translates packets from inside that name the public address."""

    def __init__(self, public: str, inside: str) -> None:
        super().__init__(public)
        self.turn = Nat(inside)          # a second table, for the way round

    def from_inside(self, p: Packet) -> Packet:
        if p.dst == self.public and p.dport in self.forward:
            server = self.forward[p.dport]
            return self.turn.outbound(Packet(p.src, p.sport, *server))
        return self.outbound(p)

    def to_inside(self, p: Packet) -> Packet | None:
        """An answer from the server, on its way back to the one who asked."""
        back = self.turn.inbound(p)
        if back is None:
            return None
        server = (p.src, p.sport)
        door = next(d for d, s in self.forward.items() if s == server)
        return Packet(self.public, door, back.dst, back.dport)


class NewPortEachTime(Nat):
    """3. A router that takes a new outside port for every destination."""

    def outbound(self, p: Packet, now: int = 0) -> Packet:
        if p not in self.out:
            self.out[p] = port = self.next_port
            self.next_port += 1
            self.back[port, p.dst, p.dport] = p
        self.seen[p] = now
        return Packet(self.public, self.out[p], p.dst, p.dport)


def punch(nat_a: Nat, nat_b: Nat) -> None:
    a, b = ("192.168.10.20", 5000), ("10.0.0.7", 6000)
    helper = ("192.0.2.80", 3478)
    # Both say hello to the helper. It notes where the hellos came from.
    seen_a = nat_a.outbound(Packet(*a, *helper))
    seen_b = nat_b.outbound(Packet(*b, *helper))
    print(f"  the helper sees a at {seen_a.src}:{seen_a.sport}"
          f" and b at {seen_b.src}:{seen_b.sport}")
    # The helper tells each one the other's outside address and port.
    to_b = Packet(*a, seen_b.src, seen_b.sport)
    to_a = Packet(*b, seen_a.src, seen_a.sport)
    # Both send. The first packet dies, and leaves a note on its way out.
    print("  a's first packet arrives as:", nat_b.inbound(nat_a.outbound(to_b)))
    print("  b's packet arrives as:      ", nat_a.inbound(nat_b.outbound(to_a)))
    print("  a's next packet arrives as: ", nat_b.inbound(nat_a.outbound(to_b)))


if __name__ == "__main__":
    print("1. 70,000 connections from one address")
    print("  to one server: ", refused(["192.0.2.80"]), "refused")
    print("  to two servers:", refused(["192.0.2.80", "192.0.2.81"]), "refused")

    print("2. the laptop asks the public address for the desk's door")
    nat = Hairpin("203.0.113.2", "192.168.10.1")
    nat.forward[8000] = ("192.168.10.30", 8000)
    ask = Packet("192.168.10.20", 50000, "203.0.113.2", 8000)
    at_desk = nat.from_inside(ask)
    answer = Packet(at_desk.dst, at_desk.dport, at_desk.src, at_desk.sport)
    print("  the laptop sends:   ", ask)
    print("  the desk receives:  ", at_desk)
    print("  the desk answers:   ", answer)
    print("  the laptop receives:", nat.to_inside(answer))

    print("3. two routers that keep the port")
    punch(Nat("203.0.113.2"), Nat("198.51.100.77"))
    print("3. two routers that take a new port for every destination")
    punch(NewPortEachTime("203.0.113.2"), NewPortEachTime("198.51.100.77"))
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
a packet goes out:
  if this conversation is not in the table:
    take its own port, or another if that is taken for this destination
    note: inside address and port, outside port, other side
  source = my public address and the outside port

a packet comes in:
  if (its port, its sender) is in the table and not too old: destination = the note's inside address
  else if this port is forwarded by hand: destination = what the rule says
  else: nobody knows whose it is
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Packet:
    src: str
    sport: int
    dst: str
    dport: int

    def __str__(self) -> str:
        return f"{self.src}:{self.sport} > {self.dst}:{self.dport}"


class Nat:
    def __init__(self, public: str, lifetime: int = 120) -> None:
        self.public, self.lifetime = public, lifetime
        self.out: dict[Packet, int] = {}                         # what went out -> the port we used
        self.back: dict[tuple[int, str, int], Packet] = {}       # (our port, who, their port) -> original
        self.seen: dict[Packet, int] = {}                        # when it was last used
        self.forward: dict[int, tuple[str, int]] = {}            # doors opened on purpose
        self.next_port = 1024

    def outbound(self, p: Packet, now: int = 0) -> Packet:
        if p not in self.out:
            port = p.sport                                       # keep the port if it is free
            while (port, p.dst, p.dport) in self.back:
                port, self.next_port = self.next_port, self.next_port + 1
            self.out[p] = port
            self.back[port, p.dst, p.dport] = p
        self.seen[p] = now
        return Packet(self.public, self.out[p], p.dst, p.dport)

    def inbound(self, p: Packet, now: int = 0) -> Packet | None:
        original = self.back.get((p.dport, p.src, p.sport))
        if original and now - self.seen[original] <= self.lifetime:
            self.seen[original] = now
            return Packet(p.src, p.sport, original.src, original.sport)
        if p.dport in self.forward:
            answer = Packet(*self.forward[p.dport], p.src, p.sport)  # what the server will send back
            self.out[answer], self.seen[answer] = p.dport, now       # it has to leave by the same door
            self.back[p.dport, p.src, p.sport] = answer
            return Packet(p.src, p.sport, answer.src, answer.sport)
        return None                                              # nobody asked for this


if __name__ == "__main__":
    nat = Nat("203.0.113.2")
    laptop = Packet("192.168.10.20", 40000, "192.0.2.80", 80)
    desk = Packet("192.168.10.30", 40000, "192.0.2.80", 80)

    print("going out")
    for p in (laptop, desk):
        print(f"  {p}   becomes   {nat.outbound(p)}")

    print("the answers")
    for port in (40000, 1024):
        answer = Packet("192.0.2.80", 80, "203.0.113.2", port)
        print(f"  {answer}   becomes   {nat.inbound(answer)}")

    print("a stranger knocks")
    knock = Packet("198.51.100.66", 5555, "203.0.113.2", 22)
    print(f"  {knock}   becomes   {nat.inbound(knock)}")
    nat.forward[22] = ("192.168.20.5", 22)
    print(f"  with a forwarded port: {nat.inbound(knock)}")

    print("silence for five minutes, then the server speaks")
    late = Packet("192.0.2.80", 80, "203.0.113.2", 40000)
    print(f"  after 60 s:  {nat.inbound(late, now=60)}")
    print(f"  after 360 s: {nat.inbound(late, now=360)}")

    crowd = Nat("203.0.113.2")
    ports = {crowd.outbound(Packet(f"10.0.{i // 250}.{i % 250 + 1}", 40000, "192.0.2.80", 443)).sport for i in range(5000)}
    print(f"5,000 machines, all from port 40000, to one server: {len(ports)} different ports used")
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check, and the repair |
| --- | --- | --- |
| Nobody in the office reaches the internet by IPv4, but the router does | The NAT rule is missing or names the wrong card | `nft list table ip nat`. tcpdump on the outside card shows private source addresses, and `conntrack -L` shows `[UNREPLIED]` with an inside address in the second half. Add the rule again |
| An idle connection is dead after a while, or is reset at the first word | The note expired | `conntrack -L` on the router has no line for it. Set a keepalive that is shorter than the router's time |
| A forwarded port gives "refused" from outside | No rule translated the packet, and the router itself says no: wrong card, port or protocol in the rule. Or the packet was translated, and nobody listens on the inside machine | `nft list table ip nat`. Then `curl` from the inside, straight to the inside address |
| A forwarded port gives silence from outside | It is translated and then dropped by the firewall. Or the server's default route is not this router. Or the provider has a NAT of its own | The firewall's log names the inside address. Compare the router's outside address with what a website shows |
| It works from outside, not from inside | No hairpin NAT | A capture on the client: the answer comes from the server's inside address. Use the inside address, a DNS name that gives it, or add the hairpin rule |
| Two joined networks: you reach a machine of your own instead of the other side's, or nobody | Both use the same addresses | `ip route get ADDRESS` says "on my own cable". [Two translations](#two-networks-with-the-same-addresses) for now, and other addresses for one side later |
| New connections fail at busy times | The table is full | `sysctl net.netfilter.nf_conntrack_count` and `..._max`. The kernel's log says `table full, dropping packet` |
| Calls connect, but there is no sound | Addresses inside the data | Look for private addresses with [tcpdump](/networking/tools/tcpdump/) |

## Check yourself

<details class="check">
<summary>Two laptops in a café open the same website. Its server sees two connections from the same address. How does it keep them apart?</summary>
<p>By the source port. The café's router made sure that the two have different ones. For the server, they are simply two connections from one machine.</p>
</details>

<details class="check">
<summary>You forward port 8080 on your home router to your PC. From a friend's house it does not work. Your router says its outside address is 100.72.3.9. What is the matter?</summary>
<p>100.72.3.9 is in the range that providers use for their own NAT. There is a second translator in front of yours, and it has no note for your friend's packet. You would need a public address from the provider, or IPv6, or a tunnel to a machine that has one.</p>
</details>

<details class="check">
<summary>A chat program works, but messages arrive only when you send something yourself. What do you suspect?</summary>
<p>The note in the NAT table expires between messages. The server's packets are dropped until your program sends something, which makes a new note. The program needs a keepalive that is shorter than the router's time limit.</p>
</details>

<details class="check">
<summary>You forward port 8443 on your Linux router to 10.0.0.5, port 443. In the firewall you allow "TCP to the router's public address, port 8443". Visitors from outside get silence. Why?</summary>
<p>The firewall sees the packet after its destination was rewritten. By then it goes to 10.0.0.5, port 443, and the rule for the public address and port 8443 never matches. The rule must allow 10.0.0.5, port 443. The firewall's log would have shown it: its line names the inside address.</p>
</details>

<details class="check">
<summary>You run tcpdump on the outside card of your router and see packets with the source 192.168.10.20. What does that tell you?</summary>
<p>They were not translated. The NAT rule is missing or does not match them. No answer will ever come back, because nobody on the internet can route to 192.168.10.20.</p>
</details>
