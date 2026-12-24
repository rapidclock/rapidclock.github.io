---
title: "Shared folders: NFS and SMB"
description: What happens when a folder is really on another machine, why programs then hang for ever, and why two people see different versions of the same file.
level: Intermediate
time: 55 min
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

[The lab](/networking/foundations/the-lab/) has no shared folders by itself. `sudo apt install samba smbclient nfs-kernel-server` and `sudo ./netlab.sh extra share` start both kinds of server on `files`. (Your own computer then runs a copy of each for itself, too. `sudo systemctl disable --now smbd nmbd nfs-server` switches those off.)

### The server's side of NFS

A server shares nothing by itself. There is a list: which folder, for whom, and what they may do. On a real server it is the file `/etc/exports`.

```text
files$ cat /run/netlab/share/exports
# Which folder, for whom, and what they may do. On a server of your own: /etc/exports
/run/netlab/share/plans 192.168.10.20(rw,sync,no_subtree_check,fsid=0)
files$ ss -ltn 'sport = :2049 or sport = :445'
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 0      64           0.0.0.0:2049      0.0.0.0:*
LISTEN 0      50           0.0.0.0:445       0.0.0.0:*
LISTEN 0      64              [::]:2049         [::]:*
LISTEN 0      50              [::]:445          [::]:*
```

One folder, for one address: the laptop. `rw` means read and write, and `sync` that the server says "done" only when the data is safe. (`fsid=0` makes this folder the top one, so that the laptop can simply ask for `/`.) The two ports, 2049 for NFS and 445 for SMB, are the first thing to check if nothing works.

### Use it from the laptop

Open one shell with `sudo ./netlab.sh shell laptop` and stay in it. In the lab, a mounted folder belongs to the shell in which you have mounted it, and vanishes with it.

```text
laptop$ mount -t nfs4 192.168.20.5:/ /mnt
laptop$ nfsstat -m
/mnt from 192.168.20.5:/
 Flags: rw,relatime,vers=4.2,rsize=1048576,wsize=1048576,namlen=255,hard,proto=tcp,timeo=600,retrans=2,sec=sys,clientaddr=192.168.10.20,local_lock=none,addr=192.168.20.5
```

There is `hard` in the list, and `vers=4.2`, and `proto=tcp`. Now read a file, write one, and look who owns what. (`-n` shows the numbers instead of the names. `2>/dev/null` throws error messages away.)

```text
laptop$ cat /mnt/plan.txt; echo hello > /mnt/new.txt; ls -ln /mnt 2>/dev/null
Monday: paint the hull
total 12
-rw------- 1  5001  5001 13 Dec 24 11:35 ann.txt
-rw-r--r-- 1 65534 65534  6 Dec 24 11:36 new.txt
-rw-r--r-- 1     0     0 23 Dec 24 11:35 plan.txt
```

The laptop's administrator has written `new.txt`, and it belongs to user 65534, whose name is `nobody`. This is root squash. It has a second effect:

```text
laptop$ cat /mnt/ann.txt
cat: /mnt/ann.txt: Permission denied
laptop$ setpriv --reuid=ann cat /mnt/ann.txt
salary: 4200
```

`ann.txt` is only for Ann, user 5001. The administrator is turned into `nobody` and gets nothing. But with one short command, they become Ann. No password was asked. The server hears "I am number 5001" and believes it.

### "Access denied by server": find it, repair it, prove it

The computer `desk` would like to have the folder, too:

```text
desk$ mount -t nfs4 192.168.20.5:/ /mnt
mount.nfs4: access denied by server while mounting 192.168.20.5:/
```

**Find it.** The message says it itself: the *server* has answered, and it says no. So the network and the port are fine, and it is about the list. There is only the laptop in it.

**Repair it.** Add the second address to the line. (You can use an editor instead of `sed`.)

