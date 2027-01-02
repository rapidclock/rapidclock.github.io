---
title: "Changing a running service"
kind: playbook
description: You have found the fault, and it is one word in a settings file. How to find the right file, change it without breaking anything, make the program notice, and get back if it goes wrong.
level: Intermediate
time: 60 min
prereqs:
  - /networking/services/dhcp/
  - /networking/services/dns-in-practice/
  - /networking/services/http/
next:
  - /networking/services/certificates/
  - /networking/diagnosis/cannot-connect/
---

## The situation

Two hours of searching are over, and you know it: the web server listens only on `127.0.0.1`. Or the name server answers only its own neighbours. Or the DHCP server hands out a router that does not exist any more. The cause is one word in one file, on a machine that sixty people are using at this moment.

Finding faults is one half of the job. This is the other one, and it has its own way of going wrong. Everybody who has worked with servers for some years can tell you about the evening on which they repaired something small, and afterwards nothing worked at all. Nearly always it was one of these four:

- They changed the **wrong file**, and wondered why nothing happened.
- They made a **typing error**, and restarted.
- They changed the right file, and the program **never read it**.
- It got worse, and they did **not know any more how it had been**.

Against each of the four there is a habit that costs ten seconds. This page is about these habits. They are the same for every server program there is.

## The way through

### Step 1: Which program, and which file does it read?

Don't guess, and don't search the disk for something called `nginx.conf`. There may be three. **Ask the program that is running.** The port leads to the process, and the process says with which words it was started. In [the lab](/networking/foundations/the-lab/):

```text
web$ ss -ltnp | grep 0.0.0.0:443
LISTEN 0      511          0.0.0.0:443       0.0.0.0:*    users:(("nginx",pid=8157,fd=7),("nginx",pid=8156,fd=7))
web$ ps -o args -p 8156
COMMAND
nginx: master process nginx -c /run/netlab/nginx.conf
```

There are two numbers, because nginx runs as several processes. If `ps` says only `nginx: worker process`, take another number. Only the *master* shows with which words it was started. `-c` names the file. On a server of your own, the master often has no `-c` either, and then it is the file that was built into the program. Three questions help:

| You want to know | Command |
| --- | --- |
| How does this machine start the program? | `systemctl cat nginx`, and look at the line `ExecStart` |
| Which files does the program really read, all of them together? | `nginx -T`, `sshd -T`, `named-checkconf -p`, `postconf -n` |
| Where does it write what it thinks? | `journalctl -u nginx -n 30`, or a file under `/var/log` |

The second line is the most valuable. Big programs collect their settings from a dozen files, and one of them may take back what another one says. Which one wins depends on the program. For `sshd` it is the *first* value. nginx also takes the first of two sites with the same name, and only warns you: `conflicting server name … ignored`. `sshd -T` prints what the program has understood in the end. `nginx -T` prints the text of all its files, one after the other, so that you can search them in one go:

```text
web$ nginx -T -c /run/netlab/nginx.conf 2>/dev/null | grep "listen\|server_name\|root \|error_log"
error_log /run/netlab/nginx/error.log;
    listen 80; listen [::]:80; listen 443 ssl http2; listen [::]:443 ssl http2;
    server_name www.harbor.example harbor.example;
    root /run/netlab/www;
```

These are the files for the programs of this section:

| Program | Lab | A normal Ubuntu server |
| --- | --- | --- |
| nginx, web | `/run/netlab/nginx.conf` | `/etc/nginx/nginx.conf`, and everything in `/etc/nginx/sites-enabled/` |
| dnsmasq, DHCP and names | `/run/netlab/dnsmasq.conf` | `/etc/dnsmasq.conf`, `/etc/dnsmasq.d/` |
| BIND (`named`), DNS | `/run/netlab/named/named.conf`, and one file per zone | `/etc/bind/named.conf.local`, zones where it says `file` |
| sshd | `/run/netlab/ssh/sshd_config` | `/etc/ssh/sshd_config`, `/etc/ssh/sshd_config.d/` |

