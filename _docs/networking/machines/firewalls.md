---
title: "Firewalls"
description: Read a list of rules as the machine reads it, let answers in and strangers not, and find out whether it was the firewall.
level: Intermediate
time: 65 min
prereqs:
  - /networking/machines/a-packet-in-the-kernel/
  - /networking/ip/nat/
next:
  - /networking/tools/nft/
  - /networking/design/attacks-and-defences/
---

## The problem

A database listens on port 5432. It should answer the office and nobody else. But its server stands on the internet, and within minutes of being switched on, strangers' programs knock on every port that it has.

You could tell the database to be careful. Then you would have to tell the mail program too, and the printer, and the thing in the cellar whose settings nobody knows. **You want one place that decides who may talk to whom, whatever the programs do.**

That place is a **firewall**. It is a list of rules and a packet that is held up against it.

## Building the idea

### Step 1: From top to bottom, and the first one wins

The firewall reads its rules in order. The first one that fits decides, and the rest is not read any more.

So this list does not do what somebody hoped:

```text
1. port 22: drop
2. port 22 from the office: accept
```

Rule 2 will never be used. Special cases come first, and general ones after that.

### Step 2: Forbid everything, and then allow

What happens at the end of the list, if nothing has fitted? The **policy** decides. There are two attitudes:

- **Allow everything except** ... Then you have to know everything that is dangerous, today and tomorrow.
- **Forbid everything except** ... Then you only have to know what you need.

Take the second. If you forget something, somebody complains, and you add it. With the first, nobody complains, and one day you find out.

### Step 3: What about the answers?

The server asks a DNS question. The answer comes from port 53 to port 40511 of the server. No rule allows port 40511. So the firewall drops the answer to its own question!

Early firewalls therefore allowed "everything from port 53" and "everything to ports above 1024". Any attacker can choose their source port, so this was nearly an open door.

The solution is a **memory**. When a connection is allowed, the firewall notes its four numbers. If a packet belongs to a known connection, in either direction, it passes at once. This is called a **stateful** firewall, and the list of notes is called **connection tracking** (conntrack).

So nearly every good list begins with the same line: `ct state established,related accept`. Everything after that is only about *new* connections. `related` covers things that belong to a connection but are not part of it, such as the ICMP message "your packet is too big".

### Step 4: Drop or reject?

There are two ways to say no:

- **drop**: throw it away and say nothing. The other side waits, for a minute or two.
- **reject**: answer with a reset or an ICMP message. The other side knows at once.

From the outside, use drop. It gives strangers no information and costs nothing. **Inside**, use reject. Your colleagues then see "refused" in a millisecond rather than a program that hangs, and you have one mystery less.

For diagnosis this means: `timed out` smells of a firewall. `refused` smells of a program that is not running, but it may also be a polite firewall.

### Step 5: In which place?

From the [last page](/networking/machines/a-packet-in-the-kernel/) you know the paths. A server protects itself in **input**. A router protects those behind it in **forward**. A rule in the wrong chain is not wrong. It just never sees the packet.

How does a rule get in there? On Linux, the rules live in the kernel, and the command `nft` puts them there and takes them out, while everything is running. A new rule works from the next packet on, without a restart. It is also gone after the next restart of the machine, unless it is written in a file that is loaded at the start. You will do all of this below.

There may be several firewalls one after another: one in the laptop, one in the office router, one with the provider or the cloud (there it is called a **security group**, see [cloud networks](/networking/machines/cloud-networks/)), and one on the server. **All** of them have to say yes.

### Step 6: The notes take up room

The list of connections is limited. If it is full, new connections are thrown away, and old ones go on working. A strange picture: SSH works, and new web pages do not open. The kernel writes `nf_conntrack: table full, dropping packet` into its log.

And the notes grow old. After a long silence they are deleted, five days for TCP in Linux, but in many routers and clouds only a few minutes. You know the consequence from [NAT](/networking/ip/nat/): the connection seems to stand, and nothing goes through. After a restart of the firewall it is the same for everyone at once.

There is a trap with two routers. If the question goes through the first and the answer comes back through the second, then the second has never seen the beginning. It says "I do not know this connection" and drops it. This is called **asymmetric routing**, and it is behind many mysterious failures.

## What people get wrong

- **"I have blocked ping, so I am safe."** You are not safer, and you have made every search for a fault harder. If you block *all* ICMP, you also break path MTU discovery, and with IPv6 nearly everything.
- **"I have added the rule, and it does nothing."** Is there one above it that already fits? Is it in the right chain? Was the connection already known?
- **"We have a firewall, so we do not need passwords inside."** One infected laptop is *inside*.
- **"NAT is a firewall."** It stops strangers as a side effect. With IPv6 there is no NAT, and then you find out who had relied on it.
- **"`iptables -L` is empty, so there is no firewall."** The rules may be in nftables, in another table, in the cloud or in the router in front.

