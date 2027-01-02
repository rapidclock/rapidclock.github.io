---
title: "nft: Ask the Firewall"
description: The rules say who may pass, and the counters say who has tried. Learn to read a rule set from top to bottom, to follow one packet through it, and to change a rule without locking yourself out.
kind: tool
tool: nft
level: Advanced
time: 35 min
prereqs:
  - /networking/machines/firewalls/
  - /networking/ip/nat/
next:
  - /networking/tools/tc/
  - /networking/diagnosis/cannot-connect/
---

## What it is for

A connection times out. [tcpdump](/networking/tools/tcpdump/) shows that the packet arrives at the server. The program is listening. In between there is only one thing left: the kernel's own [packet filter](/networking/machines/firewalls/). A rule throws the packet away. Which one?

`nft` shows the rules of a Linux machine and changes them. It is the successor of `iptables`, which had the same job for twenty years and is still to be found everywhere. You need both names, because half of all instructions still use the old one. On macOS and FreeBSD, another program with other rules does the same work: `pfctl`.

Many firewalls that you buy as a box have a web page instead. The questions are the same: which list, in what order, and what happens at the end of it?

## Your first run

This is the complete rule set of the office router in [the lab](/networking/foundations/the-lab/):

{% capture out %}

```text
gw$ sudo nft list ruleset
table [[inet]] filter {
        chain forward {
                type filter hook [[forward]] priority filter; [[policy drop]];
                [[ct state established,related accept]]
                ct state invalid drop
                [[iifname { "eth0", "eth1" } accept]]
                meta l4proto ipv6-icmp accept
                limit rate 5/second burst 5 packets [[log prefix "gw-drop: "]]
        }
}
table ip nat {
        chain postrouting {
                type nat hook postrouting priority srcnat; policy accept;
                ip saddr 192.168.0.0/16 oifname "eth2" [[masquerade]]
        }
}
```

{% endcapture %}
{% capture notes %}

1. For IPv4 and IPv6 together. `ip` would be only IPv4, and then somebody forgets the other one.
2. **Where** the list is used. `input`: packets for this machine itself. `forward`: packets that only pass through. `output`: packets that it sends. On a server you look at `input`, on a router at `forward`.
3. **What happens to those that no rule has decided about.** Here they are thrown away. Always look at this first.
4. The most important rule: whatever belongs to a conversation that already exists may pass. So the answers come in, although no rule allows them by name.
5. Whoever comes from the office may go anywhere. `iifname` is the card through which the packet came in.
6. Write a line into the log, but not more than five per second. After this comes the end of the list, and the packet is dropped.
7. Address translation: on the way out through `eth2`, write the router's own address as the sender.
{% endcapture %}
{% include anatomy.html out=out notes=notes %}

Read such a list from top to bottom, like the kernel. **The first rule that fits and says `accept` or `drop` decides, and the rest is not read.** So in one sentence: whoever starts a conversation from the office may do so, and nobody from outside may start one. (One exception: `meta l4proto ipv6-icmp accept`. IPv6 cannot work without its ICMP messages, so a ping over IPv6 comes in. And `ct state invalid drop` throws away what belongs to no conversation and does not begin one either.)

## What happens underneath

Send some packets through a list and see which rule catches them.

{% include viz.html type="firewall-rules" title="One list, from top to bottom" %}

1. Play the packet that is there at the start. At which rule does it stop? The rules below never see it.
2. Change **Rules** to "the wrong order", and send the same packet. A `drop` now stands above the rule that would let it in. **The same rules in another order are another firewall.**
3. Change **Packet** to an answer to a conversation from inside. Which rule lets it in?

## Level by level

### Level 1: Which rule is it?

You could read the list and think. It is better to **count**. Every rule with the word `counter` counts how often it has fitted. This is a server with a strict list:

```text
web$ nft -a list ruleset
table inet guard { # handle 5
	chain input { # handle 1
		type filter hook input priority filter; policy drop;
		ct state established,related accept # handle 2
		iif "lo" accept # handle 3
		icmp type echo-request accept # handle 4
		icmpv6 type { echo-request, nd-router-advert, nd-neighbor-solicit, nd-neighbor-advert } accept # handle 6
		tcp dport { 80, 443 } accept # handle 8
		counter packets 1 bytes 60 log prefix "refused: " # handle 9
	}
}
```