```text
files$ sed -i 's/192.168.10.20(.*/& 192.168.10.30(rw,sync,no_subtree_check,fsid=0)/' /run/netlab/share/exports
files$ tail -1 /run/netlab/share/exports
/run/netlab/share/plans 192.168.10.20(rw,sync,no_subtree_check,fsid=0) 192.168.10.30(rw,sync,no_subtree_check,fsid=0)
desk$ mount -t nfs4 192.168.20.5:/ /mnt
mount.nfs4: access denied by server while mounting 192.168.20.5:/
```

Still no. The list has changed, and the server has not read it. On a real server the command is `sudo exportfs -ra`. In the lab:

```text
$ sudo ./netlab.sh reload nfs
desk$ mount -t nfs4 192.168.20.5:/ /mnt && cat /mnt/plan.txt
Monday: paint the hull
```

The page is there, and this is **the proof**. But look at what else you have allowed:

```text
desk$ id ben
uid=5001(ben) gid=5001 groups=5001
desk$ setpriv --reuid=ben cat /mnt/ann.txt
salary: 4200
```

On `desk`, number 5001 belongs to Ben. Nobody has done anything bad, and Ben can read Ann's salary. The numbers have to be the same on all machines (large companies keep one list of users for all), or you use SMB or Kerberos, where people have to prove who they are.

### The server vanishes

Before you pull the cable, put a new file on the server. (The laptop may still show files that it has read before, from its own copies.)

```text
files$ echo 'Friday: set sail' > /run/netlab/share/plans/friday.txt
sw2$ ip link set files down
laptop$ timeout 5 cat /mnt/friday.txt; echo "exit code $?"
exit code 124
```

For five seconds, nothing. There was no error message, and without `timeout` it would still be standing there. (Exit code 124 is how `timeout` says that it had to stop the program.) Now let one wait in the background, and look at it:

```text
laptop$ cat /mnt/friday.txt &
laptop$ ps -o pid,stat,args -C cat
    PID STAT COMMAND
  48189 D    cat /mnt/friday.txt
```

**`D` is the sign to remember.** It means: this program waits for a disk, or for something that looks like a disk. If a computer "hangs", and `ps` shows several programs with a `D`, look for a network folder, and not for a fault in the programs. A restart of the computer does not help, and the programs do not need a repair. The server does:

```text
sw2$ ip link set files up
laptop$ time wait
Friday: set sail

real	0m3.170s
```

Three seconds after the cable was back, the program got its answer. It does not know that anything has happened.

And the same with a soft mount, which gives up:

```text
laptop$ mount -t nfs4 -o soft,timeo=10,retrans=1 192.168.20.5:/ /mnt
files$ echo 'Sunday: rest' > /run/netlab/share/plans/sunday.txt
sw2$ ip link set files down
laptop$ time cat /mnt/sunday.txt
cat: /mnt/sunday.txt: Input/output error

real	0m12.090s
```

Twelve seconds, and then an error that looks like a broken disk. `cat` reports it. A program that is just writing its data, and does not look, loses them.

### A stale handle

The laptop's shell stands in a folder, and on the server somebody deletes it:

```text
files$ mkdir /run/netlab/share/plans/old
laptop$ cd /mnt/old
files$ rm -r /run/netlab/share/plans/old
laptop$ ls
ls: cannot open directory '.': Stale file handle
```

The cure is to leave the folder, and to enter it again: `cd /; cd /mnt`. If even the top folder is stale (the server has a new disk), then `umount -l /mnt`, and mount again.

### SMB

What does the server offer? `-N` means "without a password":

```text
laptop$ smbclient -N -L //192.168.20.5
 Sharename       Type      Comment
 ---------       ----      -------
 public          Disk      for everybody, only to read
 books           Disk      only for Ann
 IPC$            IPC       IPC Service (files)
SMB1 disabled -- no workgroup available
laptop$ smbclient -N //192.168.20.5/public -c 'ls; get report.txt /tmp/report.txt'
getting file \report.txt of size 18 as /tmp/report.txt (0.4 KiloBytes/sec) (average 0.4 KiloBytes/sec)
  .                                   D        0  Thu Dec 24 11:35:55 2026
  ..                                  D        0  Thu Dec 24 11:35:55 2026
  report.txt                          N       18  Thu Dec 24 11:35:55 2026
```