## Try it yourself

{% include viz.html type="firewall-rules" title="Hold a packet against the list" %}

1. Take the sensible list and go through all six packets. Before you press Run, say which rule will decide.
2. Which packet suffers from "the wrong order"?
3. "Without a memory" looks shorter and cleaner. What does not work any more?

## See it for real

### Read a list aloud

These are the rules of the lab's office router, in the language of **nftables**, the firewall of today's Linux:

```text
gw$ nft list ruleset
table inet filter {
	chain forward {
		type filter hook forward priority filter; policy drop;
		ct state established,related accept
		ct state invalid drop
		iifname { "eth0", "eth1" } accept
		meta l4proto ipv6-icmp accept
		limit rate 5/second burst 5 packets log prefix "gw-drop: "
	}
}
table ip nat {
	chain postrouting {
		type nat hook postrouting priority srcnat; policy accept;
		ip saddr 192.168.0.0/16 oifname "eth2" masquerade
	}
}
```

Read it aloud. "In the forward path, the policy is drop. What belongs to a known connection is accepted. What is broken is dropped. What comes in from the two office networks (`eth0` and `eth1`) is accepted. ICMP for IPv6 is accepted. Everything else is written into the log, but at most five per second." And then the policy applies.

Where is this log? It is the kernel's own, and you read it with `dmesg`. The web server tries to reach the laptop, over IPv6 because there is no address translation in the way. (The line is shortened, and so are the addresses in it.)

```text
web$ nc -zv -w 2 2001:db8:10::20 22
nc: connect to 2001:db8:10::20 port 22 (tcp) timed out: Operation now in progress
$ sudo dmesg | grep gw-drop | tail -n 1
[ 1133.879657] gw-drop: IN=eth2 OUT=eth0 SRC=2001:db8:80::80 DST=2001:db8:10::20 ... FLOWLBL=89131 PROTO=TCP SPT=59562 DPT=22 WINDOW=64800 RES=0x00 SYN URGP=0
```

From where, to where, which port, and through which two interfaces: everything that you need for a new rule, or for the decision that there should be none.

### Put a list into a machine

The file server has no firewall. It has SSH on port 22, and nothing on port 80. Start one more program there, in a shell of its own and for this experiment only: `python3 -m http.server -d /run/netlab/www 8000`. Then write the rules into a file, `/tmp/guard.nft`:

```text
table inet guard {
	chain input {
		type filter hook input priority filter; policy drop;
		ct state established,related accept
		ct state invalid drop
		iifname "lo" accept
		meta l4proto { icmp, ipv6-icmp } accept
		ip saddr 192.168.10.0/24 tcp dport 22 accept
		tcp dport 80 reject with tcp reset
		counter drop
	}
}
```

Before you load a file, let `nft` only check it (`-c`). Here is one with a typing mistake, and then the good one, checked and loaded:

```text
files$ nft -c -f /tmp/typo.nft
/tmp/typo.nft:9:7-11: Error: syntax error, unexpected string
		tcp dprot 80 reject with tcp reset
		    ^^^^^
files$ nft -c -f /tmp/guard.nft
files$ nft -f /tmp/guard.nft
```

No answer means success. A file is taken as a whole or not at all, so a mistake in line 9 does not leave you with half a firewall. What does the laptop see now?

```text
laptop$ nc -zv -w 2 192.168.20.5 22
Connection to 192.168.20.5 22 port [tcp/ssh] succeeded!
laptop$ nc -zv -w 2 192.168.20.5 80
nc: connect to 192.168.20.5 port 80 (tcp) failed: Connection refused
laptop$ nc -zv -w 3 192.168.20.5 8000
nc: connect to 192.168.20.5 port 8000 (tcp) timed out: Operation now in progress
```

Allowed, rejected, dropped. Port 80 is refused by the firewall. From here you cannot tell that from a program that is not running. And port 8000 is silent, although a program is waiting there. The firewall itself knows:

```text
files$ nft list chain inet guard input | tail -4
		tcp dport 80 reject with tcp reset
		counter packets 3 bytes 180 drop
	}
}
```

One attempt of `nc` was three packets: the SYN, and two repetitions. All three got as far as the last line, and it counted them. A `counter` in the last line costs nothing and answers the question "was it the firewall?" in one second.

### The rule does nothing: find it, repair it, prove it

`desk` should be allowed to use port 8000. So you add a rule, and try:

```text
files$ nft add rule inet guard input ip saddr 192.168.10.30 tcp dport 8000 accept
desk$ nc -zv -w 2 192.168.20.5 8000
nc: connect to 192.168.20.5 port 8000 (tcp) timed out: Operation now in progress
```

**Find it.** Look at the list as the machine has it. `-a` shows the number of each rule, its *handle*:

```text
files$ nft -a list chain inet guard input
table inet guard {
	chain input { # handle 1
		type filter hook input priority filter; policy drop;
		ct state established,related accept # handle 2
		ct state invalid drop # handle 3
		iifname "lo" accept # handle 4
		meta l4proto { icmp, ipv6-icmp } accept # handle 6
		ip saddr 192.168.10.0/24 tcp dport 22 accept # handle 7
		tcp dport 80 reject with tcp reset # handle 8
		counter packets 5 bytes 300 drop # handle 9
		ip saddr 192.168.10.30 tcp dport 8000 accept # handle 10
	}
}
```

`add` puts a rule at the *end*. There it stands, behind a line that drops everything. The first one that fits decides, so handle 10 is never read. **Repair it**: delete it by its number, and `insert` it *before* the last line, number 9.

```text
files$ nft delete rule inet guard input handle 10
files$ nft insert rule inet guard input handle 9 ip saddr 192.168.10.30 tcp dport 8000 accept
```

**Prove it:**

```text
desk$ nc -zv -w 2 192.168.20.5 8000
Connection to 192.168.20.5 8000 port [tcp/*] succeeded!
files$ nft -a list chain inet guard input | tail -5
		tcp dport 80 reject with tcp reset # handle 8
		ip saddr 192.168.10.30 tcp dport 8000 accept # handle 11
		counter packets 5 bytes 300 drop # handle 9
	}
}
```

Without `handle 9`, `insert` puts a rule at the very top.

### The door is closed, and somebody is still inside

Now the other way round. `desk` has an open connection to port 8000 and writes "hello" into it once a second. (End the web server of this experiment with Ctrl+C first, because it still has port 8000. Then `nc -lk 8000 > /tmp/notes`, in the same shell, collects the lines.) You take the permission away again. Its number is 11, as the list above says:

```text
desk$ while sleep 1; do echo hello; done | nc 192.168.20.5 8000 &
files$ nft delete rule inet guard input handle 11
desk$ nc -zv -w 2 192.168.20.5 8000
nc: connect to 192.168.20.5 port 8000 (tcp) timed out: Operation now in progress
```

Nobody new gets in. Good. But look at the lines that have arrived, twice, four seconds apart:

```text
files$ wc -l /tmp/notes; sleep 4; wc -l /tmp/notes
6 /tmp/notes
10 /tmp/notes
files$ conntrack -L -s 192.168.10.30
conntrack v1.4.8 (conntrack-tools): 1 flow entries have been shown.
tcp      6 431999 ESTABLISHED src=192.168.10.30 dst=192.168.20.5 sport=43180 dport=8000 src=192.168.20.5 dst=192.168.10.30 sport=8000 dport=43180 [ASSURED] mark=0 use=1
```

The old connection goes on. It is in the memory (`ESTABLISHED`), and the first line of your list lets everything through that is in the memory. This is the most dangerous misunderstanding about firewalls. If you find a stranger in your system and take their permission away, *they stay*. Somebody who must go out now needs a rule at the very top, above the memory:

```text
files$ nft insert rule inet guard input ip saddr 192.168.10.30 counter drop
files$ wc -l /tmp/notes; sleep 4; wc -l /tmp/notes
11 /tmp/notes
11 /tmp/notes
files$ nft list chain inet guard input | head -5
table inet guard {
	chain input {
		type filter hook input priority filter; policy drop;
		ip saddr 192.168.10.30 counter packets 1 bytes 58 drop
		ct state established,related accept
```

**The proof**: 11 lines, and four seconds later still 11. And the counter of the new rule has caught a packet. (You may read that `conntrack -D -s ADDRESS`, which deletes the notes, is enough. Not always: if your own machine is the one that is sending, its next packet writes a new note at once. The rule at the top works in both cases.)

### Do not lock yourself out

You change the rules of a server that you can only reach over SSH. You load the new file, and it has no line that lets you in. The computer center is 300 km away.

Here is a new list, `/tmp/new.nft`. Can you see who is locked out by it?

```text
flush ruleset
table inet guard {
	chain input {
		type filter hook input priority filter; policy drop;
		ct state established,related accept
		ct state invalid drop
		iifname "lo" accept
		meta l4proto { icmp, ipv6-icmp } accept
		ip saddr 192.168.20.0/24 tcp dport 22 accept
		tcp dport 80 reject with tcp reset
		counter drop
	}
}
```

SSH is allowed from the server's own network, and you sit in another one. So before you load anything, set a timer that brings the old rules back. First the old rules go into a file, with `flush ruleset` in front of them. This line empties everything first. (The new list begins with it too. A file without it does not *replace* your rules, it adds to them.) **Without it, the old rules are only added to the new ones, the one that has locked you out is still there, and the timer saves nobody.**

