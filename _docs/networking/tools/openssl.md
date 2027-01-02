---
title: "openssl: Look Inside the Lock"
description: When the padlock is the problem, look at what the server really shows. Learn to read a certificate in one line, to find the three usual mistakes, and to warn yourself before one expires.
kind: tool
tool: openssl
level: Intermediate
time: 30 min
prereqs:
  - /networking/services/tls/
  - /networking/tools/curl/
next:
  - /networking/tools/tcpdump/
  - /networking/design/attacks-and-defences/
---

## What it is for

Monday, nine o'clock. "Your connection is not private." Nobody has changed anything since Friday. The browser shows a red page and lets you guess.

There are only a few possible reasons: the certificate has expired, it was made for another name, the server does not send all of it, or your machine does not know the authority behind it. Each has another cure, and another person who has to do it. To tell them apart, you need to see **what the server really shows**, without a browser in between.

`openssl` is a large toolbox for everything about encryption. For networks you need two of its tools. `s_client` opens a TLS connection and tells you everything that happens in it. `x509` reads certificates. Put together, they answer the question above in one line.

## Your first run

{% capture out %}

```text
laptop$ openssl s_client -connect web.harbor.example:443 -servername web.harbor.example </dev/null
CONNECTED(00000003)
depth=1 CN = [[Harbor Lab CA]]
verify return:1
depth=0 CN = www.harbor.example
verify return:1
---
[[Certificate chain]]
 0 s:CN = www.harbor.example
   i:CN = Harbor Lab CA
   a:PKEY: rsaEncryption, 2048 (bit); sigalg: RSA-SHA256
   v:NotBefore: Dec 22 23:55:05 2026 GMT; [[NotAfter: Mar 22 23:55:05 2027 GMT]]
---
Server certificate
-----BEGIN CERTIFICATE-----
MIIDSjCCAjKgAwIBAgIUZu5wTbbMjc9TocoeoOz8CwPm/1QwDQYJKoZIhvcNAQEL
  (more lines like this one)
-----END CERTIFICATE-----
---
New, [[TLSv1.3]], Cipher is TLS_AES_256_GCM_SHA384
Verify return code: [[0 (ok)]]
---
DONE
```

{% endcapture %}
{% capture notes %}

1. The authority that has signed. `depth=1` is one step above the server, and `depth=0` is the server itself.
2. **What the server has sent.** `s` is the owner (*subject*), `i` is who has signed it (*issuer*). Here it is a single certificate. On the internet you usually see two or three, each signed by the next one.
3. The day on which everything will stop. It is always in GMT.
4. The version that both have agreed on. 1.2 and 1.3 are fine. Everything older is not.
5. **The verdict.** 0 is good. Any other number comes with the reason in brackets.
{% endcapture %}
{% include anatomy.html out=out notes=notes %}

