---
title: "SSH"
description: Log in to a machine far away without a password, know whether it is the right machine, and reach things through it that you cannot reach yourself.
level: Intermediate
time: 25 min
prereqs:
  - /networking/services/tls/
  - /networking/transport/ports-and-udp/
next:
  - /networking/services/file-transfer/
  - /networking/machines/tunnels-and-vpns/
---

## The problem

The file server stands in a room that you never enter. You have to restart a service on it, look into a log file and then get to a database that only accepts connections from the server itself.

Earlier, people used `telnet` for this. It carried every key you pressed, including the password, in readable form. Anyone on the way could read it, and could type along.

**How do you get a command line on a machine far away, safely, and how do you know that it is the right machine?**

## Building the idea

### Step 1: The same trick, without a CA

**SSH** (secure shell) starts like TLS. Both sides exchange their halves, calculate the same secret, and encrypt. And as with TLS, you now have a secret with *somebody*.

TLS solves that with certificates from authorities. For your own servers this would be a lot of effort. SSH does it more simply: every machine makes itself a key pair at installation, the **host key**. On your first visit you are shown its **fingerprint**, a short form of the public key, and are asked:

```text
The authenticity of host '192.168.20.5' can't be established.
ED25519 key fingerprint is SHA256:dsKcLAyL8Yn/zZWgY/0jOVN6EEBOELHMIDJzd3eOtXY.
Are you sure you want to continue connecting (yes/no/[fingerprint])?
```

If you say yes, your computer writes the key down in the file `~/.ssh/known_hosts`. From then on it compares. This is called **trust on first use**. There is one weak moment, the first one, and no other after it.

### Step 2: When the key has changed

One day there is a large warning: `REMOTE HOST IDENTIFICATION HAS CHANGED`. There are two possible reasons:

- The machine was installed again, or the address now belongs to another machine. This is almost always the reason.
- Somebody has placed themselves in between.

SSH cannot tell the difference. **You** have to find out, and in a different way: ask the person who runs the machine for the fingerprint. Only then do you delete the old line, with `ssh-keygen -R 192.168.20.5`.

### Step 3: Who are you?

Now the server has to know who you are. With a password it is easy, and it is weak. It can be guessed, and there are machines on the internet that do nothing else all day.

It is better with your own key pair. Your **public key** is put into the file `~/.ssh/authorized_keys` on the server. When you log in, you sign something that exists only in this one connection. The server checks the signature.

Your private key does not travel, and neither does anything that would be of use to a thief. Even a dishonest server learns nothing with which it could log in somewhere else as you.

### Step 4: Many channels in one pipe

SSH is more than a command line. Inside the encrypted connection there can be many **channels** side by side: a shell, a file transfer, or a connection to a completely different place.

The last is the interesting one. Say the database listens only on `127.0.0.1:5432` of the server. You write:

```bash
ssh -L 8080:127.0.0.1:5432 ann@files
```

Now your own computer listens on port 8080. Whatever arrives there goes through the tunnel, and **the server** opens the connection to `127.0.0.1:5432` *from its own point of view*. The address after the first colon is always to be read with the eyes of the far side. Almost every mistake with this command comes from here.

There are three forms:

| Option | Who listens | Who makes the connection | For what |
| --- | --- | --- | --- |
| `-L 8080:db:5432` | Your computer | The server | Reach something that only the server can reach |
| `-R 8080:127.0.0.1:3000` | The server | Your computer | Show something on your computer to the other side |
| `-D 1080` | Your computer, as a SOCKS proxy | The server, to anywhere | A whole browser that looks out from there |

### Step 5: Through one machine to the next

In many networks only one machine can be reached from outside: the **bastion**, or jump host. From there you go on. `ssh -J bastion files` does it in one step. Your computer opens a channel through the bastion to `files` and speaks SSH with `files` inside it. The bastion passes on bytes that it cannot read.

## What people get wrong

- **"I only have to type yes."** If you always do that, you might as well leave out the check. Compare at least the last few characters with those the administrator gives you.
- **"Permission denied, so the network is broken."** On the contrary: the network, the port and the host key are all in order. Only the login fails.
- **"The key is on the server, so the server can use it."** The *public* one is there. It can check with it, and nothing else.
- **"`-L 8080:localhost:80` leads to my own computer."** `localhost` means the far side here.
- **"Agent forwarding (`-A`) is the easy way through a bastion."** The administrator of the bastion can use your key as long as you are connected. Take `-J`.

