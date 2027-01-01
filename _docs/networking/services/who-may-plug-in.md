---
title: "Who may plug in?"
kind: playbook
description: Let every socket and the Wi-Fi ask who is there, decide by the login which network somebody gets, and find out why on a Monday morning nobody gets in.
level: Intermediate
time: 105 min
prereqs:
  - /networking/link/vlans-and-bonding/
  - /networking/services/certificates/
  - /networking/link/wifi/
next:
  - /networking/services/http/
  - /networking/link/wifi/
---

## The situation

An electrician pulls the printer in the meeting room away from the wall. Behind it hangs a small grey box, with a cable into the free socket. Nobody knows it. Nobody knows how long it has been there. The router has given it an address like everybody else, and from this address it could reach the file server, the till and the settings page of the switch.

Nobody had to break in for this. A socket believes that **whoever holds the cable belongs here.** The Wi-Fi is a little stricter: it wants a password. But it is the same password for all, it is on a note in the kitchen, and the man who left in March still has it in his phone.

The answer to both is that every device says who it is, and that a *server* decides whether it may come in, and into which network. The standard for this is called **802.1X**.

It has a price, and you should know it before you begin: now the whole network hangs on one server and one certificate. Two weeks after the first scene, on 1 December, all screens in the building say "no network". Nobody has touched anything. This page is about both mornings.

## The way through

### The scene

You need [the lab](/networking/foundations/the-lab/) with its second file, `netguard.sh`:

```bash
sudo apt install -y freeradius freeradius-utils wpasupplicant isc-dhcp-client eapoltest hostapd iw
sudo apt install -y linux-modules-extra-$(uname -r)
curl -O https://rapidclock.github.io/assets/labs/netguard.sh
sudo ./netlab.sh up
sudo ./netlab.sh extra login
```

