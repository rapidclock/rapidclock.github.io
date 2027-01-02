---
title: "nmcli and Friends: Settings That Stay"
description: What you type with ip is gone tomorrow. Learn who really decides about the network of your machine, how to give it a fixed address that survives a restart, and how to do that over SSH without fear.
kind: tool
tool: nmcli
level: Intermediate
time: 25 min
prereqs:
  - /networking/tools/ip/
  - /networking/services/dhcp/
next:
  - /networking/tools/ss/
  - /networking/diagnosis/map-a-network/
---

## What it is for

You have found the fault. The route was missing, you have added it with [ip](/networking/tools/ip/), and everything works. On Sunday night the server gets its updates and restarts. On Monday morning it is broken again.

`ip` talks to the kernel, and the kernel forgets everything when it is switched off. At every start, a **program** tells it the addresses and routes again. This program has a file in which it is written. So to make something stay, you have to tell **this program**.

The hard part is not the command. The hard part is to know **who is in charge** on this machine, because there are several candidates. If you write into the wrong file, nothing happens at all, and you doubt your sanity.

## Your first run

First ask who is in charge. On most desktops, and on Fedora and Red Hat servers, it is NetworkManager. Its command is `nmcli`:

{% capture out %}

```text
$ nmcli device status
DEVICE  TYPE      [[STATE]]      [[CONNECTION]]
eth0    ethernet  [[connected]]  [[office]]
lo      loopback  [[unmanaged]]  --
```

{% endcapture %}
{% capture notes %}

1. What NetworkManager thinks of this card.
2. **Not the cable, but the name of a set of settings.** This is the central idea: a card is one thing, and a set of settings for it is another. A laptop has one card and thirty sets, one for every Wi-Fi in its life.
3. The card is up and has an address.
4. The set that is in use at the moment.
5. NetworkManager keeps its hands off this one. If your card says `unmanaged`, then **somebody else** is in charge, and `nmcli` won't help you.
{% endcapture %}
{% include anatomy.html out=out notes=notes %}

If you get `NetworkManager is not running`, or `command not found`, look further. (Ubuntu's *server*, so probably your lab's computer, has no `nmcli`. There, go to Level 3, which you can type along. The recordings with `nmcli` come from another virtual machine.)

| Try | If it answers, this one is in charge | It writes to |
| --- | --- | --- |
| `nmcli device status` | NetworkManager | `/etc/NetworkManager/system-connections/`. On Ubuntu since 23.10: `/etc/netplan/90-NM-….yaml` |
| `networkctl` | systemd-networkd, but only if it says `configured` behind your card. It also answers where it is not in charge, and then says `unmanaged` | `/etc/systemd/network/` |
| `ls /etc/netplan` | netplan, on Ubuntu. It writes the files for one of the first two | `/etc/netplan/*.yaml` |
| `cat /etc/network/interfaces` | ifupdown, on Debian servers. (If only `lo` stands in it, look at the other rows) | the same file |
| `networksetup -listallnetworkservices` | You are on a Mac | Nobody edits it by hand |

## What happens underneath

Three levels, one above the other, and each only knows the one below it:

```text
  file          "eth0 shall have 192.168.10.50"           survives a restart
    |  read at the start, and whenever you say "up" or "apply"
  program       NetworkManager, networkd, or netplan
    |  tells the kernel, exactly as you would do it with ip
  kernel        has the address now                       forgets everything
```

`ip` changes only the bottom line. The program above does not notice it, or it notices and puts things "right" again. Then your change disappears after some minutes, as if by magic. **If a setting changes back by itself, somebody above you has another opinion.**

## Level by level

### Level 1: What is set?