```text
files$ (echo 'flush ruleset'; nft list ruleset) > /tmp/old.nft
files$ nohup sh -c 'sleep 20; nft -f /tmp/old.nft' > /dev/null 2>&1 &
files$ nft -f /tmp/new.nft
laptop$ nc -zv -w 3 192.168.20.5 22
nc: connect to 192.168.20.5 port 22 (tcp) timed out: Operation now in progress
```

(Take 120 seconds on a real machine. `nohup` keeps the timer alive if your connection dies.) You are out. **Do not be fooled by the window in which you typed this.** It may go on working, because its connection is in the memory, and the list begins with `established,related accept`. This proves nothing. Only a *new* connection, from a second window, tells you whether you can still get in. If you believe the first window, stop the timer and log out, you never come back. Now you do not telephone anyone. You wait, and after 20 seconds:

```text
laptop$ nc -zv -w 3 192.168.20.5 22
Connection to 192.168.20.5 22 port [tcp/ssh] succeeded!
```

If the new rules are good, you have time to test them in a *second* window, and then you stop the timer: `pkill -f old.nft`. (Or `jobs`, which gives the number of the timer, and `kill %` with this number. It is not always 1.)

Tidy up before you go on: `nft delete table inet guard`.

### Keep the rules after a restart

Rules that you have typed are gone after the next start. On Debian and Ubuntu, `/etc/nftables.conf` is loaded at the start, if the service is switched on:

```bash
sudo sh -c '(echo "#!/usr/sbin/nft -f"; echo "flush ruleset"; nft list ruleset) > /etc/nftables.conf'
sudo systemctl enable nftables
```

(On Red Hat, the file is `/etc/sysconfig/nftables.conf`.) Many machines have a manager in front of it, and then you change the rules only through this manager, because it overwrites yours:

| You find | Show | Allow SSH from the office |
| --- | --- | --- |
| `ufw` (Ubuntu) | `sudo ufw status numbered` | `sudo ufw allow from 192.168.10.0/24 to any port 22 proto tcp` |
| `firewalld` (Red Hat, Fedora) | `sudo firewall-cmd --list-all` | `sudo firewall-cmd --permanent --add-rich-rule='rule family=ipv4 source address=192.168.10.0/24 service name=ssh accept'`, then `--reload` |
| Docker, Kubernetes | `sudo nft list ruleset` | They write their own tables. Leave them alone, and never `flush ruleset` there without a copy |
| A cloud | "Security group" in its web pages | There, not on the machine. Both have to say yes |

### Was it the firewall, and which rule?

`sudo ./netlab.sh break firewall` puts a rule somewhere in the lab. This is the way to it:

```text
laptop$ nc -zv -w 2 192.0.2.80 80
Connection to 192.0.2.80 80 port [tcp/http] succeeded!
laptop$ nc -zv -w 2 192.0.2.80 443
nc: connect to 192.0.2.80 port 443 (tcp) timed out: Operation now in progress
```

Port 80 yes, port 443 silence. The machine and the way are fine. Watch both sides of the router at once, and repeat the attempt:

```text
gw$ tcpdump -t -n -i any host 192.0.2.80 and tcp port 443
eth0  In  IP 192.168.10.20.60730 > 192.0.2.80.443: Flags [S] ... length 0
eth0  In  IP 192.168.10.20.60730 > 192.0.2.80.443: Flags [S] ... length 0
```

`In` at `eth0`, twice, and never `Out` at `eth2`. So it is this router, and it can only be its rules. (On the way without a fault, each packet would be there twice, `In` and `Out`.)

```text
gw$ nft -a list chain inet filter forward
table inet filter {
	chain forward { # handle 1
		type filter hook forward priority filter; policy drop;
		ip daddr 192.0.2.80 tcp dport 443 drop # handle 8
		ct state established,related accept # handle 2
		ct state invalid drop # handle 3
		iifname { "eth0", "eth1" } accept # handle 5
		meta l4proto ipv6-icmp accept # handle 6
		limit rate 5/second burst 5 packets log prefix "gw-drop: " # handle 7
	}
}
```

The first line. **Repair and proof:**

```text
gw$ nft delete rule inet filter forward handle 8
laptop$ nc -zv -w 2 192.0.2.80 443
Connection to 192.0.2.80 443 port [tcp/https] succeeded!
```

### The memory

This is what the router remembers while the laptop has an SSH connection to the file server:

```text
gw$ conntrack -L -p tcp
tcp      6 431999 ESTABLISHED src=192.168.10.20 dst=192.168.20.5 sport=57986 dport=22 src=192.168.20.5 dst=192.168.10.20 sport=22 dport=57986 [ASSURED] mark=0 use=1
gw$ conntrack -C
3
gw$ cat /proc/sys/net/netfilter/nf_conntrack_max
262144
```

