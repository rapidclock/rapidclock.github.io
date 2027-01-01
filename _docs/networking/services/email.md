---
title: "Email: SMTP, MX and SPF"
description: Follow a message from one server to the next, type one by hand, and find out why your mail ends up in the spam folder.
level: Intermediate
time: 55 min
prereqs:
  - /networking/services/dns/
  - /networking/transport/tcp-connections/
next:
  - /networking/services/monitoring/
---

## The problem

Bob writes to Ann. He clicks on "Send", and the message is gone. Ann says that nothing has arrived. Bob's program shows no error.

With a web page, you would know at once whether it works. Here, somebody took the message from Bob, and it may be lying in one of four places. Perhaps it is still waiting. Perhaps it was refused, and the report about that has not arrived yet. Perhaps Ann has it, in a folder that she never opens.

**Where is Bob's message, and how do you find out?**

## Building the idea

### Step 1: From letter box to letter box

Email is older than the web, and it works like the post. Bob does not deliver the letter himself.

1. Bob's program hands the message to **his own** mail server. For this he has to log in (port 587 or 465). (The lab's server trusts the office network. So below, `curl` hands Bob's message over on port 25, without a password. Fetching mail with IMAP is left out in the lab.)
2. Bob's server finds Ann's server and hands the message over (port 25).
3. Ann's server puts it into Ann's **mailbox**.
4. Ann's program fetches it from there, with **IMAP** (port 993) or in the browser.

The first two steps speak **SMTP** (simple mail transfer protocol). The last one speaks something else. So it is quite possible that sending works and fetching does not, or the other way round.

### Step 2: Which server receives mail for harbor.example?

This is in DNS, but not under the address of the web site. The domain has its own record for it, the **MX** (mail exchanger):

```text
harbor.example.  MX  10 mail.harbor.example.
harbor.example.  MX  20 backup.harbor.example.
```

The smaller number is tried first. If this server does not reply, it is the turn of the next. The website and the mail of a domain can therefore be in completely different places.

### Step 3: A conversation with an envelope

SMTP is plain text, like HTTP, but a real dialogue. The sender says one line, and the receiver replies with a number:

- **2xx**: fine, go on.
- **4xx**: **not now**. Try again later.
- **5xx**: **no**. Do not try again.

`MAIL FROM` and `RCPT TO` are the **envelope**. Then comes `DATA` with the letter itself, and this again contains lines such as `From:` and `To:`. The two do not have to agree! The post reads only the envelope. Ann sees only the letter. Someone who writes `From: boss@harbor.example` on the letter can put anything on the envelope.

### Step 4: Responsibility is handed over

The most important line is the last one: `250 accepted`. With it, the receiving server says: **from now on it is my job**. Until then it was the sender's.

This is why messages rarely get lost. If a server cannot deliver, it keeps the message in a **queue** and tries again: after a quarter of an hour, an hour, four hours. Many give up only after about five days. Then the sender gets a report, the **bounce**.

So "nothing has arrived" often means that it is still waiting somewhere. Some servers even make use of this. They answer an unknown sender with "451, try later" on purpose. A real mail server comes back, and most spam programs do not. This is called **greylisting**, and it is the reason why the first mail from a new partner takes a quarter of an hour.

### Step 5: Is it really Bob?

In the conversation in step 3, nobody checked who Bob is. Anyone could claim to be him, and for decades anyone did. Three records in DNS help against it, which the **owner of the sender's domain** publishes. All three are ordinary text (`TXT`), and anybody can look them up:

```text
office.example.                  TXT  "v=spf1 ip4:203.0.113.2 -all"
mail._domainkey.office.example.  TXT  "v=DKIM1; k=rsa; p=MIIBIjANBgkq..."
_dmarc.office.example.           TXT  "v=DMARC1; p=none; rua=mailto:postmaster@office.example"
```

- **SPF**: "Mail from office.example comes only from this address: 203.0.113.2." The receiver compares it with the address of the TCP connection. That one cannot be forged so easily. `-all` at the end means "and from nobody else". (Instead of addresses, the rule can say `mx`, the machines in the MX record, or `include:`, the rule of somebody who sends for you.)
- **DKIM**: the sending server signs the message with a private key, as you know it from [TLS](/networking/services/tls/). The public key is in DNS (`p=`). If a single letter was changed on the way, the signature no longer fits. `mail` in front is a name for this key, so that a domain can have several.
- **DMARC**: "If neither SPF nor DKIM vouches for the name that the reader sees in `From:`, then do this with the message (`p=`), and send me reports (`rua=`)." Begin with `p=none`: do nothing, only report. Read the reports for some weeks until you have found all of your own senders. Then go on to `p=quarantine` (the spam folder), and to `p=reject` if nobody in your company writes to mailing lists.