(About fifteen lines are left out above. One of them sounds frightening and isn't: `Secure Renegotiation IS NOT supported`. TLS 1.3 has simply given up renegotiation.)

Two parts of the command are easy to forget:

- **`-servername`** says which name you want. One server often has many sites with many certificates. With a name behind `-connect`, openssl sends this name by itself. With an *address* there it can't, and you may be shown the wrong certificate and go looking for a fault that does not exist. So make it a habit.
- **`</dev/null`** means: I have nothing to say. Without it, `s_client` waits for you to type something, and seems to hang.

And one thing you need only for a private authority: `-CAfile ca.crt`, with the certificate of the authority. The lab has already told its machines about its own one (it is in `/run/netlab/tls/ca.crt`). For public web sites you never need it.

If the page is too long for you, `-brief` gives you nine lines:

```text
laptop$ openssl s_client -brief -connect web.harbor.example:443 -servername web.harbor.example </dev/null
CONNECTION ESTABLISHED
Protocol version: TLSv1.3
Ciphersuite: TLS_AES_256_GCM_SHA384
Peer certificate: CN = www.harbor.example
Hash used: SHA256
Signature type: RSA-PSS
Verification: OK
Server Temp Key: X25519, 253 bits
DONE
```

## What happens underneath

Before a single byte of the page is sent, the two sides agree on a key, and the server proves who it is. Watch one that works, and one that breaks off.

{% include viz.html type="message-ladder" group="tls" title="What s_client shows you" %}

1. Play the first conversation. The certificate comes from the server, in the third message. This is the one that `s_client` prints.
2. Choose the one that fails. Who says no, the server or the client? That is important: **the server is content, and it is the client that hangs up.** It says why, in one short message. But a web server does not write this into its log unless you ask for it (in nginx with the word `info`, as on the [TLS page](/networking/services/tls/)). So don't wait for a hint there.
3. In which message does the client say the name that it wants? This is what `-servername` sets.

## Level by level

### Level 1: The one-line check

This is the line to remember. It gets the certificate and prints only what matters:

```text
laptop$ openssl s_client -connect web.harbor.example:443 -servername web.harbor.example </dev/null 2>/dev/null | openssl x509 -noout -subject -issuer -dates -ext subjectAltName
subject=CN = www.harbor.example
issuer=CN = Harbor Lab CA
notBefore=Dec 22 23:55:05 2026 GMT
notAfter=Mar 22 23:55:05 2027 GMT
X509v3 Subject Alternative Name:
    DNS:www.harbor.example, DNS:harbor.example, DNS:web.harbor.example
```

Read it with three questions:

1. **Until when?** `notAfter`.
2. **For whom?** The name that you typed must be in the list `Subject Alternative Name`. The name in `subject` does not count: browsers have ignored it for years.
3. **From whom?** `issuer`. Is it the authority that you expect? If you see the name of your own company's filter there, somebody in between is opening the encryption.

### Level 2: The three usual mistakes

**It has expired.** Run `netlab.sh break expired-cert` in the lab:

```text
laptop$ openssl s_client -connect web.harbor.example:443 -servername web.harbor.example </dev/null 2>/dev/null | openssl x509 -noout -dates
notBefore=Jan  1 00:00:00 2026 GMT
notAfter=Apr  1 00:00:00 2026 GMT
```

Clear. But often somebody says: "I have renewed it last week!" Then the new file is on the disk, and the server is still showing the old one, because it reads the file only when it starts. **Look at what the server shows, not at the file.** The cure is to reload the service.

**It is for another name.** The certificate is good, and your name is not in the list. Typical cases: `harbor.example` is in it and `www.harbor.example` is not. Or there is a star. `*.harbor.example` fits `www.harbor.example`, but neither `harbor.example` nor `a.b.harbor.example`. Be careful: `s_client` does not look at the name unless you tell it to.

```text
laptop$ openssl s_client -connect web.harbor.example:443 -servername shop.harbor.example </dev/null 2>&1 | grep "Verify return\|verify error"
Verify return code: 0 (ok)
laptop$ openssl s_client -connect web.harbor.example:443 -verify_hostname shop.harbor.example </dev/null 2>&1 | grep "Verify return\|verify error"
verify error:num=62:hostname mismatch
Verify return code: 62 (hostname mismatch)
```

The first says that all is well, although `shop.harbor.example` is not in the list. The second gives the browser's opinion.

**Something is missing in the middle.** Run `netlab.sh break half-chain`. Most authorities do not sign with their main certificate. They sign with an intermediate one, which is signed by the main one. The server has to send both, its own and the intermediate one. If it sends only its own, you get this:

```text
verify error:num=20:unable to get local issuer certificate
verify error:num=21:unable to verify the first certificate
```

This one is mean, because it does not fail everywhere. Many browsers have seen the missing piece on another site and fill it in from memory, or they fetch it. An iPhone fetches it too. Apps on Android and command line tools on Linux don't. **"It works in my browser and not in the app"** is nearly always this. Count the certificates in the chain with `-showcerts`. If there is only number 0, look at its `i:` line, the issuer. If that is an intermediate authority, its certificate is missing. (In the healthy lab there is only number 0 as well, and that is right: the lab's authority signs without anybody in between.)

You also get the same message with a private authority that this machine does not know. Then `-CAfile` is the cure for the test, and [telling the machine about the authority](/networking/services/tls/) is the cure for good.

The lab can cause both: `break expired-cert` and `break half-chain`. The [TLS page](/networking/services/tls/) repairs both, with every command: a new certificate, the right file, the reload, and the proof. And on [Certificates in practice](/networking/services/certificates/) you make a key, a request and a small authority of your own, with this same tool.

### Level 3: Not only for the web

Many protocols begin without encryption and switch it on later. `s_client` can speak the first few words for you:

```text
openssl s_client -starttls smtp -connect mail.harbor.example:25
openssl s_client -starttls imap -connect mail.harbor.example:143
openssl s_client -starttls postgres -connect db.harbor.example:5432
```

Mail servers have certificates too, and nobody looks at them in a browser. They are the ones that expire unnoticed.

If you point `s_client` at a port that does not speak TLS, you get a message that misleads everybody once:

```text
laptop$ openssl s_client -connect web.harbor.example:80 </dev/null
error:0A00010B:SSL routines:ssl3_get_record:wrong version number
```