`books` is only for Ann. Here the server does not believe a number. It wants a password:

```text
laptop$ smbclient -U 'ann%sunny day' //192.168.20.5/books -c 'get 2026.csv -'
fuel;1200
rope;80
getting file \2026.csv of size 18 as - (0.6 KiloBytes/sec) (average 0.6 KiloBytes/sec)
laptop$ smbclient -U 'ann%rainy day' //192.168.20.5/books -c ls
session setup failed: NT_STATUS_LOGON_FAILURE
laptop$ smbclient -N //192.168.20.5/books -c ls
tree connect failed: NT_STATUS_ACCESS_DENIED
laptop$ smbclient -N //192.168.20.5/nosuch -c ls
tree connect failed: NT_STATUS_BAD_NETWORK_NAME
```

These are the three errors that you will see most: wrong name or password (`LOGON_FAILURE`), right person but not allowed (`ACCESS_DENIED`), and no share with this name (`BAD_NETWORK_NAME`). All three came from the server. So the network, port 445 and Samba are all right.

To use a share like a disk, install `cifs-utils`, and then `mount -t cifs //192.168.20.5/books /mnt -o username=ann`.

### Two locks on one door: find it, repair it, prove it

From today, everybody shall be able to put files into `public`:

```text
laptop$ smbclient -N //192.168.20.5/public -c 'put /etc/hostname note.txt'
NT_STATUS_ACCESS_DENIED opening remote file \note.txt
```

**Find it.** The share says `read only = yes`. Change it in the server's settings (on a real server: `/etc/samba/smb.conf`), and let the server read them again:

```text
files$ sed -i '/^\[public\]/,/^\[books\]/s/read only = yes/read only = no/' /run/netlab/share/smb.conf
$ sudo ./netlab.sh reload smbd
laptop$ smbclient -N //192.168.20.5/public -c 'put /etc/hostname note.txt'
NT_STATUS_ACCESS_DENIED opening remote file \note.txt
```

The same message. Most people now go back to the settings and try one thing after the other. But there is a second lock. The server itself is only a program that writes into a folder, and the folder has rights of its own:

```text
files$ ls -ld /run/netlab/share/public
drwxr-xr-x 2 root root 60 Dec 24 11:35 /run/netlab/share/public
```

Only `root` may write here, and a guest is `nobody`. **Repair it and prove it:**

```text
files$ chown nobody /run/netlab/share/public
laptop$ smbclient -N //192.168.20.5/public -c 'put /etc/hostname note.txt; ls'
putting file /etc/hostname as \note.txt (0.2 kb/s) (average 0.2 kb/s)
  .                                   D        0  Thu Dec 24 11:36:48 2026
  ..                                  D        0  Thu Dec 24 11:36:48 2026
  note.txt                            A        7  Thu Dec 24 11:36:48 2026
  report.txt                          N       18  Thu Dec 24 11:35:55 2026
```

Remember this order for every "access denied" on a shared folder: *Who does the server think I am? What does the share allow? What does the folder allow?* All three have to say yes. The strictest one wins.

Clean up with `sudo ./netlab.sh fix`.

## Build it by hand

You will build a file server that keeps no notes about its clients, and a client with a cache and with patience. Then answers get lost, the server restarts, and a file disappears. It is about 95 lines.

