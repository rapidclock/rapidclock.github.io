---
title: "TLS and certificates"
description: How two strangers agree on a secret while everyone listens, how a certificate proves a name, and what each browser warning really says.
level: Intermediate
time: 30 min
prereqs:
  - /networking/transport/tcp-connections/
  - /networking/services/dns/
next:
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

A listener has heard both halves, and cannot do anything with them. For that they would need one of the secrets. This is called a **key exchange**, or Diffie-Hellman after two of its inventors.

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

Most of them do not sign themselves. The key of the **root** certificate lies in a safe. With it, the CA signs the certificate of an **intermediate**, and this one signs the certificates of web sites. So there is a **chain**: site, intermediate, root. The server must send all of it except the root. You have the root already.

### Step 5: Four questions

Your browser now asks:

1. **Is it for this name?** The name you typed must stand in the certificate.
2. **Is it still valid?** Every certificate has a start and an end date.
3. **Does the chain lead to someone I trust?**
4. **Does the server own the key?** Its signature over this connection has to be right. A certificate is public, and anyone can copy it. The private key is what counts.

One "no", and there is no connection. Every browser warning is one of these four answers. If you know them, you know where to look.

### Step 6: One round trip

In TLS 1.3 all this fits into a single round trip. The browser sends its half straight away in the first message (**ClientHello**), together with the name it wants. The server replies with its half, and everything after that is already encrypted: the certificate, the signature, and "finished". The browser checks, and sends the first question.

The name stands in the first message in readable form. This is called **SNI** (server name indication), and it is necessary because one address may serve a thousand web sites with a thousand certificates. It also means that somebody listening sees *which* site you visit, though not what you do there. A newer extension, Encrypted Client Hello, hides it, but in 2026 many sites do not offer it yet.

## What people get wrong

- **"The padlock means that the site is honest."** It means that you are talking to the owner of this name. Fraudsters have names and certificates too.
- **"SSL and TLS are two different things."** SSL is the old name. The versions called SSL are broken and have been switched off. Today it is TLS 1.2 and 1.3.
- **"The certificate contains the secret."** It is public. The secret is the private key, a different file.
- **"It works in my browser, so the chain is complete."** Browsers often find a missing intermediate on their own. `curl` and most programs do not.
- **"Clicking the warning away is harmless on the inside network."** It teaches everyone to click it away. Make your own CA and let your machines trust it.

## Try it yourself

{% include viz.html type="message-ladder" group="tls" title="A handshake, and one that fails" %}

1. Which of the messages could a listener read?
2. When does the server know that the laptop has its half, and what can it calculate from then on?
3. In the second conversation, find the message at which it fails. Who stops it?

## See it for real

`openssl s_client` opens a TLS connection and tells you what was agreed:

```text
laptop$ openssl s_client -connect www.harbor.example:443 -CAfile ca.crt -brief </dev/null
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

`X25519` is the kind of key exchange, `RSA-PSS` the kind of signature. Who vouches for what is in the certificate:

```text
laptop$ openssl s_client -connect www.harbor.example:443 </dev/null 2>/dev/null | openssl x509 -noout -subject -issuer -dates -ext subjectAltName
subject=CN = www.harbor.example
issuer=CN = Harbor Lab CA
notBefore=Dec 22 23:11:11 2026 GMT
notAfter=Mar 22 23:11:11 2027 GMT
X509v3 Subject Alternative Name:
    DNS:www.harbor.example, DNS:harbor.example, DNS:web.harbor.example
```

Only the last line counts for the name. Browsers have ignored the CN in `subject` for years.

Now the answers "no". The lab has its own CA, which the laptop does not know at first:

```text
laptop$ curl -sS https://www.harbor.example/
curl: (60) SSL certificate problem: unable to get local issuer certificate
```

Trusted, but called by its address instead of its name:

```text
laptop$ curl -sS --cacert ca.crt https://192.0.2.80/
curl: (60) SSL: no alternative certificate subject name matches target host name '192.0.2.80'
```

And after `break expired-cert`:

```text
laptop$ curl -sS --cacert ca.crt https://www.harbor.example/
curl: (60) SSL certificate problem: certificate has expired
```

In all three cases the network was fine: DNS, TCP and the port. You can tell by the fact that there was a certificate to complain about.

What a listener sees is this. The times show the round trips, one for TCP and one for TLS:

```text
laptop$ tshark -i eth0 -f 'tcp port 443'
    1   0.000000 laptop → web TCP 94 49026 → 443 [SYN]
    2   0.026531 web → laptop TCP 94 443 → 49026 [SYN, ACK]
    4   0.096155 laptop → web TLSv1 603 Client Hello (SNI=www.harbor.example)
    6   0.146675 web → laptop TLSv1.3 1501 Server Hello, Change Cipher Spec, Application Data, Application Data, Application Data, Application Data
    8   0.272578 laptop → web TLSv1.3 166 Change Cipher Spec, Application Data
    9   0.295340 laptop → web TLSv1.3 172 Application Data
   10   0.307440 laptop → web TLSv1.3 151 Application Data
   11   0.309030 web → laptop TLSv1.3 389 Application Data
```

(I have shortened the addresses and the TCP details.) After the first two messages everything is called `Application Data`. Even the certificate is hidden in there.

The name in the first message is the only thing that a listener can read. That is enough for a firewall that wants to block certain sites, and for a detective.

## Build it by hand

You will build the key exchange, signatures, certificates and the browser's check. Then a crook will try to get in, three times. It is about 90 lines. The numbers are far too small for real use, and the idea is the same.

### Build 1: A half in public

```python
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
- The missing intermediate produces the message that you will see most often in real life.
- The last crook has a perfect certificate, because it is a copy. The signature gives them away.
- **Break it on purpose:** remove the check of `proof` in `connect`, so that it only looks at the verdict. The crook with the stolen copy is now connected, and nobody has noticed anything.

### Take it further

1. Put a man in the middle: a server that makes one key exchange with the browser and another with the real server, and passes on the certificate. At which line does it fail?
2. Real certificates may contain `*.harbor.example`. Which names match? (One part only: `a.harbor.example` does, `a.b.harbor.example` does not.)
3. A key is stolen today, and the certificate is valid for another 80 days. What can the CA do? Read up on revocation, and on why certificates are becoming shorter and shorter.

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

| What you see | Likely cause | What to do |
| --- | --- | --- |
| `certificate has expired` | Nobody renewed it, or your clock is wrong | `openssl x509 -noout -dates`; then `date` |
| `unable to get local issuer certificate` | The server does not send the intermediate, or it is a private CA | `s_client -showcerts`: how many certificates come? |
| Name does not match | Wrong certificate, or the server does not know the name and shows its default | Try with and without `-servername` |
| `wrong version number` | The port does not speak TLS | `curl http://` on the same port |
| `handshake failure`, `no shared cipher` | One side is very old | `s_client -tls1_2`, `-tls1_3` |
| Connected, and then silence before the certificate | Large packets get lost on the way (MTU) | [Path MTU](/networking/ip/the-ip-packet/) |
| Fine outside the company, a strange issuer inside | A filter that opens TLS and signs again | Look at `issuer` |

Expiry is the most common of all. Renewal should run automatically, and something else should warn you if fewer than 14 days are left. Two independent things, because the first one will fail silently one day.

## Check yourself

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
