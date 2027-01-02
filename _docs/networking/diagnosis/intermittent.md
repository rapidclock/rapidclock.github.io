---
title: "Sometimes it works"
kind: playbook
description: Intermittent faults are frightening because they vanish when you look. But "sometimes" always hides a rule. Find out what it depends on, and you have the fault.
level: Advanced
time: 50 min
prereqs:
  - /networking/diagnosis/cannot-connect/
  - /networking/diagnosis/slow/
next:
  - /networking/diagnosis/a-chain-of-machines/
  - /networking/diagnosis/case-files/
  - /networking/diagnosis/final-challenge/
---

## The situation

"Sometimes it works and sometimes it doesn't." You go there, you try it, it works. You go away, and the phone rings.

It feels like chance. It hardly ever is. Computers do not have moods. If the same request works at ten and fails at eleven, then something was **different**, and nobody has noticed what. So don't ask "why does it fail?" Ask:

> What do all the times that fail have in common, and none of those that work?

There are only seven common answers. This page gives you the sign and the test for each of them.

## The way through

### First: turn feelings into a list

As long as "sometimes" is a feeling, you can't work with it. Let the computer try all day, and write down the time and the result:

```bash
while true; do
  printf '%s ' "$(date +%T)"
  curl -f -s -o /dev/null -m 10 -w '%{exitcode} %{remote_ip} %{time_connect} %{time_total}\n' https://web.harbor.example/
  sleep 3
done | tee attempts.txt
```

(For a whole day, `sleep 60` is enough.)

```text
05:40:12 0 2001:db8:80::80 0.066458 0.338322
05:40:16 0 2001:db8:80::80 0.066204 0.312352
05:40:20 0 2001:db8:80::80 0.066935 0.309218
```

From left to right: the time, curl's exit code (0 is good, 28 is a timeout, 7 is no connection, and thanks to `-f`, 22 is a page with an error such as 502), which machine answered (empty, if there was no connection), when the connection stood, and when everything was there.

Let it run in **two places** if you can: on the machine that complains, and on one that is close to the server. After an hour you have a table instead of a rumour. Now you can count: is it one in three? Always the same `remote_ip`? Every hour at the same minute? Does the other place fail at the same moments?

### 1. It depends on the size

**The sign:** The connection is made, small things work, and large ones hang for ever. SSH connects, and then never gets as far as the login. The page's title appears, and the page doesn't.

In the lab it is `sudo ./netlab.sh break mtu`. Somewhere on the way, large packets don't fit through, and nobody says so. The router that throws them away should send a message, and this message has been blocked. You know this from [the packet size](/networking/ip/the-ip-packet/) and from [ICMP](/networking/ip/icmp/). It is most common with VPNs and tunnels, because their envelope takes away some of the space.

**The test:** the same ping, once small and once full, and forbidden to be cut up:

```text
laptop$ ping -c 3 -s 1300 -M do 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 1300(1328) bytes of data.
1308 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=32.6 ms
1308 bytes from 192.0.2.80: icmp_seq=2 ttl=61 time=26.7 ms
1308 bytes from 192.0.2.80: icmp_seq=3 ttl=61 time=25.1 ms
```

```text
laptop$ ping -c 3 -s 1472 -M do 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 1472(1500) bytes of data.

--- 192.0.2.80 ping statistics ---
3 packets transmitted, 0 received, 100% packet loss, time 2025ms
```

Silence at 1472, and 1300 gets through: this is proof. (The opposite is not. `-M do` protects only your question, and the answer may be cut up on its way back. If the large ping gets through and large downloads still hang, send the same ping from the other end.) And this is what the server sees when somebody wants to download a large file (without the options):

