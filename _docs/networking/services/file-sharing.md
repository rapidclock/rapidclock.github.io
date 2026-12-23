---
title: "Shared folders: NFS and SMB"
description: What happens when a folder is really on another machine, why programs then hang for ever, and why two people see different versions of the same file.
level: Intermediate
time: 25 min
prereqs:
  - /networking/services/file-transfer/
  - /networking/transport/tcp-reliability/
next:
  - /networking/services/email/
---

## The problem

The whole office has a drive called `S:`. It looks like a disk, and everyone uses it like one. In the morning, someone pulls a cable in the server room.

On Ann's computer, a program that had a file from `S:` open freezes. She cannot close it. She opens a window to see what is going on, and the window freezes as well. She cannot even restart the computer properly.

With a web page, the browser would have shown an error after a few seconds. **Why does a missing folder paralyse a whole computer?**

## Building the idea

### Step 1: Not copying, but using at a distance

With `scp` you fetch a copy and work on it. A **network file system** goes further. A program calls `open` and `read` as always. The kernel notices that this folder is not on the local disk and turns every call into a question to the server.

The program does not know. That is the beauty of it: every program works with it, without a change. And it is the difficulty. A program expects from a disk that it is quick and always there. A network promises neither.

There are two great families:

- **NFS** (network file system), from the Unix world. TCP port 2049.
- **SMB** (server message block), from the Windows world, also called CIFS after an old version. TCP port 445. On Linux, the program Samba provides it, and macOS uses it too.

### Step 2: What to do if no answer comes?

The server is silent. The kernel has two options:

- **Hard**: ask again and again, until an answer comes. The program waits. It may be hours.
- **Soft**: give up after some time and report an input/output error to the program.

Hard sounds terrible and is the default of NFS. Think of a database that is just writing. With "soft" it gets an error it never gets from a real disk, and many programs do not even check for it. Half of the data is then missing, and nobody has noticed. With "hard" everything stands still, and when the server returns, it goes on **exactly where it stopped**, without damage.

This explains Ann's morning. Every program that touches the folder waits. This includes the file window, which only wanted to show the names.

### Step 3: Asking twice must do no harm

The client asks again if no answer comes. But perhaps the question did arrive, and only the *answer* was lost. Then the server does the same thing twice.

So NFS words its questions carefully. It does not say "append 10 bytes" but "**write these 10 bytes at position 4096**". Done twice, the result is the same. Such an operation is called **idempotent**. You know the same idea from payment systems.

It does not work for everything. If you delete a file twice, the second time gives an error. For this, servers remember their latest answers for a while and repeat them.

### Step 4: A handle, not a name

When a file is opened, the client gets a **file handle**, a number that stands for this file and not for its name. If someone renames the file, the handle still fits.

If someone *deletes* it, or if the server's disk is replaced, the handle leads to nothing. The message is famous: `Stale file handle`. The cure is to open the file or the folder again, and in the worst case to mount it again.

### Step 5: Who sees what, and when?

Every read over the network would be far too slow. So each client keeps copies in memory. And with that, you have the problem from [DNS](/networking/services/dns-in-practice/) again: copies grow old.

NFS promises only this much: when you **open** a file, you see everything that others had written before they **closed** it. This is called **close-to-open**. In between, anything can happen. If two people have the same file open and both write, the last one wins, or a mixture results.

SMB goes about it differently. The server lends out a right: "You alone have this file at the moment, you may keep what you want." If a second person comes, the server first calls the right back. This is called an **oplock** or **lease**. It is why Word can say: "This file is being used by Ann."

### Step 6: Who are you?

SMB knows users. You log in with a name and password, and the server checks what you may do.

Classic NFS (`sec=sys`) knows only machines. The server allows certain *addresses*, and believes them when they say "this is user number 1000". If user 1000 is Ann on one machine and Ben on another, Ben can read Ann's files. Anyone who is the administrator of their own laptop can pretend to be anybody. The one exception is the administrator: the server turns user 0 into `nobody` (**root squash**). For real protection you need Kerberos (`sec=krb5p`).

Neither belongs on the internet. For files outside your own network, there are VPNs.

## What people get wrong

