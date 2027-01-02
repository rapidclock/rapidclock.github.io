---
title: "A sensor on the wire"
kind: playbook
description: Let a machine listen to a copy of all traffic, write a rule for it, sort ten alarms into two real ones and eight harmless ones, and find out when the sensor itself has gone deaf.
level: Intermediate
time: 100 min
prereqs:
  - /networking/services/monitoring/
  - /networking/tools/tcpdump/
  - /networking/ip/nat/
next:
  - /networking/diagnosis/the-method/
  - /networking/tools/wireshark/
---

## The situation

The [firewall](/networking/machines/firewalls/) lets through what is allowed, and throws away the rest. It does not look at what is *inside* the allowed things. The web server writes down who has asked for which page. It does not know what the computers in the office do. The [monitoring](/networking/services/monitoring/) sees that a line is full, not what is in it.

So on a Tuesday, at 00:32, somebody fetches a file with the password of the database from your web server. The firewall says: port 80, allowed. The web server says: status 200, all good. The monitoring says: green. Three systems have seen it, and none of them has said a word.

Between them, something is missing that **reads along and knows what bad things look like**. Such a machine is called an *intrusion detection system*, **IDS** for short. We call it the sensor.

It has its own dark side, and most of this page is about that. A sensor calls out ten times a day, and eight times it is wrong. After three weeks nobody listens any more. And one day it calls out no longer, and everybody is glad about the quiet, but in truth somebody has pulled out a cable. You will learn to put a sensor in the right place, to sort its alarms, and to notice when it has gone deaf.

## The way through

### The scene

You need [the lab](/networking/foundations/the-lab/) with its second file, `netguard.sh`:

```bash
sudo apt install -y suricata jq
curl -O https://rapidclock.github.io/assets/labs/netguard.sh
sudo ./netlab.sh extra sensor
```

