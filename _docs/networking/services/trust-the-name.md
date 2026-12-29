---
title: "Can you trust the name?"
kind: playbook
description: Sign a zone by hand, find out why a signed name is suddenly gone, block bad names and undo a wrong block, and read what the questions of your own computers tell.
level: Intermediate
time: 95 min
prereqs:
  - /networking/services/dns-in-practice/
  - /networking/services/certificates/
next:
  - /networking/services/who-may-plug-in/
  - /networking/tools/dig/
---

## The situation

Tuesday, half past nine. The shop's phone does not stop: "Your site is gone." You open it, and it is there. A colleague opens it on their phone, and it is there. One customer in three says it isn't. The web server has nothing in its log, and the line is half empty.

It was not an attack. The shop's names carry a signature, the signature had a date, and the date was yesterday. Every resolver that checks signatures now says: "I don't believe this, so I tell you nothing." Every resolver that does not check goes on as before. For some people the shop has disappeared from the earth, and it is the *protection* that has done it.

This really happens, and to people who know their job. On 5 May 2026, [most of the signatures of `.de` were wrong](https://blog.denic.de/en/final-report-dns-outage-of-5-may-2026/) for about three hours. Whoever used a resolver that checks could reach hardly anything in Germany.

[DNS](/networking/services/dns/) believes the first answer with the right number. This page is about the five questions that follow from this, and about what you do when one of the answers goes wrong:

1. Is this answer real? (signatures)
2. Who reads along? (encryption)
3. Should anybody in our office reach this name at all? (a filter)
4. Which of our own names lead to something that is no longer ours? (forgotten entries)
5. What do the questions of our computers tell about them? (the log)

## The way through

### The scene

You need [the lab](/networking/foundations/the-lab/), and a second file beside `netlab.sh`. It holds the scenes of the security lessons:

```bash
sudo apt install -y bind9-utils faketime
curl -O https://rapidclock.github.io/assets/labs/netguard.sh
sudo ./netlab.sh extra signed
```

Two things are new. The root and the zone `example` are signed, as they are in real life. And the office has a resolver of its own, on `files` (192.168.20.5). It checks signatures, filters, and writes down every question. The laptop and the desk ask it from now on.

Open a shell on each of three machines and go to the right folder. All commands of this page are typed there. Signatures are long, so long lines in the recordings are cut at the "…", and some answers show only the lines that matter:

```text
$ sudo ./netlab.sh shell dns
dns$ cd /run/netlab/named
$ sudo ./netlab.sh shell files
files$ cd /run/netlab/signed
$ sudo ./netlab.sh shell laptop
```

### Step 1: See whether an answer was checked

```text
laptop$ dig a.nic.example | grep -E "status|flags: qr"
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 49073
;; flags: qr rd ra ad; QUERY: 1, ANSWER: 1, AUTHORITY: 0, ADDITIONAL: 1
laptop$ dig www.harbor.example | grep -E "status|flags: qr"
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 1493
;; flags: qr rd ra; QUERY: 1, ANSWER: 2, AUTHORITY: 0, ADDITIONAL: 1
```

Compare the flags. The first name has `ad`, *authenticated data*: "I have checked the signature, and it fits." The second does not have it. The answer is probably right. But nobody can tell, because `harbor.example` is not signed.

**No `ad` is not a fault.** Most names in the world look like this. And the resolver in your router at home perhaps never checks anything. Then you see no `ad` anywhere. By [APNIC's measurement](https://blog.apnic.net/2026/10/21/rolling-the-root-key-what-happened/), about 40 % of all internet users sat behind a checking resolver in October 2026. This number explains the "one customer in three".

### Step 2: Sign the zone by hand

At work, a program does this. Do it by hand once, because every fault further down is one of these steps gone wrong.

**First a key.** It has two halves, as with [certificates](/networking/services/certificates/): the private one signs, the public one checks.

```text
dns$ dnssec-keygen -k default harbor.example
Kharbor.example.+013+65485
dns$ ls -l K*; tail -n 1 K*.key
-rw-r--r-- 1 root root 352 Dec 28 23:50 Kharbor.example.+013+65485.key
-rw------- 1 root root 187 Dec 28 23:50 Kharbor.example.+013+65485.private
-rw-r--r-- 1 root root 266 Dec 28 23:50 Kharbor.example.+013+65485.state
harbor.example. 3600 IN DNSKEY 257 3 13 ACDp9FSTUNFYgOzQgZXq+1t1e3p4grQfhyz1gtm7apWOBpDARAFC0s+A a6qUxkipeONYIx3qjCc …
```

The number at the end of the file name, `65485`, is the **key tag**: a short name for this key. You will meet it everywhere from now on. (Yours has another number.) The last line is the public half in the form of a DNS record, a **DNSKEY**. It will stand in the zone for everybody to read. `.private` never leaves the machine.

`-k default` means: make the kind of key that the setting `default` wants. This will be useful in step 5.

**Then the signatures:**

```text
dns$ dnssec-signzone -S -z -N date -o harbor.example harbor.zone
Fetching harbor.example/ECDSAP256SHA256/65485 (CSK) from key repository.
Verifying the zone using the following algorithms:
- ECDSAP256SHA256
Zone fully signed:
Algorithm: ECDSAP256SHA256: KSKs: 1 active, 0 stand-by, 0 revoked
                            ZSKs: 0 active, 0 stand-by, 0 revoked
harbor.zone.signed
dns$ grep -A6 '^www' harbor.zone.signed
www.harbor.example.     300     IN CNAME web.harbor.example.
                        300     RRSIG   CNAME 13 3 300 (
                                        20270127225006 20261228225006 65485 harbor.example.
                                        0NSy//jKEhFFYcK3KH+XkaEI2BhCaaWaY0PI
                                        2BX5WGSYpiNVLUrlP7OAJ/w9BcxL2xV43uz7
                                        W7PC39gG7+neGw== )
                        60      NSEC    harbor.example. CNAME RRSIG NSEC
```

The zone had 17 lines, and the signed one has 174. Each record has got an **RRSIG** beside it, a signature. Read it, because half of this page depends on one line of it:

- `CNAME 13 3 300`: a signature for the CNAME record. 13 is the method (ECDSA), 3 the number of parts of the name, 300 the TTL.
- `20270127225006`: **valid until** 27 January 2027, 22:50:06 UTC. The end comes first.
- `20261228225006`: valid from. One hour before it was made, so that a clock that is a bit slow does no harm.
- `65485 harbor.example.`: which key made it, and whose key this is.

`NSEC` below it says: "After `www`, there is no further name until the beginning of the zone." It is the signed proof that a name does *not* exist. Without it, a liar could make names disappear.

**Now the server has to use the new file.** Change its name in the settings, then load them:

```text
dns$ sed -i 's/"harbor.zone"/"harbor.zone.signed"/' named.conf
$ sudo ./netlab.sh reload named
files$ rndc flush
laptop$ dig www.harbor.example | grep -E "status|flags: qr"
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 4713
;; flags: qr rd ra; QUERY: 1, ANSWER: 2, AUTHORITY: 0, ADDITIONAL: 1
```

(`rndc` controls the resolver, and `rndc flush` lets it forget all that it has noted. After every change on this page, you flush it, or you will see old answers.)

The signatures are there, and still no `ad`! Think about why, before you read on.

The resolver sees a signature and a key. But both come from the same place. A liar could have made them just as well. **Somebody else has to say that this key is the right one.** This somebody is the zone above, `example`. It keeps a fingerprint of your key, the **DS** record. `dnssec-signzone` has already written it into a file. You hand it over on the web page of the company where you rent your name, the **registrar**. In the lab, a small program called `registrar` plays this web page:

```text
dns$ registrar show; registrar set dsset-harbor.example.; registrar show
No DS for harbor.example: the world takes it for unsigned.
Done. The zone above is published.
harbor.example.         IN DS 65485 13 2 FF6233621860D8E33A9123D7BDC57B84E5D96102C032D7A536D8BF05 5CAF1CCA
files$ rndc flush
laptop$ dig www.harbor.example | grep -E "status|flags: qr"
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 42202
;; flags: qr rd ra ad; QUERY: 1, ANSWER: 2, AUTHORITY: 0, ADDITIONAL: 1
```

There is the `ad`. Now a chain leads from a key that the resolver has known from the beginning, down to your record:

| Who | says what | How the resolver checks it |
| --- | --- | --- |
| The resolver's own settings | "The root's key has this fingerprint" | It believes this. It is the only thing that it believes |
| The root, signed with its key | "The key of `example` has this fingerprint" (DS) | With the root's key |
| `example`, signed with its key | "The key of `harbor.example` has the fingerprint `FF6233…`" (DS) | With the key of `example` |
| `harbor.example`, signed with its key | "`www` is `web`, and `web` is 192.0.2.80" | With your key |

It is the same idea as the chain of certificates. Each one vouches for the next, and in the end you trust one that you had from the start. The difference: here, a name can only be vouched for by the zone directly above it, and not by any of a hundred authorities.

### Step 3: Prove that it protects

A protection that you have never seen refuse something is only a hope. So play the liar yourself. The harmless way is to change an address in the signed file, behind the back of the signature:

```text
dns$ sed -i "/^web/,/RRSIG/s/192.0.2.80/203.0.113.66/" harbor.zone.signed; grep -A1 "^web" harbor.zone.signed
web.harbor.example.     300     IN A    203.0.113.66
                        300     RRSIG   A 13 3 300 (
$ sudo ./netlab.sh reload named
files$ rndc flush
laptop$ dig web.harbor.example | grep -E "status|flags: qr"
;; ->>HEADER<<- opcode: QUERY, status: SERVFAIL, id: 25036
;; flags: qr rd ra; QUERY: 1, ANSWER: 0, AUTHORITY: 0, ADDITIONAL: 1
laptop$ dig +short @192.0.2.53 web.harbor.example
203.0.113.66
```

The same lie, told to two resolvers. The office's own says `SERVFAIL` and gives out nothing. The provider's (192.0.2.53) does not check, and sends its customers to a stranger. The reason stands in the log of the one that checked:

```text
files$ grep "web.harbor.example/A" /run/netlab/signed/checks.log | tail -4
2026-12-28T23:50:30.671 validating web.harbor.example/A: verify rdataset (keyid=65485): RRSIG failed to verify
```

Now prove the other half: that the honest answer still gets through. Sign again, reload, flush, and let the lab test everything:

```text
dns$ dnssec-signzone -S -z -N date -o harbor.example harbor.zone | tail -1
harbor.zone.signed
$ sudo ./netlab.sh reload named
files$ rndc flush
$ sudo ./netlab.sh check signed
  works        the office resolver knows www.harbor.example
  works        and web.harbor.example, IPv6
  works        it has checked the signature of www.harbor.example
  works        it has checked the zone above, too
  works        the DS in the zone above belongs to our key
  works        our signatures last for at least three more days
  works        the inside name files.harbor.internal still works
  works        a bad name is still filtered (badfonts.example)
Everything works.
```

Notice what the signature did *not* do. It did not bring anybody to the right address. **It can only turn a wrong answer into no answer.** This is a good trade, as long as your own answers are never the wrong ones. And this is the next step.

### Step 4: The name is gone, and the signature is to blame

From now on, a new kind of fault is possible. Its face is always the same: `SERVFAIL` for some people, and everything fine for others. Four questions lead to the cause. Ask them in this order.

**First: does it work without checking?** `+cd` means *checking disabled*: "Give me what you have, I check it myself."

```text
laptop$ for cd in +nocd +cd; do dig $cd www.harbor.example | grep -E "status|flags: qr"; done
;; ->>HEADER<<- opcode: QUERY, status: SERVFAIL, id: 21642
;; flags: qr rd ra; QUERY: 1, ANSWER: 0, AUTHORITY: 0, ADDITIONAL: 1
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 2476
;; flags: qr rd ra cd; QUERY: 1, ANSWER: 2, AUTHORITY: 0, ADDITIONAL: 1
```

`SERVFAIL` without it, `NOERROR` with it. This one comparison settles it: the servers are up, the way is free, and **only the check fails**. If `+cd` gives `SERVFAIL` too, it is not the signature. Then go to [the page about DNS](/networking/services/dns/).

**Second: only this name, or others too?** Ask for something in a different signed zone (`a.nic.example`), and for other names in your own.

| What fails | Then look at |
| --- | --- |
| Every signed name in the world | The *resolver*: its clock, or its key for the root |
| All names of one zone | The key, the DS, or the dates of this zone |
| One single name | This record was changed after it was signed |

**Third: does the fingerprint above fit the key below?** Ask the zone above for the DS, and make the fingerprint of the key that is really in use. (192.0.2.102 is the server of `example`, and 192.0.2.103 is yours. At work you find them with `dig +trace`.)

```text
laptop$ dig +short DS harbor.example @192.0.2.102; dig +noall +answer DNSKEY harbor.example @192.0.2.103 | dnssec-dsfromkey -2 -f - harbor.example
65485 13 2 FF6233621860D8E33A9123D7BDC57B84E5D96102C032D7A536D8BF05 5CAF1CCA
harbor.example. IN DS 65485 13 2 FF6233621860D8E33A9123D7BDC57B84E5D96102C032D7A536D8BF055CAF1CCA
```

The same number, the same fingerprint. (The space in the first one is only for the eye.) If they differ, you have found it.

**Fourth: which dates do the signatures have?** The first of the two long numbers is the end:

```text
laptop$ dig +noall +answer +dnssec +multiline SOA harbor.example @192.0.2.103
harbor.example.         300 IN RRSIG SOA 13 2 300 (
                                20261201000000 20261101000000 28561 harbor.example.
                                mt9XPROZ9If4KHtYx4tN8vy1qLN36WVOGHUm3EN2nWhc
                                ftIcHdnwruUPBureY0KKDrQOxWNLAqJff6Rmtv3xTA== )
```

It ended on 1 December. Nobody has signed the zone since then.

And if you are the one who runs the resolver, its log says it in plain words:

```text
files$ grep "harbor.example/DNSKEY" /run/netlab/signed/checks.log | tail -4
2026-12-28T23:45:42.513 validating harbor.example/DNSKEY: verify failed due to bad signature (keyid=28561): RRSIG has expired
2026-12-28T23:45:42.513 validating harbor.example/DNSKEY: no RRSIG matching DS key
```

**First aid.** The cause is in somebody else's zone, or the repair will take an hour, and your people can't work. A resolver can be told to believe one zone without checking, for a limited time:

```text
files$ rndc nta -lifetime 1h harbor.example
Negative trust anchor added: harbor.example/_default, expires 29-Dec-2026 00:48:20.000
laptop$ dig www.harbor.example | grep -E "status|flags: qr"
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 6723
;; flags: qr rd ra; QUERY: 1, ANSWER: 2, AUTHORITY: 0, ADDITIONAL: 1
```

It works again, without `ad`. This is a **negative trust anchor**. Some of the big public resolvers did exactly this for `.de` in that night in May. Be careful with it: before you use it, make sure that it is a mistake and not a real forgery. Ask the other side by telephone, not by an address that you have from DNS. It ends by itself after an hour, and this is on purpose. Whoever switches the check off "for a moment" for *everything* (`dnssec-validation no`) will find it still off in two years.

**The repairs:**

| The fault | The repair | Beware |
| --- | --- | --- |
| The signatures have run out | Sign again, reload. Then find out why nobody did it | The repair is at once. The resolvers forget their "no" within minutes |
| New key, old DS | Give the registrar the DS of the key that is in use | The old DS stays in the notes of the resolvers, often for a **day** |
| DS there, zone not signed any more | Sign it again with the *old* key if you have it. If not: have the DS removed | The same day of waiting |
| One record changed after signing | Sign again. Never touch the `.signed` file | |
| The resolver's clock is wrong | Set the clock ([NTP](/networking/services/monitoring/)) | It then needs a name server to find its time server. Give it one by address |

Look at the third column. A mistake in your own zone is healed in minutes. **A mistake in the DS lasts as long as its TTL, and you can't call it back.** Slack learned it in September 2021: they switched the signatures off to end a small problem, the DS was still in everybody's notes, and for some users [Slack was gone for up to 24 hours](https://slack.engineering/what-happened-during-slacks-dnssec-rollout/). So the order counts, always:

- *Beginning to sign:* first sign, check that all your name servers give out signatures, wait, and only then hand in the DS.
- *Stopping, or moving to a provider that does not sign:* first remove the DS, wait for its TTL, and only then stop signing.
- *A new key:* first publish it beside the old one, then change the DS, wait, then remove the old one.

The one sentence behind all three: **never promise something above that is not yet, or no longer, true below.**

### Step 5: Let a program do it

By hand, you have to sign again every 30 days, for ever. Nobody does this, and so one day it ends as in the story at the beginning. BIND can do it by itself. Put the old signed file aside, and change the line of the zone. The part from `dnssec-policy` to `yes;` is new, and the file is the *unsigned* one again:

```text
dns$ mv harbor.zone.signed by-hand.signed
view harbor   { match-destinations { 192.0.2.103; }; recursion no; zone "harbor.example" { type primary; file "harbor.zone"; dnssec-policy default; inline-signing yes; allow-transfer { none; }; }; };
```

```text
$ sudo ./netlab.sh reload named
files$ rndc flush
laptop$ dig +noall +answer +dnssec +multiline web.harbor.example
web.harbor.example.     300 IN A 192.0.2.80
web.harbor.example.     300 IN RRSIG A 13 3 300 (
                                20270111182816 20261228225036 65485 harbor.example.
                                bQwTUZ6+BJvpQzuJdPJb/jnKBf0ofjz3yrjHBXGrAp44
                                21mhdfjTe+gXo7VrOkZZ4QLe0fK7k+JVkrk9xWiuMA== )
```

A new signature, by the same key, 65485. This one lasts for two weeks, and BIND renews it a few days before its end. You go on writing into `harbor.zone`, as always, and raise the serial number, as always:

```text
dns$ echo "stall   IN A   192.0.2.80" >> harbor.zone; sed -i s/2026120101/2026122901/ harbor.zone; grep "SOA\|stall" harbor.zone
@       IN SOA ns1 hostmaster 2026122901 3600 900 604800 60
stall   IN A   192.0.2.80
$ sudo ./netlab.sh reload named
laptop$ dig +dnssec stall.harbor.example | grep "flags: \|IN.*A"
stall.harbor.example.   300     IN      A       192.0.2.80
stall.harbor.example.   300     IN      RRSIG   A 13 3 300 20270111123546 20261228225051 65485 har …
```

**There is a trap in this step.** The policy wants a key of its own kind. If it finds one that does not fit, it makes a new one and retires yours, without asking. The DS above still names the old key, and the domain is gone. We made the first key with `-k default`, so that it fits. With a key from somewhere else, write a policy that describes *this* key, try it on a copy, and compare the key tag before and after. In the lab, a key made with `-a ECDSAP256SHA256 -f KSK` was enough to lose the name:

```text
dns$ ls K* harbor*
Kharbor.example.+013+07816.key
Kharbor.example.+013+51494.key
$ sudo ./netlab.sh check signed
  NOT WORKING  the office resolver knows www.harbor.example
  NOT WORKING  and web.harbor.example, IPv6
  NOT WORKING  it has checked the signature of www.harbor.example
  NOT WORKING  the DS in the zone above belongs to our key
```

Two keys where there was one. If you see this, the question about DS and key (the third in step 4) finds it in ten seconds.

**And watch the end date from outside,** just as with certificates. This line belongs into a nightly job, with a mail when fewer than five days are left:

```text
laptop$ echo signed until $(dig +short +dnssec SOA harbor.example @192.0.2.103 | awk '$1 == "SOA" {print $5}')
signed until 20270127225447
```

### Step 6: Who reads along?

A signature hides nothing. Here is what everybody on the way sees, for example the provider:

```text
isp1$ tcpdump -n -l -i eth0 "port 53 or port 853 or port 443"
23:39:47.437836 IP 203.0.113.2.45737 > 192.0.2.53.53: 50235+ [1au] A? secret-plan.harbor.example. (67)
laptop$ dig +short @192.0.2.53 secret-plan.harbor.example
```

The name `secret-plan` stands there in clear text. With **DNS over TLS** (`+tls`, port 853) or **DNS over HTTPS** (`+https`, port 443), the same question looks like this:

```text
isp1$ tcpdump -n -l -i eth0 "tcp port 853 and greater 100"
23:42:00.755871 IP 203.0.113.2.41537 > 192.0.2.53.853: Flags [P.], seq 1880734948:1880735251, ack 1476528497, win 506, options [nop,nop,TS val 1620997127 ecr 2456560405], length 303
23:42:00.848669 IP 192.0.2.53.853 > 203.0.113.2.41537: Flags [P.], seq 1:999, ack 303, win 508, options [nop,nop,TS val 2456560539 ecr 1620997127], length 998
23:42:00.929085 IP 203.0.113.2.41537 > 192.0.2.53.853: Flags [P.], seq 303:383, ack 999, win 513, options [nop,nop,TS val 1620997302 ecr 2456560539], length 80
laptop$ dig +short +tls @192.0.2.53 www.harbor.example
web.harbor.example.
192.0.2.80
```

Only times and lengths are left. dig supports both, and a resolver of your own does too.

But an encrypted line to the wrong partner is worth nothing. As with every use of TLS, somebody has to check the certificate, and `dig +tls` alone does **not** do it. Tell it which name you expect:

```text
laptop$ dig +tls-ca=/run/netlab/tls/ca.crt +tls-hostname=resolver.isp2.example @192.0.2.53 www.harbor.example | grep SERVER
;; SERVER: 192.0.2.53#853(192.0.2.53) (TLS)
laptop$ dig +tls-ca=/run/netlab/tls/ca.crt +tls-hostname=wrong.example @192.0.2.53 www.harbor.example
;; TLS peer certificate verification for 192.0.2.53#853 failed: hostname mismatch
```

Keep the two apart. People mix them up all the time:

| | Signatures (DNSSEC) | Encryption (DNS over TLS or HTTPS) |
| --- | --- | --- |
| Protects | The *record*, from its owner to whoever checks it | The *line* between you and your resolver |
| Against | A false answer, also from a resolver that lies | Somebody who listens on the way, or changes something there |
| Does not help against | Somebody who reads along | A resolver that lies, or that keeps a list of what you ask |
| The usual fault | Dates and keys, step 4 | Port 853 is blocked somewhere, or the browser goes around your resolver |

### Step 7: A resolver that says no

A resolver sees each name *before* a connection is made. So it is a cheap place to stop bad ones: the false bank, the address where malware calls home. You keep a list, or subscribe to one. BIND calls it a **response policy zone** (**RPZ**):

```text
files$ cat /run/netlab/signed/filter.zone
; Names that nobody in the office shall reach. "CNAME ." means: say that the
; name does not exist. The names stand here without their last dot.
$TTL 60
@                      IN SOA localhost. hostmaster.localhost. 1 3600 900 604800 60
@                      IN NS  localhost.
badfonts.example       IN CNAME .
*.badfonts.example     IN CNAME .
laptop$ dig www.badfonts.example | grep -A20 status
;; ->>HEADER<<- opcode: QUERY, status: NXDOMAIN, id: 14432
;; flags: qr rd ra; QUERY: 1, ANSWER: 0, AUTHORITY: 0, ADDITIONAL: 2
files$ tail -n 2 /run/netlab/signed/filtered.log
2026-12-28T23:40:03.526 client @0x7e29140928d8 192.168.10.20#44087 (www.badfonts.example): rpz QNAME NXDOMAIN rewrite www.badfonts.example/A/IN via www.badfonts.example …
```

"This name does not exist." It is a lie, told by yourself, for a good purpose. The log says who asked, and that is worth more than the block itself: **a computer that asks for such a name wants to be looked at.** It is the first sign that you get for free.

**Now the usual fault: the list is wrong.** Somebody has added too much, or the list that you subscribe to has. A user says: "The shop does not exist."

```text
laptop$ curl -sS https://www.harbor.example/; dig www.harbor.example | grep -A1 "status\|ADDITIONAL S"
curl: (6) Could not resolve host: www.harbor.example
;; ->>HEADER<<- opcode: QUERY, status: NXDOMAIN, id: 60415
;; flags: qr rd ra; QUERY: 1, ANSWER: 0, AUTHORITY: 0, ADDITIONAL: 2
--
;; ADDITIONAL SECTION:
filter.                 60      IN      SOA     localhost. hostmaster.localhost. 1 3600 900 604800 60
```

`NXDOMAIN`, so the name does not exist? Look at the last line. A real "does not exist" brings the SOA of the *zone*, `harbor.example`. This one brings the SOA of `filter`. **The answer names its author.** Then the log names the entry:

```text
files$ grep www.harbor /run/netlab/signed/filtered.log | tail -1
2026-12-28T23:42:08.997 client @0x7dbec00025f8 192.168.10.20#39341 (www.harbor.example): rpz QNAME NXDOMAIN rewrite www.harbor.example/A/IN via www.harbor.example.filter
```

Two things follow. The entry goes, or, if the list is not yours, you put an exception in front of it: `harbor.example IN CNAME rpz-passthru.`, and a second line for `*.harbor.example`. And you write down who has asked for it and why. An exception without a name on it stays for ever.

Test both halves again: does the good name work, and is the bad one still blocked?

**A filter that you can walk around is only a request.** Any computer can ask another resolver:

```text
laptop$ dig +short @192.0.2.53 www.badfonts.example
192.0.2.88
```

So the router lets only the office's resolver ask outside. All others get an immediate "no", which is kinder than silence:

```text
gw$ nft insert rule inet filter forward oifname "eth2" ip saddr != 192.168.20.5 meta l4proto { tcp, udp } th dport { 53, 853 } counter reject
laptop$ dig +tries=1 @192.0.2.53 www.badfonts.example
;; communications error to 192.0.2.53#53: connection refused
;; no servers could be reached
laptop$ dig +short +https @192.0.2.53 www.badfonts.example
192.0.2.88
```

Port 53 and 853 are closed, and **DNS over HTTPS goes straight through**, because it looks like any other web page. You can't close port 443. What is left:

- On your own computers, set the browser to the office's resolver, with the tool that manages them.
- Block the names of the well-known public resolvers in the list. It is incomplete, and it helps.
- Firefox asks for a special name, `use-application-dns.net`, before it switches to a resolver of its own. If your resolver answers "does not exist", [it leaves the choice to you](https://support.mozilla.org/en-US/kb/canary-domain-use-application-dnsnet), unless the user has decided it by hand.
- And see it for what it is. The filter protects against accidents. It does not stop somebody who wants to get around it.

**One more trap for every checking resolver:** names that exist only inside. The root of the lab, signed, says that there is no `internal`. So the check of `files.harbor.internal` fails:

```text
laptop$ dig files.harbor.internal | grep -E "status|flags: qr"; dig +cd +short files.harbor.internal
;; ->>HEADER<<- opcode: QUERY, status: SERVFAIL, id: 33265
;; flags: qr rd ra; QUERY: 1, ANSWER: 0, AUTHORITY: 0, ADDITIONAL: 1
192.168.20.5
```

The cure is a line in its settings that says for which zones there is nothing to check: `validate-except { "harbor.internal"; };`. It is in `resolver.conf` already.

### Step 8: The entries that nobody remembers

Last summer the shop had a campaign. Its page ran at a hosting company, and `promo.harbor.example` was a CNAME to it. The campaign is over, the contract has ended, and the CNAME is still there.

Now somebody else can go to the hosting company and take the name `harbor-summer`, which is free again. From this moment on, *their* page is `promo.harbor.example`. With the shop's name in the address bar, with a real certificate (they control the page, so they [pass the test of the authority](/networking/services/certificates/)), and perhaps with the shop's cookies. Nobody has broken in anywhere. This is called a **subdomain takeover**, and the entry is a **dangling** one.

The same with an A record. The address of a rented server that you gave back belongs to the next customer now.

So go through the zone and ask of every entry: does it still lead to something that is ours?

```python
# forgotten.py: does every entry of the zone still lead to something that is ours?
import re, socket, subprocess, sys

ZONE, OURS = "harbor.example", ("192.0.2.80", "192.0.2.103", "2001:db8:80::80")


def dig(name, kind):
    out = subprocess.run(["dig", "+short", name, kind], capture_output=True, text=True).stdout
    return [line for line in out.split("\n") if line and not line.endswith(".")]


def alive(address):
    for port in (443, 80, 53):
        try:
            socket.create_connection((address, port), timeout=1).close()
            return True
        except OSError:
            pass
    return False


for line in open(sys.argv[1]):
    entry = re.match(r"([\w.-]+)\s+(?:\d+\s+)?IN\s+(A|AAAA|CNAME)\s+(\S+)", line)
    if not entry:
        continue
    name, kind, target = entry.groups()
    addresses = dig(f"{name}.{ZONE}", "AAAA" if kind == "AAAA" else "A")
    if not addresses:
        verdict = "LEADS NOWHERE: whoever gets that name next speaks for us"
    elif not alive(addresses[0]):
        verdict = "NOBODY ANSWERS there. Whose address is it today?"
    elif addresses[0] not in OURS or (kind == "CNAME" and not target.count(".") == 0):
        verdict = "somebody else's. Do we still pay for it?"
    else:
        verdict = "ours"
    print(f"{name:8} {kind:5} {target:29} {verdict}")
```

```text
dns$ python3 forgotten.py harbor.zone
ns1      A     192.0.2.103                   ours
web      A     192.0.2.80                    ours
web      AAAA  2001:db8:80::80               ours
www      CNAME web                           ours
mail     A     192.0.2.80                    ours
api      A     192.0.2.80                    ours
promo    CNAME harbor-summer.shops.example.  LEADS NOWHERE: whoever gets that name next speaks for us
status   CNAME harbor.status-page.example.   somebody else's. Do we still pay for it?
old      A     192.0.2.88                    NOBODY ANSWERS there. Whose address is it today?
```

(Run it on `dns` as `python3 forgotten.py harbor.zone`, and write your own addresses into `OURS`.)

Three entries want a decision, not a program. `promo` goes at once. `old` goes, if nobody can say what it was. And `status` is the most interesting one: it works, and that is exactly why nobody ever looks at it. Who pays the bill, and who will remember this line when they stop?

The lasting cure is an order of work: **first the DNS entry goes, then the server.** Never the other way round. And every entry gets a comment with a name and a date.

**And who may change all this?** Whoever can log in at your registrar owns your domain. They can point it anywhere, get certificates for it, read its mail. No signature helps against them, because they simply hand in a new DS. So the account at the registrar and the one at the DNS provider belong to the best protected ones of the whole company: a second factor, a mail address that is *not* in this same domain, two people who know how to get in, a lock against moving the domain (`clientTransferProhibited` in [whois](/networking/tools/whois/)), and a payment that does not depend on somebody's old credit card. An expired domain is lost as thoroughly as a stolen one.

### Step 9: What the questions tell

Before a computer does anything on the network, it asks for a name. So the resolver's log is a diary of the whole office. Let the desk live through a day, in half a minute:

```text
desk$ office-day
94 questions asked
files$ grep 192.168.10.30 queries.log > desk.log; wc -l desk.log; tail -n 3 desk.log
94 desk.log
2026-12-28T23:55:38.598 client @0x7f3070085fa8 192.168.10.30#58561 (d84a1a3c1fc2d65a9fad68acf2861c48.lookup.filecheck.example): query: d84a1a3c1fc2d65a9fad68acf2861c48.lookup.filecheck.example IN A …
2026-12-28T23:55:38.958 client @0x7f305c000e98 192.168.10.30#38587 (web.harbor.example): query: web.harbor.example IN AAAA +E(0)K (192.168.20.5)
2026-12-28T23:55:39.343 client @0x7f3068000e98 192.168.10.30#36875 (o3lf62e47wylbzviyd2touhtix6qb5li45gvg7cqwrtvnoo3mrec.nmxlioxgdffpk3gleogwtcc2.tidewater.example): query: o3lf62e47wylbzviyd2touhti …
```

94 lines, and they all look boring. Count them by domain:

```text
files$ awk '{print $7}' desk.log | awk -F. '{print $(NF-1) "." $NF}' | sort | uniq -c | sort -rn
     40 tidewater.example
     24 cdn-tiles.example
     12 filecheck.example
      9 harbor.internal
      9 harbor.example
```

40 questions for `tidewater.example`? But a popular site would be up there as well. The number alone says nothing. What does?

**In a DNS question, there is room for a message.** Whoever runs `tidewater.example` sees every question for a name below it. So a program that wants to get data out, past the firewall and past the proxy, can cut it into pieces, and ask for `PIECE.tidewater.example`, again and again. Each piece has to be new, or the resolver would answer from its notes and pass nothing on. This gives it away. Such names are **long, always different, and look like dice**:

```text
files$ awk -f by-domain.awk desk.log
cdn-tiles.example    24 questions,   8 different names,  20 letters, A
harbor.example        9 questions,   2 different names,  18 letters, AAAA
tidewater.example    40 questions,  40 different names,  95 letters, TXT
filecheck.example    12 questions,  12 different names,  57 letters, A
harbor.internal       9 questions,   1 different names,  21 letters, A
```

```awk
# by-domain.awk: per domain: how many questions, how many different names, how long, which type?
{
  n = split($7, part, "."); domain = part[n-1] "." part[n]
  count[domain]++; type[domain] = $9
  if (!seen[$7]++) { names[domain]++; letters[domain] += length($7) }
}
END {
  for (d in count)
    printf "%-19s %3d questions, %3d different names, %3d letters, %s\n", d, count[d], names[d], letters[d] / names[d], type[d]
}
```

Now the four strange ones stand side by side, and only one of them is bad. (In the lab it sends nothing but random letters.)

| Domain | Looks | What it is |
| --- | --- | --- |
| `cdn-tiles` | 24 questions, 8 names, short | A site that spreads its pictures over eight names. The same names come again and again |
| `filecheck` | 12 questions, 12 names, all different, exactly 32 letters and digits | A virus scanner. It asks a database about the fingerprint of each new file. Always the same length, few of them, and you know the maker |
| `harbor.internal` | One name, again and again | The file server. A program without a memory |
| **`tidewater`** | 40 questions, 40 names, nearly 100 letters each, type TXT | Nobody in the office knows the domain. This is the one |

So before you sound the alarm, ask four things. Are the names long *and* always different? Which type is asked for? (`TXT` has the most room for an answer, and normal computers seldom ask for it, except mail servers.) Does somebody know the domain, and how old is it? ([whois](/networking/tools/whois/)) Which *one* computer does it, and does it do it at night as well?

Then: block the domain in the filter, take the computer off the network without switching it off, and go on with [the first five minutes](/networking/design/attacks-and-defences/#the-first-five-minutes).

A word about the other side of this log. It shows who looks for a new job, and who is ill. Decide *before* you switch it on who may read it and for how many days you keep it, and tell the people. In many countries the law asks for exactly this.

## Practise

### Six ways to lose a name

The lab knows six faults for this scene. It picks one, and does not say which:

```bash
sudo ./netlab.sh break signed
```

The report is always the same: "I can't reach `www.harbor.example`."

1. Is it the check, or something else? One comparison is enough.
2. Go through the four questions of step 4, and write down the answer to each. Say what is wrong *before* you change anything.
3. Repair it. The keys and the zone are in `/run/netlab/named` on `dns`, the resolver's settings in `/run/netlab/signed` on `files`.
4. `rndc flush`, then `sudo ./netlab.sh check signed`. When all eight tests pass, it tells you what it was. Then break it again.

<details class="solution" markdown="1">
<summary>The six faults, how they look, and the repair</summary>

**The signatures have run out.** `+cd` helps, `a.nic.example` is fine, DS and key fit, and the RRSIG says `20261201000000`. Sign again:

```text
dns$ dnssec-signzone -S -z -N date -o harbor.example harbor.zone
$ sudo ./netlab.sh reload named
```

**A new key, and the zone above names the old one.** The dates are good. But DS and key have different numbers:

```text
laptop$ dig +short DS harbor.example @192.0.2.102; dig +noall +answer DNSKEY harbor.example @192.0.2.103 | dnssec-dsfromkey -2 -f - harbor.example
28561 13 2 2C8649A858DBCD20A53E72A0E19401F47CBCC29D185EF6DCC9E07BE5 4E950181
harbor.example. IN DS 25811 13 2 5DFB73E67C72358D87E8A3AF54708F005FF78817D27B5D86717FDC09DB76304F
files$ grep "harbor.example/DNSKEY" /run/netlab/signed/checks.log | tail -4
2026-12-28T23:46:06.420 validating harbor.example/DNSKEY: no DNSKEY matching DS
```

The key below is the one in use, so the DS has to follow. In real life you would now have a day of waiting before you, and use a negative trust anchor in your own office.

```text
dns$ dnssec-dsfromkey -2 Kharbor*.key > ds; cat ds
harbor.example. IN DS 25811 13 2 5DFB73E67C72358D87E8A3AF54708F005FF78817D27B5D86717FDC09DB76304F
dns$ registrar set ds
```

**The zone is served without signatures.** There is a DS above, and no key below:

```text
laptop$ dig +short DS harbor.example @192.0.2.102; dig +noall +answer DNSKEY harbor.example @192.0.2.103 | dnssec-dsfromkey -2 -f - harbor.example
31840 13 2 9FD2EA77175421CA4466C5022745DCC4C5E6DCF9193ABEDA9622E596 789A29E6
dnssec-dsfromkey: fatal: no DNSKEY RR for harbor.example in input
```

This is the move to a new provider who does not sign. The quick repair is `registrar remove`: the name works again, without `ad`. The complete one is to serve the signed zone again. Sign it, put `harbor.zone.signed` back into `named.conf`, reload, and `registrar set dsset-harbor.example.` if you have removed the DS.

**One record was changed after it was signed.** Only `www` fails, and its neighbours are fine:

```text
laptop$ for n in www web api mail; do dig $n.harbor.example | grep status; done
;; ->>HEADER<<- opcode: QUERY, status: SERVFAIL, id: 1303
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 42990
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 13393
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 20678
```

Somebody has edited `harbor.zone.signed`. Sign again from `harbor.zone`. If the change was wanted, it belongs in there.

**The resolver's clock is wrong.** `a.nic.example` fails as well, and so does everything that is signed, while the dates in the signature are good. So it can't be the zone. The log of the resolver has the wrong date in front of its lines:

```text
files$ tail -n 1 checks.log; date -u
2025-11-23T23:45:40.742 validating a.nic.example/A: validator_callback_dnskey: got broken trust chain
Mon Dec 28 23:45:43 UTC 2026
```

It lives in November 2025. All signatures come from its future. In the lab, the wrong clock is a setting in the file `clock`: empty it with `: > clock`, then `sudo ./netlab.sh restart resolver`. On a real machine: [`chronyc tracking`](/networking/services/monitoring/), and start the time service again. An empty battery on the mainboard does this after a power cut.

**It is not the signature at all.** `NXDOMAIN` and not `SERVFAIL`, with `+cd` too, and the SOA in the answer is called `filter`. The office's own list blocks the shop. Take the two lines out of `filter.zone`, and `sudo ./netlab.sh reload resolver`.

</details>

### Three more

<details class="check">
<summary>The new DNS provider writes: "We have copied all your records. Please change the name servers at your registrar today." The domain is signed. What do you ask before you do it?</summary>
<p>"Do you sign the zone, and with which key?" If they don't sign: remove the DS first, wait for its TTL (look it up, it is often a day), then move. If they do sign, they have a new key. Then their key has to stand in the old zone and its DS above, <em>before</em> the move, beside the old one. Whoever just changes the name servers loses the domain for everybody with a checking resolver, until the old DS has been forgotten everywhere.</p>
</details>

<details class="check">
<summary>A laptop can't log in to the hotel's Wi-Fi. The page for the login does not appear. The laptop is set to a fixed resolver with DNS over TLS. What is happening?</summary>
<p>The hotel shows its login page by answering every DNS question with its own address, until you have paid. The laptop asks nobody but its own resolver, over a port that the hotel blocks, so no name works at all. And even if the hotel could answer, a checking resolver would refuse the false answers. The repair is to use the hotel's resolver for the minute of the login, and then to go back. Most systems have an "automatic" setting for this: encrypted if possible, open if not.</p>
</details>

<details class="check">
<summary>In the log, one computer asks 3,000 times in an hour for names like <code>wpad.harbor.internal</code> and <code>printer-old.harbor.internal</code>, and gets "does not exist" each time. Attack?</summary>
<p>No. The names are short, always the same, and inside your own zone. A program looks for a machine that was switched off, and does not give up. It is worth a visit all the same: the printer entry has to go. And <code>wpad</code> is the name under which computers look for a proxy. If somebody could register it, all these computers would send their web traffic there. So make sure that <em>you</em> own this name, or that it is blocked.</p>
</details>

## Check yourself

<details class="check">
<summary>A colleague says: "We have DNSSEC now, so nobody can see any more which sites we visit." What is wrong?</summary>
<p>DNSSEC signs, it does not hide. Everybody on the way still reads the names. For this you need DNS over TLS or HTTPS. And even then, the resolver itself sees everything, and the name of the site usually stands in the first message of the TLS connection.</p>
</details>

<details class="check">
<summary><code>dig</code> says SERVFAIL, <code>dig +cd</code> says NOERROR. What do you know, and what do you not know yet?</summary>
<p>You know that the name server answers, that the way is free, and that the check fails. You don't know yet whose fault it is: the zone (dates, key, DS), or your own resolver (clock). A second signed name from another zone tells the two apart. And you don't know yet whether the answer is a mistake or a forgery.</p>
</details>

<details class="check">
<summary>Why is a wrong DS worse than a signature that has run out?</summary>
<p>The signature is in your own zone. You repair it, and within minutes it is good for all. The DS is in the zone above, with a long TTL, and it lies in the notes of thousands of resolvers. You can't make them forget. So with a DS, the order counts: first below, then above, and when you take it away, first above, then below.</p>
</details>

<details class="check">
<summary>The filter blocks a name, and the user says "the internet is broken". How can you see in one line that it was you?</summary>
<p>In the answer of <code>dig</code>: the SOA belongs to <code>filter</code> and not to the zone of the name. A second way is to ask another resolver from a machine that may do so. If that one knows the name and yours says "does not exist", it was the list. The log of the filter then names the entry.</p>
</details>

<details class="check">
<summary>You switch off an old web server. What do you do first?</summary>
<p>You take its names out of DNS, wait for the TTL, look into its log to see whether anybody still comes, and only then give the address back. In the other order, your name points for some time at whoever gets the address next.</p>
</details>
