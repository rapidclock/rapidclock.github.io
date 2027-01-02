---
title: "Certificates in practice"
kind: playbook
description: Get a certificate for a name, install it, run a small authority for your own network, and let everything renew itself. With five hidden faults, each of which really happens at the renewal.
level: Intermediate
time: 95 min
prereqs:
  - /networking/services/tls/
  - /networking/services/dns/
next:
  - /networking/services/http/
  - /networking/tools/openssl/
---

## The situation

From [the page about TLS](/networking/services/tls/) you know what a certificate proves, and which four questions a browser asks: is the name right, is the date right, does the chain lead to an authority that I know, and does the server own the key? Now you are on the other side. The shop gets a new name, `shop.harbor.example`, and somebody says: "And please with a padlock."

This is a chain of small steps, and between any two of them something can get lost. One file does not fit the other. A name is missing. It works in your browser and not in the app. And the worst comes three months later, on a Sunday, when everything that you did by hand today would have to be done again, and nobody remembers how.

So the goal is not a certificate. **The goal is a shop that has a valid one, always, without you.**

## The way through

### The five files, and which of them is secret

Before you type anything, sort the names. People mix them up all the time, and they all end in something like `.pem`:

| File | What is in it | Secret? | Who makes it |
| --- | --- | --- | --- |
| **Private key** `shop.key` | What only the server knows | **Yes. It never leaves the server** | You |
| **Request** `shop.csr` | The public half of the key, and the name. "Please sign this" | No | You |
| **Certificate** `shop.crt` | The same, signed by the authority, with a date | No, it is shown to every visitor | The authority |
| **Intermediate** `chain.pem` | The certificate of the one who has signed yours | No | The authority |
| **Full chain** `fullchain.pem` | Yours and the intermediate, in this order | No | The authority |

The authority never sees the private key. If somebody offers to "make the key for you" and send it by mail, then two people have it, and one mail server.

The ending of a file name proves nothing. `openssl x509 -in FILE -noout -subject` reads a certificate, `openssl req -in FILE -noout -subject` a request, and the first line of the file says what it is: `BEGIN CERTIFICATE`, `BEGIN PRIVATE KEY`.

### Step 1: A key and a request

All of this happens in [the lab](/networking/foundations/the-lab/), on `web`, with real commands and real files.

```text
web$ cd /run/netlab/tls
web$ openssl genpkey -algorithm EC -pkeyopt ec_paramgen_curve:P-256 -out shop.key; chmod 600 shop.key
web$ openssl req -new -key shop.key -subj "/CN=shop.harbor.example" -addext "subjectAltName=DNS:shop.harbor.example" -out shop.csr
```

The first command rolls the dice for a key. `chmod 600` makes sure that only the administrator can read it. The second makes the request (a **CSR**, *certificate signing request*): it takes the public half, adds the name, and signs everything with the private half. This is how the authority knows that whoever asks really has the key.

The name stands in it twice, and **only the second one counts**: `subjectAltName`, the list of names (short: SAN). `CN` is a leftover from the past. If the certificate is to be for several names, they all go into the list, with commas between them: `DNS:shop.harbor.example,DNS:www.shop.harbor.example`.

### Step 2: The authority signs

In the lab, you are the authority too. Its key and its certificate lie next to yours:

```text
web$ openssl x509 -req -in shop.csr -CA ca.crt -CAkey ca.key -days 90 -copy_extensions copy -out shop.crt
Certificate request self-signature ok
subject=CN = shop.harbor.example
web$ openssl x509 -in shop.crt -noout -subject -issuer -dates -ext subjectAltName
subject=CN = shop.harbor.example
issuer=CN = Harbor Lab CA
notBefore=Dec 24 15:07:10 2026 GMT
notAfter=Mar 24 15:07:10 2027 GMT
X509v3 Subject Alternative Name:
    DNS:shop.harbor.example
```

`-copy_extensions copy` takes the list of names over from the request. Without it, `openssl` leaves the list out, *without saying so*. You will meet this below.

**Before you install anything, two questions to the files.** Does the certificate belong to this key? Does the chain lead to the authority?

```text
web$ openssl x509 -in shop.crt -noout -pubkey | sha256sum; openssl pkey -in shop.key -pubout | sha256sum
d8eb7f77bdb86d5a4cc3ec4dbec3d4b0049c88b321526f079bce9f0fac7f258d  -
d8eb7f77bdb86d5a4cc3ec4dbec3d4b0049c88b321526f079bce9f0fac7f258d  -
web$ openssl verify -CAfile ca.crt shop.crt
shop.crt: OK
```

Both files contain the same public half, so they belong together.

### Step 3: Install it

The web server gets a second `server` block, with its own name, its own two files, and its own folder. First a copy, as with [every change](/networking/services/changing-a-service/): `cp ../nginx.conf ../nginx.before`. Then add this block before the last `}` of `nginx.conf`, and make the folder: `mkdir ../shop; echo '<h1>Shop</h1>' > ../shop/index.html`. `diff` shows what is new:

```text
web$ diff ../nginx.before ../nginx.conf
>   server {
>     listen 443 ssl; listen [::]:443 ssl;
>     server_name shop.harbor.example;
>     ssl_certificate /run/netlab/tls/shop.crt; ssl_certificate_key /run/netlab/tls/shop.key;
>     root /run/netlab/shop;
>   }
$ sudo ./netlab.sh reload nginx
laptop$ curl --resolve shop.harbor.example:443:192.0.2.80 https://shop.harbor.example/
<h1>Shop</h1>
laptop$ curl https://www.harbor.example/
<h1>Harbor</h1>
```

(The name is not in DNS yet, so `--resolve` tells curl the address. This is the right way to test a new site *before* the customers can find it.)

**At work, install the full chain.** The lab's authority signs directly, so one certificate is enough here. A public authority signs with an [intermediate one](/networking/tools/openssl/), and the file behind `ssl_certificate` must hold both, yours first: `fullchain.pem`, not `cert.pem`. If you take the wrong file, your browser is content and every app complains with `unable to get local issuer certificate`. You have seen it on the [page about TLS](/networking/services/tls/), with `break half-chain`. (Don't start it now. It puts its own certificate into the blocks of both sites, and the `fix` that ends it deletes the files that you have just made.)

Two sites now live at one address and one port. How does the server know which certificate to show? From the name that the visitor sends in the very first message, the SNI:

```text
laptop$ for name in www shop; do openssl s_client -connect 192.0.2.80:443 -servername $name.harbor.example </dev/null 2>/dev/null | openssl x509 -noout -subject; done
subject=CN = www.harbor.example
subject=CN = shop.harbor.example
laptop$ openssl s_client -connect 192.0.2.80:443 -noservername </dev/null 2>/dev/null | openssl x509 -noout -subject
subject=CN = www.harbor.example
```

If somebody sends no name, or a name that the server does not have, they get the certificate of the *first* block. Remember this picture. When a site shows "the certificate of somebody else", then the block for its name is missing, or misspelt, or it has not been loaded.

### Step 4: A certificate that the whole world believes

Nobody outside believes the lab's authority. For a site on the internet you need one that is in every browser. Since 2015 this costs nothing, and no human being takes part in it. The protocol is called **ACME**, the best known authority is Let's Encrypt, and the best known program is `certbot`. What happens between them is easy to understand, and you should understand it, because the faults are all in there:

1. Your program makes a key and says to the authority: "I want a certificate for `www.harbor.example`."
2. The authority answers: "Then prove that this name is yours. Put a file with *this* content at *this* address."
3. Your program puts it there.
4. The authority looks the name up in DNS, like any stranger, goes there and fetches the file. It does so from several places in the world, so that nobody can deceive it with a single forged route.
5. If the content is right, it signs the request.

You can play steps 3 and 4 by hand. On `web` you are the program, and on `dns` you are the authority, a stranger from outside:

```text
web$ mkdir -p /run/netlab/www/.well-known/acme-challenge
web$ echo "KMDQ1.the-fingerprint-of-my-account-key" > /run/netlab/www/.well-known/acme-challenge/KMDQ1
dns$ curl http://www.harbor.example/.well-known/acme-challenge/KMDQ1
KMDQ1.the-fingerprint-of-my-account-key
```

If this works from outside, the certificate will come. **If it does not, no certificate program in the world can pass this test for you.** So when `certbot` complains, forget `certbot`, and do this test. There are four usual reasons:

| The authority can't fetch the file, because | You see it with |
| --- | --- |
| The name leads to another address, for example still to the old server | `dig +short www.harbor.example` |
| **IPv6** leads somewhere else. The authority likes to take it, and your own test perhaps does not | `dig +short AAAA …`, then `curl -6` |
| Port 80 is closed. "We only have https" is not enough: this test always *begins* on port 80 | `nc -vz www.harbor.example 80` from outside |
| A rule sends everything to a login page or to another server | `curl -v` on exactly this address |

This kind of proof is called **HTTP-01**. The second one is **DNS-01**: "Put *this* text into a TXT record at `_acme-challenge.harbor.example`." You need it in two cases: for a machine that can't be reached from the internet, and for a star, `*.harbor.example`. Its price is that a program must be able to change your DNS, and whoever steals this right owns the whole domain. (There is a third one, **TLS-ALPN-01**. It needs only port 443, but [few programs know it](https://letsencrypt.org/docs/challenge-types/).)

On a normal server, everything together is two lines:

```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d www.harbor.example -d harbor.example
```