- **"The computer has crashed."** It is waiting. As soon as the server is back, it goes on. A restart does not help as long as the server is away.
- **"`soft` solves the problem."** It turns a pause into possible damage. At most for folders that are only read.
- **"I have saved it, so everyone can see it."** Only when you have closed the file, and they have opened it again.
- **"Permission denied, although I am root."** *Because* you are root. The server has turned you into `nobody`.
- **"The shared folder is slow, so we need a faster line."** Opening 10,000 small files means tens of thousands of round trips. At 20 ms each, a hundred times faster line changes nothing.

## Try it yourself

{% include viz.html type="message-ladder" group="files" title="A file that lies elsewhere" %}

1. How many messages does a program cause that only opens and reads one file?
2. When does the data reach the server's disk for certain?
3. Then switch to the server that is gone. What does the program notice?

## See it for real

First NFS. What does the server offer, and to whom?

```text
laptop$ showmount -e 192.168.20.5
Export list for 192.168.20.5:
/srv/share 192.168.10.0/24
```

Then mount it and use it. `-v` shows what is being tried:

```text
laptop$ mount -v -t nfs4 192.168.20.5:/ /mnt/s
mount.nfs4: timeout set for Tue Dec 22 23:28:18 2026
mount.nfs4: trying text-based options 'vers=4.2,addr=192.168.20.5,clientaddr=192.168.10.20'
laptop$ nfsstat -m
/mnt/s from 192.168.20.5:/
 Flags: rw,relatime,vers=4.2,rsize=524288,wsize=524288,namlen=255,hard,proto=tcp,timeo=600,retrans=2,sec=sys,clientaddr=192.168.10.20,local_lock=none,addr=192.168.20.5
```

There is `hard` in the list, and `vers=4.2`, port 2049 and nothing else. (The old version 3 needed several more ports, and `rpcinfo -p` lists them.) A new file, written by the laptop's administrator, belongs to somebody else:

```text
laptop$ echo hello > /mnt/s/new.txt; ls -l /mnt/s
total 8
-rw-r--r-- 1 nobody nogroup  6 Dec 22 23:26 new.txt
-rw-r--r-- 1 root   root    17 Dec 22 23:25 report.txt
```

This is root squash. And now the file server's cable is pulled. A simple `ls`:

```text
laptop$ time timeout 6 ls /mnt/s
(nothing, for 6 seconds)
```

Without `timeout`, which stopped it after six seconds, it would still be standing there. There was no error message. After the cable was plugged in again, `ls` worked, without mounting anything again.

Now SMB. The list of shares, and then one file:

```text
laptop$ smbclient -N -L //192.168.20.5

	Sharename       Type      Comment
	---------       ----      -------
	public          Disk
	books           Disk
	IPC$            IPC       IPC Service (files)
SMB1 disabled -- no workgroup available
```

```text
laptop$ smbclient -N //192.168.20.5/public -c ls; get report.txt /tmp/h/report.txt
getting file \report.txt of size 17 as /tmp/h/report.txt (0.3 KiloBytes/sec) (average 0.3 KiloBytes/sec)
  .                                   D        0  Tue Dec 22 23:19:30 2026
  ..                                  D        0  Tue Dec 22 23:19:30 2026
  report.txt                          N       17  Tue Dec 22 23:25:25 2026

		1484440 blocks of size 1024. 1484436 blocks available
```

There are two errors that you will see often. The first means that the password is wrong, and the second that there is no share with this name:

```text
laptop$ smbclient -U ann%wrong //192.168.20.5/books -c ls
session setup failed: NT_STATUS_LOGON_FAILURE
```

```text
laptop$ smbclient -N //192.168.20.5/nosuch -c ls
tree connect failed: NT_STATUS_BAD_NETWORK_NAME
```

Both came from the server. So the network, port 445 and Samba are all right.

## Build it by hand

You will build a file server that keeps no notes about its clients, and a client with a cache and with patience. Then answers get lost, the server restarts, and a file disappears. It is about 95 lines.

### Build 1: A server without a memory

