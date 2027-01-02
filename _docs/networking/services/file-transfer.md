---
title: "Moving files: SCP, SFTP, rsync, FTP"
description: Choose the right way to copy files, understand why FTP and firewalls never got along, and send 5 new bytes instead of 400,000.
level: Intermediate
time: 50 min
prereqs:
  - /networking/services/ssh/
  - /networking/ip/nat/
next:
  - /networking/services/file-sharing/
---

## The problem

Every night, a folder with 200 GB of photos has to go to a second building. The line manages 100 Mbit/s. Do the sum: 200 GB are 1,600,000 Mbit, so 16,000 seconds, or about four and a half hours. If the line breaks after four hours, you start again.

But since yesterday, only 3 of the 40,000 photos have changed. In one of them, someone has corrected a line of text.

And then there is the old scanner that only speaks FTP. It connects, logs in, and hangs as soon as it wants to send something. **How do you copy only what is new, and why does the scanner hang?**

## Building the idea

### Step 1: The simple way: copy over SSH

You already have a safe pipe to the other machine, [SSH](/networking/services/ssh/). Two tools use it:

- **SCP**: `scp photo.jpg ann@files:/srv/photos/`. It looks like `cp`, with a machine name in front of the path.
- **SFTP**: a conversation with commands such as `ls`, `get`, `put` and `rm`. Programs with windows use it. Apart from the name it has nothing to do with FTP. In newer versions, `scp` itself speaks SFTP inside.

Both need only port 22, a login that you already have, and nothing else in the firewall. For a single file, this is the right answer.

### Step 2: Copy only what has changed

`rsync` first compares names, sizes and dates. If these are the same, it skips the file. So 39,997 of the 40,000 photos are done after one short list.

This alone makes the second run fast. And if the line breaks, you start it again, and it goes on where it stopped.

### Step 3: Even less: only the changed part

Now the corrected photo. It is 400 KB, and a few bytes in it are different. The old version is on the far side, and the new one is here. Neither side has both. How can you find the difference without sending one of them?

rsync's trick has three steps:

1. The far side cuts its **old** file into blocks of 700 bytes, and sends two short numbers for each block, a **checksum**. That is a few bytes instead of 700.
2. The near side looks for these blocks in the **new** file. For each one it finds, it notes "block 17". What does not match any block it writes down as it is.
3. The far side rebuilds the new file from this recipe.

One difficulty remains. If someone adds five bytes at the front, everything moves by five. The blocks are still there, but no longer at positions 0, 700, 1400. So the near side has to look at **every** position. That would be 400,000 checksums over 700 bytes each.

For this there is the **rolling checksum**. If you know the sum of bytes 0 to 699, you get the sum of 1 to 700 by subtracting the first and adding the next. It costs two operations instead of 700. It is a weak checksum, and different blocks may have the same one. So if it matches, a strong one decides.

### Step 4: Why FTP is different

**FTP** is from 1971, older than TCP/IP itself. It uses **two** connections: one for the commands (port 21), and a new one for each file. The question is who opens the second one.

- **Active**: the client says "I am listening on 192.168.10.20, port 47003. Come to me." The *server* opens the connection.
- **Passive**: the server says "I am listening on port 50009. Come to me." The *client* opens it.

Now put a firewall or a NAT in front of the client. In active mode, a connection comes from outside that nobody inside has asked for, and [the NAT](/networking/ip/nat/) throws it away. In passive mode the client goes out, and all is well, unless a firewall in front of the *server* allows only port 21.

This is why the scanner hangs exactly at the first file. Logging in uses the first connection, and it works. Even listing a folder needs the second one.

The addresses stand *inside* the commands. A NAT changes the address on the envelope, but the text says 192.168.10.20. Some routers read along and correct it. As soon as the commands are encrypted (FTPS), they cannot do this any more.

And without encryption, the password goes over the line in readable form. If you have the choice: do not use FTP. You will only find it where a machine can do nothing else.

### Step 5: The smallest of all: TFTP

A machine without a disk starts up and wants to load its system over the network. Its firmware is tiny. For this there is **TFTP** (trivial FTP). It runs over UDP, has no login and no list of files, and sends a block at a time, waiting for each to be confirmed.

