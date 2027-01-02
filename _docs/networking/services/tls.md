---
title: "TLS and certificates"
description: How two strangers agree on a secret while everyone listens, how a certificate proves a name, and what each browser warning really says.
level: Intermediate
time: 70 min
prereqs:
  - /networking/transport/tcp-connections/
  - /networking/services/dns/
next:
  - /networking/services/certificates/
  - /networking/services/http/
  - /networking/tools/openssl/
---

## The problem

You are sitting in a café and log in to your bank. Your password goes over a wireless network that somebody else runs, then through ten routers whose owners you do not know. Each of them could read along, change something, or simply claim: "I am your bank."

You have never met the bank. You cannot agree on a password beforehand, because everything you say would be heard too. **How can two strangers talk in secret when everyone hears every word from the first one on?**

## Building the idea

### Step 1: Agree on a secret in public

There are calculations that are easy in one direction and hopeless in the other. Multiplying a number by itself many times, and keeping only the remainder of a division, is one of them.

- You choose a secret number and send the *result* of the calculation. Call it your **half**.
- The bank does the same.
- You combine the bank's half with your secret. The bank combines your half with its secret. Both arrive at **the same number**.

Try it with small numbers. The rule that everybody knows: multiply 5 by itself, and keep the remainder after dividing by 23.

| | You | The bank |
| --- | --- | --- |
| Secret, told to nobody | 6 | 15 |
| Half, sent in public | 5⁶ = 15,625, remainder **8** | 5¹⁵, remainder **19** |
| The other's half with my own secret | 19⁶, remainder **2** | 8¹⁵, remainder **2** |

Both have a 2, and the 2 was never sent. It works because both have multiplied 5 by itself 6 × 15 = 90 times in the end, only in a different order.

A listener has heard 8 and 19, and cannot do anything with them. For that they would need one of the secrets. With 23 you can find it by trying. With numbers of 600 digits, or the curves that are used today, all computers on earth together would not finish. This is called a **key exchange**, or Diffie-Hellman after two of its inventors.

From this number, both sides derive keys, and encrypt everything from then on. A fresh number is made for every connection. Someone who records the traffic today and steals the bank's key next year still cannot read it. This property is called **forward secrecy**.

### Step 2: But with whom?

You now have a secret with *somebody*. If the owner of the café sits in between, you have agreed on a secret with them, and they with the bank. They read everything, and neither of you notices. This is a **man in the middle**.

So the key exchange is worth nothing on its own. The other side must also prove who it is.

### Step 3: A signature

A **key pair** consists of two parts that belong together. With the **private key** you can sign a text. With the **public key** anyone can check the signature, but nobody can sign. The private key never leaves its owner.

If you know the bank's public key, the rest is easy. The bank signs the two halves of this very connection. The café owner cannot do that.

But how do you get the bank's public key, for certain, without having met?

### Step 4: Somebody vouches for it

A **certificate** is a small file that says: "the public key ... belongs to the name `www.harbor.example`, until 22 March." It is signed by a **certificate authority** (CA). The CA has checked that whoever asked for it controls the name, usually by making them put a certain file on the web site or a certain record in DNS.

Your system has a list of a hundred or so CAs that it trusts. If one of these has signed, you believe the certificate.

The key of a CA is worth more than any other key, so it is not used for daily work. The key of the **root** certificate lies in a safe. It has signed only a few certificates, those of the CA's **intermediates**, and an intermediate signs the certificates of web sites. So there is a **chain**: site, intermediate, root. The server must send all of it except the root. You have the root already.

### Step 5: Four questions

Your browser now asks:

1. **Is it for this name?** The name you typed must stand in the certificate.
2. **Is it still valid?** Every certificate has a start and an end date.
3. **Does the chain lead to someone I trust?**
4. **Does the server own the key?** Its signature over this connection has to be right. A certificate is public, and anyone can copy it. The private key is what counts.

One "no", and there is no connection. Nearly every browser warning is one of these four answers. If you know them, you know where to look.

### Step 6: One round trip

In TLS 1.3 all this fits into a single round trip. The browser sends its half straight away in the first message (**ClientHello**), together with the name it wants. The server replies with its half, and everything after that is already encrypted: the certificate, the signature, and "finished". The browser checks, and sends the first question.

The name stands in the first message in readable form. This is called **SNI** (server name indication), and it is necessary because one address may serve a thousand web sites with a thousand certificates. It also means that somebody listening sees *which* site you visit, though not what you do there. A newer extension, **Encrypted Client Hello** (ECH), hides it, but in 2026 many sites do not offer it yet.

## What people get wrong

- **"The padlock means that the site is honest."** It means that you are talking to the owner of this name. Fraudsters have names and certificates too.
- **"SSL and TLS are two different things."** SSL is the old name. The versions called SSL are broken and have been switched off. Today it is TLS 1.2 and 1.3.
- **"The certificate contains the secret."** It is public. The secret is the private key, a different file.
- **"It works in my browser, so the chain is complete."** Browsers often find a missing intermediate on their own. `curl` and most programs do not.
- **"Clicking the warning away is harmless on the inside network."** It teaches everyone to click it away. Make your own CA and let your machines trust it.

## Try it yourself

{% include viz.html type="message-ladder" group="tls" title="A handshake, and one that fails" %}

1. Which of the messages could a listener read?
2. From which message on does the server have the laptop's half, and what can it calculate from then on?
3. In the second conversation, find the message at which it fails. Who stops it?