```python
@dataclass
class File:
    data: bytes = b""
    changed: int = 0                                 # goes up with every change


class Lost(Exception):
    """No answer. The client cannot know whether the question arrived."""


class Server:
    """It keeps no notes about its clients. Every question says everything that is needed."""

    def __init__(self) -> None:
        self.files: dict[int, File] = {}             # by handle, a number that stays the same when renamed
        self.names: dict[str, int] = {}
        self.next, self.up, self.asked = 100, True, 0
        self.lose_reply = False

    def ask(self, what: str, *args):
        self.asked += 1
        if not self.up:
            raise Lost
        result = getattr(self, what)(*args)
        if self.lose_reply:
            self.lose_reply = False
            raise Lost                               # done, but the answer got lost
        return result
```

### Build 2: What you can ask it

```python
def lookup(self, name: str) -> int | str:
    return self.names.get(name, "No such file or directory")

def create(self, name: str) -> int:
    self.names[name] = self.next
    self.files[self.next] = File()
    self.next += 1
    return self.names[name]

def age(self, handle: int) -> int | str:
    return self.files[handle].changed if handle in self.files else "Stale file handle"

def read(self, handle: int, at: int, size: int) -> bytes | str:
    return self.files[handle].data[at:at + size] if handle in self.files else "Stale file handle"

def write(self, handle: int, at: int, data: bytes) -> str:
    """Says where to write. Twice is the same as once."""
    f = self.files[handle]
    f.data, f.changed = f.data[:at].ljust(at, b"\0") + data + f.data[at + len(data):], f.changed + 1
    return "ok"

def append(self, handle: int, data: bytes) -> str:
    """The tempting version. Twice is not the same as once."""
    f = self.files[handle]
    f.data, f.changed = f.data + data, f.changed + 1
    return "ok"

def remove(self, name: str) -> str:
    del self.files[self.names.pop(name)]
    return "ok"
```

Compare `write` and `append`. The whole idea lies in the difference.

### Build 3: A client that does not give up

```python
class Client:
    def __init__(self, server: Server, hard: bool = True) -> None:
        self.server, self.hard = server, hard
        self.copy: dict[int, tuple[int, bytes]] = {}        # handle: (age, content)
        self.log: list[str] = []

    def call(self, what: str, *args, wait=lambda tries: None):
        for tries in range(1, 6 if self.hard else 3):
            try:
                return self.server.ask(what, *args)
            except Lost:
                self.log.append("no reply, asking again")
                wait(tries)
        return "Input/output error" if not self.hard else "still waiting"
```

### Build 4: Copies, and when to trust them

```python
def open(self, name: str) -> int | str:
    """Opening asks: has it changed? Only this makes my copy trustworthy."""
    handle = self.call("lookup", name)
    if isinstance(handle, int):
        now = self.call("age", handle)
        if handle in self.copy and self.copy[handle][0] != now:
            del self.copy[handle]
    return handle

def read(self, handle: int) -> bytes | str:
    if handle in self.copy:
        return self.copy[handle][1]              # no question to the server
    data = self.call("read", handle, 0, 10 ** 6)
    if isinstance(data, bytes):
        self.copy[handle] = (self.call("age", handle), data)
    return data
```

### Build 5: A bad day

```python
s = Server()
ann, ben = Client(s), Client(s)
h = s.create("plan.txt")
ann.call("write", h, 0, b"Monday")

print("two people, one file")
b = ben.open("plan.txt")
print("  ben reads:              ", ben.read(b))
ann.call("write", h, 0, b"Friday")
print("  ann writes Friday, ben: ", ben.read(b), "(his own copy)")
b = ben.open("plan.txt")
print("  ben opens it again:     ", ben.read(b))

print("the reply gets lost, so the client asks twice")
for what, args in (("write", (0, b"100 euros;")), ("append", (b"100 euros;",))):
    f = s.create(f"{what}.txt")
    s.lose_reply = True
    ann.call(what, f, *args)
    print(f"  {what:7}", s.read(f, 0, 99))

print("the server restarts in the middle of it")
s.up = False
fresh = s.create("big.txt")
ann.log.clear()
result = ann.call("write", fresh, 0, b"hello", wait=lambda tries: setattr(s, "up", tries >= 3))
print("  ", result, "after", len(ann.log), "tries without a reply")

print("the server is gone")
s.up = False
print("   a hard mount: ", Client(s).call("age", h), "   a soft mount:", Client(s, hard=False).call("age", h))
s.up = True

s.remove("plan.txt")
ben.copy.clear()
print("ann deletes the file, and ben still has it open:", ben.read(b))
```

