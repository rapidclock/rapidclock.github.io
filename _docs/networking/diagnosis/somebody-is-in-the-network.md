---
title: "Somebody is in the network"
kind: playbook
description: "The morning after a break-in, from the first strange line to the last new password: is it real, what do you do first, how far did it go, and how do you come back."
level: Advanced
time: 130 min
prereqs:
  - /networking/design/attacks-and-defences/
  - /networking/design/who-may-talk-to-whom/
  - /networking/services/monitoring/
next:
  - /networking/services/a-sensor-on-the-wire/
  - /networking/diagnosis/case-files/
---

## The situation

Tuesday, 15 December, 08:40. You drink your coffee and look at the list that a small program makes each morning. Today it has one line that wasn't there yesterday: **the shop listens on port 8022.**

Perhaps it is nothing. Somebody has installed something and told nobody. That happens every week. Perhaps it is the worst day of the year.

What you do in the next hour decides a lot. Many people do one of two things. They restart the machine, and with that they destroy everything that could have told them what happened. Or they say "I'll look at it later", and later the files of the whole company are gone.

This page goes through such a day from the beginning to the end: on a complete small network, with its logs of two weeks, with two programs that are still running, and with the question that is asked last and matters most: **how far did it go?** After that you get a second alarm from the same company. It looks just as bad, and it is something quite different.

Everything here is seen from the side of those who defend. You will find out *that* somebody came in, and where, and how far they got. How they do it is not needed for that.

## The way through

### The scene

You need [the lab](/networking/foundations/the-lab/) with its second file, `netguard.sh`:

```bash
curl -O https://rapidclock.github.io/assets/labs/netguard.sh
sudo ./netlab.sh extra incident
```

The company is the one from [Who May Talk to Whom](/networking/design/who-may-talk-to-whom/). Its walls between the zones are up. These are the machines:

| Machine | Address | What it is |
| --- | --- | --- |
| `pc`, `pc2` | 10.2.10.21, .22 | the desks of Ben and Mia |
| `share`, `db` | 10.2.30.5, .6 | the files, and the database of the customers |
| `shop` | 10.2.40.10 | the shop, open to the world |
| `printer`, `camera` | 10.2.50.9, .7 | things |
| `vault` | 10.2.60.8 | the backup |
| `admin` | 10.2.99.2 | your desk |
| `middle` | | the router with the walls |
| `hall` | | the switch on which the desks hang |

You work on `admin`: `sudo ./netlab.sh shell admin`, then `cd /run/netlab/incident`. There you have this:

```text
admin$ cat logs/README; wc -l logs/*.log
router-flows    start, seconds, from, to, port, bytes sent, bytes received
router-dns      time, who asked, for which name
router-refused  time, from, to, port: what the wall between the zones refused
shop-web        who, time, what they asked for, status, bytes
shop-ssh, db-logins, share-files   who came in, and what they opened
   2019 logs/db-logins.log
   1517 logs/router-dns.log
   5643 logs/router-flows.log
    799 logs/router-refused.log
    540 logs/share-files.log
     15 logs/shop-ssh.log
   6063 logs/shop-web.log
  16596 total
```

(The logs were written for this lesson, so that you have two weeks to look at. The programs, the connections and everything that you repair are real, and they never leave the lab.)

### Step 1: Know what is normal

"Strange" only means "different from always". So you need a picture of *always*, and you have to make it while everything is fine. Three lists are enough for a small company:

**1. Which doors are open?** The command `ports` asks every machine. The answer from a good day lies in a file, and each morning a program compares the two:

```text
admin$ diff list-of-ports.txt <(ports)
14a15
> shop 8022
```

This is the line from this morning. (`>` means "only in the new list".)

**2. Who talks to whom?** The router writes one line for each conversation: when, how long, from, to, port, bytes sent, bytes received. Look only at the machines at which *no person* is sitting:

```bash
# pairs.sh: which of our machines talk to whom? Without the desks and the guests.
awk '$3 ~ /^10/ && $3 !~ /^10.2.[12]0/ { print $3, "->", $4, $5 }' | sort -u
```

```text
admin$ grep -v ^2026-12-15 logs/router-flows.log | bash pairs.sh
10.2.40.10 -> 10.2.30.6 5432
10.2.40.10 -> 198.51.100.20 443
10.2.50.9 -> 10.2.30.5 445
10.2.60.8 -> 10.2.30.5 22
10.2.60.8 -> 10.2.30.6 22
10.2.60.8 -> 10.2.40.10 22
10.2.60.8 -> 198.51.100.40 443
10.2.99.2 -> 10.2.30.5 22
10.2.99.2 -> 10.2.30.6 22
10.2.99.2 -> 10.2.40.10 22
10.2.99.2 -> 10.2.60.8 22
```

Eleven pairs in two weeks. That is all! **Machines without people are boring, and this makes them the best alarm that you can have.** Ben visits a new website every day, so a new name on his computer says nothing. A database that does something new for the first time in its life says a lot.

And has something been added? `new-pairs.sh` compares one day with all the days before:

```text
admin$ bash new-pairs.sh 2026-12-14
admin$ bash new-pairs.sh 2026-12-15
10.2.40.10 -> 198.51.100.66 443
```

Yesterday nothing. Today one line: the shop talks to 198.51.100.66.

**3. How much goes out?** For each machine and each day:

```text
admin$ awk '$3 == "10.2.40.10" && $4 !~ /^10/ { sum[substr($1, 1, 10)] += $6 }
  END { for (day in sum) print day, sum[day] }' logs/router-flows.log | sort | tail -n 4
2026-12-12 3240
2026-12-13 3240
2026-12-14 3240
2026-12-15 26520430
```

The shop always sends 3,240 bytes a day by itself: four times it asks for updates. Today, 26 million.

Three small lists, and all three of them point at the same machine. None of them needed an expensive program.

### Step 2: Six signs, and their innocent twins

These are the typical signs of a break-in in the records of a network. (Nearly half of all victims miss them. They hear of it from others, or from the attackers.) Each has a twin which looks the same and is harmless. So **one sign is never proof. It is a question.**