One block per round trip: on a LAN at 0.5 ms that is fast enough, and over a line with 50 ms it is hopeless. You know this from [reliability](/networking/transport/tcp-reliability/). The address of the TFTP server comes with [DHCP](/networking/services/dhcp/). You use it for starting machines and for the firmware of switches, and never outside your own network.

## What people get wrong

- **"SFTP is FTP with encryption."** That is FTPS. SFTP is part of SSH and uses one connection on port 22.
- **"rsync is always faster."** For many files that have hardly changed. For the first copy it has nothing to save, and between two disks in the same computer it does not even try.
- **"`rsync -a a b` and `rsync -a a/ b` are the same."** With the slash it copies the *contents* of `a`, and without it the folder itself, to `b/a`.
- **"The transfer is slow, so the line is slow."** With 40,000 small files, the round trips count, not the bytes. Pack them into one file, or use rsync, which sends them in one stream.
- **"`--delete` tidies up."** It removes everything on the far side that is missing here. If the source folder was empty by mistake, the copy is empty too. Try it with `--dry-run` first, and keep [older nights](#a-mirror-is-not-a-backup).

## Try it yourself

{% include viz.html type="message-ladder" group="ftp" title="FTP, and the second connection" %}

1. In both modes, find the arrow that opens the second connection. In which direction does it go?
2. Put a NAT in front of the laptop in your mind. Which of the two arrows does it stop?
3. Read the commands. What would a listener have learned after the first three?

## See it for real

### rsync sends only what is new

You need [the lab](/networking/foundations/the-lab/), and one login with SSH from the laptop to the file server, so that the laptop knows its key. Then make a folder with five files of 400,000 random bytes, and copy it. (`--stats` prints a long list. Here are the lines that count.)

```text
laptop$ mkdir /tmp/photos; for n in 1 2 3 4 5; do head -c 400000 /dev/urandom > /tmp/photos/f$n; done
laptop$ rsync -av --stats /tmp/photos/ root@192.168.20.5:/tmp/backup/
sending incremental file list
created directory /tmp/backup
./
f1
f2
f3
f4
f5
Number of regular files transferred: 5
Total file size: 2,000,000 bytes
Literal data: 2,000,000 bytes
Matched data: 0 bytes
Total bytes sent: 2,000,813
Total bytes received: 148
total size is 2,000,000  speedup is 1.00
```

The same command again. Nothing has changed, so 115 bytes are enough to find that out:

```text
laptop$ rsync -av /tmp/photos/ root@192.168.20.5:/tmp/backup/
sending incremental file list
sent 115 bytes  received 12 bytes  50.80 bytes/sec
total size is 2,000,000  speedup is 15,748.03
```

Now five bytes are added to the front of one of the files. Every byte in it has moved:

```text
laptop$ (printf hello; cat /tmp/photos/f3) > /tmp/new; mv /tmp/new /tmp/photos/f3
laptop$ rsync -av --stats /tmp/photos/ root@192.168.20.5:/tmp/backup/
sending incremental file list
./
f3
Number of regular files transferred: 1
Total file size: 2,000,005 bytes
Literal data: 5 bytes
Matched data: 400,000 bytes
Total bytes sent: 2,464
Total bytes received: 3,470
total size is 2,000,005  speedup is 337.04
```

`Literal data` is what really had to be sent: 5 bytes. `Matched data` was already there. rsync sent 2,464 bytes and received 3,470: the list of files, the checksums of the old file, and the recipe.

Before you use `--delete`, let rsync say what it *would* do. `-n` means "only pretend":

```text
laptop$ rm /tmp/photos/f5; rsync -avn --delete /tmp/photos/ root@192.168.20.5:/tmp/backup/
sending incremental file list
deleting f5
./
sent 119 bytes  received 21 bytes  56.00 bytes/sec
total size is 1,600,005  speedup is 11,428.61 (DRY RUN)
```

### "It copies everything, every night"

This is the most common complaint about rsync. Here it is, with `-r`, which many people use because it means "with all folders" to them. Begin with an empty target, as on the first night. Then copy the folder twice, and change nothing in between:

```text
files$ rm -r /tmp/backup
laptop$ rsync -r /tmp/photos/ root@192.168.20.5:/tmp/backup/
laptop$ rsync -ri /tmp/photos/ root@192.168.20.5:/tmp/backup/
<f..T...... f1
<f..T...... f2
<f..T...... f3
<f..T...... f4
```

**Find it.** `-i` shows the reason for each file, as a row of letters. `<f` is a file that is sent. A `T` says: the dates differ. `-r` alone does not carry the dates along, so every copy gets the time of copying. The next night, rsync compares size *and date*, finds a difference in each file, and works through all of them again. (Little of it goes over the line, because the trick from step 3 finds every block: with `--stats` you read `Literal data: 0 bytes`. But both sides read every file from the disk, from the first byte to the last, night after night.)

**Repair it** with `-t` (keep the times), or with `-a`, which contains `-r`, `-t` and more. The first run still has to put the dates right. **The proof** is the second run, which says nothing:

```text
laptop$ rsync -rti /tmp/photos/ root@192.168.20.5:/tmp/backup/
.d..t...... ./
<f..t...... f1
<f..t...... f2
<f..t...... f3
<f..t...... f4
laptop$ rsync -rti /tmp/photos/ root@192.168.20.5:/tmp/backup/
```

### Every night, and only at night

A new film of 400 GB does not fit into one night. The copy has to stop in the morning, and go on the next evening where it stopped. Three words do it. `--bwlimit=2500` leaves room on the line for others (2,500 kilobytes per second, so 20 Mbit/s). `--partial` keeps a file that is only half done; without it, rsync deletes it and begins again. And `timeout` in front of the command ends it after a time. Here it is small, with a file of 40 MB and six seconds:

```text
laptop$ mkdir -p /tmp/films; head -c 40000000 /dev/urandom > /tmp/films/party.mp4
laptop$ timeout 6 rsync -a --partial --bwlimit=2500 /tmp/films/ root@192.168.20.5:/tmp/backup/; echo "exit code $?"
rsync error: unexplained error (code 255) at rsync.c(895) [sender=3.2.8]
exit code 124
files$ ls -l /tmp/backup/
total 8288
-rw-r--r-- 1 root root 8486912 Jan  1  1970 party.mp4
```

(If the photos are still there, they are in this list too.) Eight of the forty megabytes are there. (The date of 1970 is a mark: this file isn't finished.) `timeout` answers with exit code 124, "I had to stop it". That is what you want at six in the morning, but a script must not mistake it for "done". Now the next evening:

```text
laptop$ timeout 30 rsync -a --partial --bwlimit=2500 --stats /tmp/films/ root@192.168.20.5:/tmp/backup/ | grep data
Literal data: 31,514,432 bytes
Matched data: 8,485,568 bytes
```

(Behind a `|`, `$?` would be the exit code of `grep` and not of `timeout`. In a script, write the output into a file and ask for `$?` directly after the command.) The eight megabytes were already there ("matched"), and only the rest had to travel. In real life, one line in the timetable of the machine starts this every evening at ten and stops it after eight hours: `0 22 * * * timeout 8h rsync -a --partial --bwlimit=2500 /srv/films/ backup@192.0.2.80:/srv/films/`. How to read and write such a line is on the page about [watching a network](/networking/services/monitoring/).

### A mirror is not a backup

`rsync -a --delete` every night makes a **mirror**: what is gone here is gone there, one night later. A folder that somebody deleted by mistake on Tuesday can't be fetched back on Friday. And it can be much worse. Suppose that the drawings lie on a disk of their own, and after a restart this disk is not attached ("mounted"). Then its folder is still there, but empty. rsync does its work perfectly, and in the morning the copy is empty too.

So a nightly copy needs two things that a mirror doesn't have: a look at whether the source is there at all, and older nights to go back to. This is `keep.sh`:

```bash
#!/bin/sh
# keep.sh : a folder of its own for each night
from=/srv/plans
host=root@192.168.20.5
to=/srv/keep
night=${1:-$(date '+%F')}      # today's date, if you don't name one
mountpoint -q "$from" || { echo "keep: $from is not mounted. Nothing done."; exit 1; }
rsync -a --link-dest="$to/last/" "$from/" "$host:$to/$night/" || { echo "keep: rsync failed"; exit 1; }
ssh -n "$host" "ln -sfn $night $to/last"
```

`mountpoint` asks whether a disk is really attached at this folder. `--link-dest` says: "Compare with last night's folder. What has not changed, don't copy, but let the new folder point to the same file." And at the end, `last` is a sign that points to the newest night.

Play three nights in the lab. Stay in one open shell on the laptop for it (`sudo ./netlab.sh shell laptop`): in the lab, a mounted disk belongs to the shell in which you have mounted it, and after a `run` it is gone again. A piece of the memory stands in for the disk (`tmpfs`). Before the third night, one drawing is deleted and one is changed:

```text
files$ mkdir -p /srv/keep
laptop$ mkdir -p /srv/plans; mount -t tmpfs plans /srv/plans
laptop$ for i in 1 2 3; do head -c 1000000 /dev/urandom > /srv/plans/house$i; done
laptop$ sh keep.sh 2026-12-21; echo "exit code $?"
--link-dest arg does not exist: /srv/keep/last
exit code 0
laptop$ sh keep.sh 2026-12-22
laptop$ rm /srv/plans/house2; echo changed > /srv/plans/house3
laptop$ sh keep.sh 2026-12-23
files$ du -sh /srv/keep/*
2.9M	/srv/keep/2026-12-21
4.0K	/srv/keep/2026-12-22
8.0K	/srv/keep/2026-12-23
0	/srv/keep/last
```

(The remark in the first night is right: there is no last night yet.) Each folder looks like a complete copy, and only the first one costs space. **Prove it, twice.** First the night without the disk, and then the drawing that is missed:

```text
laptop$ umount /srv/plans; ls /srv/plans
laptop$ sh keep.sh 2026-12-24; echo "exit code $?"
keep: /srv/plans is not mounted. Nothing done.
exit code 1
laptop$ mount -t tmpfs plans /srv/plans
laptop$ rsync -a root@192.168.20.5:/srv/keep/2026-12-22/house2 /srv/plans/; ls -l /srv/plans
total 980
-rw-r--r-- 1 root root 1000000 Dec 25 04:13 house2
```

Without this second proof you don't have a backup, you have a hope. Repeat it every few months, with a real file. Three more things belong to it:

- **The disk itself.** Somebody attached it by hand, and nothing typed by hand survives a restart. Its place is a line in `/etc/fstab`. `sudo mount -a` tries this file at once, and `findmnt /srv/plans` shows whether it worked.
- **Old nights must go**, or the disk fills up in the end. On `files`, this line keeps the last thirty: `cd /srv/keep && ls -d 20* | head -n -30 | xargs -r rm -r`. The files that a newer night still needs stay, because a file only disappears when no folder points to it any more.
- **Who can delete the copies?** Here, everybody who can log in from the laptop. If that machine is broken into, the copies are gone as well. It is safer if the backup machine comes and *fetches* the files, and the other one has no key for it.

### FTP and its second connection

The lab has no FTP server by itself. `sudo apt install vsftpd` and `sudo ./netlab.sh extra ftp` start one on `web`, out in the data centre. (Your computer then runs one more copy for itself. `sudo systemctl disable --now vsftpd` switches that one off.) `curl -v` shows the conversation. First in passive mode, which is what curl does by itself:

```text
laptop$ curl -v ftp://192.0.2.80/readme.txt 2>&1 | grep '^[<>a-z]'
> USER anonymous
< 331 Please specify the password.
> PASS ftp@example.com
< 230 Login successful.
> PWD
< 257 "/" is the current directory
> EPSV
< 229 Entering Extended Passive Mode (|||50004|)
> TYPE I
< 200 Switching to Binary mode.
> SIZE readme.txt
< 213 15
> RETR readme.txt
< 150 Opening BINARY mode data connection for readme.txt (15 bytes).
< 226 Transfer complete.
welcome aboard
```

`(|||50004|)` means "I am waiting on port 50004". Now active, from the same laptop, which is behind the office's NAT:

```text
laptop$ curl -v --ftp-port - ftp://192.0.2.80/readme.txt 2>&1 | grep '^[<>a-z]'
< 220 (vsFTPd 3.0.5)
> USER anonymous
< 331 Please specify the password.
> PASS ftp@example.com
< 230 Login successful.
> PWD
< 257 "/" is the current directory
> EPRT |1|192.168.10.20|40479|
< 500 Illegal EPRT command.
> PORT 192,168,10,20,172,85
< 500 Illegal PORT command.
curl: (30) Failed to do PORT
```

The laptop says "come to 192.168.10.20". The server sees that this is not the address the question came from, and refuses. (Many other servers would simply try, and then nothing happens for a minute.) From the machine `dns`, which is in the same network as `web`, active mode works:

```text
dns$ curl -v --ftp-port - ftp://192.0.2.80/readme.txt 2>&1 | grep '^[<>a-z]'
< 220 (vsFTPd 3.0.5)
> USER anonymous
< 331 Please specify the password.
> PASS ftp@example.com
< 230 Login successful.
> PWD
< 257 "/" is the current directory
> EPRT |1|192.0.2.53|34569|
< 200 EPRT command successful. Consider using EPSV.
...
```

Who opens the second connection? Let `tcpdump` on `web` show only the first packet of each connection, while the laptop fetches the file in passive mode, and after that `dns` in active mode. (The ends of the lines are left out.)

```text
web$ tcpdump -t -n -i eth0 'tcp[tcpflags] & (tcp-syn|tcp-ack) == tcp-syn'
IP 203.0.113.2.45262 > 192.0.2.80.21: Flags [S]
IP 203.0.113.2.45332 > 192.0.2.80.50007: Flags [S]
```

```text
web$ tcpdump -t -n -i eth0 'tcp[tcpflags] & (tcp-syn|tcp-ack) == tcp-syn'
IP 192.0.2.53.40782 > 192.0.2.80.21: Flags [S]
IP 192.0.2.80.40647 > 192.0.2.53.43369: Flags [S]
```

The last line is the one to remember. In active mode, the second connection comes *from the server*.

And this is what somebody on the way hears, here on the office's router, when the scanner logs in with the password `harbor7` (on the laptop: `curl -u anonymous:harbor7 ftp://192.0.2.80/`):

```text
gw$ tcpdump -l -n -A -i eth2 'tcp port 21' | grep --line-buffered -E -o '(USER|PASS) .*'
USER anonymous
PASS harbor7
```

### The scanner hangs: find it, repair it, prove it

Somebody has "secured" the web server with a firewall that lets in only port 21. (The first line allows the answers to connections that exist already.)

```text
web$ nft 'add table ip guard; add chain ip guard in { type filter hook input priority 0; policy drop; }; add rule ip guard in ct state established accept; add rule ip guard in tcp dport 21 accept'
laptop$ curl -sS -m 6 -T /etc/hostname ftp://192.0.2.80/scans/
curl: (28) Operation timed out after 6002 milliseconds with 0 bytes received
```

The scanner cannot deliver its page. **Find it.** How far does it get?

```text
laptop$ curl -v -m 4 ftp://192.0.2.80/ 2>&1 | grep '^[<>a-z]'
< 220 (vsFTPd 3.0.5)
> USER anonymous
< 331 Please specify the password.
> PASS ftp@example.com
< 230 Login successful.
> PWD
< 257 "/" is the current directory
> EPSV
< 229 Entering Extended Passive Mode (|||50001|)
curl: (28) Operation timed out after 4002 milliseconds with 0 bytes received
web$ tcpdump -t -n -i eth0 'tcp dst portrange 50000-50009'
IP 203.0.113.2.50920 > 192.0.2.80.50006: Flags [S]
IP 203.0.113.2.50920 > 192.0.2.80.50006: Flags [S]
IP 203.0.113.2.50920 > 192.0.2.80.50006: Flags [S]
```

The login works. After `EPSV`, silence. (The two commands ran one after the other, and so the port is another one.) On the server you see the same first packet three times, to a port from the server's own range. A client repeats it only if nobody has answered. So the packets arrive at the machine, and the firewall on it drops them.

**Repair it.** Which ports does the server offer? Its settings say so (`grep pasv /run/netlab/ftp/vsftpd.conf`): 50000 to 50009. Allow exactly these, and not "everything above 1024". **The proof** is a page in the folder:

```text
web$ nft add rule ip guard in tcp dport 50000-50009 accept
laptop$ curl -sS -m 6 -T /etc/hostname ftp://192.0.2.80/scans/; curl -sS ftp://192.0.2.80/scans/
-rw-------    1 109      109             7 Dec 24 11:33 hostname
```

If a server names no fixed range, give it one first. Then take the firewall away again with `web$ nft delete table ip guard`.

## Build it by hand

You will build rsync's trick: find out what is new in a file without seeing the old one. It is about 65 lines.

### Build 1: Two checksums

```python
import hashlib
from random import Random


def weak(block: bytes) -> tuple[int, int]:
    """Two running sums. Cheap, and quick to move along by one byte."""
    a = sum(block) % 65536
    b = sum((len(block) - i) * x for i, x in enumerate(block)) % 65536
    return a, b


def move_on(a: int, b: int, size: int, out: int, into: int) -> tuple[int, int]:
    """One byte leaves on the left, one comes in on the right. No need to add up everything again."""
    a = (a - out + into) % 65536
    return a, (b - size * out + a) % 65536


def strong(block: bytes) -> bytes:
    return hashlib.sha256(block).digest()[:8]
```

`move_on` is the heart of it. Check it with a small example on paper: from `[1, 2, 3]` to `[2, 3, 4]`.

### Build 2: Describe what you have

```python
def describe(old: bytes, size: int) -> dict[tuple[int, int], dict[bytes, int]]:
    """The receiver has the old file. It sends two numbers for every block, not the block itself."""
    table: dict[tuple[int, int], dict[bytes, int]] = {}
    for n, at in enumerate(range(0, len(old) - size + 1, size)):
        block = old[at:at + size]
        table.setdefault(weak(block), {})[strong(block)] = n
    return table
```

### Build 3: Find it again at any position

```python
def delta(new: bytes, table: dict, size: int) -> list[int | bytes]:
    """The sender has the new file. It looks at every position for a block that the other side has."""
    out: list[int | bytes] = []
    plain, at = bytearray(), 0
    a, b = weak(new[:size])
    while at + size <= len(new):
        same = table.get((a, b))
        n = same.get(strong(new[at:at + size])) if same else None          # the expensive check only on suspicion
        if n is not None:
            if plain:
                out.append(bytes(plain))
                plain.clear()
            out.append(n)
            at += size
            a, b = weak(new[at:at + size])
        else:
            plain.append(new[at])
            if at + size < len(new):
                a, b = move_on(a, b, size, new[at], new[at + size])
            at += 1
    plain += new[at:]
    return out + ([bytes(plain)] if plain else [])
```

### Build 4: Put it together

```python
def rebuild(old: bytes, recipe: list[int | bytes], size: int) -> bytes:
    return b"".join(old[p * size:(p + 1) * size] if isinstance(p, int) else p for p in recipe)


def cost(recipe: list[int | bytes]) -> int:
    return sum(4 if isinstance(p, int) else len(p) for p in recipe)
```

### Build 5: Use it

```python
size = 700
old = Random(1).randbytes(400_000)
table = describe(old, size)
fingerprints = (len(old) // size) * (4 + 8)
print(f"the file has {len(old):,} bytes. {fingerprints:,} bytes describe the old version.\n")
print(f"{'what has changed':34}{'new bytes':>10}{'all sent':>10}")
for label, new in (
    ("nothing", old),
    ("5 bytes added at the front", b"hello" + old),
    ("one byte changed in the middle", old[:200_000] + b"\0" + old[200_001:]),
    ("the two halves swapped", old[200_000:] + old[:200_000]),
    ("a completely different file", Random(2).randbytes(400_000)),
):
    recipe = delta(new, table, size)
    assert rebuild(old, recipe, size) == new
    plain = sum(len(p) for p in recipe if isinstance(p, bytes))
    print(f"{label:34}{plain:10,}{cost(recipe) + fingerprints:10,}")
```

These are five kinds of change. Put the five pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 5 inside `if __name__ == "__main__":`.

### Check it

```text
the file has 400,000 bytes. 6,852 bytes describe the old version.

what has changed                   new bytes  all sent
nothing                                  300     9,436
5 bytes added at the front               305     9,441
one byte changed in the middle         1,000    10,132
the two halves swapped                 1,000    10,132
a completely different file          400,000   406,852
```

- With five bytes at the front, 305 new bytes are sent. The real rsync needed only 5. It also describes the last block, which is shorter than the others. That is the first exercise below.
- Swapping the two halves costs almost nothing. The blocks are found wherever they are.
- With a completely different file, it costs *more* than simply copying. rsync cannot save anything here.
- **Break it on purpose:** look only at the positions 0, 700, 1400. Replace the four lines after `else:` with `plain += new[at:at + size]`, `at += size` and `a, b = weak(new[at:at + size])`. Now "5 bytes added at the front" costs 400,005 new bytes, the whole file. The one changed byte in the middle still costs only 1,000, because nothing has moved there.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. The last block is shorter than 700 bytes, and is always sent. Describe it as well. (Now "nothing" costs 0 new bytes, and "5 bytes at the front" costs 5, as with the real rsync.)
2. What is the best block size for a file of 1 GB, if about ten places have changed? Small blocks need many checksums, and large ones send a lot for each change. (About 34,600 bytes. Then 0.7 MB are sent, instead of 17 MB with blocks of 700. rsync takes roughly the square root of the size, which is almost as good.)
3. A file is encrypted before it is copied. Then one letter in it changes. What can rsync still save? (Nothing. Good encryption looks completely different every time, so all 400,000 bytes are sent. This is why backup programs first cut into blocks and compare, then compress, and encrypt last.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
from math import isqrt


def describe_all(old: bytes, size: int) -> tuple[dict, bytes]:
    """1. The same table, and besides it the short block at the end."""
    return describe(old, size), old[len(old) - len(old) % size:]


def delta_all(new: bytes, table: dict, last: bytes, size: int) -> int:
    """How many bytes are really new, if the end is known as well?"""
    recipe = delta(new, table, size)
    fresh = sum(len(p) for p in recipe if isinstance(p, bytes))
    at_the_end = new.endswith(last) and isinstance(recipe[-1], bytes)
    return fresh - (len(last) if at_the_end else 0)


def sent(length: int, places: int, size: int) -> int:
    """2. 12 bytes describe a block, and each changed place costs a block."""
    return length // size * 12 + places * size


def scramble(data: bytes, start: int) -> bytes:
    """3. A toy cipher. Real ones take a new start for every file, too."""
    noise = Random(start).randbytes(len(data))
    return bytes(x ^ y for x, y in zip(data, noise))


size, old = 700, Random(1).randbytes(400_000)
table, last = describe_all(old, size)
for label, new in (("nothing", old), ("5 bytes at the front", b"hello" + old)):
    print(f"1. {label}: {delta_all(new, table, last, size)} new bytes")

GB = 10 ** 9
best = min(range(1000, 200_000, 100), key=lambda s: sent(GB, 10, s))
for s in (700, isqrt(GB), best):
    print(f"2. blocks of {s:6,} bytes: {sent(GB, 10, s):10,} bytes sent")

new = b"X" + old[1:]
recipe = delta(scramble(new, 8), describe(scramble(old, 7), size), size)
print(f"3. one letter changed, then encrypted: {cost(recipe):,} bytes")
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
receiver, has the old file:
  for each block: send (weak checksum, strong checksum)

sender, has the new file:
  slide a window over it, byte by byte; keep the weak checksum up to date
    known, and the strong one fits?   write "block n"; jump a whole block ahead
    otherwise                         write down this byte; move on by one

receiver: follow the recipe
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import hashlib
from random import Random


def weak(block: bytes) -> tuple[int, int]:
    """Two running sums. Cheap, and quick to move along by one byte."""
    a = sum(block) % 65536
    b = sum((len(block) - i) * x for i, x in enumerate(block)) % 65536
    return a, b


def move_on(a: int, b: int, size: int, out: int, into: int) -> tuple[int, int]:
    """One byte leaves on the left, one comes in on the right. No need to add up everything again."""
    a = (a - out + into) % 65536
    return a, (b - size * out + a) % 65536


def strong(block: bytes) -> bytes:
    return hashlib.sha256(block).digest()[:8]


def describe(old: bytes, size: int) -> dict[tuple[int, int], dict[bytes, int]]:
    """The receiver has the old file. It sends two numbers for every block, not the block itself."""
    table: dict[tuple[int, int], dict[bytes, int]] = {}
    for n, at in enumerate(range(0, len(old) - size + 1, size)):
        block = old[at:at + size]
        table.setdefault(weak(block), {})[strong(block)] = n
    return table


def delta(new: bytes, table: dict, size: int) -> list[int | bytes]:
    """The sender has the new file. It looks at every position for a block that the other side has."""
    out: list[int | bytes] = []
    plain, at = bytearray(), 0
    a, b = weak(new[:size])
    while at + size <= len(new):
        same = table.get((a, b))
        n = same.get(strong(new[at:at + size])) if same else None          # the expensive check only on suspicion
        if n is not None:
            if plain:
                out.append(bytes(plain))
                plain.clear()
            out.append(n)
            at += size
            a, b = weak(new[at:at + size])
        else:
            plain.append(new[at])
            if at + size < len(new):
                a, b = move_on(a, b, size, new[at], new[at + size])
            at += 1
    plain += new[at:]
    return out + ([bytes(plain)] if plain else [])


def rebuild(old: bytes, recipe: list[int | bytes], size: int) -> bytes:
    return b"".join(old[p * size:(p + 1) * size] if isinstance(p, int) else p for p in recipe)


def cost(recipe: list[int | bytes]) -> int:
    return sum(4 if isinstance(p, int) else len(p) for p in recipe)


if __name__ == "__main__":
    size = 700
    old = Random(1).randbytes(400_000)
    table = describe(old, size)
    fingerprints = (len(old) // size) * (4 + 8)
    print(f"the file has {len(old):,} bytes. {fingerprints:,} bytes describe the old version.\n")
    print(f"{'what has changed':34}{'new bytes':>10}{'all sent':>10}")
    for label, new in (
        ("nothing", old),
        ("5 bytes added at the front", b"hello" + old),
        ("one byte changed in the middle", old[:200_000] + b"\0" + old[200_001:]),
        ("the two halves swapped", old[200_000:] + old[:200_000]),
        ("a completely different file", Random(2).randbytes(400_000)),
    ):
        recipe = delta(new, table, size)
        assert rebuild(old, recipe, size) == new
        plain = sum(len(p) for p in recipe if isinstance(p, bytes))
        print(f"{label:34}{plain:10,}{cost(recipe) + fingerprints:10,}")
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check, and the repair |
| --- | --- | --- |
| FTP: login works, `ls` hangs | The second connection is blocked | `curl -v`: silence after `EPSV` or `PASV`. Allow the server's range of passive ports in its firewall |
| FTP: `500 Illegal PORT command` | Active mode through a NAT | Switch the client to passive |
| FTP: `227 Entering Passive Mode (192,168,...)` from the internet | The server names its private address | Set its public address in its settings (`pasv_address` for vsftpd) |
| rsync copies everything every night | The dates are not kept, or cannot be kept on the far side | `rsync -i` shows the reason for each file. `-t` or `-a`. For USB sticks with FAT: `--modify-window=1` |
| `rsync: command not found` | It must be installed on **both** sides | Install it there, too |
| `protocol version mismatch -- is your shell clean?` | The login prints a greeting | `ssh host true` must print nothing. Remove the greeting from the far side's `.bashrc` |
| `Permission denied` on the far side | You may log in, and not write there | `ssh host ls -ld /the/folder` |
| Large files stop halfway | MTU, or a line that breaks | `rsync --partial` goes on where it stopped. Then find the cause |
| TFTP: the request arrives, and no answer comes back | The answer comes from a new port | The firewall has to know TFTP. On Linux, a rule hands these questions to a helper (`ct helper set`, with an example in `man nft` under *CT HELPER*), and with NAT you load the module `nf_nat_tftp` as well. The module `nf_conntrack_tftp` alone does nothing. On a router you buy, the setting is called *ALG* or *helper* |

## Check yourself

<details class="check">
<summary>The scanner logs in to the FTP server and then says "cannot open data connection". The server stands outside, behind a firewall that allows port 21. What do you change?</summary>
<p>Find out the mode. If it is active, a connection from the server to the scanner is stopped by your NAT: switch to passive. If it is passive, the server's firewall stops the connection to the high port: set a fixed range of passive ports on the server and allow it.</p>
</details>

<details class="check">
<summary>A database file of 10 GB is copied every night with rsync. A single row changes. Does rsync read 10 GB?</summary>
<p>Yes, on both sides, from the disk. It *sends* very little. On a slow line that is a great gain. On a fast one, the disks take longer than a plain copy would, and <code>--whole-file</code> is better.</p>
</details>

<details class="check">
<summary>Copying one file of 1 GB takes 90 seconds. Copying 100,000 files of 10 KB, also 1 GB, takes two hours. Why?</summary>
<p>For every file there is a question and an answer, such as "create this" and "done". Two hours for 100,000 files are 72 ms each, a few round trips. Use rsync, or <code>tar</code> through SSH: <code>tar c photos | ssh files tar x</code>.</p>
</details>

<details class="check">
<summary>Why can a router with NAT help with plain FTP, but not with FTPS?</summary>
<p>It reads the commands, finds the address and port in the text, replaces them, and expects the connection. With FTPS the text is encrypted. It can neither read nor change it.</p>
</details>
