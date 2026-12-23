---
title: "It does not connect"
kind: playbook
description: The most common complaint of all, as a path with five gates. The message tells you at which one to begin, and one command per gate tells you whether to go on.
level: Intermediate
time: 35 min
prereqs:
  - /networking/diagnosis/error-messages/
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
| "Connection timed out", "No route to host", "Network is unreachable" | 1 | Gate 2 |
| "Connection refused" | 1 and 2 | Gate 3 |
| Anything with *certificate*, *SSL*, *TLS* | 1, 2 and 3 | Gate 4 |
| A web page with an error number, "Permission denied", a login that fails | 1 to 4 | Gate 5 |
| "It just hangs" | unknown | `curl -v` or `nc -vz`, then this table again |

`curl -v` walks through all five and says at each one what happened. One look at where its output ends often saves everything else.

### Gate 1: does the name lead to the right number?

```bash
# what the programs on this machine get
getent ahosts web.harbor.example
# the same on a Mac
dscacheutil -q host -a name web.harbor.example
# what the name server says
dig +short web.harbor.example
```

- **Both empty.** Ask another name server: `dig +short NAME @1.1.1.1`. If it knows the name, yours is the problem. If not, the name does not exist.
- **They differ.** There is a line in `/etc/hosts`, or a remembered answer, or a VPN with its own name server.
- **There is a number, but is it the right one?** This is the question that people forget. A record that was not changed after a move leads you perfectly to a machine that no longer exists.
- **There are two numbers**, one with colons. Then there are two ways, and each can be broken by itself. From here on, test with `-4` and with `-6`.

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
| yes | yes | silence | A **filter** for this port, on the way or on the server |
| yes | refused | silence | The same, even clearer: only yours is treated differently |
| no | yes | silence | A filter, and ping is blocked too. That is normal |
| no | no | silence | The way, or the machine is off. Go on with traceroute |

**Then find out where it stops.** Traceroute, and with the port that you really need, because a filter lets pings through and stops the rest:

```bash
sudo traceroute -n -T -p 443 192.0.2.80
# on a Mac
sudo traceroute -n -e -P tcp -p 443 192.0.2.80
```

**And in the end, listen in two places.** Everything up to here was a guess about silence. If you can get to both ends, two windows with tcpdump decide it:

```bash
sudo tcpdump -ni any host 192.0.2.80 and tcp port 443
```

In this lab example, the laptop calls and hears nothing:

```text
laptop$ tcpdump -ni eth0 host 192.0.2.80
22:38:49.534615 IP 192.168.10.20.42294 > 192.0.2.80.80: Flags [S], seq 780537371, win 64240, options [mss 1460,sackOK,TS val 883407457 ecr 0,nop,wscale 7], length 0
22:38:50.553709 IP 192.168.10.20.42294 > 192.0.2.80.80: Flags [S], seq 780537371, win 64240, options [mss 1460,sackOK,TS val 883408477 ecr 0,nop,wscale 7], length 0
22:38:51.577947 IP 192.168.10.20.42294 > 192.0.2.80.80: Flags [S], seq 780537371, win 64240, options [mss 1460,sackOK,TS val 883409501 ecr 0,nop,wscale 7], length 0
```

Only `[S]`, and again, and again. From here you cannot know more. But at the server, in the same seconds:

```text
web$ tcpdump -ni eth0 tcp port 80
22:38:55.794095 IP 203.0.113.2.52646 > 192.0.2.80.80: Flags [S], seq 3284637040, win 64240, options [mss 1460,sackOK,TS val 515613170 ecr 0,nop,wscale 7], length 0
22:38:55.794495 IP 192.0.2.80.80 > 203.0.113.2.52646: Flags [S.], seq 1026675636, ack 3284637041, win 65160, options [mss 1460,sackOK,TS val 2226931368 ecr 515613170,nop,wscale 7], length 0
22:38:56.837747 IP 203.0.113.2.52646 > 192.0.2.80.80: Flags [S], seq 3284637040, win 64240, options [mss 1460,sackOK,TS val 515614215 ecr 0,nop,wscale 7], length 0
22:38:56.837956 IP 192.0.2.80.80 > 203.0.113.2.52646: Flags [S.], seq 1042981644, ack 3284637041, win 65160, options [mss 1460,sackOK,TS val 2226932411 ecr 515614215,nop,wscale 7], length 0
```

There it is: `[S]` arrives, and `[S.]` goes out. The server is working. **The way there is fine, and the way back is broken.** Nobody would have found that from the laptop.