### Check it

```text
two people, one file
  ben reads:               b'Monday'
  ann writes Friday, ben:  b'Monday' (his own copy)
  ben opens it again:      b'Friday'
the reply gets lost, so the client asks twice
  write   b'100 euros;'
  append  b'100 euros;100 euros;'
the server restarts in the middle of it
   ok after 3 tries without a reply
the server is gone
   a hard mount:  still waiting    a soft mount: Input/output error
ann deletes the file, and ben still has it open: Stale file handle
```

- Ben sees Monday until he opens the file again. This is close-to-open.
- After a lost answer, `append` has noted 100 euros twice, and `write` once.
- The server's restart costs three tries and does no damage. The client did not have to know about it.
- **Break it on purpose:** in `Client.open`, remove the question for the age. Ben opens the file again and still reads Monday. Without this one small question, there would be no way for two people to work together.

### Take it further

1. Let the server remember its latest answers by a number that the client sends along. Then even `append` is safe to repeat.
2. Add a lease: the server notes who has a file, and asks them back when someone else comes. What happens if this client is switched off?
3. Measure how many questions (`asked`) are needed to open and read 1,000 files. Multiply by 0.5 ms and by 20 ms.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
client, for each call of a program on this folder:
  in my copy, and still allowed to trust it?   answer at once
  ask the server: (handle, position, length)
  no answer?   hard: ask again, for ever.   soft: after a while, report an error

on open:   ask whether the file has changed; if so, throw my copy away
on close:  send everything that is not yet written; wait until it is safely on disk

server:    each question says everything; twice is the same as once
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass, field


@dataclass
class File:
    data: bytes = b""
    changed: int = 0                                 # goes up with every change


class Lost(Exception):
    """No answer. The client cannot know whether the question arrived."""


class Server:
    """It keeps no notes about its clients. Every question says everything that is needed."""

    def __init__(self) -> None:
        self.files: dict[int, File] = {}             # by handle, a number that stays the same when renamed
        self.names: dict[str, int] = {}
        self.next, self.up, self.asked = 100, True, 0
        self.lose_reply = False

    def ask(self, what: str, *args):
        self.asked += 1
        if not self.up:
            raise Lost
        result = getattr(self, what)(*args)
        if self.lose_reply:
            self.lose_reply = False
            raise Lost                               # done, but the answer got lost
        return result


    def lookup(self, name: str) -> int | str:
        return self.names.get(name, "No such file or directory")

    def create(self, name: str) -> int:
        self.names[name] = self.next
        self.files[self.next] = File()
        self.next += 1
        return self.names[name]

    def age(self, handle: int) -> int | str:
        return self.files[handle].changed if handle in self.files else "Stale file handle"

    def read(self, handle: int, at: int, size: int) -> bytes | str:
        return self.files[handle].data[at:at + size] if handle in self.files else "Stale file handle"

    def write(self, handle: int, at: int, data: bytes) -> str:
        """Says where to write. Twice is the same as once."""
        f = self.files[handle]
        f.data, f.changed = f.data[:at].ljust(at, b"\0") + data + f.data[at + len(data):], f.changed + 1
        return "ok"

    def append(self, handle: int, data: bytes) -> str:
        """The tempting version. Twice is not the same as once."""
        f = self.files[handle]
        f.data, f.changed = f.data + data, f.changed + 1
        return "ok"

    def remove(self, name: str) -> str:
        del self.files[self.names.pop(name)]
        return "ok"


class Client:
    def __init__(self, server: Server, hard: bool = True) -> None:
        self.server, self.hard = server, hard
        self.copy: dict[int, tuple[int, bytes]] = {}        # handle: (age, content)
        self.log: list[str] = []

    def call(self, what: str, *args, wait=lambda tries: None):
        for tries in range(1, 6 if self.hard else 3):
            try:
                return self.server.ask(what, *args)
            except Lost:
                self.log.append("no reply, asking again")
                wait(tries)
        return "Input/output error" if not self.hard else "still waiting"


    def open(self, name: str) -> int | str:
        """Opening asks: has it changed? Only this makes my copy trustworthy."""
        handle = self.call("lookup", name)
        if isinstance(handle, int):
            now = self.call("age", handle)
            if handle in self.copy and self.copy[handle][0] != now:
                del self.copy[handle]
        return handle

    def read(self, handle: int) -> bytes | str:
        if handle in self.copy:
            return self.copy[handle][1]              # no question to the server
        data = self.call("read", handle, 0, 10 ** 6)
        if isinstance(data, bytes):
            self.copy[handle] = (self.call("age", handle), data)
        return data