| The sign | The innocent twin | What separates them |
| --- | --- | --- |
| **A new open port** | an update, a colleague's test | Which program is it, since when, and who started it? |
| **One machine tries many others** | the monthly count of all devices, the monitoring | Does it come at a known time, from a known machine? |
| **A call home, regular as a clock** | looking for updates, chat, monitoring | To whom? Since when? Do *all* machines of this kind do it? |
| **Much data going out at night** | the backup | Is it the known target, and about the same amount as always? |
| **Strange names in DNS** (why: below) | virus scanners, large websites | One name each minute, or a thousand different ones? Does a conversation follow? |
| **Failed logins, then a success** | a forgotten password | One user or many? Was somebody sitting there? What did they do after that? |

The fifth one needs an explanation. Whoever owns a domain also runs its name server, and this server gets to see *every question* about names in it. So a program can hide something in the question itself: it asks for `the-first-30-letters.example.org`, then for `the-next-30-letters.example.org`, and at the other end somebody writes them down. **The data leaves in the names**, through the company's own name server, and in the records of conversations there is nothing. That is why a thousand different long names below one domain are a bad sign, above all when no conversation follows.

Let us look at three of the pairs in our own logs.

**Regular calls.** How many seconds lie between two calls?

```text
admin$ bash rhythm.sh 10.2.40.10 198.51.100.66
    261 60
     88 61
      1 49
      1 12
admin$ bash rhythm.sh 10.2.10.21 192.0.2.141
    311 300
admin$ bash rhythm.sh 10.2.10.21 192.0.2.10
      1 8849
      1 8710
      1 8244
      1 7640
```

(The first number is "how often", the second is the seconds.) The shop calls every 60 or 61 seconds. Ben's computer also calls somebody, every 300 seconds on the dot. The third one is Ben himself, reading the news: no rhythm at all. So a rhythm tells you only: *this is a program, not a person*. Whether the program is a bad one is not in it. Remember the 300. We come back to it.

**Many doors.** Who was refused by the walls, without the camera, which knocks every half hour?

```text
admin$ awk '$2 !~ /^10.2.50/ { print substr($1, 1, 13), $2 }' logs/router-refused.log | sort | uniq -c
     32 2026-12-07T10 10.2.99.2
     20 2026-12-10T09 10.2.10.21
     32 2026-12-14T10 10.2.99.2
     25 2026-12-15T03 10.2.40.10
```

Three machines. The one of the administration did it twice, on Mondays at ten: that is your own count of the devices. It is in the calendar. The other two are not in any calendar.

**Failed logins:**

```text
admin$ grep -h failed logs/*.log | cut -d" " -f2- | sort | uniq -c
      6 login failed  user=mia  from 10.2.10.22
     31 sql   failed  user=postgres  from 10.2.40.10
admin$ grep -A1 failed logs/share-files.log | tail -n 2; grep -A1 failed logs/db-logins.log | tail -n 2
2026-12-07T07:59:25 login failed  user=mia  from 10.2.10.22
2026-12-07T07:59:48 login ok      user=mia  from 10.2.10.22
2026-12-15T03:09:23 sql   failed  user=postgres  from 10.2.40.10
2026-12-15T03:12:01 sql   ok      user=shop      from 10.2.40.10
```

Mia on a Monday morning after the weekend: six attempts, eleven seconds apart, then the right one. Seventeen seconds later she opens her first file, and she was at her desk on that day. And the database: 31 attempts, one every five seconds, at three in the morning, for a user that the shop never uses. Then a success under *another* name. There, nobody remembered their password. There, somebody **found** one.

### Step 3: Open a book

Before you touch anything, take a sheet of paper or a file, and write down each thing with the time:

```text
08:40  ports: shop listens on 8022. Not known.               (me)
08:44  new pair: shop to 198.51.100.66. 26 MB out this night. (me)
08:46  called Ann. She has not installed anything.            (me)
```

This feels like a waste of time. In three days, it will be the most valuable thing that you have. You will be asked, "When did you know that?" And you will have done forty things, and no longer know in which order.

**Get a second person now.** One acts, the other one writes and thinks along. And don't talk about it by e-mail or on the company's chat, as long as you don't know who is reading there. Use the telephone.

### Step 4: Is it real? Look, and change nothing

Three lists point at the shop. Now look at the machine itself, without changing anything:

```text
shop$ ss -ltnp | grep 8022
LISTEN 0      128          0.0.0.0:8022      0.0.0.0:*    users:(("python3",pid=18854,fd=3))
shop$ timeout 26 tcpdump -ni eth0 "tcp[tcpflags] & (tcp-syn|tcp-ack) == tcp-syn and dst host 198.51.100.66"
03:27:28.162641 IP 10.2.40.10.42246 > 198.51.100.66.443: Flags [S], seq 1997910893, win 64240, options …
03:27:38.176734 IP 10.2.40.10.36008 > 198.51.100.66.443: Flags [S], seq 2950844254, win 64240, options …
shop$ ps -o lstart,user,args -p 18854
                 STARTED USER     COMMAND
Tue Dec 29 03:27:17 2026 root     python3 /run/netlab/incident/thumb_cache 198.51.100.66 10 8022
```

A program called `thumb_cache`. It holds the port open, and it calls out. Every ten seconds in the lab (in the logs, every minute; and the date is that of my recording). The name is chosen so that you read over it. You have not installed it, Ann has not, and it isn't part of the shop's software.