This picture always has one of five shapes. Learn them, and you never have to guess again:

| At the client | At the server | The fault is |
| --- | --- | --- |
| `S S S` | nothing | On the way there |
| `S S S` | `S`, `S.`, `S`, `S.` | On the way back |
| `S S S` | `S S S` | On the server: its firewall drops, or its queue is full |
| `S`, `R.` | `S`, `R.` | At gate 3: nobody is listening |
| `S`, `R.` | nothing | Somebody **in between** has answered in the server's name: a firewall |

And look at the **sender's address** when it arrives at the server. If it is still a private one such as 192.168.10.20, the [NAT](/networking/ip/nat/) has not done its work, and the answer goes into the void.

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

- **The port is not in the list.** The program is not running. Read its log before you start it again.
- **It says `127.0.0.1:443`.** It listens only for its own machine. Set it to `0.0.0.0` or `[::]` in its settings.
- **It says `0.0.0.0:443`, and you are still refused.** Then you are not talking to this machine. Check the number, a port forwarding, a load balancer. Or there is a rule with `reject with tcp reset`.
- **In a container** the program sees its own network, not yours. Is the port published? If it says `127.0.0.1` inside the container, publishing does not help. See [container networks](/networking/machines/container-networks/).

Test **on the server itself** too, once with `127.0.0.1` and once with the server's real address. If the first works and the second does not, you have the case from above.

### Gate 4: do they agree on encryption?

The network is finished with its work here. There are only a few causes:

```bash
openssl s_client -connect web.harbor.example:443 -servername web.harbor.example </dev/null
```

Expired, wrong name, one certificate missing in the middle, unknown authority: all of them stand in the line `Verify return code`. Details are under [openssl](/networking/tools/openssl/). If the connection ends without any certificate, the two have no version or method in common, which happens with very old devices. Or the first large packet did not get through: then read about the [packet size](/networking/diagnosis/intermittent/).

### Gate 5: what does the program say?

You are talking to each other. From here on, the answer is in the program's log and no longer in the network. But three times, the cause is still "something in between":

- **The answer comes from another program than you think.** `curl -v` shows the line `Server:`, and `via`. A proxy, a balancer, or the login page of a hotel.
- **502 and 504** mean that a balancer has the same trouble with the server behind it. Go to the balancer and start again at gate 1.
- **It depends on where you come from.** Many services have a list of permitted addresses, and since the change of provider you have another one. `curl https://ifconfig.me` shows how the world sees you.

### The usual suspects

If you have no time at all, start with what is most frequent. In an office or a data centre it is roughly this order:

1. The program is not running, or it listens only on `127.0.0.1`.
2. A firewall: on the server, on the way, or the *security group* of a cloud. Has somebody "tidied up"?
3. The name leads to the old address.
4. You are not where you think: guest Wi-Fi, VPN switched off, or a VPN that has the same private addresses as your home network.
5. The certificate.
6. A route is missing, and nearly always the one **back**.

## Practise

<details class="check">
<summary>In <a href="/networking/foundations/the-lab/">the lab</a>, run <code>break no-nat</code>, and look with two tcpdump windows at <code>laptop</code> and <code>web</code> while you run <code>curl -4 http://192.0.2.80/</code>. Which of the five shapes is it, and what is different from <code>return-route</code>?</summary>
<p>Shape two: the way back. But look at the sender on the server's side: 192.168.10.20 instead of 203.0.113.2. With <code>return-route</code> the sender is right, and the route is missing. With <code>no-nat</code> the route is right, and the sender is wrong.</p>
</details>

<details class="check">
<summary>A database at 10.20.0.5 port 5432 is "not reachable" from your laptop. You have five minutes. Which four commands, in which order?</summary>
<p><code>nc -vz -w 3 10.20.0.5 5432</code> to see the exact message. If it is refused: to the server, <code>ss -ltnp</code>. If it is silent: <code>ip route get 10.20.0.5</code> (does it go through the VPN?), then another port on the same machine, such as 22. After these you know whether it is the way, a filter or the program.</p>
</details>

<details class="check">
<summary>The client sees <code>S</code> and then <code>R.</code>, and the server sees nothing at all. What do you say to the person who runs the server?</summary>
<p>Nothing, because they can't help. Something between you has answered in the server's name. Compare the TTL of the reset packet with that of a normal answer from the server: if they differ, it comes from another distance. Look for the firewall there.</p>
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