### Step 2: Leave a way back

You will stay on the web server for a while, so open a shell there with `sudo ./netlab.sh shell web`:

```text
web$ cd /run/netlab
web$ cp nginx.conf nginx.before
```

Ten seconds, and the evening is saved. After the change, `diff` shows you exactly what you did, and nothing that you only *believe* you did:

```text
web$ sed -i 's/listen 80;/listen 80; listen 8080/' nginx.conf
web$ diff nginx.before nginx.conf
10c10
<     listen 80; listen [::]:80; listen 443 ssl http2; listen [::]:443 ssl http2;
---
>     listen 80; listen 8080 listen [::]:80; listen 443 ssl http2; listen [::]:443 ssl http2;
```

(`sed -i 's/old/new/' file` replaces text in a file. You can do the same in any editor.)

The site should also be reachable on port 8080. Do you see the mistake? If not, that is quite normal. The next step will see it.

**Mind where the copy lies.** Some programs read *everything* in a folder, also a file that ends in `.before`: nginx in `/etc/nginx/sites-enabled/`, dnsmasq in `/etc/dnsmasq.d/`. Then the program gets the old settings along with the new ones. From such a folder, copy to somewhere else, for example `cp /etc/dnsmasq.d/harbor ~/harbor.before`.

If you look after more than one server, put the settings under version control with `git`. Then you also know *who* changed it, *when*, and *why*.

### Step 3: Let the program check the file, before it counts

Every good server program can read its settings, say what it thinks of them, and change nothing:

```text
web$ nginx -t -c /run/netlab/nginx.conf
2026/12/24 15:07:09 [emerg] 8191#8191: invalid parameter "listen" in /run/netlab/nginx.conf:10
nginx: configuration file /run/netlab/nginx.conf test failed
```

Line 10, and the word where it stumbled. The mistake is usually just *before* this word: the semicolon after 8080 is missing. The others can do it too:

| Program | The check | A mistake, and what it says |
| --- | --- | --- |
| nginx | `nginx -t` | a missing semicolon: `invalid parameter "listen" in …nginx.conf:10` |
| BIND, the settings | `named-checkconf` | silence means that all is well |
| BIND, a zone | `named-checkzone harbor.example harbor.zone` | 192.0.2.800: `harbor.zone:9: near '192.0.2.800': bad dotted quad` |
| dnsmasq | `dnsmasq --test` | "roter": `bad dhcp-option at line 11 of …dnsmasq.conf` |
| sshd | `sshd -t` | "PermitRot": `line 6: Bad configuration option: PermitRotLogin` |
| nftables | `nft -c -f rules.nft` | the line, with a mark under the word |
| haproxy | `haproxy -c -f haproxy.cfg` | the line, and what it had expected |

Mind which file is being checked. Without a name, each of them reads its usual file under `/etc`, and says "all is well" about a file that you have not touched. It is the mistake from Step 1 once more. With dnsmasq on Ubuntu it happens very easily: the service reads `/etc/dnsmasq.d/`, and `dnsmasq --test` does not. There, type `dnsmasq --test --conf-dir=/etc/dnsmasq.d`. In the lab, the files are in `/run/netlab`, so name them: `nginx -t -c FILE`, `dnsmasq --test -C FILE`, `sshd -t -f FILE`, and `named-checkconf FILE`.

One thing no check can do: it does not know what you *want*. A wrong address that looks like an address goes through.

### Step 4: Reload, or restart?

A program reads its file when it starts, and then it never looks at it again. You have to tell it, and there are two ways:

- **Reload:** "Read your settings again, and go on working." Connections stay. On a server: `sudo systemctl reload nginx`. In the lab: `sudo ./netlab.sh reload nginx`.
- **Restart:** the program is stopped, and a new one is started. All connections are cut off. `sudo systemctl restart nginx`.

The difference is greatest when the file is broken. First, reload, with the missing semicolon still in the file. (`kill -HUP` is the signal behind `reload`.)