One packet has reached the last line, and has been thrown away after it. Try the connection again, list the rules again, and look for the number that has grown. Then you know which rule it is. There is no guessing.

Without `counter` in a rule, there is no number. Put it in when you write rules. It costs nothing.

### Level 2: Follow one packet

When the list is long, or there are several, let the kernel tell you the whole story of one packet. You need two steps. First mark the packets that interest you:

```text
web$ sudo nft insert rule inet guard input tcp dport 22 meta nftrace set 1
web$ sudo nft monitor trace
```

Now somebody tries to reach port 22:

```text
trace id c7d744fb inet guard input packet: iif "eth0" ip saddr 203.0.113.2 ip daddr 192.0.2.80 ip ttl 61 tcp sport 44072 tcp dport 22 tcp flags == syn
trace id c7d744fb inet guard input rule tcp dport 22 meta nftrace set 1 (verdict continue)
trace id c7d744fb inet guard input rule counter packets 1 bytes 60 log prefix "refused: " (verdict continue)
trace id c7d744fb inet guard input policy drop
```

Read the last line first: `policy drop`. No rule wanted this packet, and at the end of the list it was thrown away. Above it you see every rule that has touched it. (The first of these rules is the marker that you have just put in.)

This is the best tool that exists for this question, on any system. Afterwards, remove the marker again. How? With its number, as in the next step.

### Level 3: Change a rule

Rules have no names. They have numbers, called **handles**, and you see them with `-a`.

```text
sudo nft insert rule inet guard input tcp dport 22 counter accept    at the beginning
sudo nft add rule inet guard input tcp dport 22 counter accept       at the end
sudo nft insert rule inet guard input handle 9 tcp dport 25 reject   before number 9
sudo nft -a list chain inet guard input                              show the numbers
sudo nft delete rule inet guard input handle 11                      away with number 11
```

The classic mistake is in the second line. If the list ends with a rule that drops everything, then a rule that you `add` stands **behind** it, and nobody ever gets there. Use `insert`.

`drop` or `reject`? With `drop`, the caller waits for minutes and doesn't know why. With `reject`, they get a clear no at once. For your own people, `reject` is friendlier, and it saves everybody hours of searching. Towards the internet, most use `drop`.

And: **a new rule does not end old conversations.** The line with `established` lets them go on. If you want to throw somebody out immediately, your rule has to stand *above* this line, at the very top: `nft insert rule inet guard input ip saddr ADDRESS drop`. It is not enough to delete their entry in the memory (Level 5). If your own machine is the one that is sending, because they are downloading from you, its next packet writes the entry again.

### Level 4: Files, and a safety rope

What you type is gone after the next restart. What stays is in `/etc/nftables.conf`, but only if something reads this file at the start. On Ubuntu and Debian, switch that on once: `sudo systemctl enable nftables`. A good list for a server is a dozen lines long:

```text
web$ cat /etc/nftables.conf
flush ruleset
table inet guard {
  chain input {
    type filter hook input priority filter; policy drop;
    ct state established,related accept
    iif lo accept
    icmp type echo-request accept
    icmpv6 type { echo-request, packet-too-big, nd-neighbor-solicit, nd-neighbor-advert, nd-router-advert } accept
    tcp dport { 80, 443 } accept
    counter log prefix "refused: "
  }
}
```

Check it, and only then load it:

```text
sudo nft -c -f /etc/nftables.conf      only check
sudo nft -f /etc/nftables.conf         load
```

A file is loaded completely or not at all. If there is a mistake in line 9, the old rules stay as they were. That is a great step forward from the old `iptables` scripts, which stopped in the middle. (`flush ruleset` in the first line empties everything first, also the tables of Docker and `ufw`. On a machine with such a program, write two other lines in its place: `table inet guard` and `delete table inet guard`. They empty only your own table. Without it, the new rules are added to the old ones, and after the second loading each rule is there twice.)

<div class="callout callout-warn" markdown="1">
**If you are connected over SSH, tie a rope around yourself first.** Save the old rules, with `flush ruleset` in front of them, and *look at the file*. Then set a timer that brings them back:

```bash
sudo sh -c '(echo "flush ruleset"; nft list ruleset) > /root/old.nft'
sudo cat /root/old.nft
sudo nft -c -f /root/old.nft      # can it be loaded? No answer means yes
sudo nohup sh -c 'sleep 300; nft -f /root/old.nft' > /dev/null 2>&1 &
```

If the third line prints an error (`unsupported xtables compat expression`), stop. This rope would not hold: there are rules from `ufw` or `iptables` in the file, and nft can show them, but not load them again. Change such rules with the program that has written them (Level 6).

If it prints nothing, load the new ones. If you can still open a **second** SSH session, stop the timer with `sudo pkill -f old.nft`. If not, get yourself a coffee. In five minutes, everything is as it was.

(Why `sudo sh -c '…'` around the first line? In `sudo nft list ruleset > /root/old.nft`, your own shell opens the file, and not `sudo`. It is not allowed to, and says `Permission denied`. Without the file, the timer would have nothing to bring back.)
</div>

### Level 5: The memory

The firewall remembers every conversation, and `conntrack` shows this memory:

```text
gw$ sudo conntrack -L -p tcp --dport 80
tcp      6 104 TIME_WAIT src=192.168.10.20 dst=192.0.2.80 sport=47602 dport=80
         src=192.0.2.80 dst=203.0.113.2 sport=80 dport=47602 [ASSURED] mark=0 use=1
```

The first half is what the laptop has sent. The second half is what the answer will look like. **The two halves are not mirror images: the answer goes to 203.0.113.2.** That is address translation, in one line. When somebody asks "who was 203.0.113.2, port 47602, a moment ago?", you have the answer here.

`[UNREPLIED]` means that no answer has come so far. Many of these are a sign that the way back is broken, or that somebody is scanning.

This memory has a limit. When it is full, new conversations are thrown away, and old ones continue. Nobody is told, but the kernel writes it into its log: `nf_conntrack: table full, dropping packet`. Users say: "Some things work and others don't." Compare the two numbers:

```text
sudo conntrack -C
sysctl net.netfilter.nf_conntrack_max
```

`conntrack -E` shows live how conversations begin and end. And `conntrack -D -s 192.168.10.20` forgets all of one machine. That is useful after you have changed a translation rule. It does not lock anybody out, because the next packet may write a new entry.

### Level 6: The old names

You will find `iptables` in instructions, in scripts and in old servers for many years to come. The same rule in both languages:

```text
iptables -A INPUT -p tcp --dport 22 -s 192.168.10.0/24 -j ACCEPT
nft add rule inet filter input ip saddr 192.168.10.0/24 tcp dport 22 accept
```

`iptables-translate` does this for you. On a modern system, `iptables` is only another mouth for the same firewall. You can see it here:

```text
$ iptables --version                    # sudo apt install iptables, if it is not there
iptables v1.8.10 (nf_tables)
```

And that is a trap. **`iptables -L` shows only what was written with iptables.** Rules made with `nft` are not in it. An empty output does not mean that there is no firewall. `nft list ruleset` shows both. (One exception: rules from the older program `iptables-legacy` are in neither. But then `iptables -L` begins with a warning, `iptables-legacy tables present`.)

On many machines, a third party writes the rules: `ufw` on Ubuntu, `firewalld` on Fedora and Red Hat, Docker and Kubernetes on servers with containers. Look and count with `nft`. But make changes with the program that is in charge, because otherwise it will overwrite yours at the next opportunity.

### Level 7: On a Mac, and on FreeBSD

There you have `pf`, and one thing in it is exactly the other way round: **the last rule that fits wins**, and not the first. Only the word `quick` makes a rule decide at once.

```text
block in all
pass in proto tcp from 192.168.10.0/24 to any port 22
```

With nft's logic, the first line would block everything. In pf, the second one wins for SSH from the office. And `pass` remembers the conversation by itself.