(The last package holds the simulated radios, and some systems don't have it. Then the lab says so and leaves out `ap` and `tablet`. Everything else works, and in step 8 you read the first part without trying it.)

This builds a small office. The machines have these jobs:

| Machine | What it is |
| --- | --- |
| `access` | the switch. Its sockets are `port1` to `port5` |
| `ann`, `bert` | two laptops, on `port1` and `port2`. Each has a name and a password |
| `till` | the till on `port3`. It has a certificate |
| `printer` | on `port4`. It can't log in |
| `visitor` | a stranger on `port5` |
| `radius` | the login server, 10.1.99.5. It knows who may do what |
| `core` | the router, and the [DHCP](/networking/services/dhcp/) server |
| `intranet` | 10.1.10.80, a page for the staff only |
| `ap`, `tablet` | an access point, and Bert's tablet |

There are four VLANs: 10 for the staff, 20 for guests, 30 for printers, and 99 for the switch and the login server themselves. The router lets the staff go everywhere, and lets guests and printers go nowhere inside.

A small command, `plug-in`, does what happens when you pull out a cable and put it back: the link goes down and up, the machine logs in if it can, and then it asks for an address.

Open a shell on `access`, `radius`, `ann` and `visitor`, each with `cd /run/netlab/login`. Long lines in the recordings are cut at the "…".

### Step 1: A dead socket

Before anybody has logged in, look at the switch. (Be quick. If you were too slow: `fix`, and then `extra login` again. After six seconds the switch does something about a silent visitor, and that is step 4.) A visitor has put the cable in and gives himself an address of the staff:

```text
visitor$ ip link set eth0 up; ip address add 10.1.10.66/24 dev eth0; ping -c 2 -W 1 10.1.10.80 | tail -3
--- 10.1.10.80 ping statistics ---
2 packets transmitted, 0 received, 100% packet loss, time 1037ms
access$ bridge vlan show
port              vlan-id
br0               99
trunk             10
                  20
                  30
                  99
server            99 PVID Egress Untagged
inside            10 PVID Egress Untagged
```

`port1` to `port5` are not in the list at all. They have a link, the lamp is on, and the switch throws away everything that comes in. **This is a new kind of dead.** The cable is good, the address is good, and nothing works. Keep it in mind for the day when you meet it without knowing that there is a login.

### Step 2: Ann logs in

On the switch, watch the socket. `0x888e` is the type of the frames that carry a login. They are called **EAPOL**, and they are the only ones that a closed socket listens to:

```text
access$ tcpdump -n -l -i port1 ether proto 0x888e
00:10:05.582349 EAPOL start (1) v1, len 0
00:10:05.584103 EAP packet (0) v2, len 5
00:10:05.588393 EAP packet (0) v1, len 8
00:10:05.679771 EAP packet (0) v2, len 6
00:10:05.747999 EAP packet (0) v1, len 194
00:10:05.834983 EAP packet (0) v2, len 1014
...
00:10:06.062522 EAP packet (0) v2, len 4
ann$ plug-in
I have the address 10.1.10.147/24
ann$ curl -s http://10.1.10.80/
<h1>For staff only</h1>
```

Twenty frames, in half a second. Then the socket is open. The switch knows nothing about passwords. It takes Ann's frames, packs them into UDP packets and sends them to the login server. The server's answers go the other way. This second language is called **RADIUS**, and it uses port 1812:

```text
radius$ tcpdump -n -l -v -i eth0 udp port 1812
00:10:19.445019 IP (tos 0x0, ttl 64, id 27979, offset 0, flags [DF], proto UDP (17), length 118)
    10.1.99.2.42029 > 10.1.99.5.1812: RADIUS, length: 90
        Access-Request (1), id: 0x0a, Authenticator: 85437e406c3cf66b9f18d7482d33469d
          User-Name Attribute (1), length: 5, Value: ann
          NAS-Port Attribute (5), length: 6, Value: 1
          NAS-Port-Type Attribute (61), length: 6, Value: Ethernet
          NAS-IP-Address Attribute (4), length: 6, Value: 10.1.99.2
          Calling-Station-Id Attribute (31), length: 19, Value: 02-00-00-00-A1-01
          EAP-Message Attribute (79), length: 10, Value: Response (2), id 1, len 8
                 Type Identity (1), Identity: ann
          Message-Authenticator Attribute (80), length: 18, Value: h......?........
...
        Access-Accept (2), id: 0x12, Authenticator: 83dd5fccd9cdeb30acfa4e8db6544e76
          Message-Authenticator Attribute (80), length: 18, Value: ......z...n...l.
          Tunnel-Type Attribute (64), length: 6, Value: Tag[Unused] VLAN
          Tunnel-Medium-Type Attribute (65), length: 6, Value: Tag[Unused] 802
          Tunnel-Private-Group-ID Attribute (81), length: 4, Value: 10
```

Look at what the switch tells in the first packet: the name, the number of the socket and the hardware address of the device. And look at the last one. It does not only say "yes" (`Access-Accept`). It says **"yes, and put them into VLAN 10"**.

So there are always three of them:

```text
  ann                    access                     radius
  the device             the switch                 the server
  has the password       has no idea                has the list
     |---- EAPOL ---------->|---- RADIUS ------------->|
     |     in frames,       |     in UDP packets,      |
     |     on the cable     |     port 1812            |
     |<---------------------|<------- yes, VLAN 10 ----|
```

The standard calls them **supplicant**, *authenticator* and *authentication server*. You will meet these words in every manual. More of them are coming, so here they are together:

| Word | What it is |
| --- | --- |
| 802.1X | the standard: no network without a login |
| EAP | the conversation of the login itself, between the device and the server |
| EAPOL | EAP in frames, on the cable between device and switch |
| RADIUS | the packets between switch and server, UDP port 1812 |
| PEAP | a method of EAP: a password, inside a TLS tunnel (this step) |
| MAB | no login, only the hardware address (step 5) |
| EAP-TLS | a method of EAP: a certificate and no password (step 6) |

The password itself never goes over the wire in the open. Ann's laptop first builds a [TLS](/networking/services/tls/) tunnel to the server, through the switch, and proves inside it that it knows the password. This method is called **PEAP**.

### Step 3: Three logs, one login

Every one of the three writes down its part. Here is the same login three times:

```text
access$ tail -n 2 ../guard/switchd.log
00:10:19 port1: 02:00:00:00:a1:01 says it is 'ann'. I ask 10.1.99.5
00:10:19 port1: open for 02:00:00:00:a1:01 in VLAN 10 (the server accepts 'ann')
radius$ tail -n 2 ../guard/radius.log
Tue Dec 29 00:10:19 2026 : Auth: (16)   Login OK: [ann] (from client access port 1 cli 02-00-00-00-A1-01 via TLS tunnel)
Tue Dec 29 00:10:19 2026 : Auth: (17) Login OK: [ann] (from client access port 1 cli 02-00-00-00-A1-01)
ann$ grep "ALT\|MSCHAP\|SUCCESS" ann.log
eth0: CTRL-EVENT-EAP-PEER-ALT depth=0 DNS:radius.harbor.internal
EAP-MSCHAPV2: Authentication succeeded
eth0: CTRL-EVENT-EAP-SUCCESS EAP authentication completed successfully
```

When somebody can't get in, these logs answer different questions:

| Log | The question that it answers |
| --- | --- |
| the switch | Did the device say anything? Did the server answer? What was done with the socket? |
| the server | Did the question arrive? Is it the name, the password, or the certificate? |
| the device | Whom did it talk to, and did it believe the server? |

**Begin with the switch.** It is in the middle, so its two lines tell you in which direction to go on. That is [the method](/networking/diagnosis/the-method/) again: cut the way in half.

### Step 4: Prove both halves

A lock is only tested when you have seen that it keeps somebody out. The visitor has no name:

```text
visitor$ plug-in
I have the address 10.1.20.100/24
access$ tail -n 3 ../guard/switchd.log
00:10:26 port5: 02:00:00:00:a1:05 does not log in. I ask for its hardware address
00:10:27 port5: the server refuses '02000000a105' (02:00:00:00:a1:05)
00:10:27 port5: open for 02:00:00:00:a1:05 in VLAN 20 (the network for strangers)
visitor$ curl -s -m 3 http://10.1.10.80/ || echo "no answer"
no answer
visitor$ ip address add 10.1.10.66/24 dev eth0
visitor$ curl -s -m 3 --interface 10.1.10.66 http://10.1.10.80/ || echo "no answer"
no answer
```

The visitor waits six seconds, because the switch first gives him time to log in. Then he gets VLAN 20. At work, that is a way to the internet, and nothing inside. The second attempt is the important one. He gives himself an address of the staff, and it does not help. **The network is decided by the switch, not by the address.** In this VLAN, nobody has ever heard of 10.1.10.80.

Now somebody who does have an open socket. What if Ann's laptop lets a second machine through, or if somebody puts a small switch in between? In the lab, the second machine is a second hardware address on the same card:

```text
ann$ ip link add second link eth0 address 02:00:00:00:ee:ee type macvlan
ann$ ip link set second up; ip address add 10.1.10.67/24 dev second
ann$ ping -c 2 -W 1 -I second 10.1.10.80 | tail -3
--- 10.1.10.80 ping statistics ---
2 packets transmitted, 0 received, 100% packet loss, time 1006ms
ann$ ip link del second
```

Refused. The switch has opened the socket for *one* hardware address. Let the other three come in now, too, because you will need them: `sudo ./netlab.sh run bert plug-in`, and the same for `till` and `printer`. Then look at the notes of the switch:

```text
access$ bridge fdb show br br0 | grep "port.*static"
02:00:00:00:a1:01 dev port1 vlan 10 master br0 static
02:00:00:00:a1:02 dev port2 vlan 10 master br0 static
02:00:00:00:a1:03 dev port3 vlan 10 master br0 static
02:00:00:00:a1:04 dev port4 vlan 30 master br0 static
02:00:00:00:a1:05 dev port5 vlan 20 master br0 static
```

This list is worth more than it looks. It says for each socket who hangs on it, and in which network. If you had this list in the first scene, the grey box would have been in it, in VLAN 20.

### Step 5: Things that can't log in

A printer has no place where you could type in a name. Neither has a camera, a door lock or the heating. After six seconds of silence, the switch asks the server about the *hardware address*:

```text
printer$ plug-in
I have the address 10.1.30.150/24
access$ tail -n 2 ../guard/switchd.log
00:09:56 port4: 02:00:00:00:a1:04 does not log in. I ask for its hardware address
00:09:56 port4: open for 02:00:00:00:a1:04 in VLAN 30 (the server accepts '02000000a104')
printer$ curl -s -m 3 http://10.1.10.80/ || echo "no answer"
no answer
```

This is called **MAC authentication bypass**, or **MAB**. The name is honest: it goes *around* the login. A hardware address is no secret. It is printed on the back of the printer, and every operating system lets you change yours. So whoever reads the label can be the printer.

It can still be used, with one rule: **what comes in by its hardware address may reach only what a printer needs.** Here, VLAN 30 can reach nothing inside. The staff can reach the printer, not the other way round. Somebody who pretends to be the printer has then won a network with a printer in it.

The list of the server shows both kinds, and a third one:

```text
radius$ cat radius/people
# Who may come in, and into which network? The line below a name is sent
# to the switch: "a VLAN, on Ethernet, with this number".
ann   Cleartext-Password := "green-harbour-lamp"
      Tunnel-Type = VLAN, Tunnel-Medium-Type = IEEE-802, Tunnel-Private-Group-Id = "10"
bert  Cleartext-Password := "slow-morning-ferry"
      Tunnel-Type = VLAN, Tunnel-Medium-Type = IEEE-802, Tunnel-Private-Group-Id = "10"
# A machine with a certificate. It has no password.
till  Auth-Type := EAP
      Tunnel-Type = VLAN, Tunnel-Medium-Type = IEEE-802, Tunnel-Private-Group-Id = "10"
# A printer can't log in. Its hardware address has to do.
02000000a104  Auth-Type := Accept
      Tunnel-Type = VLAN, Tunnel-Medium-Type = IEEE-802, Tunnel-Private-Group-Id = "30"
```

### Step 6: A certificate instead of a password

The till has no password in this list. It shows a [certificate](/networking/services/certificates/) from the company's own authority, and the server checks it. This method is called **EAP-TLS**. It is more work, because every device needs its own certificate. In return:

- Nobody can write it on a note, guess it, or give it to a stranger on the phone.
- When a device is lost, you block this one: take its two lines out of the list, and it is a stranger like any other. Nobody has to learn a new password.
- It works without a person, so it is right for machines.

The second point is only true if the server compares two names. A certificate from our authority says "this is the till". But the list goes by the name that the device itself gives, and a device can give any name. FreeRADIUS compares the two only when you tell it to:

```text
radius$ grep -B 1 check_cert_cn radius/radius.conf
      # The name in a device's certificate must be the name that it logs in with.
      check_cert_cn = %{User-Name}
```

Without this line, every certificate of our authority is good for every name in the list. Then a lost till can come in again, whatever you take out of the list. So look for this line on a server that somebody else has set up.

For passwords there is also a practical problem. The method inside PEAP (MS-CHAPv2) is from the 1990s. Newer Windows versions no longer give it the password of the user by themselves, so people have to type it again and again. Microsoft [recommends moving to certificates](https://learn.microsoft.com/en-us/windows/security/identity-protection/credential-guard/considerations-known-issues). If you begin today, begin with those.

### Step 7: Does your laptop check the server?

So far we asked whether the network can trust the laptop. Now the other way round. On the air, anybody can put up an access point with the name of your company. A laptop that comes near it will want to log in. **What stops it from proving its password to a stranger?** Two lines in its settings:

```text
ann$ grep -A 2 "# Who" ann.conf
  # Who must be at the other end? Without these two lines: anybody.
  ca_cert="/run/netlab/tls/ca.crt"
  domain_match="radius.harbor.internal"
```

"The other end must show a certificate from *our* authority, and with *this* name." Test whether they work, with a harmless stand-in: give your own server a certificate that it has made for itself. It has the right name, but nobody has signed it. Keep copies of the good files first:

```text
radius$ cp -r certs certs.good
ann$ cp ann.conf ann.good
radius$ openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes -days 30 \
    -subj "/CN=radius.harbor.internal" -addext "subjectAltName=DNS:radius.harbor.internal" \
    -keyout certs/server.key -out certs/server.crt
radius$ openssl x509 -in certs/server.crt -noout -subject -issuer
subject=CN = radius.harbor.internal
issuer=CN = radius.harbor.internal
$ sudo ./netlab.sh restart radius
ann$ plug-in
I have the address 10.1.20.147/24
ann$ grep "verif\|FAIL\|SUCC" ann.log
TLS: Certificate verification failed, error 18 (self-signed certificate) depth 0 for '/CN=radius.harbor.internal'
OpenSSL: openssl_handshake - SSL_connect error:0A000086:SSL routines::certificate verify failed
eth0: CTRL-EVENT-EAP-FAILURE EAP authentication failed
```

Ann's laptop breaks off. It has not said anything about the password yet. It ends up with the guests, which is annoying, and right.

But this tested only the *first* of the two lines. Would the laptop also notice a server with a certificate that is really from our authority, but belongs to somebody else? In the company there are many of those: every web server has one. So take the one of the web site:

```text
radius$ cp ../tls/site.crt certs/server.crt; cp ../tls/site.key certs/server.key; openssl x509 -in certs/server.crt -noout -subject -issuer; openssl verify -CAfile ../tls/ca.crt certs/server.crt
subject=CN = www.harbor.example
issuer=CN = Harbor Lab CA
certs/server.crt: OK
$ sudo ./netlab.sh restart radius
ann$ plug-in
I have the address 10.1.20.147/24
ann$ grep "atch\|verif\|FAIL\|SUCC" ann.log
TLS: Domain match 'radius.harbor.internal' not found
eth0: CTRL-EVENT-EAP-TLS-CERT-ERROR reason=10 depth=0 subject='/CN=www.harbor.example' err='Domain mis …
OpenSSL: openssl_handshake - SSL_connect error:0A000086:SSL routines::certificate verify failed
eth0: CTRL-EVENT-EAP-FAILURE EAP authentication failed
```

Refused as well, and for another reason: the name. If somebody has left out `domain_match`, whoever steals the key of *any* web server in the house, together with its certificate, can play the login server. And with only the first test, you would have believed that all is well.

(Do these tests on a second login server with a test switch, or late in the evening. With a wrong certificate on the real one, everybody who plugs in at this moment gets no network.)

And now a laptop on which somebody has "made it work" by switching the check off:

```text
ann$ sed -i "s/^  ca_cert/  #ca_cert/; s/^  domain_match/  #domain_match/" ann.conf; grep "ca_cert\|domain" ann.conf
  #ca_cert="/run/netlab/tls/ca.crt"
  #domain_match="radius.harbor.internal"
ann$ plug-in
I have the address 10.1.10.147/24
ann$ grep "verif\|FAIL\|SUCC" ann.log
eth0: CTRL-EVENT-EAP-SUCCESS EAP authentication completed successfully
```

It logs in, to a server that could be anybody's. **From the outside, both laptops look the same on every normal day.** This is why you have to test it. Put everything back as it was:

```text
radius$ cp certs.good/server.* certs/
ann$ mv ann.good ann.conf
$ sudo ./netlab.sh restart radius
ann$ plug-in
I have the address 10.1.10.147/24
ann$ grep "verif\|FAIL\|SUCC" ann.log
eth0: CTRL-EVENT-EAP-SUCCESS EAP authentication completed successfully
```

How you prevent it: don't let people type these settings in themselves. Give out a profile (from the management of the devices, or as a file for phones) that has the authority and the name in it. Newer Android versions [no longer offer the choice "do not validate"](https://www.xda-developers.com/android-11-break-enterprise-wifi-connection/) at all.

And when a user asks "It shows me a certificate, shall I accept it?", the answer is never "just click yes". Either the profile is missing, or it is not your network.

### Step 8: The same server for the air

The access point has no list of passwords. In its settings stands the address of the login server and a secret:

```text
ap$ tail -n 10 ap.conf
ieee8021x=1
own_ip_addr=10.1.99.3
nas_identifier=ap
auth_server_addr=10.1.99.5
auth_server_port=1812
auth_server_shared_secret=two-old-anchors
# The server names the network, as it does for the switch.
dynamic_vlan=2
vlan_tagged_interface=eth0
vlan_file=/run/netlab/login/ap.vlans
```

Bert's tablet comes in with Bert's name, and gets the network that belongs to him:

```text
tablet$ plug-in
I have the address 10.1.10.106/24
ap$ grep "VLAN\|EAP\|WPA" ../guard/staffwifi.log | tail -n 6
wlan0: STA 02:00:00:00:01:00 RADIUS: VLAN ID 10
wlan0: CTRL-EVENT-EAP-SUCCESS2 02:00:00:00:01:00
wlan0: STA 02:00:00:00:01:00 WPA: pairwise key handshake completed (RSN)
wlan0: STA 02:00:00:00:01:00 IEEE 802.1X: authenticated - EAP type: 25 (PEAP)
radius$ tail -n 1 ../guard/radius.log
Tue Dec 29 00:16:17 2026 : Auth: (8) Login OK: [bert] (from client ap port 1 cli 02-00-00-00-01-00)
```

One name for the Wi-Fi, one list, and one place where you take somebody out. Compare this with the one password for all:

| | One password for all | A login for each |
| --- | --- | --- |
| Somebody leaves | a new password, on every device in the house | delete one line |
| Who was it? | "a phone" | Bert's tablet, at 14:28, at this access point |
| Staff and guests | two names in the air, two passwords | the login decides |
| Without a server | works | does not work |
| For whom | a home, a small shop | from about the size at which you no longer know everybody who has the password |

**Bert leaves the company.** So you take his two lines out of the list:

```text
radius$ sed -i "/^bert/,+1d" radius/people; grep -c "^bert" radius/people
0
$ sudo ./netlab.sh restart radius
bert$ curl -s http://10.1.10.80/
<h1>For staff only</h1>
```

He is still in! The server was asked once, when the cable went in, and nobody asks it again. This surprises people every time. To really put somebody out, you have to close the socket too:

```text
access$ ip link set port2 down; sleep 1; ip link set port2 up; sleep 12; tail -n 5 ../guard/switchd.log
00:20:16 port2: open for 02:00:00:00:a1:02 in VLAN 10 (the server accepts 'bert')
00:20:27 port2: closed (the cable is out)
00:20:33 port2: 02:00:00:00:a1:02 does not log in. I ask for its hardware address
00:20:34 port2: the server refuses '02000000a102' (02:00:00:00:a1:02)
00:20:34 port2: open for 02:00:00:00:a1:02 in VLAN 20 (the network for strangers)
bert$ curl -s -m 3 http://10.1.10.80/ || echo "no answer"
no answer
```

Two things in this log deserve a second look. Bert's laptop "does not log in", although it has its settings: in our lab it speaks only when you type `plug-in`. A real laptop would try, and you would read `the server refuses 'bert'`. The end is the same. And Bert is not *out*, he is a guest now, like every other visitor. If you don't want that, write `guest-vlan = none`. Most companies want it.

**And his tablet?** It came in over the air with the same name, and nobody has asked about it since, either. The access point forgets everybody when it starts again:

```text
tablet$ curl -s -m 3 http://10.1.10.80/
<h1>For staff only</h1>
$ sudo ./netlab.sh restart staffwifi
tablet$ curl -s -m 3 http://10.1.10.80/ || echo "no answer"
no answer
```

So whoever leaves has to be put out everywhere: at each socket and at each access point. The log of the server tells you where the name has come in.

On a real network, the server can call the switch itself and say "ask this one again" (*Change of Authorization*), and it can give every login an end, after which the switch asks again. Set one of the two, and test it with an account of your own.

### Step 9: Open or shut?

The login server is switched off. What does the switch do now?

```text
$ sudo ./netlab.sh stop radius
ann$ plug-in
I have no address.
access$ tail -n 2 ../guard/switchd.log
00:12:02 port1: 02:00:00:00:a1:01 says it is 'ann'. I ask 10.1.99.5
00:12:12 port1: no answer from 10.1.99.5 to three questions. server-dead = none
```

It asks three times, and then it follows its rule. `none` means: nobody comes in. The other choice is a number:

```text
access$ sed -i "s/^server-dead.*/server-dead = 20/" switch.conf; grep server-dead switch.conf
server-dead = 20
$ sudo ./netlab.sh restart switchd
ann$ plug-in
I have the address 10.1.20.147/24
access$ tail -n 2 ../guard/switchd.log
00:12:46 port1: no answer from 10.1.99.5 to three questions. server-dead = 20
00:12:46 port1: open for 02:00:00:00:a1:01 in VLAN 20 (the login server is dead)
```

Neither is right for everybody. This is a decision that belongs to the company, not to you alone, and it should be written down **before** the day comes:

- **Shut:** a failure of the server is a failure of the whole house. But nobody gets in by making the server fail.
- **Open, into the staff network:** people can work. But whoever can disturb the server can get in, too.
- **Open, into a small network:** the internet and the most necessary things. Usually this is the best answer.

Whatever you choose: **two servers, in two places.** And those who are inside already stay inside. So don't restart the switches "to see if it helps" while the server is dead. After that, the others are out as well.

(Before you go on, start the server again and put the old rule back: `sudo ./netlab.sh start radius`, `server-dead = none` in `switch.conf`, `restart switchd`.)

### Step 10: Monday morning, nobody gets in

First the question that cuts the problem down: **who is affected?**

| Who can't get in | Where to look first |
| --- | --- |
| everybody, everywhere, the printers too | the login server: does it run, and can it be reached? |
| everybody who *logs in*, but the printers are fine | the **certificate** of the server. The server runs, the way is good and so is the secret, because it still answers for the printers. They never see a certificate |
| everybody on one switch or one access point | the secret between the two, the way to the server, the server's list of switches |
| one person, on every device | their name or password |
| one device, with every person | its settings, its certificate, its clock |
| one gets in, but nothing works | the VLAN that the server has sent, and whether this VLAN exists on this switch |

Then the last two lines in the log of the switch. They have only four forms:

| The switch says | What it means | Go on with |
| --- | --- | --- |
| `does not log in` | the device said nothing | the device: is its login switched on? |
| `no answer from …` | the server is dead, or can't be reached, **or does not like the switch** | the log of the server |
| `the server refuses` | everything on the way is good | the last line in the log of the server |
| `open … in VLAN …` | the login is good | compare the number with what you expected |

The second line has a trap. A server that gets a question with the wrong secret does not say "wrong secret". It says nothing at all, so that a stranger learns nothing. From the switch it looks exactly like a server that is off. Only the server's own log tells the two apart.

**One more tool, for this very morning.** `eapol_test` plays switch and laptop at the same time. It asks the server directly, without a socket and without a cable. You need the settings of a user, and the secret:

```text
access$ eapol_test -c ann.conf -a 10.1.99.5 -s seven-red-boats | tail -n 1
SUCCESS
access$ eapol_test -c ann.conf -a 10.1.99.5 -s seven-red-boat -t 4 | tail -n 1
FAILURE
access$ eapol_test -c typo.conf -a 10.1.99.5 -s seven-red-boats -t 4 | tail -n 1
FAILURE
```

The second attempt had a wrong secret, the third a wrong password. The tool only says "failure" to both. The server tells them apart:

```text
radius$ tail -n 1 ../guard/radius.log
Tue Dec 29 00:09:52 2026 : Info: Dropping packet without response because of error: Received packet from 10.1.99.2 with invalid Message-Authenticato …
radius$ tail -n 2 ../guard/radius.log
Tue Dec 29 00:09:55 2026 : Auth: (17)   Login incorrect (mschap: MS-CHAP2-Response is incorrect): [ann] (from client access port 0 cli 02-00-00-00-0 …
```

(`typo.conf` is a copy of Ann's settings with one wrong letter. You make it with `sed "s/green-harbour-lamp/green-harbour-lamb/" ann.conf > typo.conf`.)

**When the server's log speaks of certificates,** read two words. `Alert read` means: the *other side* has complained, so the laptop doesn't like the server. `Alert write`, or no "Alert" at all, means: the server doesn't like the device. And the reason that stands behind it is often not the whole truth:

| In the server's log | What can be behind it | How you tell |
| --- | --- | --- |
| `Alert read … certificate expired` | the server's certificate has run out. Or the laptop's clock is wrong, if it is only one | `openssl x509 -enddate` on the server, `date` on the laptop |
| `Alert read … unknown CA` | the certificate has signed itself, or it comes from another authority, or the server doesn't send the certificate in between. Or this one laptop doesn't know the authority | `openssl x509 -subject -issuer`, then `openssl verify` with the authority that the laptops have |
| `Alert read … internal error` | the **name** in the certificate is not the one that the laptop expects | only the laptop's log says it: `Domain match … not found` |
| `Login incorrect (eap_tls … OpenSSL says … certificate has expired)`, without `Alert read` | the certificate of the *device* has run out. (With `Alert read … certificate expired`, it is the device that says so, about the certificate of the *server*.) | `openssl x509 -enddate` on the device |

Nobody could guess the third one. This is why a look into the log of *one* laptop is worth the walk.

A login with `eapol_test`, as in the first lines of this step, belongs into your [monitoring](/networking/services/monitoring/): a test user that may do nothing, once a minute. Then you know before the users do.

**First aid.** When all are locked out and the cause is not clear after ten minutes: let the switches open the sockets into a small network, for a limited time, and write down when. Which setting does it depends on what the switch says:

- `no answer from …`: then `server-dead = 20` lets people in.
- `the server refuses …`, as with a bad certificate: here `server-dead` does nothing, because the server is alive and says no. What counts is `guest-vlan`, the network for the refused. Give this network, for today, a way to the most necessary things.

Not "switch off the login on all ports". You will not find all of them again.

### Step 11: Bring it in without a bad Monday

Nobody switches this on for a whole house in one evening. The order that works:

1. **Make a list.** Every device on every socket, from the switch's own tables ([VLANs](/networking/link/vlans-and-bonding/) shows how). You will find things that nobody knew.
2. **Ask, but let everybody in.** Switches have a mode in which they do the whole login, write it down, and open the socket anyway. Leave it like this for some weeks.
3. **Read the log.** Who would have been refused? For each one: a login, a certificate, or a line with its hardware address and the small network that goes with it.
4. **Then in earnest, floor by floor,** beginning with your own. Not on a Friday.
5. **Two dates into the calendar:** the end of the server's certificate, and the end of the authority that has signed it. The second one is ten years away and stops *everything*.

On a real switch, the lines of our small one have other names. This is how they look on many Cisco switches. Other makers have the same things under names of their own.

| In the lab | On the switch |
| --- | --- |
| the login on a socket | `authentication port-control auto` and `dot1x pae authenticator` |
| ask, but let everybody in | `authentication open` |
| ask for the hardware address | `mab` |
| `guest-vlan = 20`, for the silent | `authentication event no-response action authorize vlan 20` |
| `guest-vlan = 20`, for the refused | `authentication event fail action authorize vlan 20` |
| `server-dead = 20` | `authentication event server dead action authorize vlan 20` |
| `switchd.log`, `bridge fdb show` | `show authentication sessions interface gi1/0/5 details` |

**Protect the server's own way.** RADIUS is an old protocol. Most of what is in its packets is readable, as you have seen, and in 2024 researchers showed that a yes could be forged in some cases ([Blast-RADIUS](https://www.freeradius.org/security/)). Logins with EAP, like Ann's, were not affected. The question about a hardware address, as for our printer, is not EAP, and it was. The rules that follow: a long secret of its own for each switch, a management network that nobody else gets into (our VLAN 99), the setting `require_message_authenticator`, and for ways through foreign networks RADIUS inside TLS.

## Practise

### Six bad mornings

The lab knows six faults for this scene. It picks one and does not say which:

```bash
sudo ./netlab.sh break login
```

1. Let all of them plug in, with `sudo ./netlab.sh run ann plug-in` and the same for `bert`, `till`, `printer` and `visitor`. Who is affected? Say what this excludes.
2. Let one of those who have trouble plug in once more, and read the last two lines of the switch, `/run/netlab/guard/switchd.log`. Which of the four forms is it? (Don't be misled by the lines of `port5`. That is the visitor, and a stranger is refused on every good day, too.)
3. Only then read the log of the server, `/run/netlab/guard/radius.log`. Say what is wrong *before* you change anything.
4. Repair it. The files are in `/run/netlab/login`. After a change: `sudo ./netlab.sh restart radius` or `restart switchd`.
5. `sudo ./netlab.sh check login`. When all tests pass, it tells you what it was. Then break it again. (With a name, such as `break login expired-certificate`, you choose the fault, and the lab says at once what it has done.)

<details class="solution" markdown="1">
<summary>The six faults, how they look, and the repair</summary>

**The certificate of the server has run out.** This is the scene of 1 December. Ann and Bert are with the guests, and so is the till. The printer is fine, because it never sees a certificate:

```text
access$ tail -n 2 ../guard/switchd.log
00:10:37 port1: the server refuses 'ann' (02:00:00:00:a1:01)
00:10:37 port1: open for 02:00:00:00:a1:01 in VLAN 20 (the network for strangers)
radius$ tail -n 1 ../guard/radius.log
Tue Dec 29 00:10:36 2026 : Auth: (3) Login incorrect (eap_peap: (TLS) PEAP - Alert read:fatal:certificate expired): [ann] (from client access port 1 …
```

Read it twice: "Login incorrect", as if the password were wrong. The reason is in the brackets. `Alert read` means that the *laptop* has sent the alarm: "your certificate has expired". Its own log says the same. The repair is a new certificate from the same authority:

```text
radius$ openssl x509 -in certs/server.crt -noout -enddate
notAfter=Dec  1 00:00:00 2026 GMT
radius$ openssl x509 -req -in certs/server.csr -CA ../tls/ca.crt -CAkey ../tls/ca.key -days 365 \
    -extfile <(printf "subjectAltName=DNS:radius.harbor.internal\nextendedKeyUsage=serverAuth\n") \
    -out certs/server.crt
Certificate request self-signature ok
subject=CN = radius.harbor.internal
$ sudo ./netlab.sh restart radius
```

(You know `-copy_extensions copy` from [the page about certificates](/networking/services/certificates/). It works here too, because the request already has the name in it: `openssl req -in certs/server.csr -noout -text` shows it. If your request has none, the new certificate has none either, and many laptops and phones will refuse it. The one in the lab is not so strict, but `check login` notices it. `-extfile` with the name is the way out.)

The same authority and the same name, so no laptop has to be touched. The wrong repair is to tell all users to switch off the check. It helps at once, and from then on every laptop trusts every stranger.

**The secret is not the same on both sides.** Everybody on this switch is out, the printer too. The switch says "no answer", and the server is running:

```text
access$ tail -n 2 ../guard/switchd.log
00:12:05 port1: 02:00:00:00:a1:01 says it is 'ann'. I ask 10.1.99.5
00:12:14 port1: no answer from 10.1.99.5 to three questions. server-dead = none
radius$ tail -n 1 ../guard/radius.log
Tue Dec 29 00:12:11 2026 : Info: Dropping packet without response because of error: Received packet from 10.1.99.2 with invalid Message-Authenticato …
access$ grep ^secret switch.conf
secret      = seven-red-boat
radius$ grep -A 3 "client access" radius/radius.conf
client access {
  ipaddr = 10.1.99.2
  secret = seven-red-boats
}
```

One letter. Correct `switch.conf`, then `restart switchd`. The tablet was never affected, because the access point has a secret of its own. That was the hint that it is not the server.

**Ann is in the wrong network.** Her login is good and she has an address, but the staff page does not open:

```text
ann$ plug-in
I have the address 10.1.20.147/24
access$ tail -n 2 ../guard/switchd.log
00:09:58 port1: 02:00:00:00:a1:01 says it is 'ann'. I ask 10.1.99.5
00:09:59 port1: open for 02:00:00:00:a1:01 in VLAN 20 (the server accepts 'ann')
radius$ tail -n 1 ../guard/radius.log
radius$ grep -A 1 "^ann" radius/people
Tue Dec 29 00:09:59 2026 : Auth: (8) Login OK: [ann] (from client access port 1 cli 02-00-00-00-A1-01)
ann   Cleartext-Password := "green-harbour-lamp"
      Tunnel-Type = VLAN, Tunnel-Medium-Type = IEEE-802, Tunnel-Private-Group-Id = "20"
```

Look at the difference to a refusal. There, the switch says "the network for strangers". Here it says "the server accepts". So it is the list. Set the number back to `"10"` and restart `radius`. Ann then has to plug in again.

**The server is off.** All are out, on the cable and in the air. The switch says "no answer", as with the wrong secret. But the log of the server ends with `Signalled to terminate` and `Exiting normally`: somebody has stopped it. After a crash or a power cut there would be no such line. And `ss -lnup` on `radius` shows nobody on port 1812. `sudo ./netlab.sh start radius`.

**The printer has a new network card.** Only the printer is affected:

```text
access$ tail -n 3 ../guard/switchd.log
00:10:17 port4: 02:00:00:00:a1:44 does not log in. I ask for its hardware address
00:10:18 port4: the server refuses '02000000a144' (02:00:00:00:a1:44)
00:10:18 port4: open for 02:00:00:00:a1:44 in VLAN 20 (the network for strangers)
printer$ plug-in
I have the address 10.1.20.112/24
```

The repair shop has changed its board. The address in the list ends with `a104`, the one on the wire with `a144`. Change it in `radius/people` and restart `radius`. Then pull the printer's cable out and in, because the switch does not ask again by itself. This is the everyday work that comes with hardware addresses. Before you type in the new one, ask somebody to look: is it really the printer?

**The certificate of the till has run out.** Only the till is affected, and it stands in the network of the guests:

```text
radius$ tail -n 2 ../guard/radius.log
Tue Dec 29 00:12:07 2026 : Auth: (5) Login incorrect (eap_tls: (TLS) OpenSSL says error 10 : certificate has expired): [till] (from client access po …
till$ openssl x509 -in certs/till.crt -noout -enddate
notAfter=Dec  1 00:00:00 2026 GMT
till$ openssl x509 -req -in certs/till.csr -CA ../tls/ca.crt -CAkey ../tls/ca.key -days 365 \
    -extfile <(echo extendedKeyUsage=clientAuth) -out certs/till.crt
Certificate request self-signature ok
subject=CN = till
```

Compare the reason with the first fault. There, the laptop complained about the server (`Alert read`). Here, the server complains about the till. In a real shop, the till would now need a new certificate, and it has no network to fetch it. So renew long before the end, and let the network for strangers reach the one server that hands out certificates.

</details>

### Three more

<details class="check">
<summary>On Monday one laptop can't get into the Wi-Fi. It lay in a drawer for eight months. All others work. The server's log says that the laptop broke off with "unknown CA". What happened, and what do you do?</summary>
<p>All others work, so the server's certificate is fine. It is this laptop that does not know the authority. Since the spring, the company has a new one. All other laptops got it over the network, while this one was asleep. It can't fetch the profile, because it needs the network for that. So put it on a cable in a network that lets it reach the management, or give it the profile by hand. Don't switch the check off. And learn from it: after a change of the authority, give out the new one months before the server uses it.</p>
</details>

<details class="check">
<summary>A department has put a small switch under the desk, because there were too few sockets. Since the login was switched on, always only one of the four computers works, and it is not always the same one. Why?</summary>
<p>The switch in the wall opens the socket for one hardware address. The first of the four that logs in wins, and the frames of the others are thrown away. Good switches can log in several devices on one socket, each for itself. But the small switch in between sometimes swallows the EAPOL frames, because they are sent to an address that normal switches don't pass on. The clean repair is more sockets.</p>
</details>

<details class="check">
<summary>The log of the server shows 400 refused logins with the name of the boss, from 2 a.m. on, at one access point, always from the same hardware address. The boss is asleep. Attack?</summary>
<p>First look at the address, and at what changed. Perhaps it belongs to the boss's old tablet, which lies in a drawer of the office, and the password was changed yesterday. Then it is a device that tries the old password again and again and does not give up. This is by far the most frequent case, and it has a nasty effect: many systems block an account after a few wrong passwords (a protection against guessing), so the boss can't work in the morning. If the address is unknown, or the names change from line to line, then somebody is trying. Then find out where the access point hangs, and who was near it. In both cases, a certificate instead of a password ends it.</p>
</details>

## Check yourself

<details class="check">
<summary>The lamp on the socket is on, the laptop has given itself a correct address by hand, and it can't even reach its neighbour. Which cause did this page add to your list?</summary>
<p>The socket waits for a login. The switch throws away everything except EAPOL. You see it on the switch: the socket is in no VLAN, or it says "unauthorized". On the cable, <code>tcpdump</code> shows that the switch asks "who are you?" (EAP packets with the type 0x888e).</p>
</details>

<details class="check">
<summary>The switch says "no answer from the server". Name three causes, and how you tell them apart.</summary>
<p>The server's program is off: nobody listens on port 1812, and its log is silent. The way is closed, by a firewall or a wrong route: the log is silent too, but the program runs, and <code>tcpdump</code> on the server shows no packet. The secret is wrong, or the server does not know this switch: the packet arrives, and the server's log says why it threw it away.</p>
</details>

<details class="check">
<summary>Why is the printer in a network of its own, although it has "logged in"?</summary>
<p>Because it has not. The server only knows its hardware address, and anybody can copy that. So the right that hangs on it has to be so small that a copy is worth nothing.</p>
</details>

<details class="check">
<summary>You delete an account at 10:00, and at 11:00 the person is still in the network. Is something broken?</summary>
<p>No. The server is asked when a device comes in, and not again. You have to close the socket or the connection to the access point, by hand, by a message from the server to the switch, or by a time limit for each login.</p>
</details>

<details class="check">
<summary>A colleague wants to end the trouble with the certificates: "We just tell everybody to choose <em>don't check</em>." Explain in two sentences what they are giving away.</summary>
<p>The check is the only thing that keeps a laptop from proving its password to an access point that only has the same name as yours. Without it, somebody in the car park can collect these proofs and work on them at home, and nobody in the office sees anything of it.</p>
</details>