```text
web$ kill -HUP $(cat nginx.pid); sleep 1; tail -n 1 nginx/error.log
2026/12/24 15:07:09 [emerg] 8156#8156: invalid parameter "listen" in /run/netlab/nginx.conf:10
laptop$ curl http://192.0.2.80/
<h1>Harbor</h1>
```

nginx has looked at the file, complained in its log, **and gone on with the old settings.** No customer has noticed anything. (You haven't either, unless you read the log. On Ubuntu, `systemctl reload nginx` tests the file first, and with a mistake in it, it says `Job for nginx.service failed`. This sounds as if the site were down. It is not: `systemctl is-active nginx` still says `active`. Repair the file, and don't restart.) And now restart, with the same file:

```text
$ sudo ./netlab.sh restart nginx
… [emerg] … invalid parameter "listen" in /run/netlab/nginx.conf:10
laptop$ curl http://192.0.2.80/
curl: (7) Failed to connect to 192.0.2.80 port 80 after 49 ms: Couldn't connect to server
```

The old program is gone, and the new one refuses to start. The site is down. This is the evening from the beginning of this page. The way back is there, thanks to step 2:

```text
web$ cp nginx.before nginx.conf
$ sudo ./netlab.sh start nginx
laptop$ curl http://192.0.2.80/
<h1>Harbor</h1>
```

**So: check first. Then reload if you can, and restart only if you must.** When must you? When the program can't do it otherwise:

| Program | Reload is enough for | Needs a restart |
| --- | --- | --- |
| nginx | nearly everything | the address of a port that it already has (see below) |
| BIND | zones and most settings | very little |
| dnsmasq | the lists of names (`/etc/hosts`) | **its whole settings file** |
| sshd | nearly everything. Sessions that are open stay open | the port and the address, on systems where systemd holds the port, such as Ubuntu 24.04: `systemctl daemon-reload`, then `systemctl restart ssh.socket` |

### When reload is not enough: a change that does not arrive

This is the most annoying of the four accidents, because everything looks right. The web server listens only for itself, and you change it. (To follow along, first bring it into this state: `sed -i 's/listen 443/listen 127.0.0.1:443/' nginx.conf`, and `sudo ./netlab.sh restart nginx`.)

```text
web$ ss -ltn | grep ":443"
LISTEN 0      511        127.0.0.1:443       0.0.0.0:*
LISTEN 0      511             [::]:443          [::]:*
web$ sed -i 's/listen 127.0.0.1:443/listen 443/' nginx.conf
$ sudo ./netlab.sh reload nginx
web$ ss -ltn | grep ":443"
LISTEN 0      511        127.0.0.1:443       0.0.0.0:*
LISTEN 0      511             [::]:443          [::]:*
```

The file is right. The check says that it is right. The reload has not complained. And nothing has changed! The log knows why:

```text
web$ tail -n 2 nginx/error.log
2026/12/24 15:07:15 [emerg] 8252#8252: bind() to 0.0.0.0:443 failed (98: Address already in use)
2026/12/24 15:07:15 [emerg] 8252#8252: still could not bind()
```

During a reload, nginx opens the new door before it closes the old one. Port 443 on *all* addresses includes 127.0.0.1, and this one is still taken, by nginx itself. So it gives up and keeps **all** its old settings, not only this one. Here you need the restart:

```text
$ sudo ./netlab.sh restart nginx
web$ ss -ltn | grep ":443"
LISTEN 0      511          0.0.0.0:443       0.0.0.0:*
LISTEN 0      511             [::]:443          [::]:*
```

If "Address already in use" comes at a *start*, it is another program that has the port. `ss -ltnp` says which.

### Step 5: Read the log, then ask from outside

After every change, two looks. The first one goes to the log, because a reload can fail without a word on the screen, as you have just seen. The second one goes to the service itself, **from where its users are**. `curl http://127.0.0.1/` on the server proves that it works for the server.

And prove two things: that the new thing works, and that the old things still do. An example. There is a new page, and it is meant only for the office:

```text
web$ mkdir www/admin; echo '<h1>Office only</h1>' > www/admin/index.html
web$ sed -i 's|root /run/netlab/www;|&\n    location /admin/ { allow 203.0.113.0/29; deny all; }|' nginx.conf
web$ diff nginx.before nginx.conf
13a14
>     location /admin/ { allow 203.0.113.0/29; deny all; }
$ sudo ./netlab.sh reload nginx
laptop$ curl http://192.0.2.80/admin/
<h1>Office only</h1>
dns$ curl -sS -o /dev/null -w '%{http_code}\n' http://192.0.2.80/admin/
403
laptop$ curl http://192.0.2.80/
<h1>Harbor</h1>
```

Three tests: somebody who may, somebody who may not, and the front page. Most people leave out the second one. Without it, you only know that *you* can get in. (Why 203.0.113.0/29, and not the office's 192.168? Because the server never sees 192.168. Our router has translated it. This has cost many people an hour.)

All three are good. You tell the office that it is done, and a minute later somebody calls: "Forbidden." Who is right? You have not tested what *they* type. Nobody types a number:

```text
laptop$ curl -sS -o /dev/null -w '%{http_code}\n' http://www.harbor.example/admin/
403
web$ tail -n 1 nginx/error.log
… [error] … access forbidden by rule, client: 2001:db8:10::20, server: www.harbor.example, request: "GET /admin/ HTTP/1.1" …
```

The log says whom it has sent away. With the name, the laptop comes by IPv6, and the rule knows only IPv4. **Repair it**, and test once more, by name:

```text
web$ sed -i 's|allow 203.0.113.0/29;|& allow 2001:db8:10::/64;|' nginx.conf; nginx -t -c /run/netlab/nginx.conf
$ sudo ./netlab.sh reload nginx
laptop$ curl http://www.harbor.example/admin/
<h1>Office only</h1>
dns$ curl -sS -o /dev/null -w '%{http_code}\n' http://www.harbor.example/admin/
403
```

One question is left for you. The file server also belongs to the office, and it still gets a 403 if it asks by name. Why, and which word is missing? (It comes from the other office network, `2001:db8:20::/64`. "The office" was two networks all the time.)

> Test it the way the users do it: from their place, and with exactly what they type.

### Step 6: Will it survive the night?

You have changed something in a **file**, so the program will find it again after the next restart of the machine. With commands it is different. `ip addr add`, `ip route add`, `nft add rule` and `sysctl -w` change only the memory of the kernel, and after the next power cut they are gone:

| Changed by hand with | Where it has to be written down |
| --- | --- |
| `ip addr`, `ip route` | netplan (`/etc/netplan/*.yaml`) or [NetworkManager](/networking/tools/nmcli/) |
| `nft add rule` | `/etc/nftables.conf`, and its service has to be switched on: `systemctl enable nftables`. On Ubuntu and Debian it is off at first |
| `sysctl -w net.ipv4.ip_forward=1` | a file in `/etc/sysctl.d/`, with a name that ends in `.conf` |
| `ip link … master br0`, VLANs, tunnels | netplan or NetworkManager as well |
| a program started by hand | `systemctl enable --now NAME` |

If you can, restart the machine once while you are still there. An evening on which you wait for it is better than a morning on which everybody else does.

### On one card

1. **Who?** `ss -ltnp`, then `ps` or `systemctl cat`. Which file?
2. **Way back:** `cp file file.before`. If the program reads the whole folder, put the copy somewhere else.
3. **One** change. `diff`.
4. **Check:** `nginx -t`, `named-checkzone`, `sshd -t` …
5. **Reload.** Restart only if you must, and never without the check.
6. **Log**, then a test from outside: somebody who may, somebody who may not, and the old things.
7. **Restart-proof?** Then one line about what and why, for the next person.

And one more rule, for changes to the network or to SSH on a machine that is far away: **keep your session open and test with a second one.** If the second one can't get in, the first one still can. For firewall rules there is a trick with a timer, on the page about [firewalls](/networking/machines/firewalls/).

## Practise

### Somebody has improved something

This script hides one of five mistakes in the settings of one of the lab's programs, and makes the program read them. Copy it without reading it, because the mistakes are written in it. Save it as `hide-setting.sh` next to `netlab.sh`, and run it with `bash hide-setting.sh`:

```bash
lab="sudo ./netlab.sh"; web=/run/netlab/nginx.conf
$lab fix > /dev/null 2>&1
case $((RANDOM % 5)) in
0) sudo sed -i 's/listen 80;/listen 80/' $web; what="restart nginx" ;;
1) sudo sed -i 's|^    root .*|    allow 192.168.0.0/16; deny all;\n&|' $web; what="reload nginx" ;;
2) sudo sed -i 's|root /run/netlab/www|root /run/netlab/ww|' $web; what="reload nginx" ;;
3) sudo sed -i 's/allow-recursion { any; }/allow-recursion { 192.0.2.0\/24; }/' /run/netlab/named/named.conf
   what="reload named" ;;
4) sudo sed -i 's/server=192.0.2.53/server=192.0.2.35/' /run/netlab/dnsmasq.conf; what="restart dnsmasq" ;;
esac
$lab $what > /dev/null 2>&1
echo 'Somebody has "improved" the settings of one program. The laptop says:'
$lab run laptop curl -sS -m 8 -o /dev/null -w 'answer %{http_code}\n' https://www.harbor.example/
```

1. What does the message from the laptop tell you? *Which* of the three programs do you suspect: nginx on `web`, named on `dns`, or dnsmasq on `gw`?
2. Read its log or its check, before you open its file.
3. Repair it with all the steps from the card. Reload or restart?
4. Prove it: the same `curl` again, and `sudo ./netlab.sh check`.

<details class="solution" markdown="1">
<summary>The five mistakes, and how each one shows itself</summary>

**`Failed to connect`, after a few hundred milliseconds.** The port is closed. `ss -ltn` on `web` shows neither 80 nor 443: nginx is not running. Why not? Don't start it, ask the check:

```text
web$ nginx -t -c /run/netlab/nginx.conf
2026/12/24 15:09:05 [emerg] 9805#9805: invalid parameter "listen" in /run/netlab/nginx.conf:10
web$ sed -i 's/listen 80 /listen 80; /' /run/netlab/nginx.conf
$ sudo ./netlab.sh start nginx
```

A missing semicolon, and somebody has *restarted* with it. With a reload, nobody would have noticed anything.

**`answer 403`.** A program has answered and forbids it. Network, name and certificate are fine. The log says whom it has sent away:

```text
web$ tail -n 1 /run/netlab/nginx/error.log
… access forbidden by rule, client: 2001:db8:10::20, server: www.harbor.example, request: "GET / HTTP/2.0" …
web$ grep -n 'allow\|deny' /run/netlab/nginx.conf
13:    allow 192.168.0.0/16; deny all;
web$ sed -i '/deny all/d' /run/netlab/nginx.conf
$ sudo ./netlab.sh reload nginx
```

It was well meant: "only the office". But the server never sees an address from 192.168. Over IPv4 the office comes as 203.0.113.2, and over IPv6 as 2001:db8:10::/64, as the log shows. If the rule is really wanted, it has to name 203.0.113.0/29 and *both* office networks of IPv6: 2001:db8:10::/64 and 2001:db8:20::/64. Without the last one, the file server gets a 403.

**`answer 404`.** The program does not find the page. The log names the path where it has looked:

```text
web$ tail -n 1 /run/netlab/nginx/error.log
… "/run/netlab/ww/index.html" is not found (2: No such file or directory) …
web$ sed -i 's|/run/netlab/ww;|/run/netlab/www;|' /run/netlab/nginx.conf
$ sudo ./netlab.sh reload nginx
```

One `w` too few. `nginx -t` was content with it, because a folder may be missing.

**`Could not resolve host`, at once.** It is about names, and somebody has *answered*. What did they say, and who was it?

```text
laptop$ dig www.harbor.example | grep 'status\|SERVER'
;; ->>HEADER<<- opcode: QUERY, status: REFUSED, id: 45978
;; SERVER: 192.168.10.1#53(192.168.10.1) (UDP)
dns$ dig @192.0.2.53 +short www.harbor.example
web.harbor.example.
192.0.2.80
dns$ grep allow-recursion /run/netlab/named/named.conf
view resolver { match-destinations { any; }; recursion yes; allow-recursion { 192.0.2.0/24; };
```

`REFUSED` means "not for you". A name server has a list of those for whom it looks things up. In BIND it is called `allow-recursion`. This one helps its neighbours in 192.0.2.0/24, and the office is not among them any more. To open it for the whole world would be the wrong repair, because then it is an [open resolver](/networking/design/attacks-and-defences/). Add the office, and nobody else:

```text
dns$ sed -i 's|{ 192.0.2.0/24; }|{ 192.0.2.0/24; 203.0.113.0/29; }|' /run/netlab/named/named.conf
$ sudo ./netlab.sh reload named
```

**`Resolving timed out`, after eight seconds.** Names again, but this time silence. Our router is asked and does not answer, because it is waiting itself. The name server behind it is well if you ask it directly. So with whom does the router speak?

```text
laptop$ dig +short @192.0.2.53 www.harbor.example
web.harbor.example.
192.0.2.80
gw$ grep ^server /run/netlab/dnsmasq.conf
server=192.0.2.35
gw$ sed -i 's/192.0.2.35/192.0.2.53/' /run/netlab/dnsmasq.conf
$ sudo ./netlab.sh restart dnsmasq
```

Two digits have changed places. It is a perfect address, so no check in the world can find it. And here a reload would *not* have helped: dnsmasq reads this file only when it starts.

</details>

### Three more

<details class="check">
<summary>You have changed <code>PasswordAuthentication</code> to <code>no</code> in <code>/etc/ssh/sshd_config</code> and reloaded. The server still asks for passwords. The file is right, and the check is content. What do you type?</summary>
<p><code>sudo sshd -T | grep -i passwordauth</code>. It shows what the program has understood from <em>all</em> its files. On many rented servers, a file in <code>/etc/ssh/sshd_config.d/</code> says <code>yes</code>. sshd takes the <em>first</em> value that it finds, and this folder is read first.</p>
</details>

<details class="check">
<summary>In a zone file, you change an address, and <code>named-checkzone</code> says OK. After the reload, the first name server gives the new address, and the second one still the old one, for days. What have you forgotten?</summary>
<p>The serial number. The second server asks the first one from time to time: "Which number do you have?" If it has not grown, the second one keeps its copy. The next change with a higher number brings both changes over.</p>
</details>

<details class="check">
<summary>A colleague restarts the web server after every change, "to be on the safe side". What do you tell them, in two sentences?</summary>
<p>With a mistake in the file, a restart leaves you with no web server at all, and a reload leaves you with the old one. And every restart cuts off all the people who are in the middle of a download or an order.</p>
</details>

## Check yourself

<details class="check">
<summary>You have changed a file, and nothing changes. What are the three possible reasons, and the one command for each?</summary>
<p>It is not the file that the program reads: <code>ps</code> or <code>systemctl cat</code>. The program has not read it yet: reload, then look at the log. Or another file says something else, and that one counts: <code>nginx -T</code>, <code>sshd -T</code>.</p>
</details>

<details class="check">
<summary>Why does a check like <code>nginx -t</code> not replace the test from outside?</summary>
<p>It knows the grammar and not your intention. An address with two digits exchanged, a rule for the wrong network, a folder that does not exist: all of this is grammatically perfect.</p>
</details>

<details class="check">
<summary>It is five to six in the evening, and the change is "only one word". What decides whether you do it now?</summary>
<p>Not the size of the change, but the way back. Do you have a copy, do you know the command that puts it back, and will you still be here for an hour to see whether it works? If all three are yes, go ahead. If one is no, tomorrow is a good day too.</p>
</details>
