---
title: "Who may talk to whom"
kind: playbook
description: Cut one large network into zones without stopping the work. Find out who needs whom, write it down as a table, watch before you refuse, and find the ways that go around it.
level: Advanced
time: 90 min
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
| `servers` | `share` with the files, `db` with the database | 10.2.30.5 and .6 |
| `public` | `shop`, which customers reach from outside | 10.2.40.10 |
| `things` | `printer`, `camera` | 10.2.50.9 and .7 |
| `backup` | `vault` | 10.2.60.8 |
| `manage` | `admin` | 10.2.99.2 |
| `world` | the internet, with `outsider` | 198.51.100.10 |

So the cables are separated already. Is that enough?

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
  set pairs { typeof iifname . oifname . tcp dport; flags dynamic; counter; size 1000; }
  chain forward {
    type filter hook forward priority filter - 10;
    tcp flags & (syn | ack) == syn add @pairs { iifname . oifname . tcp dport }
  }
}
```

`iifname` is the cable on which the packet comes in, `oifname` the one on which it leaves. A packet with SYN but without ACK is [the first one of a TCP connection](/networking/transport/tcp-connections/). Each such trio goes into the set `pairs`, with a counter. Nothing is refused here.

Then wait. **At work you wait for at least one whole month**, because there are things that only happen on the first of the month. In the lab, `office-week` plays a week in ten seconds:

```text
middle$ nft -f look.nft
middle$ office-week
middle$ nft list set inet look pairs
table inet look {
        set pairs {
                typeof iifname . oifname . tcp dport
                size 1000
                flags dynamic
                counter
                elements = { "manage" . "public" . 22 counter packets 1 bytes 60,
                             "backup" . "public" . 22 counter packets 1 bytes 60,
                             "manage" . "backup" . 22 counter packets 1 bytes 60,
                             "manage" . "servers" . 22 counter packets 1 bytes 60,
                             "backup" . "servers" . 22 counter packets 2 bytes 120,
                             "public" . "servers" . 5432 counter packets 10 bytes 600,
                             "staff" . "things" . 9100 counter packets 5 bytes 300,
                             "guests" . "things" . 9100 counter packets 1 bytes 60,
                             "things" . "world" . 8883 counter packets 1 bytes 60,
                             "staff" . "world" . 443 counter packets 5 bytes 300,
                             "guests" . "world" . 443 counter packets 5 bytes 300,
                             "world" . "public" . 443 counter packets 10 bytes 600,
                             "staff" . "public" . 443 counter packets 5 bytes 300,
                             "staff" . "servers" . 445 counter packets 10 bytes 600,
                             "things" . "servers" . 445 counter packets 1 bytes 60 }
        }
}
```

15 lines. Everything this company does over the network. Large routers do the same with [flow records](/networking/services/monitoring/), and the way of reading them is the same.

Read the list with somebody who knows the company, and put a reason behind each line. Most of them take ten seconds: `"staff" . "servers" . 445` is people opening files. If you can't find a reason for a line, mark it. We come back to it.

What this list *doesn't* have: UDP (write a second rule for it, with `meta l4proto udp`, without the flags) and everything between two machines on the same cable, because it doesn't go through the router (step 8).

### Step 3: Draw the zones

A **security zone**, or zone for short, is a group of machines for which the same rules are good. Two questions tell you what belongs together:

1. **Who needs it?** The same people, the same ports?
2. **What happens if one of them falls into the wrong hands?** Everything else in its zone is then lost as well. Do you want that?

The second question is the one that is often forgotten. It explains why the zones of this company look as they do:

- **The shop is not with the other servers.** The whole world may talk to it, so it is the one that will most likely be broken into. When that happens, it should stand alone. Such a zone is often called **DMZ**.
- **The things are by themselves.** A camera gets its last update in the year in which it was bought.
- **The guests** may go out to the internet, and nowhere else. These are machines you know nothing about.
- **The backup is by itself, and it fetches.** Look at the direction in the list: `"backup" . "servers" . 22`. The vault goes to the servers. The servers can't go to the vault. If they brought their data themselves, then whoever holds a server could also delete its backups. So this direction decides whether you still have something on the day after.
- **The administration has its own network.** The settings of switches, routers and servers can be reached only from there. This is not only about attackers. If the normal network is broken, you need a way in that does not depend on it.

And how many zones? As few as you can give a reason for. Six zones which somebody understands are better than sixty which nobody dares to touch.

### Step 4: Write it down as a table

Now the list from step 2 becomes a table of what is wanted. One line for each need, **with the reason**. This is the file `zones.nft`:

```text
# Who may talk to whom. One line for each need, with the reason.
table inet zones {
  set wanted {
    typeof iifname . oifname . tcp dport
    flags timeout
    elements = {
      "staff"  . "servers" . 445  comment "files",
      "staff"  . "things"  . 9100 comment "printing",
      "staff"  . "public"  . 443  comment "our own shop",
      "staff"  . "world"   . 443  comment "web",
      "guests" . "world"   . 443  comment "web",
      "world"  . "public"  . 443  comment "customers of the shop",
      "public" . "servers" . 5432 comment "the shop asks its database",
      "backup" . "servers" . 22   comment "the backup fetches",
      "backup" . "public"  . 22   comment "the backup fetches",
      "manage" . "servers" . 22   comment "administration",
      "manage" . "public"  . 22   comment "administration",
      "manage" . "backup"  . 22   comment "administration"
    }
  }
```

Give it to your colleagues to read. They don't have to know nftables for that. Everybody understands "staff, things, 9100, printing", and everybody can say "but we also need ...".

You will have noticed that it has only 12 lines, and the list had 15. Three were left out, because nobody knew a reason for them. This is on purpose. The next step is there for that.

### Step 5: First watch, then refuse

The second half of the file, and the most important word in it is `accept`:

```text
  set refused {
    typeof iifname . oifname . tcp dport
    flags dynamic
    counter
    size 1000
  }
  chain forward {
    type filter hook forward priority filter; policy accept;
    ct state established,related accept
    meta l4proto { icmp, ipv6-icmp } limit rate 20/second accept
    iifname . oifname . tcp dport @wanted accept
    add @refused { iifname . oifname . tcp dport }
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
                elements = { "guests" . "things" . 9100 counter packets 1 bytes 60,
                             "things" . "world" . 8883 counter packets 1 bytes 60,
                             "things" . "servers" . 445 counter packets 1 bytes 60 }
```

Three pairs would have been refused. If you had switched the wall on straight away, three phone calls would have come, and after the third the boss would have said: "Turn that off again." Now you have time. Who is it?

```text
middle$ nft list set inet look who | grep -A9 elements
                elements = { 10.2.50.7 . 198.51.100.10 . 8883,
                             10.2.50.9 . 10.2.30.5 . 445 }
        }
}
```

(For this, a rule was added for an hour that also notes the addresses. You can do the same.) And now the work that only a human being can do. **Three lines, and three different answers:**

- **10.2.50.9 to 10.2.30.5, port 445.** That is the printer, at the file server. You go there and ask. "Of course! I scan the delivery notes, and then they are in the folder." A real need that nobody thought of. It gets a line in the table: `"things" . "servers" . 445 comment "the printer files its scans"`.
- **A guest at the printer, port 9100.** Somebody visiting wanted to print something. Is that wanted? You can't decide this from a log. It is a question for the company, and here the answer was: "They can send it to the front desk." So no line.
- **10.2.50.7 to the internet, port 8883.** The camera calls the company that made it. Nobody had known this. It *works* without that. So no line, and one more good reason for a zone for things.

A log like this always brings all three kinds: the forgotten need, the wish, and the thing you would never have known. Do another round until nothing new comes. Only then go on.

### Step 6: Refuse, and prove both halves

Two lines in the chain `forward` change:

```text
type filter hook forward priority filter; policy drop;
...
add @refused { iifname . oifname . tcp dport }
reject with icmpx admin-prohibited
```

`policy drop` closes the door even if somebody deletes the last line by accident. `reject` tells the machine at once that it may not, so that inside the house nobody has to wait for minutes. ([Drop or reject?](/networking/machines/firewalls/))

Load it as before, with `-c` first. Remember that `nft -f` with a file like this *adds* to what is there, so the old table must go in the same step. Put these two lines at the top of the file, and then it can be loaded as often as you like:

```text
table inet zones
delete table inet zones
```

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

And this is how the refusal looks to the one who gets it. The message sounds like a broken route, but it is the `reject` of our router:

```text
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

