---
title: "It does not connect"
kind: playbook
description: The most common complaint of all, as a path with five gates. The message tells you at which one to begin, and one command per gate tells you whether to go on.
level: Intermediate
time: 60 min
prereqs:
  - /networking/diagnosis/the-method/
  - /networking/tools/netcat/
  - /networking/tools/tcpdump/
next:
  - /networking/diagnosis/slow/
  - /networking/diagnosis/intermittent/
---

## The situation

A program wants to talk to a server and can't. It might be the shop, a database, SSH, a printer. The complaint always sounds the same, and there are a hundred possible causes.

But there are only **five gates**, and every connection passes them in the same order:

1. The **name** becomes a number.
2. The first packet **gets there**.
3. The **port** is open.
4. Both sides agree on **encryption**.
5. The **program** says something useful.

Whoever fails at gate 2 never gets to gate 4. So find the first gate that stays shut. Everything before it is fine, and everything behind it does not matter yet.

## The way through

### Let the message choose the gate

| You see | It has passed | Begin at |
| --- | --- | --- |
| "Could not resolve", "Name or service not known" | nothing | Gate 1 |
| "Connection timed out", "No route to host", "Network is unreachable" | 1, if the number is the right one | Gate 2. (With `https`, `curl` says "Connection timed out" to a silence at gate 4 too. If `nc -vz` says "succeeded", begin there) |
| "Connection refused" | 1 and 2 | Gate 3 |
| `curl: (7) Failed to connect to … after 3 ms` | look at the reason | Add `-v`, and `curl` names it. "Connection refused" is gate 3. "No route to host" and "Network is unreachable" are gate 2, even after a few milliseconds |
| Anything with *certificate*, *SSL*, *TLS* | 1, 2 and 3 | Gate 4 |
| A web page with an error number, "Permission denied" after a login, a login that fails | 1 to 4 | Gate 5. (If `nc` says "Permission denied", a firewall has refused you over IPv6: gate 2) |
| "It just hangs" | unknown | `curl -v` or `nc -vz`, then this table again |

`curl -v` walks through all five and says at each one what happened. One look at where its output ends often saves everything else.

### Gate 1: does the name lead to the right number?

```bash
# what the programs on this machine get
getent ahosts web.harbor.example
# the same on a Mac
dscacheutil -q host -a name web.harbor.example
# what the name server says
dig +short web.harbor.example A web.harbor.example AAAA
```

- **No number from either.** Ask another name server, and this time without `+short`: `dig NAME @1.1.1.1` (in the lab, `@192.0.2.53`). There are three usual endings:
  - It gives you a number. Then your own name server is the problem.
  - It says `status: NXDOMAIN`. That is an answer too: this name does not exist, at least not in public. Look for a typing error, or for a domain that nobody has paid for. (Only the name servers of a company know its internal names, such as `files.harbor.internal`. A foreign one says NXDOMAIN to them even if all is well.)
  - It is silent as well: `timed out`. Then nothing is said about the name. Either DNS is blocked on the way (`ping 192.0.2.53` works, and `dig` does not), or you have no network at all: gate 2.
- **They differ.** There is a line in `/etc/hosts`, or a remembered answer, or a VPN with its own name server.
- **There is a number, but is it the right one?** This is the question that people forget. A record that was not changed after a move leads you perfectly to a machine that no longer exists.
- **There are two numbers**, one with colons. Then there are two ways, and each can be broken by itself. From here on, test with `-4` and with `-6`.

**The repair.** Your own computer: put the right name server back, `nameserver …` in `/etc/resolv.conf` or in the network settings ([nmcli](/networking/tools/nmcli/)). A wrong number: change the record **and** its serial number, and wait until the old answer has run out ([DNS](/networking/services/dns/)). Blocked: delete the rule on the router ([nft](/networking/tools/nft/)).

### Gate 2: does the first packet get there?

This is the hard one, because the answer is often silence. Go through it in this order:

**First, look at yourself.** `ip route get 192.0.2.80`. Is there a `via`, is it the right router, and is the sender's address (`src`) one that the other side can answer to? With a VPN there is often a surprise here.

**Then see whether the machine answers to anything.** `ping`, and another port:

```bash
ping -c 3 192.0.2.80
nc -vz -w 3 192.0.2.80 80
nc -vz -w 3 192.0.2.80 443
```

| Ping | Another port | Your port | So it is |
| --- | --- | --- | --- |
| yes | yes | silence | A **filter** for this port, on the way or on the server. More rarely, the program on this port hangs, and its queue is full |
| yes | refused | silence | The same, even clearer: only yours is treated differently |
| no | yes | silence | A filter, and ping is blocked too. That is normal |
| no | no | silence | The way, or the machine is off, or a filter lets nothing in, as often in a [cloud](/networking/machines/cloud-networks/). Go on with traceroute |

