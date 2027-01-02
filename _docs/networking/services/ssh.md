---
title: "SSH"
description: Log in to a machine far away without a password, know whether it is the right machine, and reach things through it that you cannot reach yourself.
level: Intermediate
time: 80 min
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

This is the whole arrangement:

| | Private key | Public key |
| --- | --- | --- |
| Where | Only on your computer, `~/.ssh/id_ed25519` | On every server that lets you in, one line in `authorized_keys` |
| Who may see it | Nobody | Everybody |
| If a stranger copies it | They can log in as you, everywhere | Nothing happens |
| To take the right away | | Delete the line |

A server that ten people may use has ten lines. If one of them leaves the company, you delete one line, and the other nine notice nothing. With a shared password, all would need a new one.

Your private key does not travel, and neither does anything that would be of use to a thief. Even a dishonest server learns nothing with which it could log in somewhere else as you.

But the private key is a file, and a laptop can be stolen. So give it a **passphrase**. The file is then encrypted, and useless to a thief. You do not have to type the passphrase each time: a small program on your computer, the **agent** (`ssh-agent`), keeps the opened key in memory until you log out. On most desktops it runs already.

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
| `-D 1080` | Your computer, as a SOCKS proxy. That is a [forward proxy](/networking/services/proxies/) for any TCP connection, not only for web pages | The server, to anywhere | A whole browser that looks out from there. Enter `127.0.0.1:1080` in its proxy settings |

With `-R` there is a surprise. The server opens the port only for *itself*, on 127.0.0.1. If a colleague is to reach it from their own computer, the server's settings have to say `GatewayPorts yes`, which opens every such port to everybody, or `clientspecified`, which lets the one who calls decide: `-R 0.0.0.0:8080:...` for everybody, and without an address only for the server itself.

### Step 5: Through one machine to the next

In many networks only one machine can be reached from outside: the **bastion**, or jump host. From there you go on. `ssh -J bastion files` does it in one step. Your computer opens a channel through the bastion to `files` and speaks SSH with `files` inside it. The bastion passes on bytes that it cannot read.

## What people get wrong

- **"I only have to type yes."** If you always do that, you might as well leave out the check. Ask the administrator for the fingerprint, and paste that one instead of `yes`. Then ssh compares all of it. The last few characters are not enough, because somebody can make a key that is the same in those.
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

In [the lab](/networking/foundations/the-lab/), the file server runs an SSH server. All machines of the lab share your own home folder. So the lab keeps the files that are normally in `~/.ssh/` in `/run/netlab/ssh/`, in order not to touch yours.

### The first visit

Before you log in for the first time, get the fingerprint in some other way. Here, you can sit down at the server itself:

```text
files$ ss -ltnp 'sport = :22'
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 0      128          0.0.0.0:22        0.0.0.0:*    users:(("sshd",pid=43756,fd=4))
LISTEN 0      128             [::]:22           [::]:*    users:(("sshd",pid=43756,fd=5))
files$ ssh-keygen -lf /run/netlab/ssh/host.pub
256 SHA256:ssTIsgk8HsIGv3drkaIXnIr4sIVsUz9/rroeHtEpG8c files (ED25519)
```

An SSH server is running (`sshd`, on port 22), and this is the fingerprint of its host key. Now from the laptop:

```text
laptop$ ssh root@192.168.20.5 hostname
The authenticity of host '192.168.20.5 (192.168.20.5)' can't be established.
ED25519 key fingerprint is SHA256:ssTIsgk8HsIGv3drkaIXnIr4sIVsUz9/rroeHtEpG8c.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '192.168.20.5' (ED25519) to the list of known hosts.
netlab
```

The two fingerprints are the same, so the answer is yes. (Instead of `yes`, you can paste the fingerprint that you have been given. Then ssh compares it for you, and does that better than your eyes.) `netlab` is the answer of the command `hostname`. All machines of the lab have this name.

From now on, `ssh` no longer asks. `ssh -v` tells you what happens. These are the lines that count:

```text
laptop$ ssh -v root@192.168.20.5 true 2>&1 | grep -E 'Connect|KEXINIT|kex: alg|host key|matches|continue|Offering|accepts|Authenticated|Sending command'
debug1: Connecting to 192.168.20.5 [192.168.20.5] port 22.
debug1: Connection established.
debug1: SSH2_MSG_KEXINIT sent
debug1: SSH2_MSG_KEXINIT received
debug1: kex: algorithm: sntrup761x25519-sha512@openssh.com
debug1: kex: host key algorithm: ssh-ed25519
debug1: Server host key: ssh-ed25519 SHA256:ssTIsgk8HsIGv3drkaIXnIr4sIVsUz9/rroeHtEpG8c
debug1: Host '192.168.20.5' is known and matches the ED25519 host key.
debug1: Authentications that can continue: publickey,password
debug1: Offering public key: /run/netlab/ssh/id ED25519 SHA256:JVsPGZCAjtnnQ/jo6nIBo6lz3eEE6ulspz3KLkFoAN8
debug1: Server accepts key: /run/netlab/ssh/id ED25519 SHA256:JVsPGZCAjtnnQ/jo6nIBo6lz3eEE6ulspz3KLkFoAN8
Authenticated to 192.168.20.5 ([192.168.20.5]:22) using "publickey".
debug1: Sending command: true
```