## Try it yourself

{% include viz.html type="message-ladder" group="ssh" title="From the first packet to the command line" %}

1. From which message on is everything encrypted?
2. Find the point at which the laptop decides whether this is the right machine. What does the server prove there?
3. Find the point at which the server decides whether it is really you. Does your private key travel?

## See it for real

`ssh -v` tells you what happens. These are the lines that count:

```text
laptop$ ssh -v root@192.168.20.5 true
debug1: Connecting to 192.168.20.5 [192.168.20.5] port 22.
debug1: Connection established.
debug1: SSH2_MSG_KEXINIT sent
debug1: kex: algorithm: sntrup761x25519-sha512@openssh.com
debug1: Server host key: ssh-ed25519 SHA256:dsKcLAyL8Yn/zZWgY/0jOVN6EEBOELHMIDJzd3eOtXY
debug1: Host '192.168.20.5' is known and matches the ED25519 host key.
debug1: Authentications that can continue: publickey,password
debug1: Offering public key: /tmp/h/id ED25519 SHA256:b7f34TI4KnRXxhsxkf3RvCqYBRABU4SmecSQZIYBhAU explicit
debug1: Server accepts key: /tmp/h/id ED25519 SHA256:b7f34TI4KnRXxhsxkf3RvCqYBRABU4SmecSQZIYBhAU explicit
Authenticated to 192.168.20.5 ([192.168.20.5]:22) using "publickey".
debug1: Sending command: true
```

You can go down this list with every problem. The last line that appears tells you how far you got. Here is what the three most common failures look like. First, the key on the server has changed:

```text
laptop$ ssh root@192.168.20.5
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
@    WARNING: REMOTE HOST IDENTIFICATION HAS CHANGED!     @
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
IT IS POSSIBLE THAT SOMEONE IS DOING SOMETHING NASTY!
Someone could be eavesdropping on you right now (man-in-the-middle attack)!
It is also possible that a host key has just been changed.
The fingerprint for the ED25519 key sent by the remote host is
SHA256:cILsYoG7gb+wOuWGCNUnUgvNNnf1OqoFwMLtfiQpCas.
Please contact your system administrator.
Add correct host key in /tmp/h/kh to get rid of this message.
Offending ED25519 key in /tmp/h/kh:1
  remove with:
  ssh-keygen -f '/tmp/h/kh' -R '192.168.20.5'
Host key for 192.168.20.5 has changed and you have requested strict checking.
Host key verification failed.
```

Second, a key that the server does not know:

```text
laptop$ ssh -i other root@192.168.20.5
root@192.168.20.5: Permission denied (publickey,password).
```

The words in brackets are the ways that the server offers. And third, no SSH at all:

```text
laptop$ ssh root@192.168.10.1
ssh: connect to host 192.168.10.1 port 22: Connection refused
```

Now the tunnel. The laptop's port 8080 leads through the file server to the web server:

```text
laptop$ ssh -f -N -L 8080:192.0.2.80:80 root@192.168.20.5
```

```text
laptop$ ss -lntp sport = :8080
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 0      128        127.0.0.1:8080      0.0.0.0:*    users:(("ssh",pid=16610,fd=5))
LISTEN 0      128            [::1]:8080         [::]:*    users:(("ssh",pid=16610,fd=4))
```

```text
laptop$ curl -s http://127.0.0.1:8080/
<h1>Harbor</h1>
```

It is the `ssh` program that listens here. Only on the laptop's own address, so nobody else in the office can use your tunnel. If nothing listens at the far end, the tunnel still stands, and the message comes from the far side:

```text
laptop$ ssh -N -L 8080:127.0.0.1:9999 root@192.168.20.5 &
laptop$ curl http://127.0.0.1:8080/
curl: (56) Recv failure: Connection reset by peer
channel 2: open failed: connect failed: Connection refused
```

The last line is from `ssh`. Somebody at the other end said "refused", not your own computer.

## Build it by hand

You will build the host key check, a login by signature, and port forwarding. Then a stranger's machine takes the place of the server. It is about 85 lines.

### Build 1: Keys

These are the same calculations as on the [TLS page](/networking/services/tls/):