**Then find out where it stops.** Traceroute, and with the port that you really need, because a filter lets pings through and stops the rest:

```bash
sudo traceroute -n -T -p 443 192.0.2.80
# on a Mac
sudo traceroute -n -e -P tcp -p 443 192.0.2.80
```

This is how it looks with `break firewall`, first with the port that fails and then with one that works:

```text
laptop$ traceroute -n -T -p 443 -m 6 -q 1 192.0.2.80
traceroute to 192.0.2.80 (192.0.2.80), 6 hops max, 60 byte packets
 1  192.168.10.1  4.514 ms
 2  *
 3  *
 4  *
 5  *
 6  *
laptop$ traceroute -n -T -p 80 -m 6 -q 1 192.0.2.80
traceroute to 192.0.2.80 (192.0.2.80), 6 hops max, 60 byte packets
 1  192.168.10.1  1.196 ms
 2  203.0.113.1  12.910 ms
 3  198.51.100.2  48.986 ms
 4  192.0.2.80  50.388 ms
```

Who is guilty, if the last answer comes from 192.168.10.1? **The last one that answers, or the next one.** A router answers traceroute *before* it looks at its rules for passing on. So its own firewall may have swallowed the packet (as here), or it was sent on properly and died one station further. Look at both: `tcpdump` on the last one that answers shows whether the packet leaves it.

**And in the end, listen in two places.** Everything up to here was a guess about silence. If you can get to both ends, two windows with tcpdump decide it:

```bash
sudo tcpdump -ni any host 192.0.2.80 and tcp port 443
```

In the lab, one small script does all of it: it listens at both ends, makes one call, and prints what each end has seen. Save it as `listen.sh` next to `netlab.sh`:

```bash
#!/bin/bash
# listen.sh: one call from the laptop to the web server, seen from both ends
run="sudo ./netlab.sh run"
for who in laptop web; do
  $run $who timeout 6 tcpdump -l -t -n -i eth0 tcp port 443 > $who.txt 2> /dev/null &
done
sleep 1.5; $run laptop nc -vz -w 3 192.0.2.80 443; wait
for who in laptop web; do echo "== $who"; cut -d, -f1 $who.txt; done
```

This is what it prints with `sudo ./netlab.sh break return-route`:

```text
$ bash listen.sh
nc: connect to 192.0.2.80 port 443 (tcp) timed out: Operation now in progress
== laptop
IP 192.168.10.20.34342 > 192.0.2.80.443: Flags [S]
IP 192.168.10.20.34342 > 192.0.2.80.443: Flags [S]
IP 192.168.10.20.34342 > 192.0.2.80.443: Flags [S]

== web
IP 203.0.113.2.34342 > 192.0.2.80.443: Flags [S]
IP 192.0.2.80.443 > 203.0.113.2.34342: Flags [S.]
IP 203.0.113.2.34342 > 192.0.2.80.443: Flags [S]
IP 192.0.2.80.443 > 203.0.113.2.34342: Flags [S.]
IP 203.0.113.2.34342 > 192.0.2.80.443: Flags [S]
IP 192.0.2.80.443 > 203.0.113.2.34342: Flags [S.]
```

At the laptop there is only `[S]`, and again, and again. From here you cannot know more. But at the server, in the same seconds, `[S]` arrives, and `[S.]` goes out. The server is working. **The way there is fine, and the way back is broken.** Nobody would have found that from the laptop.