A new machine, `sensor`, is there. The program on it is **[Suricata](https://docs.suricata.io/)**, which is free and used in many companies. Open a shell on it and go to its folder: `sudo ./netlab.sh shell sensor`, then `cd /run/netlab/sensor`. There you find `suricata.yaml` (the settings), `harbor.rules` (the rules) and `log/eve.json` (what it has seen). Some commands run on `web`, the web server. Open a second shell there, and go into the same folder.

### Step 1: How does it hear anything?

A [switch](/networking/link/switching/) sends each frame only to where it belongs. A machine that hangs on it hears nothing of the others. So somebody has to make it a copy. There are two ways:

- **A mirror port.** The switch sends everything that goes through port A to port B as well. Every better switch can do this. Cisco calls it SPAN.
- **A tap.** A small box in the cable, which passes everything on and gives out a copy. It needs no switch, and it can't forget its settings.

In the lab, two switches make a copy: `sw1` at its port `gw`, where the office router hangs, and `sw3` at its port `web`, with the web server. On a bought switch this is one line in its settings. Here Linux is the switch, and there it is done with `tc`:

```text
sw3$ tc qdisc show dev web | grep clsact; tc filter show dev web ingress | grep mirred; tc filter show dev web egress | grep mirred
qdisc clsact ffff: parent ffff:fff1
        action order 1: mirred (Egress Mirror to device copy) pipe
        action order 1: mirred (Egress Mirror to device copy) pipe
sensor$ ip -br address
lo               UNKNOWN        127.0.0.1/8 ::1/128
office@if170     UP
shop@if172       UP
sensor$ tcpdump -n -c 6 -i shop tcp port 80
00:44:58.840798 IP 203.0.113.2.45812 > 192.0.2.80.80: Flags [S], seq 3832722474, win 64240, options [mss 1460,sackOK …
00:44:58.844338 IP 192.0.2.80.80 > 203.0.113.2.45812: Flags [S.], seq 473007404, ack 3832722475, win 65160, options …
00:44:58.872201 IP 203.0.113.2.45812 > 192.0.2.80.80: Flags [.], ack 1, win 502, options [nop,nop,TS val 4034368602 …
00:44:58.877684 IP 203.0.113.2.45812 > 192.0.2.80.80: Flags [P.], seq 1:82, ack 1, win 502, options [nop,nop,TS val …
```

`clsact` is a place at the port where you can hang up such rules. `ingress` is what comes *into* the switch at this port, so it is what the web server says. `egress` is what goes *out* of it, so what the web server hears. `mirred … mirror to device copy` sends a copy of it to the port `copy`, where the sensor hangs. (The word `Egress` in the output appears in both lines, and it means something else: the *copy* goes out at the port `copy`.) **There must be one line for each of the two directions**, otherwise the sensor hears only half of every conversation.

The two cards of the sensor have **no address**. They only listen. Nobody in the network can talk to them, and that is what you want: a machine that hears everything is a worthwhile target. A real sensor has a third card for you, in the **management network**: a network of its own, only for looking after the devices.

`tcpdump` is the first test for every sensor. It must show packets of **other** machines, and it must show **both directions**. Remember this for later.

### Step 2: Where should it stand?

The card `office` hears what goes to and from the office router. The card `shop` hears what goes to and from the web server. Send the same request past both. The test word in the address, `/sensor-test`, is known to the first rule:

```text
laptop$ curl -4 -s -o /dev/null http://www.harbor.example/sensor-test
sensor$ jq -c 'select(.alert.signature_id == 1000001) | [.in_iface, .src_ip, .src_port, .dest_ip]' log/eve.json
["office","192.168.10.20",52824,"192.0.2.80"]
["shop","203.0.113.2",52824,"192.0.2.80"]
```

Same connection, same source port, and two different senders. In between is the [address translation](/networking/ip/nat/). **A sensor outside of the router only ever says "it was the office".** Which of the 40 computers it was, you can then only find out with the router's own list, if it keeps one. So the first sensor belongs *inside*, before the translation.

And what does the card `office` not hear? The laptop and the desk hang on the same switch. What they say to each other does not pass the router, so there is no copy of it. **A sensor only sees what goes past its place.** Write down for each sensor what it can't see. Otherwise somebody will one day say: "The sensor saw nothing, so nothing happened."

### Step 3: Read a rule

```text
$ sudo ./netlab.sh run sensor grep 1000002 /run/netlab/sensor/harbor.rules
alert http $EXTERNAL_NET any -> $HOME_NET any (msg:"Somebody asks for a file with secrets";
    flow:established,to_server; http.uri; content:"/.env"; endswith; sid:1000002; rev:1;)
```

In the file it is one line. The part in front of the bracket says **who with whom**, the part in the bracket says **what**.

| Part | Meaning |
| --- | --- |
| `alert` | report it. It does not stop anything |
| `http` | only where HTTP is spoken, on whatever port |
| `$EXTERNAL_NET any -> $HOME_NET any` | from outside to our own machines, any port |
| `msg` | what you will read at 3 a.m. So write a sentence |
| `flow:established,to_server` | in a complete connection, and in the direction of the question |
| `http.uri; content:"/.env"; endswith` | the address of the page ends with this |
| `sid`, `rev` | the number of the rule, and its version. Numbers from 1,000,000 on are for your own rules |

`$HOME_NET` is a list in `suricata.yaml`. **It is the most important line of the whole installation**, because nearly every rule contains it:

```text
$ sudo ./netlab.sh run sensor grep -A2 address-groups /run/netlab/sensor/suricata.yaml
  address-groups:
    HOME_NET: "[192.168.0.0/16, 192.0.2.0/24, 203.0.113.0/29, 2001:db8::/32]"
    EXTERNAL_NET: "!$HOME_NET"
```

Nobody writes all rules alone. There are collections with tens of thousands of them, some free, and `suricata-update` fetches them. Take those that fit your own programs. A rule about a mail server that you don't have can only do one thing: be wrong.

### Step 4: Write a rule, and test it

The new rule should report when a password goes over the wire in the open. HTTP has a simple login, in which name and password stand in a line `Authorization: Basic`.

The order is always the same: write it, let the program check it, load it, **and show both that it calls and that it is quiet**. Empty the log before a test (`: > log/eve.json`), otherwise you count old alarms too:

```text
sensor$ : > log/eve.json
sensor$ cat >> harbor.rules
alert http any any -> any any (msg:"A password goes by in the clear"; flow:established,to_server;
    http.header; content:"Authorization: Basic"; sid:1000010; rev:1;)
sensor$ suricata -T -c suricata.yaml -l test
i: suricata: This is Suricata version 7.0.3 RELEASE running in SYSTEM mode
i: suricata: Configuration provided was successfully loaded. Exiting.
$ sudo ./netlab.sh reload suricata
laptop$ curl -4 -s -o /dev/null -u test:test http://www.harbor.example/
laptop$ curl -4 -s -o /dev/null http://www.harbor.example/
sensor$ jq -c 'select(.alert) | [.in_iface, .src_ip, .alert.signature]' log/eve.json
["office","192.168.10.20","A password goes by in the clear"]
["shop","203.0.113.2","A password goes by in the clear"]
```

(Write the rule in one line. It is only broken here because of the width.) Two requests, one with a password and one without. Two alarms: the one with the password, seen at two places. The other one is quiet. That is a proof.

You have tested it with the invented login `test:test`. **To test a rule you never need the real bad thing.** You need something harmless that has the same mark. For the big collections, put a small file on your own web server and fetch it from another computer. Nothing needs to stand in it but the line `uid=0(root) gid=0(root) groups=0(root)`. The free collection has a rule that looks for exactly this (number 2100498). Older instructions name a public page for it, `testmynids.org`. It is gone, and the name is for sale.

### Step 5: What is left when everything is encrypted?

Now the same login over HTTPS:

```text
laptop$ curl -4 -s -o /dev/null -u test:test https://www.harbor.example/
sensor$ jq -c 'select(.alert) | [.in_iface, .src_ip, .alert.signature]' log/eve.json | wc -l
2
```

Still two. The password went by, and the sensor saw only noise. Today most of the traffic looks like this. This is what remains:

```text
sensor$ jq 'select(.event_type == "tls" and .in_iface == "office")' log/eve.json | head -n 16
{
  "timestamp": "2026-12-29T00:32:17.186360+0000",
  "flow_id": 112914755905601,
  "in_iface": "office",
  "event_type": "tls",
  "src_ip": "192.168.10.20",
  "src_port": 52458,
  "dest_ip": "192.0.2.80",
  "dest_port": 443,
  "proto": "TCP",
  "pkt_src": "wire/pcap",
  "tls": {
    "sni": "www.harbor.example",
    "version": "TLS 1.3"
  }
}
```

The name of the server, the version of [TLS](/networking/services/tls/), and from the flow records who, when, how long and how much. That is less than you would like, and more than most people think. You can still answer:

- Does this computer talk to a name that nobody else in the house talks to?
- Does it do so every 60 seconds, all night long?
- Does it send out 4 GB, although it otherwise only fetches?
- Is it a TLS connection without a name, to a bare address?

Some companies open the encryption at a [proxy](/networking/services/proxies/) and encrypt it again. That page tells you the price. The other way is to listen where it is open anyway: **behind** the point where your own servers take off the encryption.

### Step 6: Ten alarms

Now let an ordinary day go by. It takes half a minute. Empty the log first, so that your own tests are not in it:

```text
sensor$ : > log/eve.json
$ sudo ./netlab.sh run sensor sensor-day
sensor$ jq -c 'select(.alert) | [.timestamp[11:19], .in_iface, .src_ip, .dest_ip, .alert.signature]' log/eve.json
["00:32:17","shop","198.51.100.77","192.0.2.80","Somebody asks for a file with secrets"]
["00:32:17","shop","198.51.100.80","192.0.2.80","Words of a database language in an address"]
["00:32:19","shop","198.51.100.77","192.0.2.80","Somebody asks for a file with secrets"]
["00:32:21","office","198.51.100.85","192.168.10.20","A Windows program is being fetched"]
["00:32:21","shop","198.51.100.77","192.0.2.80","Somebody asks for a file with secrets"]
["00:32:23","office","192.168.20.5","192.168.10.20","One machine knocks at many ports"]
["00:32:23","office","198.51.100.90","192.168.10.30","A Windows program is being fetched"]
["00:32:25","shop","198.51.100.77","192.0.2.80","Somebody asks for a file with secrets"]
["00:32:25","office","2001:0db8:0010:0000:0000:0000:0000:0030","2001:0db8:0080:0000:0000:0000:0000:0080","Words of a database language in an address"]
["00:32:25","shop","2001:0db8:0010:0000:0000:0000:0000:0030","2001:0db8:0080:0000:0000:0000:0000:0080","Words of a database language in an address"]
```

Ten alarms, and in the end two of them are real. Before you read on, guess which.

For each alarm, ask the same four questions, in this order:

1. **What exactly was seen?** Not the title, but the content: which address, which name, which file.
2. **What was the answer?** An attempt that was refused is like bad weather: it comes every day, and it passes. An attempt that was answered is an incident.
3. **Who is it, and is this their job?** The backup server that contacts every machine at night does its work.
4. **What does a second witness say,** one that does not depend on the sensor? The log of the server, of DNS, or a person.

**The four with the secret file.** A robot goes through the internet and asks every web server for a file called `.env`, in which programs keep their passwords. This happens to every server in the world, several times a day. So what was the *answer*?

```text
sensor$ jq -c 'select(.alert.signature_id == 1000002) | [.timestamp[11:19], .src_ip, .http.url, .http.status, .http.length]' log/eve.json
["00:32:17","198.51.100.77","/.env",404,162]
["00:32:19","198.51.100.77","/shop/.env",404,162]
["00:32:21","198.51.100.77","/backup/.env",404,162]
["00:32:25","198.51.100.77","/old/.env",200,74]
web$ grep "\.env" ../nginx/access.log
198.51.100.77 - - [29/Dec/2026:00:32:17 +0000] "GET /.env HTTP/1.1" 404 162 "-" "Mozilla/5.0 zgrab/0.x"
198.51.100.77 - - [29/Dec/2026:00:32:19 +0000] "GET /shop/.env HTTP/1.1" 404 162 "-" "Mozilla/5.0 zgra …
198.51.100.77 - - [29/Dec/2026:00:32:21 +0000] "GET /backup/.env HTTP/1.1" 404 162 "-" "Mozilla/5.0 zg …
198.51.100.77 - - [29/Dec/2026:00:32:25 +0000] "GET /old/.env HTTP/1.1" 200 74 "-" "Mozilla/5.0 zgrab/ …
```

Three times 404, "there is no such file". Weather. The fourth time **200, and 74 bytes**. It was there, and now it is gone. **This is the first real one.** All four alarms had the same title and the same sender. The only difference is in the answer.

**The three with the database language.** The words `union` and `select` also appear in attacks on databases:

```text
sensor$ jq -c 'select(.alert.signature_id == 1000003) | [.in_iface, .src_ip, .http.url, .http.status]' log/eve.json
["shop","198.51.100.80","/?q=union+jack+flag,+select+size",200]
["office","2001:0db8:0010:0000:0000:0000:0000:0030","/edit?text=How+to+join+the+union+and+select+a+delegate",404]
["shop","2001:0db8:0010:0000:0000:0000:0000:0030","/edit?text=How+to+join+the+union+and+select+a+delegate",404]
```

Somebody is looking for a flag in the shop, and an employee is writing a text about a trade union. The last two lines are *one* event, which passed both cards. So it was two happenings, and three alarms. The rule is too simple. It is a candidate for step 7.

**The one with the many ports.** 192.168.20.5 is our own file server, and every night it checks which doors are open on the computers. It is its job. But have you *known* this, or only assumed it? Ask the one who has set it up, once, and write it down.

**The two Windows programs:**

```text
sensor$ jq -c 'select(.alert.signature_id == 1000004) | [.src_ip, .dest_ip, .http.hostname, .http.url, .http.http_user_agent, .http.length]' log/eve.json
["198.51.100.85","192.168.10.20","software.harbor.example","/printer-driver-4.2.exe","HarborUpdater/2.1",2522]
["198.51.100.90","192.168.10.30","198.51.100.90","/invoice_2026.exe","Mozilla/5.0 (Windows NT 10.0)",2522]
```

The first comes from a server with a name, fetched by the program that is responsible for updates, and it is called like a driver. The second comes from **a bare address without a name**, it is called *invoice*, and it is a program. No invoice is a program. **This is the second real one.** What did the desk do afterwards?

```text
sensor$ jq -c 'select(.event_type == "flow" and .src_ip == "192.168.10.30" and .dest_ip == "198.51.100.90") |
    [.flow.start[11:19], .dest_port, .flow.bytes_toserver, .flow.bytes_toclient]' log/eve.json
["00:32:23",80,515,3080]
["00:32:25",8443,409,352]
["00:32:28",8443,409,352]
["00:32:32",8443,409,352]
["00:32:35",8443,343,352]
["00:32:38",8443,409,352]
sensor$ jq -c 'select(.dns.type == "query" and .src_ip == "192.168.10.30") |
    [.timestamp[11:19], .dns.rrname, .dns.rrtype]' log/eve.json
["00:32:19","www.harbor.example","A"]
["00:32:19","www.harbor.example","AAAA"]
["00:32:25","www.harbor.example","A"]
["00:32:25","www.harbor.example","AAAA"]
```

Two seconds after the download it begins to contact the same address on port 8443, about every three seconds, always with the same few bytes. And it never asked DNS for this address, which a person's browser nearly always does. **For this, there was no alarm.** You only found it because you went on reading after the alarm. An alarm is the beginning of the work, not the result.

### Step 7: First aid

**For the file:** find out who has fetched it, not only this one time. Take it away. And then the step that is often forgotten: **the password in it is no secret any more.** It has to be changed, even if "probably nothing happened". Then lock the kind of thing, not only the one file. In nginx, all names that begin with a dot:

```text
web$ grep "\.env.* 200 " ../nginx/access.log
198.51.100.77 - - [29/Dec/2026:00:32:25 +0000] "GET /old/.env HTTP/1.1" 200 74 "-" "Mozilla/5.0 zgrab/ …
web$ rm ../www/old/.env
web$ sed -i "s|    location = /old |    location ~ /\\\\.(?!well-known) { return 404; }\n&|" ../nginx.conf; grep -A1 "return 404" ../nginx.conf
    location ~ /\.(?!well-known) { return 404; }
    location = /old { return 301 /; }
$ sudo ./netlab.sh reload nginx
web$ cp ../www/index.html ../www/.test
laptop$ curl -s -o /dev/null -w "%{http_code}\n" http://www.harbor.example/.test; curl -s -o /dev/null -w "%{http_code}\n" http://www.harbor.example/
404
200
```

A new file with a dot is refused, and the shop still works. Both halves are proven. The part `(?!well-known)` is an exception. Without it, your [certificate](/networking/services/certificates/) could no longer be renewed in some weeks, because the authority fetches a file from `/.well-known/`. Every lock has such a corner. Look for it before the lock goes in.

**For the desk:** take it off the network, but don't switch it off. What is in its memory is gone when the power is gone. Block it by its hardware address, on the router or on the switch:

```text
gw$ nft insert rule inet filter forward ether saddr 02:00:00:00:10:30 counter drop
desk$ curl -s -m 3 http://198.51.100.90/ || echo "no answer"
no answer
laptop$ curl -s http://www.harbor.example/
<h1>Harbor</h1>
```

This stops the desk at the router. The other computers on its switch can still be reached, so on a real switch you would close the port or move it into an empty VLAN. How you go on from here is a page of its own: what the desk has reached, what it has sent, and in which order you save the traces: [Somebody is in the network](/networking/diagnosis/somebody-is-in-the-network/).

(Before you go on in the lab, let the desk back in. The rule is the first one in its chain: `nft -a list chain inet filter forward` shows its number at the end of the line, and `nft delete rule inet filter forward handle NUMBER` takes it out.)

### Step 8: Make it quiet, but only as much as needed

The nightly check will call out every night. After two weeks nobody reads this title any more, and then it is also overlooked when it comes from another machine. So it has to become quiet. There is a right way and a wrong way:

```text
sensor$ echo "suppress gen_id 1, sig_id 1000005, track by_src, ip 192.168.20.5" >> threshold.config; cat threshold.config
# What shall be quiet? One line for each decision, with a reason and a date.
suppress gen_id 1, sig_id 1000005, track by_src, ip 192.168.20.5
$ sudo ./netlab.sh reload suricata
sensor$ : > log/eve.json
$ sudo ./netlab.sh run sensor sensor-day
sensor$ jq -r 'select(.alert) | .alert.signature + "  " + .src_ip' log/eve.json | sort | uniq -c | sort -rn
      4 Somebody asks for a file with secrets  198.51.100.77
      2 Words of a database language in an address  2001:0db8:0010:0000:0000:0000:0000:0030
      1 Words of a database language in an address  198.51.100.80
      1 A Windows program is being fetched  198.51.100.90
      1 A Windows program is being fetched  198.51.100.85
```

The line says: this rule, **for this one address**. Prove that it still calls for the others. The laptop knocks at 40 ports of the file server:

```text
laptop$ python3 -c '
import socket
for port in range(20, 60):
    s = socket.socket(); s.settimeout(0.3); s.connect_ex(("192.168.20.5", port)); s.close()'
sensor$ jq -c 'select(.alert.signature_id == 1000005) | [.timestamp[11:19], .src_ip]' log/eve.json
["00:41:07","192.168.10.20"]
```

The wrong way is the same line without `track by_src, ip …`. It silences the rule for everybody, for ever, and nothing will ever remind you of it.

**Sometimes one address is still too much.** Your file server sends a large backup to a provider every night, and the rule "a lot of data leaves the house" calls out. If you silence it for the file server, then this machine may send anything to *anybody*, and it is the very machine that a thief would empty. What you want to allow is a **pair**: this machine, to this target. `suppress` can't do that. A rule that begins with `pass` can. It goes into `harbor.rules`, like the others. Here with the rule for the ports, for the file server and the laptop:

```text
sensor$ tail -n 1 harbor.rules
pass tcp 192.168.20.5 any -> 192.168.10.20 any (msg:"The nightly check of the laptop, asked by Ann, 2026-12-29";
    flow:to_server; sid:1000020; rev:1;)
```

(Again one line in the file.) Do not forget `flow:to_server`. It means: only the conversations that the file server *begins*. Without it, the rule would also fit the file server's answers, and then no rule would look any more at what the laptop does on the file server. Before you try it, take the line with `suppress` out again. It still silences the file server towards *everybody*, and you would see nothing at all. Then empty the log, and let the file server knock, first at the laptop and then at the desk. (`knock.py` holds the four lines of Python from above, with `sys.argv[1]` as the address, and `import sys`.)

```text
sensor$ sed -i "/ip 192.168.20.5/d" threshold.config
$ sudo ./netlab.sh reload suricata
sensor$ : > log/eve.json
files$ python3 knock.py 192.168.10.20; sleep 21; python3 knock.py 192.168.10.30
sensor$ jq -c 'select(.alert) | [.src_ip, .dest_ip, .alert.signature]' log/eve.json
["192.168.20.5","192.168.10.30","One machine knocks at many ports"]
```

Nothing about the laptop, one alarm about the desk. The pair is quiet, and everything else still calls. But a `pass` is strong: **no** rule at all looks at this conversation any more. So make it as narrow as you can, with the port as well. And it is blind to three things: a backup that is ten times as large as usual, one that runs at noon and not at night, and one that doesn't come at all. For these, somebody has to count, every morning, with [the router's records](/networking/services/monitoring/#who-filled-the-line).

For the rule with `union` and `select`, silencing is not the answer. It is badly written. Either you make it more exact, or you throw it out. **A rule that has been wrong for three months protects nobody, and costs attention every day.** Write a reason and a date in front of every line, and read the list once a year.

### Step 9: Is it still listening?

A sensor that has gone deaf looks exactly like a network in which nothing happens. There are two kinds of deaf.

**It hears nothing, or only half.** Mirror ports are settings that nobody misses. After a restart or a change of the switch they are gone, and no user calls. The test is the test word, sent once an hour by a program. If the alarm does *not* come, that is the alarm. Nothing else is as certain, because it tests the whole way: the copy, the sensor, the rules and the log.

**It can't keep up.** A sensor must look at every packet, and if there are too many, it loses some without a word. To see this, stop the program for six seconds in the middle of a big copy. (In real life, a processor that is too small does the same.)

```text
files$ iperf3 -s > /dev/null &
laptop$ iperf3 -c 192.168.20.5 -t 12
sensor$ pkill -STOP Suricata; sleep 6; pkill -CONT Suricata
sensor$ jq -c 'select(.event_type == "stats") | [.timestamp[11:19], .stats.capture.kernel_packets, .stats.capture.kernel_drops]' log/eve.json | tail -n 3
["13:24:11",22084,20797]
["13:24:16",26564,20797]
["13:24:21",32346,20797]
```

(The process is called `Suricata-Main`, with a capital letter, and `pkill` is strict about that.) The third number is `kernel_drops`: what the kernel threw away because nobody fetched it. In these six seconds, everything could have gone by. This number belongs in your [monitoring](/networking/services/monitoring/), with an alarm of its own. When it goes up: leave out what you can't read anyway, for example the inside of the nightly encrypted backup, take fewer rules, or give it more processors.

There is a third place where packets get lost, and the sensor can't see that one at all. A mirror port that copies two directions of a full 1 Gbit/s line would have to send out 2 Gbit/s, over a cable that carries 1. The switch throws away the rest. Its own counter for the port shows it ("output drops").

### Step 10: Report, or stop?

Suricata can also sit *in* the line and throw away what fits a rule. Then it is an intrusion *prevention* system, **IPS**. In the day of step 6, it would have stopped the customer with the flag, the employee and the nightly check. And it would have become a machine without which nothing works.

So the order is: listen first, for weeks. Then block with single rules that have never been wrong. And decide beforehand what happens when the sensor fails: does the line stay open or closed? It is the same question as with [the login server](/networking/services/who-may-plug-in/).

**Another kind of sensor** you will hear about is **Zeek**. It has few alarms. It writes down everything it sees, neatly sorted: one file for connections, one for DNS, one for certificates, one for files. You go to it with a question ("who has ever talked to this address?"). Suricata tells you that you *have* a question. Larger companies run both on the same copy.

## Practise

### Six ways to go deaf

The lab knows six faults for this scene. It picks one and does not say which:

```bash
sudo ./netlab.sh break sensor
```

1. `sudo ./netlab.sh check sensor` tells you which tests fail. Which card, which rule, or everything?
2. Go along the way of a packet: does the copy arrive (`tcpdump -i office` or `-i shop`)? In both directions? Does the program count it (`kernel_packets`)? Does it recognise HTTP? Does the rule fit? Is the rule loaded, and is it allowed to speak?
3. Say what is wrong *before* you change anything. Then repair it. Rules and `threshold.config` need `sudo ./netlab.sh reload suricata`. Changes in `suricata.yaml` need `restart suricata`.
4. `sudo ./netlab.sh check sensor` again. When all tests pass, it tells you what it was. Then break it again. (With a name, such as `break sensor copy-gone`, you choose the fault, and the lab says at once what it has done.)

<details class="solution" markdown="1">
<summary>The six faults, how they look, and the repair</summary>

**The copy is gone.** Everything at the card `office` fails, and the counter there stands still, while people are working. On the switch, the line that makes the copy is missing:

```text
sw1$ tc qdisc show dev gw; tc filter show dev gw ingress
qdisc noqueue 0: root refcnt 2
```

Compare it with step 1. The repair, on `sw1`:

```text
sw1$ tc qdisc add dev gw clsact
sw1$ tc filter add dev gw ingress matchall action mirred egress mirror dev copy
sw1$ tc filter add dev gw egress matchall action mirred egress mirror dev copy
```

At work, the cause is usually a new switch, or a restart after which nobody had saved the settings.

**The copy has only one direction.** This one is nasty, because the counter runs and `tcpdump` shows packets. Look at the arrows:

```text
sensor$ tcpdump -n -c 6 -i shop tcp port 80
00:45:23.635091 IP 192.0.2.80.80 > 203.0.113.2.33712: Flags [S.], seq 3037885547, ack 133377244, win 65160, …
00:45:23.665769 IP 192.0.2.80.80 > 203.0.113.2.33712: Flags [.], ack 82, win 509, options [nop,nop,TS val 22 …
00:45:23.667516 IP 192.0.2.80.80 > 203.0.113.2.33712: Flags [P.], seq 1:262, ack 82, win 509, options [nop,n …
```

The web server speaks, and nobody seems to ask it anything. Without the questions, the sensor can't put the conversation together, and rules with `established` never fit. `sw3` makes a copy only of what the web server says (`ingress`), and not of what it hears (`egress`). So the second half has to come back:

```text
sw3$ tc filter show dev web ingress | grep mirred; echo; tc filter show dev web egress | grep mirred
        action order 1: mirred (Egress Mirror to device copy) pipe
sw3$ tc filter add dev web egress matchall action mirred egress mirror dev copy
```

**A filter leaves out port 80.** The same tests fail as before, but this time `tcpdump` shows both directions. So the copy is good, and the program does not take it. In the settings:

```text
sensor$ grep -B4 -A4 bpf suricata.yaml
  - interface: shop
    cluster-id: 99
    bpf-filter: "not tcp port 80"
```

Somebody wanted to save work, perhaps for one evening. Take the line out, and `sudo ./netlab.sh restart suricata`. A reload is not enough for this one, because the filter is set when the program opens the card.

**`HOME_NET` is not complete.** Only the test with IPv6 fails. In the list, the last network is missing: the company has had IPv6 for a year, and nobody has told the sensor. Every rule with `-> $HOME_NET` is blind for half of the traffic. Add `2001:db8::/32`, restart. When you take over a sensor, compare this list with [the map of the network](/networking/diagnosis/map-a-network/) first.

**A rule was not loaded.** One rule is silent, and the test of the settings says why:

```text
sensor$ suricata -T -c suricata.yaml -l test
i: suricata: This is Suricata version 7.0.3 RELEASE running in SYSTEM mode
E: detect-parse: bad option value formatting (possible missing semicolon) for keyword content: '"/.env" endswith'
E: detect: error parsing signature "alert http $EXTERNAL_NET any -> $HOME_NET any (msg:"Somebody asks for a file with secrets"; flow:established,to_server; http.uri; content:"/.env" endswith; sid:1000002; rev:1;)" from file /run/netlab/sensor/ …
E: suricata: Loading signatures failed.
```

A semicolon is missing in line 3. The dangerous thing is that the program starts anyway, with all other rules, and only one line in its log tells you so. So always run `suricata -T` before you load something. Repair the line, then `sudo ./netlab.sh reload suricata`.

**Somebody has made too much quiet.** Two rules are silent. They are loaded, and the traffic goes by:

```text
sensor$ cat threshold.config; grep Threshold log/suricata.log
# What shall be quiet? One line for each decision, with a reason and a date.
# 2026-11-20 the nightly list of the file server is not an attack
suppress gen_id 1, sig_id 1000002
suppress gen_id 1, sig_id 1000005
```

The reason in the comment is about the file server. The line below it silences the rule for everybody, and the one with 1000002 has no reason at all. Take that one out, and add `, track by_src, ip 192.168.20.5` to the other.

</details>

### Three more

<details class="check">
<summary>The sensor reports: "The web server has sent the word <code>root:x:0:0</code>, the first line of the password file of Linux." What do you check first?</summary>
<p>What was asked, and what page the answer belongs to. Perhaps it is a manual page of your own, in which exactly this line is explained (the page that you are reading would raise this alarm). If it is a page of the shop and the question contains something like <code>../../etc/passwd</code>, it is real: then the server gave out a file that it should never give out. The title is the same in both cases. The question and the address of the page decide.</p>
</details>

<details class="check">
<summary>Since Monday, the sensor has reported 90 % less. The boss is pleased: "The new firewall works." What do you say?</summary>
<p>"Perhaps. Let me test whether the sensor still hears." Then the test word from each network, and a look at the counter of packets, last week and now. If traffic has fallen with the alarms, the copy is gone or incomplete. If the sensor hears as much as before, look at <em>which</em> alarms are missing. A new firewall in front of the sensor really does keep out the robots, and then those from outside are missing, but not those from inside.</p>
</details>

<details class="check">
<summary>An alarm says that a laptop has contacted a known bad address. You look into the DNS log: the laptop asked for the name of a small bakery. Is the laptop infected?</summary>
<p>Not necessarily. Thousands of small sites often share one address at a large provider. If one of them is bad, somebody puts the address on a list, and then everybody who visits the bakery raises the alarm. The second witness, the DNS log, tells you the name. The question is then whether the <em>name</em> is known as bad, whether a person was sitting there, and whether the contact repeats itself like a clock.</p>
</details>

## Check yourself

<details class="check">
<summary>Two alarms have the same title and the same sender. One is harmless, one is an incident. What makes the difference?</summary>
<p>The answer. A question that was refused shows only that somebody has tried. A question that was answered shows that something has gone out. So look at the status, and at the number of bytes.</p>
</details>

<details class="check">
<summary>You can afford only one sensor. Do you put it in front of the router, on the side of the internet, or behind it?</summary>
<p>Behind it, inside. Outside it hears all the knocking of the internet, which the firewall stops anyway, and all your computers look like one because of the address translation. Inside it hears less, and each alarm has the name of a machine.</p>
</details>

<details class="check">
<summary>How do you find out that a sensor has gone deaf, without waiting for an attack?</summary>
<p>With a harmless test, regularly and automatically. A request with the test word has to raise its alarm within a minute. If it doesn't, you get a message. Besides that, watch two numbers: the packets it has received, and those it has lost.</p>
</details>

<details class="check">
<summary>A colleague wants to silence rule 1000005, because it calls out every night. What do you ask, and what do you write?</summary>
<p>"Which machine is it, and do we know why?" If the answer is a machine with a known job, silence the rule <em>for this address</em>, with the reason and the date beside it. Then test that another machine still raises the alarm. If nobody knows why the machine does it, it is not noise.</p>
</details>

<details class="check">
<summary>Your sensor stands on a line on which 98 % is encrypted. Is it useless?</summary>
<p>No, but its job changes. It hardly reads content any more. It still sees who talks to whom, when, how much and in what rhythm, and mostly the name of the server. What needs the content belongs elsewhere: to a sensor behind the point where your own servers take the encryption off, and on the computers themselves.</p>
</details>