### Build 1: A server without a memory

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
```

### Build 2: What you can ask it

These functions belong to the class `Server`, so they are indented.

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

And these two belong to the class `Client`:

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

### Build 5: Use it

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

This is a bad day at the office. Put the five pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 5 inside `if __name__ == "__main__":`.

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

Try each one before you open the solutions. The results to expect are in brackets.

1. Let the server remember its latest answers by a number that the client sends along. Then even `append` is safe to repeat. (With a lost reply, the file contains `100 euros;` once, and not twice.)
2. Add a lease: the server notes who has a file, and asks them back when someone else comes. What happens if this client is switched off? (The other one has to wait until the lease has run out. That is why a lease has an end: 30 seconds, for example, and whoever still needs it asks again in time.)
3. Count how many questions (`asked`) are needed to open and read 1,000 files. Multiply by 0.5 ms and by 20 ms. (4,000 questions. 2 seconds in the office, 80 seconds from the branch, for the same files over a line of the same speed.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".


class Remembering(Server):
    """1. Every question has a number. A number that comes again gets the
    old answer, and nothing is done twice."""

    def __init__(self) -> None:
        super().__init__()
        self.answers: dict[tuple[str, int], object] = {}

    def once(self, who: str, number: int, what: str, *args):
        if (who, number) not in self.answers:
            self.answers[who, number] = getattr(self, what)(*args)
        if self.lose_reply:
            self.lose_reply = False
            raise Lost
        return self.answers[who, number]


class Lease:
    """2. A right that is lent out, and that ends by itself."""

    def __init__(self, seconds: int) -> None:
        self.seconds, self.holder, self.until = seconds, "", 0

    def want(self, who: str, now: int, holder_answers: bool) -> str:
        if self.holder not in ("", who) and now < self.until:
            if not holder_answers:
                return f"{who} waits {self.until - now} s"
            print(f"   {self.holder} gives it back")
        self.holder, self.until = who, now + self.seconds
        return f"{who} has it"


s = Remembering()
h = s.create("money.txt")
s.lose_reply = True
for attempt in (1, 2):
    try:
        print("1.", s.once("ann", 7, "append", h, b"100 euros;"),
              s.read(h, 0, 99), "after question", attempt)
    except Lost:
        print("1. no reply to question", attempt)

lease = Lease(30)
print("2.", lease.want("ann", 0, True))
print("2.", lease.want("ben", 10, True))
print("2.", lease.want("ann", 20, False), "(ben's computer is off)")
print("2.", lease.want("ann", 40, False))

s, names = Server(), [f"{n}.txt" for n in range(1000)]
for name in names:
    s.create(name)
ann = Client(s)
for name in names:
    ann.read(ann.open(name))
for trip in (0.5, 20):
    print(f"3. {s.asked} questions, {s.asked * trip / 1000:.0f} s at {trip} ms")
```

</details>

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

| What you see | Likely cause | How to check, and the repair |
| --- | --- | --- |
| A program hangs, Ctrl+C has no effect for a while | Server or network gone, hard mount | `ps` shows `D`. `ping` the server, `nc -zv server 2049`. Repair the server or the way to it, and the program goes on |
| `Stale file handle` | Folder deleted, or the server has a new disk | Leave the folder and enter it again. `umount -l`, then mount |
| `access denied by server while mounting` | Your address is not in the server's list | On the server: `/etc/exports`, then `sudo exportfs -ra`. Are you behind a NAT? Then the server sees another address |
| `Permission denied` as root | Root squash | Work as a normal user |
| Files belong to `nobody` or to a strange number | User numbers do not agree | `id` on both machines. Give people the same number everywhere |
| Mounting takes 30 seconds, and then all is fine | The server looks up your name in DNS and gets no answer | Reverse DNS for your address (`dig -x ADDRESS`, see [DNS](/networking/services/dns/)), or `/etc/hosts` on the server |
| `NT_STATUS_LOGON_FAILURE` | Name or password | Try it with `smbclient`. On the server, `smbpasswd ann` sets a new one |
| `NT_STATUS_ACCESS_DENIED` | One of the two locks | The share in `smb.conf`, then the rights of the folder. `testparm` checks the settings for typing mistakes |
| SMB from home: timed out | Providers block port 445 | Use a VPN |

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
