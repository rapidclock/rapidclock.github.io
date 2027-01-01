---
title: "DNS in practice"
description: Change an address without anyone noticing, find out who is telling you the wrong thing, and read the bytes of a real DNS answer.
level: Intermediate
time: 60 min
prereqs:
  - /networking/services/dns/
next:
  - /networking/services/email/
  - /networking/tools/dig/
---

## The problem

Tonight your website moves to a new server. You change one record, the new server is ready, and the old one is switched off at midnight. The next morning half of your customers see an error, and the other half see the new site. Your boss sees the new site on the laptop, and the error on the phone.

All of them asked for the same name. **Who still has the old answer, and how could you have known beforehand?**

## Building the idea

### Step 1: Count the notebooks

On the last page, the resolver kept notes. It is not the only one. Between your record and a user's eyes there may be five places that remember:

| Who remembers | How to make it forget |
| --- | --- |
| The **browser**. Chrome and Edge keep an address for as long as its TTL says, and for a minute at the least | Restart it, or in Chrome and Edge: `chrome://net-internals/#dns`, "Clear host cache" |
| The **system**: systemd-resolved on Linux, mDNSResponder on macOS, a service on Windows | `sudo resolvectl flush-caches`; [macOS cache refresh and verification](/networking/tools/dscacheutil/); `ipconfig /flushdns` |
| The **router** at home or in the office, which often passes questions on and keeps notes | Restart it. dnsmasq forgets on `kill -HUP` |
| The **resolver** of the company or provider | Only its administrator can: `sudo rndc flushname web.harbor.example` (BIND), `sudo unbound-control flush web.harbor.example` (Unbound). Google and Cloudflare have a public web page for it |
| The **authoritative servers** themselves, when the second one has not yet copied the change from the first | Raise the serial number of the zone, and reload |

Each one takes over the TTL that it was given, minus the time that has already passed. That is why a chain of notebooks does not add up. No matter how many there are, an answer is never older than the original TTL.

Not quite all of them follow the rule. Some programs keep an address until they are restarted. Older Java programs are known for it, and so are connection pools that simply never look again.

### Step 2: Prepare a move

The rule follows from the TTL, and it is simple. Say your TTL is one day.

1. **More than a day before** the move, lower the TTL to 300 seconds. The old notes with the long TTL need up to a day to disappear.
2. **Make the move:** change the address. Within five minutes, everybody asks again.
3. **Keep the old server running** for a day. There are always some who do not follow the rule. But watch out if both servers accept orders or messages: then the late visitors write their data into the old one, where nobody looks any more. So let the old server do nothing itself, and pass every visitor on to the new one (`proxy_pass` in nginx, see [proxies](/networking/services/proxies/)). When may you switch it off? Read its access log. When a whole day shows only search engines and other robots, nobody is left who needs it.
4. Raise the TTL again.

The mistake is always the same: lowering the TTL an hour before. It does not help. Those who asked in the morning have a note that is good until tomorrow, and they do not know that you have changed your mind.

### Step 3: Who is telling the wrong thing?

When someone gets a wrong address, ask in this order, from the source to the user:

1. The **authoritative server**: `dig @ns1.harbor.example web.harbor.example`. Is it wrong here? Then your record is wrong. You will repair one further down.
2. **Their resolver**: `dig @192.168.10.1 web.harbor.example`. Is it wrong only here? Then it is an old note. Its TTL tells you how long it will last. But ask twice: a note counts down. If the TTL stays the same, for example 0, it is not a note. Then somebody has typed this answer into the resolver's own settings (`address=/web.harbor.example/...` in dnsmasq), and no waiting helps.
3. **Their system**: `getent ahosts web.harbor.example` on Linux (not `getent hosts`, which shows only the IPv6 address if the name has both), `dscacheutil -q host -a name web.harbor.example` on macOS. Is it wrong only here? The hosts file or the system's notes.
4. The **program**. Restart it.

You go from one to the next until the answer changes. The fault lies between the last right and the first wrong one.

### Step 4: The same name, two answers on purpose

Inside the office, `files.harbor.example` should lead to 192.168.20.5. From outside, the address means nothing. So many companies run two versions of their zone, one for the inside and one for the outside. This is called **split horizon**.

It is useful, and a rich source of confusion. "It works in the office and not from home" is often just this. A VPN has to change the resolver too, or the laptop will get the outside answer while it sits inside.

### Step 5: Is the answer real?

DNS over UDP is neither encrypted nor signed. Anyone on the way can read which names you look up, and can answer faster than the real server.

There are two different cures, for two different problems:

- **DNSSEC** signs the records. The resolver can check that they come from the owner of the zone and were not changed. It hides nothing. If a signature is out of date, resolvers refuse the answer with `SERVFAIL`, and the domain is gone for them. [Can you trust the name?](/networking/services/trust-the-name/) signs a zone, breaks it in six ways, and repairs it.
- **DNS over TLS** and **DNS over HTTPS** encrypt the way between you and your resolver. Nobody in the café can read along. But the resolver itself sees everything.