if __name__ == "__main__":
    s = Server()
    ann, ben = Client(s), Client(s)
    h = s.create("plan.txt")
    ann.call("write", h, 0, b"Monday")

    print("two people, one file")
    b = ben.open("plan.txt")
    print("  ben reads:              ", ben.read(b))
    ann.call("write", h, 0, b"Friday")
    print("  ann writes Friday, ben: ", ben.read(b), "(his own copy)")
    b = ben.open("plan.txt")
    print("  ben opens it again:     ", ben.read(b))

    print("the reply gets lost, so the client asks twice")
    for what, args in (("write", (0, b"100 euros;")), ("append", (b"100 euros;",))):
        f = s.create(f"{what}.txt")
        s.lose_reply = True
        ann.call(what, f, *args)
        print(f"  {what:7}", s.read(f, 0, 99))

    print("the server restarts in the middle of it")
    s.up = False
    fresh = s.create("big.txt")
    ann.log.clear()
    result = ann.call("write", fresh, 0, b"hello", wait=lambda tries: setattr(s, "up", tries >= 3))
    print("  ", result, "after", len(ann.log), "tries without a reply")

    print("the server is gone")
    s.up = False
    print("   a hard mount: ", Client(s).call("age", h), "   a soft mount:", Client(s, hard=False).call("age", h))
    s.up = True

    s.remove("plan.txt")
    ben.copy.clear()
    print("ann deletes the file, and ben still has it open:", ben.read(b))
```

</div>
</div>

## When it breaks

| What you see | Likely cause | What to do |
| --- | --- | --- |
| `ls` hangs, Ctrl+C has no effect for a while | Server or network gone, hard mount | `ping` the server, `nc -zv server 2049` |
| `Stale file handle` | File deleted, or the server has a new disk | Leave the folder and enter it again; `umount -l`, then mount |
| `access denied by server while mounting` | Your address is not in the export list | `showmount -e`; are you behind a NAT? |
| `Permission denied` as root | Root squash | Work as a normal user |
| Files belong to `nobody` or to a strange number | User numbers do not agree | `id` on both machines |
| Mounting takes 30 seconds, and then all is fine | The server looks up your name in DNS and gets no answer | Reverse DNS for your address, or `/etc/hosts` |
| `NT_STATUS_LOGON_FAILURE` | Name or password | Try another user with `smbclient` |
| SMB from home: timed out | Providers block port 445 | Use a VPN |

The sixth is no invention. It happened in our lab. The NFS server gave no answer at all, although the port was open, until the laptop's address had a name.

## Check yourself

<details class="check">
<summary>The file server is restarted for an update, which takes four minutes. What happens to a program that is just writing to it over NFS (hard)?</summary>
<p>It pauses for four minutes and a little more, and then goes on. Nothing is lost: what the server has not confirmed, the client sends again.</p>
</details>

<details class="check">
<summary>Ann corrects a file and saves it, and keeps it open in her editor. Ben opens it and sees the old text. Is that a bug?</summary>
<p>Probably not. NFS promises only that he sees what was there when she <em>closed</em> it. Most editors close the file after saving, but not all of them.</p>
</details>

<details class="check">
<summary>A folder with 20,000 small files opens quickly in the office. From the branch, with a line of the same speed and 30 ms of round trip, it takes ten minutes. Why?</summary>
<p>For each file, at least one question is asked: 20,000 times 30 ms are 600 seconds. In the office a round trip takes 0.3 ms. A faster line does not help. Copy it with rsync, or work on a machine that stands beside the server.</p>
</details>

<details class="check">
<summary>You allow NFS access for 192.168.10.0/24 only. A colleague connects their own laptop to the office network. What can they read?</summary>
<p>Everything that any user may read. On their own laptop they can give themselves any user number, and the server believes it. If this matters, use Kerberos or SMB.</p>
</details>