```python
P, G = 2 ** 127 - 1, 3                              # as on the TLS page


class Keys:
    def __init__(self, p: int, q: int) -> None:
        self.public = (p * q, 65537)
        self.private = pow(65537, -1, (p - 1) * (q - 1))

    def sign(self, text: str) -> int:
        return pow(digest(text, self.public[0]), self.private, self.public[0])


def digest(text: str, n: int) -> int:
    return int(hashlib.sha256(text.encode()).hexdigest(), 16) % n


def signed_by(public: tuple[int, int], text: str, signature: int) -> bool:
    return pow(signature, public[1], public[0]) == digest(text, public[0])


def fingerprint(public: tuple[int, int]) -> str:
    return "SHA256:" + hashlib.sha256(str(public).encode()).hexdigest()[:10]
```

### Build 2: The machine far away

```python
@dataclass
class Host:
    key: Keys
    allowed: dict[str, list[tuple[int, int]]]                     # user: public keys (authorized_keys)
    listening: dict[str, str] = field(default_factory=dict)       # what this machine can reach
    rng: Random = field(default_factory=lambda: Random(1))

    def exchange(self, client_half: int) -> tuple[int, int, str]:
        """The host proves with its signature that it owns the host key."""
        secret = self.rng.randrange(P)
        mine, self.session = pow(G, secret, P), digest(str(pow(client_half, secret, P)), 2 ** 64)
        return mine, self.key.sign(f"{client_half} {mine}"), "ok"

    def login(self, user: str, public: tuple[int, int], signature: int) -> bool:
        known = public in self.allowed.get(user, [])
        return known and signed_by(public, f"{self.session} {user}", signature)

    def open(self, target: str) -> str:
        """A channel to somewhere else, seen from this machine."""
        return self.listening.get(target, "connect failed: Connection refused")
```

### Build 3: Your computer

```python
class Client:
    def __init__(self, seed: int = 7) -> None:
        self.known_hosts: dict[str, tuple[int, int]] = {}
        self.rng = Random(seed)

    def connect(self, name: str, host: Host, user: str, key: Keys, say_yes: bool = True) -> str:
        secret = self.rng.randrange(P)
        mine = pow(G, secret, P)
        theirs, proof, _ = host.exchange(mine)
        public = host.key.public
        if not signed_by(public, f"{mine} {theirs}", proof):
            return "the host does not own its key"
        if name not in self.known_hosts:
            if not say_yes:
                return f"unknown host, {fingerprint(public)}: stopped"
            self.known_hosts[name] = public                        # trust on first use
            note = f"new host, {fingerprint(public)} saved"
        elif self.known_hosts[name] != public:
            return "HOST IDENTIFICATION HAS CHANGED: stopped"
        else:
            note = "known host"
        session = digest(str(pow(theirs, secret, P)), 2 ** 64)     # the same number on both sides
        ok = host.login(user, key.public, key.sign(f"{session} {user}"))
        return f"{note}, " + ("logged in" if ok else "Permission denied (publickey)")
```

Look at what is signed: the number of *this* session. A signature from yesterday is worth nothing today.

### Build 4: A port that leads elsewhere

```python
def forward(host: Host, ports: dict[int, str], port: int) -> str:
    """ssh -L port:target. Your own port 8080 leads to something only the host can reach."""
    return host.open(ports[port]) if port in ports else "connection refused (nobody listens here)"
```

### Build 5: A day at work

```python
ann, eve = Keys(1000003, 1000033), Keys(1000037, 1000039)
files = Host(Keys(1000081, 1000099), {"ann": [ann.public]}, {"127.0.0.1:5432": "database, hello", "192.168.20.9:80": "printer page"})
pc = Client()
print("first visit:   ", pc.connect("files", files, "ann", ann))
print("second visit:  ", pc.connect("files", files, "ann", ann))
print("eve's key:     ", pc.connect("files", files, "ann", eve))
print("wrong user:    ", pc.connect("files", files, "root", ann))

impostor = Host(Keys(1000117, 1000121), {"ann": [ann.public]})
print("somebody else: ", pc.connect("files", impostor, "ann", ann))
print("new laptop:    ", Client().connect("files", impostor, "ann", ann))

ports = {8080: "127.0.0.1:5432", 8081: "192.168.20.9:80", 8082: "127.0.0.1:9999"}
print("\nssh -L from my own ports, through files")
for port in (8080, 8081, 8082, 8083):
    print(f"  localhost:{port}  {forward(files, ports, port)}")
```

### Check it

