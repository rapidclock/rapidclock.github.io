---
title: "Who may talk to whom"
kind: playbook
description: Cut one large network into zones without stopping the work. Find out who needs whom, write it down as a table, watch before you refuse, and find the ways that go around it.
level: Advanced
time: 110 min
prereqs:
  - /networking/design/topologies/
  - /networking/machines/firewalls/
  - /networking/link/vlans-and-bonding/
next:
  - /networking/design/attacks-and-defences/
  - /networking/services/a-sensor-on-the-wire/
---

## The situation

A company with sixty people. Its network has grown over ten years: a switch here, a camera there, a server in the cupboard. Everything hangs on everything, because that was the easiest way. It works very well.

Then somebody in the accounts department opens the wrong attachment. Three hours later, the files on the server are encrypted, the database is encrypted, and so is the backup. Nobody asks how the program got *in*. That can happen to anybody. The question is a different one: **why could a computer in the accounts department reach the backup at all?**

Nobody had decided that it should. It was only that nobody had ever decided it should not. A network in which everybody reaches everything is called a **flat network**. In it, the weakest machine decides about the strongest one.

The answer has been known for a long time: walls inside the house, with doors where doors are needed. That is easily drawn. But most such plans fail in the second week, because the printer has stopped, or because of the one program that nobody remembered. This page shows you the way on which nothing stops.

## The way through

### The scene

You need [the lab](/networking/foundations/the-lab/) with its second file, `netguard.sh`:

```bash
curl -O https://rapidclock.github.io/assets/labs/netguard.sh
sudo ./netlab.sh extra zones
```

In the middle is the router, `middle`. It has one cable for each group, and the cable is called like the group. (At work these would mostly be [VLANs](/networking/link/vlans-and-bonding/) on one single cable. For everything on this page, it makes no difference.)

```text
middle$ ip -br address
lo               UNKNOWN        127.0.0.1/8 ::1/128
staff@if314      UP             10.2.10.1/24 fd00:2:10::1/64 fe80::a8ec:eff:feda:d9ca/64
guests@if316     UP             10.2.20.1/24 fd00:2:20::1/64 fe80::7039:4eff:fe9f:36ba/64
servers@if318    UP             10.2.30.1/24 fd00:2:30::1/64 fe80::8895:a4ff:fe6d:e51/64
public@if320     UP             10.2.40.1/24 fd00:2:40::1/64 fe80::f433:dbff:fedf:f0d6/64
things@if322     UP             10.2.50.1/24 fd00:2:50::1/64 fe80::2c95:90ff:fe4d:ec1e/64
backup@if324     UP             10.2.60.1/24 fd00:2:60::1/64 fe80::f0ae:53ff:fef4:2c9c/64
manage@if326     UP             10.2.99.1/24 fd00:2:99::1/64 fe80::6038:e5ff:fe23:efe2/64
world@if348      UP             198.51.100.1/24 2001:db8:99::1/64 fe80::20c2:aaff:fe18:9d04/64
```

| Cable | Who is there | Address |
| --- | --- | --- |
| `staff` | `pc`, `pc2` | 10.2.10.21 and .22 |
| `guests` | `guest`, a visitor's laptop | 10.2.20.31 |
| `servers` | `share` with the files, which also knows the names of all machines ([DNS](/networking/services/dns/)), and `db` with the database | 10.2.30.5 and .6 |
| `public` | `shop`, which customers reach from outside | 10.2.40.10 |
| `things` | `printer`, `camera` | 10.2.50.9 and .7 |
| `backup` | `vault` | 10.2.60.8 |
| `manage` | `admin` | 10.2.99.2 |
| `world` | the internet, with `outsider` | 198.51.100.10 |