And think of yourself before you load this rule: do you come from `manage` at this moment? If not, you have just locked yourself out. [The rope for this case](/networking/machines/firewalls/) is on the page about firewalls. The same holds for every switch and every access point: their settings belong in `manage` too.

### Step 8: Find the ways around it

The wall is good. Now think like water: is there another way? There are four that are forgotten again and again.

**1. The other family.** Rules for IPv4 don't hold for IPv6. If there is an old table with `ip` instead of `inet`, it looks like this:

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
guest             no       no     no         .             .        no         yes           yes
shop              no      yes     no       yes            no        no         yes            no
outsider          no       no     no       yes            no        no         yes           yes
```

(The dots mean "no answer". The router also refuses here, but it only sends [a few such messages each second](/networking/ip/icmp/), and it has just sent several.)

**2. The machine with two cards.** Somebody once gave the file server a second card in the zone of the things, "so that the scans are faster":

```text
middle$ ways camera
from       share:445  db:5432  db:22  shop:443  printer:9100  vault:22  router:443  internet:443
camera           yes      yes    yes        no           yes        no          no            no
camera$ traceroute -n -w 1 -q 1 10.2.30.6
traceroute to 10.2.30.6 (10.2.30.6), 30 hops max, 60 byte packets
 1  10.2.50.5  1.689 ms
 2  10.2.30.6  0.918 ms