You can go down this list with every problem. The last line that appears tells you how far you got.

### Make your own key, and bring it to the server

So far, you have used the key that the lab has made for the laptop. Now Ann gets one of her own:

```text
laptop$ ssh-keygen -t ed25519 -f /tmp/mykey -N '' -C ann@laptop
Generating public/private ed25519 key pair.
Your identification has been saved in /tmp/mykey
Your public key has been saved in /tmp/mykey.pub
The key fingerprint is:
SHA256:6f1631efszuvBJXQsTObvW56NFhiaVlLHoOLJmYNUt4 ann@laptop
The key's randomart image is:
+--[ED25519 256]--+
|        ..  ..o. |
|       ....  o.B |
|        ..oE. & +|
|         = + O X |
|        S o + * .|
|       . .   o oo|
|        . .   o.=|
|           ....Bo|
|          .o.o*=X|
+----[SHA256]-----+
laptop$ ls -l /tmp/mykey /tmp/mykey.pub; cat /tmp/mykey.pub
-rw------- 1 root root 399 Dec 24 11:20 /tmp/mykey
-rw-r--r-- 1 root root  92 Dec 24 11:20 /tmp/mykey.pub
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIJBu+7R9/HXYQo2IwiGUxjbmBmwTjP7orpamsOJzrAaH ann@laptop
```

At home, `ssh-keygen -t ed25519` is enough. It suggests the usual place and asks for a passphrase. `-N ''` means "without one", which is fine only for a practice key. The second file is one line of text, and the word at its end is only a note that says whose it is.

Nobody wants to type all this at every login. So write it down once, with an editor. In the lab, call the file `/tmp/my.conf`. On your own computer it is `~/.ssh/config`, and you need no `-F`:

```text
laptop$ cat /tmp/my.conf
Host files
  HostName 192.168.20.5
  User root
  IdentityFile /tmp/mykey
  UserKnownHostsFile /run/netlab/ssh/known_hosts
laptop$ ssh -F /tmp/my.conf -o BatchMode=yes files 'echo it works'
root@192.168.20.5: Permission denied (publickey,password).
files$ tail -4 /run/netlab/ssh/log
Accepted publickey for root from 192.168.10.20 port 55202 ssh2: ED25519 SHA256:JVsPGZCAjtnnQ/jo6nIBo6lz3eEE6ulspz3KLkFoAN8
Received disconnect from 192.168.10.20 port 55202:11: disconnected by user
Disconnected from user root 192.168.10.20 port 55202
Connection closed by authenticating user root 192.168.10.20 port 55218 [preauth]
```

(`BatchMode=yes` means: do not ask me for a password, just fail.) The network is fine, the host key is fine, and still nobody lets Ann in. Of course: the server has never seen her key. The words in brackets are the ways to log in that it offers. Its log shows the lab's key from before as `Accepted`, and Ann's try as `closed`.

Somebody who already has access must add her line. You do it with the lab's key:

```text
laptop$ ssh root@192.168.20.5 'cat >> /run/netlab/ssh/authorized' < /tmp/mykey.pub
files$ cat /run/netlab/ssh/authorized
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIMuT9sCAeS/3UqEaxXXHfz/Uirl66/1bLhtAuD6tVfeU laptop
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIJBu+7R9/HXYQo2IwiGUxjbmBmwTjP7orpamsOJzrAaH ann@laptop
laptop$ ssh -F /tmp/my.conf files 'echo it works'
it works
```

Two lines, two people who may log in. On a real server, `ssh-copy-id -i mykey.pub ann@server` does the same. It asks for the password one last time and appends the line to `~/.ssh/authorized_keys`. (Do not use it in the lab: it would write into your own home folder.)

### Rights that are too open

These two faults make "Permission denied" out of a perfectly good key. The first is on your side:

```text
laptop$ chmod 644 /tmp/mykey
laptop$ ssh -F /tmp/my.conf -o BatchMode=yes files 'echo it works'
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
@         WARNING: UNPROTECTED PRIVATE KEY FILE!          @
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
Permissions 0644 for '/tmp/mykey' are too open.
It is required that your private key files are NOT accessible by others.
This private key will be ignored.
Load key "/tmp/mykey": bad permissions
root@192.168.20.5: Permission denied (publickey,password).
laptop$ chmod 600 /tmp/mykey
```

A private key that others can read is not private, so ssh refuses to use it. This often happens when you copy a key from a USB stick. `chmod 600` is the repair.

The second is on the server, and there you see **nothing** of the reason on your side:

```text
files$ chmod 666 /run/netlab/ssh/authorized
laptop$ ssh -F /tmp/my.conf -o BatchMode=yes files 'echo it works'
root@192.168.20.5: Permission denied (publickey,password).
files$ tail -3 /run/netlab/ssh/log
Connection closed by authenticating user root 192.168.10.20 port 55330 [preauth]
Authentication refused: bad ownership or modes for file /run/netlab/ssh/authorized
Connection closed by authenticating user root 192.168.10.20 port 55344 [preauth]
```

The middle line of the log says it. If everybody can write into the list of those who may log in, the list is worth nothing, and the server ignores it. The same happens if the user's home folder or `.ssh` is writable for others. On a real server, this log is `journalctl -u ssh`. Repair and proof:

```text
files$ chmod 600 /run/netlab/ssh/authorized
laptop$ ssh -F /tmp/my.conf -o BatchMode=yes files 'echo it works'
it works
```

### Switch passwords off

If everybody has a key, nobody needs a password any more, and the machines that guess passwords all day have nothing left to guess. The server's settings are in one file. (On a real server: `/etc/ssh/sshd_config`.)

```text
files$ grep PasswordAuth /run/netlab/ssh/sshd_config
PasswordAuthentication yes
files$ sed -i 's/PasswordAuthentication yes/PasswordAuthentication no/' /run/netlab/ssh/sshd_config
$ sudo ./netlab.sh reload sshd
laptop$ ssh -F none -o BatchMode=yes -o UserKnownHostsFile=/run/netlab/ssh/known_hosts root@192.168.20.5
root@192.168.20.5: Permission denied (publickey).
laptop$ ssh -F /tmp/my.conf files 'echo it works'
it works
```

The first login is meant to fail. `-F none` means "read no settings", so it comes without any key, like a stranger, and the server tells it what it could try. (Only the list of known hosts is still needed, so it is named by hand.) The proof is in the brackets: before it was `(publickey,password)`, now it is `(publickey)`. And Ann still gets in.

This step has locked out many administrators. On a real server, keep to this order:

1. Log in with the key, and see that it works.
2. **Stay logged in** in this window. A change of the settings does not end a session.
3. Change the file, test it with `sudo sshd -t`, then `sudo systemctl reload ssh`. (One exception: on Ubuntu 24.04 and newer, the port belongs to systemd. After a change of `Port` or `ListenAddress` it takes `sudo systemctl daemon-reload` and `sudo systemctl restart ssh.socket`.)
4. Log in from a **second** window. Only if that works, close the first.

And ask the server what it has understood: `sudo sshd -T | grep -i passwordauth`. On many rented servers the answer is still `yes`, although you have changed the file. There are more settings in `/etc/ssh/sshd_config.d/`. They are read first, and the first value counts.

### Take a right away

Ann leaves the company. She has left a tunnel open. (What the options mean comes further down.)

```text
laptop$ ssh -F /tmp/my.conf -f -N -L 8080:127.0.0.1:9999 files
files$ sed -i '/ann@laptop/d' /run/netlab/ssh/authorized
laptop$ ssh -F /tmp/my.conf files 'echo it works'
root@192.168.20.5: Permission denied (publickey).
```

One line less. It counts from the next login on. A session that is already open stays open, and so does a tunnel. Look for both. `who` lists only people with a terminal, so ask for the connections instead:

```text
files$ ss -tnp 'sport = :22'
State Recv-Q Send-Q Local Address:Port  Peer Address:Port Process
ESTAB 0      0       192.168.20.5:22   192.168.10.20:41584 users:(("sshd",pid=117444,fd=4))
files$ kill 117444
```