`ESTABLISHED`, and still 431,999 seconds to live, almost five days. After it, the same four numbers the other way round: this is how the answer will look. The router has 3 notes and room for 262,144. If the first number comes close to the second, you have found the reason why new connections fail and old ones work. **Repair:** `sudo sysctl -w net.netfilter.nf_conntrack_max=1048576` as first aid. Then find out who opens so many: `conntrack -L | grep -o 'src=[0-9.]*' | sort | uniq -c | sort -n | tail`.

### A list with mistakes

A colleague has written this list for a small web shop on `files`. What they wanted: port 80 and 443 for everybody. SSH and the shop's administration on port 8080 only from the owner's computer, which is the laptop, 192.168.10.20. Ping is allowed. Nothing else. A database listens on port 5432, for the shop itself.

```text
table inet shop {
	chain input {
		type filter hook input priority filter; policy accept;
		tcp dport 443 drop
		tcp dport { 80, 443 } accept
		ip saddr 192.168.10.20 tcp dport 22 accept
		tcp dport 8080 accept
		ip saddr 192.168.10.20 tcp dport 8080 accept
		tcp dport 22 drop
		ip protocol icmp drop
		ct state established,related accept
	}
}
```

Go through it with a pencil. For each line of this table, write down what the owner's computer sees and what a stranger sees (`desk`, 192.168.10.30), before you look:

| Port | Owner | Stranger |
| --- | --- | --- |
| 22 | | |
| 80 | | |
| 443 | | |
| 8080 | | |
| 5432 | | |
| ping | | |

<details class="check" markdown="1">
<summary>What really happens, the five mistakes, and a better list</summary>

This was measured in the lab:

| Port | Owner | Stranger |
| --- | --- | --- |
| 22 | open | closed |
| 80 | open | open |
| 443 | closed | closed |
| 8080 | open | open |
| 5432 | open | open |
| ping | silence | silence |

1. **443 is closed for everybody.** The special case, `drop`, stands before the line that allows it. Perhaps somebody tested something and forgot it.
2. **8080 is open for everybody.** The line without an address comes first, so the careful one after it is never read.
3. **5432 is open for everybody**, although no line mentions it. The policy is `accept`, so whatever is forgotten is allowed. This is the worst of the five, and the only one that you do not find by reading the lines.
4. **Ping is dropped**, and with `ip protocol icmp` also the message "packet too big". Large pages will hang for some customers.
5. **The memory comes last.** With this policy it does no harm, only extra work. As soon as somebody corrects the policy to `drop` and keeps the order, every packet of every connection has to pass all other lines first.

The two lines for port 22 are right, by the way: first the exception, then the general case. The better list turns the attitude round. It names what is wanted, and nothing else:

```text
table inet shop {
	chain input {
		type filter hook input priority filter; policy drop;
		ct state established,related accept
		iifname "lo" accept
		meta l4proto { icmp, ipv6-icmp } accept
		tcp dport { 80, 443 } accept
		ip saddr 192.168.10.20 tcp dport { 22, 8080 } accept
		counter drop
	}
}
```

| Port | Owner | Stranger |
| --- | --- | --- |
| 22 | open | closed |
| 80 | open | open |
| 443 | open | open |
| 8080 | open | closed |
| 5432 | closed | closed |
| ping | answer | answer |

The database still works for the shop itself, because the shop reaches it over `lo`.

</details>

## Build it by hand

You will build a firewall with rules and a memory, take the memory away, and then write a small checker that finds useless rules. It is about 65 lines. Put the five pieces into one file in this order, and it runs. The complete program below is the same, with the last lines of Build 5 inside `if __name__ == "__main__":`.

### Build 1: A packet and its way back

```python
from dataclasses import dataclass
from ipaddress import ip_address, ip_network


@dataclass(frozen=True)
class Packet:
    src: str
    dst: str
    dport: int
    sport: int = 40000
    first: bool = True                               # TCP: is this a SYN?

    def flow(self) -> tuple:
        return self.src, self.sport, self.dst, self.dport

    def way_back(self) -> tuple:
        return self.dst, self.dport, self.src, self.sport
```

### Build 2: A rule

```python
@dataclass
class Rule:
    verdict: str                                     # accept, drop or reject
    src: str = "0.0.0.0/0"
    dst: str = "0.0.0.0/0"
    dport: int | None = None
    hits: int = 0

    def fits(self, p: Packet) -> bool:
        return (ip_address(p.src) in ip_network(self.src) and ip_address(p.dst) in ip_network(self.dst)
                and self.dport in (None, p.dport))
```

### Build 3: The firewall

```python
class Firewall:
    def __init__(self, rules: list[Rule], policy: str = "drop", remembers: bool = True) -> None:
        self.rules, self.policy, self.remembers = rules, policy, remembers
        self.known: set[tuple] = set()               # connections, in the direction in which they began

    def see(self, p: Packet) -> tuple[str, str]:
        if self.remembers:
            if p.flow() in self.known or p.way_back() in self.known:
                return "accept", "belongs to a known connection"
            if not p.first:
                return "drop", "in the middle of a connection that I do not know"
        for n, rule in enumerate(self.rules, 1):
            if rule.fits(p):
                rule.hits += 1
                if rule.verdict == "accept":
                    self.known.add(p.flow())
                return rule.verdict, f"rule {n}"
        return self.policy, "policy"
```

