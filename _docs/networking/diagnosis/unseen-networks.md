---
title: "Networks you have never seen"
kind: playbook
description: Eight small networks that are not the lab's office, each with a drawing, a complaint and at least one fault. A clinic, a factory, containers, two routers, a data centre, a VPN, a camera and a school. Read, find, repair, prove.
level: Advanced
time: 6 h
prereqs:
  - /networking/diagnosis/map-a-network/
  - /networking/diagnosis/case-files/
  - /networking/design/topologies/
next:
  - /networking/diagnosis/final-challenge/
---

## The situation

By now you know the lab's office as you know your own kitchen. If something is wrong there, your hand finds the place by itself. That is good, and it is also a danger. Do you know *networks*, or do you know *this* one?

There is only one way to find out. Here are eight others. Nothing in them comes from the lab: other addresses, other machines, other people. Each has a drawing, a complaint, and at least one fault. And each fault is one that people really have, and that has cost somebody a weekend. The last two are about security: something in the network does what it should not do, and nobody has understood yet who it is.

## The way through

### Get the eight networks

One script builds them, one at a time. Do not read it, because the faults are written in it.

```bash
curl -O https://rapidclock.github.io/assets/labs/netcases.sh
chmod +x netcases.sh
sudo apt install -y keepalived wireguard-tools nginx nftables conntrack
sudo ./netcases.sh 1 up
sudo ./netcases.sh 1 story
```

The rest is as in the lab, only with the number in front:

| Command | What it does |
| --- | --- |
| `sudo ./netcases.sh 1 run rn ip route` | runs one command on a machine |
| `sudo ./netcases.sh 1 shell rn` | opens a shell there |
| `sudo ./netcases.sh 1 check` | tests whether everybody can work again |
| `sudo ./netcases.sh 1 down` | takes it away |

There is no `fix` and no `reveal`. If you have made a mess, `up` builds it again, with the fault.

### Work like this

1. **Read the drawing** with the [six questions](/networking/diagnosis/map-a-network/), before you type anything. Put your finger on the way of one packet, there and back.
2. **Write down what the people say, in two columns:** what they have *seen*, and what they *conclude* from it. "Ping works" was seen. "So it is the program" was concluded. In all eight stories, the first column is true, and the second does not follow from it.
3. **Make the fault appear** with one command.
4. **Cut in the middle**, as always.
5. **Repair as little as possible.** One or two lines are enough most times (in number 2 it is four, and in number 8 six). If you need ten, you are repairing something that was not broken.
6. **`check`**, and then the question that is not in the script: how do we prevent the next one?

Allow yourself 45 minutes for each, and take them on eight different days. If you are stuck, there are two hints. The first tells you *where to look*, the second *what to compare*.

### Network 1: the white page

A clinic with two houses. In the north house, the patient records don't open.

<details class="check">
<summary>First hint</summary>
<p>"Port 80 is open", they say, and they are right: <code>nc -vz</code> succeeds. So a connection can be made, and then the page does not come. Between these two there is not much that can happen. Follow the way there, and separately the way back.</p>
</details>

<details class="check">
<summary>Second hint</summary>
<p>Compare the second line of a traceroute from <code>desk-n</code> with the one from <code>desk-s</code>. Use <code>traceroute -I -n</code>, which sends pings. Without <code>-I</code>, a firewall on the way answers you with stars. Then ask <code>core</code> which way it uses for the answer. And then think about what a firewall believes that sees only one half of a conversation.</p>
</details>

<details class="solution" markdown="1">
<summary>What it was</summary>

The way there and the way back are different. After the night's work, `rn` sends everything for the computer room over the spare line, through the *south* house:

```text
desk-n$ traceroute -n -q 1 -w 1 -m 4 10.30.9.20
 1  10.30.1.1  0.774 ms
 2  10.30.0.10  0.319 ms
 3  *
 4  *
rn$ ip route | grep spare
10.30.0.8/30 dev spare proto kernel scope link src 10.30.0.9
10.30.9.0/24 via 10.30.0.10 dev spare
core$ ip route get 10.30.1.15
10.30.1.15 via 10.30.0.2 dev north src 10.30.0.1 uid 0
```