```text
web$ tcpdump -ni eth0 tcp port 80
00:37:58.670813 IP 203.0.113.2.48352 > 192.0.2.80.80: Flags [P.], seq 1:81, ack 1, win 502, length 80
00:37:58.671063 IP 192.0.2.80.80 > 203.0.113.2.48352: Flags [.], ack 81, win 509, length 0
00:37:58.675585 IP 192.0.2.80.80 > 203.0.113.2.48352: Flags [P.], seq 1:2897, ack 81, win 509, length 2896
00:37:58.676340 IP 192.0.2.80.80 > 203.0.113.2.48352: Flags [P.], seq 2897:5793, ack 81, win 509, length 2896
00:37:58.676596 IP 192.0.2.80.80 > 203.0.113.2.48352: Flags [P.], seq 5793:8689, ack 81, win 509, length 2896
00:37:58.676692 IP 192.0.2.80.80 > 203.0.113.2.48352: Flags [P.], seq 8689:11585, ack 81, win 509, length 2896
00:37:58.676746 IP 192.0.2.80.80 > 203.0.113.2.48352: Flags [P.], seq 11585:14481, ack 81, win 509, length 2896
00:37:58.754951 IP 192.0.2.80.80 > 203.0.113.2.48352: Flags [.], seq 14481:15929, ack 81, win 509, length 1448
00:37:59.004631 IP 192.0.2.80.80 > 203.0.113.2.48352: Flags [.], seq 1:1449, ack 81, win 509, length 1448
00:37:59.483831 IP 192.0.2.80.80 > 203.0.113.2.48352: Flags [.], seq 1:1449, ack 81, win 509, length 1448
00:38:00.475358 IP 192.0.2.80.80 > 203.0.113.2.48352: Flags [.], seq 1:1449, ack 81, win 509, length 1448
```

(`length 2896` is larger than any packet on this line may be. The card cuts it into pieces of 1448 after tcpdump has seen it, which is [offloading](/networking/link/cables-and-cards/).) The question has arrived. The server answers with several large packets, and none is ever confirmed. So it sends the first piece, `seq 1:1449`, again: at 59.0, at 59.5, at 60.5, and it waits twice as long each time. It will go on like this for minutes, and the client sees nothing at all.

**The cure:** allow the ICMP message "too big" on every firewall. That is the provider's job here. Until they do it, help yourself, and make the packets smaller. Your own router can write a smaller size into the first packet of every connection (*MSS clamping*):

```text
gw$ nft insert rule inet filter forward tcp flags syn tcp option maxseg size set 1360
laptop$ curl -4 -m 20 -o /dev/null -sS -w '%{size_download} bytes in %{time_total} s\n' http://192.0.2.80/big.bin
20000000 bytes in 3.674195 s
```

Before this line, the same command brought 0 bytes in twenty seconds. Where does the 1360 come from? From the largest ping that gets through. Try smaller ones until it works: here it is `-s 1372`. Add 28 for the headers of ping, and you know that the line carries packets of 1400 bytes. Subtract 40 for the headers of IP and TCP, and that leaves 1360. (The header of IPv6 is 20 bytes longer. If IPv6 hangs as well, take 1340.)