```

The camera reaches the database, and in the list of refusals there is nothing about it. How could there be? The packets never came past the router. You find this only from outside: with `ways`, or with `traceroute`, which shows a *different* first step than usual. The machine itself confirms it:

```text
share$ ip -br address; sysctl net.ipv4.ip_forward
lo               UNKNOWN        127.0.0.1/8 ::1/128
eth0@if132       UP             10.2.30.5/24 fd00:2:30::5/64 fe80::c889:56ff:fec2:4987/64
eth1@if148       UP             10.2.50.5/24 fe80::10e2:51ff:fec1:eebf/64
net.ipv4.ip_forward = 1
```

Two addresses in two zones, and `ip_forward = 1`: this is a router that nobody knows. Set it to 0 at once, and then take the second card away. As long as the card is there, whoever breaks into this server stands in both zones.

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
middle$ nft 'add element inet zones wanted { "public" . "servers" . 22 timeout 10s comment "moving the database, asked by Ann" }'
middle$ nft list set inet zones wanted | grep -A1 expires
                             "public" . "servers" . 22 timeout 10s expires 9s296ms comment "moving the …
                             "manage" . "servers" . 22 comment "administration",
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

Gone, without anybody having to think of it. Two things to know about this. An open connection goes on after the end, because it is an "established" one. And such a line lives only in memory, so after a restart it is gone too. For an exception, that is just right.

For the lines that stay, there is a counter. With `counter` in the definition of the set `wanted`, you see how often each one was used:

```text
middle$ nft list set inet zones wanted | grep packets
                elements = { "manage" . "public" . 22 counter packets 1 bytes 60 comment "administrati …
                             "backup" . "public" . 22 counter packets 1 bytes 60 comment "the backup f …
                             "manage" . "backup" . 22 counter packets 1 bytes 60 comment "administrati …
                             "manage" . "servers" . 22 counter packets 1 bytes 60 comment "administrat …
                             "backup" . "servers" . 22 counter packets 2 bytes 120 comment "the backup …
                             "public" . "servers" . 5432 counter packets 10 bytes 600 comment "the sho …
                             "staff" . "things" . 9100 counter packets 5 bytes 300 comment "printing",
```

Once a year, take this list and ask about each line: is it still used, and is the reason still true? A line with 0 is a candidate. But not on the same day: first take it out for a week, and see whether it turns up in `refused`.

### Step 10: Where to start in a real house

Not everywhere at once. Each of these steps is useful by itself, and after each you can stop:

1. **The guests.** They need nothing inside. Nobody will notice, and the largest group of unknown machines is out.
2. **The backup.** One machine, one direction. It is one afternoon, and it decides whether an encrypted Monday costs you a day or the company.
3. **The settings** of switches, routers and access points go to `manage`.
4. **The things.** Expect surprises, and let the log run for a long time.
5. **The public servers**, away from the inner ones.
6. **The rest**, by and by.

One zone for each evening. Log first, for two weeks or more. Tell the people beforehand, with a phone number for "something doesn't work any more". And on the evening when you start refusing, look at `refused` once more on the next morning, before the first call comes.

## Practise

### Six faults behind the wall

The lab knows six faults for this scene. It picks one and does not say which:

```bash
sudo ./netlab.sh break zones
```

It loads a complete `zones.nft` and gets one thing wrong.

1. `sudo ./netlab.sh check zones` tries 14 ways. Some should be open, some closed.
2. For everything that is NOT WORKING, ask first: is something closed that should be open, or the other way round? The first kind you will find in the set `refused`. The second kind you *can't* find there.
3. Look with `ways`, `ways -6` or `ways NAME`, then read `zones.nft`.
4. Say what is wrong, repair it, and load it again:

   ```bash
   sudo ./netlab.sh run middle 'nft delete table inet zones; nft -f zones.nft'
   ```

5. `check zones` once more. If everything passes, it tells you what it was. Then break it again.

<details class="solution" markdown="1">
<summary>The six faults, how they look, and the repair</summary>

**The rules hold only for IPv4.** One test fails: "over IPv6, neither". Everything looks perfect with `ways`, and `ways -6 guest` says "yes" eight times. The file begins with `table ip zones`. Make it `table inet zones` again, and take back what was changed for it: `meta l4proto { icmp, ipv6-icmp }` and `reject with icmpx admin-prohibited`. The old table has another name now, so delete `table ip zones` too.

**The file server has a second card.** One test fails: the camera reaches the database. In the file there is nothing wrong, and in `refused` there is no line about it. `traceroute` from the camera shows 10.2.50.5 as the first step. On `share`: `sysctl -w net.ipv4.ip_forward=0`, then remove the card with `ip link del eth1`. The camera also has a route that leads there: `ip route del 10.2.30.0/24`.

**The printer can't file its scans.** One test fails, and something *wanted* is closed. So `refused` has the answer: `"things" . "servers" . 445`. The line in the table is missing. Put it back, with its reason. Somebody who has no reason beside a line will sooner or later take it for a mistake.

**The settings of the router are open.** One test fails: the guest sees them. `forward` is complete, but in the chain `input` the rule with `{ 22, 443 }` is missing.

**The exception "until Friday".** One test fails: the shop can log in to the servers.

```text
middle$ ways shop
from       share:445  db:5432  db:22  shop:443  printer:9100  vault:22  router:443  internet:443
shop              no      yes    yes       yes            no        no          no            no
middle$ grep -n '"servers" . 22' zones.nft
14:      "public" . "servers" . 22   comment "temporary, for the move, until Friday",
16:      "backup" . "servers" . 22   comment "the backup fetches",
18:      "manage" . "servers" . 22   comment "administration",
```

Take line 14 out. If it is needed once more, then with a `timeout`.

**The way back is missing.** Seven tests fail at the same time, and all of them are things that should work:

```text
pc$ nc -vz -w 2 10.2.30.5 445
nc: connect to 10.2.30.5 port 445 (tcp) timed out: Operation now in progress
middle$ nft list set inet zones refused | grep packets | head -n 4
                elements = { "backup" . "manage" . 35846 counter packets 3 bytes 180,
                             "world" . "staff" . 48652 counter packets 3 bytes 180,
```

Look at the first pair: from `servers` to `things`, to a port with a high number. That is no question. It is an *answer*. Questions go to known ports such as 445, and answers to high, changing ones. When such pairs turn up among the refusals, the line `ct state established,related accept` is missing at the beginning of `forward`. The first packet gets through, and the answer dies at the door. So the caller waits, instead of getting a no.

</details>

### Three more

<details class="check">
<summary>After the change, the staff can open the file server by its address, but not by its name. What was forgotten, and where do you see it?</summary>
<p>DNS. The name server is in another zone, and DNS uses UDP port 53 (and sometimes TCP). The list of step 2 had only TCP in it, so nobody noticed. You see it in <code>refused</code> only if that set also notes UDP. When you watch, always watch both, and then think of the quiet helpers that every machine needs: DNS, DHCP (with a relay), the time, and updates.</p>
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