```text
host$ nmcli device show eth0
GENERAL.DEVICE:                         eth0
GENERAL.TYPE:                           ethernet
GENERAL.HWADDR:                         52:54:00:12:34:56
GENERAL.MTU:                            1500
GENERAL.STATE:                          100 (connected)
GENERAL.CONNECTION:                     office
GENERAL.CON-PATH:                       /org/freedesktop/NetworkManager/ActiveConnection/2
WIRED-PROPERTIES.CARRIER:               on
IP4.ADDRESS[1]:                         10.0.2.15/24
IP4.GATEWAY:                            10.0.2.2
IP4.ROUTE[1]:                           dst = 10.0.2.0/24, nh = 0.0.0.0, mt = 100
IP4.ROUTE[2]:                           dst = 0.0.0.0/0, nh = 10.0.2.2, mt = 100
IP4.DNS[1]:                             10.0.2.3
IP6.ADDRESS[1]:                         fec0::8ed6:8e21:e215:eda7/64
```

Here everything is in one place: address, router, routes and name server. (This recording comes from a virtual machine in a network called 10.0.2.0.) `mt = 100` is the [metric](/networking/ip/routing/): if a laptop has cable and Wi-Fi at the same time, the smaller number wins.

And what did the DHCP server say exactly?

```text
$ nmcli -f DHCP4 device show eth0
DHCP4.OPTION[2]:                        dhcp_lease_time = 86400
DHCP4.OPTION[3]:                        dhcp_server_identifier = 10.0.2.2
DHCP4.OPTION[4]:                        domain_name_servers = 10.0.2.3
DHCP4.OPTION[6]:                        ip_address = 10.0.2.15
DHCP4.OPTION[25]:                       routers = 10.0.2.2
```

If the wrong server has answered, you see it in `dhcp_server_identifier`.

### Level 2: A fixed address

Two steps: change the set, then use it. (Over SSH, both need `sudo`. Without it you get `Insufficient privileges`.)

```text
$ nmcli connection modify office ipv4.method manual \
    ipv4.addresses 10.0.2.50/24 ipv4.gateway 10.0.2.2 ipv4.dns 10.0.2.3
$ nmcli connection up office
Connection successfully activated
$ ip route
default via 10.0.2.2 dev eth0 proto static metric 100
10.0.2.0/24 dev eth0 proto kernel scope link src 10.0.2.50 metric 100
```

Three things go wrong here again and again:

- **`up` is forgotten.** `modify` changes only the file. You think that it has no effect, and change some more. At the next restart, it all comes at once.
- **`/24` is forgotten.** Then the program takes `/32`: a network with only one machine in it, you.
- **The address is also in the DHCP server's range.** Then somebody else gets it one day. Choose one outside it. Or better: leave the machine on DHCP, and [reserve](/networking/services/dhcp/) the address there.

To go back:

```text
nmcli connection modify office ipv4.method auto ipv4.addresses '' ipv4.gateway '' ipv4.dns ''
nmcli connection up office
```

A route that stays has a plus in front, so that it is added to the others and does not replace them:

```text
nmcli connection modify office +ipv4.routes '10.7.0.0/16 10.0.2.2'
```

### Level 3: Ubuntu servers

There it is written in a file, `/etc/netplan/`*something*`.yaml`. A fresh server has one that is called `50-cloud-init.yaml`. Leave it alone, because the program that made it may write it again. Put your own settings into a file with a *higher* number, such as `60-office.yaml`. The files are laid on top of each other: a later value wins, but lists such as `addresses` are added up, and what only the first file says, stays. So if `dhcp4: true` stands in the first file, write `dhcp4: false` into yours. Otherwise the machine has both addresses.

```text
host$ cat /etc/netplan/60-office.yaml
network:
  version: 2
  ethernets:
    eth0:
      addresses: [192.168.10.20/24]
      routes:
        - to: default
          via: 192.168.10.1
      nameservers:
        addresses: [192.168.10.1]
```

(`sudo chmod 600` on this file, or netplan warns you each time: `Permissions … are too open`. There may be passwords in it.)

Two additions that you will need one day. A second address stands in the same brackets: `addresses: [10.2.0.15/24, 10.2.0.25/24]`. This is how a machine moves without anybody losing it: first both, and when everybody uses the new one, the old one goes. And a route to one single network is one more entry under `routes:`, with the network in place of `default`: `- to: 10.77.200.0/24`, and below it `via: 10.2.0.9`.

The indentation is part of the language. One space too few in front of `routes:`, and:

```text
/etc/netplan/60-office.yaml:6:6: Invalid YAML: inconsistent indentation:
     routes:
     ^
```

Netplan does nothing itself. It translates this file for the program that is really in charge. This is what systemd-networkd gets from it:

```text
[Match]
Name=eth0

[Network]
Address=192.168.10.20/24
DNS=192.168.10.1

[Route]
Destination=0.0.0.0/0
Gateway=192.168.10.1
```

And now the most beautiful command of this page:

```text
sudo netplan try
```

It uses the new settings and asks: "Do you want to keep these settings?" If you don't answer within two minutes, **because you have just locked yourself out**, it puts the old ones back. Over SSH, never use anything else.

**Try it.** You can do that on your lab's computer without any danger, with a card that exists only in software. Write this file, `/etc/netplan/99-office.yaml`:

```yaml
network:
  version: 2
  dummy-devices:
    office0:
      addresses: [10.99.0.1/24]
```

```text
$ sudo chmod 600 /etc/netplan/99-office.yaml; sudo netplan apply
$ ip -4 -br addr show dev office0
office0          UNKNOWN        10.99.0.1/24
$ sudo ip addr add 10.99.0.2/24 dev office0
$ ip -4 -br addr show dev office0
office0          UNKNOWN        10.99.0.1/24 10.99.0.2/24
$ sudo systemctl restart systemd-networkd; sleep 3
$ ip -4 -br addr show dev office0
office0          UNKNOWN        10.99.0.1/24
```

The address from the file has come back, and the one that you typed with `ip` is gone. That is this whole page in six commands. Now change the address in the file to 10.99.0.7, type `sudo netplan try --timeout 20`, and do **not** press Enter. Look at the card from a second window, once at the beginning and once after half a minute:

```text
office0          UNKNOWN        10.99.0.7/24
office0          UNKNOWN        10.99.0.1/24
```

The old address is back. **But open the file: it still says 10.99.0.7.** `try` saves the running network. It does not correct your file. If you leave it like this, the next restart brings the mistake again, and then nobody asks. So after a try that has failed, repair the file at once. (At the end, delete the file, and then `sudo netplan apply` and `sudo ip link del office0`.)

Two things about `try` that you only notice in an emergency:

- **If the change is the address itself,** the window in which `try` waits for your Enter dies with the old address. So the change is *always* taken back, even if it was right. You have to say yes from outside. Log in to the *new* address within the two minutes, and type `sudo pkill -USR1 -f 'netplan try'`. It answers `Configuration accepted.` Or go in two steps: write both addresses into the file (`addresses: [10.99.0.1/24, 10.99.0.7/24]`), move everybody over, and take the old one out next week.
- **With some settings, it refuses.** A bond with `parameters:` is one of them. Then you need [a timer of your own](/networking/link/vlans-and-bonding/#so-that-it-is-still-there-tomorrow).

NetworkManager has the same rope since version 1.40, in a somewhat hidden place. Write your `modify` and your `up` into a small script, `new.sh`, and start it with `sudo nmcli device checkpoint --timeout 120 eth0 -- sh new.sh`. It asks you to type `Yes`. If you don't, it puts back the card **and** the set after two minutes. (`nmcli device modify` changes only the running card, and not the file. It is good for a quick test, but it does not go back by itself.)

### Level 4: Wi-Fi

```text
nmcli device wifi list                          what is there, with channel and signal
nmcli device wifi connect Harbor password …     join
nmcli connection show                           all networks that the machine knows
nmcli connection delete Hotel                   forget one
```

The password in the second line is then in the history of your shell. With `nmcli --ask device wifi connect Harbor` you will be asked for it instead.

### Level 5: On a Mac

There it is `networksetup`. What is called a set of settings on Linux is a *network service* here, and it has a name such as `Wi-Fi` or `Ethernet`:

```text
networksetup -listallnetworkservices
networksetup -getinfo Wi-Fi
sudo networksetup -setmanual Ethernet 192.168.10.50 255.255.255.0 192.168.10.1
sudo networksetup -setdnsservers Ethernet 192.168.10.1
sudo networksetup -setdhcp Ethernet
```

Changes take effect at once. There is no `up`. The name servers are a separate command, and they **stay** when you go back to DHCP. Many a Mac has been carrying the name server of a former employer around for years. `networksetup -setdnsservers Wi-Fi empty` frees it.

On FreeBSD, it is two lines in `/etc/rc.conf`:

```text
ifconfig_em0="inet 192.168.10.50 netmask 255.255.255.0"
defaultrouter="192.168.10.1"
```

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| `connected` | The card has an address | If it doesn't work, look higher up |
| `disconnected` | There is a cable, but no set of settings | `nmcli connection up NAME` |
| `unavailable` | No cable, or Wi-Fi is switched off | [ethtool](/networking/tools/ethtool/), `rfkill list` |
| `unmanaged` | Another program is in charge | The table above |
| `connected (externally)` | Not NetworkManager has set the address, but somebody with `ip`, or another program. For `lo`, this is normal | What was typed with `ip` will not survive a restart |
| `connecting (getting IP configuration)`, for a long time | No DHCP server answers | [DHCP](/networking/services/dhcp/), VLAN, cable |
| `Error: unknown connection 'office'` | There is no set with this name | `nmcli connection show` |
| `limited` under CONNECTIVITY in `nmcli general` | An address, but no way to the internet | The router. If it says `portal`, a login page is in the way, as in a hotel |
| `Invalid YAML` | The indentation | The line that is shown, or the one **before** it |

## What people get wrong

- **"I have written it into the file, so it is set."** Only after `up` or `apply`. And only if this file belongs to the program in charge.
- **"I'll just edit `/etc/resolv.conf`."** The first line of this file usually says that it is written by a program. Your change lives until the next time it does so. Set the name server in the same place as the address.
- **"Two programs are better than one."** If NetworkManager **and** networkd manage the same card, addresses come and go. Switch one of them off.
- **"A server needs a fixed address, so I set it on the server."** A reservation in the DHCP server gives you the same, and all addresses are in one list.

## Practise

<details class="check">
<summary>Find out who is in charge on your own machine, and in which file the settings of its current network are.</summary>
<p>On a laptop with Ubuntu or Fedora, it is NetworkManager, with one file for each Wi-Fi: on Fedora in <code>/etc/NetworkManager/system-connections/</code>, on Ubuntu in <code>/etc/netplan/</code>. You need <code>sudo</code> to read them, because the passwords are in them. On a Mac, use <code>networksetup -getinfo Wi-Fi</code>.</p>
</details>

<details class="check">
<summary>Do the experiment of Level 3. Then write the second address into the file as well. What is different after a restart?</summary>
<p>Both addresses are there. A program such as networkd or NetworkManager puts the card into exactly the state that is in its file. Everything else goes, and everything that is in the file comes. (With NetworkManager, the restart is <code>nmcli connection up</code>.)</p>
</details>

## Check yourself

<details class="check">
<summary>You add a route with <code>ip route add</code>. Ten minutes later it is gone, without a restart. What do you suspect?</summary>
<p>A program above the kernel has set up the card again, for example because the DHCP lease was renewed or the cable was out for a moment. The route has to go into the settings of that program.</p>
</details>

<details class="check">
<summary>You have to change the address of a server that is 500 km away. There is only SSH. How do you do it?</summary>
<p>On Ubuntu with <code>netplan try</code>, which takes the change back by itself. But your window dies with the old address, so log in with the new one within two minutes, and confirm from there: <code>sudo pkill -USR1 -f 'netplan try'</code>. Elsewhere with a timer that restores the old state, for example <code>sudo sh -c '(sleep 180; nmcli connection up old) &amp;'</code>, which waits in the background. Log in with the new address from a second window, and only after that stop the timer. The calmest way is to add the new address beside the old one, and to remove the old one another day.</p>
</details>

<details class="check">
<summary>After a change to DHCP, a Mac still asks the old name server. Why?</summary>
<p>The name servers are a setting of their own there. Set by hand, they stay until somebody removes them: <code>networksetup -setdnsservers Ethernet empty</code>.</p>
</details>
