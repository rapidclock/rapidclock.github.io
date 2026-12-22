---
title: "Email: SMTP, MX and SPF"
description: Follow a message from one server to the next, type one by hand, and find out why your mail ends up in the spam folder.
level: Intermediate
time: 25 min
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

1. Bob's program hands the message to **his own** mail server. For this he has to log in (port 587 or 465).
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

In the conversation in step 3, nobody checked who Bob is. Anyone could claim to be him, and for decades anyone did. Three records in DNS help against it, which the **owner of the sender's domain** publishes:

- **SPF**: "Mail from office.example comes only from these addresses: 203.0.113.0/29." The receiver compares it with the address of the TCP connection. That one cannot be forged so easily.
- **DKIM**: the sending server signs the message. The public key is in DNS. If a single letter was changed on the way, the signature no longer fits.
- **DMARC**: "If SPF and DKIM both fail for the name that the reader sees in `From:`, then throw the message away, and send me a report."

SPF looks at the envelope, and only DMARC connects this with the name that Ann sees.

If your own domain lacks these three, big providers sort your mail into spam or refuse it. This is the most common reason today for "our mails do not arrive".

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

First, where does the mail go?

```text
laptop$ dig +short MX harbor.example
10 mail.harbor.example.
```

`swaks` plays the sending server and shows both sides of the conversation. `->` is what it says:

```text
laptop$ swaks --to ann@harbor.example --from bob@office.example --server mail.harbor.example --header 'Subject: Lunch' --body 'At noon?'
<-  220 mail.harbor.example ESMTP OpenSMTPD
 -> HELO lab
<-  250 mail.harbor.example Hello lab [203.0.113.2], pleased to meet you
 -> MAIL FROM:<bob@office.example>
<-  250 2.0.0 Ok
 -> RCPT TO:<ann@harbor.example>
<-  250 2.1.5 Destination address valid: Recipient ok
 -> DATA
<-  354 Enter mail, end with "." on a line by itself
 -> 11 lines sent
<-  250 2.0.0 ac479742 Message accepted for delivery
 -> QUIT
<-  221 2.0.0 Bye
=== Connection closed with remote host.
```

This is what then lies in Ann's mailbox:

```text
web$ cat /tmp/mail/ann/new/*
Return-Path: <bob@office.example>
Delivered-To: ann@harbor.example
Received: from lab (<unknown> [203.0.113.2])
	by mail.harbor.example (OpenSMTPD) with SMTP id ac479742
	for <ann@harbor.example>;
	Tue, 22 Dec 2026 23:25:37 +0000 (UTC)
Date: Tue, 22 Dec 2026 23:25:37 +0000
To: ann@harbor.example
From: bob@office.example
Subject: Lunch
Message-Id: <20261222232537.002474@lab>
X-Mailer: swaks v20240103.0 jetmore.org/john/code/swaks/

At noon?
```

The `Received` line was added by the server. Every server on the way puts one in front, so they are read **from the bottom to the top**. Only those that your own servers have written can be trusted. If a mail took three hours, the times in these lines show you where it was waiting.

Now a message for a domain that this server is not responsible for:

```text
laptop$ swaks --to eve@elsewhere.example --from bob@office.example --server mail.harbor.example
<** 550 Invalid recipient: <eve@elsewhere.example>
 -> QUIT
<-  221 2.0.0 Bye
=== Connection closed with remote host.
```

This refusal is important. A server that passes on mail for anyone to anywhere is called an **open relay**. Spammers find it within hours, and soon after that, nobody will accept its mail any more.

## Build it by hand

You will build a receiving mail server, SPF, and a sender with a queue. Then Bob and a crook send their mail. It is about 105 lines.

### Build 1: The conversation

```python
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

### Build 5: Six messages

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
- The crook fails with Bob's name, because office.example has an SPF rule. With `nowhere.example` he succeeds. The letter is delivered, and it is up to the spam filter what to do with "no rule".
- **Break it on purpose:** let `recipient` accept foreign domains, by removing the first `if`. Then send something to `eve@elsewhere.example`. The person check still stops it here. Now remove this one as well, and `deliver` fails, because there is no such box. A real server would pass it on at this point, and you would have an open relay.

### Take it further

1. Add DMARC: the text contains a `From:` line. If its domain differs from the one on the envelope, and the domain's owner demands it, refuse the message.
2. Build greylisting. The first time you see a combination of address, sender and recipient, reply with 451. How much does each `Sender` suffer?
3. Bounces have an empty sender on the envelope, `MAIL FROM:<>`. Think about what would happen between two servers without this rule.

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

| What you see | Likely cause | What to do |
| --- | --- | --- |
| Outgoing mail hangs, `timed out` on port 25 | Your provider blocks port 25, as almost all do for homes and clouds | Send through a server that is allowed to |
| `550 5.7.1 ... SPF` | You send from an address that is not in the rule | Add the new server or service to the SPF record |
| Everything goes to spam at one provider | DKIM or DMARC missing, no name for your address (PTR), a bad reputation | Read "Show original" there: it lists the results |
| The first mail comes 15 minutes late, then all are fast | Greylisting | Nothing. It is on purpose |
| No mail since the web site moved | The MX pointed to the old machine's name | `dig MX`, and then the address of that name |
| `554 relay access denied` | Wrong server, or not logged in | Programs use port 587 with a login, not 25 |
| Sending works, fetching does not | Two different services | IMAP on port 993, its certificate |

## Check yourself

<details class="check">
<summary>A partner says: "We have not got your mail." Your server's log says: `status=sent (250 2.0.0 Ok: queued as 4F2A1)`. Where do you go on searching?</summary>
<p>On their side. Their server has accepted the message and has given it a number. Send them the time and this number. Their administrator can find it. It is probably in the spam folder or in quarantine.</p>
</details>

<details class="check">
<summary>The log says: `status=deferred (451 4.7.1 try again later)`. Do you have to do something?</summary>
<p>Not at first. The message is in the queue and will be sent again. If it still says so after an hour, look at the text. Perhaps the other side limits how much it takes from you.</p>
</details>

<details class="check">
<summary>The company starts using a newsletter service. Since then, half of the newsletters have disappeared. What was forgotten?</summary>
<p>The service sends in your name, but from its own addresses. SPF must include them, and the service needs a DKIM key in your DNS. With a strict DMARC rule, the mails are thrown away without it.</p>
</details>

<details class="check">
<summary>Ann gets a mail "from" her boss, asking for money. SPF says "pass". Can that be?</summary>
<p>Yes. SPF checks the domain on the envelope, and that may be the crook's own. Ann sees the <code>From:</code> line. Only DMARC demands that the two fit together. And a domain such as harbor-example.com passes every check, because it really belongs to the crook.</p>
</details>