Second station 10.30.0.10: that is `rs`. But the answer goes from `core` directly to the north. Different ways are not a fault in themselves. IP does not mind. **But `rs` has a firewall, and this one remembers conversations.** It sees the `SYN` and allows it, because port 80 is allowed. It never sees the `SYN, ACK`, because that goes another way. Then the browser's next packets come, with the question for the page. For the firewall, they belong to a conversation that never properly began:

```text
rs$ nft list chain inet filter forward | grep counter
		ct state invalid counter packets 46 bytes 3848 drop
		tcp dport { 22, 80, 443 } ct state new counter packets 4 bytes 240 accept
```

46 packets thrown away as `invalid`. That explains everything that people saw. Ping works, because echo requests are allowed without any memory. `nc -vz` succeeds, because the `SYN` gets through on one way and its answer comes back on the other. And the page stays white, because everything after that dies: the small `ACK`, and then the first packet with *content*.

The repair is on `rn`: the line that sends everything over the spare line has to go. `default` knows the right way.

```text
rn$ ip route del 10.30.9.0/24 via 10.30.0.10
```

**Remember:** "The port is open, and nothing comes" has two usual suspects. One is the packet size. The other is a way back that does not pass the same firewall. And do not repair it at the firewall, by allowing `invalid`. Then you have a firewall that looks away.

</details>

### Network 2: Mia moves

A factory with two floors and two VLANs. Mia has changed her desk, and now she can't draw or plot.

<details class="check">
<summary>First hint</summary>
<p>"The internet works, so it is not my computer." True. But look at what her computer <em>has</em>, and compare it with Tom's.</p>
</details>

<details class="check">
<summary>Second hint</summary>
<p>Her address is one of the workshop. Who decides in which network a socket is? <code>bridge vlan</code> on both switches. And after that, look at the cable between them: what may it carry?</p>
</details>

<details class="solution" markdown="1">
<summary>What it was</summary>

```text
mia$ ip -br -4 addr show dev eth0
eth0@if12        UP             10.5.30.139/24
tom$ ip -br -4 addr show dev eth0
eth0@if3         UP             10.5.10.144/24
```

Mia is in 10.5.30, the workshop. She got this address honestly, by DHCP. Her new socket is a workshop socket, and the router does what it is meant to do: it keeps the two apart. The switch upstairs says so:

```text
sw2$ bridge vlan
port              vlan-id
cnc               30 PVID Egress Untagged
mia               30 PVID Egress Untagged
to-sw1            30
```

Now comes the trap. If you only put her socket into VLAN 10, *nothing* works any more, not even the internet. Look at the last line. The cable between the floors carries only VLAN 30, because until Friday nobody upstairs belonged to the office. **There are two faults, one behind the other, and the second one shows itself only when you have repaired the first.**

```text
sw1$ bridge vlan add dev to-sw2 vid 10
sw2$ bridge vlan add dev to-sw1 vid 10
sw2$ bridge vlan del dev mia vid 30
sw2$ bridge vlan add dev mia vid 10 pvid untagged
mia$ renew
eth0@if12        UP             10.5.10.139/24
```

Both ends of the cable, then the socket, then a new address. The last step is easy to forget: the computer does not notice that its network has changed, and it would keep the old address until the lease runs out.

A wrong repair that would also work: two rules on the router, one that lets the workshop into the office, and one that lets the answers out again. Then Mia can plot, and so can every machine in the workshop. `check` notices it.

**Remember:** a VLAN has to exist on *every* cable along the way. "It gets an address, but the wrong one" is always the question: in which network is this socket?

</details>

### Network 3: the programmer is sure

A shop in four containers. Since the update, there is a 502.

<details class="check">
<summary>First hint</summary>
<p>A 502 is spoken by the proxy, and it means: I could not get an answer from the one behind me. So stand at the proxy, and look into its log. It says exactly <em>whom</em> it called.</p>
</details>

<details class="check">
<summary>Second hint</summary>
<p>"Connection refused", at an address and a port. Who has this address today? Compare <code>ip -br addr</code> on <code>app</code> and on <code>mailer</code>.</p>
</details>

<details class="solution" markdown="1">
<summary>What it was</summary>

```text
proxy$ tail -n 1 /run/netcases/3/proxy.err
… connect() failed (111: Connection refused) while connecting to upstream, … upstream: "http://172.20.0.3:8000/"
app$ ip -br -4 addr show dev eth0
eth0@if24        UP             172.20.0.5/24
mailer$ ip -br -4 addr show dev eth0
eth0@if20        UP             172.20.0.3/24
```