So the cables are separated already. Is that enough? (If yours are not, and everything really hangs on one switch, read this page to the end first. [Step 10](#step-10-from-one-switch-to-the-first-zone) begins where you are.)

### Step 1: See how flat it is

The lab's command `ways` tries from every machine whether it can open the important ports. It sends nothing. It only knocks:

```text
middle$ ways
from       share:445  db:5432  db:22  shop:443  printer:9100  vault:22  router:443  internet:443
pc               yes      yes    yes       yes           yes       yes         yes           yes
guest            yes      yes    yes       yes           yes       yes         yes           yes
printer          yes      yes    yes       yes           yes       yes         yes           yes
shop             yes      yes    yes       yes           yes       yes         yes           yes
vault            yes      yes    yes       yes           yes       yes         yes           yes
admin            yes      yes    yes       yes           yes       yes         yes           yes
outsider         yes      yes    yes       yes           yes       yes         yes           yes
yes: open.  no: refused.  .: no answer
```

Yes, everywhere. The visitor's laptop reaches the database. The internet reaches the backup. The router has **its own cable for each group, and passes everything on between them**, because that is what routers do:

```text
guest$ nc -w 2 10.2.30.6 5432 < /dev/null; nc -w 2 10.2.20.1 443 < /dev/null
db, port 5432
middle, port 443
middle$ nft list ruleset | wc -l; sysctl net.ipv4.ip_forward
0
net.ipv4.ip_forward = 1
```

No rule at all. This is the most frequent misunderstanding on this subject: **"We have VLANs, so we are separated."** VLANs only separate what doesn't go through the router. And as soon as they have a router in common, everything is connected again. A wall comes into being only when somebody at the door says no.

Keep this table. It is the "before", and at the end you will need it to prove something.

### Step 2: Don't ask who needs what, look

Now you could go from office to office with a list and ask: "What do you need?" You would get honest answers, and they would be wrong. Nobody knows that the printer puts its scans on the file server by itself.

So let the router write it down. It does not need to look into the packets. It is enough to note every *beginning* of a conversation: from which cable, to which cable, to which port. In `/run/netlab/zones` on `middle`, write the file `look.nft`:

```text
table inet look {
  set pairs { typeof iifname . oifname . meta l4proto . th dport; flags dynamic; counter; size 1000; }
  chain forward {
    type filter hook forward priority filter - 10;
    tcp flags & (syn | ack) == syn add @pairs { iifname . oifname . meta l4proto . th dport }
    meta l4proto udp ct state new  add @pairs { iifname . oifname . meta l4proto . th dport }
  }
}
```

`iifname` is the cable on which the packet comes in, `oifname` the one on which it leaves. `meta l4proto` is TCP or UDP, and `th dport` is the port of either of them. Each such group of four goes into the set `pairs`, with a counter. The set has room for 1,000 of them. When it is full, it takes no new ones, and nobody tells you. So count them every few days with `nft list set inet look pairs | grep -c packets`, and write a larger `size` before it gets tight. One program on a guest's laptop that talks to very many strangers is enough to fill it. (The same holds for the set `refused` in step 5.)

There are two rules, because the two kinds of conversation begin differently. A packet with SYN but without ACK is [the first one of a TCP connection](/networking/transport/tcp-connections/). UDP has no such sign, so there we ask the router's own memory: is this conversation `new`? **Don't leave the second rule out.** Whoever watches only TCP will not see DNS. Then the wall goes up, nobody can look up a name any more, and it looks as if everything were broken.

Nothing is refused here.

Then wait. **At work you wait for at least one whole month**, because there are things that only happen on the first of the month. In the lab, `office-week` plays a week in ten seconds:

```text
middle$ nft -f look.nft
middle$ office-week
middle$ nft list set inet look pairs
table inet look {
        set pairs {
                typeof iifname . oifname . meta l4proto . th dport
                size 1000
                flags dynamic
                counter
                elements = { "manage" . "public" . tcp . 22 counter packets 1 bytes 60,
                             "backup" . "public" . tcp . 22 counter packets 1 bytes 60,
                             "manage" . "backup" . tcp . 22 counter packets 1 bytes 60,
                             "manage" . "servers" . tcp . 22 counter packets 1 bytes 60,
                             "backup" . "servers" . tcp . 22 counter packets 2 bytes 120,
                             "guests" . "world" . udp . 53 counter packets 5 bytes 405,
                             "staff" . "servers" . udp . 53 counter packets 10 bytes 905,
                             "public" . "servers" . tcp . 5432 counter packets 10 bytes 600,
                             "staff" . "things" . tcp . 9100 counter packets 5 bytes 300,
                             "guests" . "things" . tcp . 9100 counter packets 1 bytes 60,
                             "things" . "world" . tcp . 8883 counter packets 1 bytes 60,
                             "staff" . "world" . tcp . 443 counter packets 5 bytes 300,
                             "guests" . "world" . tcp . 443 counter packets 5 bytes 300,
                             "world" . "public" . tcp . 443 counter packets 10 bytes 600,
                             "staff" . "public" . tcp . 443 counter packets 4 bytes 240,
                             "staff" . "servers" . tcp . 445 counter packets 10 bytes 600,
                             "things" . "servers" . tcp . 445 counter packets 1 bytes 60 }
        }
}
```

17 lines. Everything this company does over the network. Large routers do the same with [flow records](/networking/services/monitoring/), and the way of reading them is the same.

Read the list with somebody who knows the company, and put a reason behind each line. Most of them take ten seconds: `"staff" . "servers" . tcp . 445` is people opening files, and `udp . 53` are the names that they look up. If you can't find a reason for a line, mark it. We come back to it.

What this list *doesn't* have: everything between two machines on the same cable, because it doesn't go through the router (step 8). And at home or in a larger company you would find a few more quiet helpers in it: the time (UDP 123), the addresses (DHCP), and browsers that try UDP 443 first ([QUIC](/networking/transport/quic/)) and take TCP if they are refused.

### Step 3: Draw the zones

A **security zone**, or zone for short, is a group of machines for which the same rules are good. Two questions tell you what belongs together:

1. **Who needs it?** The same people, the same ports?
2. **What happens if one of them falls into the wrong hands?** Everything else in its zone is then lost as well. Do you want that?

The second question is the one that is often forgotten. It explains why the zones of this company look as they do:

- **The shop is not with the other servers.** The whole world may talk to it, so it is the one that will most likely be broken into. When that happens, it should stand alone. Such a zone is often called **DMZ**.
- **The things are by themselves.** A camera gets its last update in the year in which it was bought.
- **The guests** may go out to the internet, and nowhere else. These are machines you know nothing about.
- **The backup is by itself, and it fetches.** Look at the direction in the list: `"backup" . "servers" . tcp . 22`. The vault goes to the servers. The servers can't go to the vault. If they brought their data themselves, then whoever holds a server could also delete its backups. So this direction decides whether you still have something on the day after.
- **The administration has its own network.** The settings of switches, routers and servers can be reached only from there. This is not only about attackers. If the normal network is broken, you need a way in that does not depend on it.

And how many zones? As few as you can give a reason for. Six zones which somebody understands are better than sixty which nobody dares to touch.

### Step 4: Write it down as a table

Now the list from step 2 becomes a table of what is wanted. One line for each need, **with the reason**. This is the file `zones.nft`:

```text
# Who may talk to whom. One line for each need, with the reason.
table inet zones {
  set wanted {
    typeof iifname . oifname . meta l4proto . th dport
    flags timeout
    elements = {
      "staff"  . "servers" . tcp . 445  comment "files",
      "staff"  . "servers" . udp . 53   comment "names",
      "staff"  . "servers" . tcp . 53   comment "names, when the answer is long",
      "staff"  . "things"  . tcp . 9100 comment "printing",
      "staff"  . "public"  . tcp . 443  comment "our own shop",
      "staff"  . "world"   . tcp . 443  comment "web",
      "guests" . "world"   . tcp . 443  comment "web",
      "guests" . "world"   . udp . 53   comment "names",
      "world"  . "public"  . tcp . 443  comment "customers of the shop",
      "public" . "servers" . tcp . 5432 comment "the shop asks its database",
      "backup" . "servers" . tcp . 22   comment "the backup fetches",
      "backup" . "public"  . tcp . 22   comment "the backup fetches",
      "manage" . "servers" . tcp . 22   comment "administration",
      "manage" . "public"  . tcp . 22   comment "administration",
      "manage" . "backup"  . tcp . 22   comment "administration"
    }
  }
```

Give it to your colleagues to read. They don't have to know nftables for that. Everybody understands "staff, things, 9100, printing", and everybody can say "but we also need ...".

Compare it with the list. One line is new: `tcp . 53`. It did not come up in this week, but DNS needs it [as soon as an answer is long](/networking/tools/dig/), so knowledge adds it and not the log. (Your guests need the same for their names: `"guests" . "world" . tcp . 53`.) And three pairs of the list were left out, because nobody knew a reason for them. This is on purpose. The next step is there for that.

### Step 5: First watch, then refuse

The second half of the file, and the most important word in it is `accept`:

```text
  set refused {
    typeof iifname . oifname . meta l4proto . th dport
    flags dynamic
    counter
    size 1000
  }
  chain forward {
    type filter hook forward priority filter; policy accept;
    ct state established,related accept
    meta l4proto { icmp, ipv6-icmp } limit rate 20/second accept
    iifname . oifname . meta l4proto . th dport @wanted accept
    meta l4proto { tcp, udp } add @refused { iifname . oifname . meta l4proto . th dport }
  }
}
```

From top to bottom:

1. `policy accept`: what gets to the end is let through. For now.
2. Answers to a conversation that was allowed are allowed. ([Why](/networking/machines/firewalls/))
3. `ping` and [the messages of the network](/networking/ip/icmp/) may pass, but only 20 in a second. You will need them when something doesn't work.
4. Whoever is in the table may pass.
5. Everything else is **written down** in the set `refused`. It would have been refused, but it isn't yet.

```text
middle$ nft -c -f zones.nft
middle$ nft -f zones.nft
middle$ office-week
middle$ nft list set inet zones refused | grep packets
                elements = { "guests" . "things" . tcp . 9100 counter packets 1 bytes 60,
                             "things" . "world" . tcp . 8883 counter packets 1 bytes 60,
                             "things" . "servers" . tcp . 445 counter packets 1 bytes 60 }
```

Three pairs would have been refused. If you had switched the wall on straight away, three phone calls would have come, and after the third the boss would have said: "Turn that off again." Now you have time. Who is it? The set knows only the cable. So for one more week, another rule also notes the addresses. (Each of the three came only once in the whole week. An hour would probably show you nothing.) This is the file `who.nft`, and it goes into the table `look` of step 2:

```text
table inet look {
  set who4 { typeof ip  saddr . ip  daddr . meta l4proto . th dport; flags dynamic; size 1000; }
  set who6 { typeof ip6 saddr . ip6 daddr . meta l4proto . th dport; flags dynamic; size 1000; }
  chain forward {
    iifname "things" ct state new meta l4proto { tcp, udp } add @who4 { ip  saddr . ip  daddr . meta l4proto . th dport }
    iifname "things" ct state new meta l4proto { tcp, udp } add @who6 { ip6 saddr . ip6 daddr . meta l4proto . th dport }
  }
}
```

```text
middle$ nft -f who.nft; office-week
middle$ nft list set inet look who4; nft list set inet look who6
table inet look {
        set who4 {
                typeof ip saddr . ip daddr . meta l4proto . th dport
                size 1000
                flags dynamic
                elements = { 10.2.50.7 . 198.51.100.10 . tcp . 8883,
                             10.2.50.9 . 10.2.30.5 . tcp . 445 }
        }
}
table inet look {
        set who6 {
                typeof ip6 saddr . ip6 daddr . meta l4proto . th dport
                size 1000
                flags dynamic
        }
}
```

(There are two lists, because a single one can't hold both kinds of addresses. The second is empty: nobody among the things has used IPv6 in this week. Without the second list, you would not know that.)

And now the work that only a human being can do. **Three lines, and three different answers:**

- **10.2.50.9 to 10.2.30.5, port 445.** That is the printer, at the file server. You go there and ask. "Of course! I scan the delivery notes, and then they are in the folder." A real need that nobody thought of. So it gets a rule.
- **A guest at the printer, port 9100.** Somebody visiting wanted to print something. Is that wanted? You can't decide this from a log. It is a question for the company, and here the answer was: "They can send it to the front desk." So no line.
- **10.2.50.7 to the internet, port 8883.** The camera calls the company that made it. Nobody had known this. It *works* without that. So no line, and one more good reason for a zone for things.

How should the rule for the printer look? The quick way would be one more line in the table: `"things" . "servers" . tcp . 445`. But this line would be for the whole cable. The camera hangs on it as well, and then the camera, which nobody trusts, could reach the files of the company. **A line in the table is a promise to every machine in the zone.** If only one of them needs something, name this one. So it becomes a rule in the chain `forward`, right after the table:

```text
iifname "things" oifname "servers" ip saddr 10.2.50.9 tcp dport 445 accept comment "the printer files its scans"
```

The printer needs a fixed address for this. And the rule is only as good as this address. The router can't see whether it is really the printer that uses 10.2.50.9 or another machine on the same cable. Only the switch can see that, and [the next page](/networking/design/attacks-and-defences/) shows what it can do. (And `ip saddr` means IPv4. If the printer used IPv6 for its scans, it would need a second rule with `ip6 saddr`. `who6` is empty, so it doesn't.)

A log like this always brings all three kinds: the forgotten need, the wish, and the thing you would never have known. Do another round until nothing new comes. (Before you load the file again, put the two lines from the beginning of [step 6](#step-6-refuse-and-prove-both-halves) at its top. Without them, the new rules only go behind the old ones, and the printer still turns up in `refused`.) Only then go on.

### Step 6: Refuse, and prove both halves

Two lines in the chain `forward` change:

```text
type filter hook forward priority filter; policy drop;
...
meta l4proto { tcp, udp } add @refused { iifname . oifname . meta l4proto . th dport }
reject with icmpx admin-prohibited
```

`policy drop` closes the door even if somebody deletes the last line by accident. `reject` tells the machine at once that it may not, so that inside the house nobody has to wait for minutes. ([Drop or reject?](/networking/machines/firewalls/))

Load it as before, with `-c` first. Remember that `nft -f` with a file like this *adds* to what is there, so the old table must go in the same step. Put these two lines at the top of the file, and then it can be loaded as often as you like:

```text
table inet zones
delete table inet zones
```

(One thing to know about this: whatever the table had learned since then is gone too, the notes in `refused` and the exceptions of step 9. So look at both *before* you load.) To have the rules back after a restart of the router, the file must also be loaded at the start. [The page about firewalls](/networking/machines/firewalls/#keep-the-rules-after-a-restart) shows how, and how a timer brings the old rules back if you lock yourself out.

And now the table from step 1 once more:

```text
middle$ ways
from       share:445  db:5432  db:22  shop:443  printer:9100  vault:22  router:443  internet:443
pc               yes       no     no       yes           yes        no         yes           yes
guest             no       no     no        no            no        no         yes           yes
printer          yes       no     no        no           yes        no         yes            no
shop              no      yes     no       yes            no        no         yes            no
vault             no       no    yes        no            no       yes         yes            no
admin             no       no    yes        no            no       yes         yes            no
outsider          no       no     no       yes            no        no         yes           yes
yes: open.  no: refused.  .: no answer
```

Read it in both directions. **The refusals:** the guest reaches nothing inside, the shop reaches only the database and no longer its login, and outsiders see only the shop. **The permissions:** the staff has files, shop, printer and internet. If only one half were right, you would have either a hole or a day without work.

The table shows only TCP. So one more test for the names, and it is the one that people forget. Below it stands how a refusal looks to the one who gets it. The message sounds like a broken route, but it is the `reject` of our router (over IPv6, it is `Permission denied`):

```text
pc$ dig +short shop.harbor.internal @10.2.30.5
10.2.40.10
pc$ nc -vz -w 2 10.2.30.6 5432
nc: connect to 10.2.30.6 port 5432 (tcp) failed: No route to host
```

In the column of the router, though, it says "yes" everywhere. That is the next step.

### Step 7: The router itself

```text
guest$ nc -w 2 10.2.20.1 443 < /dev/null
middle, port 443
```

The guest does not get through the wall, but sees the door of the wall's own control room. The reason: `forward` holds only for packets that go *through* the router. What is meant for the router itself goes through [the hook `input`](/networking/machines/a-packet-in-the-kernel/). So it needs its own chain:

```text
chain input {
  type filter hook input priority filter; policy accept;
  ct state established,related accept
  iifname != { "manage", "lo" } tcp dport { 22, 443 } counter reject with tcp reset
}
```

```text
guest$ nc -vz -w 2 10.2.20.1 443
nc: connect to 10.2.20.1 port 443 (tcp) failed: Connection refused
guest$ nc -vz -w 2 10.2.30.1 443
nc: connect to 10.2.30.1 port 443 (tcp) failed: Connection refused
admin$ nc -w 2 10.2.99.1 443 < /dev/null
middle, port 443
```

Test the second one too. The router has an address in *every* zone, and each of them leads to the same control room. Whoever protects only one of them has protected none.

This chain names the two ports that our router has, and leaves the rest open. So look what is listening on yours, and decide about each line: `ss -ltnup`. A router usually has a few services that the zones do need, such as DHCP (UDP 67) and names (port 53). Everything else belongs to `manage`. If you are sure that your list is complete, turn it round: `policy drop`, and one line for each service that is wanted. Two more lines belong to it that are no services, and they are easily forgotten: `iifname "lo" accept`, and `meta l4proto { icmp, ipv6-icmp } accept`. Without the second, everything works at first. Within a minute, IPv6 stops in the whole house, because no machine can ask the router for its hardware address any more.

And think of yourself before you load this rule: do you come from `manage` at this moment? If not, you have just locked yourself out. [The rope for this case](/networking/machines/firewalls/) is on the page about firewalls. The same holds for every switch and every access point: their settings belong in `manage` too.

### Step 8: Find the ways around it

The wall is good. Now look for the gaps: is there another way? There are four that are forgotten again and again.

**1. The other family.** Rules for IPv4 don't hold for IPv6. If there is an old table with `ip` instead of `inet`, it looks like this. (In the lab, `sudo ./netlab.sh break zones old-family` makes one. It writes its own `zones.nft` over yours, so first copy yours to your home folder. Afterwards, `nft flush ruleset` and load your copy again.)

```text
middle$ ways guest
from       share:445  db:5432  db:22  shop:443  printer:9100  vault:22  router:443  internet:443
guest             no       no     no        no            no        no          no           yes
middle$ ways -6 guest
from       share:445  db:5432  db:22  shop:443  printer:9100  vault:22  router:443  internet:443
guest            yes      yes    yes       yes           yes       yes         yes           yes
middle$ nft list tables
table ip zones
```

Nobody in this company "uses IPv6". The computers do, all of them, without asking. With `table inet`, as in our file, the rules hold for both. Test it all the same, because you want to know and not to believe:

```text
middle$ ways -6 guest shop outsider
from       share:445  db:5432  db:22  shop:443  printer:9100  vault:22  router:443  internet:443
guest             no       no     no        no             .         .          no           yes
shop               .      yes     no       yes            no         .          no             .
outsider          no       no     no       yes            no        no          no           yes
```

(The dots mean "no answer". The router also refuses here, but it only sends [a few such messages each second](/networking/ip/icmp/), and it has just sent several.)

**2. The machine with two cards.** Somebody once gave the file server a second card in the zone of the things, "so that the scans are faster". (In the lab: `sudo ./netlab.sh fix`, and then `break zones second-card`.)

```text
middle$ ways camera
from       share:445  db:5432  db:22  shop:443  printer:9100  vault:22  router:443  internet:443
camera           yes      yes    yes        no           yes        no          no            no
camera$ traceroute -n -w 1 -q 1 10.2.30.6
traceroute to 10.2.30.6 (10.2.30.6), 30 hops max, 60 byte packets
 1  10.2.50.5  1.783 ms
 2  10.2.30.6  0.986 ms
```

The camera reaches the files and the database, and the router has not written down a single line about it. The packets never came past it. You find this only from outside: with `ways`, or with `traceroute`, which shows a *different* first step than usual.

Why does the camera know this way at all? A second card alone does not do it. Somebody has also told it:

```text
camera$ ip route
default via 10.2.50.1 dev eth0
10.2.30.0/24 via 10.2.50.5 dev eth0
10.2.50.0/24 dev eth0 proto kernel scope link src 10.2.50.7
```

The second line says: "to the servers, go through 10.2.50.5". The database has such a line for the way back. Usually, these lines come from the same day as the card. (If only one of the two has it, the answers come back through the router. It has never seen the question, and you find a strange pair with a high port number in `refused`.) The file server itself confirms it:

```text
share$ ip -br address; sysctl net.ipv4.ip_forward
lo               UNKNOWN        127.0.0.1/8 ::1/128
eth0@if706       UP             10.2.30.5/24 fd00:2:30::5/64 fe80::f030:7bff:fe0e:8f54/64
eth1@if722       UP             10.2.50.5/24 fe80::3431:aff:fe0f:9874/64
net.ipv4.ip_forward = 1
```

Two addresses in two zones, and `ip_forward = 1`: this is a router that nobody knows. Switch that off at once, and test again:

```text
share$ sysctl -w net.ipv4.ip_forward=0
net.ipv4.ip_forward = 0
camera$ nc -w 2 10.2.30.6 5432 < /dev/null; nc -w 2 10.2.50.5 22 < /dev/null; nc -w 2 10.2.50.5 445 < /dev/null
share, port 22
share, port 445
```

(With `-w`, the change lasts until the next restart. The lasting place is a file in `/etc/sysctl.d`. IPv6 has a switch of its own, `net.ipv6.conf.all.forwarding`. On a real server, look at both.) The first question, to the database, gets no answer any more: the way through is closed. **But the other two do.** The server still stands in the zone of the things. Whoever sits at the camera can try passwords at its login, and reaches the files directly. As long as the card is there, whoever breaks into this server stands in both zones, too. So the card has to go:

```text
share$ ip link del eth1
middle$ ways camera
from       share:445  db:5432  db:22  shop:443  printer:9100  vault:22  router:443  internet:443
camera             .        .      .        no           yes        no           .            no
```

(The dots mean "no answer". The camera still sends its questions to 10.2.50.5, where nobody is any more. Take its old line out too, with `ip route del 10.2.30.0/24`. Then it asks the router again, and gets a clear "no".)

**3. The tunnel.** A [VPN](/networking/machines/tunnels-and-vpns/) ends somewhere in your network. In which zone? Often it ends right in the middle, with access to everything. People who come from home should have the same rights as at their desk, so give the tunnel a zone of its own, or put it into `staff`.

**4. The neighbour in the same zone.** This one is not even a way *around*:

```text
pc$ nc -w 2 10.2.10.22 5000 < /dev/null
pc2, port 5000
```

`pc` and `pc2` are on the same switch, and what they say to each other never comes to the router. An encrypting program goes from desk to desk like this. Computers of the staff hardly ever need each other. They need servers. So let the switch keep them apart:

```text
hall$ bridge link set dev pc isolated on; bridge link set dev pc2 isolated on; bridge -d link show dev pc | grep -o "isolated o[nf]*"
isolated on
pc$ nc -vz -w 2 10.2.10.22 5000
nc: connect to 10.2.10.22 port 5000 (tcp) timed out: Operation now in progress
pc$ nc -w 2 10.2.30.5 445 < /dev/null
share, port 445
```

An **isolated port** can only talk to ports that aren't isolated, such as the one to the router. On bought switches the function is called *private VLAN* or *protected port*, and with Wi-Fi *client isolation*. For guests and things, it should always be on. Ask first whether two of the things need each other (a loudspeaker and its remote control, for example).

### Step 9: Exceptions that end by themselves

On Wednesday Ann comes: "I'm moving the database. The shop needs SSH to the server, only until Friday." You put it in, with the comment "until Friday". On Friday Ann is ill. **Two years later it is still there.** This is how walls get their holes: not one large one, but thirty small ones that were all temporary.

Let the machine do the remembering. Our set has `flags timeout`, so a line can have an end:

```text
middle$ nft 'add element inet zones wanted { "public" . "servers" . tcp . 22 timeout 10s comment "moving the database, asked by Ann" }'
middle$ nft list set inet zones wanted | grep -A1 expires
                             "public" . "servers" . tcp . 22 timeout 10s expires 9s298ms comment "movi …
                             "manage" . "servers" . tcp . 22 comment "administration",
shop$ nc -vz -w 2 10.2.30.6 22
Connection to 10.2.30.6 22 port [tcp/ssh] succeeded!
```

Ten seconds later (at work you would write `timeout 2d`):

```text
middle$ nft list set inet zones wanted | grep -c expires
0
shop$ nc -vz -w 2 10.2.30.6 22
nc: connect to 10.2.30.6 port 22 (tcp) failed: No route to host
```

Gone, without anybody having to think of it. Three things to know about this:

- **An open connection goes on after the end**, because it is an "established" one. To end it, you need [a rule at the very top](/networking/machines/firewalls/#the-door-is-closed-and-somebody-is-still-inside).
- Such a line lives only in memory. After a restart it is gone, and for an exception that is just right.
- **It is also gone when somebody loads the file again.** If your colleague changes one line on Thursday, Ann's move stops in the middle. So before each load, one look: `nft list set inet zones wanted | grep expires`. Write down what is there, and add it again afterwards.

For the lines that stay, there is a counter. With `counter` in the definition of the set `wanted`, you see how often each one was used:

```text
middle$ nft list set inet zones wanted | grep packets
                elements = { "manage" . "public" . tcp . 22 counter packets 1 bytes 60 comment "admini …
                             "backup" . "public" . tcp . 22 counter packets 1 bytes 60 comment "the ba …
                             "manage" . "backup" . tcp . 22 counter packets 1 bytes 60 comment "admini …
                             "manage" . "servers" . tcp . 22 counter packets 1 bytes 60 comment "admin …
                             "backup" . "servers" . tcp . 22 counter packets 2 bytes 120 comment "the …
                             "staff" . "servers" . tcp . 53 counter packets 0 bytes 0 comment "names, …
                             "guests" . "world" . udp . 53 counter packets 5 bytes 405 comment "names",
                             "staff" . "servers" . udp . 53 counter packets 10 bytes 905 comment "name …
```

Once a year, take this list and ask about each line: is it still used, and is the reason still true? A line with 0 is a candidate. But think before you delete it. `tcp . 53` stands at 0 here, and it is there for the day on which an answer is long. If you still want a line to go, don't do it on the same day: first take it out for a week, and see whether it turns up in `refused`.

### Step 10: From one switch to the first zone

In the lab, the cables were separated already. In a real house, usually everything hangs on one switch and has addresses from one network. Then two things are different.

**The router can't watch for you.** Neighbours talk to each other directly, and `look.nft` stays empty exactly where you need it. So watch at the place where the conversations end. On each server, a table of its own writes down who calls:

```text
table inet callers {
  set who4 { typeof ip  saddr . meta l4proto . th dport; flags dynamic; counter; size 1000; }
  set who6 { typeof ip6 saddr . meta l4proto . th dport; flags dynamic; counter; size 1000; }
  chain input {
    type filter hook input priority filter - 10;
    ct state new meta l4proto { tcp, udp } add @who4 { ip  saddr . meta l4proto . th dport }
    ct state new meta l4proto { tcp, udp } add @who6 { ip6 saddr . meta l4proto . th dport }
  }
}
```

```text
share$ nft -f callers.nft
share$ nft list table inet callers | grep -A9 "elements\|set who6"
                elements = { 10.2.60.8 . tcp . 22 counter packets 1 bytes 60,
                             10.2.10.21 . udp . 53 counter packets 5 bytes 445,
                             10.2.10.22 . udp . 53 counter packets 5 bytes 460,
                             10.2.50.9 . tcp . 445 counter packets 1 bytes 60,
                             10.2.10.21 . tcp . 445 counter packets 5 bytes 300,
                             10.2.10.22 . tcp . 445 counter packets 5 bytes 300 }
        }

        set who6 {
                typeof ip6 saddr . meta l4proto . th dport
                size 1000
                flags dynamic
                counter
                elements = { fd00:2:10::21 . tcp . 445 counter packets 1 bytes 80 }
        }
        …
```

This is the file server after one week, and it shows even more than the router did: single machines. (The number before `counter` is the port on this server. In the second list, somebody has used IPv6.) A printer or a camera can't do this for you. For those, let the switch send [a copy of their traffic](/networking/services/a-sensor-on-the-wire/) to a machine that listens.

**And each zone needs addresses of its own**, because the router can only stand between two different networks. So moving a machine into a zone always means: a new address. Prepare everything before you move the first one:

1. A new VLAN on the switch and on the router ([how](/networking/link/vlans-and-bonding/)), with a new range of addresses, for example 10.2.50.0/24. The router gets an address in it, and gives out the others with [DHCP](/networking/services/dhcp/).
2. The rules for this zone in `zones.nft`, still with `policy accept`.
3. A list of everything that has the *old* address of the machine written down somewhere: the printer settings on each computer, the name in DNS, the program that fetches its data. Best of all, turn these addresses into names now. Then the next move is one line in DNS.

Then one machine, on one evening:

| | What you do | What you look at |
| --- | --- | --- |
| Before | Write down its old settings, take a photo of the screen. Test what it is needed for, with somebody who uses it | Does it work *now*? Otherwise you will search for a fault that was there before |
| Move | Put its socket into the new VLAN. If it has a fixed address, give it a new one, a new mask and a new router. If it uses DHCP, pull the cable out and in | Does it have an address from the new range? |
| Test | The same test as before, and one print, one scan, one picture | `refused` on the router: what would have been stopped? |
| Back | If it doesn't work after half an hour: the socket back into the old VLAN, the old settings back | You lose an evening, not a working day |

There are machines whose address nobody can change, because the maker has the only password. Leave such a machine where it is and move all the *others* away. At the end it is alone in the old network, and this is a zone too.

But look at what is typed in *on* this machine. An old X-ray device usually also knows its server only by address, and nobody can change that either. If the server moves, the pictures go nowhere. There are two ways out. The server keeps a second card in the old network, and this is exactly the machine with two cards from step 8, so rather not. Or the router takes over the server's old address in the old network, and passes on one single port to the new one, with a rule for [port forwarding](/networking/ip/nat/#open-a-door): `iifname "old" ip daddr 10.2.0.5 tcp dport 104 dnat ip to 10.2.30.5`. In `forward`, this pair needs its line like every other: `"old" . "servers" . tcp . 104`. Then the device notices nothing, and only this one door is open.

**In which order?** Not everywhere at once. Each of these steps is useful by itself, and after each you can stop:

1. **The guests.** They need nothing inside. Nobody will notice, and the largest group of unknown machines is out.
2. **The backup.** One machine, one direction. It is one afternoon, and it decides whether an encrypted Monday costs you a day or the company.
3. **The settings** of switches, routers and access points go to `manage`.
4. **The things.** Expect surprises, and let the log run for a long time.
5. **The public servers**, away from the inner ones.
6. **The rest**, one after the other.

One zone for each evening. Log first, for two weeks or more. But our file knows only two states: everything is written down only (`policy accept`), or everything is refused. For the weeks in between, keep `policy accept`, and end the chain `forward` with one line for each zone that is already finished. After the evening of the guests and the evening of the backup, it looks like this:

```text
    meta l4proto { tcp, udp } add @refused { iifname . oifname . meta l4proto . th dport }
    iifname "guests" reject with icmpx admin-prohibited
    oifname "backup" reject with icmpx admin-prohibited
  }
```

*From* the guests, and *to* the backup, only what is in the table goes through. Everybody else is still only written down:

```text
middle$ nft -f zones.nft; ways guest; ways camera
from       share:445  db:5432  db:22  shop:443  printer:9100  vault:22  router:443  internet:443
guest             no       no     no        no            no        no          no           yes
from       share:445  db:5432  db:22  shop:443  printer:9100  vault:22  router:443  internet:443
camera           yes      yes    yes       yes           yes        no          no           yes
```

The last evening takes these lines out again, and puts `policy drop` and the general `reject` in their place. Tell the people beforehand, with a phone number for "something doesn't work any more". And on the evening when you start refusing, look at `refused` once more on the next morning, before the first call comes.

## Practise

### Six faults behind the wall

The lab knows six faults for this scene. It picks one and does not say which:

```bash
sudo ./netlab.sh break zones
```

It loads a complete `zones.nft` and gets one thing wrong.

1. `sudo ./netlab.sh check zones` tries 18 ways. Some should be open, some closed.
2. For everything that is NOT WORKING, ask first: is something closed that should be open, or the other way round? The first kind you will find in the set `refused`. The second kind you *can't* find there.
3. Look with `ways`, `ways -6` or `ways NAME`, then read `zones.nft`.
4. Say what is wrong, repair it, and load it again:

   ```bash
   sudo ./netlab.sh run middle sh -c 'nft flush ruleset; nft -f /run/netlab/zones/zones.nft'
   ```

   (`flush ruleset` throws away *all* tables, whatever they are called. In the lab this is what you want. On a machine with other tables, for example one with containers, delete only your own.)

5. `check zones` once more. If everything passes, it tells you what it was. Then break it again. (With a name, such as `break zones old-family`, you choose the fault, and the lab says at once what it has done.)

<details class="solution" markdown="1">
<summary>The six faults, how they look, and the repair</summary>

**The rules hold only for IPv4.** One test fails: "over IPv6, neither". Everything looks perfect with `ways`, and `ways -6 guest` says "yes" eight times. The file begins with `table ip zones`. Make it `table inet zones` again, and take back what was changed for it: `meta l4proto { icmp, ipv6-icmp }` and `reject with icmpx admin-prohibited`. The old table has another name, so `nft delete table inet zones` would not find it, and it would stay loaded. `flush ruleset` gets it. If you repair only the first line, one test still fails: a ping over IPv6. Whoever forbids the messages of IPv6 [loses large packets](/networking/ip/icmp/), and that is a fault that people search for days.

**The file server has a second card.** Three tests fail: the camera reaches the database and the files, and the server has a door in its zone. In the file there is nothing wrong, and in `refused` there is no line about it. `traceroute` from the camera shows 10.2.50.5 as the first step. On `share`: `sysctl -w net.ipv4.ip_forward=0`, then remove the card with `ip link del eth1`. If you do only the first, two tests stay red, and they are right: the server's own doors are still open to the camera, the files too. The camera and `db` also have a route that leads there: `ip route del 10.2.30.0/24` on the camera, `ip route del 10.2.50.0/24` on `db`.

**The printer can't file its scans.** One test fails, and something *wanted* is closed. So `refused` has the answer: `"things" . "servers" . tcp . 445`. The rule for the printer is missing. Put it back, with its address and its reason. Somebody who finds no reason beside a line will sooner or later take it for a mistake.

**The settings of the router are open.** One test fails: the guest sees them. `forward` is complete, but in the chain `input` the rule with `{ 22, 443 }` is missing.

**The exception "until Friday".** One test fails: the shop can log in to the servers.

```text
middle$ ways shop
from       share:445  db:5432  db:22  shop:443  printer:9100  vault:22  router:443  internet:443
shop              no      yes    yes       yes            no        no          no            no
middle$ grep -n '"servers" . tcp . 22' zones.nft
19:      "public" . "servers" . tcp . 22   comment "temporary, for the move, until Friday",
20:      "backup" . "servers" . tcp . 22   comment "the backup fetches",
22:      "manage" . "servers" . tcp . 22   comment "administration",
```

Take the first of the three out. If it is needed once more, then with a `timeout`.

**The way back is missing.** Eight tests fail at the same time, and all of them are things that should work:

```text
pc$ nc -vz -w 2 10.2.30.5 445
nc: connect to 10.2.30.5 port 445 (tcp) timed out: Operation now in progress
middle$ nft list set inet zones refused | grep -E "[.] [3-6][0-9]{4} counter" | head -n 4
                elements = { "world" . "staff" . tcp . 55556 counter packets 3 bytes 180,
                             "public" . "world" . tcp . 59398 counter packets 3 bytes 180,
                             "world" . "guests" . tcp . 46100 counter packets 3 bytes 180,
                             "backup" . "manage" . tcp . 34586 counter packets 3 bytes 180,
```

Look at the pairs: from `world` to `staff`, from `backup` to `manage`, and all to ports with a high number. That is no question. It is an *answer*. Questions go to known ports such as 445, and answers to high, changing ones. When such pairs turn up among the refusals, the line `ct state established,related accept` is missing at the beginning of `forward`. The first packet gets through, and the answer dies at the door. So the caller waits, instead of getting a no.

</details>

### Three more

<details class="check">
<summary>After the change, the staff can open the file server by its address, but not by its name. What was forgotten, and where do you see it?</summary>
<p>DNS. The name server is in another zone, and DNS uses UDP port 53 (and sometimes TCP). Somebody has watched and written rules only for TCP, so nobody noticed. And you see it in <code>refused</code> only if this set also notes UDP, as ours does. When you watch, always watch both, and then think of the quiet helpers that every machine needs: DNS, DHCP (with a relay), the time, and updates.</p>
</details>

<details class="check">
<summary>The boss wants a zone for each of the 40 departments and projects, "for more security". What do you answer?</summary>
<p>Ask what it should protect against. If two departments have the same kind of computers, use the same servers and have the same rights, a wall between them adds little, because the way from one to the other leads through the shared server anyway. But each zone costs something: rules, exceptions, people who understand it. With 40 zones, somebody will write "any to any" at some point, because nobody finds the fault. Better: few zones, isolated ports inside them, and special walls for what is really valuable.</p>
</details>

<details class="check">
<summary>The backup server fetches the data from all servers. So it holds keys to all of them. Isn't it now the most dangerous machine in the house?</summary>
<p>Yes, that is the price, and it is well seen. So nothing may be able to open anything at the backup, except the administration from its own network. It gets its own password, which is used nowhere else. Its key may only read on the servers, and only run the one command of the backup (<a href="/networking/services/ssh/">SSH can do this</a>). And one copy should be somewhere the network doesn't reach at all: on a disk in a drawer, or in a store in which nothing can be deleted for 30 days.</p>
</details>

## Check yourself

<details class="check">
<summary>"We have six VLANs, so a guest can't reach the server." What is missing in this sentence?</summary>
<p>The router between them. If it connects the VLANs and has no rules, everybody reaches everybody. VLANs give you the places in which a door can be. The no has to be said by somebody. Test it from the guest network: one attempt to open a port on the server is enough.</p>
</details>

<details class="check">
<summary>Why do you first let the rules only write down, when you have already watched for a month what everybody needs?</summary>
<p>Because you want to test your <em>table</em>, not only the traffic. You may have left out a line by mistake, written a wrong port or forgotten the rule for the answers. While it only writes down, all of this costs a line in a list. Afterwards it costs a morning without work.</p>
</details>

<details class="check">
<summary>A machine reaches something that it shouldn't, and the router has written nothing about it. What does that tell you?</summary>
<p>Either the router allowed it, and then a line in the table is too wide. Or the packets have not come past it at all: over IPv6 with an IPv4 table, over a machine with two cards, through a tunnel, or because both are in the same zone. <code>traceroute</code> separates the two cases, because it shows the first step.</p>
</details>

<details class="check">
<summary>In the list of refusals there are many pairs with high port numbers, such as "servers" to "staff" 47470. What is it?</summary>
<p>Answers that are being thrown away. The rule for established connections is missing or stands too far down. Real questions nearly always go to low, known ports.</p>
</details>

<details class="check">
<summary>Which is better: the servers send their backups to the vault every night, or the vault fetches them? Why?</summary>
<p>The vault fetches. Then no server needs a way to the vault, and whoever takes over a server can't reach the old backups. If the servers send, each of them needs the right to write there, and somebody who holds a server uses exactly this right to destroy them.</p>
</details>