## See it for real

### A good connection

`openssl s_client` opens a TLS connection to [the lab's](/networking/foundations/the-lab/) web server and tells you what was agreed. (`</dev/null` means: nothing to send, hang up again.)

```text
laptop$ openssl s_client -connect www.harbor.example:443 -brief </dev/null
CONNECTION ESTABLISHED
Protocol version: TLSv1.3
Ciphersuite: TLS_AES_256_GCM_SHA384
Peer certificate: CN = www.harbor.example
Hash used: SHA256
Signature type: RSA-PSS
Verification: OK
Server Temp Key: X25519, 253 bits
```

`X25519` is the kind of key exchange, `RSA-PSS` the kind of signature. Who vouches for what is in the certificate. The second `openssl` makes it readable:

```text
laptop$ openssl s_client -connect www.harbor.example:443 </dev/null 2>/dev/null | openssl x509 -noout -subject -issuer -dates -ext subjectAltName
subject=CN = www.harbor.example
issuer=CN = Harbor Lab CA
notBefore=Dec 24 11:06:45 2026 GMT
notAfter=Mar 24 11:06:45 2027 GMT
X509v3 Subject Alternative Name:
    DNS:www.harbor.example, DNS:harbor.example, DNS:web.harbor.example
```

Only the last line counts for the name. Browsers have ignored the CN in `subject` for years. The issuer is the lab's own CA. The laptop trusts it, because the lab has told curl and openssl so, as a company tells its machines about the company's CA.

What a listener sees is this. `tcpdump -n -i eth0 -w /tmp/tls.pcap 'tcp port 443'` has recorded a `curl`, and `tshark` shows only the TLS messages of it:

```text
laptop$ tshark -r /tmp/tls.pcap -Y tls
    4   0.102050 192.168.10.20 → 192.0.2.80   TLSv1 583 Client Hello (SNI=www.harbor.example)
    6   0.143375   192.0.2.80 → 192.168.10.20 TLSv1.3 1481 Server Hello, Change Cipher Spec, Application Data, Application Data, Application Data, Application Data
    8   0.201273 192.168.10.20 → 192.0.2.80   TLSv1.3 146 Change Cipher Spec, Application Data
    9   0.212324 192.168.10.20 → 192.0.2.80   TLSv1.3 152 Application Data
   10   0.220660 192.168.10.20 → 192.0.2.80   TLSv1.3 131 Application Data
   11   0.228673   192.0.2.80 → 192.168.10.20 TLSv1.3 369 Application Data
...
```

After the first two messages everything is called `Application Data`. Even the certificate is hidden in there. In the first two, a listener can read the name, and which versions and methods the program has offered. Such a list even gives away what kind of program it is. That is enough for a firewall that wants to block certain sites, and for a detective.

### The warning "unknown issuer"

Now a machine that has never heard of the lab's CA. (`env -u` takes the two settings away for this one command.)

```text
laptop$ env -u CURL_CA_BUNDLE -u SSL_CERT_FILE curl -sS https://www.harbor.example/
curl: (60) SSL certificate problem: unable to get local issuer certificate
```

This is question 3 from Step 5. curl does not know who has signed. Here the reason is a **private CA**, one that only this company knows, so the machine has to be told about it. On Ubuntu, copy the CA's certificate to `/usr/local/share/ca-certificates/harbor.crt` and run `sudo update-ca-certificates`. For one command, `curl --cacert ca.crt` is enough. (The same message can have a very different reason. You will meet it below.)

Many people type `curl -k` at this point, which skips the questions. Don't make that a habit, and never put it into a program. Without the questions you no longer know with whom you are talking, and somebody in the middle can read everything.

### The warning "wrong name"

```text
laptop$ curl -sS https://192.0.2.80/
curl: (60) SSL: no alternative certificate subject name matches target host name '192.0.2.80'
laptop$ curl -sS --resolve www.harbor.example:443:192.0.2.80 https://www.harbor.example/
<h1>Harbor</h1>
```

The certificate is for names, and you have asked for an address. Nothing is broken. If you want to test one particular machine, `--resolve` tells curl to use this address for the name, and leaves DNS out.

### The warning "expired": find it, repair it, prove it

```text
$ sudo ./netlab.sh break expired-cert
The web server is using a certificate that has expired.
laptop$ curl -sS https://www.harbor.example/
curl: (60) SSL certificate problem: certificate has expired
laptop$ curl -sS http://www.harbor.example/
<h1>Harbor</h1>
```

Without TLS, the page comes. So the network is fine, and so is the program. You could have told that from the message alone: there *was* a certificate to complain about.

**Find it.** Look at the dates, and at your own clock, because a clock that is wrong gives the same message:

```text
laptop$ openssl s_client -connect www.harbor.example:443 </dev/null 2>/dev/null | openssl x509 -noout -dates; date -u
notBefore=Jan  1 00:00:00 2026 GMT
notAfter=Apr  1 00:00:00 2026 GMT
Thu Dec 24 11:07:10 UTC 2026
web$ grep ssl_certificate /run/netlab/nginx.conf
    ssl_certificate /run/netlab/tls/old.crt; ssl_certificate_key /run/netlab/tls/site.key;
```

It ran out on 1 April, and the second command shows which file it is. **Repair it:** get a new one. In the lab, you are the CA yourself. Beside the certificate lies the request (`site.csr`: "please sign this name and this public key"), and the CA signs it once more, for 90 days:

```text
web$ cd /run/netlab/tls; openssl x509 -req -in site.csr -CA ca.crt -CAkey ca.key -days 90 -extfile san -out old.crt     # san: the names it is for
Certificate request self-signature ok
subject=CN = www.harbor.example
web$ openssl x509 -noout -dates -in /run/netlab/tls/old.crt
notBefore=Dec 24 11:07:12 2026 GMT
notAfter=Mar 24 11:07:12 2027 GMT
laptop$ curl -sS https://www.harbor.example/
curl: (60) SSL certificate problem: certificate has expired
```

The new file is good, and the customers still see the old certificate. **The web server has read the file when it started, and keeps it in memory.** This is why certificates "expire although they were renewed", and it takes down large companies every year. Let the server read it again:

```text
$ sudo ./netlab.sh reload nginx
laptop$ curl -sS https://www.harbor.example/
<h1>Harbor</h1>
laptop$ openssl s_client -connect www.harbor.example:443 </dev/null 2>/dev/null | openssl x509 -noout -checkend 1209600
Certificate will not expire
```

The last command is the **proof** that you should let run every day: it asks the *server*, not the file, and complains if fewer than 14 days are left (1,209,600 seconds).

With a public CA, nobody types this. A program such as `certbot` asks for the certificate, proves that you control the name, installs the file, and renews it a month before the end. What it needs from you is the reload: `sudo certbot renew --deploy-hook "systemctl reload nginx"`. This has to run by itself, because the certificates get shorter and shorter. In March 2026 the longest lifetime went down from 398 days to 200. [In March 2027 it will be 100, and in March 2029 47](https://siliconangle.com/2025/04/14/ssl-tls-certificate-lifespans-reduced-47-days-2029-new-industry-standard).

### The old versions that are still open

A server and a visitor agree on the best version that both can speak. So a new laptop gets TLS 1.3, and everything looks good. But what does the server say to somebody who can only speak an *old* version? If it says yes, then the old version is still open, with its known weaknesses. (TLS 1.0 is from 1999, TLS 1.1 from 2006. [Both have been declared dead](https://www.rfc-editor.org/rfc/rfc8996) since 2021.)

```text
$ sudo ./netlab.sh extra oldtls
The web server was set up nine years ago, and nobody has changed its list of TLS versions since.
It notes the version of every visitor in /run/netlab/visitors.log
```

You can't see this with a browser, because the browser takes the best one. You have to ask for each version alone. Save this as `versions.sh`:

```bash
# versions.sh HOST: which versions of TLS does this server accept?
for v in tls1 tls1_1 tls1_2 tls1_3; do
  if openssl s_client -connect "$1:443" -servername "$1" -$v -cipher DEFAULT@SECLEVEL=0 < /dev/null > /dev/null 2>&1
  then echo "$v: yes"; else echo "$v: no"; fi
done
```

The strange words after `-cipher` are important. A modern `openssl` refuses the old versions *itself*, before it has sent anything. `SECLEVEL=0` tells it to be less strict for this one test. Without it, every server in the world gets a "no" for the old ones, and you believe that all is well.

```text
laptop$ bash versions.sh www.harbor.example
tls1: yes
tls1_1: yes
tls1_2: yes
tls1_3: yes
```

Four times yes. Two of them should go. **But who still needs them?** Don't guess, and don't find out by the complaints. Ask the server, which writes down the version of each visitor (in nginx, `$ssl_protocol` in the `log_format`):

```text
web$ cd /run/netlab; sort visitors.log | uniq -c
      1 192.0.2.53 TLSv1.2 shop-app/7
      9 2001:db8:10::30 TLSv1.3 Chrome
      3 203.0.113.2 TLSv1 label-printer/1.4
      9 203.0.113.2 TLSv1.3 Firefox
```

22 visits, and three of them with the old version. They come from 203.0.113.2, and so do nine good ones from a Firefox. That is the office: [its router](/networking/ip/nat/) gives all of them one address. The name of the program helps: a **label printer**. That is a typical answer. The old versions are never needed by people. They are needed by a printer, a cash desk, a machine in the cellar, or a program of a partner that nobody has touched for ten years. Let this log run for at least a month, because some of them come only once a month.

Then you know whom to talk to: is there an update? Can the device be replaced? If neither is possible, don't keep the door open for the whole world because of one printer. Give the printer a door of its own: a small server inside the office that speaks the old version with the printer, and the new one with everybody else.

**Switch them off:**

```text
web$ sed -i "s/TLSv1 TLSv1.1 TLSv1.2/TLSv1.2/" nginx.conf; nginx -t -q -c /run/netlab/nginx.conf && grep ssl_protocols nginx.conf
  ssl_protocols TLSv1.2 TLSv1.3; ssl_ciphers DEFAULT@SECLEVEL=0;
$ sudo ./netlab.sh reload nginx
laptop$ bash versions.sh www.harbor.example
tls1: no
tls1_1: no
tls1_2: yes
tls1_3: yes
```

**Prove it for all three kinds of visitor:** the new one, the older one that must go on working, and the one that must now fail:

```text
laptop$ curl -sS https://www.harbor.example/
<h1>Harbor</h1>
dns$ curl -sS --tls-max 1.2 https://www.harbor.example/
<h1>Harbor</h1>
files$ curl -sS --tls-max 1.0 --ciphers DEFAULT@SECLEVEL=0 https://www.harbor.example/
curl: (35) OpenSSL/3.0.13: error:0A00042E:SSL routines::tlsv1 alert protocol version
```

`alert protocol version`: the server says "I don't speak that". Remember these words. If a device stops working on the day when somebody "improved the security", they are the reason.

And what does the *server* write when it sends somebody away? Nothing! For nginx this is no error. You have to ask for the details, with the word `info` behind the name of the log:

```text
web$ sed -i "s/^error_log.*/error_log \/run\/netlab\/nginx\/error.log info;/" nginx.conf
$ sudo ./netlab.sh reload nginx
web$ grep protocol nginx/error.log | tail -n 1
2026/12/29 04:29:08 [info] 46704#46704: *34 SSL_do_handshake() failed (SSL: error:0A000102:SSL routines::unsupported …
```

(This is the next try of the printer. In the lab you are the printer: give the command with `files$` from above once more, or there is nothing to find. The line goes on with its address.) Leave `info` on for the first weeks after such a change. Then you know about the forgotten machine before its owner has found your telephone number.

### The first visit

Nobody types `https://`. People type `www.harbor.example`, and many old links and bookmarks still say `http://`. What happens then?

```text
laptop$ curl -sS -v http://www.harbor.example/ 2>&1 | grep -E "Connected|< HTTP/|< Location|<h1>H"
* Connected to www.harbor.example (2001:db8:80::80) port 80
< HTTP/1.1 200 OK
<h1>Harbor</h1>
```

Port 80, and the page came. Without a key, without a certificate, readable and changeable for everybody on the way. All the work of this page was for nothing, because the visitor never got to the good door. So the first repair is that port 80 has nothing to offer except a signpost. In `nginx.conf`, the lines with port 80 move into a block of their own:

```text
web$ diff nginx.before nginx.conf
10c10
<     listen 80; listen [::]:80; listen 443 ssl http2; listen [::]:443 ssl http2;
---
>     listen 443 ssl http2; listen [::]:443 ssl http2;
12a13
>     add_header Strict-Transport-Security "max-age=300" always;
15a17,21
>   }
>   server {
>     listen 80; listen [::]:80;
>     server_name www.harbor.example harbor.example;
>     return 301 https://$host$request_uri;
```

Copy the file first (`cp nginx.conf nginx.before`), change it, and reload. Now a visit in the old way, with an eye on the ports. (`-L` follows the signpost. `--hsts` is explained below.)

```text
laptop$ curl -sS -v -L --hsts seen.txt http://www.harbor.example/ 2>&1 | grep -E "Connected|< HTTP/|< Location|< strict|HSTS|<h1>H"
* Connected to www.harbor.example (2001:db8:80::80) port 80
< HTTP/1.1 301 Moved Permanently
< Location: https://www.harbor.example/
* Connected to www.harbor.example (2001:db8:80::80) port 443
< HTTP/2 200
< strict-transport-security: max-age=300
<h1>Harbor</h1>
```

First port 80, the signpost `301`, then port 443, and the page. Good. But there is still one moment without protection: the very first question on port 80. In a strange Wi-Fi, somebody could answer *that* one, and send the visitor to another place. The visitor would never know that a signpost to https existed.

Your server can't protect the first visit. (Browsers can. Chrome and Safari try https first today, even if the address says `http://`. And for the names on a list that is built into the browsers, there is no other way at all.) But you can protect **all the ones after it**. That is what the new line `Strict-Transport-Security` is for, called **HSTS**. It says to the browser: "for so many seconds, come to me *only* by https, whatever anybody tells you." The browser writes it down. So does curl, with `--hsts` and the name of a file:

```text
laptop$ cat seen.txt
www.harbor.example "20261229 04:33:46"
laptop$ curl -sS -v -L --hsts seen.txt http://www.harbor.example/ 2>&1 | grep -E "Connected|< HTTP/|< Location|< strict|HSTS|<h1>H"
* Switched from HTTP to HTTPS due to HSTS => https://www.harbor.example/
* Connected to www.harbor.example (2001:db8:80::80) port 443
< HTTP/2 200
< strict-transport-security: max-age=300
<h1>Harbor</h1>
```

The same command as before, with `http://`. But now there is **no line with port 80**. curl has not even tried. It says why: `Switched from HTTP to HTTPS due to HSTS`.

**The danger of this line** is that it can't be taken back quickly. You tell it to browsers that you will never see again. In the lab, it is for 300 seconds. On real sites, you often find 31536000, a whole year. Here is the usual accident. The company also has a small control for the lights of the hall, on `lights.harbor.example`. It only speaks http. (In the lab it is a tiny web server on `desk`, and `--connect-to` leads the name there. Start it with `desk$ mkdir lights; echo "Lights of the hall: on" > lights/index.html; python3 -m http.server 80 -d lights`.) Somebody finds a line on the internet that looks more complete, with `includeSubDomains`:

```text
laptop$ curl -sS --hsts seen.txt --connect-to lights.harbor.example::192.168.10.30: http://lights.harbor.example/
Lights of the hall: on
web$ sed -i "s/max-age=300/max-age=300; includeSubDomains/" nginx.conf
$ sudo ./netlab.sh reload nginx
laptop$ curl -sS --hsts seen.txt https://harbor.example/
<h1>Harbor</h1>
laptop$ curl -sS --hsts seen.txt --connect-to lights.harbor.example::192.168.10.30: http://lights.harbor.example/
curl: (7) Failed to connect to 192.168.10.30 port 443 after 13 ms: Couldn't connect to server
```

The lights worked. Then the laptop visited the *web site*, and now it can't switch on the lights any more. Nobody has touched the lights! The word means "and every other name below harbor.example too", and this browser has written it down. It now goes to port 443, where nobody is. A colleague who hasn't visited the web site today has no problem at all, and that makes this fault a riddle: **it works on one computer and not on the next.**

How do you see it? In a browser, `http://` turns into `https://` by itself, without any traffic. In Chrome, the page `chrome://net-internals/#hsts` shows what the browser has written down for a name. **The way back** is to say the same line with zero seconds, and every browser that visits you *by https* forgets it:

```text
web$ sed -i "s/max-age=300; includeSubDomains/max-age=0/" nginx.conf
$ sudo ./netlab.sh reload nginx
laptop$ curl -sS --hsts seen.txt https://harbor.example/
<h1>Harbor</h1>
laptop$ curl -sS --hsts seen.txt --connect-to lights.harbor.example::192.168.10.30: http://lights.harbor.example/
Lights of the hall: on
```

So introduce it in steps: 300 seconds for a week, then a day, then a month, and a year only when the renewal of your certificates has run by itself several times. With HSTS, an expired certificate is no longer a warning that people click away. The browser doesn't offer that button any more. Use `includeSubDomains` only with a list of all your names in your hand.

### The missing link: find it, repair it, prove it

Build the lab afresh first, with `sudo ./netlab.sh fix`. It takes no second fault on top of the first one. Then comes the most common mistake with a *new* certificate:

```text
$ sudo ./netlab.sh break half-chain
The web server sends its new certificate without the intermediate one that links it to the authority.
laptop$ curl -sS https://www.harbor.example/
curl: (60) SSL certificate problem: unable to get local issuer certificate
```

The same words as with the private CA. But this laptop does know the lab's CA. **Find it:** which certificates does the server send?

```text
laptop$ openssl s_client -connect www.harbor.example:443 </dev/null 2>/dev/null | sed -n '/^Certificate chain/,/^---/p'
Certificate chain
 0 s:CN = www.harbor.example
   i:CN = Harbor Lab Intermediate
   a:PKEY: rsaEncryption, 2048 (bit); sigalg: RSA-SHA256
   v:NotBefore: Dec 24 11:07:54 2026 GMT; NotAfter: Mar 24 11:07:54 2027 GMT
---
```

Read `s` as *subject*, whom the certificate is for, and `i` as *issuer*, who has signed it. There is only number 0, the site. It was signed by "Harbor Lab Intermediate", and the laptop has never heard of that one. It knows only "Harbor Lab CA", which has signed the intermediate. The link between them is missing.

Your browser would perhaps open the page all the same. It remembers intermediates from other sites, or fetches them. So the owner of the site says "works for me", while programs, phones and other servers fail.

**Repair it.** The CA has handed out three files, as real ones do. How many certificates are in each?

```text
web$ grep "ssl_certificate " /run/netlab/nginx.conf
    ssl_certificate /run/netlab/tls/new-cert.pem; ssl_certificate_key /run/netlab/tls/site.key;
web$ for f in /run/netlab/tls/new*.pem; do echo "$f: $(grep -c BEGIN $f)"; done
/run/netlab/tls/new-cert.pem: 1
/run/netlab/tls/new-chain.pem: 1
/run/netlab/tls/new-fullchain.pem: 2
```

The configuration names `new-cert.pem`, the site's certificate alone. `new-fullchain.pem` holds the site and the intermediate, in this order. One word has to change:

```text
web$ sed -i s/new-cert.pem/new-fullchain.pem/ /run/netlab/nginx.conf
$ sudo ./netlab.sh reload nginx
laptop$ openssl s_client -connect www.harbor.example:443 </dev/null 2>/dev/null | sed -n '/^Certificate chain/,/^---/p'
Certificate chain
 0 s:CN = www.harbor.example
   i:CN = Harbor Lab Intermediate
   a:PKEY: rsaEncryption, 2048 (bit); sigalg: RSA-SHA256
   v:NotBefore: Dec 24 11:07:54 2026 GMT; NotAfter: Mar 24 11:07:54 2027 GMT
 1 s:CN = Harbor Lab Intermediate
   i:CN = Harbor Lab CA
   a:PKEY: rsaEncryption, 2048 (bit); sigalg: RSA-SHA256
   v:NotBefore: Dec 24 11:07:53 2026 GMT; NotAfter: Sep 19 11:07:53 2029 GMT
---
laptop$ curl -sS https://www.harbor.example/
<h1>Harbor</h1>
```

Now the chain can be followed: site, intermediate, and the laptop has the root. **It is proven** with `curl`, and not with a browser. For your own site on the internet, test it from a machine that has never been there.

How to get a certificate of your own, run a small authority for the office, and let everything renew itself is on the next page, [Certificates in practice](/networking/services/certificates/).

## Build it by hand

You will build the key exchange, signatures, certificates and the browser's check. Then a crook will try to get in, twice. It is about 90 lines. The numbers are far too small for real use, and the idea is the same.

### Build 1: A half in public

```python
import hashlib
from dataclasses import dataclass

P = 2 ** 127 - 1                                    # a prime. Real ones are much larger
G = 3


def half(secret: int) -> int:
    """What may be sent in public. Nobody can calculate back from it to the secret."""
    return pow(G, secret, P)


def shared(their_half: int, my_secret: int) -> str:
    return hashlib.sha256(str(pow(their_half, my_secret, P)).encode()).hexdigest()[:12]
```

### Build 2: Signing

```python
class Keys:
    """A pair of keys (RSA, far too small for real use)."""

    def __init__(self, p: int, q: int) -> None:
        self.public = (p * q, 65537)
        self.private = pow(65537, -1, (p - 1) * (q - 1))

    def sign(self, text: str) -> int:
        return pow(digest(text, self.public[0]), self.private, self.public[0])


def digest(text: str, n: int) -> int:
    return int(hashlib.sha256(text.encode()).hexdigest(), 16) % n


def signed_by(public: tuple[int, int], text: str, signature: int) -> bool:
    n, e = public
    return pow(signature, e, n) == digest(text, n)
```

### Build 3: A certificate

```python
@dataclass
class Certificate:
    names: tuple[str, ...]
    public: tuple[int, int]
    issuer: str
    until: int
    signature: int = 0

    def text(self) -> str:
        return f"{self.names}{self.public}{self.issuer}{self.until}"


def issue(issuer: str, keys: Keys, names: tuple[str, ...], public: tuple[int, int], until: int) -> Certificate:
    c = Certificate(names, public, issuer, until)
    c.signature = keys.sign(c.text())
    return c
```

### Build 4: The four questions

```python
def check(chain: list[Certificate], wanted: str, today: int, trusted: dict[str, tuple[int, int]]) -> str:
    """The browser's questions, in the words that you will see on the screen."""
    if wanted not in chain[0].names:
        return "the name does not match"
    for i, c in enumerate(chain):
        if today > c.until:
            return "the certificate has expired"
        if c.issuer in trusted:
            return "ok" if signed_by(trusted[c.issuer], c.text(), c.signature) else "bad signature"
        if i + 1 == len(chain) or c.issuer not in chain[i + 1].names:
            return "unable to get the issuer's certificate"
        if not signed_by(chain[i + 1].public, c.text(), c.signature):
            return "bad signature"
    return "no trusted issuer"
```

The fourth, whether the server owns the key, comes in the next part. It cannot be answered from the certificate.

One thing that every browser checks is missing in our `check`: whether each issuer is allowed to sign others. The certificate of an authority says so (`CA:TRUE`), and that of a web site does not. Without this check, the owner of any site could sign a certificate for your bank.

### Build 5: The handshake

```python
@dataclass
class Server:
    chain: list[Certificate]
    keys: Keys
    secret: int

    def hello(self, client_half: int) -> tuple[int, list[Certificate], int]:
        mine = half(self.secret)
        return mine, self.chain, self.keys.sign(f"{client_half} {mine}")     # proves that the key is really mine


def connect(server: Server, wanted: str, today: int, trusted: dict, secret: int = 123456789) -> str:
    mine = half(secret)
    theirs, chain, proof = server.hello(mine)
    verdict = check(chain, wanted, today, trusted)
    if verdict == "ok" and not signed_by(chain[0].public, f"{mine} {theirs}", proof):
        verdict = "it does not own the key of this certificate"
    return f"connected, key {shared(theirs, secret)}" if verdict == "ok" else f"refused: {verdict}"
```

### Build 6: Six visitors

```python
root, middle, site, crook = Keys(1000003, 1000033), Keys(1000037, 1000039), Keys(1000081, 1000099), Keys(1000117, 1000121)
trusted = {"Root CA": root.public}
m = issue("Root CA", root, ("Middle CA",), middle.public, until=3000)
c = issue("Middle CA", middle, ("www.harbor.example", "harbor.example"), site.public, until=1090)
web = Server([c, m], site, secret=987654321)

print("both sides have the same key:", shared(half(987654321), 123456789) == shared(half(123456789), 987654321))
for label, server, name, day in (
    ("all is well", web, "www.harbor.example", 1000),
    ("a hundred days later", web, "www.harbor.example", 1100),
    ("called by another name", web, "shop.harbor.example", 1000),
    ("the server forgot the middle one", Server([c], site, 5), "www.harbor.example", 1000),
    ("a crook made his own", Server([issue("Root CA", crook, ("www.harbor.example",), crook.public, 3000)], crook, 6), "www.harbor.example", 1000),
    ("a crook shows a stolen copy", Server([c, m], crook, 7), "www.harbor.example", 1000),
):
    print(f"  {label:34}{connect(server, name, day, trusted)}")
```

Put the six pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 6 inside `if __name__ == "__main__":`.

### Check it

```text
both sides have the same key: True
  all is well                       connected, key f73c2248f00e
  a hundred days later              refused: the certificate has expired
  called by another name            refused: the name does not match
  the server forgot the middle one  refused: unable to get the issuer's certificate
  a crook made his own              refused: bad signature
  a crook shows a stolen copy       refused: it does not own the key of this certificate
```

- The key is the same on both sides, although it was never sent.
- The missing intermediate produces a message that you will meet again and again in real life.
- The last crook has a perfect certificate, because it is a copy. The signature gives them away.
- **Break it on purpose:** remove the check of `proof` in `connect`, so that it only looks at the verdict. The crook with the stolen copy is now connected, and nobody has noticed anything.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Put a man in the middle: a server that makes one key exchange with the browser and another with the real server, and passes on the certificate. At which line does it fail? (At the check of `proof` in `connect`: "it does not own the key of this certificate". The real server has signed the two halves that *it* has seen, and one of them is not the browser's.)
2. Real certificates may contain `*.harbor.example`. Which names match? (One part only: `a.harbor.example` does, `a.b.harbor.example` and `harbor.example` do not. That is why most certificates list `harbor.example` as well.)
3. A key is stolen today, and the certificate is valid for another 80 days. What can the CA do? (It can **revoke** the certificate and publish that in a list. But many programs never look at such lists. So what really limits the harm is the date. Calculate for how long a thief can use a stolen key on average, if it is never revoked. A certificate is usually replaced some time before its end, so its key is in use for a shorter time than it is valid: take 30 days before the end for the two long ones, 15 for 47 days, and 3 for 6 days. With certificates of 398 days it is 214 days, with 90 days it is 60, with 47 days it is 32, and with 6 days it is 5.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code". It uses `web`, `c` and the keys
# that the program has made in its last part.


class Middleman(Server):
    """1. One key exchange with the browser, another one with the server."""

    def __init__(self, real: Server, secret: int) -> None:
        self.real, self.secret, self.chain = real, secret, real.chain

    def hello(self, client_half: int):
        mine = half(self.secret)
        _, chain, proof = self.real.hello(mine)     # it plays the browser there
        return mine, chain, proof                   # and passes the rest on


def matches(pattern: str, name: str) -> bool:
    """2. The star stands for exactly one part, and only at the front."""
    if not pattern.startswith("*."):
        return pattern == name
    first, dot, rest = name.partition(".")
    return bool(first) and dot == "." and rest == pattern[2:]


def days_of_harm(lifetime: int, renew_before: int) -> float:
    """3. A key is stolen on some day, and nobody checks for revocation.
    For how long can the thief use the certificate, on average?"""
    in_use = lifetime - renew_before        # then a new one, with a new key
    return sum(lifetime - day for day in range(in_use)) / in_use


print("1.", connect(Middleman(web, 42), "www.harbor.example", 1000, trusted))
for name in ("a.harbor.example", "a.b.harbor.example", "harbor.example"):
    print(f"2. *.harbor.example and {name}:",
          matches("*.harbor.example", name))
for lifetime, before in ((398, 30), (90, 30), (47, 15), (6, 3)):
    print(f"3. valid for {lifetime} days: "
          f"{days_of_harm(lifetime, before):.0f} days of harm")
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
browser: pick a secret; send my half and the name I want
server:  pick a secret; send its half
both:    key = combine(their half, my secret); encrypt from here on
server:  send the chain of certificates, and a signature over both halves

browser accepts only if
  the name stands in the first certificate
  every certificate is within its dates
  each is signed by the next one, and the last by someone I trust
  the signature over the halves fits the key in the certificate
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import hashlib
from dataclasses import dataclass


P = 2 ** 127 - 1                                    # a prime. Real ones are much larger
G = 3


def half(secret: int) -> int:
    """What may be sent in public. Nobody can calculate back from it to the secret."""
    return pow(G, secret, P)


def shared(their_half: int, my_secret: int) -> str:
    return hashlib.sha256(str(pow(their_half, my_secret, P)).encode()).hexdigest()[:12]


class Keys:
    """A pair of keys (RSA, far too small for real use)."""

    def __init__(self, p: int, q: int) -> None:
        self.public = (p * q, 65537)
        self.private = pow(65537, -1, (p - 1) * (q - 1))

    def sign(self, text: str) -> int:
        return pow(digest(text, self.public[0]), self.private, self.public[0])


def digest(text: str, n: int) -> int:
    return int(hashlib.sha256(text.encode()).hexdigest(), 16) % n


def signed_by(public: tuple[int, int], text: str, signature: int) -> bool:
    n, e = public
    return pow(signature, e, n) == digest(text, n)


@dataclass
class Certificate:
    names: tuple[str, ...]
    public: tuple[int, int]
    issuer: str
    until: int
    signature: int = 0

    def text(self) -> str:
        return f"{self.names}{self.public}{self.issuer}{self.until}"


def issue(issuer: str, keys: Keys, names: tuple[str, ...], public: tuple[int, int], until: int) -> Certificate:
    c = Certificate(names, public, issuer, until)
    c.signature = keys.sign(c.text())
    return c


def check(chain: list[Certificate], wanted: str, today: int, trusted: dict[str, tuple[int, int]]) -> str:
    """The browser's questions, in the words that you will see on the screen."""
    if wanted not in chain[0].names:
        return "the name does not match"
    for i, c in enumerate(chain):
        if today > c.until:
            return "the certificate has expired"
        if c.issuer in trusted:
            return "ok" if signed_by(trusted[c.issuer], c.text(), c.signature) else "bad signature"
        if i + 1 == len(chain) or c.issuer not in chain[i + 1].names:
            return "unable to get the issuer's certificate"
        if not signed_by(chain[i + 1].public, c.text(), c.signature):
            return "bad signature"
    return "no trusted issuer"


@dataclass
class Server:
    chain: list[Certificate]
    keys: Keys
    secret: int

    def hello(self, client_half: int) -> tuple[int, list[Certificate], int]:
        mine = half(self.secret)
        return mine, self.chain, self.keys.sign(f"{client_half} {mine}")     # proves that the key is really mine


def connect(server: Server, wanted: str, today: int, trusted: dict, secret: int = 123456789) -> str:
    mine = half(secret)
    theirs, chain, proof = server.hello(mine)
    verdict = check(chain, wanted, today, trusted)
    if verdict == "ok" and not signed_by(chain[0].public, f"{mine} {theirs}", proof):
        verdict = "it does not own the key of this certificate"
    return f"connected, key {shared(theirs, secret)}" if verdict == "ok" else f"refused: {verdict}"


if __name__ == "__main__":
    root, middle, site, crook = Keys(1000003, 1000033), Keys(1000037, 1000039), Keys(1000081, 1000099), Keys(1000117, 1000121)
    trusted = {"Root CA": root.public}
    m = issue("Root CA", root, ("Middle CA",), middle.public, until=3000)
    c = issue("Middle CA", middle, ("www.harbor.example", "harbor.example"), site.public, until=1090)
    web = Server([c, m], site, secret=987654321)

    print("both sides have the same key:", shared(half(987654321), 123456789) == shared(half(123456789), 987654321))
    for label, server, name, day in (
        ("all is well", web, "www.harbor.example", 1000),
        ("a hundred days later", web, "www.harbor.example", 1100),
        ("called by another name", web, "shop.harbor.example", 1000),
        ("the server forgot the middle one", Server([c], site, 5), "www.harbor.example", 1000),
        ("a crook made his own", Server([issue("Root CA", crook, ("www.harbor.example",), crook.public, 3000)], crook, 6), "www.harbor.example", 1000),
        ("a crook shows a stolen copy", Server([c, m], crook, 7), "www.harbor.example", 1000),
    ):
        print(f"  {label:34}{connect(server, name, day, trusted)}")
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check, and the repair |
| --- | --- | --- |
| `certificate has expired` | Nobody renewed it, it was renewed and the server not reloaded, or your clock is wrong | Compare `openssl x509 -noout -dates` for the file and for what the server sends; then `date`. Renew, *reload*, and let it run by itself |
| `unable to get local issuer certificate` | The server does not send the intermediate, or it is a private CA | `s_client`: how many certificates are in the chain? Only one: use the full chain in the server's settings. Complete: tell your machine about the CA |
| Name does not match | Wrong certificate, or the server does not know the name and shows its default | Try with `-servername NAME`, and with `-noservername`. Get a certificate that lists the name, or correct `server_name` in the settings |
| `wrong version number` | The port does not speak TLS | `curl http://` on the same port. Often `https` was typed for port 80, or `ssl` is missing in the line `listen` |
| `handshake failure`, `no shared cipher` | One side is very old | `s_client -tls1_2`, `-tls1_3`. Update the old side. Do not switch the new one back to old versions |
| `alert protocol version`, `unsupported protocol` | One side speaks only TLS 1.0 or 1.1, and the other has switched them off | `versions.sh`, and in the server's log at the level `info`: whose address is it? Update this device, or give it a door of its own inside |
| An internal page without https "doesn't open", on some computers only | HSTS with `includeSubDomains` on the main site | `http://` turns into `https://` before anything is sent. Take the word out, and send `max-age=0` for a while |
| Connected, and then silence before the certificate | Large packets get lost on the way (MTU) | [Path MTU](/networking/ip/the-ip-packet/) |
| Fine outside the company, a strange issuer inside | A filter that opens TLS and signs again | Look at `issuer`. If the filter is meant to be there, the machine needs the company's CA |

Expiry is the most common of all. Renewal should run automatically, and something else should warn you if fewer than 14 days are left. Two independent things, because the first one will fail silently one day.

The page [Certificates in practice](/networking/services/certificates/) has a script that hides one of five certificate faults from you.

## Check yourself

<details class="check">
<summary>You test your server with <code>openssl s_client -tls1</code> and get an error. Is the old version switched off?</summary>
<p>You don't know yet. Your own <code>openssl</code> may have refused before it sent anything. Repeat it with <code>-cipher DEFAULT@SECLEVEL=0</code>, and look at who says no: <code>alert protocol version</code> is an answer from the server. An error such as <code>no protocols available</code> comes from your own machine.</p>
</details>

<details class="check">
<summary>A listener has recorded both halves and the whole conversation. A year later they steal the server's private key. Can they read the recording?</summary>
<p>No. The private key was only used for signing. The keys for the conversation came from two secrets that both sides threw away long ago. This is forward secrecy.</p>
</details>

<details class="check">
<summary>The site works in every browser, but the company's backup program reports "unable to get local issuer certificate". Whose fault is it?</summary>
<p>Almost always the web server's. It sends only its own certificate and not the intermediate. The browsers have obtained it in another way or remember it from another site, and the program does not. Put the complete chain into the server's configuration.</p>
</details>

<details class="check">
<summary>You connect by address, https://192.0.2.80, and get a warning about the name. Is the server badly configured?</summary>
<p>No. The certificate is for names, and you asked for an address. Use the name. For a test against a certain machine, use <code>curl --resolve www.harbor.example:443:192.0.2.80 https://www.harbor.example/</code>.</p>
</details>

<details class="check">
<summary>What does the owner of the café learn when you visit your bank?</summary>
<p>The bank's address, the name (from DNS if that is not encrypted, and from SNI), when, how long and how much. Not which page, no password, and no figures.</p>
</details>