For you as a network engineer, the second has a consequence. A browser with DNS over HTTPS does not ask your resolver any more. It may not know your inside names, and your filters do not see it.

### Step 6: What an answer looks like

A DNS message has 12 bytes at the front: a number by which the question and its answer find each other, some flags, and four counters. Then come the question and the records.

A name is written without dots, with the length before each part: `3www6harbor7example0`. If a name appears again, there is only a pointer to the first place. This saves room, and for a reason. An answer should fit in one UDP packet. If it does not, the server sets the flag "cut off", and the client asks again **over TCP**. A firewall that allows only UDP to port 53 breaks exactly the long answers.

## What people get wrong

- **"I lowered the TTL, so I can change now."** Only after the *old* TTL has passed.
- **"A short TTL is always better."** Every short-lived note costs questions and time. An hour is good for names that hardly change.
- **"I have cleared my cache, and it is still wrong."** You have cleared one of five. The table in Step 1 shows how to clear the others.
- **"A CNAME can be used everywhere."** Not at the top of the zone. `harbor.example` itself needs SOA and NS records, and a CNAME allows nothing beside it.
- **"The name server order in the settings is a preference by quality."** The second is asked only if the first is silent, or says that it has failed or refuses. If the two know different names, you get different answers by chance.

## Try it yourself

{% include viz.html type="packet-bytes" packet="dns" title="A DNS question, byte by byte" %}

1. Find the letters of the name. What stands between the parts, where you would expect the dots?
2. Find the counters. How many questions are in the packet?

Then watch what happens when the answer comes from memory, and imagine that the address changes between the two conversations:

{% include viz.html type="message-ladder" group="dns" talk="dnscached" title="Who still has the old answer?" %}

## See it for real

### A wrong record: find it, repair it, prove it

In [the lab](/networking/foundations/the-lab/), somebody makes a mistake in the zone:

```text
$ sudo ./netlab.sh break wrong-record > /dev/null
laptop$ curl -4 -sS https://web.harbor.example/
curl: (7) Failed to connect to web.harbor.example port 443 after 3219 ms: Couldn't connect to server
laptop$ curl -sS https://web.harbor.example/
<h1>Harbor</h1>
```

Two people report different things, and both are right. With `-4`, curl takes only IPv4. Without it, it tries IPv6 first:

```text
laptop$ dig +short A web.harbor.example; dig +short AAAA web.harbor.example
192.0.2.88
2001:db8:80::80
```

The name has two addresses, and only one of them is wrong. **When people report different things about the same name, compare `A` and `AAAA`.** DNS has answered quickly and without any error, by the way. `dig` cannot know that nobody lives at 192.0.2.88. You have to know what is right: harbor's web server is 192.0.2.80.

**Find it.** Go from the source to the user, as in Step 3:

```text
laptop$ dig @192.0.2.103 +noall +answer web.harbor.example
web.harbor.example.	300	IN	A	192.0.2.88
laptop$ dig @192.168.10.1 +noall +answer web.harbor.example
web.harbor.example.	293	IN	A	192.0.2.88
```

The very first one, the authoritative server, is wrong. So this is not an old note. The record itself is wrong, and it is written in the **zone file**. This is all that there is to the zone of a small company:

```text
dns$ cat /run/netlab/named/harbor.zone
$TTL 300
@       IN SOA ns1 hostmaster 2026120101 3600 900 604800 60
@       IN NS  ns1
@       IN A   192.0.2.80
@       IN MX  10 mail
@       IN TXT "v=spf1 mx -all"
@       IN CAA 0 issue "ca.example"
ns1     IN A   192.0.2.103
web     IN A   192.0.2.88
web     IN AAAA 2001:db8:80::80
www     IN CNAME web
mail    IN A   192.0.2.80
api     60 IN A 192.0.2.80
_ssh._tcp IN SRV 10 5 22 web
```

Each line has the name, the kind and the value. `@` stands for the zone itself, harbor.example, and a name without a dot at its end gets it added. `$TTL` is valid for all lines that do not have a number of their own, as `api` has. The third value of the SOA record, 2026120101, is the **serial number**. By custom it is the date and a counter for that day.

**Repair it.** Correct the address, and raise the serial number. (Other name servers of this zone compare it, and copy the zone only if it has grown. If you forget it, the first server is right and the second one stays wrong for ever.) Open the file in an editor, or let `sed` do it:

```text
dns$ sed -i 's/^web     IN A .*/web     IN A   192.0.2.80/; s/2026120101/2026120102/' /run/netlab/named/harbor.zone
dns$ grep "SOA\|^web" /run/netlab/named/harbor.zone
@       IN SOA ns1 hostmaster 2026120102 3600 900 604800 60
web     IN A   192.0.2.80
web     IN AAAA 2001:db8:80::80
$ sudo ./netlab.sh reload named
```

At a provider with a web page for DNS, the same change is one field and "Save", and the serial number takes care of itself.

**Prove it**, at all stations:

```text
laptop$ dig @192.0.2.103 +noall +answer web.harbor.example
web.harbor.example.	300	IN	A	192.0.2.80
laptop$ dig @192.0.2.53 +noall +answer web.harbor.example
web.harbor.example.	287	IN	A	192.0.2.88
laptop$ dig @192.168.10.1 +noall +answer web.harbor.example
web.harbor.example.	287	IN	A	192.0.2.88
laptop$ curl -4 -sS https://web.harbor.example/
curl: (7) Failed to connect to web.harbor.example port 443 after 3160 ms: Couldn't connect to server
```

The source is right, and the user still sees the error. This is the moment when many people doubt their repair and change something else. Do not. Two notes hold the old address, for 287 more seconds. You can wait, or clear what you can reach. The router's note first:

```text
$ sudo ./netlab.sh reload dnsmasq > /dev/null
laptop$ dig +noall +answer web.harbor.example
web.harbor.example.	281	IN	A	192.0.2.88
```

Still wrong, because the router has asked the resolver, and the resolver has a note of its own. So clear from the source to the user, and not the other way round. (`reload` is enough for the router's dnsmasq, which forgets its notes then. The resolver, `named`, keeps them during a reload, so it needs a `restart`. On a real one, `rndc flush` does it without a pause.)

```text
$ sudo ./netlab.sh restart named
$ sudo ./netlab.sh reload dnsmasq > /dev/null
laptop$ dig +noall +answer web.harbor.example
web.harbor.example.	300	IN	A	192.0.2.80
laptop$ curl -4 -sS https://web.harbor.example/
<h1>Harbor</h1>
```

One more trap. Make a typing mistake in the zone and reload it:

```text
dns$ sed -i 's/^web     IN A .*/web     IN A   192.0.2.800/' /run/netlab/named/harbor.zone
$ sudo ./netlab.sh reload named
dns_rdata_fromtext: harbor.zone:9: near '192.0.2.800': bad dotted quad
zone harbor.example/IN: loading from master file harbor.zone failed: bad dotted quad
zone harbor.example/IN: not loaded due to errors.
netlab: named keeps its old settings
```

The lab tests the file first and refuses. A name server that is told to reload without a test keeps the old zone and says so only in its log. So always run `named-checkzone harbor.example harbor.zone` before the reload.

End with `sudo ./netlab.sh fix`.

### Move a name, without preparation and with it

Now move `api` to a new server. The TTL of `api` is 60 seconds. First open a second window and start this. It asks every ten seconds:

```bash
while true; do echo "$(date +%T)  $(dig +noall +answer api.harbor.example)"; sleep 10; done
```

Then make the move in the first window. Web gets a second address, which plays the new server:

```text
web$ ip address add 192.0.2.81/24 dev eth0
dns$ sed -i 's/^api .*/api     60 IN A 192.0.2.81/; s/2026120101/2026120102/' /run/netlab/named/harbor.zone
$ sudo ./netlab.sh reload named
```

The second window shows what the laptop hears:

```text
laptop$ while true; do echo "$(date +%T)  $(dig +noall +answer api.harbor.example)"; sleep 10; done
10:56:08  api.harbor.example.	60	IN	A	192.0.2.80
10:56:18  api.harbor.example.	49	IN	A	192.0.2.80
10:56:29  api.harbor.example.	39	IN	A	192.0.2.80
10:56:39  api.harbor.example.	28	IN	A	192.0.2.80
10:56:50  api.harbor.example.	18	IN	A	192.0.2.80
10:57:00  api.harbor.example.	7	IN	A	192.0.2.80
10:57:11  api.harbor.example.	60	IN	A	192.0.2.81
10:57:21  api.harbor.example.	49	IN	A	192.0.2.81
```

The record was changed at 10:56:20. Until 10:57:00, the laptop is sent to the old server, and nothing that you do at the authoritative server can change that. With a TTL of a day, it would be a day.

Now the way back, but prepared. First lower the TTL to 5 seconds, and **wait until the old one is over**, 60 seconds:

```text
dns$ sed -i 's/^api .*/api     5 IN A 192.0.2.81/; s/2026120102/2026120103/' /run/netlab/named/harbor.zone
$ sudo ./netlab.sh reload named
laptop$ dig +noall +answer api.harbor.example
api.harbor.example.	5	IN	A	192.0.2.81
```

Then change the address, and ask every two seconds:

```text
dns$ sed -i 's/^api .*/api     5 IN A 192.0.2.80/; s/2026120103/2026120104/' /run/netlab/named/harbor.zone
$ sudo ./netlab.sh reload named
laptop$ while true; do echo "$(date +%T)  $(dig +noall +answer api.harbor.example)"; sleep 2; done
10:58:39  api.harbor.example.	5	IN	A	192.0.2.81
10:58:42  api.harbor.example.	3	IN	A	192.0.2.81
10:58:44  api.harbor.example.	5	IN	A	192.0.2.80
10:58:47  api.harbor.example.	3	IN	A	192.0.2.80
10:58:49  api.harbor.example.	1	IN	A	192.0.2.80
...
```

This time the change was at 10:58:41, and at 10:58:44 the laptop has the new address. Three seconds instead of fifty. At the end, raise the TTL again. (In the lab, `sudo ./netlab.sh fix` does it.)

### The way to the resolver is blocked: find it, repair it, prove it

```text
$ sudo ./netlab.sh break dns-drop > /dev/null
laptop$ curl -sS https://web.harbor.example/
curl: (6) Could not resolve host: web.harbor.example
laptop$ dig web.harbor.example
;; ->>HEADER<<- opcode: QUERY, status: REFUSED, id: 19442
; EDE: 23 (Network Error)
;; Query time: 5 msec
;; SERVER: 192.168.10.1#53(192.168.10.1) (UDP)
```

Compare the two faults. A wrong record gives you an address, and `curl` complains about the *connection*. A broken way to the resolver gives you no address, and `curl` complains about the *name*.

`REFUSED` means that the server you have asked will not or cannot help you. Always look at `SERVER` first, to see who that was: 192.168.10.1, the office router. Now `EDE: 23 (Network Error)` makes sense. This is an *extended DNS error*, in which newer servers say more. The router has tried to pass the question on, and its own network did not let it. (Other forwarders say `SERVFAIL` in this case, or nothing at all.)

**Find it.** Does the router itself work, and does the resolver?

```text
laptop$ dig +short files.harbor.internal
192.168.20.5
laptop$ ping -c 1 192.0.2.53 | tail -n 2
1 packets transmitted, 1 received, 0% packet loss, time 0ms
laptop$ dig @192.0.2.53 +short web.harbor.example
;; communications error to 192.0.2.53#53: timed out
;; communications error to 192.0.2.53#53: timed out
;; communications error to 192.0.2.53#53: timed out
;; no servers could be reached
laptop$ dig @192.0.2.53 +tcp +short web.harbor.example
192.0.2.80
```

Read these four together. The router answers for the name that it knows itself. The resolver's machine can be reached. A question over UDP gets no answer, and **the same question over TCP does**. So the resolver is healthy, and somebody on the way throws away exactly UDP to port 53. That is what a firewall does. The first one on the way is the office router:

```text
gw$ nft -a list ruleset | grep -n "dport 53\|^table\|chain"
1:table inet filter { # handle 1
2:	chain forward { # handle 1
4:		udp dport 53 drop # handle 8
12:table ip nat { # handle 2
13:	chain postrouting { # handle 1
18:table inet block { # handle 3
19:	chain out { # handle 1
21:		udp dport 53 oifname "eth2" drop # handle 2
```

Two rules: one for what passes through the router, and one (`out`) for what the router sends itself. **Repair:** delete both. A rule is named by its handle, which `-a` shows. It may be another number for you:

```text
gw$ nft delete table inet block
gw$ nft delete rule inet filter forward handle 8
laptop$ dig @192.0.2.53 +short web.harbor.example
192.0.2.80
laptop$ curl -sS https://web.harbor.example/
<h1>Harbor</h1>
```

**Proven.** But ask who has written this rule, and why. Many companies forbid DNS to the outside on purpose, so that everybody uses the company's resolver. Then the right repair is to let the *router's* questions through, and to leave the other rule where it is.

### Find it yourself

Build the lab again with `fix`. Save this as `hide-dns.sh`, next to `netlab.sh`. It breaks one of seven things and does not tell you which. (If you want to change `/etc/hosts` or `/etc/resolv.conf` in the lab, write the whole file with `>`. `sed -i` fails there with `Device or resource busy`, because the lab has put these two files over the real ones.)

```bash
lab="sudo ./netlab.sh"
run="$lab run"
zone=/run/netlab/named/harbor.zone
case $((RANDOM % 7)) in
  0) $run dns sed -i 's/^web     IN A .*/web     IN A   192.0.2.88/' $zone
     $lab restart named ;;
  1) $run dns sed -i '/^web /d' $zone
     $lab restart named ;;
  2) $run gw sh -c 'echo address=/web.harbor.example/192.0.2.88 >> /run/netlab/dnsmasq.conf' ;;
  3) $run gw nft 'add table inet closed
       add chain inet closed out { type filter hook output priority 0; }
       add rule inet closed out udp dport 53 drop' ;;
  4) $lab stop named ;;
  5) $run laptop sh -c 'printf "nameserver 192.168.10.99\nnameserver 192.168.10.1\n" > /etc/resolv.conf' ;;
  6) $run laptop sh -c 'echo 192.0.2.88 web.harbor.example >> /etc/hosts' ;;
esac > /dev/null
$lab restart dnsmasq > /dev/null
```

Run it with `bash hide-dns.sh`. The complaint is always the same: "The shop, `https://web.harbor.example/`, does not work on the laptop." (In one of the seven cases it works, and everybody complains about something else.) Try `curl -4` first and read what it says. Then ask the servers one after the other, from the source to the user:

```bash
for s in 192.0.2.103 192.0.2.53 192.168.10.1; do
  echo "== $s"; dig +noall +comments +answer +tries=1 +time=2 @$s web.harbor.example
done
getent ahostsv4 web.harbor.example
```

**Prove it** with the same lines after your repair, and with `curl`.

<details class="solution" markdown="1">
<summary>How to tell the seven apart</summary>

**An address comes, and it is wrong.** curl says `Failed to connect`. Whoever is the first in the row to say 192.0.2.88 has the fault:

| Who says 192.0.2.88 | So | The repair |
| --- | --- | --- |
| All three servers | The record at the source is wrong | On dns, correct the line `web IN A` in the zone file and raise the serial number. `restart named` (that clears the resolver's note too), then `restart dnsmasq` |
| Only the router, 192.168.10.1, and with a TTL of 0 | Not an old note, because that would have a TTL that counts down. Somebody has typed it in: `grep address= /run/netlab/dnsmasq.conf` on gw | Delete the line, `restart dnsmasq` |
| No server. Only `getent` and curl | The laptop does not even ask. `/etc/hosts` has a line for the name | Delete the line. `sed -i` cannot do that in the lab, so write the file again: `grep -v harbor /etc/hosts > /tmp/h; cat /tmp/h > /etc/hosts` |

**No address comes.** curl says `Could not resolve host`. The word after `status:` decides:

| What you see | So | The repair |
| --- | --- | --- |
| `NXDOMAIN` from all three | The source says that this name does not exist. The two lines `web` are missing in the zone file | Write them again, with a new serial number: `web IN A 192.0.2.80` and `web IN AAAA 2001:db8:80::80`. Then the same two restarts |
| `connection refused` from 192.0.2.103 and 192.0.2.53, and silence from the router | The machine is there, and no name server runs on it | `start named` |
| The first two answer the laptop correctly. The router says `REFUSED` | The router cannot ask. `nft list ruleset` on gw shows a rule for port 53 in a chain of the type `output` | `nft delete table inet closed` |

**The address is right, and everything is slow.** Every name takes seconds, and the page then comes at once: `curl -4 -s -o /dev/null -w '%{time_namelookup} %{time_total}\n' https://web.harbor.example/`. The first server in the laptop's `/etc/resolv.conf`, 192.168.10.99, does not exist. Take the line out.

Two of these are traps that catch experienced people. `dig` never reads `/etc/hosts`, so with a line in there `dig` is right and every program is wrong. And a machine that has no neighbour with the address of its name server waits in silence, and shows no error at all.

</details>

### Two more questions that you will ask often

The way back from an address to a name, and a try to copy the whole zone:

```text
laptop$ dig +noall +answer -x 192.0.2.80
80.2.0.192.in-addr.arpa. 3600	IN	PTR	web.harbor.example.
laptop$ dig @192.0.2.103 AXFR harbor.example
; Transfer failed.
```

The second *should* fail. A name server that gives its whole zone to anyone hands attackers a map of your network.

## Build it by hand

You will build a DNS client without any library: write the question byte by byte, and take a real answer apart. Then you will calculate what a move costs, with and without preparation. It is about 85 lines.

### Build 1: The question

```python
import struct

TYPES = {1: "A", 2: "NS", 5: "CNAME", 6: "SOA", 15: "MX", 16: "TXT", 28: "AAAA"}
RCODES = {0: "NOERROR", 2: "SERVFAIL", 3: "NXDOMAIN", 5: "REFUSED"}


def write_name(name: str) -> bytes:
    """'web.harbor.example' becomes 3web6harbor7example0."""
    return b"".join(bytes([len(p)]) + p.encode() for p in name.split(".") if p) + b"\0"


def question(number: int, name: str, kind: str) -> bytes:
    code = next(c for c, t in TYPES.items() if t == kind)
    head = struct.pack("!HHHHHH", number, 0x0100, 1, 0, 0, 0)        # 0x0100: please do the whole search
    return head + write_name(name) + struct.pack("!HH", code, 1)
```

### Build 2: Names with pointers

```python
def read_name(packet: bytes, at: int) -> tuple[str, int]:
    """Names may point back to an earlier place in the packet, to save room."""
    parts, end = [], None
    while packet[at]:
        if packet[at] >= 0xC0:
            jump = struct.unpack("!H", packet[at:at + 2])[0] & 0x3FFF
            end = end or at + 2
            at = jump
        else:
            size = packet[at]
            parts.append(packet[at + 1:at + 1 + size].decode())
            at += 1 + size
    return ".".join(parts), end or at + 1
```

Two bits at the top of a length byte say: this is not a length but a place to jump to. A length can be at most 63, so the two bits are otherwise never used.

### Build 3: The answer

```python
def read_value(packet: bytes, at: int, kind: str, size: int) -> str:
    if kind == "A":
        return ".".join(map(str, packet[at:at + 4]))
    if kind in ("CNAME", "NS"):
        return read_name(packet, at)[0]
    if kind == "MX":
        return f"{struct.unpack('!H', packet[at:at + 2])[0]} {read_name(packet, at + 2)[0]}"
    return packet[at:at + size].hex()


def read(packet: bytes) -> dict:
    number, flags, questions, answers, *_ = struct.unpack("!HHHHHH", packet[:12])
    at, found = 12, []
    for _ in range(questions):
        name, at = read_name(packet, at)
        at += 4
    for _ in range(answers):
        name, at = read_name(packet, at)
        code, _, ttl, size = struct.unpack("!HHIH", packet[at:at + 10])
        kind = TYPES.get(code, str(code))
        found.append((name, ttl, kind, read_value(packet, at + 10, kind, size)))
        at += 10 + size
    return {"number": number, "status": RCODES.get(flags & 15, flags & 15), "own zone": bool(flags & 0x0400),
            "cut off": bool(flags & 0x0200), "answers": found}
```

### Build 4: Who is still wrong?

```python
def still_wrong(ttl: int, lowered_at: int | None, new_ttl: int, change_at: int, now: int, people: int = 1000) -> int:
    """People ask at evenly spread moments. How many still have the old address?"""
    wrong = 0
    for i in range(people):
        t, fetched, life = i * ttl / people, i * ttl / people, ttl
        while t <= now:                                              # each asks again when its note expires
            life = new_ttl if lowered_at is not None and t >= lowered_at else ttl
            fetched, t = t, t + life
        wrong += fetched < change_at
    return wrong
```

### Build 5: Use it

```python
ANSWER = bytes.fromhex(
    "1234818000010002000000000377777706686172626f72076578616d706c6500000100"
    "01c00c000500010000012c000603776562c010c030000100010000012c0004c0000250")

q = question(0x1234, "www.harbor.example", "A")
print("question:", q.hex(" "))
print("answer:")
for key, value in read(ANSWER).items():
    print(f"  {key}: {value}")

day = 86400
print("\nan address changes at t=0. People out of 1,000 who still go to the old one:")
print(f"{'':34}{'5 min':>8}{'1 hour':>8}{'12 hours':>10}")
for label, lowered in (("TTL is a day, nothing prepared", None), ("lowered to 300 s an hour before", -3600), ("lowered to 300 s two days before", -2 * day)):
    start = 3 * day                                              # shift, so that all times are positive
    counts = [still_wrong(day, None if lowered is None else start + lowered, 300, start, start + t) for t in (300, 3600, 43200)]
    print(f"{label:34}{counts[0]:8}{counts[1]:8}{counts[2]:10}")
```

`ANSWER` is what the lab's resolver really sent, copied from the network. Put the five pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 5 inside `if __name__ == "__main__":`.

### Check it

```text
question: 12 34 01 00 00 01 00 00 00 00 00 00 03 77 77 77 06 68 61 72 62 6f 72 07 65 78 61 6d 70 6c 65 00 00 01 00 01
answer:
  number: 4660
  status: NOERROR
  own zone: False
  cut off: False
  answers: [('www.harbor.example', 300, 'CNAME', 'web.harbor.example'), ('web.harbor.example', 300, 'A', '192.0.2.80')]

an address changes at t=0. People out of 1,000 who still go to the old one:
                                     5 min  1 hour  12 hours
TTL is a day, nothing prepared         996     958       499
lowered to 300 s an hour before        955     917       458
lowered to 300 s two days before         0       0         0
```

- The flag "own zone" is False. The answer comes from a resolver, not from the owner.
- Without preparation, half of the people still go to the wrong place after twelve hours.
- Lowering the TTL an hour before hardly helps. Two days before, it works.
- **Break it on purpose:** change the pointer `c00c` in `ANSWER` to `c0ff`. The program tries to read a name beyond the end of the packet and fails. Bugs of this kind have crashed many real DNS programs, and pointers that point to themselves have hung others. (This one hangs, too. Try `c024`, the place where the pointer itself stands, and end the program with Ctrl+C.)

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Follow a CNAME when the answer does not already contain the address. (`www` leads to `web` and 192.0.2.80. Two names that point at each other must not hang your program: stop after eight steps, as real resolvers do.)
2. Ask with a random number and accept only an answer with the same one. How many false answers would an attacker have to send to guess it? Why do resolvers also use a random port? (There are 65,536 numbers. That is so few that in 2008 it took seconds. With one of 28,232 random ports as well, there are 1,850,212,352 combinations, and the real answer is much faster.)
3. Write a tool that asks the authoritative server and other resolvers for the same name every 30 seconds, and shows who has seen your change. (In the lab, move `api` as above while it runs on the laptop. The authoritative server changes at once. The other two are marked "old, for 29 s more", and follow when their notes end.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code". Start it in the lab, on the laptop:
#   python3 watch.py api.harbor.example 192.0.2.103 192.0.2.53 192.168.10.1
import secrets
import socket
import sys
import time


def ask(server: str, name: str, kind: str = "A") -> dict:
    """2. One question with a random number, from a random port. An answer
    with another number, or from another machine, is ignored."""
    number = secrets.randbelow(65536)
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.connect((server, 53))         # a new port, and only this sender
        s.settimeout(2)
        s.send(question(number, name, kind))
        while True:
            answer = read(s.recv(4096))
            if answer["number"] == number:
                return answer
            print("  somebody has sent an answer with a wrong number")


def address(server: str, name: str, ask=ask) -> str:
    """1. Follow "this is only another name" until there is an address."""
    known = {}
    for _ in range(8):                  # more steps than this is a circle
        if name not in known:
            answers = ask(server, name)["answers"]
            known |= {n: (kind, value) for n, _, kind, value in answers}
        if name not in known:
            return "no address"
        kind, value = known[name]
        if kind == "A":
            return value
        name = value                    # a CNAME: go on with the other name
    return "a circle of names"


def watch(name: str, servers: list[str], rounds: int, pause: float) -> None:
    """3. Ask the owner (first in the list) and all the others."""
    for _ in range(rounds):
        right = None
        print(time.strftime("%H:%M:%S"))
        for server in servers:
            try:
                got = ask(server, name)["answers"]
                ttl, value = got[-1][1], got[-1][3]
            except (OSError, IndexError):       # silent, refused, or no record
                ttl, value = 0, "nothing"
            right = right or value
            note = "" if value == right else f"  old, for {ttl} s more"
            print(f"  {server:15} {value:15}{note}")
        time.sleep(pause)


# Without a network: a server that gives only one record at a time.
RECORDS = {"www.harbor.example": ("CNAME", "web.harbor.example"),
           "web.harbor.example": ("A", "192.0.2.80"),
           "a.example": ("CNAME", "b.example"),
           "b.example": ("CNAME", "a.example")}


def pretend(server: str, name: str) -> dict:
    found = [(name, 300, *RECORDS[name])] if name in RECORDS else []
    return {"answers": found}


for n in ("www.harbor.example", "nosuch.example", "a.example"):
    print(f"1. {n}: {address('', n, pretend)}")
ports = 60999 - 32768 + 1
print(f"2. numbers: {65536:,}. With a random port as well: {65536 * ports:,}")
if len(sys.argv) > 2:
    watch(sys.argv[1], sys.argv[2:], rounds=4, pause=30)
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
to plan a change:
  old = the record's TTL
  day 0:            set the TTL to 300, leave the address
  day 0 + old:      change the address
  + 300 s:          nearly everybody has the new one
  + some days:      switch the old server off, raise the TTL

to find who is wrong:
  ask: authoritative server, resolver, system, program
  the fault is between the last right answer and the first wrong one
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import struct

TYPES = {1: "A", 2: "NS", 5: "CNAME", 6: "SOA", 15: "MX", 16: "TXT", 28: "AAAA"}
RCODES = {0: "NOERROR", 2: "SERVFAIL", 3: "NXDOMAIN", 5: "REFUSED"}


def write_name(name: str) -> bytes:
    """'web.harbor.example' becomes 3web6harbor7example0."""
    return b"".join(bytes([len(p)]) + p.encode() for p in name.split(".") if p) + b"\0"


def question(number: int, name: str, kind: str) -> bytes:
    code = next(c for c, t in TYPES.items() if t == kind)
    head = struct.pack("!HHHHHH", number, 0x0100, 1, 0, 0, 0)        # 0x0100: please do the whole search
    return head + write_name(name) + struct.pack("!HH", code, 1)


def read_name(packet: bytes, at: int) -> tuple[str, int]:
    """Names may point back to an earlier place in the packet, to save room."""
    parts, end = [], None
    while packet[at]:
        if packet[at] >= 0xC0:
            jump = struct.unpack("!H", packet[at:at + 2])[0] & 0x3FFF
            end = end or at + 2
            at = jump
        else:
            size = packet[at]
            parts.append(packet[at + 1:at + 1 + size].decode())
            at += 1 + size
    return ".".join(parts), end or at + 1


def read_value(packet: bytes, at: int, kind: str, size: int) -> str:
    if kind == "A":
        return ".".join(map(str, packet[at:at + 4]))
    if kind in ("CNAME", "NS"):
        return read_name(packet, at)[0]
    if kind == "MX":
        return f"{struct.unpack('!H', packet[at:at + 2])[0]} {read_name(packet, at + 2)[0]}"
    return packet[at:at + size].hex()


def read(packet: bytes) -> dict:
    number, flags, questions, answers, *_ = struct.unpack("!HHHHHH", packet[:12])
    at, found = 12, []
    for _ in range(questions):
        name, at = read_name(packet, at)
        at += 4
    for _ in range(answers):
        name, at = read_name(packet, at)
        code, _, ttl, size = struct.unpack("!HHIH", packet[at:at + 10])
        kind = TYPES.get(code, str(code))
        found.append((name, ttl, kind, read_value(packet, at + 10, kind, size)))
        at += 10 + size
    return {"number": number, "status": RCODES.get(flags & 15, flags & 15), "own zone": bool(flags & 0x0400),
            "cut off": bool(flags & 0x0200), "answers": found}


def still_wrong(ttl: int, lowered_at: int | None, new_ttl: int, change_at: int, now: int, people: int = 1000) -> int:
    """People ask at evenly spread moments. How many still have the old address?"""
    wrong = 0
    for i in range(people):
        t, fetched, life = i * ttl / people, i * ttl / people, ttl
        while t <= now:                                              # each asks again when its note expires
            life = new_ttl if lowered_at is not None and t >= lowered_at else ttl
            fetched, t = t, t + life
        wrong += fetched < change_at
    return wrong


ANSWER = bytes.fromhex(
    "1234818000010002000000000377777706686172626f72076578616d706c6500000100"
    "01c00c000500010000012c000603776562c010c030000100010000012c0004c0000250")


if __name__ == "__main__":
    q = question(0x1234, "www.harbor.example", "A")
    print("question:", q.hex(" "))
    print("answer:")
    for key, value in read(ANSWER).items():
        print(f"  {key}: {value}")

    day = 86400
    print("\nan address changes at t=0. People out of 1,000 who still go to the old one:")
    print(f"{'':34}{'5 min':>8}{'1 hour':>8}{'12 hours':>10}")
    for label, lowered in (("TTL is a day, nothing prepared", None), ("lowered to 300 s an hour before", -3600), ("lowered to 300 s two days before", -2 * day)):
        start = 3 * day                                              # shift, so that all times are positive
        counts = [still_wrong(day, None if lowered is None else start + lowered, 300, start, start + t) for t in (300, 3600, 43200)]
        print(f"{label:34}{counts[0]:8}{counts[1]:8}{counts[2]:10}")
```

</div>
</div>

To send your own questions, you need only these lines more:

```python
import socket
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.settimeout(2)                      # UDP confirms nothing: do not wait for ever
s.sendto(question(7, "example.com", "A"), ("1.1.1.1", 53))
print(read(s.recv(1232)))
```

(In the lab, ask `("192.168.10.1", 53)` for `web.harbor.example`. 1.1.1.1 does not exist there, and the program ends with `TimeoutError` after two seconds.)

## When it breaks

| What you see | Likely cause | How to check, and the repair |
| --- | --- | --- |
| Some see the old site, others the new one | Notes with the old TTL | `dig` at their resolver, second column: so many seconds more. Keep the old server running until then |
| A new record does not appear at all | The zone has a mistake, or the serial number was not raised | `named-checkzone`, the server's log, and `dig SOA` at *each* of your name servers: the same number? |
| Works in the office, not from home | Split horizon, or a private address in the public zone | Compare `dig @inside` and `dig @1.1.1.1`. Put the record into the version of the zone where it is missing |
| Works with `dig`, not in the browser | DNS over HTTPS, or the browser's notes | The browser's settings for "secure DNS". Switch it off for the company's machines, or offer the company's own resolver there |
| `SERVFAIL` from big resolvers, fine from small ones | Broken DNSSEC | `dig +cd` works? Then it is the signature. Sign the zone again, or have the registrar remove the DS record until it is right |
| Only names with long answers fail | TCP port 53 is blocked | `dig +tcp NAME`. Allow TCP as well as UDP to port 53 |
| A program goes on using the old address for days | It looked it up once, at the start | Restart it; look for a cache setting |
| The name with a dot at the end works, and without it does not | A line such as `options ndots:5` in `/etc/resolv.conf`, which is usual in Kubernetes. The system then tries the name first with every ending from the line `search`, and one of these longer names has an answer | `getent ahosts NAME` shows which name has answered. Write the dot, or lower the number. (Without `ndots`, a name with a dot in it is asked for first as it stands, and the list does no harm) |

## Check yourself

<details class="check">
<summary>A record has a TTL of 86400. You want to move on Friday at 18:00. When is the latest moment to lower the TTL?</summary>
<p>Thursday at 18:00, and better a few hours earlier. Someone who asked one second before you lowered it keeps the old answer for a full day.</p>
</details>

<details class="check">
<summary><code>dig @ns1.harbor.example web.harbor.example</code> gives .99, the new address. <code>dig web.harbor.example</code> gives .80 with a TTL of 140. What do you do?</summary>
<p>Wait for 140 seconds. The record is right, and the resolver's note runs out by then. If you may, you can clear the resolver's notes. There is nothing to repair.</p>
</details>

<details class="check">
<summary>After the move, the shop's program still writes to the old database, although every <code>dig</code> shows the new address. Why?</summary>
<p>It has looked up the name once and has kept the connection, or the address, ever since. DNS is not asked again until it opens a new connection, and some programs not even then. Restart it, and stop the old database so that such cases show themselves.</p>
</details>

<details class="check">
<summary>Users with a VPN reach intranet.harbor.example only by its address. What do you check?</summary>
<p>Which resolver their laptop asks. The name exists only in the inside version of the zone. The VPN has to set the company's resolver, at least for this domain. And the browser must not go its own way with DNS over HTTPS.</p>
</details>