It has nothing to do with versions. The server has answered in plain text, and openssl tried to read a version number in it. Wrong port, or STARTTLS is missing. (Some versions from 3.2 to 3.6 say `packet length too long` here. It is the same fault.)

### Level 4: Warn yourself in time

`-checkend` answers one question, for scripts: will this certificate still be good in so many seconds? 2,592,000 seconds are thirty days.

```text
laptop$ openssl s_client -connect web.harbor.example:443 -servername web.harbor.example </dev/null 2>/dev/null | openssl x509 -noout -checkend 2592000
Certificate will not expire
```

The exit code is 0 for "still good" and 1 for "no longer". But the date is only one of the four things that can be wrong. A good alarm asks the same questions as a browser, and then the date:

```bash
#!/bin/bash
# alarm.sh: says nothing as long as all is well
for site in www.harbor.example mail.harbor.example:465; do
  case $site in *:*) at=$site ;; *) at=$site:443 ;; esac
  name=${site%%:*}
  answer=$(timeout 10 openssl s_client -connect "$at" -servername "$name" \
    -verify_hostname "$name" -verify_return_error </dev/null 2>&1) || {
    why=$(echo "$answer" | grep -m 1 'verify error\|errno\|error')
    echo "$site: ${why:-no answer within 10 seconds}"; continue; }
  echo "$answer" | openssl x509 -noout -checkend 1209600 >/dev/null ||
    echo "$site: less than 14 days left"
done
```

`-verify_return_error` is the important word. With it, openssl stops at the first "no" with an exit code of its own, instead of only mentioning it. And `timeout 10` is as important. Without it, one server that takes the connection and then says nothing would hold up the whole alarm. It would print nothing, and nothing means "all is well". Try the alarm before you trust it, once for every kind of trouble:

```text
$ sudo ./netlab.sh break half-chain
laptop$ bash alarm.sh
www.harbor.example: verify error:num=20:unable to get local issuer certificate
$ sudo ./netlab.sh fix
$ sudo ./netlab.sh break expired-cert
laptop$ bash alarm.sh
www.harbor.example: verify error:num=10:certificate has expired
```

(A second line about `mail…:465` appears every time: `Connection refused`. Nobody in the lab listens on this port. Put a server of your own in its place.) Two kinds of trouble are left, and you can make them without breaking anything. Ask for a name that isn't in the certificate: in the list, write `api.harbor.example` in place of `www.harbor.example`. And let the days run out sooner, with `-checkend 9000000`, which is 104 days. How to let it run every night, and how the answer reaches a person, is on the page about [watching a network](/networking/services/monitoring/).

Certificates live [for a shorter and shorter time](/networking/design/where-networking-stands/). Renewing them by hand will soon no longer be possible, and renewing them automatically works so well that nobody notices when it stops. That is why you need the alarm **as well**.

### Level 5: Speak through the tunnel

Without `</dev/null` the connection stays open, and what you type goes to the server, encrypted. This is [nc](/networking/tools/netcat/) for TLS:

```text
laptop$ printf 'HEAD / HTTP/1.0\r\nHost: web.harbor.example\r\n\r\n' |
  openssl s_client -quiet -connect web.harbor.example:443 -servername web.harbor.example
depth=1 CN = Harbor Lab CA
verify return:1
depth=0 CN = www.harbor.example
verify return:1
HTTP/1.1 200 OK
Server: nginx/1.24.0 (Ubuntu)
  (more lines like this one)
```

`-quiet` leaves out the long report about the certificate. Only the four short lines at the top stay, and `2>/dev/null` removes them too. And it does not hang up when your text is finished. So you can test a mail server or a database that only speaks TLS by hand.

### Level 6: One version at a time

A server and your openssl always agree on the *best* version that both can speak. So a normal test never shows you that an old one is still open, too. For that, insist on one version after the other. In the lab, `sudo ./netlab.sh extra oldtls` gives you a server that has been forgotten for some years:

```text
laptop$ for v in tls1 tls1_1 tls1_2 tls1_3; do openssl s_client -connect www.harbor.example:443 -servername www.harbor.example -$v -cipher DEFAULT@SECLEVEL=0 < /dev/null > /dev/null 2>&1 && echo "$v yes" || echo "$v no"; done
tls1 yes
tls1_1 yes
tls1_2 yes
tls1_3 yes
```

Four times yes. The two old ones, 1.0 and 1.1, shouldn't be there any more. [The page about TLS](/networking/services/tls/#the-old-versions-that-are-still-open) shows how to find out who still needs them, and how to close them.

The part `-cipher DEFAULT@SECLEVEL=0` is easily forgotten, and without it the test is worth nothing. Today's openssl refuses to speak an old version *itself*. Look at the message:

```text
laptop$ openssl s_client -connect www.harbor.example:443 -servername www.harbor.example -tls1 < /dev/null 2>&1 | grep error
40B73E8A037D0000:error:0A0000BF:SSL routines:tls_setup_handshake:no protocols available:../ssl/statem/statem_lib.c:104:
```

`no protocols available`: this is your own machine speaking. It has called the server and hung up again, without asking anything. Whoever only counts the errors writes down "the server says no", and that is wrong. `SECLEVEL=0` tells openssl to be less strict for this one test. If the *server* refuses, it says `alert protocol version`.

### Level 7: When the server wants to see *your* certificate

Some servers ask the visitor for a certificate: the one for the machines of the backup, or the door to the company's inner pages. What does such a server want? It says so itself, in the middle of the long output:

```text
laptop$ openssl s_client -connect www.harbor.example:8443 -servername www.harbor.example < /dev/null 2> /dev/null | grep -A 2 "Acceptable client"
Acceptable client certificate CA names
CN = Harbor Visitors CA
Requested Signature Algorithms: ECDSA+SHA256:ECDSA+SHA384:ECDSA+SHA512:Ed25519:Ed448:RSA-PSS+SHA256:RS …
laptop$ openssl s_client -connect www.harbor.example:443 -servername www.harbor.example < /dev/null 2> /dev/null | grep "client certificate CA"
No client certificate CA names sent
```