### Build 4: Rules that never do anything

```python
def never_used(rules: list[Rule]) -> list[int]:
    """A rule is useless if one before it already covers everything that it could catch."""
    def covers(a: Rule, b: Rule) -> bool:
        return (ip_network(b.src).subnet_of(ip_network(a.src)) and ip_network(b.dst).subnet_of(ip_network(a.dst))
                and a.dport in (None, b.dport))
    return [i + 1 for i, r in enumerate(rules) if any(covers(before, r) for before in rules[:i])]
```

### Build 5: Use it

```python
OFFICE, SERVER, WORLD = "192.168.10.20", "192.168.20.5", "198.51.100.66"


def rules() -> list[Rule]:
    return [Rule("accept", src="192.168.10.0/24", dst="192.168.20.0/24", dport=22),
            Rule("accept", src="192.168.10.0/24", dport=443),
            Rule("reject", src="192.168.10.0/24")]

ask = Packet(OFFICE, WORLD, 443)
answer = Packet(WORLD, OFFICE, 40000, sport=443, first=False)
tests = [("office to a web site", ask), ("the site answers", answer), ("office to the server, SSH", Packet(OFFICE, SERVER, 22)),
         ("office to the server, port 5432", Packet(OFFICE, SERVER, 5432)), ("a stranger to the server, SSH", Packet(WORLD, SERVER, 22))]

for title, fw in (("with a memory", Firewall(rules())), ("without a memory", Firewall(rules(), remembers=False))):
    print(title)
    for label, p in tests:
        verdict, why = fw.see(p)
        print(f"  {label:34}{verdict:8}{why}")

fw = Firewall(rules())
fw.see(ask)
fw.known.clear()
print("\nthe firewall was restarted, and forgot everything")
print(f"  {'the site goes on sending':34}{' '.join(fw.see(answer))}")

messy = [Rule("drop", dport=22), Rule("accept", src="192.168.10.0/24", dport=22), Rule("accept", dport=443), Rule("accept", src="192.168.10.7/32", dport=443)]
print("\nrules that can never do anything:", never_used(messy))
```

### Check it

```text
with a memory
  office to a web site              accept  rule 2
  the site answers                  accept  belongs to a known connection
  office to the server, SSH         accept  rule 1
  office to the server, port 5432   reject  rule 3
  a stranger to the server, SSH     drop    policy
without a memory
  office to a web site              accept  rule 2
  the site answers                  drop    policy
  office to the server, SSH         accept  rule 1
  office to the server, port 5432   reject  rule 3
  a stranger to the server, SSH     drop    policy

the firewall was restarted, and forgot everything
  the site goes on sending          drop in the middle of a connection that I do not know

rules that can never do anything: [2, 4]
```