A Mac also has a second firewall, the one in the System Settings. It has nothing to do with packets. It asks for each **program**: may this one be reached from outside? If a Mac cannot be reached, look at both.

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| `policy drop` and no fitting rule | Not allowed, so thrown away | `insert` a rule |
| `policy accept` and no rules | Everything may pass | On a server at the internet: is that intended? |
| A counter that does not grow | No packet gets here | An earlier rule has decided. Or it doesn't even arrive: [tcpdump](/networking/tools/tcpdump/) |
| `ct state established` is missing | Answers are thrown away | One of the first lines of every list |
| No rule for `icmpv6` | IPv6 breaks in strange ways | [Allow at least neighbour discovery and `packet-too-big`](/networking/ip/ipv6-addresses/) |
| `Error: syntax error`, with small arrows | Look at the word above the arrows, and then **just before** it | A typing mistake, or a missing semicolon |
| `No such file or directory` | There is no table or chain with this name | `nft list ruleset` |
| `iptables -L` is empty, and it is still blocked | The rules are made with `nft` | `nft list ruleset` |
| `[UNREPLIED]` many times | No answers come back | The way back, or a filter further on |

## What people get wrong

- **"I have added the rule, and it doesn't help."** Is it behind the rule that drops everything? Is it in the right chain? On a router, `input` is of no use for traffic that passes through. Is there another table with a list for the same place? An `accept` counts only in its own list, and the next one can still say `drop`.
- **"I switch the firewall off to test, just for a moment."** Then the server is naked, and the test tells you only that it was the firewall. The counter tells you **which rule**.
- **"IPv6? We don't use that."** Your machine does. A list in `table ip` lets everything through that comes over IPv6.
- **"ICMP is dangerous, so I block it."** Then large packets get lost and nobody is told. See the [black hole](/networking/ip/the-ip-packet/).

## Practise

<details class="check">
<summary>In the lab, run <code>netlab.sh break firewall</code>. Find the rule on <code>gw</code>, and remove it without <code>netlab.sh fix</code>.</summary>
<p><code>nft -a list chain inet filter forward</code> shows a new first line: <code>ip daddr 192.0.2.80 tcp dport 443 drop</code>, with a number. <code>nft delete rule inet filter forward handle NUMBER</code> removes it. Then curl works again at once.</p>
</details>

<details class="check">
<summary>Give the <code>web</code> server the list from Level 4. Which of these still work: the web page from the laptop, ping, name lookups that <code>web</code> itself makes, SSH to <code>web</code>?</summary>
<p>The first three. The page and ping are allowed. The answers to its own name lookups belong to conversations that <code>web</code> has started, so <code>established</code> lets them in. SSH falls to the end of the list. The counter there goes up.</p>
</details>

<details class="check">
<summary>Put a trace on port 443 at <code>gw</code>, and open the page from the laptop with <code>curl -4</code>. Which rule accepts the first packet, and which one accepts all the others?</summary>
<p>The first one is accepted by "comes from the office", because no conversation exists yet. All others are accepted by <code>established</code>, the first rule of the list. (For each packet, the trace prints the packet, then your marker, then the rule that has decided. The first packet also goes through the table <code>ip nat</code>, where <code>masquerade</code> fits.) That is why <code>established</code> stands at the top: 99 out of 100 packets are finished there.</p>
</details>

## Check yourself

<details class="check">
<summary>You allow port 8080 with <code>nft add rule</code>. It stays closed. The counter of your rule says 0. What has happened?</summary>
<p>The packets don't reach your rule. Another one before it decides, probably a <code>drop</code> for everything. Delete it and use <code>insert</code>.</p>
</details>

<details class="check">
<summary>You block an attacker's address. In the log you still see how they download data. Why, and what do you do?</summary>
<p>Their conversation already exists, and the rule <code>established</code> lets it through before yours is read. Put your rule at the very top, above <code>established</code>: <code>nft insert rule ...</code> without a handle. Deleting their entries with <code>conntrack -D -s ADDRESS</code> does not help here. Your server is the one that sends, and its next packet writes the entry again.</p>
</details>

<details class="check">
<summary>On a Mac, the first line in <code>pf.conf</code> is <code>pass in proto tcp to port 22</code>, and the second is <code>block in all</code>. Can you log in?</summary>
<p>No. In pf, the last line that fits wins, and that is <code>block in all</code>. Either change the order, or write <code>pass in quick</code>.</p>
</details>