One process of `sshd` for each connection. (For a user who isn't `root` there are two in the line, and you can end either of them. Newer servers call them `sshd-session`.) If you end it, this connection is gone, and nobody else notices. With ten people logged in, there are ten lines. Which one is Ann's? The log knows it. At each login it has written a line such as `Accepted publickey for root from 192.168.10.20 port 41584 ... SHA256:...`. The port at the end is the port in this list, and the letters behind `SHA256` are the fingerprint of her key (`ssh-keygen -lf mykey.pub`).

### The server has changed

The file server gets a new disk, and is installed again. In doing so, it makes itself a new host key:

```text
files$ rm /run/netlab/ssh/host*; ssh-keygen -q -t ed25519 -N '' -f /run/netlab/ssh/host
$ sudo ./netlab.sh restart sshd
laptop$ ssh root@192.168.20.5 hostname
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
@    WARNING: REMOTE HOST IDENTIFICATION HAS CHANGED!     @
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
IT IS POSSIBLE THAT SOMEONE IS DOING SOMETHING NASTY!
Someone could be eavesdropping on you right now (man-in-the-middle attack)!
It is also possible that a host key has just been changed.
The fingerprint for the ED25519 key sent by the remote host is
SHA256:EBbrF6mtTKK/EfuWd+42alVvNrDK2XIL8JzhcmU4LnU.
Please contact your system administrator.
Add correct host key in /run/netlab/ssh/known_hosts to get rid of this message.
Offending ED25519 key in /run/netlab/ssh/known_hosts:1
  remove with:
  ssh-keygen -f '/run/netlab/ssh/known_hosts' -R '192.168.20.5'
Host key for 192.168.20.5 has changed and you have requested strict checking.
Host key verification failed.
```

**Find it.** Don't delete anything yet. The message cannot tell you which of the two reasons it is. Ask in another way: call the person who runs the machine, or look at the server itself.

```text
files$ ssh-keygen -lf /run/netlab/ssh/host.pub
256 SHA256:EBbrF6mtTKK/EfuWd+42alVvNrDK2XIL8JzhcmU4LnU root@netlab (ED25519)
```

It is the same fingerprint as in the warning. So the machine at the other end is really the file server, and nobody is in between. **Repair it:** delete the old line, log in, compare once more. **The proof** is that ssh does not ask any more at the next login:

```text
laptop$ ssh-keygen -f /run/netlab/ssh/known_hosts -R 192.168.20.5
# Host 192.168.20.5 found: line 1
/run/netlab/ssh/known_hosts updated.
Original contents retained as /run/netlab/ssh/known_hosts.old
laptop$ ssh root@192.168.20.5 'echo it works'
The authenticity of host '192.168.20.5 (192.168.20.5)' can't be established.
ED25519 key fingerprint is SHA256:EBbrF6mtTKK/EfuWd+42alVvNrDK2XIL8JzhcmU4LnU.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '192.168.20.5' (ED25519) to the list of known hosts.
it works
laptop$ ssh root@192.168.20.5 'echo it works'
it works
```

If the fingerprints had been different, you would have stopped here, typed no password, and called for help.

### A tunnel

The laptop's port 8080 is to lead through the file server to the web server. `-N` means "no command, only the tunnel", and `-f` sends ssh into the background:

```text
laptop$ ssh -f -N -L 8080:192.0.2.80:80 root@192.168.20.5
laptop$ ss -ltnp 'sport = :8080'
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 0      128        127.0.0.1:8080      0.0.0.0:*    users:(("ssh",pid=44012,fd=5))
LISTEN 0      128            [::1]:8080         [::]:*    users:(("ssh",pid=44012,fd=4))
laptop$ curl -s http://127.0.0.1:8080/
<h1>Harbor</h1>
```

It is the `ssh` program that listens here, and only on the laptop's own address, so nobody else in the office can use your tunnel. The connection to the web server comes from the file server, not from the laptop. (The web server's log shows the office's public address, as it does for everybody in the office.)

A second tunnel on the same port cannot work, because the first one still holds it:

```text
laptop$ ssh -f -N -L 8080:127.0.0.1:9999 root@192.168.20.5
bind [127.0.0.1]:8080: Address already in use
channel_setup_fwd_listener_tcpip: cannot listen to port: 8080
Could not request local forwarding.
```

In spite of this message, the second `ssh` has not ended. It stays connected in the background, without a tunnel. (`ss -tnp 'dport = :22'` shows it.) With `-o ExitOnForwardFailure=yes` it gives up, and a script notices that something went wrong.

So take another port. This one leads to port 9999 of the file server, where nobody listens. (`&` instead of `-f`, so that you see what ssh has to say later. Wait two seconds before you type the second line, because the login takes a moment.)

```text
laptop$ ssh -N -L 8081:127.0.0.1:9999 root@192.168.20.5 &
laptop$ curl http://127.0.0.1:8081/ 2>&1 | tail -1
curl: (56) Recv failure: Connection reset by peer
channel 2: open failed: connect failed: Connection refused
```

The tunnel stands, and your computer accepts the connection. Only then does the far side say "refused". The last line is from `ssh`: `open failed` always means *over there*. If your own port were wrong, curl would have said `Failed to connect`.

A tunnel in the background has no window that you could close. The number after `pid=` ends it (yours is another one):

```text
laptop$ kill 44012
laptop$ ss -ltnp 'sport = :8080'
State Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
```

### Through the bastion

Now the case that you will meet most often at work: a machine that you can't reach at all from your place. `desk` gets an SSH server too, and a [firewall](/networking/machines/firewalls/) that lets in nobody but the file server. (The last rule names no address, so it holds for IPv6 too. `ip saddr` sees only IPv4.)

```text
desk$ /usr/sbin/sshd -f /run/netlab/ssh/sshd_config -o PidFile=/tmp/sshd.pid
desk$ nft add table inet guard
desk$ nft 'add chain inet guard input { type filter hook input priority 0; }'
desk$ nft add rule inet guard input ip saddr 192.168.20.5 tcp dport 22 accept
desk$ nft add rule inet guard input tcp dport 22 drop
laptop$ ssh -o ConnectTimeout=3 root@192.168.10.30 true
ssh: connect to host 192.168.10.30 port 22: Connection timed out
```

`-J` takes the way through `files`:

```text
laptop$ ssh -J root@192.168.20.5 root@192.168.10.30 'ip -br -4 addr show eth0'
The authenticity of host '192.168.10.30 (<no hostip for proxy command>)' can't be established.
ED25519 key fingerprint is SHA256:qMhfJrQMEPtOG2l2NQcpOrsi9RvXYcsOBP6nIp+2aP0.
This host key is known by the following other names/addresses:
    /run/netlab/ssh/known_hosts:1: 192.168.20.5
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '192.168.10.30' (ED25519) to the list of known hosts.
eth0@if4         UP             192.168.10.30/24
laptop$ ssh -J root@192.168.20.5 root@192.168.10.30 'ss -tn "sport = :22"'
State Recv-Q Send-Q Local Address:Port Peer Address:Port Process
ESTAB 0      0      192.168.10.30:22   192.168.20.5:37716
```

You are on `desk`, and `desk` believes that you come from `files`. Two things are worth a second look. It asked for the fingerprint of *desk*, so your own computer has checked the last machine, and not only the bastion. (In the lab, both use the same key file, and ssh notices even that. On real machines, "known by the following other names" with *another* machine behind it would be odd.) And your key never went to `files`: both logins were made by your laptop.

Nobody types this every day. In the file with your settings it becomes one word, `ProxyJump`. What stands under `Host *` counts for all machines:

```text
laptop$ cat /tmp/jump.conf
Host files
  HostName 192.168.20.5

Host desk
  HostName 192.168.10.30
  ProxyJump files

Host *
  User root
  IdentityFile /run/netlab/ssh/id
  UserKnownHostsFile /run/netlab/ssh/known_hosts
laptop$ ssh -F /tmp/jump.conf desk 'echo it works'
it works
```

### Don't lend your key

There is an older way through a bastion, and you will find it in many instructions: `ssh -A`, *agent forwarding*. The **agent** is a small program on your computer that holds your opened key, so that you type its password only once a day. Here it is, with one key in it:

```text
laptop$ eval $(ssh-agent) > /dev/null; ssh-add -q /run/netlab/ssh/id; ssh-add -l
256 SHA256:mWqaK1hcJNJSeR/j68OIykXugGBQKgKLgsvbUxnqOEc laptop (ED25519)
laptop$ ssh root@192.168.20.5 "ssh-add -l"
Could not open a connection to your authentication agent.
```

`ssh-add -l` asks: "which keys can I use here?" On the laptop there is one. On `files` there is none, and this is right: `files` has no business with your key. Now with `-A`:

```text
laptop$ ssh -A root@192.168.20.5 "ssh-add -l"
256 SHA256:mWqaK1hcJNJSeR/j68OIykXugGBQKgKLgsvbUxnqOEc laptop (ED25519)
```

The key can be used **on the file server** now. The key itself hasn't travelled. But whoever is administrator there can let your agent sign, as long as you are connected, and log in with your name on every machine that knows you. If this one machine has been taken over, all the others are open too. That is why bastions, of all machines, are attacked so eagerly.

With `-J` from the last section, `files` only passes on bytes. You don't lose anything. So:

- **On your side:** search your settings for `ForwardAgent yes`, above all under `Host *`, where it counts for every machine in the world. `ssh -G NAME | grep -i forwardagent` says what is really used.
- **On the server's side:** forbid it. That ends the habit, but it does not stop somebody who has taken the server over, because they can switch it on again. So your own side counts more. Test whether the setting works:

```text
files$ echo "AllowAgentForwarding no" >> /run/netlab/ssh/sshd_config; sshd -T -f /run/netlab/ssh/sshd_config | grep -i agentforw
allowagentforwarding no
$ sudo ./netlab.sh reload sshd
laptop$ ssh -A root@192.168.20.5 "ssh-add -l"
Could not open a connection to your authentication agent.
```

If you really need it one day, load the key with `ssh-add -c`. Then your computer asks you at every use, "somebody wants to sign with your key, yes or no?", and a question at a moment when you do nothing is an alarm. (The question comes from a small extra program, `ssh-askpass`. If it isn't installed, every use fails with `agent refused operation`.)

### Read a login log

A machine with an SSH port on the internet writes hundreds of lines a day, and most people look at it once, are frightened, and never look again. But the log is very useful, if you read it in the right order. The lab has three weeks of one:

```text
$ sudo ./netlab.sh extra logins
/run/netlab/logins holds three weeks of the login log of 'files' (auth.log), the lists of keys
of three servers (keys), and what the office knows about their owners (owners.txt).
files$ cd /run/netlab/logins
files$ wc -l auth.log; head -n 3 auth.log
10991 auth.log
2026-12-07T00:00:30 files sshd[7649]: Failed password for invalid user ftp from 198.51.100.26 port 47583 ssh2
2026-12-07T00:02:20 files sshd[32106]: Failed password for invalid user postgres from 198.51.100.110 port 32748 ssh2
2026-12-07T00:04:10 files sshd[23544]: Failed password for invalid user git from 198.51.100.240 port 51396 ssh2
```

11,000 lines. (On your own server, you get the same lines with `journalctl -u ssh -o short-iso --since "3 weeks ago"`.) There are three stories in it. Try to find them yourself before you read on. You know all the tools: `grep`, `sort`, `uniq -c`.

**The first story is the noise.** Who fails?

```text
files$ grep "Failed password" auth.log | grep -o "from [0-9.]*" | sort | uniq -c | sort -rn | head -n 4
    183 from 198.51.100.56
    182 from 198.51.100.26
    181 from 198.51.100.244
    180 from 198.51.100.140
files$ grep "Failed password" auth.log | sed "s/.*for \(invalid user \)*//; s/ from.*//" | sort | uniq -c | sort -rn
   1004 pi
    963 test
    963 admin
    937 ubuntu
    934 postgres
    931 git
    926 user
    911 oracle
    884 ftp
    875 root
     58 ann
```

Sixty addresses, about 450 tries a day, with names such as `admin`, `test` and `pi`. Nobody here has such a name. These are programs that try every address on the internet, day and night. They don't mean *you*. If you have [switched passwords off](#switch-passwords-off), they can try until the end of time.

It would be a mistake to stop here, in either of two ways: to block all sixty by hand (tomorrow there are sixty others), or to think "it is only noise" and close the log. Look at the last line of the list. `ann`, 58 times. `ann` isn't a name that a program guesses. **Ann works here.**

**So read the other side.** Not who failed, but who **came in**. This list is always short, and it is the most important command of this section:

```text
files$ grep Accepted auth.log | awk '{ print $5, $7, $9 }' | sort | uniq -c
      3 password ann 203.0.113.77
     15 publickey ann 192.168.10.30
     21 publickey backup 192.168.20.7
     30 publickey tim 192.168.10.20
```

Four lines for three weeks. Read each one and ask: do I know this person, this way and this place?

- `tim` and `ann` from the office, with a key. `backup` once a night. Good.
- `password ann 203.0.113.77`, three times. Ann has a key, so why a password? And this address isn't the office.

This is the second story, and it is bad. Follow the name:

```text
files$ grep "Accepted password" auth.log
2026-12-19T03:12:40 files sshd[35505]: Accepted password for ann from 203.0.113.77 port 46557 ssh2
2026-12-19T03:31:05 files sshd[42827]: Accepted password for ann from 203.0.113.77 port 46937 ssh2
2026-12-23T02:48:51 files sshd[3398]: Accepted password for ann from 203.0.113.77 port 49212 ssh2
files$ grep "Failed.*for ann" auth.log | sed -n "1p;\$p"; grep "for ann" auth.log | grep -o "Failed.*from [0-9.]*" | sort | uniq -c
2026-12-14T00:07:00 files sshd[58010]: Failed password for ann from 203.0.113.77 port 49911 ssh2
2026-12-18T22:07:24 files sshd[28542]: Failed password for ann from 203.0.113.72 port 37057 ssh2
     20 Failed password for ann from 203.0.113.71
     22 Failed password for ann from 203.0.113.72
     16 Failed password for ann from 203.0.113.77
files$ grep "Failed.*for ann" auth.log | cut -c1-10 | uniq -c
     12 2026-12-14
     12 2026-12-15
     12 2026-12-16
     11 2026-12-17
     11 2026-12-18
```

Somebody tried `ann` for five days, twelve times a day, from three addresses. At 3 o'clock on Saturday morning they had the password. They were in twice in that night, and once more on 23 December.

Notice how quiet it was. A rule such as "block an address after five wrong tries in ten minutes" would never have said a word: two hours lay between two tries. Among 9,000 lines of noise, 58 don't stand out. **Only the list of the successes shows it**, and it shows it at once.

What now?

1. **First aid.** Lock the login: `sudo usermod -L ann` for the password, and take her key out too, until it is clear what happened. Only then end the sessions of this user (`ss -tnp 'sport = :22'` and `kill`, as in ["Take a right away"](#take-a-right-away)). In the other order, they are back before you have locked the door.
2. **What have they done?** Three logins are three visits. Is there a new line in `authorized_keys`, a new user, a new program that runs? The page [Somebody Is in the Network](/networking/diagnosis/somebody-is-in-the-network/) goes through this in order.
3. **The cause.** Speak with Ann, without blame. Most likely she uses this password somewhere else too, and it was lost there. Change it everywhere.
4. **The block.** No passwords on this machine, for anybody. And does the port have to be open to the whole world at all? Behind a [VPN](/networking/machines/tunnels-and-vpns/), 11,000 lines become a hundred, and you can read them.

**The third story** hasn't even failed in the usual way:

```text
files$ grep preauth auth.log | sed "s/ port.*//; s/.*: //" | sort | uniq -c
   1536 Connection closed by authenticating user scanner 192.168.10.40
files$ grep preauth auth.log | head -n 3
2026-12-12T00:00:02 files sshd[43357]: Connection closed by authenticating user scanner 192.168.10.40 …
2026-12-12T00:15:02 files sshd[10568]: Connection closed by authenticating user scanner 192.168.10.40 …
2026-12-12T00:30:02 files sshd[44651]: Connection closed by authenticating user scanner 192.168.10.40 …
```

An address *inside* the office, exactly every 15 minutes, day and night, since 12 December. No human being does that. The user is called `scanner`. Somebody has probably cleaned up the keys on that day, and the scanner in the corridor has not been able to deliver its files since then. This is no attack. It is a fault that nobody has reported. A fixed rhythm and an address of your own nearly always mean: a forgotten script. But find it, and don't only assume it. An [infected machine calls home](/networking/diagnosis/somebody-is-in-the-network/) in a fixed rhythm too.

So here is your order for every login log: **who came in, then who fails from inside, then who fails by a name that really exists, and the rest is only noise from the internet.**

### Whose keys open which machine?

A password can be forgotten. A key in `authorized_keys` opens the door for ever, and nobody sees it. So once or twice a year, collect the lists of all servers in one folder, and put them beside a list of people. In the lab, this is done: `keys/files.root` is the list of the user `root` on `files`, and `owners.txt` holds a fingerprint and a person in each line. Save this as `whose-keys.sh`. The first `grep` in it leaves out comments and empty lines, and it ends a last line that has no line end. (`read` alone would skip that line, and the key in it would still open the door.)

```bash
# whose-keys.sh: every key that opens a server, and its owner
for list in keys/*; do
  grep -vE '^[[:space:]]*(#|$)' "$list" | while read -r line; do
    print=$(echo "$line" | ssh-keygen -lf - | awk '{ print $2 }')
    limit=$(echo "$line" | grep -q 'from=' && echo "only from its address" || echo "no limit")
    owner=$(grep -F "${print:-unreadable}" owners.txt | cut -d' ' -f2-)
    echo "${list#keys/} | ${owner:-NOBODY KNOWS, ${line##* }} | $limit"
  done
done | column -t -s '|'
```

```text
files$ bash whose-keys.sh
db.root         NOBODY KNOWS, office@laptop                      no limit
db.root         backup   the program on the NAS, 192.168.20.7    no limit
files.backup    backup   the program on the NAS, 192.168.20.7    only from its address
files.root      tim      works here                              no limit
files.root      ann      works here                              no limit
files.root      NOBODY KNOWS, root@build-2017                    no limit
shop.root       tim      works here                              no limit
shop.root       ben      left on 30 November                     no limit
```

Eight keys on three servers, and four of them need a conversation:

- **`shop`, ben, left on 30 November.** Somebody took him out on `files`, and forgot `shop`. This is what happens with every list that is kept by hand.
- **`files`, `root@build-2017`.** Nobody knows this machine any more. The key still works, wherever it is.
- **`db`, `office@laptop`.** A key for "the office", which several people share. If one of them leaves, you can't take away only their right, and the log can't tell you who it was.
- **`db`, backup, no limit.** The same program has a limit on `files`, and none here. If the NAS is stolen, its key opens a complete shell on the database.

This is what the limit looks like:

```text
files$ cut -c1-150 keys/files.backup
restrict,from="192.168.20.7",command="/usr/local/bin/backup-only" ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIPQX2Gr9 …
```

`restrict` forbids everything special (terminal, tunnels, agent). `from=` accepts the key only from this address. `command=` starts one program, whatever the visitor asks for. Every key that belongs to a *program* and not to a person should have these three.

**What to be careful with.** Before you delete a key that nobody knows, find out whether it is used. The log writes the fingerprint of every login:

```text
files$ grep -o "SHA256.*" auth.log | sort | uniq -c
     30 SHA256:akSH4xGmKg1h+JzgQ+z2z9HPe31pSr5nN2Hnl3+b0iY
     21 SHA256:fe//Dh8g86RRq4wJ4ZXo9sLrqAlQ2NF40YAcTnAd60Y
     15 SHA256:s0k1IJ6wtI3S0lMArJ2hs62H0l591jp5Q3BdoIxlpbI
```

Three keys were used in the last three weeks: tim's, the backup's and ann's. `build-2017` isn't among them. So delete it on `files`, keep a copy of the line for a month, and tell your colleagues. If a key is only used once a year, for the yearly accounts, this is how you get it back.

With more than a handful of machines, nobody can keep these lists by hand. Then SSH has something better, *certificates*: one authority signs the key of a person for a day, and all servers believe the authority. No lists, and whoever leaves is out tomorrow by themselves.

### Show something on your computer

You have a new page on the laptop, on port 3000, and want to show it. With `-R` the *server* listens:

```text
laptop$ python3 -m http.server 3000 --bind 127.0.0.1 -d /run/netlab/www &
laptop$ ssh -f -N -R 8080:127.0.0.1:3000 root@192.168.20.5
files$ curl -s http://127.0.0.1:8080/
<h1>Harbor</h1>
desk$ curl http://192.168.20.5:8080/
curl: (7) Failed to connect to 192.168.20.5 port 8080 after 15 ms: Couldn't connect to server
```

On `files` it works, and for the colleague at `desk` it doesn't. **Find it:** ask the machine that listens.

```text
files$ ss -ltn 'sport = :8080'
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 0      128        127.0.0.1:8080      0.0.0.0:*
LISTEN 0      128            [::1]:8080         [::]:*
files$ sshd -T -f /run/netlab/ssh/sshd_config | grep gatewayports
gatewayports no
```

Only 127.0.0.1. **The repair** is a line in the server's settings, `GatewayPorts clientspecified`, a reload, and a tunnel that says for whom it is: `-R 192.168.20.5:8080:127.0.0.1:3000`. Think before you do it: from then on, everybody who can reach the server can reach your laptop's port 3000.

Clean up with `sudo ./netlab.sh fix`.

## Build it by hand

You will build the host key check, a login by signature, and port forwarding. Then a stranger's machine takes the place of the server. It is about 85 lines.

### Build 1: Keys

These are the same calculations as on the [TLS page](/networking/services/tls/):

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

### Build 5: Use it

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

Put the five pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 5 inside `if __name__ == "__main__":`.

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
- **Break it on purpose:** in `login`, sign and check only `user` instead of the session number and the user (in both places). Everything still works, and that is the danger. A dishonest server can now use Ann's signature to log in somewhere else as Ann. To see it, solve number 4 below.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Build `-J`: a channel through one `Host` to another, with a second `connect` inside it. Whose keys does your computer check, and where is your signature needed? (Both host keys are checked and saved, and you sign twice. Your private key stays at home, and the bastion never holds anything that it could use.)
2. With hundreds of servers, nobody compares fingerprints. SSH has certificates too: an authority of your own signs host keys. What would `known_hosts` contain then? (A single line for all servers, with the public key of the authority: `@cert-authority *.harbor.example ssh-ed25519 AAAA...`. A new server is accepted without a question, and an impostor who copies the certificate is not, because it belongs to another key.)
3. Write `~/.ssh/config` for two machines, `files` behind the bastion `gate`. It saves you more typing than any other file. (Afterwards, `ssh files` does everything. The word you need is `ProxyJump`, as above.)
4. A dishonest server keeps every signature that it gets, and tries it on another server where Ann is known. Write it, and try it with the program as it is, and with the change from "Break it on purpose". (As it is: refused, because the signature belongs to another session. With the change: `files` lets the thief in as Ann.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".


def jump(pc: Client, through: Host, name: str, last: Host, user: str,
         key: Keys) -> list[str]:
    """1. ssh -J bastion files. Both logins are made by your computer."""
    said = ["bastion: " + pc.connect("bastion", through, user, key)]
    channel = through.open(f"{name}:22")        # the bastion opens the way ...
    if "refused" in channel:
        return said + [channel]
    said.append(f"{name}: " + pc.connect(name, last, user, key))
    return said                             # ... and sees only scrambled bytes


def vouched_for(authority: tuple[int, int], name: str,
                public: tuple[int, int], signature: int) -> bool:
    """2. The check that takes the place of the question "yes/no?"."""
    return signed_by(authority, f"{name} {public}", signature)


ann = Keys(1000003, 1000033)
bastion = Host(Keys(1000037, 1000039), {"ann": [ann.public]},
               {"files:22": "SSH-2.0"})
files = Host(Keys(1000081, 1000099), {"ann": [ann.public]})
pc = Client()
for line in jump(pc, bastion, "files", files, "ann", ann):
    print("1.", line)
print("1.", jump(pc, bastion, "printer", files, "ann", ann)[-1])

authority = Keys(1000117, 1000121)
paper = authority.sign(f"files {files.key.public}")     # done once, by hand
impostor = Keys(1000133, 1000151)
print("2. files:", vouched_for(authority.public, "files",
                               files.key.public, paper))
print("2. an impostor with the same paper:",
      vouched_for(authority.public, "files", impostor.public, paper))


class Thief(Host):
    """4. A server that writes down every signature that it is shown."""
    loot: list = []

    def login(self, user: str, public: tuple[int, int],
              signature: int) -> bool:
        self.loot.append((user, public, signature))
        return True                         # "Welcome!"


thief = Thief(Keys(1000159, 1000171), {})
Client(3).connect("thief", thief, "ann", ann)          # Ann logs in at a thief's
user, public, signature = thief.loot[0]
files.exchange(pow(G, 4711, P))                        # the thief calls files ...
print("4. files lets the thief in:", files.login(user, public, signature))
```

And the file for number 3:

```text
Host gate
  HostName gate.harbor.example
  User ann

Host files
  HostName 192.168.20.5
  User ann
  ProxyJump gate
```

</details>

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

| What you see | How far you got | How to check, and the repair |
| --- | --- | --- |
| `Connection timed out` | Nowhere | Firewall, routing, wrong address: [cannot connect](/networking/diagnosis/cannot-connect/) |
| `Connection refused` | The machine answers | On the server: `ss -ltnp 'sport = :22'`. Nobody there: `sudo systemctl start ssh`. Perhaps it listens on another port |
| `kex_exchange_identification: Connection closed` | TCP works, and the server hangs up | A block list, too many connections, or something other than SSH. Read the server's log |
| `HOST IDENTIFICATION HAS CHANGED` | Key exchange | Get the fingerprint in another way. Only if it is the same: `ssh-keygen -R` |
| `UNPROTECTED PRIVATE KEY FILE` | Login | `chmod 600` for your private key |
| `Permission denied (publickey)` | Login | Right user? `ssh -v`: which keys are offered, and is yours among them? Then the server's log: is the line in `authorized_keys`, and are the rights strict enough? |
| `Too many authentication failures` | Login | Your agent offers one key after the other, and the server has had enough. `IdentityFile` and `IdentitiesOnly yes` in the config |
| A long pause before the login | Login | The server waits for something of its own. `ssh -v` shows after which line. Ask the server: <code>sudo sshd -T &#124; grep -i 'usedns&#92;&#124;gssapiauth'</code>. If one says `yes`, it asks a name server or a login service that does not answer |
| Hangs at `expecting SSH2_MSG_KEX_ECDH_REPLY`, on a very narrow path already at `SSH2_MSG_KEXINIT sent` | Large packets get lost | [Path MTU](/networking/ip/the-ip-packet/) |
| Freezes after a few minutes without typing | Connected | A NAT or firewall has forgotten you: `ServerAliveInterval 60` |
| `bind: Address already in use` | A tunnel | An older tunnel has the port. `ss -ltnp` says which one: end it, or take another port |
| `open failed: connect failed` | A tunnel | The far side cannot reach the target. Log in there and test it with `nc -zv` |

For "Permission denied", the server knows more than it tells you. It writes the reason into its own log (`journalctl -u ssh`).

## Check yourself

<details class="check">
<summary>A server blocks every address after five wrong passwords in ten minutes. Why is this not enough, and what do you look at in addition?</summary>
<p>Somebody with patience tries once an hour, from several addresses, and never reaches five. Such a rule takes away the noise, not the danger. Look at the logins that <em>succeeded</em>: who, with a key or a password, and from where. And without passwords there is nothing to guess.</p>
</details>

<details class="check">
<summary>You delete Ben's key from <code>authorized_keys</code> on all servers on his last day. Name two ways in which he could still be inside.</summary>
<p>A session or a tunnel that is already open stays open until you end it (<code>ss -tnp 'sport = :22'</code>). And he may know a shared key, such as <code>office@laptop</code>, or a password. So look for shared keys first, and change them on the same day.</p>
</details>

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