As long as there is no connection, this picture nearly always has one of five shapes. (Two are rare. Nothing at either end: your computer doesn't even reach its own router, so no packet has left it. A single `S` and then nothing: somebody has refused with an ICMP message, which this filter does not show. Read what `nc` says.)

| At the client | At the server | The fault is |
| --- | --- | --- |
| `S S S` | nothing | On the way there |
| `S S S` | `S`, `S.`, `S`, `S.` | On the way back |
| `S S S` | `S S S` | On the server: its firewall drops, its queue is full, or it knows no way back to you |
| `S`, `R.` | `S`, `R.` | At gate 3: nobody is listening |
| `S`, `R.` | nothing | Somebody **in between** has answered in the server's name: a firewall. (In your own network it can also be [a second machine with the same address](/networking/diagnosis/intermittent/)) |

In the third shape, one question on the server separates the reasons: `ip route get 203.0.113.2`, with the address that it has seen as the sender. If it says "Network is unreachable", the server would like to answer and does not know where to. If it names a way, look at the server's own firewall with `nft list ruleset`. If there is no rule either, look at the queue with `ss -ltn`: when `Recv-Q` has reached `Send-Q`, the program doesn't take any more calls.

And look at the **sender's address** when it arrives at the server. If it is still a private one such as 192.168.10.20, the [NAT](/networking/ip/nat/) has not done its work, and the answer goes into the void.

#### Connected, and then silence

There is a harder case. `nc` says "succeeded", and then nothing comes. The first three packets have passed, so the way is fine in both directions, and still the conversation dies. Two causes look the same from your chair, and the server's window tells them apart. The laptop asks for a large file: `curl -4 -m 10 -o /dev/null http://192.0.2.80/big.bin`, after `sudo ./netlab.sh break mtu`. (With names in place of the addresses, only the flags and the length, and without a few packets of `length 2896`. Those are two in one, before the card cuts them.)

```text
== laptop                         == web
laptop > web  [S]                 laptop > web  [S]
web > laptop  [S.]                web > laptop  [S.]
laptop > web  [.]                 laptop > web  [.]
laptop > web  [P.] length 80      laptop > web  [P.] length 80
web > laptop  [.]                 web > laptop  [.]
                                  web > laptop  [.] length 1448
                                  web > laptop  [.] length 1448
                                  web > laptop  [.] length 1448
```

The question has arrived. The server repeats a **full-size** packet, and it never reaches the laptop. Small ones pass, large ones don't: this is the [packet size](/networking/diagnosis/intermittent/). And now the other one. The lab has no fault of its own for it, but one rule on the office router imitates it (after `fix`): `gw$ nft 'insert rule inet filter forward ip daddr 192.0.2.80 tcp flags & syn == 0 drop'`. Then ask for a page, `curl -4 -m 4 http://192.0.2.80/`:

```text
== laptop                         == web
laptop > web  [S]                 laptop > web  [S]
web > laptop  [S.]                web > laptop  [S.]
laptop > web  [.]
laptop > web  [P.] length 73
laptop > web  [P.] length 73
laptop > web  [P.] length 73
web > laptop  [S.]                web > laptop  [S.]
```

The question is only 73 bytes long, and it never arrives. The server doesn't even know that the connection stands, and repeats its `S.` So somebody in between has let the *first* packet pass and stops everything after it. That is what a firewall with a memory does if it sees **only one half of the conversation**: the way there leads through it, and the way back doesn't. It has never seen the `S.`, so the third packet makes no sense to it, and it throws it away as `invalid`. Draw both ways, there and back, with `ip route get` on every router. They must pass the same firewall, or none.

| At the client | At the server | The fault is |
| --- | --- | --- |
| Connected, asks, waits | The question arrives, and a packet of 1448 bytes is repeated | The packet size, on the way back |
| Connected, asks, repeats the question | The question never arrives, and `S.` is repeated | A firewall that sees only one half. Two different ways |
| Connected, asks, waits | The question arrives, and nothing is sent | The program is thinking: gate 5 |

**The repair** belongs to the place that you have found. On the way there or in between: the rule, on the router that has it. On the way back: the missing route, on the last router that still has the answer. On the server: its rule or its default route. The commands are on the pages about [nft](/networking/tools/nft/) and [ip](/networking/tools/ip/), and you will need them in the exercise below.

### Try it with a simulated network

{% include viz.html type="packet-walk" what="tcp" fault="back" title="Where does the first packet die?" %}

1. The return route is missing. Watch how far the first packet gets, and where the answer ends.
2. Choose **Router forgot to translate addresses**. Compare the sender's address at the web server with before.
3. Choose **Router drops the traffic silently**. What would tcpdump show on the laptop in all three cases? The same. That is why you need the second window.

### Gate 3: is anybody listening?

"Refused" means that you are nearly there. Go to the server and look:

```bash
sudo ss -ltnp
# on a Mac
sudo lsof -nP -iTCP -sTCP:LISTEN
```

- **The port is not in the list.** The program is not running. Read its log before you start it again: `journalctl -u nginx -n 30`, and then `sudo systemctl start nginx`. (In the lab it is `sudo ./netlab.sh start nginx`.)
- **It says `127.0.0.1:443`.** It listens only for its own machine. Set it to `0.0.0.0` or `[::]` in its settings, and **restart** the program. For nginx, a reload is not enough here. (Try it: `sudo ./netlab.sh break localhost-only`. The settings of the lab's nginx are in `/run/netlab/nginx.conf`, and `sudo ./netlab.sh restart nginx` is the restart. There are four such addresses in it, two for each port, all in one line. `check` doesn't try all of them, so look yourself: `ss -ltn` has to show four lines with `0.0.0.0` or `[::]`.)
- **It says `0.0.0.0:443`, and you are still refused.** Then look for `[::]:443` in the list. If it is missing, whoever comes over IPv6 is refused. (`curl -4` and `curl -6` show it.) If both are there, you are not talking to this machine. Check the number, a port forwarding, a load balancer. Or there is a rule with `reject with tcp reset`.
- **In a container** the program sees its own network, not yours. Is the port published? If it says `127.0.0.1` inside the container, publishing does not help. See [container networks](/networking/machines/container-networks/).

Test **on the server itself** too, once with `127.0.0.1` and once with the server's real address. If the first works and the second does not, you have the case from above.

### Gate 4: do they agree on encryption?

The network is finished with its work here. There are only a few causes:

```bash
name=web.harbor.example
openssl s_client -connect $name:443 -servername $name -verify_hostname $name </dev/null
```

Expired, wrong name, one certificate missing in the middle, unknown authority: all of them stand in the line `Verify return code`. (Do not leave out `-verify_hostname`. Without it, openssl does not compare the name at all and says `0 (ok)` to a certificate that belongs to somebody else.) An expired certificate has to be renewed, and then the server has to be told: `systemctl reload nginx`. A missing one in the middle has to be added to the server's file. Details are under [openssl](/networking/tools/openssl/). If it says `no peer certificate available`, no certificate came at all, and the `0 (ok)` below it means nothing. With `wrong version number` above it, this port doesn't speak TLS. Otherwise the two have no version or method in common, which happens with very old devices. Or the first large packet did not get through: then read about the [packet size](/networking/diagnosis/intermittent/).

### Gate 5: what does the program say?

You are talking to each other. From here on, the answer is in the program's log and no longer in the network. But three times, the cause is still "something in between":

- **The answer comes from another program than you think.** `curl -v` shows the line `Server:`, and `via`. A proxy, a balancer, or the login page of a hotel.
- **502 and 504** mean that a balancer has the same trouble with the server behind it. Go to the balancer and start again at gate 1.
- **It depends on where you come from.** Many services have a list of permitted addresses, and since the change of provider you have another one. `curl -4 https://ifconfig.me` shows how the world sees you, and with `-6` how it sees you over IPv6.

### The usual suspects

If you have no time at all, start with what is most frequent. In an office or a data centre it is roughly this order:

1. The program is not running, or it listens only on `127.0.0.1`.
2. A firewall: on the server, on the way, or the *security group* of a [cloud](/networking/machines/cloud-networks/). Has somebody "tidied up"?
3. The name leads to the old address.
4. You are not where you think: guest Wi-Fi, VPN switched off, or a VPN that has the same private addresses as your home network.
5. The certificate.
6. A route is missing, and nearly always the one **back**.

## Practise

### Six silences, six repairs

Now without help. This script hides one of six faults. In all of them, `https://web.harbor.example/` does not open over IPv4. Save it as `hide-connect.sh` next to `netlab.sh`, and run it with `bash hide-connect.sh`:

```bash
on() { sudo ./netlab.sh run "$@"; }
sudo ./netlab.sh fix > /dev/null 2>&1
new='{ type filter hook input priority 0; }'
way='{ type filter hook forward priority -1; }'
{ case $((RANDOM % 6)) in
0) on gw nft insert rule inet filter forward ip daddr 192.0.2.80 tcp dport 443 drop ;;
1) on isp2 ip route del 203.0.113.0/29 ;;
2) on web nft add table ip oops; on web nft add chain ip oops in "$new"
   on web nft add rule ip oops in tcp dport 443 drop ;;
3) on web ip route del default ;;
4) sudo ./netlab.sh stop nginx ;;
5) on gw nft add table ip oops; on gw nft add chain ip oops in "$way"
   on gw nft add rule ip oops in ip daddr 192.0.2.80 tcp dport 443 reject with tcp reset ;;
esac; } > /dev/null 2>&1
echo "Something is broken."
```

1. Which **gate** is it? One command on the laptop tells you.
2. Run `bash listen.sh`. Which **shape** is it, and who has the fault?
3. Look at this one machine, and say what is wrong **before** you change anything.
4. Repair it with one command, and prove it: `bash listen.sh`, then `sudo ./netlab.sh check`.

Do it until you have seen all six. The first will take you ten minutes, and the last one a minute.

<details class="solution" markdown="1">
<summary>The six pictures, and their repairs</summary>

**Laptop `S S S`, web nothing.** The first packet gets lost on the way there. Who can it be? Not everybody on the way, because `ping` gets through. So it is somebody who knows ports, and `sudo traceroute -T -p 443` ends behind our router.

```text
gw$ nft -a list chain inet filter forward | grep 443
		ip daddr 192.0.2.80 tcp dport 443 drop # handle 8
gw$ nft delete rule inet filter forward handle 8
```

**Laptop `S S S`, web `S`, `S.`, `S`, `S.`** The way back. The answer leaves the web server, so follow it from there and ask each router on its way: do you know the way to 203.0.113.2?

```text
isp2$ ip route get 203.0.113.2
RTNETLINK answers: Network is unreachable
isp2$ ip route add 203.0.113.0/29 via 198.51.100.1
```

**Laptop `S S S`, web `S S S`.** The server hears and does not answer. There are **two** faults with this shape, and the question from above separates them:

```text
web$ ip route get 203.0.113.2
RTNETLINK answers: Network is unreachable
web$ ip route add default via 192.0.2.1
```

If `ip route get` names a way instead, it is the server's own firewall. In `nft list ruleset` there is a table that nobody needs:

```text
web$ nft delete table ip oops
```

**Laptop `S`, `R.`, web `S`, `R.`** The server itself has refused, so nobody is listening. `ss -ltn` on web shows no 443.

```bash
sudo ./netlab.sh start nginx
```

**Laptop `S`, `R.`, web nothing.** This is the mean one. On the laptop it looks exactly like the last one: "Connection refused". Everybody runs to the server and starts a program that is running. But the server has never been asked. Somebody in between has answered in its name:

```text
gw$ nft list ruleset | grep reset
		ip daddr 192.0.2.80 tcp dport 443 reject with tcp reset
gw$ nft delete table ip oops
```

</details>

### Three more questions

<details class="check">
<summary>In <a href="/networking/foundations/the-lab/">the lab</a>, run <code>break no-nat</code>, and look with two tcpdump windows at <code>laptop</code> and <code>web</code> while you run <code>curl -4 http://192.0.2.80/</code>. Which of the five shapes is it, and what is different from <code>return-route</code>?</summary>
<p>Shape two: the way back. But look at the sender on the server's side: 192.168.10.20 instead of 203.0.113.2. With <code>return-route</code> the sender is right, and the route is missing. With <code>no-nat</code> the route is right, and the sender is wrong.</p>
<p>Each has its own repair. For <code>no-nat</code>, the office's router has to translate again: <code>run gw nft add rule ip nat postrouting ip saddr 192.168.0.0/16 oifname eth2 masquerade</code>. For <code>return-route</code>, it is the route on <code>isp2</code> from the exercise above. After each, <code>check</code>.</p>
</details>

<details class="check">
<summary>A database at 10.20.0.5 port 5432 is "not reachable" from your laptop. You have five minutes. Which four commands, in which order?</summary>
<p><code>nc -vz -w 3 10.20.0.5 5432</code> to see the exact message. If it is refused: to the server, <code>ss -ltnp</code>. If it is silent: <code>ip route get 10.20.0.5</code> (does it go through the VPN?), then another port on the same machine, such as 22. After these you know whether it is the way, a filter or the program.</p>
</details>

<details class="check">
<summary>The client sees <code>S</code> and then <code>R.</code>, and the server sees nothing at all. What do you say to the person who runs the server?</summary>
<p>Nothing, because they can't help. Something else has answered in the server's name, nearly always a firewall between you. Compare the TTL of the reset packet with that of a normal answer from the server: if they differ, it comes from another distance. Look for the firewall there.</p>
</details>

## Check yourself

<details class="check">
<summary>Ping works, and the web site does not. Which gates are now certain, and which are not?</summary>
<p>If you have pinged the <em>name</em>, gate 1 is certain, at least for this machine and one of the two address types. Gate 2 is certain for small ICMP packets, but not for TCP on port 443, because a filter can treat them differently. About 3, 4 and 5 you know nothing.</p>
</details>

<details class="check">
<summary>Why should you look at <code>ip route get</code> even if ping works?</summary>
<p>Because it shows which way and which sender's address is used for exactly this destination. With two cards or a VPN, the ping to one address and the connection to another can take completely different ways.</p>
</details>

<details class="check">
<summary>You test on the server with <code>curl http://127.0.0.1/</code>, and it works. What have you shown?</summary>
<p>That the program runs and answers. No more. You have not shown that it listens on the outer address, that the server's firewall lets anybody in, or that there is a way there. Repeat it with the server's real address, and then from the machine next to it.</p>
</details>
