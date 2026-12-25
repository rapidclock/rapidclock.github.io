---
title: "Networks you have never seen"
kind: playbook
description: Six small networks that are not the lab's office, each with a drawing, a complaint and one fault. A clinic, a factory, containers, two routers, a data centre and a VPN. Read, find, repair, prove.
level: Advanced
time: 4 h
prereqs:
  - /networking/diagnosis/map-a-network/
  - /networking/diagnosis/case-files/
  - /networking/design/topologies/
next:
  - /networking/diagnosis/final-challenge/
---

## The situation

By now you know the lab's office as you know your own kitchen. If something is wrong there, your hand finds the place by itself. That is good, and it is also a danger. Do you know *networks*, or do you know *this* one?

There is only one way to find out. Here are six others. Nothing in them comes from the lab: other addresses, other machines, other people. Each has a drawing, a complaint, and one fault. And each fault is one that people really have, and that has cost somebody a weekend.

## The way through

### Get the six networks

One script builds them, one at a time. Do not read it, because the faults are written in it.

```bash
curl -O https://rapidclock.github.io/assets/labs/netcases.sh
chmod +x netcases.sh
sudo apt install -y keepalived wireguard-tools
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
2. **Write down what the people say, in two columns:** what they have *seen*, and what they *conclude* from it. "Ping works" was seen. "So it is the program" was concluded. In all six stories, the first column is true and the second is wrong.
3. **Make the fault appear** with one command.
4. **Cut in the middle**, as always.
5. **Repair as little as possible.** One or two lines are enough each time (in number 2 it is four). If you need ten, you are repairing something that was not broken.
6. **`check`**, and then the question that is not in the script: how do we prevent the next one?

Allow yourself 45 minutes for each, and take them on six different days. If you are stuck, there are two hints. The first tells you *where to look*, the second *what to compare*.

### Network 1: the white page

A clinic with two houses. In the north house, the patient records don't open.

<details class="check">
<summary>First hint</summary>
<p>"Port 80 is open", they say, and they are right: <code>nc -vz</code> succeeds. So a connection can be made, and then the page does not come. Between these two there is not much that can happen. Follow the way there, and separately the way back.</p>
</details>

<details class="check">
<summary>Second hint</summary>
<p>Compare the second line of a traceroute from <code>desk-n</code> with the one from <code>desk-s</code>. Then ask <code>core</code> which way it uses for the answer. And then think about what a firewall believes that sees only one half of a conversation.</p>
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

46 packets thrown away as `invalid`. That explains everything that people saw. Ping works, because echo requests are allowed without any memory. `nc -vz` succeeds, because the `SYN` gets through on one way and its answer comes back on the other. And the page stays white, because the first packet with *content* dies.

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

A wrong repair that would also work: a rule on the router that lets the workshop into the office. Then Mia can plot, and so can every machine in the workshop. `check` notices it.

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

## Practise

<details class="check">
<summary>In all six stories, people had concluded something wrong from something true. Which sentence was it in each, and what would have been the right conclusion?</summary>
<p>1: "Port 80 is open, so it is the program." Right: three small packets get through, and nothing is said about the fourth. 2: "The internet works, so it is not my computer." Right: her computer is in <em>some</em> network. 3: "The app answers, so it is the network." Right: it answers <em>him</em>. Whom does the proxy ask? 4: "Both lines are clean." Right: then it is something that both use. 5: "The program runs and has not crashed." Right: it has not failed, it is waiting. 6: "It says connected." Right: the tunnel stands.</p>
</details>

<details class="check">
<summary>Which of the six would you have found with a ping, and which not?</summary>
<p>With a ping alone, only number 2: Mia can't ping the plotter. In 1, 3 and 5, everybody answers. In 4, both routers answer, so it looks perfect. And in 6, 192.168.1.50 answers cheerfully, and it is the wrong machine. A ping never tells you <em>who</em> has answered.</p>
</details>

<details class="check">
<summary>Build number 5 once more, and this time repair it wrongly on purpose: <code>nft insert rule inet filter forward ip daddr 10.40.7.20 accept</code>. What does <code>check</code> say, and why is that not only fussy?</summary>
<p>"OPEN: a user reaches the api directly, past the web server". The clicks work, and at the same time every user can now ask the api past the web server, with its passwords, limits and logs. A repair that opens too much is a new fault, and nobody will call you about this one.</p>
</details>

<details class="check">
<summary>Now you. Take one of the six, and change something in it on the command line so that there is another fault. Give it to a colleague, or to yourself in a week.</summary>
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