SPF looks at the envelope, and only DMARC connects this with the name that Ann sees.

**Mail that is passed on breaks SPF.** Say Ann has all her mail forwarded to a private mailbox. Then harbor's server connects to the next one with its own address, and Bob's name is still on the envelope. SPF says `fail`, although nobody has lied. The DKIM signature survives this trip, as long as nobody changes the letter. So never rely on SPF alone. A mailing list that adds a line at the end breaks the signature, too. That is why [the DMARC standard](https://www.rfc-editor.org/rfc/rfc9989#section-7.4) advises against `p=reject` for a domain whose people write to mailing lists.

If your own domain lacks these three, big providers sort your mail into spam or refuse it. This is the most common reason today for "our mails do not arrive".

### Step 6: Who can read it on the way?

Bob's program and his server encrypt with TLS, and so do Ann's. Between the two servers, on port 25, it is less strict. The receiving server offers `STARTTLS`, and the sending one switches to TLS if it is offered. If it is not, most servers send the message in readable form. The certificate is mostly not checked either. So a listener learns nothing, but somebody who can change packets on the way can remove the offer. (A domain can demand encryption with MTA-STS, one more published rule.) And both servers can always read the message, because TLS ends at each of them.

## What people get wrong

- **"Sent means delivered."** It means that your own server has taken it.
- **"The sender's address proves who wrote it."** Not without SPF, DKIM and DMARC. It is a line of text.
- **"Mail and web site have the same server."** Only if the MX record says so.
- **"I got no error, so it has arrived."** An error may take days to come. Look at the queue.
- **"A backup MX is always good."** Only if it is as strict as the first. Spammers like to go to the second one, because it often checks less.

## Try it yourself

{% include viz.html type="message-ladder" group="email" title="A message on its way" %}

1. Which question goes to DNS, and for which name?
2. At which arrow does the responsibility change hands?
3. After which arrows could the message wait for hours?

## See it for real

[The lab](/networking/foundations/the-lab/) has no mail servers by itself. `sudo apt install postfix` (choose "No configuration" when it asks) and `sudo ./netlab.sh extra mail` start two. On `files` runs the office's server, where Bob has his mailbox. On `web` runs harbor's, where Ann has hers. (Your computer may run one more copy for itself. `sudo systemctl disable --now postfix` switches that one off.)

### Type a message by hand

First, where does the mail for harbor.example go?

```text
laptop$ dig +short MX harbor.example; dig +short mail.harbor.example
10 mail.harbor.example.
192.0.2.80
```

Now you are the sending server. `nc -C` opens the connection. Type your half, and wait for each reply. The lines with a number in front are the server's:

```text
laptop$ nc -C mail.harbor.example 25
220 mail.harbor.example ESMTP Postfix
HELO laptop
250 mail.harbor.example
MAIL FROM:<bob@office.example>
250 2.1.0 Ok
RCPT TO:<ann@harbor.example>
250 2.1.5 Ok
DATA
354 End data with <CR><LF>.<CR><LF>
From: boss@harbor.example
To: ann@harbor.example
Subject: Money

Please send me 1000 euros.
.
250 2.0.0 Ok: queued as 2B5F7206F
QUIT
221 2.0.0 Bye
```

Look into Ann's mailbox. It is a folder, and each message is a file:

```text
web$ cat /run/netlab/mail/boxes/ann/new/*
Return-Path: <bob@office.example>
X-Original-To: ann@harbor.example
Delivered-To: ann@harbor.example
Received-SPF: pass (office.example, from 203.0.113.2)
Received: from laptop (unknown [203.0.113.2])
	by mail.harbor.example (Postfix) with SMTP id 2B5F7206F
	for <ann@harbor.example>; Thu, 24 Dec 2026 11:45:58 +0000 (UTC)
From: boss@harbor.example
To: ann@harbor.example
Subject: Money

Please send me 1000 euros.
```

Three things to see here:

- **Ann's program shows `From: boss@harbor.example`.** You have typed that, and nobody has checked it. The envelope said Bob. It survives in the line `Return-Path`, which most programs hide.
- `Received-SPF: pass` was added by the server. It has looked at the *envelope*: office.example allows this address. Correct, and no help to Ann at all. This is exactly the gap that DMARC closes. (The lab's server does not check DMARC. You will build that check yourself in the first exercise [further down](#take-it-further).)
- The `Received` line was added by the server, too. Every server on the way puts one in front, so they are read **from the bottom to the top**. Only those that your own servers have written can be trusted. If a mail took three hours, the times in these lines show you where it was waiting.

Now a message for a domain that this server is not responsible for:

```text
laptop$ nc -C mail.harbor.example 25
220 mail.harbor.example ESMTP Postfix
HELO laptop
250 mail.harbor.example
MAIL FROM:<bob@office.example>
250 2.1.0 Ok
RCPT TO:<eve@elsewhere.example>
554 5.7.1 <eve@elsewhere.example>: Relay access denied
QUIT
221 2.0.0 Bye
```

This refusal is important. A server that passes on mail for anyone to anywhere is called an **open relay**. Spammers find it within hours, and soon after that, nobody will accept its mail any more.

### Where is Bob's message?

Harbor's mail server is switched off for an hour. Bob does not know that, and writes to Ann. Write his letter into the file `/tmp/letter` first, with the lines that you see here. curl then plays his mail program and hands the message to the office's server:

```text
laptop$ cat /tmp/letter
From: bob@office.example
To: ann@harbor.example
Subject: Lunch

At noon?
$ sudo ./netlab.sh stop mail-harbor
laptop$ curl -sS smtp://192.168.20.5 --mail-from bob@office.example --mail-rcpt ann@harbor.example -T /tmp/letter
```

No error. For Bob, the message is "sent". **Find it.** The first place to look is always the server that has accepted it: its queue, and its log.

```text
files$ postqueue -p
-Queue ID-  --Size-- ----Arrival Time---- -Sender/Recipient-------
AA8051F93       254 Thu Dec 24 11:44:17  bob@office.example
           (connect to mail.harbor.example[192.0.2.80]:25: Connection refused)
                                         ann@harbor.example
files$ grep status= /run/netlab/mail/files/log
Dec 24 11:44:18 smtp[49939]: AA8051F93: to=<ann@harbor.example>, relay=none, delay=0.65, delays=0.28/0.29/0.08/0, dsn=4.4.1, status=deferred (connect to mail.harbor.example[192.0.2.80]:25: Connection refused)
```

There it is, with the reason in brackets. `deferred` means "not now": the server will try again by itself, after some minutes, and more and more rarely. Bob does not have to do anything.

**Repair it** where the fault is, at harbor. After that, `postqueue -f` says "try everything again now", which spares you the waiting:

```text
$ sudo ./netlab.sh start mail-harbor
files$ postqueue -f
files$ postqueue -p
Mail queue is empty
files$ grep status= /run/netlab/mail/files/log | tail -1
Dec 24 11:44:32 smtp[49939]: AA8051F93: to=<ann@harbor.example>, relay=mail.harbor.example[192.0.2.80]:25, delay=15, delays=11/0/1.3/1.9, dsn=2.0.0, status=sent (250 2.0.0 Ok: queued as 1761B1FB0)
```

**The proof** is the last line: `status=sent`, and in brackets the words with which the other side has taken over the responsibility. `queued as 1761B1FB0` is the number of the message in *their* log. If Ann still says that nothing has come, give her administrator this number and the time.

### The message that comes back

Bob makes a typing mistake: `anne`.

```text
laptop$ curl -sS smtp://192.168.20.5 --mail-from bob@office.example --mail-rcpt anne@harbor.example -T /tmp/letter
files$ grep status= /run/netlab/mail/files/log | tail -2
Dec 24 11:44:36 smtp[49939]: DCDE51FB2: to=<anne@harbor.example>, relay=mail.harbor.example[192.0.2.80]:25, delay=0.48, delays=0.02/0.01/0.26/0.19, dsn=5.1.1, status=bounced (host mail.harbor.example[192.0.2.80] said: 550 5.1.1 <anne@harbor.example>: Recipient address rejected: User unknown in virtual mailbox table (in reply to RCPT TO command))
Dec 24 11:44:36 virtual[50052]: 64A9C1FB5: to=<bob@office.example>, relay=virtual, delay=0.18, delays=0.03/0.15/0/0.01, dsn=2.0.0, status=sent (delivered to maildir)
```

`550` is a final no, so nothing waits in the queue. Instead, there are two lines: the message was `bounced`, and a new message was put into *Bob's* mailbox. It begins like this:

```text
files$ cat /run/netlab/mail/boxes/bob/new/* | head -40
Return-Path: <>
X-Original-To: bob@office.example
Delivered-To: bob@office.example
Received: by mail.office.example (Postfix)
	id 64A9C1FB5; Thu, 24 Dec 2026 11:44:36 +0000 (UTC)
Date: Thu, 24 Dec 2026 11:44:36 +0000 (UTC)
From: Mail Delivery System <MAILER-DAEMON@mail.office.example>
Subject: Undelivered Mail Returned to Sender
...
<anne@harbor.example>: host mail.harbor.example[192.0.2.80] said: 550 5.1.1
    <anne@harbor.example>: Recipient address rejected: User unknown in virtual
    mailbox table (in reply to RCPT TO command)
```

People often delete such messages without reading them, because they look like nonsense. The three lines after "The mail system" always say who refused, and why. And look at `Return-Path: <>`. The report has no sender, so nobody ever sends a report about a report.

### "Our mails do not arrive any more": find it, repair it, prove it

Everybody can see office.example's rules:

```text
laptop$ dig +short TXT office.example; dig +short TXT _dmarc.office.example
"v=spf1 ip4:203.0.113.2 -all"
"v=DMARC1; p=none; rua=mailto:postmaster@office.example"
```

Somebody at another address, here on the machine `dns` (192.0.2.53), claims to be Bob:

```text
dns$ nc -C 192.0.2.80 25
220 mail.harbor.example ESMTP Postfix
HELO dns
250 mail.harbor.example
MAIL FROM:<bob@office.example>
250 2.1.0 Ok
RCPT TO:<ann@harbor.example>
550 5.7.23 <ann@harbor.example>: Recipient address rejected: SPF: 192.0.2.53 may not send mail for office.example
QUIT
221 2.0.0 Bye
```

Well done. But the same rule can hit yourself. The office gets a new address from its provider, and nobody thinks of the mail. (In the lab, you put a wrong address into the rule, which comes to the same.)

```text
dns$ sed -i 's/ip4:203.0.113.2 /ip4:203.0.113.9 /; s/2026120101/2026120102/' /run/netlab/named/office.zone
$ sudo ./netlab.sh restart named
laptop$ curl -sS smtp://192.168.20.5 --mail-from bob@office.example --mail-rcpt ann@harbor.example -T /tmp/letter
```

Bob gets a report, and so does everybody else in the office who writes to harbor. **Find it.** The log has the answer of the other side:

```text
files$ grep status= /run/netlab/mail/files/log | tail -2
Dec 24 11:47:36 smtp[50806]: 9982C2085: to=<ann@harbor.example>, relay=mail.harbor.example[192.0.2.80]:25, delay=1.5, delays=0.19/0.28/0.5/0.53, dsn=5.7.23, status=bounced (host mail.harbor.example[192.0.2.80] said: 550 5.7.23 <ann@harbor.example>: Recipient address rejected: SPF: 203.0.113.2 may not send mail for office.example (in reply to RCPT TO command))
laptop$ dig +short TXT office.example
"v=spf1 ip4:203.0.113.9 -all"
```

They say: 203.0.113.2 may not send. Your own rule says: only 203.0.113.9 may. The other side has done exactly what you have asked for.

**Repair it** in the place where the rule is written, the zone file of the domain. (How this works, and why the number in the `SOA` line has to go up, is on the page [DNS in practice](/networking/services/dns-in-practice/).)

```text
dns$ sed -i 's/ip4:203.0.113.9 /ip4:203.0.113.2 /; s/2026120102/2026120103/' /run/netlab/named/office.zone
$ sudo ./netlab.sh reload named
```

Then wait until the old answer has run out, 30 seconds in the lab and often an hour elsewhere. **The proof** is in three places: DNS shows the new rule, the log says `sent`, and Ann's copy says `pass`.

```text
laptop$ dig +short TXT office.example
"v=spf1 ip4:203.0.113.2 -all"
laptop$ curl -sS smtp://192.168.20.5 --mail-from bob@office.example --mail-rcpt ann@harbor.example -T /tmp/letter
files$ grep status= /run/netlab/mail/files/log | tail -1
Dec 24 11:48:17 smtp[50806]: E98012096: to=<ann@harbor.example>, relay=mail.harbor.example[192.0.2.80]:25, delay=0.9, delays=0.03/0.01/0.26/0.6, dsn=2.0.0, status=sent (250 2.0.0 Ok: queued as BFC4E2097)
web$ grep -h Received-SPF /run/netlab/mail/boxes/ann/new/* | tail -1
Received-SPF: pass (office.example, from 203.0.113.2)
```

For your own domain, send a message to an address at one of the large providers, and choose "Show original" there. In the line `Authentication-Results` you find the three verdicts, for example `spf=pass dkim=pass dmarc=pass`.

### Is it encrypted?

```text
laptop$ openssl s_client -starttls smtp -connect 192.0.2.80:25 -brief </dev/null
Can't use SSL_get_servername
CONNECTION ESTABLISHED
Protocol version: TLSv1.3
Ciphersuite: TLS_AES_256_GCM_SHA384
Peer certificate: CN = www.harbor.example
Hash used: SHA256
Signature type: RSA-PSS
Verification: OK
Server Temp Key: X25519, 253 bits
250 CHUNKING
```

The server offers `STARTTLS`, and the rest is as on the [TLS page](/networking/services/tls/). But look at the name. The certificate is made out for the web site, and not for `mail.harbor.example`. `Verification: OK` only means that this laptop trusts the one who issued it. Add `-verify_hostname mail.harbor.example`, and you read `hostname mismatch`. Most sending servers don't mind, as you know from step 6. A domain with MTA-STS would need a certificate with the right name. Clean up with `sudo ./netlab.sh fix`.

## Build it by hand

You will build a receiving mail server, SPF, and a sender with a queue. Then Bob and a crook send their mail. It is about 105 lines.

### Build 1: The conversation

```python
from dataclasses import dataclass, field
from ipaddress import ip_address, ip_network


class MailServer:
    """What it says on port 25. One line in, one line out."""

    def __init__(self, name: str, domain: str, people: set[str], dns: "Dns") -> None:
        self.name, self.domain, self.people, self.dns = name, domain, people, dns
        self.boxes: dict[str, list[str]] = {p: [] for p in people}
        self.busy = False

    def talk(self, line: str, state: dict) -> str:
        word = line.split(":")[0].split(" ")[0].upper()
        if word == "HELO":
            state.clear()
            state["from_ip"] = line.split()[2]                        # really known from the TCP connection
            return f"250 {self.name}, pleased to meet you"
        if word == "MAIL":
            state["sender"], state["to"] = line.split(":", 1)[1], []
            return "451 try again later" if self.busy else "250 ok"
        if word == "RCPT":
            return self.recipient(line.split(":", 1)[1], state)
        if word == "DATA":
            return "354 go ahead" if state.get("to") else "503 for whom?"
        return self.deliver(line, state)
```

### Build 2: Whose mail do I accept?

These two functions belong to the class `MailServer`, so they are indented.

```python
    def recipient(self, address: str, state: dict) -> str:
        person, domain = address.split("@")
        if domain != self.domain:
            return "550 I do not pass on mail for others"
        if person not in self.people:
            return "550 no such person here"
        state["to"].append(person)
        return "250 ok"

    def deliver(self, message: str, state: dict) -> str:
        verdict = spf(self.dns, state["sender"].split("@")[1], state["from_ip"])
        if verdict == "fail":
            return f"550 {state['from_ip']} may not send for this domain"
        for person in state["to"]:
            self.boxes[person].append(f"[{verdict}] {message}")
        return "250 accepted, it is my job now"
```

### Build 3: SPF

```python
@dataclass
class Dns:
    mx: dict[str, list[tuple[int, str]]] = field(default_factory=dict)
    txt: dict[str, str] = field(default_factory=dict)


def spf(dns: Dns, domain: str, ip: str) -> str:
    """Which machines may send mail with this domain as the sender? The owner has written it into DNS."""
    rule = dns.txt.get(domain)
    if not rule:
        return "no rule"
    for part in rule.split()[1:]:
        if part.startswith("ip4:") and ip_address(ip) in ip_network(part[4:]):
            return "pass"
    return "fail" if rule.endswith("-all") else "doubtful"
```

### Build 4: The sender does not give up

```python
WAIT = [0, 15, 60, 240, 960]                          # minutes until the next try


class Sender:
    """The other half of a mail server: it has a queue and does not give up easily."""

    def __init__(self, ip: str, dns: Dns, servers: dict[str, MailServer]) -> None:
        self.ip, self.dns, self.servers = ip, dns, servers

    def one_try(self, server: MailServer, sender: str, to: str, text: str) -> str:
        state: dict = {}
        for line in (f"HELO me {self.ip}", f"MAIL FROM:{sender}", f"RCPT TO:{to}", "DATA", text):
            reply = server.talk(line, state)
            if reply[0] in "45":
                return reply
        return reply

    def send(self, sender: str, to: str, text: str, later=lambda minutes: None) -> str:
        minutes = 0
        for tries, wait in enumerate(WAIT, 1):
            minutes += wait
            later(minutes)
            reply = "no server could be reached"
            for _, name in sorted(self.dns.mx.get(to.split("@")[1], [])):          # smallest number first
                if name in self.servers:
                    reply = self.one_try(self.servers[name], sender, to, text)
                    break
            if reply[0] == "2":
                return f"delivered after {minutes} min, try {tries}"
            if reply[0] == "5":
                return f"returned at once: {reply}"
        return f"returned after {minutes // 60} hours: {reply}"
```

### Build 5: Use it

```python
dns = Dns(mx={"harbor.example": [(20, "backup.harbor.example"), (10, "mail.harbor.example")]},
          txt={"office.example": "v=spf1 ip4:203.0.113.0/29 -all"})
mail = MailServer("mail.harbor.example", "harbor.example", {"ann"}, dns)
office = Sender("203.0.113.2", dns, {"mail.harbor.example": mail})
crook = Sender("198.51.100.66", dns, {"mail.harbor.example": mail})

print("to ann:           ", office.send("bob@office.example", "ann@harbor.example", "Lunch?"))
print("a typing mistake: ", office.send("bob@office.example", "anne@harbor.example", "Lunch?"))
print("a crook as bob:   ", crook.send("bob@office.example", "ann@harbor.example", "Send me money"))
print("a crook as nobody:", crook.send("boss@nowhere.example", "ann@harbor.example", "Send me money"))

def until_two_hours(minutes: int) -> None:
    mail.busy = minutes < 120

print("server busy:      ", office.send("bob@office.example", "ann@harbor.example", "Dinner?", until_two_hours))
print("server gone:      ", Sender("203.0.113.2", dns, {}).send("bob@office.example", "ann@harbor.example", "Hello?"))
print("ann's letter box: ", mail.boxes["ann"])
```

These are six messages. Put the five pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 5 inside `if __name__ == "__main__":`.

### Check it

```text
to ann:            delivered after 0 min, try 1
a typing mistake:  returned at once: 550 no such person here
a crook as bob:    returned at once: 550 198.51.100.66 may not send for this domain
a crook as nobody: delivered after 0 min, try 1
server busy:       delivered after 315 min, try 4
server gone:       returned after 21 hours: no server could be reached
ann's letter box:  ['[pass] Lunch?', '[no rule] Send me money', '[pass] Dinner?']
```

- The typing mistake comes back at once, and the busy server costs hours. This is the difference between 5 and 4.
- "Busy" lasted two hours, and the message took more than five. The next try was simply not due earlier.
- The crook fails with Bob's name, because office.example has an SPF rule. With `nowhere.example` it works. The letter is delivered, and it is up to the spam filter what to do with "no rule".
- **Break it on purpose:** in `recipient`, remove the first `if` with its `return`. Then add these lines at the end: `state = {}`, `mail.talk("HELO me 198.51.100.66", state)`, `mail.talk("MAIL FROM:x@nowhere.example", state)` and `print(mail.talk("RCPT TO:eve@elsewhere.example", state))`. Before, the answer was `550 I do not pass on mail for others`. Now it is `550 no such person here`. The second check has saved you. Real servers cannot know the people of a foreign domain, so they have no second check there. They would say `250 ok` and pass the message on, and you would have an open relay.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Add DMARC: the text begins with a `From:` line. If its domain differs from the one on the envelope, and the domain's owner demands it, refuse the message. (A crook has a domain with a perfect SPF rule of its own, and writes `From: boss@harbor.example`. Without DMARC the message is delivered, with it it is refused.)
2. Build greylisting. The first time you see a combination of address, sender and recipient, reply with 451. (The office's first message comes after 15 minutes, at the second try, and all later ones at once. A spam program that never tries again gets nothing through.)
3. Reports have an empty sender on the envelope, `MAIL FROM:<>`. What would happen between two servers without this rule, if neither of the two people exists? (Each report causes another one, for ever. With the rule, it ends after two messages.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".


class Strict(MailServer):
    """1. DMARC: the name that the reader sees has to fit, too."""

    def deliver(self, message: str, state: dict) -> str:
        shown = message.split("\n")[0].removeprefix("From: ").split("@")[1]
        envelope = state["sender"].split("@")[1]
        rule = self.dns.txt.get("_dmarc." + shown, "")
        passed = spf(self.dns, envelope, state["from_ip"]) == "pass"
        if "p=reject" in rule and not (passed and shown == envelope):
            return f"550 {shown} does not vouch for this message"
        return super().deliver(message, state)


class Grey(MailServer):
    """2. The first time, say "later". Who comes back is probably real."""

    seen: set = set()

    def recipient(self, address: str, state: dict) -> str:
        who = (state["from_ip"], state["sender"], address)
        if who not in self.seen:
            self.seen.add(who)
            return "451 I do not know you yet, try again later"
        return super().recipient(address, state)


def reports(empty_sender: bool, limit: int = 1000) -> int:
    """3. Mail from nobody@a to nobody@b. Both servers report failures."""
    sent, sender, to = 1, "nobody@a", "nobody@b"
    while sender and sent < limit:              # nobody to report to? stop
        sender, to = "" if empty_sender else to, sender
        sent += 1                               # the report about the failure
    return sent


dns = Dns(mx={"harbor.example": [(10, "mail")]},
          txt={"nowhere.example": "v=spf1 ip4:198.51.100.66 -all",
               "_dmarc.harbor.example": "v=DMARC1; p=reject"})
for kind in (MailServer, Strict):
    mail = kind("mail", "harbor.example", {"ann"}, dns)
    crook = Sender("198.51.100.66", dns, {"mail": mail})
    print("1.", kind.__name__, "-", crook.send(
        "x@nowhere.example", "ann@harbor.example",
        "From: boss@harbor.example\nSend me money"))

grey = Grey("mail", "harbor.example", {"ann"}, dns)
office = Sender("203.0.113.2", dns, {"mail": grey})
for text in ("first mail", "second mail"):
    print("2.", text, "-", office.send("bob@office.example",
                                       "ann@harbor.example", text))
print("3. with the rule:", reports(True), " without:", reports(False))
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
to deliver a message to ann@harbor.example:
  servers = MX records of harbor.example, smallest number first
  for each: connect to port 25; HELO, MAIL FROM, RCPT TO, DATA
    2xx at the end:  done, it is their job now
    5xx:             send Bob a report, give up
    4xx or silence:  leave it in the queue, try again later, more and more rarely

to receive:
  is it for my domain and a person I know?      otherwise 550
  is this address allowed to send for them?     SPF, DKIM, DMARC
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass, field
from ipaddress import ip_address, ip_network


class MailServer:
    """What it says on port 25. One line in, one line out."""

    def __init__(self, name: str, domain: str, people: set[str], dns: "Dns") -> None:
        self.name, self.domain, self.people, self.dns = name, domain, people, dns
        self.boxes: dict[str, list[str]] = {p: [] for p in people}
        self.busy = False

    def talk(self, line: str, state: dict) -> str:
        word = line.split(":")[0].split(" ")[0].upper()
        if word == "HELO":
            state.clear()
            state["from_ip"] = line.split()[2]                        # really known from the TCP connection
            return f"250 {self.name}, pleased to meet you"
        if word == "MAIL":
            state["sender"], state["to"] = line.split(":", 1)[1], []
            return "451 try again later" if self.busy else "250 ok"
        if word == "RCPT":
            return self.recipient(line.split(":", 1)[1], state)
        if word == "DATA":
            return "354 go ahead" if state.get("to") else "503 for whom?"
        return self.deliver(line, state)

    def recipient(self, address: str, state: dict) -> str:
        person, domain = address.split("@")
        if domain != self.domain:
            return "550 I do not pass on mail for others"
        if person not in self.people:
            return "550 no such person here"
        state["to"].append(person)
        return "250 ok"

    def deliver(self, message: str, state: dict) -> str:
        verdict = spf(self.dns, state["sender"].split("@")[1], state["from_ip"])
        if verdict == "fail":
            return f"550 {state['from_ip']} may not send for this domain"
        for person in state["to"]:
            self.boxes[person].append(f"[{verdict}] {message}")
        return "250 accepted, it is my job now"


@dataclass
class Dns:
    mx: dict[str, list[tuple[int, str]]] = field(default_factory=dict)
    txt: dict[str, str] = field(default_factory=dict)


def spf(dns: Dns, domain: str, ip: str) -> str:
    """Which machines may send mail with this domain as the sender? The owner has written it into DNS."""
    rule = dns.txt.get(domain)
    if not rule:
        return "no rule"
    for part in rule.split()[1:]:
        if part.startswith("ip4:") and ip_address(ip) in ip_network(part[4:]):
            return "pass"
    return "fail" if rule.endswith("-all") else "doubtful"


WAIT = [0, 15, 60, 240, 960]                          # minutes until the next try


class Sender:
    """The other half of a mail server: it has a queue and does not give up easily."""

    def __init__(self, ip: str, dns: Dns, servers: dict[str, MailServer]) -> None:
        self.ip, self.dns, self.servers = ip, dns, servers

    def one_try(self, server: MailServer, sender: str, to: str, text: str) -> str:
        state: dict = {}
        for line in (f"HELO me {self.ip}", f"MAIL FROM:{sender}", f"RCPT TO:{to}", "DATA", text):
            reply = server.talk(line, state)
            if reply[0] in "45":
                return reply
        return reply

    def send(self, sender: str, to: str, text: str, later=lambda minutes: None) -> str:
        minutes = 0
        for tries, wait in enumerate(WAIT, 1):
            minutes += wait
            later(minutes)
            reply = "no server could be reached"
            for _, name in sorted(self.dns.mx.get(to.split("@")[1], [])):          # smallest number first
                if name in self.servers:
                    reply = self.one_try(self.servers[name], sender, to, text)
                    break
            if reply[0] == "2":
                return f"delivered after {minutes} min, try {tries}"
            if reply[0] == "5":
                return f"returned at once: {reply}"
        return f"returned after {minutes // 60} hours: {reply}"


if __name__ == "__main__":
    dns = Dns(mx={"harbor.example": [(20, "backup.harbor.example"), (10, "mail.harbor.example")]},
              txt={"office.example": "v=spf1 ip4:203.0.113.0/29 -all"})
    mail = MailServer("mail.harbor.example", "harbor.example", {"ann"}, dns)
    office = Sender("203.0.113.2", dns, {"mail.harbor.example": mail})
    crook = Sender("198.51.100.66", dns, {"mail.harbor.example": mail})

    print("to ann:           ", office.send("bob@office.example", "ann@harbor.example", "Lunch?"))
    print("a typing mistake: ", office.send("bob@office.example", "anne@harbor.example", "Lunch?"))
    print("a crook as bob:   ", crook.send("bob@office.example", "ann@harbor.example", "Send me money"))
    print("a crook as nobody:", crook.send("boss@nowhere.example", "ann@harbor.example", "Send me money"))

    def until_two_hours(minutes: int) -> None:
        mail.busy = minutes < 120

    print("server busy:      ", office.send("bob@office.example", "ann@harbor.example", "Dinner?", until_two_hours))
    print("server gone:      ", Sender("203.0.113.2", dns, {}).send("bob@office.example", "ann@harbor.example", "Hello?"))
    print("ann's letter box: ", mail.boxes["ann"])
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check, and the repair |
| --- | --- | --- |
| "I have sent it, and nothing has arrived" | It waits, or it came back, or it lies in the spam folder | Your server's log: `deferred`, `bounced` or `sent`? The text in brackets says why |
| Outgoing mail hangs, `timed out` on port 25 | Your provider blocks port 25, as almost all do for homes and clouds | `nc -zv` to port 25 of another server. Send through a server that is allowed to |
| `550 5.7.23 ... SPF` or similar | You send from an address that is not in the rule. Or the receiver has the mail passed on | Whose address stands in the message? If it is yours, `dig TXT yourdomain`, and add the new server or service to the rule. If it is a stranger's, somebody has passed the mail on. Leave the rule alone, and sign your mail with DKIM. There may be only one line with `v=spf1`. With two, the rule is void (`permerror`). Then it vouches for nobody, not even for the right address. Some receivers refuse such mail, and others deliver it without a word |
| Everything goes to spam at one provider | DKIM or DMARC missing, no name for your address (PTR), a bad reputation | "Show original" there lists the results. `dig -x` for your address |
| The first mail comes 15 minutes late, then all are fast | Greylisting | Nothing. It is on purpose |
| No mail since the web site moved | The MX pointed to the old machine's name | `dig MX`, and then the address of that name. Correct the record |
| `554 Relay access denied` | Wrong server, or not logged in | Programs use port 587 with a login, not 25 |
| Sending works, fetching does not | Two different services | IMAP on port 993: `nc -zv`, then its certificate |

## Check yourself

<details class="check">
<summary>A partner says: "We have not got your mail." Your server's log says: <code>status=sent (250 2.0.0 Ok: queued as 4F2A1)</code>. Where do you go on searching?</summary>
<p>On their side. Their server has accepted the message and has given it a number. Send them the time and this number. Their administrator can find it. It is probably in the spam folder or in quarantine.</p>
</details>

<details class="check">
<summary>The log says: <code>status=deferred (451 4.7.1 try again later)</code>. Do you have to do something?</summary>
<p>Not at first. The message is in the queue and will be sent again. If it still says so after an hour, look at the text. Perhaps the other side limits how much it takes from you.</p>
</details>

<details class="check">
<summary>The company starts using a newsletter service. Since then, half of the newsletters have disappeared. What was forgotten?</summary>
<p>The service sends in your name, but from its own addresses. It has to sign them for your domain, and its DKIM key belongs in your DNS. With a strict DMARC rule, the mails are thrown away without it. Adding the service to your SPF rule helps only if it writes your domain on the envelope. Many services write their own there, to collect the reports.</p>
</details>

<details class="check">
<summary>Ann gets a mail "from" her boss, asking for money. SPF says "pass". Can that be?</summary>
<p>Yes. SPF checks the domain on the envelope, and that may be the crook's own. Ann sees the <code>From:</code> line. Only DMARC demands that the two fit together. And a domain such as harbor-example.com passes every check, because it really belongs to the crook.</p>
</details>