- With a memory, the answer gets through without any rule for it. Without one, the *policy* throws it away, and nobody in the office can open a web page.
- After the restart, running connections are dead, although all rules are right.
- Rule 2 and rule 4 of the messy list never do anything. One of them is a mistake, and the other is just superfluous. To know which is which, you have to know what was intended.
- **Break it on purpose:** in `see`, remove the check `if not p.first`, so that packets from the middle of an unknown connection go on to the rules. The restarted firewall still stops the web site's answer. Now let the *office* send the next packet of the old connection (`Packet(OFFICE, WORLD, 443, first=False)`). It is accepted, and the connection lives again. Real firewalls have a switch for exactly this. On Linux it is `net.netfilter.nf_conntrack_tcp_loose`, and it is on.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Give each note a time, and delete it after five minutes of silence. Then let a connection be quiet for six. (An answer after four minutes is accepted, and another one four minutes later too. After six minutes of silence, it is dropped: "in the middle of a connection that I do not know".)
2. Limit the number of notes to 1,000, and let someone open 2,000 connections without ever finishing one. What do the others notice? (A new visitor is dropped, "table full". Somebody who was connected before notices nothing. Six minutes later the notes are gone, and new visitors get in again.)
3. Write the list for a mail server: port 25 for all, 587 and 993 for all, SSH only for the office. In which order? (Any order. No two of these rules fit the same packet. The order only matters between rules that overlap, and `never_used` finds nothing.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
# 1: notes that grow old
class Forgetful(Firewall):
    def __init__(self, rules, lifetime, places=10 ** 9):
        super().__init__(rules)
        self.lifetime, self.places, self.now = lifetime, places, 0
        self.seen = {}                          # flow: when we last saw it

    def see(self, p):
        for flow, last in list(self.seen.items()):
            if self.now - last > self.lifetime:
                del self.seen[flow]
                self.known.discard(flow)
        new = p.flow() not in self.known and p.way_back() not in self.known
        if new and p.first and len(self.known) >= self.places:
            return "drop", "table full"         # exercise 2
        verdict, why = super().see(p)
        for flow in (p.flow(), p.way_back()):
            if flow in self.known:
                self.seen[flow] = self.now
        return verdict, why


fw = Forgetful(rules(), lifetime=5 * 60)
print("minute  0:", fw.see(ask))
for minute, packet in ((4, answer), (8, answer), (14, answer)):
    fw.now = minute * 60
    print(f"minute {minute:2}:", fw.see(packet))

# 2: a table with 1,000 places, and somebody who never finishes anything
fw = Forgetful([Rule("accept", dport=443)], lifetime=5 * 60, places=1000)
friend = Packet("198.51.100.7", SERVER, 443, sport=50000)
print("the friend, before:", *fw.see(friend))
for n in range(2000):
    fw.see(Packet("203.0.113.66", SERVER, 443, sport=1024 + n))
print("a new visitor:", *fw.see(Packet("198.51.100.8", SERVER, 443)))
print("the friend, still there:", *fw.see(friend))
fw.now = 6 * 60
print("six minutes later:", *fw.see(Packet("198.51.100.8", SERVER, 443)))

# 3: a mail server. No two of these rules overlap, so their order is free.
mail = [Rule("accept", dport=25), Rule("accept", dport=587),
        Rule("accept", dport=993),
        Rule("accept", src="192.168.10.0/24", dport=22)]
print("never used:", never_used(mail))
for who, port in ((WORLD, 25), (WORLD, 22), (OFFICE, 22), (WORLD, 143)):
    verdict, why = Firewall(mail).see(Packet(who, SERVER, port))
    print(f"{who:14} port {port:3}: {verdict}, {why}")
```

The second one is a real attack, and a real accident too: a program that opens a connection for each question and forgets to close it does the same. The defence is a short lifetime for connections that never got further than their first packet. Linux gives them one or two minutes, and the ones that are really open five days.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
for each packet:
  belongs to a known connection (either direction)?   accept
  for each rule, from the top:
    does it fit?   do what it says; if accept, note the connection; stop
  nothing fitted:  the policy (drop)

a good list:
  1. known connections
  2. my own machine (lo), ICMP
  3. what I want to allow, the narrowest first
  4. inside: reject the rest.  outside: count it and drop it
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass
from ipaddress import ip_address, ip_network


@dataclass(frozen=True)
class Packet:
    src: str
    dst: str
    dport: int
    sport: int = 40000
    first: bool = True                               # TCP: is this a SYN?

    def flow(self) -> tuple:
        return self.src, self.sport, self.dst, self.dport

    def way_back(self) -> tuple:
        return self.dst, self.dport, self.src, self.sport


@dataclass
class Rule:
    verdict: str                                     # accept, drop or reject
    src: str = "0.0.0.0/0"
    dst: str = "0.0.0.0/0"
    dport: int | None = None
    hits: int = 0

    def fits(self, p: Packet) -> bool:
        return (ip_address(p.src) in ip_network(self.src) and ip_address(p.dst) in ip_network(self.dst)
                and self.dport in (None, p.dport))


class Firewall:
    def __init__(self, rules: list[Rule], policy: str = "drop", remembers: bool = True) -> None:
        self.rules, self.policy, self.remembers = rules, policy, remembers
        self.known: set[tuple] = set()               # connections, in the direction in which they began

    def see(self, p: Packet) -> tuple[str, str]:
        if self.remembers:
            if p.flow() in self.known or p.way_back() in self.known:
                return "accept", "belongs to a known connection"
            if not p.first:
                return "drop", "in the middle of a connection that I do not know"
        for n, rule in enumerate(self.rules, 1):
            if rule.fits(p):
                rule.hits += 1
                if rule.verdict == "accept":
                    self.known.add(p.flow())
                return rule.verdict, f"rule {n}"
        return self.policy, "policy"


def never_used(rules: list[Rule]) -> list[int]:
    """A rule is useless if one before it already covers everything that it could catch."""
    def covers(a: Rule, b: Rule) -> bool:
        return (ip_network(b.src).subnet_of(ip_network(a.src)) and ip_network(b.dst).subnet_of(ip_network(a.dst))
                and a.dport in (None, b.dport))
    return [i + 1 for i, r in enumerate(rules) if any(covers(before, r) for before in rules[:i])]


OFFICE, SERVER, WORLD = "192.168.10.20", "192.168.20.5", "198.51.100.66"

if __name__ == "__main__":
    def rules() -> list[Rule]:
        return [Rule("accept", src="192.168.10.0/24", dst="192.168.20.0/24", dport=22),
                Rule("accept", src="192.168.10.0/24", dport=443),
                Rule("reject", src="192.168.10.0/24")]

    ask = Packet(OFFICE, WORLD, 443)
    answer = Packet(WORLD, OFFICE, 40000, sport=443, first=False)
    tests = [("office to a web site", ask), ("the site answers", answer), ("office to the server, SSH", Packet(OFFICE, SERVER, 22)),
             ("office to the server, port 5432", Packet(OFFICE, SERVER, 5432)), ("a stranger to the server, SSH", Packet(WORLD, SERVER, 22))]

    for title, fw in (("with a memory", Firewall(rules())), ("without a memory", Firewall(rules(), remembers=False))):
        print(title)
        for label, p in tests:
            verdict, why = fw.see(p)
            print(f"  {label:34}{verdict:8}{why}")

    fw = Firewall(rules())
    fw.see(ask)
    fw.known.clear()
    print("\nthe firewall was restarted, and forgot everything")
    print(f"  {'the site goes on sending':34}{' '.join(fw.see(answer))}")

    messy = [Rule("drop", dport=22), Rule("accept", src="192.168.10.0/24", dport=22), Rule("accept", dport=443), Rule("accept", src="192.168.10.7/32", dport=443)]
    print("\nrules that can never do anything:", never_used(messy))
```

</div>
</div>

## When it breaks

"Is it the firewall?" can be answered. Do not guess, and do not switch it off to try:

1. Does the packet arrive? `tcpdump` **in front of** the firewall and **behind** it. In front, but not behind: it was the firewall.
2. Which rule? Look at the counters, before and after one attempt. If a rule has none, look at the list with `nft -a`, and put `insert ... counter` above it.
3. Follow one packet: `nft monitor trace` (Linux, [this is how](/networking/machines/a-packet-in-the-kernel/)), `pfctl -v -s rules` with counters (macOS, FreeBSD).

| What you see | Likely cause | How to check, and the repair |
| --- | --- | --- |
| `timed out` for one port, others work | A drop rule, or no rule for it | The counter of the last line goes up. `nft insert rule ... handle N` before the line that drops |
| I have added a rule, and it does nothing | It stands behind a line that already decides, or in the wrong chain | `nft -a list ruleset`. Delete it, and insert it further up. For machines *behind* a router: chain `forward` |
| I have removed a permission, and they are still connected | The memory lets known connections through | A `drop` rule for this address at the very top |
| Existing connections work, new ones do not | The conntrack table is full, or a new rule | `conntrack -C` against `nf_conntrack_max`, and `dmesg`. Raise the limit, then find who opens so many |
| All connections die at the same moment | The firewall was restarted or has switched to its partner | Its log. Connect again. Two partners should share their memory (`conntrackd`, or the maker's word for it) |
| It works in one direction only | A rule for one direction, or asymmetric routing | `tcpdump` on both routers: does the answer take another way than the question? Repair the [routes](/networking/ip/routing/), not the rules |
| Large transfers hang | ICMP "packet too big" is blocked | `ping -M do -s 1472`. Allow ICMP, at least the types "destination unreachable" and "packet too big" |
| After 5 minutes of silence, the connection is dead | A short lifetime in a firewall on the way | Keepalive in the program, every one or two minutes |
| After a restart of the machine, the rules are gone, or old ones are back | They were only typed, or a manager has its own | `/etc/nftables.conf` and `systemctl is-enabled nftables`. With `ufw` or `firewalld`: only through them |

One rule for your own safety: before you change the rules of a machine that you can only reach by SSH, set the timer from above, with `flush ruleset` in the first line of the old rules.

## Check yourself

<details class="check">
<summary>A server has the policy drop and only one rule: "tcp dport 443 accept". Visitors come in, but updates cannot be downloaded. Why?</summary>
<p>The server's own questions go out, but the answers arrive at high port numbers, for which there is no rule. The first line is missing: accept what belongs to known connections.</p>
</details>

<details class="check">
<summary>From the office, port 5432 is "timed out". On the server, tcpdump shows the SYN arriving, and nothing leaving. <code>ss -ltn</code> shows 0.0.0.0:5432. What is it?</summary>
<p>The server's own firewall. The packet arrives (tcpdump sees it before the rules), somebody is listening, and still there is no answer. Look at the input chain. A second possibility is a missing route back.</p>
</details>

<details class="check">
<summary>You want to block one address, and put "ip saddr 203.0.113.9 drop" at the end of the list. It is still getting in. Give two reasons.</summary>
<p>A rule above it already accepts its packets. Or its connection was open before, and the first line lets known connections through. Put the rule at the very top, above the line for known connections: <code>nft insert rule ...</code> without a handle.</p>
</details>

<details class="check">
<summary>Inside the company, one port is blocked with drop and another with reject. Which one will give you more calls from colleagues?</summary>
<p>The one with drop. Their program hangs for two minutes and then says "timed out", and they think that the network is slow. With reject they read "refused" at once.</p>
</details>