```text
first visit:    new host, SHA256:1065d5fcbb saved, logged in
second visit:   known host, logged in
eve's key:      known host, Permission denied (publickey)
wrong user:     known host, Permission denied (publickey)
somebody else:  HOST IDENTIFICATION HAS CHANGED: stopped
new laptop:     new host, SHA256:52993effa7 saved, logged in

ssh -L from my own ports, through files
  localhost:8080  database, hello
  localhost:8081  printer page
  localhost:8082  connect failed: Connection refused
  localhost:8083  connection refused (nobody listens here)
```

- Eve is stopped by the server, and the stranger's machine is stopped by your own computer. There are two checks, one in each direction.
- A new laptop does not notice anything. It has no notes yet. This is the weak moment of trust on first use.
- Port 8082 fails *on the far side*, and 8083 on yours. Real ssh shows the difference too: in the first case the connection is opened and closes at once.
- **Break it on purpose:** in `login`, sign and check only `user` instead of the session number and the user (in both places). Everything still works. But a dishonest server can now use Ann's signature to log in somewhere else as Ann.

### Take it further

1. Build `-J`: a channel through one `Host` to another, with a second `connect` inside it.
2. With hundreds of servers, nobody compares fingerprints. SSH has certificates too: a CA of your own signs host keys. What would `known_hosts` contain then?
3. Write `~/.ssh/config` for your machines with `Host`, `HostName`, `User`, `ProxyJump`. It saves you more typing than any other file.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
your computer:
  exchange halves; the server signs both with its host key
  signature wrong?                      stop
  name not in known_hosts?              show the fingerprint, ask, write it down
  key differs from the one in there?    stop, loudly
  sign (session number, user) with my private key

server:
  public key in authorized_keys of this user, and the signature fits?  let them in
  then: open channels for shells, files and forwarded ports
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import hashlib
from dataclasses import dataclass, field
from random import Random


P, G = 2 ** 127 - 1, 3                              # as on the TLS page


class Keys:
    def __init__(self, p: int, q: int) -> None:
        self.public = (p * q, 65537)
        self.private = pow(65537, -1, (p - 1) * (q - 1))

    def sign(self, text: str) -> int:
        return pow(digest(text, self.public[0]), self.private, self.public[0])


def digest(text: str, n: int) -> int:
    return int(hashlib.sha256(text.encode()).hexdigest(), 16) % n


def signed_by(public: tuple[int, int], text: str, signature: int) -> bool:
    return pow(signature, public[1], public[0]) == digest(text, public[0])


def fingerprint(public: tuple[int, int]) -> str:
    return "SHA256:" + hashlib.sha256(str(public).encode()).hexdigest()[:10]


@dataclass
class Host:
    key: Keys
    allowed: dict[str, list[tuple[int, int]]]                     # user: public keys (authorized_keys)
    listening: dict[str, str] = field(default_factory=dict)       # what this machine can reach
    rng: Random = field(default_factory=lambda: Random(1))

    def exchange(self, client_half: int) -> tuple[int, int, str]:
        """The host proves with its signature that it owns the host key."""
        secret = self.rng.randrange(P)
        mine, self.session = pow(G, secret, P), digest(str(pow(client_half, secret, P)), 2 ** 64)
        return mine, self.key.sign(f"{client_half} {mine}"), "ok"

    def login(self, user: str, public: tuple[int, int], signature: int) -> bool:
        known = public in self.allowed.get(user, [])
        return known and signed_by(public, f"{self.session} {user}", signature)

    def open(self, target: str) -> str:
        """A channel to somewhere else, seen from this machine."""
        return self.listening.get(target, "connect failed: Connection refused")


class Client:
    def __init__(self, seed: int = 7) -> None:
        self.known_hosts: dict[str, tuple[int, int]] = {}
        self.rng = Random(seed)

    def connect(self, name: str, host: Host, user: str, key: Keys, say_yes: bool = True) -> str:
        secret = self.rng.randrange(P)
        mine = pow(G, secret, P)
        theirs, proof, _ = host.exchange(mine)
        public = host.key.public
        if not signed_by(public, f"{mine} {theirs}", proof):
            return "the host does not own its key"
        if name not in self.known_hosts:
            if not say_yes:
                return f"unknown host, {fingerprint(public)}: stopped"
            self.known_hosts[name] = public                        # trust on first use
            note = f"new host, {fingerprint(public)} saved"
        elif self.known_hosts[name] != public:
            return "HOST IDENTIFICATION HAS CHANGED: stopped"
        else:
            note = "known host"
        session = digest(str(pow(theirs, secret, P)), 2 ** 64)     # the same number on both sides
        ok = host.login(user, key.public, key.sign(f"{session} {user}"))
        return f"{note}, " + ("logged in" if ok else "Permission denied (publickey)")