The proxy calls 172.20.0.3. That *was* the app. During the update, all containers were created anew, and the addresses were given out in the order in which they started. Now `mailer` lives at .3, and nobody there listens on port 8000. "Refused" is therefore completely correct, and it comes from the wrong house.

So the programmer is right that the app runs, and the network is right too. The mistake stands in the settings of the proxy, where somebody once wrote down a *number*:

```text
proxy$ grep proxy_pass /run/netcases/3/proxy.conf
      proxy_pass http://172.20.0.3:8000;
proxy$ sed -i s/172.20.0.3:8000/app:8000/ /run/netcases/3/proxy.conf
proxy$ nginx -c /run/netcases/3/proxy.conf -s reload
customer$ curl http://192.0.2.10/
<h1>Shop</h1>42 boxes in stock
```

With 172.20.0.5 it would work as well, until the next update. The **name** `app` is the repair that lasts. But mind one thing: nginx looks up the name only once, when it starts or reloads. So the update should also end with a reload of the proxy.

**Remember:** the address of a container is like the number of a hotel room. It is right today. Write down the name.

</details>

### Network 4: new attempts always work

An office with two routers that share one address. Downloads break off, and nobody knows when.

<details class="check">
<summary>First hint</summary>
<p>All computers send everything to 172.16.8.1. Ask loudly who has this address: <code>arping -c 3 -I eth0 172.16.8.1</code> on <code>ada</code>. How many voices are allowed, and how many do you hear?</p>
</details>

<details class="check">
<summary>Second hint</summary>
<p><code>r2</code> takes over when it hears nothing from <code>r1</code>. Does <code>r1</code> say nothing? Check it with tcpdump on <code>r2</code>. And then remember where tcpdump sits: in front of the firewall, or behind it?</p>
</details>

<details class="solution" markdown="1">
<summary>What it was</summary>

```text
ada$ arping -c 3 -I eth0 172.16.8.1
Unicast reply from 172.16.8.1 [46:6F:53:88:84:BA]  2.874ms
Unicast reply from 172.16.8.1 [0E:27:72:4D:E2:33]  4.974ms
Unicast reply from 172.16.8.1 [0E:27:72:4D:E2:33]  1.682ms
r1$ ip -br -4 addr show dev lan
lan@if20         UP             172.16.8.2/24 172.16.8.1/24
r2$ ip -br -4 addr show dev lan
lan@if22         UP             172.16.8.3/24 172.16.8.1/24
```

Two voices for one address. **Both** routers believe that they are the one in charge: a split brain. Each calls out from time to time "172.16.8.1 is here!", and all the computers change over to whoever called last. For a new connection it does not matter which of the two takes it, because both work. But a connection that is running dies at every change. The other router has never seen it, does not know its translation, and has another public address. That is why new attempts always work.

Why does `r2` believe that `r1` is dead? This is where most people take a wrong turn:

```text
r2$ timeout 4 tcpdump -n -c 2 -i lan vrrp
14:55:30.358928 IP 172.16.8.2 > 224.0.0.18: VRRPv2, Advertisement, vrid 8, prio 150, authtype none, intvl 1s, length 20
14:55:30.361254 IP 172.16.8.3 > 224.0.0.18: VRRPv2, Advertisement, vrid 8, prio 100, authtype none, intvl 1s, length 20
```

`r1` speaks loud and clear, once per second, and it arrives at `r2`'s card. So the cable and the switch are innocent. **But tcpdump listens in front of the firewall.** What it shows has arrived at the *card*, and not necessarily at the *program*. Compare the rules:

```text
r1$ nft list chain inet filter input | grep vrrp
		iifname "lan" ip protocol vrrp accept
r2$ nft list chain inet filter input | grep "vrrp\|counter"
		counter packets 40 bytes 1600 drop
```

On `r2`, the line for `vrrp` is missing. Somebody "tidied up", and took it for something that nobody needs. The repair:

```text
r2$ nft insert rule inet filter input iifname lan ip protocol vrrp accept
```

(`insert` puts the rule at the top. `add` would put it at the end, [behind the line that drops everything](/networking/machines/firewalls/), and nothing would change.) A few seconds later, `r2` hears that somebody with a higher priority is there, and gives the address back.

A wrong repair that would also calm things down: switch `r2` off. Then nothing breaks off any more, until the day when `r1` dies and nobody takes over.