It makes the key, passes the test, installs the files, and sets up a timer for the renewal. While you are still trying things out, write `sudo certbot certonly --nginx --dry-run -d www.harbor.example`. It passes the test and saves nothing. (Without `certonly`, certbot refuses `--dry-run`.) The real authority counts. [After five failures](https://letsencrypt.org/docs/rate-limits/) it lets you wait up to 12 minutes for the next try, after five certificates for the same names up to 34 hours.

And one record in DNS says who may sign for you at all: `harbor.example. IN CAA 0 issue "letsencrypt.org"`. All other authorities then have to refuse. If you change your authority and forget this line, the new one refuses as well, and that is the fifth reason.

### Step 5: Your own authority, for your own network

The file server is called `files.harbor.internal`. No public authority will ever sign that, because nobody can prove that an internal name belongs to them. There are two ways out. Either you give internal machines names under your real domain (`files.office.harbor.example`) and use DNS-01. Or you become an authority yourself. It takes one command:

```text
files$ mkdir -p /run/netlab/office-ca; cd /run/netlab/office-ca
files$ openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes -days 3650 -subj "/CN=Office CA" \
  -addext "keyUsage=critical,keyCertSign,cRLSign" \
  -addext "nameConstraints=critical,permitted;DNS:harbor.internal" -keyout ca.key -out ca.crt
files$ openssl x509 -in ca.crt -noout -subject -issuer -dates -ext basicConstraints,nameConstraints
subject=CN = Office CA
issuer=CN = Office CA
notBefore=Dec 24 15:07:19 2026 GMT
notAfter=Dec 21 15:07:19 2036 GMT
X509v3 Basic Constraints: critical
    CA:TRUE
X509v3 Name Constraints: critical
    Permitted:
      DNS:harbor.internal
```

The long line is quickly read. `-x509` makes a certificate at once, not a request. `-newkey ec` with `ec_paramgen_curve:P-256` is the usual kind of modern key. `-nodes` means that the key file gets no password, so that a script can use it. And `keyUsage` says what the key is for: signing certificates and lists of cancelled ones, nothing else.

`subject` and `issuer` are the same: it has signed itself. This is what makes a **root**. Nobody vouches for it, so everybody has to be told to trust it.

Think for a moment about what that means. Every machine that trusts `ca.crt` believes **everything** that is signed with `ca.key`. Whoever steals this one file can pretend to be any bank in the world, for all of your sixty laptops. So there are three rules:

- **The key does not lie on a server.** Put it on a stick in the safe, or at least on a machine that has nothing else to do.
- **The authority may only sign for your own names.** That is what `nameConstraints` is for. (Try it below.)
- **It signs for a short time,** 90 days and not ten years, and a script does it.

This is the script:

```bash
#!/bin/sh
# sign.sh NAME: a key and a certificate for one machine of the office
set -e
openssl req -new -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes -subj "/CN=$1" \
  -addext "subjectAltName=DNS:$1" -addext "extendedKeyUsage=serverAuth" \
  -keyout "$1.key" -out "$1.csr" 2> /dev/null
openssl x509 -req -in "$1.csr" -CA ca.crt -CAkey ca.key -days 90 -copy_extensions copy -out "$1.crt"
```

The word `serverAuth` says what the certificate is for: a server. Macs and iPhones [refuse the certificate of a server without it](https://support.apple.com/en-us/103769), even if they trust the authority.

And now it signs twice. The second time, somebody who is not honest is sitting at the keyboard:

```text
files$ sh sign.sh files.harbor.internal
files$ openssl verify -CAfile ca.crt files.harbor.internal.crt
files.harbor.internal.crt: OK
files$ sh sign.sh www.mybank.example
files$ openssl verify -CAfile ca.crt www.mybank.example.crt
CN = www.mybank.example
error 47 at 0 depth lookup: permitted subtree violation
error www.mybank.example.crt: verification failed
```

The signature on the false bank is genuine. It is refused all the same, because this authority may not speak about banks. Without the line with `nameConstraints`, it would say `OK`. But not every program obeys this line when it stands in the root itself, because [the standard leaves that open](https://www.rfc-editor.org/rfc/rfc5280#section-6.2). curl, Python, Node.js and Go do. Java does not: it accepts the false bank. So the first rule, the key in the safe, stays the most important one.

Finally, every machine of the office has to be told. Until then it is a stranger. (The first line starts a small test server on `files`.)

```text
files$ openssl s_server -accept 8443 -cert files.harbor.internal.crt -key files.harbor.internal.key -www &
laptop$ curl https://files.harbor.internal:8443/
curl: (60) SSL certificate problem: unable to get local issuer certificate
laptop$ curl -o /dev/null -w '%{http_code}\n' --cacert /run/netlab/office-ca/ca.crt https://files.harbor.internal:8443/
200
```

To trust it for good:

| System | How |
| --- | --- |
| Ubuntu, Debian | copy `ca.crt` to `/usr/local/share/ca-certificates/office.crt`, then `sudo update-ca-certificates` |
| macOS | `sudo security add-trusted-cert -d -k /Library/Keychains/System.keychain ca.crt` |
| Windows | `certutil -addstore Root ca.crt`, or a group policy for all machines |
| **Programs that have a list of their own** | Java, Python with `certifi`, Node.js, and nearly every container. On Ubuntu also Firefox and Chrome (give them `ca.crt` in their settings). They don't ask the system |

The last line explains many hours of searching: "`curl` works, and our program says *unknown issuer*." The program looks into another list. For Node.js it is `NODE_EXTRA_CA_CERTS`, for Python `SSL_CERT_FILE` or `REQUESTS_CA_BUNDLE`, for Java `keytool`. (`REQUESTS_CA_BUNDLE` *replaces* the list. With `ca.crt` in it, the program believes your office and refuses the rest of the world. Give it the file that holds all of them, on Ubuntu `/etc/ssl/certs/ca-certificates.crt`.)

### Step 6: Renewal, and the proof that it works

A certificate that you renew by hand is a fault with a date. So let a script do it, every night. It has to do seven things, and people forget the last three:

```bash
#!/bin/sh
# renew.sh: a new certificate for the shop, if the old one has less than 30 days left
set -e
cd /run/netlab/tls
openssl s_client -connect 192.0.2.80:443 -servername shop.harbor.example < /dev/null 2> /dev/null |
  openssl x509 -noout -checkend $((30 * 86400)) && exit 0
# a new key every time, so that a stolen one dies with its certificate
openssl req -new -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes -subj "/CN=shop.harbor.example" \
  -addext "subjectAltName=DNS:shop.harbor.example" -keyout new.key -out shop.csr 2> /dev/null
openssl x509 -req -in shop.csr -CA ca.crt -CAkey ca.key -days 90 -copy_extensions copy -out shop.new
openssl verify -CAfile ca.crt shop.new     # never install something that you have not tested
mv new.key shop.key; mv shop.new shop.crt
nginx -t -q -c /run/netlab/nginx.conf
kill -HUP "$(cat /run/netlab/nginx.pid)"   # on a server of your own: systemctl reload nginx
```

```text
web$ sh renew.sh
Certificate will not expire
```

There is nothing to do. (The script asks the *server*, not the file. If the reload fails one night, the file is new already, and a script that only looks at the file would never try again.) To see it work, make the old one short on purpose. (`ask.py` is a little program that you will get further down. It asks the *server*, as a customer does.)

```text
web$ openssl x509 -req -in shop.csr -CA ca.crt -CAkey ca.key -days 20 -copy_extensions copy -out shop.crt
$ sudo ./netlab.sh reload nginx
laptop$ python3 ask.py
fine, until Jan 13 15:11:49 2027 GMT
web$ sh renew.sh
Certificate will expire
shop.new: OK
laptop$ python3 ask.py
fine, until Mar 24 15:11:52 2027 GMT
web$ sh renew.sh
Certificate will not expire
```

**A renewal that you have never seen working is only a hope.** Now you have seen it, so let `cron` start the script every night. (The page about [watching a network](/networking/services/monitoring/) shows how.) With `certbot`, the test is `sudo certbot renew --dry-run`, and `systemctl list-timers | grep certbot` shows when it runs next. The reload does not come by itself if you use certbot without its nginx part. For this, certbot has a folder. It runs every program in there after each renewal, no matter who started it:

```bash
sudo sh -c 'printf "#!/bin/sh\nsystemctl reload nginx dovecot\n" > /etc/letsencrypt/renewal-hooks/deploy/reload.sh'
sudo chmod 755 /etc/letsencrypt/renewal-hooks/deploy/reload.sh
sudo certbot renew --dry-run --run-deploy-hooks
```

Name **every** program that uses the certificate. The mail server is the one that is forgotten most often (here `dovecot`), and then the web site works and the mail says "expired". The last word of the third line matters: a plain `--dry-run` tries everything *except* these programs. (These three lines follow an example in [certbot's manual](https://eff-certbot.readthedocs.io/en/stable/using.html). The lab can't reach a real authority.)

How often? As a rule of thumb, renew when a third of the time is left. Then a fault has weeks to be noticed. In January 2027, Let's Encrypt gives certificates for 90 days, or for 45 or 6 days if you want. [From 10 February 2027 it will be 64](https://letsencrypt.org/2026/10/07/64-day-certs), and [by February 2028 45](https://letsencrypt.org/docs/cert-lifetimes/). At six days nobody will do it by hand any more, and that is the intention.

**And watch it from outside,** with something that has nothing to do with the renewal. If the machine that renews is dead, it can't tell you so. The [openssl page](/networking/tools/openssl/) has a loop for it: it asks each server every night, and complains when fewer than 14 days are left.

### Step 7: When the server asks for *your* certificate

Up to now, one side has shown its papers: the server. The visitor was anonymous, or typed a password later. But some doors are not for people at all. A backup program delivers its data every night, 40 tills report their sales, one service of a company calls another. A password in a script is a bad key for such a door: it gets copied, it is the same for years, and it is sent to whoever answers.

It works the other way round too: the *server* asks for a certificate, and the visitor proves with its private key that it is the owner. This is called **mTLS**, *mutual TLS*. The key never leaves the visitor.

You need an authority for it, and you already know how to make one. Make a **separate** one. The authority from Step 5 says who may be a *server*. This one says who may *visit*:

```text
web$ openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes -days 3650 \
  -subj '/CN=Harbor Visitors CA' -keyout visitors.key -out visitors.crt
```

And a small script, `visitor.sh`, that makes the papers for one visitor. New is only `clientAuth` in the place of `serverAuth`: with this word, the certificate can be used for visiting, and nobody can build a false server with it.

```bash
# visitor.sh NAME DAYS: a key and a certificate for one visitor
openssl req -new -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes -subj "/CN=$1" \
  -addext "extendedKeyUsage=clientAuth" -keyout "$1.key" -out "$1.csr" 2> /dev/null
openssl x509 -req -in "$1.csr" -CA visitors.crt -CAkey visitors.key -days "$2" -copy_extensions copy -out "$1.crt"
```

```text
web$ sh visitor.sh backup 30
Certificate request self-signature ok
subject=CN = backup
web$ openssl x509 -in backup.crt -noout -subject -issuer -dates -ext extendedKeyUsage
subject=CN = backup
issuer=CN = Harbor Visitors CA
notBefore=Dec 29 04:28:42 2026 GMT
notAfter=Jan 28 04:28:42 2027 GMT
X509v3 Extended Key Usage:
    TLS Web Client Authentication
```

The web server gets one more door, on port 8443. The two lines in the middle do the work. `ssl_client_certificate` is the authority that it believes, and `ssl_verify_client on` means "no papers, no entry". (The word `info` in the first change makes the log tell more. You will be glad of it in a moment.)

```text
web$ diff ../nginx.before ../nginx.conf
3c3
< error_log /run/netlab/nginx/error.log;
---
> error_log /run/netlab/nginx/error.log info;
15a16,22
>   }
>   server {
>     listen 8443 ssl; listen [::]:8443 ssl;
>     ssl_certificate /run/netlab/tls/site.crt; ssl_certificate_key /run/netlab/tls/site.key;
>     ssl_client_certificate /run/netlab/tls/visitors.crt;
>     ssl_verify_client on;
>     location / { return 200 "Hello, $ssl_client_s_dn\n"; }
$ sudo ./netlab.sh reload nginx
laptop$ cd /run/netlab/tls
laptop$ curl -sS --cert backup.crt --key backup.key https://www.harbor.example:8443/
Hello, CN=backup
```

`--cert` and `--key` are the papers of the visitor. The server doesn't only let it in, it also knows *who* it is: `CN=backup`. (In the lab, all machines see the same folder. In real life, you make the key on the visitor's machine, and only the request travels.)

**The three refusals.** All three are good news for security, and all three will reach you as "it doesn't work". First, no papers at all:

```text
laptop$ curl -sS https://www.harbor.example:8443/
<center><h1>400 Bad Request</h1></center>
<center>No required SSL certificate was sent</center>
<hr><center>nginx/1.24.0 (Ubuntu)</center>
web$ tail -n 1 ../nginx/error.log
2026/12/29 04:28:48 [info] 46438#46438: *2 client sent no required SSL certificate while reading client request head …
```

Second, papers from somebody else. This visitor also calls itself `backup`, but it has signed its own certificate. (Made with the first command of this step, with other names: `-subj '/CN=backup' -keyout own.key -out own.crt`.)

```text
laptop$ openssl x509 -in own.crt -noout -subject -issuer
subject=CN = backup
issuer=CN = backup
laptop$ curl -sS --cert own.crt --key own.key https://www.harbor.example:8443/
<center><h1>400 Bad Request</h1></center>
<center>The SSL certificate error</center>
<hr><center>nginx/1.24.0 (Ubuntu)</center>
web$ tail -n 1 ../nginx/error.log
2026/12/29 04:28:51 [info] 46438#46438: *3 client SSL certificate verify error: (18:self-signed certificate) while r …
```

Third, papers that have run out (the `0` made them invalid at once):

```text
web$ sh visitor.sh old 0; openssl x509 -in old.crt -noout -dates; date -u
notBefore=Dec 29 04:28:53 2026 GMT
notAfter=Dec 29 04:28:53 2026 GMT
Tue Dec 29 04:28:53 UTC 2026
laptop$ curl -sS --cert old.crt --key old.key https://www.harbor.example:8443/
<center><h1>400 Bad Request</h1></center>
<center>The SSL certificate error</center>
<hr><center>nginx/1.24.0 (Ubuntu)</center>
web$ tail -n 1 ../nginx/error.log
2026/12/29 04:28:56 [info] 46438#46438: *4 client SSL certificate verify error: (10:certificate has expired) while r …
```

(The HTML around the words is left out.) Compare the last two answers: for the visitor, they are **exactly the same**, `The SSL certificate error`. Only the log of the server knows the difference: `self-signed certificate` here, `certificate has expired` there. So the visitor's side can't solve this alone. Ask for the line in the server's log. (It is only there with the word `info` from above. At its normal level, nginx writes nothing about such a visitor, and you only find a `400` in `access.log`.)

Other servers don't answer with a page. They hang up during the greeting, and then the words come from TLS. The same three visitors, at a small test server that `openssl` itself has inside (`openssl s_server -accept 9443 -cert site.crt -key site.key -CAfile visitors.crt -Verify 1 -verify_return_error -www`):

```text
laptop$ curl -sS https://www.harbor.example:9443/
curl: (56) OpenSSL SSL_read: OpenSSL/3.0.13: error:0A00045C:SSL routines::tlsv13 alert certificate required, errno 0
laptop$ curl -sS --cert own.crt --key own.key https://www.harbor.example:9443/
curl: (56) OpenSSL SSL_read: OpenSSL/3.0.13: error:0A000418:SSL routines::tlsv1 alert unknown ca, errno 0
laptop$ curl -sS --cert old.crt --key old.key https://www.harbor.example:9443/
curl: (56) OpenSSL SSL_read: OpenSSL/3.0.13: error:0A000415:SSL routines::sslv3 alert certificate expired, errno 0
```

`certificate required` means "you have shown nothing", `unknown ca` "I don't know who signed this", `certificate expired` speaks for itself. (The `sslv3` in it is only an old name inside the program.) And there is a fourth message that doesn't come from the server at all:

```text
laptop$ curl -sS --cert backup.crt --key old.key https://www.harbor.example:8443/
curl: (58) unable to set private key file: 'old.key' type PEM
```

The key doesn't belong to the certificate. curl has noticed this by itself. It has called, but it has hung up before the greeting. In the server's log stands only `client closed connection while SSL handshaking`.

You can also ask a server whether it wants papers, and from whom, before you have any:

```text
laptop$ openssl s_client -connect www.harbor.example:8443 < /dev/null 2> /dev/null | grep -A2 -i "acceptable client"
Acceptable client certificate CA names
CN = Harbor Visitors CA
laptop$ openssl s_client -connect www.harbor.example:443 < /dev/null 2> /dev/null | grep -i "client cert"
No client certificate CA names sent
```

The second one is the normal web site. It asks nobody.

**Who you are is not what you may do.** Every certificate from your authority opens this door, also the one for the coffee machine. So the server needs a list as well. In nginx it is a `map` at the top of the `http` block, and a line in the new `server` block:

```text
web$ grep -n welcome ../nginx.conf
6:  map $ssl_client_s_dn $welcome { default 0; "CN=backup" 1; "CN=till-7" 1; }
23:    if ($welcome = 0) { return 403; }
$ sudo ./netlab.sh reload nginx
laptop$ curl -sS --cert backup.crt --key backup.key https://www.harbor.example:8443/
Hello, CN=backup
laptop$ curl -sS --cert till-9.crt --key till-9.key https://www.harbor.example:8443/ | head -n 2
<html>
<head><title>403 Forbidden</title></head>
```

`till-9` has good papers, and isn't on the list: 403. This list is also your emergency brake. **If a visitor is stolen**, take its name off, reload, and it is out within a second, although its certificate is good for another month.

**What goes wrong in the long run** is always the same: the visitor's certificates expire, all on one day, because all were made on one day, and nobody watches them. Your check from outside only sees the *server's* one. So give the visitors' certificates short lives and a renewal by script from the first day, and write the date of each one into a list that you check.

### Somebody else has a certificate with your name

Any authority in the world can sign a certificate for `www.harbor.example`. Yours is one, and there are dozens of others that browsers believe. If a stranger gets into your DNS or your web server for one hour, they can pass the test from Step 4, and then they hold a real certificate with your name. Nothing on your servers changes, and your check says that all is well. How would you ever know?

There is a public book for it. The large browsers accept a certificate only if it has been entered into public lists, the **Certificate Transparency logs** (short: *CT logs*). Nobody can take an entry out again. So you can read what has been signed for your name. The best known search page is [crt.sh](https://crt.sh), and it can be asked by a program. This is a real domain, the one of the office that gives out the world's IP addresses:

```text
$ curl -s 'https://crt.sh/?q=iana.org&output=json&exclude=expired' |
    jq -r '.[] | [.not_before[0:10], .not_after[0:10], .issuer_name, .common_name] | join("  ")' | sort -u
2025-12-06  2027-01-05  C=GB, O=Sectigo Limited, CN=Sectigo Public Server Authentication CA OV R36  *.iana.org
```

(Recorded in December 2026, on the internet and not in the lab. The page is run by an authority, Sectigo, for everybody, and is often busy. Then it sends an error page, and `jq` complains. Try again after a minute.)

One certificate, from one authority. You read such a list with one question: **do I know each line?** An authority that you have never used, or a name that you have never ordered, such as `login-harbor.harbor.example`, is an alarm. First think of the innocent ones: a colleague has tried something, or a service that runs your newsletter or your shop has ordered a certificate for its part. That is common, and somebody in the company knows it.

If nobody knows it:

1. **Somebody had power over your name.** So look there first: the login at your registrar and at your DNS provider, new records, new people. [Trust the Name](/networking/services/trust-the-name/) shows how.
2. **Ask the authority to revoke it.** Each one has an address for this. You must prove that the name is yours. For a certificate that the owner never allowed, the rules give them one day.
3. **Make the way narrower** with the `CAA` record from Step 4. It shuts out all other authorities. It doesn't stop a stranger who goes to *yours*, because Let's Encrypt signs for everybody who passes the test. For that, the record can [name your account](https://letsencrypt.org/docs/caa/) as well: `0 issue "letsencrypt.org; accounturi=https://acme-v02.api.letsencrypt.org/acme/acct/1234567890"`. (`sudo certbot show_account` tells you yours.)

And let somebody watch for you, because nobody reads a list every morning. There are services that send you a mail for every new certificate with your name. Several are free. Search for "certificate transparency monitoring", and try it out: order a certificate for a test name, and see whether the mail comes.

One more consequence: **every name in a certificate is public for ever.** Whoever wants to know which machines you have only has to read this book. `backup-old.harbor.example` tells a stranger where to look. If you don't want that, use one certificate with a star for the internal names, or your own authority, which writes in no public book.

### If the key gets out

A backup was public, a laptop was stolen, somebody has pushed `shop.key` to a public repository. In this order:

1. **Make a new key,** a new request, a new certificate, and install it. The old certificate can stay in use for this hour. It is better than none.
2. **Revoke the old one** at the authority. In certbot's folder `live/` lies the new one by now, so take the old one from the archive: `sudo certbot revoke --cert-path /etc/letsencrypt/archive/shop.harbor.example/cert1.pem --reason keyCompromise --no-delete-after-revoke`. (The number grows with each renewal. Without the last word, certbot offers to delete *all* versions, and the new one would be gone too.) It then stands on a list of the invalid ones. But don't rely on it. Many programs never look at this list, and that is the real reason for the short lifetimes: a stolen certificate dies by itself.
3. **How did it get out?** If you don't know, the new key will go the same way.

A renewal *with the same key* would not help here at all. The thief's key would fit the new certificate as well.

## Practise

### Five ways to fail at the renewal

This script builds `https://shop.harbor.example` and hides one of five faults in it. Each is one that really happens. Save it as `hide-cert.sh` next to `netlab.sh`, and run it with `sudo bash hide-cert.sh`:

```bash
#!/bin/bash
# hide-cert.sh: builds https://shop.harbor.example, and hides one of five faults in it
./netlab.sh fix > /dev/null 2>&1
cd /run/netlab/tls || exit
new() { openssl genpkey -algorithm EC -pkeyopt ec_paramgen_curve:P-256 -out shop.key; }
sign() { openssl x509 -req -in shop.csr -CA "$1.crt" -CAkey "$1.key" -days "$2" $3 -out shop.crt; }
reload() { kill -HUP "$(cat /run/netlab/nginx.pid)"; sleep 1; }
{
  new
  openssl req -new -key shop.key -subj /CN=shop.harbor.example \
    -addext subjectAltName=DNS:shop.harbor.example -out shop.csr
  sed -i '$d' ../nginx.conf
  echo '  server { listen 443 ssl; listen [::]:443 ssl; server_name shop.harbor.example;
    ssl_certificate /run/netlab/tls/shop.crt; ssl_certificate_key /run/netlab/tls/shop.key;
    root /run/netlab/www; } }' >> ../nginx.conf
  copy="-copy_extensions copy"
  case $((RANDOM % 5)) in
  0) sign ca -1 "$copy"; reload; sign ca 90 "$copy" ;;
  1) sign ca -1 "$copy"; reload; sign ca 90 "$copy"; new ;;
  2) openssl req -x509 -newkey rsa:2048 -nodes -days 99 -subj "/CN=Harbor Lab CA" -keyout x.key -out x.crt
     sign x 90 "$copy"; reload ;;
  3) sign ca 90; reload ;;
  4) cp site.crt shop.crt; cp site.key shop.key; reload ;;
  esac
} > /dev/null 2>&1
echo "The shop does not work."
```

You also need a customer who is as strict as a browser. Save it as `ask.py` in the same folder:

```python
# ask.py: opens the shop as a program does, and says what it thinks of the certificate
import socket, ssl

context = ssl.create_default_context()
context.hostname_checks_common_name = False     # only the list of names counts, as in a browser
try:
    with context.wrap_socket(socket.create_connection(("192.0.2.80", 443)),
                             server_hostname="shop.harbor.example") as s:
        print("fine, until", s.getpeercert()["notAfter"])
except ssl.SSLError as error:
    print("refused:", getattr(error, "verify_message", error))
```

```bash
sudo ./netlab.sh run laptop python3 $PWD/ask.py
```

1. What does the customer say? Which of the four questions was answered with "no"?
2. What does the *server* show, and what is in the *file*? Compare the two (`-serial` and `-enddate` are enough).
3. Say what has happened, then repair it. The request `shop.csr` and the authority are in `/run/netlab/tls`.
4. Prove it with `ask.py`.

<details class="solution" markdown="1">
<summary>The five faults</summary>

**"certificate has expired", and the reload heals it.** The server and the file do not show the same:

```text
laptop$ openssl s_client -connect 192.0.2.80:443 -servername shop.harbor.example </dev/null 2>/dev/null | openssl x509 -noout -serial -enddate
serial=1CA82F1A2C0A1C5613AB5581F69619B7EBF14594
notAfter=Dec 23 15:13:20 2026 GMT
web$ openssl x509 -in /run/netlab/tls/shop.crt -noout -serial -enddate
serial=1CA82F1A2C0A1C5613AB5581F69619B7EBF14595
notAfter=Mar 24 15:13:22 2027 GMT
$ sudo ./netlab.sh reload nginx
laptop$ python3 ask.py
fine, until Mar 24 15:13:22 2027 GMT
```

It was renewed, and nobody told nginx. This is the most frequent one of all.

**"certificate has expired", and the reload does not heal it.** The picture looks the same as before: a good file, an old certificate at the server. But this time, the reload complains:

```text
$ sudo ./netlab.sh reload nginx
nginx: … SSL_CTX_use_PrivateKey("/run/netlab/tls/shop.key") failed (SSL: … key values mismatch)
netlab: nginx keeps its old settings
```

Certificate and key do not belong together. Somebody has made a new key *after* the certificate had been signed. The two sums from step 2 would have shown it. If the old key is gone, there is only one way: a new request with the new key, and a new signature.

```text
web$ cd /run/netlab/tls
web$ openssl req -new -key shop.key -subj /CN=shop.harbor.example -addext subjectAltName=DNS:shop.harbor.example -out shop.csr
web$ openssl x509 -req -in shop.csr -CA ca.crt -CAkey ca.key -days 90 -copy_extensions copy -out shop.crt
$ sudo ./netlab.sh reload nginx
```

Think about what would have happened with a *restart* instead of a reload: nginx would not have started at all, and all other sites on this machine would have been gone too.

**"unable to get local issuer certificate".** The issuer is unknown. But look at who it is:

```text
laptop$ openssl s_client -connect 192.0.2.80:443 -servername shop.harbor.example </dev/null 2>/dev/null | grep 'Verify return\|issuer'
issuer=CN = Harbor Lab CA
Verify return code: 21 (unable to verify the first certificate)
web$ openssl verify -CAfile ca.crt shop.crt
error 20 at 0 depth lookup: unable to get local issuer certificate
```

"Harbor Lab CA" is the right name! And still it is not the authority that the laptop knows. A name can be written into any certificate. What counts is the key behind it. Somebody has created the authority a second time, with the same name and a new key. In real life this happens when a CA is "quickly set up again" after a crash. The repair: sign with the real one. (Or, if the real key is lost, hand out the new `ca.crt` to every machine. That is an expensive afternoon, and the reason for the copy in the safe.)

**"Hostname mismatch", and curl finds nothing wrong.**

```text
laptop$ curl --resolve shop.harbor.example:443:192.0.2.80 https://shop.harbor.example/
<h1>Harbor</h1>
web$ openssl x509 -in shop.crt -noout -subject -ext subjectAltName
No extensions in certificate
subject=CN = shop.harbor.example
```

The list of names is missing. `-copy_extensions copy` was forgotten when it was signed. curl and many programs then fall back on the old field `CN`, and are content. Browsers have not done this for years, and programs written in Go refuse as well. So you test with curl, everything is fine, and the customers call. Sign it once more, with the list.

**"Hostname mismatch", and curl complains too.**

```text
web$ openssl x509 -in shop.crt -noout -subject -ext subjectAltName
subject=CN = www.harbor.example
X509v3 Subject Alternative Name:
    DNS:www.harbor.example, DNS:harbor.example, DNS:web.harbor.example
```

A perfectly good certificate, for another site. Somebody has copied the wrong two files. The key has been overwritten as well, so make everything anew: key, request, signature, reload.

</details>

### Three more

<details class="check">
<summary>A supplier writes: "For your certificate, please send us the CSR and the private key." What do you send?</summary>
<p>The CSR, and nothing else. The request contains the public half and the name, and that is enough for a signature. Whoever asks for the private key either does not know what they are doing, or knows it very well.</p>
</details>

<details class="check">
<summary><code>certbot renew</code> has worked for two years, and since the move to the new server it says "Timeout during connect". The site opens in your browser with https. Where do you look?</summary>
<p>At port 80, from outside, over IPv4 <em>and</em> IPv6. The test begins there, and your browser goes straight to 443. On the new server, somebody has opened only 443 in the firewall. Or an old AAAA record still leads to the old machine: your browser takes IPv4 when IPv6 is silent, and hides it from you.</p>
</details>

<details class="check">
<summary>Your company has 40 internal web pages with warnings, and everybody clicks them away. You may spend one day on it. What do you build?</summary>
<p>One authority with <code>nameConstraints</code> for the internal names, its key in the safe or on a machine of its own. Its certificate on all computers with the tool that manages them anyway. Then <code>sign.sh</code> and <code>renew.sh</code> for each server, and the nightly check from outside. After that, a warning <em>means</em> something again, and this is the real gain.</p>
</details>

## Check yourself

<details class="check">
<summary>A partner writes: "Your interface says <em>The SSL certificate error</em>. Our certificate is valid, we have checked it." What do you do?</summary>
<p>Look at your own log at this minute, because the answer to the visitor is the same for every reason. <code>certificate has expired</code>: they have checked the wrong file, or their program still has the old one in memory. <code>self-signed</code> or <code>unable to get local issuer certificate</code>: it comes from an authority that you don't have in <code>ssl_client_certificate</code>. No line at all: look whether <code>error_log</code> is set to <code>info</code>, and whether <code>access.log</code> has a 400 from them. Nothing there either: they never reached this server.</p>
</details>

<details class="check">
<summary>In the public log you find a certificate for <code>news.harbor.example</code>, from an authority that you have never used. Is this an attack?</summary>
<p>Perhaps not. Ask who sends the newsletter: such services often order a certificate for the name that you have pointed at them. Look where <code>news</code> leads in your DNS. If it is a CNAME to a service that you know, write it into your list. If nobody knows it, or if the service was cancelled long ago, treat it as an alarm.</p>
</details>

<details class="check">
<summary>Which file may you put on a public web page without any danger: <code>shop.key</code>, <code>shop.csr</code>, <code>shop.crt</code>, <code>ca.crt</code>, <code>ca.key</code>?</summary>
<p><code>shop.csr</code>, <code>shop.crt</code> and <code>ca.crt</code>. Every visitor gets the certificate anyway. The two <code>.key</code> files never, and <code>ca.key</code> is by far the worse of the two: with <code>shop.key</code> somebody can pretend to be the shop, with <code>ca.key</code> they can pretend to be anybody.</p>
</details>

<details class="check">
<summary>You have renewed the certificate. Name the two places at which you can look at its date, and which one counts.</summary>
<p>The file on the disk and the answer of the server. The second one counts, because that is what the customers see. If they differ, a reload is missing, or a reload has failed.</p>
</details>

<details class="check">
<summary>Why are short lifetimes a gain for security, although they make more work?</summary>
<p>A stolen key is only useful as long as its certificate is valid, and the lists of revoked ones are hardly read by anybody. And they force you to automate the renewal. What happens every few weeks by itself has been practised. What happens once in two years is always a surprise.</p>
</details>