Two witnesses who don't know of each other say the same: the router's records, and the machine itself. (The list of ports isn't a third one. It comes from the machine, too.) **That is enough. It is real.**

And the most frequent mistake in this minute: `kill`. Then the program is gone, and with it the answer to "what has it been doing?" Besides, the one who put it there has probably prepared a way to come back.

### Step 5: Where else?

You know one thing about the stranger: the address 198.51.100.66. Is there a name that belongs to it? What did the shop ask DNS for in this night, and what on the days before?

```text
admin$ grep '^2026-12-15.* 10.2.40.10' logs/router-dns.log | cut -d' ' -f3- | sort | uniq -c
     35  cdn-status.example
      2  updates.shop-software.example
admin$ grep '10.2.40.10' logs/router-dns.log | grep -v ^2026-12-15 | cut -d' ' -f2- | sort | uniq -c
     56 10.2.40.10  updates.shop-software.example
```

`cdn-status.example` is new. So now you know two things. **Search everywhere for everything that you know.** Don't look only at the machine that you happened to notice:

```text
admin$ awk '$3 == "cdn-status.example" { print $2 }' logs/router-dns.log | sort | uniq -c
      3 10.2.10.22
     35 10.2.40.10
admin$ awk '$4 == "198.51.100.66" { print $3 }' logs/router-flows.log | sort | uniq -c
     35 10.2.10.22
    352 10.2.40.10
```

It is not only the shop. **10.2.10.22 is Mia's computer.** Nobody had it on their list. No new port, no open door, nothing in the morning's list, because `pc2` belongs to a person, and we had left those out.

This is the moment at which most people go wrong. They clean the one machine, and go home happy. And the stranger looks on through the other one, now warned.

What is `pc2` doing at this moment?

```text
pc2$ ss -tnpi dst 198.51.100.66 | grep -v "TIME-WAIT"
State Recv-Q Send-Q Local Address:Port   Peer Address:PortProcess
ESTAB 3      0         10.2.10.22:54232 198.51.100.66:443  users:(("python3",pid=18856,fd=4))
         cubic wscale:7,7 rto:201 rtt:0.937/0.119 ato:40 mss:1448 pmtu:1500 rcvmss:536 advmss:1448 cwnd:10 bytes_sent:130000 bytes_acked:130001 byte …
pc2$ ss -tni dst 198.51.100.66 | grep -o "bytes_sent:[0-9]*"
bytes_sent:174000
```

An open connection to the same address, and a few seconds later it has sent 44 kB more. The records of the router say *nothing* about this one. They write a line only when a conversation has **ended**. So for "what is going out right now?", ask the machine itself. And ask the router for its table of open connections, with `conntrack -L -d 198.51.100.66` on `middle`. It is the better witness of the two, because nobody has broken into it.

### Step 6: Cut now, or watch a little longer?

This is the hardest decision of the day. If you cut at once, you may miss a third machine, and the stranger knows that you know. If you wait, more is lost. A simple rule helps:

- **Something is leaving right now, or is being destroyed right now:** cut at once.
- **It only calls home:** take half an hour to find all the machines, and then cut all of them **in the same minute**.

Here, data is leaving from `pc2`. So it is now, and for both at the same time: go to step 7, and come back here for the logs. They lie on your own machine and don't run away. Only one thing is worth the minute before the cut:

**Save what will be gone after the cut.** The script `snapshot.sh` from [the first five minutes](/networking/design/attacks-and-defences/) writes down the connections, the programs and the logged-in users. It lies in the folder, and the result goes to *your* machine and not to the suspect one:

```bash
cd /run/netlab/incident
sudo chown "$USER" mine
sudo ~/netlab.sh run shop bash snapshot.sh > mine/shop.txt
sudo ~/netlab.sh run pc2 bash snapshot.sh > mine/pc2.txt
```

(Type this in a normal shell of your own computer. The second line is there because of a trap: `sudo` is only for the command, and the `>` belongs to *you*. If the folder is not yours, you read `Permission denied`, and there is no snapshot.)

**After the cut, there is time for the rest.** First the strange program itself, because somebody may want to examine it: when was the file made, a fingerprint, and a copy on your machine. Note the times *before* you read the file. Reading it can change the time of the last reading (`%x`), and nobody can bring the old one back:

```text
shop$ stat -c "%w made, %y changed, %x read, %U, %s bytes" /run/netlab/incident/thumb_cache; sha256sum /run/netlab/incident/thumb_cache | cut -c1-40
2026-12-29 14:41:50.913000000 +0000 made, 2026-12-29 14:41:50.914000000 +0000 changed, 2026-12-29 14:41:51.369000000 +0000 read, root, 724 bytes
46e88dfc307541a896576456a46cb646917bc724
```

(The fingerprint is cut here, only for this page. Keep the whole of it.) At work: `ssh shop 'sudo cat /PATH/thumb_cache' > mine/thumb_cache.suspect`. Don't start it, and don't send it to a public website for checking, because its owner may be watching there.

Has the file been deleted while the program runs? A compiled program is still there as `/proc/NUMBER/exe`. But look first where this points to. Here it is `/usr/bin/python3.12`, because our stranger is a *script*, and Python only reads it. A deleted script is gone, so for scripts, copy the file early.

And then the logs. Most systems delete them after some weeks, and a stranger does it sooner. Make a copy, and a fingerprint of each file:

```text
admin$ cp -a logs mine/logs; cd mine; sha256sum *.txt logs/*.log > SUMS; wc -l SUMS; sha256sum -c SUMS | tail -n 2
9 SUMS
logs/shop-ssh.log: OK
logs/shop-web.log: OK
```

With `SUMS`, you can show in half a year that nobody has changed the files since. Put a copy of `SUMS` somewhere else, or print it.

### Step 7: Cut it off, and leave it running

First, what goes wrong most often. It is a stressful moment, and somebody quickly adds a rule to the router:

```text
middle$ nft add rule inet zones forward iifname public counter drop
shop$ nc -w 2 198.51.100.66 443 < /dev/null; echo $?
0
middle$ nft add rule inet zones forward ip saddr 10.2.10.22 counter drop
middle$ nft -a list chain inet zones forward
table inet zones {
        chain forward { # handle 1
                type filter hook forward priority filter; policy drop;
                ct state established,related accept # handle 5
                meta l4proto { icmp, ipv6-icmp } limit rate 20/second burst 5 packets accept # handle 7
                iifname . oifname . meta l4proto . th dport @wanted accept # handle 8
                iifname "things" oifname "servers" ip saddr 10.2.50.9 tcp dport 445 accept comment "th …
                meta l4proto { tcp, udp } add @refused { iifname . oifname . meta l4proto . th dport } …
                reject with icmpx admin-prohibited # handle 12
                iifname "public" counter packets 0 bytes 0 drop # handle 17
                ip saddr 10.2.10.22 counter packets 0 bytes 0 drop # handle 18
        }
}
pc2$ ss -tni dst 198.51.100.66 | grep -o "bytes_acked:[0-9]*"
bytes_acked:26001
pc2$ ss -tni dst 198.51.100.66 | grep -o "bytes_acked:[0-9]*"
bytes_acked:50001
```

No error message. Both rules are in the list. And the data keeps flowing: some seconds later, 24,000 bytes more have arrived. `add` puts a rule at the **end**, and there, everything has long been decided. Look at the counters of the two new rules: 0 packets. The running connection is even let through by the very first line, `established`.

So it has to be `insert`, which puts a rule at the **top**. And the rule has to hold for IPv6 as well: `ip saddr` speaks only about IPv4, so even at the top, the second rule would leave `pc2` a way out. A rule with the name of the zone holds for both. For the shop, we use the router. For `pc2`, the plug at the switch:

```text
middle$ nft insert rule inet zones forward iifname public oifname != manage counter reject
middle$ nft insert rule inet zones forward oifname public iifname != manage counter reject
hall$ ip link set pc2 down
middle$ nft list chain inet zones forward | head -n 8
table inet zones {
        chain forward {
                type filter hook forward priority filter; policy drop;
                oifname "public" iifname != "manage" counter packets 0 bytes 0 reject
                iifname "public" oifname != "manage" counter packets 0 bytes 0 reject
                ct state established,related accept
                meta l4proto { icmp, ipv6-icmp } limit rate 20/second burst 5 packets accept
                iifname . oifname . meta l4proto . th dport @wanted accept
```

Two different ways, and both have their reason:

- **At the switch**, the machine is alone. It can't even reach its neighbour any more. But you can't look into it over the network either. You have to walk there.
- **At the router**, a whole zone is alone, and one door stays open: yours, from `manage`. You can look into it from your desk. But inside the zone, everybody still reaches everybody. Here the shop is the only one in its zone, so that is fine.

Neither of them is the power switch. The programs are still running, with everything that they have in memory.

**Then prove it.** Both halves again: the bad ones can't get out, and the others can still work.

```text
middle$ ways shop
from       share:445  db:5432  db:22  shop:443  printer:9100  vault:22  router:443  internet:443
shop              no       no     no       yes            no        no          no            no
pc2$ ss -tnp dst 198.51.100.66
State    Recv-Q Send-Q Local Address:Port   Peer Address:PortProcess
ESTAB    3      30000     10.2.10.22:48340 198.51.100.66:443  users:(("python3",pid=14293,fd=4))
SYN-SENT 0      1         10.2.10.22:57444 198.51.100.66:443  users:(("python3",pid=14293,fd=3))
admin$ nc -w 2 10.2.40.10 22 < /dev/null
shop, port 22
```

The connection of `pc2` still says `ESTAB`, because nobody has told it anything. But 30,000 bytes are waiting in its *Send-Q*, and nothing gets away. (That `shop` still reaches `shop:443` is itself.) And the test of the lab, all together:

```text
$ sudo ./netlab.sh check incident
  works        the strange program on the shop no longer gets out
  works        nor the one on pc2
  works        nor over IPv6
  works        the shop does not reach the database any more
  works        pc2 does not reach the files
  works        nor its neighbour
  works        both programs still run, with all they know
  works        the administration can still look at the shop
  works        the others have their files
  works        and the internet
  works        and the backup goes on
Everything works.
```

Two things you should know at this point. **The shop is closed now.** This costs money, and it isn't your decision alone, so tell the boss *before*. And the backup of the shop has been switched off as well, on purpose: otherwise it would copy the damage over the good copies during the night.

It is 09:20. You can breathe.

### Step 8: One time for all

Now the real question: what has happened? The answer is spread over seven logs, and there is a trap in it. **Every machine writes the time of its own clock.** So first find out how wrong each clock is. For that, you need something that two of them have seen. The backup comes every night, and everybody notes it:

```text
admin$ grep "10.2.60.8 *10.2.[34]" logs/router-flows.log | tail -n 3
2026-12-15T01:00:00  122 10.2.60.8     10.2.40.10        22     400000   10500000
2026-12-15T01:05:00  127 10.2.60.8     10.2.30.6         22     400000   11000000
2026-12-15T01:10:00   71 10.2.60.8     10.2.30.5         22     400000   95000000
admin$ tail -n 1 logs/shop-ssh.log; grep backup logs/db-logins.log | tail -n 1
2026-12-15T00:52:48 Accepted publickey for backup from 10.2.60.8
2026-12-15T01:05:41 ssh   ok      user=backup    from 10.2.60.8
```

The router says that the vault came to the shop at 01:00:00. The shop says 00:52:48. So the shop is **7 minutes and 12 seconds slow**, 432 seconds. The database: 01:05:00 and 01:05:41. It is 41 seconds **fast**.

Then collect. Look for the machine, for the address, for large numbers, in every log. The most important finds:

```text
admin$ grep 203.0.113.77 logs/shop-web.log | cut -c1-90
203.0.113.77 [2026-12-14T14:12:59] "GET /admin" 404 162
203.0.113.77 [2026-12-14T14:13:04] "GET /login.php" 404 162
203.0.113.77 [2026-12-14T14:13:09] "GET /wp-login.php" 404 162
203.0.113.77 [2026-12-14T14:13:14] "GET /backup.zip" 404 162
203.0.113.77 [2026-12-14T14:13:19] "GET /.env" 404 162
203.0.113.77 [2026-12-14T14:13:24] "GET /old/" 404 162
203.0.113.77 [2026-12-14T14:13:29] "GET /test/" 404 162
203.0.113.77 [2026-12-14T14:13:34] "GET /plugins/" 404 162
203.0.113.77 [2026-12-14T14:13:39] "GET /plugins/slider/" 404 162
203.0.113.77 [2026-12-14T14:13:44] "GET /plugins/gallery/" 200 1830
203.0.113.77 [2026-12-14T14:13:49] "GET /plugins/gallery/readme.txt" 200 1830
203.0.113.77 [2026-12-15T02:39:39] "POST /plugins/gallery/upload.php" 200 31
203.0.113.77 [2026-12-15T02:39:53] "GET /media/thumb_0412.php" 200 12
203.0.113.77 [2026-12-15T03:24:28] "POST /media/thumb_0412.php" 200 9
admin$ grep "^2026-12-15.*10.2.40.10" logs/router-refused.log | sed -n "1p;\$p"
2026-12-15T03:02:06 10.2.40.10  10.2.30.5    22
2026-12-15T03:02:30 10.2.40.10  10.2.99.2    3389
admin$ awk '$3 == "10.2.40.10" && $1 > "2026-12-15T02:40" && ($6 > 100000 || $7 > 100000)' logs/router-flows.log
2026-12-15T03:11:20   74 10.2.40.10    10.2.30.6       5432       9100   26300000
2026-12-15T03:19:02   51 10.2.40.10    198.51.100.66    443   26410000      41000
admin$ awk '$3 == "10.2.10.22" && $1 > "2026-12-15"' logs/router-flows.log | head -n 5
2026-12-15T08:04:10    6 10.2.10.22    10.2.40.10       443       2100      64000
2026-12-15T08:05:02    1 10.2.10.22    198.51.100.66    443        310        171
2026-12-15T08:06:02    1 10.2.10.22    198.51.100.66    443        310        190
2026-12-15T08:07:02    1 10.2.10.22    198.51.100.66    443        310        178
2026-12-15T08:08:02    1 10.2.10.22    198.51.100.66    443        310        180
admin$ awk '$3 == "10.2.10.22" && $7 > 100000000' logs/router-flows.log
2026-12-15T08:20:30  660 10.2.10.22    10.2.30.5        445     910000  641000000
```

Write each find into the file `mine/notes.txt`, one line for each: whose log it is (`shop`, `db` or `router`), *its* time, and what happened. For example: `shop 2026-12-15T02:39:39 the same one: POST /plugins/gallery/upload.php, 200`. Never correct the time in your head. And then let a small script do the calculation:

```bash
# one-time.sh: bring all clocks to the time of the router, and sort
while read -r who when what; do
  case $who in shop*) wrong=432 ;; db*) wrong=-41 ;; *) wrong=0 ;; esac
  right=$(($(date -u -d "$when" +%s) + wrong))
  echo "$(date -u -d "@$right" "+%d. %T")  $who  $what"
done | sort
```

```text
admin$ bash one-time.sh < mine/notes.txt
14. 14:20:11  shop  203.0.113.77 tries eleven doors, finds /plugins/gallery/
15. 02:46:51  shop  the same one: POST /plugins/gallery/upload.php, 200
15. 02:47:05  shop  and opens /media/thumb_0412.php
15. 02:47:40  router  the shop asks for cdn-status.example, for the first time ever
15. 03:02:06  router  the shop tries 25 doors inside. All refused
15. 03:06:12  db  31 failed logins as postgres, from the shop
15. 03:11:20  db  a login as shop works
15. 03:11:20  router  26 MB from the database to the shop
15. 03:19:02  router  26 MB from the shop to 198.51.100.66
15. 03:31:40  shop  203.0.113.77 once more: POST /media/thumb_0412.php
15. 08:04:10  router  pc2 opens the shop's page
15. 08:05:02  router  pc2 calls 198.51.100.66
15. 08:20:30  router  pc2 reads 641 MB from the file server
```

Read it aloud. It is a story, and each sentence leads to the next:

On **Monday afternoon** somebody tries the doors of the shop and finds a picture gallery, `gallery`, a small extra program that nobody has updated for a long time. **At night at 02:46:51** they come back and put a file on the server through it. Half a minute later, this file calls home. A quarter of an hour later, the shop tries 25 doors inside the company. **The walls refuse all of them.** Then it goes to the only place that it is allowed to go: to the database. It guesses the password of `postgres` 31 times without luck. Then it takes the one that is in the shop's own settings, because the shop has to have it. **26 MB, the whole database of customers**, comes to the shop, and eight minutes later goes to the stranger.

And in the morning Mia opens the page of the shop, as every day.

How exact is this? Most logs write whole seconds, and between the call and the line in the log another second or two can go by. So two events that are less than about five seconds apart can also have been the other way round. Never build a story on such a pair. And a clock drifts: measure it with something from the *same* night, not with last month's backup.

If you had taken the times as they stand in the logs, the shop would have called home *eight minutes after* somebody put the file there. And the 26 MB would have left the database 41 seconds *before* the login. With stories like that, people search for a second way in that never existed.

### Step 9: How far did it go?

For each machine that is affected, ask three questions.

**What could it reach?** Not everything in the world. You have a table of what the walls allow, and here is the reward for it. The shop: inside, only the database. But it also had a way out to the whole internet, and that was the way for the 26 MB (step 10 closes it). `pc2`: the files, the printer, the shop and the internet. The vault was refused, and the servers' logins too. So the backups are good. In a flat network, the answer to this question would have been "everything", and you would have to rebuild every machine in the house.

**What was on it?** Every password and every key that was *lying* on this machine, or was *typed* on it, is now known to somebody else. On the shop: the password for the database, the key of its certificate. On `pc2`: whatever Mia has typed since 08:05, and whatever her browser had saved.

**Who came past it?** One line of the timeline is easily overlooked. At 03:31 the stranger comes back to the shop, and changes something. After that, Mia's computer only had to *open* the page. She is not the only visitor:

```text
admin$ awk '$2 > "[2026-12-15T03:24:28]" && $1 !~ /^10/ { print $1 }' logs/shop-web.log | sort | uniq -c
      4 203.0.113.122
      2 203.0.113.129
      1 203.0.113.132
      2 203.0.113.14
      3 203.0.113.156
      4 203.0.113.165
      1 203.0.113.17
      3 203.0.113.176
      1 203.0.113.198
      3 203.0.113.57
      1 203.0.113.76
admin$ awk '$2 > "[2026-12-15T03:24:28]" { print $1 }' logs/shop-web.log | grep ^10 | sort -u
10.2.10.22
```

These are all visitors since then who are not from our own house, and one line below it, the one who is. (The time in this log is the shop's own, 03:24:28.) **Eleven customers.** They have to be told.

Is the stranger still among them? The list begins *after* the stranger's own last visit, so no. Look at such lists twice before you count: whoever writes "twelve customers" and means eleven and a burglar has to explain it later.

And what about the file server? `pc2` has read 641 MB there, on other days it is about 30. `share-files.log` says only how many: about 1,900 in eleven minutes, and not which ones. So treat everything that Mia may open there as known, too.

**And what do you say if you don't know?** In our story the answer is clear. Often it isn't: the logs reach back only three days, or the machine has kept none. "Nothing was taken" and "we have found nothing" are two different sentences, and only the second one is true then. Say what you know, what you don't know, and by when you will know more:

> "A stranger was on the shop's server from 02:47 on. From there, 26 MB went out. We think it was the customers' database, and we will be sure this afternoon. Whether they read files on the file server, we don't know yet. The machines are cut off, and the backups are good."

Write down beside each open question what could still answer it (the records of the provider, the logs of the database, the company at which the shop is hosted), and what can never be answered any more.

### Step 10: Come back

Now you know enough. In this order:

1. **Close the door through which they came.** The old gallery goes, or gets its update. Is it anywhere else?
2. **Build the machines anew. Don't clean them.** You have found one program. You don't know whether it is the only one. Take the backup from *before* the first bad event. The one of 01:00 that night is good, because the break-in was at 02:46:51. So the timeline pays for itself once more.
3. **Change everything that was on them:** the password for the database, the key of the certificate, all of Mia's passwords, first the one for her e-mail. Also end the sessions that are open, because a new password alone doesn't throw anybody out.
4. **Make the wall better.** Here it had a line that was too wide:

   ```text
   middle$ grep -n "looks for updates\|@wanted" /run/netlab/zones/zones.nft
   19:      "public" . "world"   . tcp . 443  comment "the shop looks for updates",
   38:    iifname . oifname . meta l4proto . th dport @wanted accept
   ```

   The shop needs *one* server, and was allowed to go to the whole world. That was the way out for the 26 MB. Narrower:

   ```text
   iifname "public" ip daddr 198.51.100.20 tcp dport 443 accept comment "updates of the shop"
   iifname . oifname . meta l4proto . th dport @wanted accept
   ```

   So the line with the updates goes out of the table `wanted`, and the first of these two lines goes into the chain, in front of the second. Now be careful when you load the file. Its first two lines throw the old table away, and with the old table your two `reject` lines from step 7 disappear, too. **Then the shop would be back on the net before it is clean.** So write the quarantine into the file as well, at the top of the chain `forward`:

   ```text
   # Quarantine since 15 December, 09:15. Out when the shop is built anew. Ann
   iifname "public" oifname != "manage" counter reject
   oifname "public" iifname != "manage" counter reject
   ```

   ```text
   middle$ nft -f /run/netlab/zones/zones.nft; nft list chain inet zones forward
   table inet zones {
           chain forward {
                   type filter hook forward priority filter; policy drop;
                   iifname "public" oifname != "manage" counter packets 0 bytes 0 reject
                   oifname "public" iifname != "manage" counter packets 0 bytes 0 reject
                   ct state established,related accept
                   meta l4proto { icmp, ipv6-icmp } limit rate 20/second burst 5 packets accept
                   iifname "public" ip daddr 198.51.100.20 tcp dport 443 accept comment "updates of the s …
                   iifname . oifname . meta l4proto . th dport @wanted accept
                   iifname "things" oifname "servers" ip saddr 10.2.50.9 tcp dport 445 accept comment "th …
                   meta l4proto { tcp, udp } add @refused { iifname . oifname . meta l4proto . th dport }
                   reject with icmpx admin-prohibited
           }
   }
   shop$ nc -vz -w 2 198.51.100.20 443; nc -vz -w 2 198.51.100.66 443
   nc: connect to 198.51.100.20 port 443 (tcp) failed: Connection refused
   nc: connect to 198.51.100.66 port 443 (tcp) failed: Connection refused
   ```

   When the shop is built anew, these three lines go, and you load the file again. Now both halves can be proven:

   ```text
   shop$ nc -vz -w 2 198.51.100.20 443; nc -vz -w 2 198.51.100.66 443
   Connection to 198.51.100.20 443 port [tcp/https] succeeded!
   nc: connect to 198.51.100.66 port 443 (tcp) failed: No route to host
   ```

5. **Only then plug in again,** and look at the three lists from step 1 every hour for a week. Those who have been inside once like to come back.
6. **Tell those who have to know.** The customers whose data is gone. The authority: in the European Union within 72 hours after you have learned of it, if it is about people's data, and other countries have rules of their own. These hours run while you are still searching. So report what you know by then, and add the rest later. The law allows that. The insurance, and the police. Write down who told whom, and when. This isn't your decision alone either, but you are the one who has to say in time that the clock is running.

And then, a week later, one more question, without looking for somebody to blame: **What would have told us earlier?**

```text
admin$ bash new-pairs.sh 2026-12-14; bash new-pairs.sh 2026-12-15
10.2.40.10 -> 198.51.100.66 443
admin$ grep -m1 "10.2.40.10 *198.51.100.66" logs/router-flows.log
2026-12-15T02:47:40    1 10.2.40.10    198.51.100.66    443        310        174
```

`new-pairs.sh` runs once each morning. If it ran every five minutes, it would have called out at about 02:50. The database went at 03:11. There were **more than twenty minutes** in between, and in all this time the stranger had only knocked at doors that stayed shut. Two weeks of patience and one line of `awk` would have been enough.

### Step 11: The second alarm

It is Thursday. Everything runs again, and everybody is a little nervous. Ann goes through the old logs once more and calls you: "There is somebody else! **Ben's computer.** It has three of the six signs!"

She is right:

1. On 10 December at 09:28 it tried 20 doors on all our machines.
2. Since then, it calls somebody every 300 seconds, on the dot.
3. It asks DNS for names that look like nonsense.

And Ben knows nothing of it.

Would you cut it off? Stop here for a moment, and look for yourself. The logs are the same ones.

<details class="solution" markdown="1">
<summary>What it is, and what shows it</summary>

**Which doors?** Not simply 20. *These* 20:

```text
admin$ awk '$2 == "10.2.10.21" { print $4 }' logs/router-refused.log | sort | uniq -c
      7 515
      7 631
      6 9100
```

9100, 631 and 515 are the three ports of printers, and nothing else. On every machine the same three. Whoever wants to break in is interested in logins, files and databases. This one is looking for **a printer**.

**What was before it?** Go back a few minutes:

```text
admin$ grep "^2026-12-10T09.*10.2.10.21" logs/router-dns.log | head -n 8
2026-12-10T09:07:03 10.2.10.21  travel.example
2026-12-10T09:21:08 10.2.10.21  www.printer-maker.example
2026-12-10T09:29:01 10.2.10.21  updates.system.example
2026-12-10T09:29:02 10.2.10.21  741d38209f7f90c2365f0620.status.printer-maker.example
2026-12-10T09:34:02 10.2.10.21  dd4c3df84728a217de4ad116.status.printer-maker.example
2026-12-10T09:39:02 10.2.10.21  7e1e3f4eb43aedd097c952df.status.printer-maker.example
admin$ grep "^2026-12-10T09.*10.2.10.21" logs/router-flows.log | head -n 8
2026-12-10T09:07:03   35 10.2.10.21    192.0.2.91       443       3000    3443000
2026-12-10T09:21:08   95 10.2.10.21    192.0.2.140      443      21000  184300000
2026-12-10T09:28:47    1 10.2.10.21    10.2.50.9       9100        120         90
2026-12-10T09:29:01    3 10.2.10.21    192.0.2.200      443       1900      33000
2026-12-10T09:29:02    1 10.2.10.21    192.0.2.141      443        650        210
2026-12-10T09:32:01   25 10.2.10.21    10.2.30.5        445     744000    4772000
2026-12-10T09:34:02    1 10.2.10.21    192.0.2.141      443        650        210
2026-12-10T09:39:02    1 10.2.10.21    192.0.2.141      443        660        210
```

At 09:21 Ben's computer fetches 184 MB from the company that makes the printer. Seven minutes later the search begins, and it finds the printer. Every strange name ends in `.status.printer-maker.example`. The nonsense in front is the number of the call.

**How much goes out?**

```text
admin$ awk '$4 == "192.0.2.141" { n++; out += $6; if ($6 > max) max = $6 } END { print n, out / n, max }' logs/router-flows.log
315 650.321 660
```

About 650 bytes each time, and never more than 660. That is a note, not a database.

**When?**

```text
admin$ awk '$4 == "192.0.2.141" { print substr($1, 12, 2) }' logs/router-flows.log | sort | uniq -c
     32 08
     31 09
     36 10
     36 11
     36 12
     36 13
     36 14
     36 15
     36 16
```

Only when the computer is switched on. Not once at night.

So: Ben has installed the program for the new printer, and had forgotten it by lunchtime. It looks for printers everywhere, and reports to its maker every five minutes. **Three signs, and no attack.**

It wasn't one fact that decided this. It was that *all* of them fit into one simple story: a person did something, at a normal hour, and everything after that follows from it. With the shop it was the other way round. There, no harmless story fits all the lines.

And now? You don't just close it. Take Ben's "I don't know anything about that" seriously, because he really didn't know. Switch off the reports in the program's settings, or let the wall refuse them. Write the pair into the list of known things, with the date and the reason, so that nobody has to go through this again in March. And say thank you to Ann. **An alarm that turns out to be nothing is not a mistake.** If you laugh about it, the next one will not be reported.

</details>

### The first hour, on one card

| Minute | What | What not |
| --- | --- | --- |
| 0 | Write down the time and what you see. Fetch a second person | Discuss it in the company's chat |
| 5 | Is it real? Two witnesses that don't know of each other | `kill`, restart, delete |
| 15 | Search for each sign on *all* machines | Clean the first one that you find |
| 25 | Is something leaving right now? Then go on at once | Wait for certainty |
| 30 | Snapshot of the suspects | Save it on the suspect machine |
| 35 | Tell the boss: this will be off now | Ask for permission for an hour |
| 40 | Cut all of them off at the same time. They keep running | The power switch |
| 45 | Prove it: they can't get out, the others can work | Trust the rule because there was no error |
| 50 | Copy the strange file and the logs, with fingerprints | Wait until tomorrow: logs are deleted |
| 60 | Correct the clocks, begin the timeline | Correct times in your head |

Print it. On that day you will not look for this page.

## Practise

### Six mornings

The lab has six more mornings of the same company. Some are bad, some are not:

```bash
sudo ./netlab.sh break incident
```

It puts everything you know into the folder `morning`, and begins with `alarm.txt`. Take ten minutes for each.

1. Which of the six signs is it? What would its innocent twin be?
2. Read all the files, the calendar too. **Look for one line that fits only one of the two stories.**
3. Write down your verdict in one sentence, with this line. Then what you do next, and what you *don't* do.
4. `sudo ./netlab.sh reveal`. Then `break incident` again, for the next one. (As long as there is a new one, you never get the same morning twice. `sudo ./netlab.sh faults` lists all the names, if you want one of them again.)

<details class="solution" markdown="1">
<summary>The six mornings (read only what you have already decided)</summary>

**"The wall has refused 180 attempts from 10.2.99.7."** *Nothing bad.* It looks like the worst one, with an unknown address on the network of the administration. The calendar decides: "Ann: put up the new machine that counts our devices, first run at 10". And the first attempt is at 10:00:02. The switch adds that the port is in the server room, and that it was plugged in within this appointment. Still, call Ann, because a calendar can be read by strangers too. Then put the machine on the list.

**"The line was busy early on Sunday."** *Bad.* The innocent twin would be the backup, and it is in the records: every night at 03:30, about 300 MB, to 198.51.100.40. The other line is a different thing: from Ben's computer, to an address never seen before, 4.18 GB. Half an hour earlier it had read 4.12 GB from the file server. And the calendar has Ben in the mountains, without a telephone. What was read has gone out. Next: cut off `pc`, end Ben's sessions, and then find out how his computer could be switched on and logged in.

**"Almost 4,000 failed logins since Friday."** *Nothing bad.* One user, one machine, exactly every 60 seconds, all through the weekend. And never a success. Somebody who guesses passwords tries many names, or makes pauses. The first failure is at 16:05 on Friday, and at 16:00 all machines' passwords were changed. The printer doesn't know its new one. Next: enter it at the printer. (And note that an alarm which rings 4,000 times for a printer hides a real one. A limit would help.)

**"The name server has twice as much to do."** *Bad.* A thousand names in 17 minutes, all from `pc2`, all below one single domain, each with 52 random characters. No conversation follows after any of them. The data is **in the names**: `quick-notes.example` has its own name server, and it receives every question. That is why the flow records are empty. Compare it with Ben's printer program: one name every five minutes, and a conversation after each. Next: cut off `pc2`, block the domain on the resolver, search for it on the other machines. At 52 characters for each question it was about 30 kB, so not a large file, but enough for every password in the house.

**"share 8000."** *No attack, but a hole.* Ben, on the evening before, from the machine of the administration, with a program that gives out a folder. The calendar says why: the plans had to go to the printing house. The wall refused Mia, so they found a way around it, over the database server. Next: ask Ben, then stop the program. And give them a proper way for such things, because otherwise they will do it again. If there had not been anything in the calendar, the same line would have been a reason for alarm.

**"There was no alarm."** *Bad, and the most quiet of them all.* Ann was connected from home since Saturday evening. At 02:59 on Sunday, Ann comes in a *second* time, from 203.0.113.91, and in the minute before, the same address had failed as Mia and as Ben. Three names from one address: that is somebody with a list. And then this second Ann was at the vault for 33 minutes. The appointment in the calendar ("move the backup") explains the first login and makes the second one look harmless. Next: call Ann (by telephone), end both sessions, new passwords, a second factor for the tunnel, and look at once whether the backups are still there.

</details>

### Three more

<details class="check">
<summary>You find the strange program on a server on Friday at 17:30. It calls home once a minute, and nothing is going out. The server is needed for the weekend. The boss says: "Let's watch it until Monday." What do you say?</summary>
<p>That watching is only allowed for as long as you are really watching. The stranger works at night and at the weekend, because then nobody is looking. In our story, half an hour lay between the first call and the lost database. A compromise: take an hour today to look for the same sign everywhere. Then cut off the server from the internet, and let it go on serving inside if it really has to. Then somebody stays reachable, with an alarm on every new pair. And whoever decides this writes it into the book, with name and time.</p>
</details>

<details class="check">
<summary>On the suspect server, <code>ss</code> shows nothing strange, and the list of programs doesn't either. But the router notes a call to an unknown address every minute from this server. Whom do you believe?</summary>
<p>The router. Whoever controls a machine can also change what it says about itself: its logs, and even the commands with which you look. The router stands outside and has no reason to lie. This is why the records of <em>other</em> machines are worth so much, and why logs should be sent to another machine at once. It could still be something harmless that is too short for a snapshot, so listen with <code>tcpdump</code> on the router. But don't believe the server just because it says it is innocent.</p>
</details>

<details class="check">
<summary>The logs on the web server end on Tuesday at 02:51 and begin again at 03:20. What does that tell you?</summary>
<p>First, think of the innocent twin: was the machine restarted, was the disk full, did the log file change at that time, as every night? The other days show you whether there is always a gap. If not, somebody has cut something out, and then the gap itself is a find: something happened in these 29 minutes. Look for this time in the logs of the router, the database and the name server, which nobody could reach. And from now on, send the logs away at once.</p>
</details>

## Check yourself

<details class="check">
<summary>Why is a database server that asks for a new name a better alarm than a laptop that asks for a hundred new names?</summary>
<p>Because it always does the same. In two weeks our machines without people had eleven pairs in all. If a twelfth comes, there is a reason, and it can be found in minutes. With people, the new is normal, and an alarm for it would ring all day.</p>
</details>

<details class="check">
<summary>You have a suspect machine and want to stop it from sending. Why not switch it off?</summary>
<p>With the power, you lose everything that is only in memory: the running programs, the open connections, who is logged in, sometimes even the key with which files were encrypted. Pull the network and not the power. It can't do any more harm, and it can still tell you everything.</p>
</details>

<details class="check">
<summary>You block an address at the router, there is no error, and the data goes on flowing. Name the two most probable reasons.</summary>
<p>The rule is at the end, behind another one that has already said yes. Or the connection was open before, and an early rule for "established" lets it through. Both are solved by a rule at the very top (<code>insert</code>). The counter of the rule shows it at once: if it stays at 0, no packet has ever come to it. And if it rises and the data goes on flowing, look for the other way: a rule with <code>ip saddr</code> or <code>ip daddr</code> says nothing about IPv6.</p>
</details>

<details class="check">
<summary>The web server writes 02:39:39, the router 02:46:51. How do you find out whether this is the same event?</summary>
<p>Look for something else that both have certainly seen, such as the backup that comes every night. If the difference is the same there (7 minutes 12 seconds), it is the clock, and the two lines are the same event. Correct the times with this number. And afterwards, let all machines get the time from the same place, with NTP.</p>
</details>

<details class="check">
<summary>You have rebuilt the web server from the backup, and all passwords are new. Two days later the same strange program is there again. What was forgotten?</summary>
<p>Most probably the door itself: the backup brought the old extra program back, with the same hole. Or the backup is from a time after the break-in and brought the stranger back, too. Or a second machine is affected, from which they came again. So the order is: find the door, find all machines, find the time of the first bad event, and only then restore.</p>
</details>