You have helped yourself, but you have not healed the line. A ping with 1472 bytes still gets no answer, and `check` still complains about it. The new line only changes TCP. (QUIC and tunnels don't profit from it either.) What heals it is the provider's job. In the lab, you are the provider: `run isp1 nft delete table ip hide`, and the same on `isp2`, lets the message "too big" through again.

**And how do you see that it is healed?** Not by the large ping. The line is still narrow, and that is allowed. What has changed is that somebody *says* so now:

```text
laptop$ ping -c 2 -s 1472 -M do 192.0.2.80
From 203.0.113.1 icmp_seq=1 Frag needed and DF set (mtu = 1400)
ping: local error: message too long, mtu=1400
laptop$ curl -4 -m 20 -o /dev/null -sS -w '%{size_download} bytes in %{time_total} s\n' http://192.0.2.80/big.bin
20000000 bytes in 3.515394 s
```

An error with a number in place of silence, and the large file arrives (without the line on `gw`, too). That is the proof. Only `check` is still not content, because the lab's line used to be wider. To please it as well, give the line its old size back, and let the laptop forget the number that it has just learned: `run isp1 ip link set eth1 mtu 1500`, `run isp2 ip link set eth0 mtu 1500`, `run laptop ip route flush cache`.

With a tunnel, a smaller MTU on the tunnel's card does the same.

{% include viz.html type="packet-walk" what="tcp" fault="blackhole" title="Small packets pass, and large ones vanish" %}

First press **Send**: the connection is made, because its packets are small. Then choose **a full-size ping (1500 bytes)** under **What**, and press **Send** again. Who throws it away, and who hears of it?

### 2. It depends on which one you get

**The sign:** One in two fails, or one in three. The proportion is strangely exact.

Behind the name there are several machines, and one of them is ill. A [load balancer](/networking/machines/load-balancers/) deals them out in turn, or DNS gives several addresses. **The test:** ask each one by itself, without the balancer:

```bash
for ip in 10.1.1.11 10.1.1.12 10.1.1.13; do
  curl -s -o /dev/null -m 5 -w "$ip %{http_code}\n" --resolve shop.example:443:$ip https://shop.example/
done
```

**The cure:** take the ill one out of the balancer's list at once. Then nobody notices it any more, and you can look for its fault in peace, as for any single machine. (The page about [load balancers](/networking/machines/load-balancers/) has three live servers to try this with.)

The same happens on a much deeper level: when two cables are [bonded](/networking/link/vlans-and-bonding/) or a provider has several lines, each connection is assigned to one of them. Then connection A *always* works and connection B *never* does, and it depends only on the port number. `nc -p` with different source ports makes this visible.

### 3. It depends on IPv4 or IPv6

**The sign:** The browser works, and the old program doesn't. Or everything works, but with a small delay at the beginning. Or it works at home and not in the office.

Nearly all programs today try both and take what answers first. That is good, and it hides faults. In the lab with `break ipv6-only-broken`, a connection takes 265 ms instead of 60, because `curl` tries IPv6 first, waits 200 ms, and then takes the old way. Nobody would call that a fault, although half of the network has been dead for weeks. **The test** takes ten seconds and belongs at the beginning of every search:

```text
laptop$ curl -4 -sS -o /dev/null -m 10 -w '%{exitcode} %{time_total}\n' https://web.harbor.example/
0 0.998538
laptop$ curl -6 -sS -o /dev/null -m 10 -w '%{exitcode} %{time_total}\n' https://web.harbor.example/
curl: (28) Connection timed out after 10002 milliseconds
28 10.005578
```

**The cure:** now it is an ordinary fault of one of the two. `traceroute -6` shows how far it gets, and the last router that answers, or the one behind it, has the wrong route. Ask both: `ip -6 route get`. (In the lab: `run isp1 ip -6 route replace 2001:db8:80::/64 via 2001:db8:fe::2`.) What does not help is to switch off IPv6 on the laptop. Then the fault is still there, and nobody sees it any more.

### 4. It depends on who else is there

**The sign:** It works until a certain person comes in. Or a printer is suddenly gone, and back again an hour later.

Two devices have **the same address**. Whoever answers first gets the packets (on some systems, whoever answers last). **The test:** Ask loudly who has it, and count the voices. In the lab it is `break duplicate-ip`:

```text
laptop$ arping -c 4 -I eth0 192.168.10.30
ARPING 192.168.10.30 from 192.168.10.20 eth0
Unicast reply from 192.168.10.30 [02:00:00:00:10:40]  11.805ms
Unicast reply from 192.168.10.30 [02:00:00:00:10:30]  19.638ms
Unicast reply from 192.168.10.30 [02:00:00:00:10:30]  7.718ms
Unicast reply from 192.168.10.30 [02:00:00:00:10:30]  5.591ms
Unicast reply from 192.168.10.30 [02:00:00:00:10:30]  1.422ms
Sent 4 probes (1 broadcast(s))
Received 5 response(s)
```

Two different hardware addresses for one number is one too many. (Unless both belong to one machine. A Linux computer with two cards in the same network answers with both.) The first three pairs of the address tell you the manufacturer, and the [switch's table](/networking/link/switching/) tells you the socket. **The cure:** go to this socket and take the address away from the second device (in the lab it is a phone: `run phone ip address del 192.168.10.30/24 dev eth0`). Then make the neighbours forget the wrong one: `ip neigh flush dev eth0`. And so that it does not come back: never give out addresses by hand from the range that [DHCP](/networking/services/dhcp/) uses.

### 5. It depends on how long it was quiet

**The sign:** The connection is fine as long as you work. After lunch it is dead. In the program it says "Connection reset" or it hangs at the first click after a break.

Firewalls, NAT routers and balancers remember every connection, and forget it if nothing happens for some time. Five minutes, fifteen, an hour. Neither end is told. **The test:** open a connection, be quiet, and try again after 1, 5, 10, 30 minutes. If there is a fixed limit, it is this. (Let the *other* side speak first after the break, for example with `ssh SERVER 'sleep 600; echo still there'`. A Linux router takes up a forgotten connection again if the first packet comes from inside. Then it works as long as you test, and the fault is still there.)

You can watch it happen. A normal Linux router remembers a quiet TCP connection for five days, so make the lab's router forgetful: twenty seconds. Then let the web server say something, be quiet for forty seconds, and speak again:

```bash
sudo ./netlab.sh run gw sysctl -w net.netfilter.nf_conntrack_tcp_timeout_established=20
sudo ./netlab.sh run web sh -c '(echo hello; sleep 40; echo "still there?"; sleep 6) | nc -l 9000'
# in a second window, at once
sudo ./netlab.sh run laptop sh -c 'sleep 300 | nc 192.0.2.80 9000'
```

In a third window, look at the router's memory twice, at the beginning and after half a minute:

```text
gw$ conntrack -L -p tcp --dport 9000
tcp      6 15 ESTABLISHED src=192.168.10.20 dst=192.0.2.80 sport=49718 dport=9000 …
gw$ conntrack -L -p tcp --dport 9000
conntrack v1.4.8 (conntrack-tools): 0 flow entries have been shown.
```

The entry is gone, and neither end knows. Here is what the server sees when it speaks again:

```text
web$ tcpdump -t -n -i eth0 tcp port 9000 | cut -d, -f1
IP 192.0.2.80.9000 > 203.0.113.2.49718: Flags [P.]
IP 203.0.113.2.49718 > 192.0.2.80.9000: Flags [R]
web$ ss -tn sport = :9000
State Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
laptop$ ss -tn dport = :9000
State Recv-Q Send-Q Local Address:Port  Peer Address:PortProcess
ESTAB 0      0      192.168.10.20:49718   192.0.2.80:9000
```

The router does not know any more to whom in the office this packet belongs, so it answers itself, with a reset. For the server the connection is dead: "Connection reset by peer". **And the laptop still believes in it.** It says `ESTAB`, and it will wait for an answer until somebody loses patience. The second line of the server has never been seen by anybody. This is why, after lunch, one side reports an error and the other one simply hangs. (`sudo ./netlab.sh fix` gives the router its memory back.)

**The cure:** a sign of life that comes more often than the limit, such as `ServerAliveInterval 60` for SSH or TCP keepalive for a database, whose default of two hours is far too long.

### 6. It depends on how much is going on

**The sign:** Every morning at nine. During the backup. When the campaign starts. And never when you try it by yourself in the evening.

Something is full. It might be the line ([slow](/networking/diagnosis/slow/)), but often it is a **table**:

| What is full | Where you can see it |
| --- | --- |
| The firewall's or NAT's memory for connections | `dmesg` says `nf_conntrack: table full, dropping packet` |
| The waiting room of a program | `ss -ltn`: the number under `Recv-Q` reaches the one under `Send-Q` |
| The ports for outgoing connections | "Cannot assign requested address", thousands in `TIME-WAIT` |
| The number of open files | "Too many open files" in the log |
| The pool of addresses | New devices get 169.254 addresses, and old ones work |

**The test:** count, while it is bad. Compare with the same number when it is good. If it is the line, `ip -s link` on the router shows how much goes through, and [flow records](/networking/services/monitoring/) show who it is, even hours later.

**The cure** has two halves. Raise the limit, and you have peace today: `sysctl -w net.netfilter.nf_conntrack_max=524288` for the firewall (look first with `sysctl net.netfilter.nf_conntrack_max`, because 262144 is the usual number today), `ulimit -n` for the open files, a larger range for DHCP. But ask at once **who** uses so many. Usually it is one program that opens and never closes, and it fills the larger table as well, next month.

### 7. It really is chance: something loses packets

**The sign:** Everything works, but everything stutters. Sometimes a name can't be resolved, sometimes a page takes three seconds more. Without any pattern, in all programs.

That is a bad line, and here a few pings are not enough. If 4% are lost, five pings will look perfect most of the time. **Send at least fifty**, and one after the other to each station on the way:

```text
laptop$ ping -c 50 -i 0.2 -q 192.168.10.1

--- 192.168.10.1 ping statistics ---
50 packets transmitted, 50 received, 0% packet loss, time 9901ms
rtt min/avg/max/mdev = 0.416/1.198/8.264/1.264 ms
```

```text
laptop$ ping -c 50 -i 0.2 -q 203.0.113.1

--- 203.0.113.1 ping statistics ---
50 packets transmitted, 50 received, 0% packet loss, time 9902ms
rtt min/avg/max/mdev = 5.185/6.886/14.550/1.863 ms
```

```text
laptop$ ping -c 50 -i 0.2 -q 192.0.2.80

--- 192.0.2.80 ping statistics ---
50 packets transmitted, 48 received, 4% packet loss, time 9896ms
rtt min/avg/max/mdev = 23.414/27.158/90.439/9.460 ms
```

Clean up to the provider's first router, and dirty behind it. It is not your cable. But it could still be the server's. So ask the station in between too, the provider's next router: `ping -c 50 -i 0.2 -q 198.51.100.2`. Here it loses 8%. So it is their line, and with these outputs you can prove it. If this router were clean, you would look at the server. If it had begun at the first station, then you would look at `ethtool -S` for errors, and at the cable, the Wi-Fi, or a duplex mismatch.

(Intermediate stations often answer only a few pings on purpose. If `mtr` shows loss in the middle, but none at the end, then there is none.)

**The cure:** what is lost at the first station is yours: another cable, another socket, another Wi-Fi channel, one after the other, and fifty pings after each. What is lost between the provider's routers is theirs. Send them these outputs. (In the lab you are the provider too, and `tc` plays the bad cable. The repair is in the [case file](/networking/diagnosis/case-files/) "Every download crawls".)

### All seven on one card

| It depends on | The sign | The quickest test |
| --- | --- | --- |
| 1 the size | connected, and then nothing | `ping -M do -s 1472`, then smaller. If it passes, the same from the other end. If that passes too, look at [both ends](/networking/diagnosis/cannot-connect/): a firewall may see only half of the conversation |
| 2 which one you get | exactly one in two, or one in three | ask each machine by itself |
| 3 IPv4 or IPv6 | one program works, another does not | `curl -4`, `curl -6` |
| 4 who else is there | a neighbour comes and goes | `arping -c 4`: two hardware addresses |
| 5 how long it was quiet | dead after a break | be quiet for 1, 5, 10, 30 minutes, and let the other side speak first |
| 6 how much is going on | always at nine o'clock | count while it is bad |
| 7 nothing at all | everything stutters, without a pattern | fifty pings to each station |

### If you find nothing: set a trap

You can't stand next to it for three days. But a computer can. `tcpdump` with a ring of files records everything and keeps only the last hours:

```bash
sudo tcpdump -ni eth0 -s 128 -C 100 -W 20 -w /tmp/trap.pcap host 192.0.2.80
```

Twenty files of 100 MB, and after that it starts again with the first. Agree on one thing with the person who has the fault: "When it happens, write down the time, to the second." This is the most valuable note in the whole search. Then you open the right file in [Wireshark](/networking/tools/wireshark/), and go to that second.

## Practise

### Sometimes, and you don't know why

Save this as `hide-some.sh` next to `netlab.sh`, and run it with `bash hide-some.sh`. It hides one of five of the causes above, and all you get is the complaint:

```bash
lab="sudo ./netlab.sh"
$lab fix > /dev/null 2>&1
case $((RANDOM % 5)) in
0) $lab break mtu ;;
1) $lab break ipv6-only-broken ;;
2) $lab break duplicate-ip ;;
3) $lab break loss ;;
4) $lab run gw sysctl -w net.netfilter.nf_conntrack_tcp_timeout_established=20 ;;
esac > /dev/null 2>&1
echo 'The complaint: "Sometimes it works, and sometimes it does not."'
```

1. Write down the order in which you test, *before* you begin. Cheap tests first.
2. Go through your list until one test says no. Say which of the seven it is, and on which machine you will repair it.
3. Repair it. Prove it with the test that failed, and then with `sudo ./netlab.sh check`.

<details class="solution" markdown="1">
<summary>One good order, and the five repairs</summary>

All the tests together take less than a minute, if they stand in this order:

```bash
for v in 4 6; do
  sudo ./netlab.sh run laptop curl -$v -sS -m 6 -o /dev/null -w "IPv$v: %{exitcode} after %{time_total} s\n" https://web.harbor.example/
done
sudo ./netlab.sh run laptop ping -c 2 -M do -s 1472 192.0.2.80
sudo ./netlab.sh run laptop arping -c 3 -I eth0 192.168.10.30
sudo ./netlab.sh run laptop ping -c 50 -i 0.2 -q 192.0.2.80
```

**IPv4 gets a timeout and IPv6 works, and the ping with 1472 is lost.** Number 1, the size. Look at both results: the first one alone would lead you to number 3. HTTPS fails here even for a small page, because the server's first answer, with the certificate in it, already fills a whole packet. The help is the line with `maxseg` on `gw`, and the cure is `nft delete table ip hide` on `isp1` and `isp2`. The proof is the page, and a ping that names the size (`mtu=1400`) in place of silence. For `check`, the line also needs its old width: the three commands at the end of number 1.

**IPv6 gets a timeout and IPv4 works, and the ping passes.** Number 3. `traceroute -6 -n 2001:db8:80::80` ends at your own router, and its route is right. So it is the next one:

```text
isp1$ ip -6 route get 2001:db8:80::80
RTNETLINK answers: Invalid argument
isp1$ ip -6 route show 2001:db8:80::/64
blackhole 2001:db8:80::/64 dev lo metric 1024 pref medium
isp1$ ip -6 route replace 2001:db8:80::/64 via 2001:db8:fe::2
```

**`arping` gets four answers to three questions, from two hardware addresses.** Number 4. The one that ends in `10:40` is the phone: `run phone ip address del 192.168.10.30/24 dev eth0`, and `ip neigh flush dev eth0` on the laptop.

**Some of the fifty pings are lost.** Number 7. Four times fifty, one for each station: clean to 203.0.113.1, dirty from 198.51.100.2 on. The provider changes the cable: `tc qdisc replace dev eth1 root netem delay 9ms limit 1000` on `isp1`, and the same for `eth0` on `isp2`.

**Everything is perfect.** Even `check` finds nothing, because every one of its tests is short. Then only the causes are left that no quick test can see: a break (5), or a crowd (6). Do the experiment with `nc` from number 5, or ask the router how long it remembers:

```text
gw$ sysctl net.netfilter.nf_conntrack_tcp_timeout_established
net.netfilter.nf_conntrack_tcp_timeout_established = 20
gw$ sysctl -w net.netfilter.nf_conntrack_tcp_timeout_established=432000
```

"I have tested everything, and it works" is not the end of the search. It is a finding: now you know that it depends on *time* or on *load*.

</details>

### Three more questions

<details class="check">
<summary>In <a href="/networking/foundations/the-lab/">the lab</a>, run <code>break mtu</code>. Then try <code>curl -4 http://192.0.2.80/</code> and <code>curl -4 -m 10 -o /dev/null http://192.0.2.80/big.bin</code>. Find the largest <code>ping -s</code> that gets through.</summary>
<p>The small page comes and the large file doesn't. 1372 gets through and 1373 does not, because the provider's line takes packets of 1400 bytes at most, and 28 of them are for the IP and ICMP headers.</p>
</details>

<details class="check">
<summary>SSH to a server freezes every time you go for a coffee, but never while you are typing. Which of the seven, and which line do you put in <code>~/.ssh/config</code>?</summary>
<p>Number five. <code>ServerAliveInterval 60</code>: once a minute SSH sends a small packet, so nobody on the way forgets the connection.</p>
</details>

<details class="check">
<summary>Out of 300 attempts in your list, 101 failed. All of the failed ones have the same <code>remote_ip</code>. What do you know, and what don't you know yet?</summary>
<p>You know that one of three machines behind the name is ill, and which one. You don't know yet <em>what</em> it has. Now it is no longer an intermittent fault, but a constant one with one address, and you can go to <a href="/networking/diagnosis/cannot-connect/">it does not connect</a>.</p>
</details>

## Check yourself

<details class="check">
<summary>You ping five times. No loss. Can you say that the line is good?</summary>
<p>No. With 4% loss in each direction, about 66% of all attempts with five pings are without any loss. With fifty pings, it is below 2%.</p>
</details>

<details class="check">
<summary>Why does a fault with the packet size only show up <em>after</em> the connection has been made?</summary>
<p>Because the first three packets are tiny. The first large one is the server's answer, or in TLS its certificate. That is why "connected, and then nothing" is the typical picture.</p>
</details>

<details class="check">
<summary>What is the first thing to do with a fault that appears "sometimes"?</summary>
<p>Record it: automatically, with times, and if possible from two places. Only then can you see what it depends on. Whoever starts to change things at once will believe after every change that it helped, because it works <em>sometimes</em> anyway.</p>
</details>