def forward(host: Host, ports: dict[int, str], port: int) -> str:
    """ssh -L port:target. Your own port 8080 leads to something only the host can reach."""
    return host.open(ports[port]) if port in ports else "connection refused (nobody listens here)"


if __name__ == "__main__":
    ann, eve = Keys(1000003, 1000033), Keys(1000037, 1000039)
    files = Host(Keys(1000081, 1000099), {"ann": [ann.public]}, {"127.0.0.1:5432": "database, hello", "192.168.20.9:80": "printer page"})
    pc = Client()
    print("first visit:   ", pc.connect("files", files, "ann", ann))
    print("second visit:  ", pc.connect("files", files, "ann", ann))
    print("eve's key:     ", pc.connect("files", files, "ann", eve))
    print("wrong user:    ", pc.connect("files", files, "root", ann))

    impostor = Host(Keys(1000117, 1000121), {"ann": [ann.public]})
    print("somebody else: ", pc.connect("files", impostor, "ann", ann))
    print("new laptop:    ", Client().connect("files", impostor, "ann", ann))

    ports = {8080: "127.0.0.1:5432", 8081: "192.168.20.9:80", 8082: "127.0.0.1:9999"}
    print("\nssh -L from my own ports, through files")
    for port in (8080, 8081, 8082, 8083):
        print(f"  localhost:{port}  {forward(files, ports, port)}")
```

</div>
</div>

## When it breaks

| What you see | How far you got | Where to look |
| --- | --- | --- |
| `Connection timed out` | Nowhere | Firewall, routing, wrong address |
| `Connection refused` | The machine answers | Is sshd running, and on which port? |
| `kex_exchange_identification: Connection closed` | TCP works, and the server hangs up | Too many connections, a block list, or something other than SSH |
| `HOST IDENTIFICATION HAS CHANGED` | Key exchange | Ask for the new fingerprint, then `ssh-keygen -R` |
| `Permission denied (publickey)` | Login | Right user? `ssh -v` shows which keys are offered. Are the file rights on the server too open? |
| A long pause before the password | Login | The server looks up your address in DNS (`UseDNS`) |
| Hangs right after `SSH2_MSG_KEXINIT sent` | Large packets get lost | [Path MTU](/networking/ip/the-ip-packet/) |
| Freezes after a few minutes without typing | Connected | A NAT or firewall has forgotten you: `ServerAliveInterval 60` |

For "Permission denied", the server knows more than it tells you. It writes the reason into its own log (`journalctl -u ssh`), for example that the directory of the user is writable by everybody.

## Check yourself

<details class="check">
<summary>The database listens on 127.0.0.1:5432 of the server db1. From your computer you can only reach bastion, and from there db1. Which command do you need?</summary>
<p><code>ssh -J bastion -L 5432:127.0.0.1:5432 you@db1</code>. The jump takes you to db1, and <code>127.0.0.1</code> is read with db1's eyes. With <code>ssh -L 5432:db1:5432 bastion</code>, the connection would come from the bastion, and the database does not listen there.</p>
</details>

<details class="check">
<summary>A colleague cannot log in: "Permission denied (publickey)". What do you know about the network?</summary>
<p>That it is fine. Name, route, firewall, port, encryption and host key have all worked. Look at the user name and at the keys: <code>ssh -v</code> on their side, the log on the server.</p>
</details>

<details class="check">
<summary>After an attack on a server you find a copy of its authorized_keys file in the attacker's hands. Do all users need new keys?</summary>
<p>No. There are only public keys in it. If somebody had logged in with <code>-A</code>, or had left private keys on the server, it would be different.</p>
</details>

<details class="check">
<summary>ssh hangs after a VPN was switched on. The log on both sides says that the TCP connection stands. Small commands with nc work. What is your guess?</summary>
<p>The MTU. The key exchange is the first moment at which SSH sends packets of full size. The tunnel has made the path narrower, and the message about it does not arrive. <code>ping -M do -s 1472</code> confirms it.</p>
</details>