**Remember:** a pair that watches each other needs one more thing than two single machines: the line on which they talk. If you change the firewall, ask who on this machine *listens* for something. `ss -lnt` does not show it here, because VRRP is neither TCP nor UDP. `ss -lnp` does, in two lines that begin with `???` and end with `keepalived`.

</details>

### Network 5: every second click

A second web server has been added. Since then, every second click takes ages.

<details class="check">
<summary>First hint</summary>
<p>"Every second" is an exact proportion, so something is being dealt out in turn. The balancer's log says who answered each time, and how long it took. With whom does it go wrong?</p>
</details>

<details class="check">
<summary>Second hint</summary>
<p>The new server <em>is</em> somebody's client. Its own log names the address that it calls. Stand on <code>web2</code> and call the same one. Then do the same from <code>web1</code>.</p>
</details>

<details class="solution" markdown="1">
<summary>What it was</summary>

```text
lb$ tail -n 4 /run/netcases/5/lb.access
24/Dec/2026:14:57:37 +0000 10.40.0.50 "GET / HTTP/1.1" 200 0.062s answered by 10.40.1.11:8080
24/Dec/2026:14:57:44 +0000 10.40.0.50 "GET / HTTP/1.1" 500 6.055s answered by 10.40.2.12:8080
24/Dec/2026:14:57:44 +0000 10.40.0.50 "GET / HTTP/1.1" 200 0.022s answered by 10.40.1.11:8080
24/Dec/2026:14:57:51 +0000 10.40.0.50 "GET / HTTP/1.1" 500 6.023s answered by 10.40.2.12:8080
```

One line of the log has more to say than ten opinions: it is always `web2`, and it always takes six seconds. A round number, so somebody has run out of patience. Who, and with whom?

```text
web2$ grep "no data" /run/netcases/5/web2.log | tail -n 1
no data from 10.40.7.20:9000 after 6.0 s: timed out
web2$ nc -vz -w 3 10.40.7.20 9000
nc: connect to 10.40.7.20 port 9000 (tcp) timed out: Operation now in progress
web1$ nc -vz -w 3 10.40.7.20 9000
Connection to 10.40.7.20 9000 port [tcp/*] succeeded!
```

The new server can't reach the api, and the old one can. Now look at the drawing: where is `web2`? It is not on it. And look at its address: 10.40.**2**.12. It lives in another network, and between it and the api stands `fw`:

```text
fw$ nft -a list chain inet filter forward | grep 9000
		ip saddr 10.40.1.0/24 ip daddr 10.40.7.20 tcp dport 9000 accept # handle 6
```

Only 10.40.1.0/24 may ask the api. Somebody thought of the rule from the balancer to the new server, and nobody thought of the *next* step in the chain.

```text
fw$ nft insert rule inet filter forward ip saddr 10.40.2.0/24 ip daddr 10.40.7.20 tcp dport 9000 accept
```

As narrow as the old rule: this network, this machine, this port. And `insert` again, so that it stands in front of the `drop`. With "allow everything to 10.40.7.20", the users could call the api as well, and `check` would object.

And why did "press reload" help? Because the next one in turn was `web1`. The people who looked at the new machine were right too: the program ran, and it did not crash. It waited.

**Remember:** draw the *whole* chain: who asks whom, and who does *that* one ask? A new machine needs every permission that the old one has. The question for the next one is not "does it run?" but "can it do one complete piece of work?" And one more thing would have helped here: a balancer that asks each server regularly for a real page takes the bad one out of the list by itself. See [load balancers](/networking/machines/load-balancers/).

</details>

### Network 6: my own holiday pictures

A VPN from the sofa to the office. It is connected, and it shows the wrong pictures.

<details class="check">
<summary>First hint</summary>
<p>Write the two houses next to each other, and compare the prefixes. Then ask the laptop which way it takes: <code>ip route get 192.168.1.50</code>.</p>
</details>

<details class="check">
<summary>Second hint</summary>
<p>There are two lines for the same prefix in <code>ip route</code>. Which one wins, and why? And what always wins against both?</p>
</details>

<details class="solution" markdown="1">
<summary>What it was</summary>

At home it is 192.168.1.0/24. In the office it is 192.168.1.0/24. The number 192.168.1.50 exists twice: once as the company's file server, and once as the box with the family's pictures.

