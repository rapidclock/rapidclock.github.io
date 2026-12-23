---
title: "Moving files: SCP, SFTP, rsync, FTP"
description: Choose the right way to copy files, understand why FTP and firewalls never got along, and send 300 bytes instead of 400,000.
level: Intermediate
time: 25 min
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
- **"`rsync a b` and `rsync a/ b` are the same."** With the slash it copies the *contents* of `a`, and without it the folder itself, to `b/a`.
- **"The transfer is slow, so the line is slow."** With 40,000 small files, the round trips count, not the bytes. Pack them into one file, or use rsync, which sends them in one stream.
- **"`--delete` tidies up."** It removes everything on the far side that is missing here. If the source folder was empty by mistake, the copy is empty too. Try it with `--dry-run` first.

## Try it yourself

{% include viz.html type="message-ladder" group="ftp" title="FTP, and the second connection" %}

1. In both modes, find the arrow that opens the second connection. In which direction does it go?
2. Put a NAT in front of the laptop in your mind. Which of the two arrows does it stop?
3. Read the commands. What would a listener have learned after the first three?

## See it for real

The first copy with rsync, five files of 400,000 bytes:

```text
laptop$ rsync -av --stats proj/ root@192.168.20.5:/srv/share/in/proj/
Number of regular files transferred: 5
Total file size: 2,000,000 bytes
Literal data: 2,000,000 bytes
Matched data: 0 bytes
Total bytes sent: 2,000,819
Total bytes received: 155
total size is 2,000,000  speedup is 1.00
```

Then five bytes are added to the front of one of the files, and the same command runs again:

```text
laptop$ rsync -av --stats proj/ root@192.168.20.5:/srv/share/in/proj/
f3
Number of regular files transferred: 1
Total file size: 2,000,005 bytes
Literal data: 305 bytes
Matched data: 399,700 bytes
Total bytes sent: 2,762
Total bytes received: 3,467
total size is 2,000,005  speedup is 321.08
```

`Literal data` is what really had to be sent: 305 bytes. `Matched data` was already there. The five new bytes and the last, shorter block are all that crossed the line as content. You will get exactly this number yourself in a moment.

Now FTP, in passive mode. `curl -v` shows the conversation (without its own remarks, which begin with `*`):

```text
laptop$ curl -v ftp://192.168.20.5/readme.txt
< 220 (vsFTPd 3.0.5)
> USER anonymous
< 230 Login successful.
> PWD
< 257 "/" is the current directory
> EPSV
< 229 Entering Extended Passive Mode (|||50009|)
> TYPE I
< 200 Switching to Binary mode.
> SIZE readme.txt
< 213 15
> RETR readme.txt
< 150 Opening BINARY mode data connection for readme.txt (15 bytes).
< 226 Transfer complete.
```

`(|||50009|)` means "I am waiting on port 50009". In active mode, it is the other way round:

```text
laptop$ curl -v --ftp-port - ftp://192.168.20.5/readme.txt
> EPRT |1|192.168.10.20|47003|
< 200 EPRT command successful. Consider using EPSV.
```

These are the first packets of the four connections. Look at who starts the last one:

```text
laptop$ tcpdump -t -n -i eth0 'tcp[tcpflags] & (tcp-syn|tcp-ack) == tcp-syn'
IP 192.168.10.20.43488 > 192.168.20.5.21: Flags [S]
IP 192.168.10.20.33864 > 192.168.20.5.50009: Flags [S]
IP 192.168.10.20.48554 > 192.168.20.5.21: Flags [S]
IP 192.168.20.5.39163 > 192.168.10.20.47003: Flags [S]
```

The fourth comes *from* the server to port 47003 of the laptop. In the office this works. From behind a NAT, it would never arrive.

## Build it by hand

You will build rsync's trick: find out what is new in a file without seeing the old one. It is about 65 lines.

### Build 1: Two checksums

```python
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

### Build 5: Five kinds of change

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

- With five bytes at the front, 305 new bytes are sent. This is the number that the real rsync gave above.
- Swapping the two halves costs almost nothing. The blocks are found wherever they are.
- With a completely different file, it costs *more* than simply copying. rsync cannot save anything here.
- **Break it on purpose:** look only at the positions 0, 700, 1400: in the `else` part, move on by `size` instead of 1. Add up what "5 bytes added at the front" costs now. Nearly the whole file has to be sent again.

### Take it further

1. The last block is shorter than 700 bytes, and is always sent. Describe it as well.
2. What is the best block size for a file of 1 GB, if about ten places have changed? (rsync takes roughly the square root of the size.)
3. A file is encrypted before it is copied. Then one letter in it changes. What can rsync still save? Why do people who make backups care about the order "compress, encrypt, copy"?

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

| What you see | Likely cause | What to do |
| --- | --- | --- |
| FTP: login works, `ls` hangs | The second connection is blocked | Passive mode; allow the server's range of passive ports |
| FTP: `227 Entering Passive Mode (192,168,...)` from the internet | The server names its private address | Set its public address in the server's configuration |
| rsync copies everything every night | Dates or owners cannot be kept on the far side | `rsync -i` shows the reason for each file; `--modify-window=1` for FAT |
| `rsync: command not found` | It must be installed on **both** sides | Install it, or `--rsync-path` |
| `protocol version mismatch -- is your shell clean?` | The login prints a greeting | `ssh host true` must print nothing |
| scp: large files stop halfway | MTU, or a line that breaks | `rsync --partial`, and find the cause |
| TFTP: the request arrives, and no answer comes back | The answer comes from a new port | The firewall has to know TFTP |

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