(The lesson about [certificates](/networking/services/certificates/#step-7-when-the-server-asks-for-your-certificate) builds this server on port 8443.) On port 8443, it wants a certificate that was signed by the *Harbor Visitors CA*. On port 443, it doesn't ask. This is the first thing to look at when a program says `certificate required`: **does it ask at all, and for one from whom?**

Then show yours, with `-cert` and `-key`. The two files come from that lesson, so first do `cd /run/netlab/tls`. (In another folder you see nothing at all. The error message goes to `/dev/null`.)

```text
laptop$ (printf "GET / HTTP/1.0\r\n\r\n"; sleep 1) | openssl s_client -quiet -connect www.harbor.example:8443 -servername www.harbor.example -cert backup.crt -key backup.key 2> /dev/null | tail -n 1
Hello, CN=backup
laptop$ (printf "GET / HTTP/1.0\r\n\r\n"; sleep 1) | openssl s_client -quiet -connect www.harbor.example:8443 -servername www.harbor.example 2> /dev/null | grep title
<head><title>400 No required SSL certificate was sent</title></head>
```

With it, the server greets the visitor by name. Without it, there is an encrypted connection, but in it stands only `400 No required SSL certificate was sent`. And if you have both files and it still doesn't work, ask your own openssl first whether this certificate may be used for such a purpose at all:

```text
laptop$ openssl verify -purpose sslclient -CAfile visitors.crt backup.crt
backup.crt: OK
```

### Level 8: The Mac has two of them

Apple's `/usr/bin/openssl` is really **LibreSSL**, a relative with fewer options. `openssl version` tells you which one you have. The one-line check from Level 1 works with both, except for `-ext`. There, write `-text` instead, and look for *Alternative Name*. The test of the old versions from Level 6 does not work with Apple's: it doesn't know `SECLEVEL`, and the loop says four times "no" without having asked anybody. If an option is unknown, install the other one with `brew install openssl`, and open a new terminal. Does `openssl version` still say LibreSSL? Then call it by its full path: `$(brew --prefix openssl)/bin/openssl`.

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| `Verify return code: 0 (ok)` | The certificate is trusted, **if one has come**. The line is the same when there was none | Is there a `no peer certificate available` further up? If not: does the **name** fit as well? `s_client` does not check that by itself. Add `-verify_hostname NAME` |
| `10 (certificate has expired)` | The date has passed | Renew. Or reload the service, if that has been done |
| `18 (self-signed certificate)` | Nobody has signed it, only the server itself | Fine for a test. Otherwise a device with its factory certificate |
| `19 (self-signed certificate in certificate chain)` | An authority that this machine does not know | A private authority, or a filter in between |
| `20`, `21` | A piece of the chain is missing, or the authority is unknown | `-showcerts`: is there more than number 0? |
| `no peer certificate available` | It never came to that, and the `0 (ok)` at the end means nothing | Is it a TLS port? Read the line with `error:` |
| `wrong version number`, `packet length too long` | The other side does not speak TLS here | Port, or `-starttls` |
| `alert handshake failure` | They have no cipher in common. Or, with TLS 1.2, the server wants a certificate from **you** | Very old or very strict server: `-cipher DEFAULT@SECLEVEL=0`, for the test only. Otherwise `-cert` and `-key` |
| `unsupported protocol` | A very old server has answered with a version that **your own** openssl refuses | `-cipher DEFAULT@SECLEVEL=0`, for the test only |
| `alert protocol version` | The **server** refuses this version | Good, if it was an old one that you tried on purpose |
| `no protocols available` | **Your own** openssl refuses, and has asked nothing | `-cipher DEFAULT@SECLEVEL=0`, for the test only |
| `unrecognized name` | The server does not know this name | `-servername` |
| `alert certificate required` | The server wants a certificate from **you** | `-cert` and `-key` |
| It hangs after `CONNECTED` | The port is open, and the answer does not come | A filter for encrypted traffic, or [large packets get lost](/networking/ip/the-ip-packet/) |

## What people get wrong

- **"The code is 0, so the site is fine."** `s_client` checks who has signed, not whether the name is right. You have to compare that yourself.
- **"The file on the server is valid until June."** And what does the server show? They are two different things until the service has been reloaded.
- **"The clock can't be the reason."** If a machine believes it is 1970, or 2031, no certificate in the world is valid. After a dead battery, check `date` first.
- **"A valid certificate means that the site is honest."** It means that you are really talking to the owner of this name. The owner may still be a crook.

## Practise

<details class="check">
<summary>Let the lab choose: <code>sudo ./netlab.sh break $(shuf -n 1 -e expired-cert half-chain) &gt; /dev/null</code>. Look at <code>www.harbor.example:443</code> from the laptop. What is wrong, and who has to do what?</summary>
<p>Code 10, and a <code>NotAfter</code> in the past: the certificate has expired. The owner of the server has to renew it, and then reload the web server. Code 20 or 21, and an <code>i:</code> line with an authority whose certificate isn't sent: the owner has to install the full chain. In both cases it is the server, and nothing on your laptop has to change. <code>bash alarm.sh</code> before and after <code>sudo ./netlab.sh fix</code> proves it.</p>
</details>

<details class="check">
<summary>In <a href="/networking/foundations/the-lab/">the lab</a>, run the one-line check for <code>192.0.2.80:443</code> without <code>-servername</code>. Do you get the same certificate? What would happen with a server that has fifty sites?</summary>
<p>In the lab yes, because there is only one. With fifty sites, the server does not know which one you want and shows its default one. You would think that the certificate is for the wrong name.</p>
</details>

<details class="check">
<summary>Check a public site of your choice: until when, for which names, from whom? How many certificates does it send?</summary>
<p>Most have less than 90 days left, a list of several names, and two or three certificates in the chain. The last one, the root, is usually not sent. Your machine must have it already, otherwise it would be worth nothing.</p>
</details>

<details class="check">
<summary>Try <code>expired.badssl.com</code>, <code>wrong.host.badssl.com</code> and <code>incomplete-chain.badssl.com</code>. These sites are broken on purpose. Which code do you get for each of them?</summary>
<p>10 for the first. 0 for the second, unless you add <code>-verify_hostname</code>: the certificate is valid, only not for this name. 20 or 21 for the third.</p>
</details>

## Check yourself

<details class="check">
<summary>You test a server with <code>openssl s_client -tls1 ...</code> and get an error. A colleague writes into the report: "TLS 1.0 is closed." What do you want to know before you sign?</summary>
<p>The exact words. <code>alert protocol version</code> comes from the server: it is closed. <code>no protocols available</code> comes from your own openssl. It hasn't asked anybody. Repeat it with <code>-cipher DEFAULT@SECLEVEL=0</code>.</p>
</details>

<details class="check">
<summary>A phone app cannot connect, and every browser can. Name the first thing that you check.</summary>
<p>Whether the server sends the intermediate certificate. Browsers often fill the gap from memory, and apps on Android don't. <code>openssl s_client -showcerts</code> shows what is really sent.</p>
</details>

<details class="check">
<summary>The certificate is for <code>*.harbor.example</code>. Which of these does it fit: <code>www.harbor.example</code>, <code>harbor.example</code>, <code>eu.api.harbor.example</code>?</summary>
<p>Only the first. The star stands for exactly one part of the name, and not for none and not for two.</p>
</details>

<details class="check">
<summary>In a hotel, the <code>issuer</code> of your bank's certificate is "Hotel Guest Network". What is happening?</summary>
<p>Somebody between you and the bank ends the encryption and starts a new one, with a certificate that they have made themselves. Your machine warns you because it does not know this authority. Do not click it away. Do your banking elsewhere.</p>
</details>