```text
sofa$ ip route
default via 192.168.1.1 dev eth0
10.66.0.0/24 dev wg0 scope link
192.168.1.0/24 dev eth0 proto kernel scope link src 192.168.1.23
192.168.1.0/24 dev wg0 scope link metric 500
sofa$ ip route get 192.168.1.50
192.168.1.50 dev eth0 src 192.168.1.23 uid 0
```

The VPN has entered its line, and there is a second one that is just as long: the cable at home. If two are equally long, the smaller *metric* wins, and the line of the own card has none, which counts as 0. So the packet stays in the living room. The tunnel is fine and was never asked. The wiki, .60, does not exist at home, so there comes "No route to host" after three seconds. In the café, the network had another number, and everything worked.

For today, use the rule that always wins: the longer prefix. One line for each server that Noor needs, for exactly this one address:

```text
sofa$ ip route add 192.168.1.50 dev wg0
sofa$ ip route add 192.168.1.60 dev wg0
sofa$ curl http://192.168.1.50/
<h1>Company files</h1>
```

The price: Noor's own pictures are now out of reach, until these two lines are gone again. Two houses with the same number can't be reached at the same time.

And for the company? The real repair is another prefix for the *office*, one that nobody has at home. Not 192.168.0, .1, .2, .178, and not 10.0.0. Something like 10.83.44.0/24. It is a weekend's work, and it never has to be done again. Until then, a second set of addresses for the servers, translated at the VPN's end, is a crutch that works.

**Remember:** "connected" says that the tunnel stands. It does not say that anything goes *through* it. `ip route get` is the first question with every VPN.

</details>

### Network 7: the account is locked

Four architects, one switch, and an account that is locked again and again.

<details class="check">
<summary>First hint</summary>
<p>"One of us keeps typing the old password." This is a guess, and there is somebody who knows. The server with the drawings writes down <em>who</em> has asked. How many people work at two-second intervals?</p>
</details>

<details class="check">
<summary>Second hint</summary>
<p>You know the address. Now find the device behind it, and the socket that it is plugged into. And before you write a rule: on which machine does a packet from this device to the server <em>really pass by</em>? Put your finger on the drawing and follow the way.</p>
</details>

<details class="solution" markdown="1">
<summary>What it was</summary>

```text
lena$ curl -s -u office:gable26 http://172.20.5.10/
<h1>Locked</h1>the account 'office' is locked: too many wrong passwords
plans$ tail -n 4 /run/netcases/7/plans.log
08:34:59 172.20.5.61 account office, WRONG password -> locked
08:35:01 172.20.5.61 account office, WRONG password -> locked
08:35:03 172.20.5.61 account office, WRONG password -> locked
08:35:04 172.20.5.21 account office, right password -> locked
```

The last line is Lena, with the right password, and she is locked out as well. The others come every two seconds from 172.20.5.61. This isn't a person. And .61 is on no list. Two others know it, the recorder and the switch:

```text
recorder$ grep -n "http://" /run/netcases/7/recorder.py
8:            last[:] = [time.time(), urllib.request.urlopen("http://172.20.5.61/picture", timeout=2).read().decode()]
plans$ ip neigh show 172.20.5.61
172.20.5.61 dev eth0 lladdr 06:3c:d9:48:b0:79 REACHABLE
sw$ bridge fdb show br br0 | grep 06:3c:d9:48:b0:79
06:3c:d9:48:b0:79 dev camera master br0
```

It is the **camera**. A camera does not want any drawings. Somebody else is using it. But the router lets nobody in, and this sentence is even true. So how did they come in? Ask the router with whom the camera talks:

```text
edge$ conntrack -L -p tcp 2> /dev/null | grep 172.20.5.61
tcp      6 431987 ESTABLISHED src=172.20.5.61 dst=203.0.113.99 sport=56668 dport=443 src=203.0.113.99 dst=198.51.100.34 sport=443 dport=56668 [ASSURED] mark=0 use=1
```

Read the direction. The camera has called *out*, to 203.0.113.99, port 443. The router allows that, and it lets the answers in, because they belong to a call from inside. Whoever sits at the other end can say through this open line what the camera should do next. **"Nobody gets in from outside" doesn't help if something inside opens the door.** How the first program got onto the camera we don't know: perhaps through its factory password, or it came with it from the shop.

**The first idea is a rule on the router.** Try it, because this mistake is made everywhere:

```text
edge$ nft insert rule inet filter forward ip saddr 172.20.5.61 counter drop
edge$ nft list chain inet filter forward | grep drop
		ip saddr 172.20.5.61 counter packets 0 bytes 0 drop
plans$ tail -n 2 /run/netcases/7/plans.log
08:35:05 172.20.5.61 account office, WRONG password -> locked
08:35:07 172.20.5.61 account office, WRONG password -> locked
camera$ nc -vz -w 2 172.20.5.10 80
Connection to 172.20.5.10 80 port [tcp/http] succeeded!
```

The counter stands at 0, and the wrong passwords go on. (Wait half a minute, and it has counted a few packets after all. Those are the camera's calls to the outside. They do pass here, and the passwords never do. Take the rule out again afterwards. The one that you need covers both, and in a year nobody will know what this one was for.) Now look at the drawing again. The camera and the server are plugged into the same switch, and in the same prefix. The camera asks with ARP for the server's hardware address and sends the frame straight to it. It never passes the router. **A firewall only sees what goes through it.** In a network with one switch for everything, nothing between two neighbours goes through it. This is what people mean by a *flat* network.

So the rule belongs where the frames do pass by: on the switch, at the camera's socket. What does the camera need? The recorder fetches its pictures. That is all.

```text
sw$ nft add table bridge guard
sw$ nft add chain bridge guard ports "{ type filter hook forward priority 0; }"
sw$ nft add rule bridge guard ports iifname camera oifname != recorder counter drop
sw$ nft list table bridge guard
table bridge guard {
	chain ports {
		type filter hook forward priority 0; policy accept;
		iifname "camera" oifname != "recorder" counter packets 10 bytes 552 drop
	}
}
```

What comes in at the socket `camera` may go out only at the socket `recorder`. This covers everything at once: the drawings, the other computers, and the line to the outside, because the way to the router is closed too. The recorder still gets its pictures. And after twenty seconds without a wrong password, the lock opens by itself.

```text
$ sudo ./netcases.sh 7 check
  (this takes up to half a minute)
  works        Lena opens the drawings
  works        they stay open for ten seconds more
  works        Omar sees the door, on the recorder
  works        Lena has the internet
  closed       the camera can't reach the drawings
  closed       the camera can't reach Lena's computer
  closed       the camera can't reach the outside
Everybody can work.
```

Two half repairs are tempting. A rule on the *server* that blocks .61: the drawings open, and the camera goes on with Lena's computer. And pulling the camera's plug: quick, and as first aid it is right. But then the picture of the door is gone, and next week somebody will plug it in again.

**It isn't over yet.** The camera itself still belongs to somebody else. Take it off the wall, reset it, put the newest software on it, and give it a password of its own. If the maker no longer offers new software, throw it away. Then look through the logs: did one of its attempts ever succeed? And change the password `gable26` in any case: it goes over the wire unprotected (`http`, not `https`), and a stranger has been sitting in this network for days.

**Remember:** devices that nobody looks after need a socket from which they can reach only what they need. Not when they become suspicious, but on the day when they are screwed to the wall. The whole way there is in [Who May Talk to Whom](/networking/design/who-may-talk-to-whom/).

</details>

### Network 8: the attack from the school

A page for renting rooms, and an address from which nearly everything comes.

<details class="check">
<summary>First hint</summary>
<p>"It comes from one address, so it is one attacker." Look at the drawing: how many computers can stand behind 198.51.100.7? Count the lines in the log of <code>door</code> not by address, but by something else that is written there.</p>
</details>

<details class="check">
<summary>Second hint</summary>
<p>You need a rule that hits only <em>one</em> of the callers behind the address. In what way do its questions differ from those of the pupils? In nginx, <code>limit_req</code> counts by a key, and you choose the key. A question whose key is empty is not counted at all.</p>
</details>

<details class="solution" markdown="1">
<summary>What it was</summary>

```text
guest$ curl -s -o /dev/null -w '%{http_code} after %{time_total} s\n' -A Mozilla/5.0 http://203.0.113.10/
200 after 5.070530 s
door$ cut -d' ' -f3 /run/netcases/8/door.access | sort | uniq -c
      5 192.0.2.50
    102 198.51.100.7
door$ cut -d'"' -f2,4 /run/netcases/8/door.access | sort | uniq -c
     13 GET / HTTP/1.1"Mozilla/5.0
     97 GET /free?day=all HTTP/1.1"HallBoard/0.9
```

Five seconds for a small page, half a minute after the start. It becomes ten later. (Sometimes two more lines are written between two commands, so the sums differ a little.)

The first count is the one from the complaint: one address, nearly everything. The second count shows more: **two kinds of callers.** People with a browser look at the page now and then. And something that calls itself `HallBoard/0.9` asks for *all* rooms on *all* days, 97 times. This question costs the app ten times as much as the others.

Behind the school's address there is NAT, so all of them have the same sender. Only the school's router can still tell them apart:

```text
school$ conntrack -L -p tcp 2> /dev/null | grep -o '^.*dport=80 ' | grep -o 'src=[0-9.]*' | sort | uniq -c
      5 src=10.9.0.21
      4 src=10.9.0.22
    128 src=10.9.0.77
```

Three machines. Two are pupils, and .77 is the board in the hall that shows the free rooms. So the "attack" is a program with a mistake in it:

```text
board$ head -n 4 /run/netcases/8/board.py
# the board in the hall of the school: which rooms are free? Version 0.9, since today
import threading, time, urllib.request
PAUSE = 200 / 1000                                 # ask again after 200 ... seconds?
```

It should ask every 200 *seconds*. It asks every 200 *milliseconds*. Nobody wants to harm anybody. And it makes no difference for the app: two questions of half a second at a time are four in a second, and five come.

**Why is the block wrong?** Because it hits the address, and a school lives there. At other addresses there are whole towns: mobile phone providers put thousands of customers behind one. A limit *per address* is softer, but it has the same mistake. Try it, two per second with five in reserve:

```nginx
limit_req_zone $binary_remote_addr zone=caller:1m rate=2r/s;   # in front of "server {"
limit_req zone=caller burst=5 nodelay;                         # in "location / {"
```

```text
$ sudo ./netcases.sh 8 check
  (this takes up to half a minute)
  works        a guest gets the page, five times, each time quickly
  DOES NOT     a class of twelve in the school gets it, all in the same second
  works        the board in the school still gets an answer now and then
Not healthy yet.
```

A teacher says "now everybody open the page", and ten of the twelve get an error. The board sits behind the same address, and it has already used up what this address is allowed.

So we count not the address, but the caller who stands out. In `door.conf`, in front of `server {`, and one line in it:

```text
door$ sed -n '/map/,$p' /run/netcases/8/door.conf
  map $http_user_agent $greedy {
    default      "";
    ~^HallBoard  $binary_remote_addr;
  }
  limit_req_zone $greedy zone=greedy:1m rate=12r/m;
  limit_req_status 429;
  server {
    listen 80;
    limit_req zone=greedy;
    location / { proxy_pass http://10.30.0.5:8000; }
  }
}
door$ nginx -t -c /run/netcases/8/door.conf
nginx: the configuration file /run/netcases/8/door.conf syntax is ok
nginx: configuration file /run/netcases/8/door.conf test is successful
```

Read it slowly. `map` makes a new word, `$greedy`, from the name with which the caller introduces itself. For everybody it is empty, and only for the board it is the address. `limit_req_zone` counts by this word, and **an empty word is not counted**. So the people have no limit at all, and the board gets one answer every five seconds. All others are sent away with `429 Too Many Requests`, *before* they reach the app.

```text
door$ nginx -s reload -c /run/netcases/8/door.conf
2026/12/29 08:34:58 [notice] 26597#26597: signal process started
guest$ curl -s -o /dev/null -w '%{http_code} after %{time_total} s\n' -A Mozilla/5.0 http://203.0.113.10/
200 after 0.089504 s
door$ grep HallBoard /run/netcases/8/door.access | tail -n 40 | cut -d'"' -f3 | cut -d' ' -f2 | sort | uniq -c
      2 200
     38 429
$ sudo ./netcases.sh 8 check
  (this takes up to half a minute)
  works        a guest gets the page, five times, each time quickly
  works        a class of twelve in the school gets it, all in the same second
  works        the board in the school still gets an answer now and then
  closed       a program that asks without a pause no longer gets all it wants
Everybody can work.
```

Five seconds have become 0.09. About one in twenty questions of the board gets through, and that is still far more often than it needs.

Then ring the school, with the line from the log in your hand. They can repair the pause in a minute. But leave your limit in place: the next program with this mistake is being written somewhere right now.

**And what if somebody does it on purpose?** Then this rule falls within a minute, because the name `HallBoard` is only what the caller *says* about itself. Against that you need something that is harder to change: a session after a login, the cost of a question, or a waiting room for everybody. [Too Many Guests](/networking/machines/too-many-guests/) shows the whole row of defences, and in which order you build them.

**Remember:** an address is not a person. Before you block one, ask who else lives there.

</details>

## Practise

<details class="check">
<summary>In all eight stories, people had concluded something from a true sentence that does not follow from it. Which sentence was it in each, and what would have been the right conclusion?</summary>
<p>1: "Port 80 is open, so it is the program." Right: the first two packets get through, and nothing is said about the third. 2: "The internet works, so it is not my computer." Right: her computer is in <em>some</em> network. 3: "The app answers, so it is the network." Right: it answers <em>him</em>. Whom does the proxy ask? 4: "Both lines are clean." Right: then it is something that both use. 5: "The program runs and has not crashed." Right: it has not failed, it is waiting. 6: "It says connected." Right: the tunnel stands. 7: "The router lets nobody in, so it is one of us." Right: nobody is let in who <em>knocks</em>. The camera has called them. 8: "One address, so one attacker." Right: one <em>house</em>.</p>
</details>

<details class="check">
<summary>Which of the first six would you have found with a ping, and which not?</summary>
<p>With a ping alone, number 2: Mia can't ping the plotter. And one half of number 6: a ping to the wiki says "From 192.168.1.23 … Destination Host Unreachable", and this is Noor's own laptop. So it has looked for the wiki at home. In 1, 3 and 5, everybody answers. In 4, both routers answer, so it looks perfect. And the other half of 6, 192.168.1.50, answers cheerfully, and it is the wrong machine. A ping never tells you <em>who</em> has answered.</p>
</details>

<details class="check">
<summary>Build number 5 once more, and this time repair it wrongly on purpose: <code>nft insert rule inet filter forward ip daddr 10.40.7.20 accept</code>. What does <code>check</code> say, and why is that not only fussy?</summary>
<p>"OPEN: a user reaches the api directly, past the web server". The clicks work, and at the same time every user can now ask the api past the web server, with its passwords, limits and logs. A repair that opens too much is a new fault, and nobody will call you about this one.</p>
</details>

<details class="check">
<summary>Now you. Take one of the eight, and change something in it on the command line so that there is another fault. Give it to a colleague, or to yourself in a week.</summary>
<p>Good ones: a wrong prefix length on one side of a cable. A default route on a server that points to the wrong router. MTU 1400 on one cable. First write down the one command that shows your fault, and run it before and after you put it in: it must work before, and fail after. The same command proves the repair. (<code>check</code> only knows the old complaint, so it can't judge a fault of your own.) Whoever can build a fault that is hard to find has understood where faults live.</p>
</details>

## Check yourself

<details class="check">
<summary>tcpdump shows that a packet has arrived at a machine. The program there says that it has got nothing. Who may be lying?</summary>
<p>Nobody. tcpdump sits directly behind the card, in front of the firewall. A rule in <code>input</code> can still throw the packet away. Other reasons: the packet is for another address, the program listens on another one, or the way back is missing and <code>rp_filter</code> has sorted it out.</p>
</details>

<details class="check">
<summary>Why can the way there and the way back be different, and when does it hurt?</summary>
<p>Because every router decides alone, and only by the destination. It is normal in the internet, and IP does not mind. It hurts as soon as somebody on <em>one</em> of the two ways has a memory: a firewall with <code>ct state</code>, or NAT. That one sees half a conversation.</p>
</details>

<details class="check">
<summary>You have repaired something, and now something else does not work that worked before. Is your repair wrong?</summary>
<p>Perhaps, but not necessarily. In number 2 the right first step made things worse, because there was a second fault behind the first. Ask whether the new picture fits your idea of the network. If it does, go on. If it does not, put it back, and look again.</p>
</details>

<details class="check">
<summary>In networks 7 and 8, the first idea was a block, and both times it was in the wrong place. What was wrong with each?</summary>
<p>In 7 the rule was on a machine that the packets never pass: neighbours on one switch talk to each other directly, and the router sees nothing of it. In 8 the block was in the right place and hit the wrong ones: it recognised the caller by an address that a whole school shares. So ask two questions before every block. Does the traffic <em>pass by</em> here? And <em>who else</em> does the rule hit?</p>
</details>
